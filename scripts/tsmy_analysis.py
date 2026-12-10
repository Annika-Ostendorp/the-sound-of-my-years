#!/usr/bin/env python3
"""Gemeinsame Analyse für alle Welten von "The Sound of My Years" (privat, lokal).

Dieses Modul liest die Spotify Extended Streaming History, wendet das music-only-Regelwerk an
(scripts/music_only_rulebook.json) und berechnet daraus alle abgeleiteten Aggregate.
Es schreibt selbst nichts. Aufgerufen von:
  - scripts/build_world_data.py        -> JSON für die Website (src/lib/data/worlds/)
  - scripts/build_overview_excel.py    -> privates Excel (nie committen)

Begriffe (alle auch in den JSON-Dateien und im Excel dokumentiert):
  Event     eine Zeile der Audio-History nach Regelwerk (gültige Metadaten, ms_played > 0)
  Listen    Event mit mindestens 30 s Wiedergabe (LISTEN_MS)
  Early exit Event unter 30 s (Skip-/Abbruch-Näherung; das Feld "skipped" ist im Export lückenhaft)
  Session   Folge von Events, deren Pause zum vorigen Event höchstens 30 min beträgt
            (Start = ts - ms_played, "ts" ist der Zeitpunkt des Wiedergabe-ENDES)
  Tag/Monat Europe/Berlin, bezogen auf das Wiedergabe-Ende
"""
import glob
import hashlib
import io
import json
import math
import os
import re
import zipfile
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import numpy as np

BERLIN = ZoneInfo("Europe/Berlin")
HERE = os.path.dirname(os.path.abspath(__file__))
RULEBOOK_PATH = os.path.join(HERE, "music_only_rulebook.json")
PIPELINE_VERSION = "tsmy-worlds-1.0"

LISTEN_MS = 30_000
SESSION_GAP = timedelta(minutes=30)
RETURN_GAP_DAYS = 365
MIN_DAY_MINUTES = 45          # Déjà vu: Mindestaktivität eines Tages
MIN_DAY_ARTISTS = 5
FOCUS = "RAYE"
ERA_COUNT = 8
MIN_TWIN_DISTANCE_DAYS = 365    # "entfernte Momente": Zwillinge liegen mindestens ein Jahr auseinander
MAX_TOP_SHARE = 0.5           # Déjà vu: kein Tag, den ein einzelner Künstler dominiert


# --------------------------------------------------------------------------- Laden
def slug(name, taken=None):
    s = re.sub(r"[^a-z0-9]+", "-", name.casefold().replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss"))
    s = s.strip("-")[:60] or "x"
    if not re.match(r"^[a-z0-9]", s):
        s = "x" + s
    if len(s) < 2:
        s += "x"
    if taken is not None:
        base, n = s, 2
        while s in taken and taken[s] != name:
            s = f"{base}-{n}"
            n += 1
        taken[s] = name
    return s


def load_rulebook():
    raw = open(RULEBOOK_PATH, "rb").read()
    rb = json.loads(raw)
    return {a["name"].casefold() for a in rb["excludedArtists"]}, hashlib.sha256(raw).hexdigest()


def _iter_json_sources(source):
    if os.path.isdir(source):
        for f in sorted(glob.glob(os.path.join(source, "**", "*Streaming_History_Audio*.json"), recursive=True)):
            if "__MACOSX" in f:
                continue
            yield f, open(f, "rb").read()
    else:
        with zipfile.ZipFile(source) as z:
            for n in sorted(z.namelist()):
                if "Streaming_History_Audio" in n and n.endswith(".json") and not n.startswith("__MACOSX"):
                    yield n, z.read(n)


def load_events(source):
    """Gibt (events, quality) zurück. event = dict mit end(datetime Berlin), artist, title, ms, uri, album, reason_end."""
    excluded, rb_hash = load_rulebook()
    events, q = [], Counter()
    for _, blob in _iter_json_sources(source):
        for r in json.loads(blob):
            q["all"] += 1
            a, t, ms, ts = r.get("master_metadata_album_artist_name"), r.get("master_metadata_track_name"), r.get("ms_played"), r.get("ts")
            if not a or not t or not isinstance(ms, (int, float)) or ms <= 0 or not ts:
                q["invalid"] += 1
                continue
            if a.casefold() in excluded:
                q["excluded"] += 1
                q.setdefault("_excl", Counter())[a] += 1
                q.setdefault("_excl_min", Counter())[a] += ms / 60000.0
                continue
            end = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(BERLIN)
            events.append({"end": end, "artist": a, "title": t, "ms": int(ms), "uri": r.get("spotify_track_uri") or f"{a}|{t}",
                           "album": r.get("master_metadata_album_album_name") or "", "reason_end": r.get("reason_end")})
    events.sort(key=lambda e: e["end"])
    q["kept"] = len(events)
    if not events:
        raise SystemExit("Keine Audio-Events gefunden. Bitte Ordner oder ZIP mit Streaming_History_Audio_*.json angeben.")
    for e in events:
        e["start"] = e["end"] - timedelta(milliseconds=e["ms"])
        e["min"] = e["ms"] / 60000.0
        e["listen"] = e["ms"] >= LISTEN_MS
    return events, dict(q), rb_hash


# --------------------------------------------------------------------------- Hilfen
def ym(d):
    return f"{d.year:04d}-{d.month:02d}"


def r1(x):
    return round(float(x), 1)


def cosine(u, v):
    num = sum(u[k] * v[k] for k in u.keys() & v.keys())
    du = math.sqrt(sum(x * x for x in u.values()))
    dv = math.sqrt(sum(x * x for x in v.values()))
    return num / (du * dv) if du and dv else 0.0


def build_sessions(events):
    sessions, cur, last_end = [], [], None
    for e in events:
        if cur and e["start"] - last_end > SESSION_GAP:
            sessions.append(cur)
            cur = []
        cur.append(e)
        last_end = max(last_end, e["end"]) if last_end else e["end"]
    if cur:
        sessions.append(cur)
    return sessions


# --------------------------------------------------------------------------- Analyse
def analyse(events, quality, rb_hash):
    A = {}
    taken = {}
    art_min, art_plays = Counter(), Counter()
    for e in events:
        art_min[e["artist"]] += e["min"]
        art_plays[e["artist"]] += 1
    for name in art_min:
        taken_id = slug(name, taken)
    aid = {name: sid for sid, name in taken.items()}          # Name -> id
    A["aid"] = aid
    A["artist_total_min"] = art_min
    A["artist_total_plays"] = art_plays
    first, last = events[0]["end"].date(), events[-1]["end"].date()
    A["coverage"] = (first, last)
    A["quality"] = quality
    A["rb_hash"] = rb_hash
    A["events"] = events
    CUR_YEAR = last.year

    # ---------- Jahre / Monate / Stunden / Wochentage
    years = defaultdict(lambda: [0.0, 0, 0.0])
    month_min, month_ev, month_days = defaultdict(float), Counter(), defaultdict(set)
    art_year, art_month = defaultdict(Counter), defaultdict(Counter)
    hours_end = defaultdict(lambda: [0.0, 0])        # Stunde des Endes (wie im Excel)
    weekday_hour = np.zeros((7, 24))
    month_art_new = {}
    first_seen = {}
    for e in events:
        y, m = e["end"].year, ym(e["end"])
        years[y][0] += e["min"]; years[y][1] += 1
        if e["artist"] == FOCUS:
            years[y][2] += e["min"]
        month_min[m] += e["min"]; month_ev[m] += 1; month_days[m].add(e["end"].date())
        art_year[y][e["artist"]] += e["min"]; art_month[m][e["artist"]] += e["min"]
        if y == CUR_YEAR:
            hours_end[e["end"].hour][0] += e["min"]; hours_end[e["end"].hour][1] += 1
        if e["artist"] not in first_seen:
            first_seen[e["artist"]] = m
        weekday_hour[e["end"].weekday(), e["end"].hour] += e["min"]
    A["years"] = {y: tuple(v) for y, v in sorted(years.items())}
    A["month_min"], A["month_ev"], A["month_days"] = month_min, month_ev, {m: len(d) for m, d in month_days.items()}
    A["art_year"], A["art_month"] = art_year, art_month
    A["hours_end_cur"] = {h: tuple(v) for h, v in sorted(hours_end.items())}
    A["weekday_hour"] = weekday_hour
    A["first_seen"] = first_seen
    A["cur_year"] = CUR_YEAR

    # ---------- Discovery / Comfort (erste beobachtete Spielzeit)
    dc = []
    new_min, new_n = defaultdict(float), defaultdict(int)
    for a, m in first_seen.items():
        new_n[m] += 1
    new_by_artist = defaultdict(lambda: defaultdict(float))   # Monat -> Künstler -> Minuten im Monat der ersten Beobachtung
    for e in events:
        if first_seen[e["artist"]] == ym(e["end"]):
            new_min[ym(e["end"])] += e["min"]
            new_by_artist[ym(e["end"])][e["artist"]] += e["min"]
    for m in sorted(month_min):
        tot = month_min[m]
        top_new = sorted(new_by_artist[m].items(), key=lambda kv: -kv[1])[:4]
        dc.append({"month": m, "newMinutes": r1(new_min[m]), "totalMinutes": r1(tot),
                   "newShare": round(new_min[m] / tot, 4) if tot else 0, "newArtists": new_n[m],
                   "_newTop": [(a, r1(v)) for a, v in top_new]})
    A["discovery"] = dc

    # ---------- Sessions
    sessions = build_sessions(events)
    S = []
    for ses in sessions:
        listens = [e for e in ses if e["listen"]]
        if not listens:
            continue
        arts = Counter()
        for e in listens:
            arts[e["artist"]] += e["min"]
        S.append({"events": ses, "listens": listens, "artists": arts, "start": ses[0]["start"], "end": max(e["end"] for e in ses),
                  "minutes": sum(e["min"] for e in ses)})
    A["sessions"] = S

    # ---------- Nachbarn (gleiche Session) + direkte Übergänge
    focus_names = [n for n, _ in art_min.most_common(70)]
    for y in (CUR_YEAR, CUR_YEAR - 1):
        focus_names += [n for n, _ in art_year[y].most_common(25)]
    for m in sorted(art_month)[-11:]:
        focus_names += [n for n, _ in art_month[m].most_common(6)]
    focus_names += [n for n in ("Dagny", "Astrid S", "Agnes", "Amma", "Absolutely", FOCUS) if n in art_min]
    focus = list(dict.fromkeys(focus_names))
    focus_set = set(focus)
    periods = ["all"] + [str(y) for y in range(2021, CUR_YEAR + 1)]
    sess_by_period = {p: [] for p in periods}
    for s in S:
        sess_by_period["all"].append(s)
        p = str(s["start"].year)
        if p in sess_by_period:
            sess_by_period[p].append(s)
    neighbours = {}
    for p, sl in sess_by_period.items():
        n_a = Counter()
        co = defaultdict(Counter)
        for s in sl:
            members = [a for a, mn in s["artists"].items() if mn >= 1.0]
            for a in members:
                n_a[a] += 1
            fm = [a for a in members if a in focus_set]
            if len(members) > 150:        # Marathon-Sessions würden jede Verbindung erzeugen
                continue
            for a in fm:
                for b in members:
                    if a != b:
                        co[a][b] += 1
        N = max(1, len(sl))
        out = {}
        min_sh = 5 if p == "all" else 3
        for a in focus:
            if n_a[a] < (8 if p == "all" else 5):
                continue
            cand = []
            for b, sh in co[a].items():
                if sh >= min_sh and n_a[b] >= 5:
                    score = sh / math.sqrt(n_a[a] * n_a[b])
                    lift = sh * N / (n_a[a] * n_a[b])
                    cand.append((b, sh, score, lift))
            cand.sort(key=lambda t: -t[2])
            if cand:
                out[a] = {"sessions": n_a[a], "near": [(b, sh, round(sc, 3), round(lf, 1)) for b, sh, sc, lf in cand[:6]]}
        neighbours[p] = out
    # direkte Übergänge
    nxt = defaultdict(Counter)
    for s in S:
        prev = None
        for e in s["listens"]:
            if prev and prev != e["artist"]:
                nxt[prev][e["artist"]] += 1
            prev = e["artist"]
    A["neighbours"] = neighbours
    A["next"] = {a: nxt[a].most_common(5) for a in focus if a in nxt}
    A["focus"] = focus
    A["session_count_period"] = {p: len(v) for p, v in sess_by_period.items()}

    # ---------- Eras: zusammenhängende Monats-Segmente (Dynamic Programming, minimale Streuung der Künstler-Anteile)
    months = sorted(month_min)
    obs = [m for m in months if month_min[m] >= 30]
    top_names = [a for a, _ in art_min.most_common(300)]
    col = {a: i for i, a in enumerate(top_names)}
    X = np.zeros((len(obs), len(top_names) + 1))
    for r, m in enumerate(obs):
        for a, mn in art_month[m].items():
            X[r, col.get(a, len(top_names))] += mn
        X[r] = np.sqrt(X[r] / X[r].sum())              # Hellinger: ein dominanter Künstler erdrückt nicht alle anderen
    P1 = np.vstack([np.zeros(X.shape[1]), np.cumsum(X, axis=0)])
    P2 = np.concatenate([[0.0], np.cumsum((X ** 2).sum(axis=1))])
    cost = lambda i, j: (P2[j] - P2[i]) - float(((P1[j] - P1[i]) ** 2).sum()) / (j - i)
    n, K, MINLEN = len(obs), ERA_COUNT, 4
    INF = float("inf")
    best = [[INF] * (n + 1) for _ in range(K + 1)]
    back = [[0] * (n + 1) for _ in range(K + 1)]
    best[0][0] = 0.0
    for k in range(1, K + 1):
        for j in range(k * MINLEN, n + 1):
            for i in range((k - 1) * MINLEN, j - MINLEN + 1):
                c = best[k - 1][i] + cost(i, j)
                if c < best[k][j]:
                    best[k][j], back[k][j] = c, i
    cuts, j = [], n
    for k in range(K, 0, -1):
        i = back[k][j]
        cuts.append((i, j)); j = i
    cuts.reverse()
    eras = []
    for e_i, (i, j) in enumerate(cuts):
        ms = obs[i:j]
        v = Counter()
        for m in ms:
            v.update(art_month[m])
        tot = sum(v.values())
        top = sorted(v.items(), key=lambda t: -t[1])[:5]
        eras.append({"id": f"era-{e_i + 1:02d}", "from": ms[0], "to": ms[-1], "months": len(ms), "minutes": r1(tot),
                     "top": [(a, r1(mn), round(mn / tot, 3)) for a, mn in top], "_v": v})
    for k, e in enumerate(eras):                        # was ist in dieser Ära neu gegenüber der vorigen?
        prev = {a for a, _ in eras[k - 1]["_v"].most_common(10)} if k else set()
        e["rising"] = [a for a, _ in e["_v"].most_common(5) if a not in prev][:3]
    for e in eras:
        e.pop("_v")
    A["eras"] = eras

    # ---------- Tage + Déjà vu
    day_vec, day_hours = defaultdict(Counter), defaultdict(lambda: np.zeros(24))
    for e in events:
        d = e["end"].date()
        day_vec[d][e["artist"]] += e["min"]
        day_hours[d][e["end"].hour] += e["min"]
    eligible = {d: v for d, v in day_vec.items() if sum(v.values()) >= MIN_DAY_MINUTES and len(v) >= MIN_DAY_ARTISTS and max(v.values()) / sum(v.values()) <= MAX_TOP_SHARE}
    days = sorted(eligible)
    names = sorted({a for d in days for a in eligible[d]})
    idx = {a: i for i, a in enumerate(names)}
    from scipy.sparse import csr_matrix
    rows_i, cols_i, vals = [], [], []
    for r, d in enumerate(days):
        for a, mn in eligible[d].items():
            rows_i.append(r); cols_i.append(idx[a]); vals.append(math.sqrt(mn))   # gedämpft: ein dominanter Künstler trägt keinen Treffer allein
    M = csr_matrix((vals, (rows_i, cols_i)), shape=(len(days), len(names)), dtype=np.float64)
    norms = np.sqrt(M.multiply(M).sum(axis=1)).A1
    Mn = csr_matrix(M.multiply(1 / norms[:, None]))
    sim = (Mn @ Mn.T).toarray()
    cur_idx = [i for i, d in enumerate(days) if d.year == CUR_YEAR]
    deja = []
    damp = lambda v: {a: math.sqrt(m) for a, m in v.items()}
    for i in cur_idx:
        order = [j for j in np.argsort(-sim[i]) if (days[i] - days[j]).days >= MIN_TWIN_DISTANCE_DAYS][:30]
        pick = None
        for j in order:                                   # erster Treffer mit mindestens 4 gemeinsamen Künstlern
            if len(eligible[days[i]].keys() & eligible[days[j]].keys()) >= 4:
                pick = j
                break
        if pick is None:
            continue
        j = pick
        da, db = days[i], days[j]
        va, vb = damp(eligible[da]), damp(eligible[db])
        shared = sorted(va.keys() & vb.keys(), key=lambda a: -(va[a] * vb[a]))
        va2 = {a: v for a, v in va.items() if a != shared[0]}
        vb2 = {a: v for a, v in vb.items() if a != shared[0]}
        deja.append({"a": da, "b": db, "cos": float(sim[i, j]), "cosWithoutTop": float(cosine(va2, vb2)),
                     "sharedTop": shared[0], "shared": len(shared)})
    deja.sort(key=lambda x: -x["cos"])
    A["deja"] = deja
    A["day_vec"] = {d: eligible[d] for d in {x["a"] for x in deja} | {x["b"] for x in deja}}
    A["day_hours"] = {d: day_hours[d] for d in A["day_vec"]}
    A["eligible_days"] = len(eligible)

    # ---------- Songs: Rückkehrer, First Spark, Invisible Favourites, Skip Paradox
    tr = defaultdict(lambda: {"title": "", "artist": "", "album": "", "listens": [], "ev": 0, "early": 0, "min": 0.0})
    for e in events:
        t = tr[e["uri"]]
        t["title"], t["artist"], t["album"] = e["title"], e["artist"], e["album"]
        t["ev"] += 1; t["min"] += e["min"]
        if e["listen"]:
            t["listens"].append(e)
        else:
            t["early"] += 1
    month_top10 = {}
    for m in months:
        mt = Counter()
        for e in events_by_month(events, m):
            mt[e["uri"]] += e["min"]
        month_top10[m] = {u for u, _ in mt.most_common(10)}
    returning, life = [], {}
    for uri, t in tr.items():
        L = t["listens"]
        if len(L) < 3:
            continue
        ds = sorted({e["end"].date() for e in L})
        if len(ds) < 2:
            continue
        gaps = [((ds[i + 1] - ds[i]).days, i) for i in range(len(ds) - 1)]
        g, i = max(gaps)
        if g < RETURN_GAP_DAYS:
            continue
        ret = ds[i + 1]
        after = [e for e in L if ret <= e["end"].date() <= ret + timedelta(days=30)]
        spark = [e for e in L if ds[0] <= e["end"].date() <= ds[0] + timedelta(days=30)]
        after_days = {e["end"].date() for e in L if ret <= e["end"].date() <= ret + timedelta(days=90)}
        returning.append({"uri": uri, "title": t["title"], "artist": t["artist"], "first": ds[0], "last_before": ds[i], "ret": ret, "gap": g,
                          "ret_min": sum(e["min"] for e in after), "spark_min": sum(e["min"] for e in spark),
                          "ret_days90": len(after_days), "listens": len(L), "total_min": t["min"]})
    A["returning_all"] = returning
    A["tracks"] = tr
    A["month_top10"] = month_top10
    # Aftermath der Rückkehr: Session-Kontext
    ses_of = {}
    for s in S:
        for e in s["listens"]:
            ses_of[id(e)] = s
    aft = {}
    for r in returning:
        t = tr[r["uri"]]
        first_ret = next(e for e in t["listens"] if e["end"].date() == r["ret"])
        s = ses_of.get(id(first_ret))
        same = set()
        if s:
            same = {e["title"] for e in s["listens"] if e["artist"] == r["artist"] and e["uri"] != r["uri"]}
        other14 = {e["uri"] for e in events_by_artist(events, r["artist"]) if r["ret"] <= e["end"].date() <= r["ret"] + timedelta(days=14) and e["listen"] and e["uri"] != r["uri"]}
        aft[r["uri"]] = {"sameSession": len(same), "artistTracks14d": len(other14)}
    A["aftermath"] = aft

    # ---------- Skips & Saisons
    early_by_hour, ev_by_hour = np.zeros(24), np.zeros(24)
    early_month, ev_month = Counter(), Counter()
    for e in events:
        h = e["end"].hour
        ev_by_hour[h] += 1
        ev_month[ym(e["end"])] += 1
        if not e["listen"]:
            early_by_hour[h] += 1; early_month[ym(e["end"])] += 1
    A["early_by_hour"], A["ev_by_hour"] = early_by_hour, ev_by_hour
    A["early_month"], A["ev_month"] = early_month, ev_month
    paradox = []
    for uri, t in tr.items():
        if t["ev"] >= 12 and t["early"] / t["ev"] >= 0.4 and len(t["listens"]) >= 6:
            paradox.append({"title": t["title"], "artist": t["artist"], "events": t["ev"], "early": t["early"], "listens": len(t["listens"]),
                            "rate": t["early"] / t["ev"], "years": len({e["end"].year for e in t["listens"]})})
    paradox.sort(key=lambda p: (-p["listens"] * p["rate"]))
    A["paradox"] = paradox[:12]
    # Saisons: Minuten pro Kalendertag je Stunde, nur vollständige Jahre
    full_years = [y for y in range(2020, CUR_YEAR)]
    SEASON = {12: 0, 1: 0, 2: 0, 3: 1, 4: 1, 5: 1, 6: 2, 7: 2, 8: 2, 9: 3, 10: 3, 11: 3}
    season_of = SEASON.__getitem__
    sh, sdays = np.zeros((4, 24)), np.zeros(4)
    for y in full_years:
        d = date(y, 1, 1)
        while d.year == y:
            sdays[season_of(d.month)] += 1
            d += timedelta(days=1)
    for e in events:
        if e["end"].year in full_years:
            sh[season_of(e["end"].month), e["end"].hour] += e["min"]
    A["season_hours"] = sh / sdays[:, None]
    cal = defaultdict(lambda: [0.0, 0])
    for y in full_years:
        for m in range(1, 13):
            k = f"{y}-{m:02d}"
            cal[m][0] += month_min.get(k, 0.0)
            cal[m][1] += (date(y + (m == 12), m % 12 + 1, 1) - date(y, m, 1)).days
    A["season_months"] = {m: v[0] / v[1] for m, v in sorted(cal.items())}
    A["full_years"] = full_years

    # ---------- RAYE
    ry = defaultdict(float); rp = Counter(); rtr = defaultdict(lambda: {"min": 0.0, "n": 0, "first": None, "title": ""})
    rweek = defaultdict(float)
    for e in events:
        if e["artist"] == FOCUS:
            m = ym(e["end"])
            ry[m] += e["min"]; rp[m] += 1
            t = rtr[e["uri"]]; t["min"] += e["min"]; t["n"] += 1; t["title"] = e["title"]
            if t["first"] is None:
                t["first"] = e["end"].date()
            wk = e["end"].date() - timedelta(days=e["end"].weekday())
            rweek[wk] += e["min"]
    A["raye_month"], A["raye_plays"], A["raye_tracks"], A["raye_week"] = ry, rp, rtr, rweek
    return A


def events_by_month(events, m):
    # Cache pro Monat: Events sind nach Zeit sortiert -> einmal indexieren
    global _MONTH_INDEX
    try:
        idx = _MONTH_INDEX
        if idx["id"] != id(events):
            raise NameError
    except NameError:
        by = defaultdict(list)
        for e in events:
            by[ym(e["end"])].append(e)
        _MONTH_INDEX = idx = {"id": id(events), "by": by}
    return idx["by"].get(m, [])


def events_by_artist(events, artist):
    global _ARTIST_INDEX
    try:
        idx = _ARTIST_INDEX
        if idx["id"] != id(events):
            raise NameError
    except NameError:
        by = defaultdict(list)
        for e in events:
            by[e["artist"]].append(e)
        _ARTIST_INDEX = idx = {"id": id(events), "by": by}
    return idx["by"].get(artist, [])
