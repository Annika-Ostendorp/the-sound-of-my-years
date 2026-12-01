#!/usr/bin/env python3
"""Erzeugt die abgeleiteten JSON-Dateien für alle Welten aus der Spotify Extended Streaming History.

Aufruf (lokal, die Rohdaten verlassen deinen Rechner nie):
  python3 scripts/build_world_data.py '<Ordner oder ZIP mit Streaming_History_Audio_*.json>' [--out src/lib/data/worlds]

Schreibt (nur Aggregate, keine Zeilen, keine IPs, keine Geräte-IDs):
  gravity.json  eras.json  returning.json  raye.json  sessions.json  reveal.json  rhythm_extras.json  artist_images.json

Danach prüfen:
  python3 -m pip install jsonschema referencing
  python3 scripts/validate_public_data.py src/lib/data/worlds --draft
Alle Dateien starten mit "privacyReview": "pending". Erst nach deiner Durchsicht auf "approved" setzen.
"""
import argparse
import hashlib
import json
import math
import os
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tsmy_analysis as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FOCUS = T.FOCUS
PERIODS_PUBLIC = ["all", "2023", "2024", "2025", "2026"]


def provenance(A, measurement, extra_limits=()):
    first, last = A["coverage"]
    return {
        "source": "Spotify Extended Streaming History",
        "coverage": {"from": first.isoformat(), "to": last.isoformat(), "timezone": "Europe/Berlin", "incompletePeriod": True},
        "generatedAtUTC": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "filterRulebook": "music_only_rulebook.json",
        "rulebookSHA256": A["rb_hash"],
        "pipelineVersion": T.PIPELINE_VERSION,
        "measurement": measurement,
        "privacyReview": "pending",
        "limitations": [
            f"Recorded playback is evidence of listening activity, not of emotions, events or a first-ever listen. Data ends {last.isoformat()}; {A['cur_year']} is incomplete.",
            "Music-only rulebook applied (spoken-word and chosen non-music labels removed); retained partial plays count by their recorded milliseconds.",
            *extra_limits,
        ],
    }


def round_list(a, n=1):
    return [round(float(x), n) for x in a]


class Directory:
    """Sammelt jede im Output verwendete Künstler-ID mit Namen."""

    def __init__(self, aid):
        self.aid, self.used = aid, {}

    def __call__(self, name):
        i = self.aid[name]
        self.used[i] = name
        return i


def build_gravity(A):
    D = Directory(A["aid"])
    cur = A["cur_year"]
    y = A["art_year"][cur]
    plays26 = Counter(e["artist"] for e in A["events"] if e["end"].year == cur)
    top = y.most_common(40)
    artists = [{"id": D(n), "name": n, "plays": plays26[n], "minutes": T.r1(m), "rank": i + 1} for i, (n, m) in enumerate(top)]
    months26 = [m for m in sorted(A["art_month"]) if m.startswith(str(cur))]
    orbit = []
    for m in months26:
        row = A["art_month"][m].most_common(12)
        orbit.append({"month": m, "artists": [{"artistId": D(n), "minutes": T.r1(mn), "rank": i + 1} for i, (n, mn) in enumerate(row)]})
    for m in orbit:                          # jeder Orbit-Künstler braucht einen Eintrag in "artists"
        for a in m["artists"]:
            pass
    have = {a["id"] for a in artists}
    for m in orbit:
        for a in m["artists"]:
            if a["artistId"] not in have:
                n = D.used[a["artistId"]]
                artists.append({"id": a["artistId"], "name": n, "plays": plays26[n], "minutes": T.r1(y[n]), "rank": 1 + sum(1 for v in y.values() if v > y[n])})
                have.add(a["artistId"])
    definition = ("Both artists were played for at least one minute in the same listening session (pause between plays of at most 30 minutes). "
                  "Strength = shared sessions / sqrt(sessions of A x sessions of B), so very frequent artists do not win by default.")
    seen, connections = set(), []
    for n, _ in top[:14]:
        for b, sh, sc, lf in A["neighbours"].get(str(cur), {}).get(n, {}).get("near", [])[:3]:
            key = tuple(sorted((n, b)))
            if key in seen:
                continue
            seen.add(key)
            connections.append({"sourceArtistId": D(n), "targetArtistId": D(b), "sharedSessions": sh, "definition": definition})
    neighbours = {}
    for p in PERIODS_PUBLIC:
        if p not in A["neighbours"]:
            continue
        out = {}
        for a, v in A["neighbours"][p].items():
            out[D(a)] = {"sessions": v["sessions"], "near": [[D(b), sh, sc, lf] for b, sh, sc, lf in v["near"][:5]]}
        neighbours[p] = out
    nxt = {D(a): [[D(b), c] for b, c in lst[:4]] for a, lst in A["next"].items() if a in A["art_year"][cur] or a in A["neighbours"]["all"]}
    dc = []
    for row in A["discovery"]:
        if row["month"] < "2019-01":
            continue
        row = dict(row)
        row["newTop"] = [[D(a), mins] for a, mins in row.pop("_newTop", [])]   # die vier neuen Künstler mit den meisten Minuten im Entdeckungsmonat
        dc.append(row)
    data = {
        "schemaVersion": 1,
        "provenance": provenance(A, "Minutes of recorded playback per artist (music-only). Same-session co-listening, not artistic similarity.",
                                  ["Neighbours emerge from same-session listening, not from musical similarity.",
                                   "The first observed play of an artist is not the first time I met them; the early years are over-represented in 'new' artists."]),
        "sceneId": "gravity",
        "year": cur,
        "artists": artists,
        "connections": connections,
        "orbitMonths": orbit,
        "periods": [p for p in PERIODS_PUBLIC if p in A["neighbours"]],
        "neighbourDefinition": definition,
        "neighbours": neighbours,
        "nextArtist": nxt,
        "discoveryComfort": dc,
    }
    data["directory"] = dict(sorted(D.used.items()))
    return data


def build_eras(A):
    D = Directory(A["aid"])
    months_all = sorted(A["month_min"])
    y0, m0 = int(months_all[0][:4]), int(months_all[0][5:])
    y1, m1 = int(months_all[-1][:4]), int(months_all[-1][5:])
    cal = []
    y, m = y0, m0
    while (y, m) <= (y1, m1):
        cal.append(f"{y:04d}-{m:02d}")
        m += 1
        if m == 13:
            y, m = y + 1, 1
    months = []
    for k in cal:
        if k in A["month_min"]:
            months.append({"month": k, "observed": True, "coverageDays": A["month_days"][k], "totalMinutes": T.r1(A["month_min"][k]),
                           "artistMinutes": [{"artistId": D(n), "minutes": T.r1(mn)} for n, mn in A["art_month"][k].most_common(15)]})
        else:
            months.append({"month": k, "observed": False, "coverageDays": 0, "totalMinutes": 0, "artistMinutes": []})
    eras = [{"id": e["id"], "from": e["from"], "to": e["to"], "months": e["months"], "minutes": e["minutes"],
             "top": [[D(a), mn, sh] for a, mn, sh in e["top"]], "rising": [D(a) for a in e["rising"]],
             "name": None} for e in A["eras"]]
    method_deja = ("Each day with at least 45 recorded minutes, 5 artists and no artist above 50% of the day is a vector of artist minutes (square-root damped). "
                   "Twin = the most similar day at least one year earlier (cosine similarity, at least 4 shared artists). "
                   "'Without top' repeats the comparison after removing the strongest shared artist.")
    days = {}
    pairs = []
    for d in A["deja"]:
        for dd in (d["a"], d["b"]):
            if dd.isoformat() not in days:
                v = A["day_vec"][dd]
                tot = sum(v.values())
                days[dd.isoformat()] = {"m": T.r1(tot), "h": [int(round(x)) for x in A["day_hours"][dd]],
                                        "top": [[D(n), T.r1(mn)] for n, mn in sorted(v.items(), key=lambda t: -t[1])[:3]], "n": len(v)}
        pairs.append({"dateA": d["a"].isoformat(), "dateB": d["b"].isoformat(), "cosineSimilarity": round(d["cos"], 3), "method": "cosine-sqrt-artist-minutes",
                      "withoutTop": round(d["cosWithoutTop"], 3), "sharedArtistId": D(d["sharedTop"]), "sharedArtists": d["shared"]})
    pairs.sort(key=lambda p: -p["cosineSimilarity"])
    return {
        "schemaVersion": 1,
        "provenance": provenance(A, "Minutes of recorded playback per artist and month (top 15 artists per month stored; the rest is implied by the month total).",
                                  ["Eras are segments of months with similar artist shares (Hellinger distance, dynamic programming, at least 4 months each). Names are personal and must not replace the analytical criteria.",
                                   "Months with fewer than 30 recorded minutes are not used for era detection. Unobserved months are gaps, not zero."]),
        "sceneId": "eras",
        "years": sorted({int(k[:4]) for k in cal}),
        "months": months,
        "timeLens": {"windowMonths": 3, "method": "Two selectable windows of consecutive months; artist shares are compared as share of recorded minutes in each window."},
        "dejaVu": pairs,
        "dejaVuMethod": method_deja,
        "dejaVuDays": days,
        "eligibleDays": A["eligible_days"],
        "eras": eras,
        "directory": dict(sorted(D.used.items())),
    }


def classify_songs(A):
    """First Spark: Entwicklung von Songs mit mindestens 8 Listens."""
    tr = A["tracks"]
    returning = {r["uri"] for r in A["returning_all"] if r["ret_days90"] >= 3 and r["ret_min"] >= 8}
    out = defaultdict(list)
    life_cache = {}
    for uri, t in tr.items():
        L = t["listens"]
        if len(L) < 8:
            continue
        mm = Counter()
        for e in L:
            mm[T.ym(e["end"])] += e["min"]
        ms = sorted(mm)
        first = L[0]["end"].date()
        first7 = sum(1 for e in L if (e["end"].date() - first).days <= 7)
        peak = max(mm, key=mm.get)
        pi = (int(peak[:4]) * 12 + int(peak[5:])) - (int(ms[0][:4]) * 12 + int(ms[0][5:]))
        years = {e["end"].year for e in L}
        if uri in returning:
            k = "returning"
        elif len(years) >= 4:
            k = "lasting"
        elif first7 >= 3 and pi <= 1:
            k = "immediate"
        elif pi >= 3 and mm[ms[0]] <= 0.25 * mm[peak]:
            k = "slow"
        else:
            k = "other"
        out[k].append({"uri": uri, "title": t["title"], "artist": t["artist"], "minutes": sum(mm.values()), "listens": len(L), "first": first,
                       "peak": peak, "years": len(years), "series": mm})
    return out


def invisible_favourites(A):
    tr, top10 = A["tracks"], A["month_top10"]
    res = []
    for uri, t in tr.items():
        L = t["listens"]
        if len(L) < 25:
            continue
        months = {T.ym(e["end"]) for e in L}
        years = {e["end"].year for e in L}
        if len(months) < 16 or len(years) < 3:
            continue
        if any(uri in top10.get(m, ()) for m in months):
            continue
        res.append({"title": t["title"], "artist": t["artist"], "months": len(months), "years": len(years), "listens": len(L),
                    "minutes": T.r1(sum(e["min"] for e in L)), "from": min(years), "to": max(years)})
    res.sort(key=lambda r: (-r["months"], -r["listens"]))
    return res[:12]


def build_returning(A):
    D = Directory(A["aid"])
    tr = A["tracks"]
    strong = [r for r in A["returning_all"] if r["ret_days90"] >= 3 and r["ret_min"] >= 8]
    last = A["coverage"][1]
    pick = {}
    for key, rows in (("gap", sorted(strong, key=lambda r: -r["gap"])[:14]), ("minutes", sorted(strong, key=lambda r: -r["ret_min"])[:14]),
                      ("recent", sorted([r for r in strong if (last - r["ret"]).days <= 365], key=lambda r: -r["ret_min"])[:10])):
        for r in rows:
            pick.setdefault(r["uri"], r)
    chosen = sorted(pick.values(), key=lambda r: -r["gap"])
    tracks, id_of = [], {}
    for r in chosen:
        tid = "t-" + r["uri"].split(":")[-1].lower()
        id_of[r["uri"]] = tid
        mm = Counter()
        for e in tr[r["uri"]]["listens"]:
            mm[T.ym(e["end"])] += e["min"]
        af = A["aftermath"][r["uri"]]
        outcome = "artist-revival" if (af["sameSession"] >= 3 or af["artistTracks14d"] >= 5) else ("lasting-return" if r["ret_days90"] >= 6 else "single-return")
        tracks.append({"track": {"id": tid, "title": r["title"], "artistId": D(r["artist"]), "spotifyURI": r["uri"] if r["uri"].startswith("spotify:track:") else None},
                       "firstPlayed": r["first"].isoformat(), "lastBeforeReturn": r["last_before"].isoformat(), "returnDate": r["ret"].isoformat(),
                       "gapDays": r["gap"], "returnListeningMinutes": T.r1(r["ret_min"]), "initialSparkMinutes": T.r1(r["spark_min"]),
                       "listens": r["listens"], "returnDays90": r["ret_days90"],
                       "aftermath": {**af, "outcome": outcome},
                       "life": [[m, T.r1(v)] for m, v in sorted(mm.items())]})
        if tracks[-1]["track"]["spotifyURI"] is None:
            del tracks[-1]["track"]["spotifyURI"]
    reel = []
    def add(rows, reason):
        for r in rows:
            if r["uri"] in id_of and all(x["trackId"] != id_of[r["uri"]] for x in reel):
                reel.append({"trackId": id_of[r["uri"]], "rank": len(reel) + 1, "reason": reason})
                return
    add(sorted(chosen, key=lambda r: -r["gap"]), "Longest recorded silence before it came back")
    add(sorted(chosen, key=lambda r: -r["ret_min"]), "The strongest return: most minutes in the 30 days after")
    add(sorted(chosen, key=lambda r: r["gap"] - 10000 * ((last - r["ret"]).days <= 120)), "A recent return")
    add(sorted(chosen, key=lambda r: -A["aftermath"][r["uri"]]["artistTracks14d"]), "After the return, the whole artist came back")
    add(sorted(chosen, key=lambda r: -r["ret_days90"]), "Came back and stayed: most listening days in 90 days")
    add(sorted(chosen, key=lambda r: -(r["ret_min"] / max(1, r["spark_min"]))), "Heard more after the silence than at the very first spark")
    for r in sorted(chosen, key=lambda r: -r["gap"]):
        if len(reel) >= 12:
            break
        add([r], "A quiet comeback")
    types = classify_songs(A)
    total = sum(len(v) for v in types.values())
    spark = {"definition": "Songs with at least 8 recorded listens (30 s or more). Returning = a silence of 365+ days followed by 3+ listening days within 90 days. "
                           "Lasting = listened to in 4+ different years. Immediate = 3+ listens in the first week and peak in the first two months. "
                           "Slow = peak at least 3 months after the first listen with a quiet first month.",
             "total": total, "types": {}}
    for k in ("immediate", "slow", "lasting", "returning", "other"):
        rows = sorted(types.get(k, []), key=lambda r: -r["minutes"])
        spark["types"][k] = {"count": len(rows), "share": round(len(rows) / total, 3) if total else 0,
                             "examples": [{"title": r["title"], "artistId": D(r["artist"]), "minutes": T.r1(r["minutes"]), "listens": r["listens"],
                                           "first": r["first"].isoformat(), "peak": r["peak"], "years": r["years"],
                                           "life": [[m, T.r1(v)] for m, v in sorted(r["series"].items())]} for r in rows[:4]] if k != "other" else []}
    inv = [{"title": r["title"], "artistId": D(r["artist"]), **{k: r[k] for k in ("months", "years", "listens", "minutes", "from", "to")}}
           for r in invisible_favourites(A)]
    data = {
        "schemaVersion": 1,
        "provenance": provenance(A, "Gaps between listening days of a song (listen = 30 s or more). Gaps are recorded absence, not proof of forgetting.",
                                  ["A recorded gap is not proof that a song was forgotten; it may have been played elsewhere.",
                                   "First observed play is not the first time I heard the song."]),
        "sceneId": "returning",
        "minimumGapDays": T.RETURN_GAP_DAYS,
        "tracks": tracks,
        "reel": reel,
        "returnsFound": len(A["returning_all"]),
        "strongReturns": len(strong),
        "strongDefinition": "Strong return = a silence of 365+ days, then at least 3 listening days within 90 days and 8+ minutes within 30 days of coming back.",
        "firstSpark": spark,
        "invisibleFavourites": inv,
        "invisibleDefinition": "Songs with 25+ listens across 16+ different months and 3+ years that were never among the monthly top ten songs.",
        "directory": dict(sorted(D.used.items())),
    }
    return data


RAYE_ALBUMS = [
    # key, Anzeigename, Albumname beginnt mit (casefold), Veröffentlichung (öffentlich belegt), Notiz
    ("blues", "My 21st Century Blues", "my 21st century blues", "2023-02-03", "Debut album"),
    ("symphony", "My 21st Century Symphony", "my 21st century symphony", "2023-10-16", "Live album, recorded 26 Sep 2023 at the Royal Albert Hall"),
    ("hope", "This Music May Contain Hope", "this music may contain hope", "2026-03-27", "Second album"),
]


def build_raye_albums(events):
    """Minuten (Listens >= 30 s) von RAYE je Album-Gruppe und Monat. Alles außerhalb der drei Alben = 'other'."""
    keys = {k: (n, rel, note) for k, n, _, rel, note in RAYE_ALBUMS}
    month = {k: defaultdict(float) for k in list(keys) + ["other"]}
    first = {}
    total = defaultdict(float)
    toptr = defaultdict(lambda: defaultdict(float))
    for e in events:
        if e["artist"] != FOCUS or e["ms"] < T.LISTEN_MS:
            continue
        al = (e["album"] or "").casefold()
        k = next((k for k, _, pre, _, _ in RAYE_ALBUMS if al.startswith(pre)), "other")
        m = e["end"].strftime("%Y-%m")
        month[k][m] += e["ms"] / 60000
        total[k] += e["ms"] / 60000
        toptr[k][e["title"]] += e["ms"] / 60000
        if k not in first or e["end"] < first[k]:
            first[k] = e["end"]
    seen = sorted({m for d in month.values() for m in d})
    months, (y, mo) = [], (int(seen[0][:4]), int(seen[0][5:]))
    while f"{y}-{mo:02d}" <= seen[-1]:  # lückenlose Monatsachse
        months.append(f"{y}-{mo:02d}"); y, mo = (y + 1, 1) if mo == 12 else (y, mo + 1)
    out = []
    for k in list(keys) + ["other"]:
        n, rel, note = keys.get(k, ("Everything else", None, "Singles, EPs, features and older releases"))
        out.append({"key": k, "name": n, "release": rel, "note": note, "totalMinutes": T.r1(total[k]),
                    "firstListen": first[k].strftime("%Y-%m-%d") if k in first else None,
                    "coverTrack": max(toptr[k], key=toptr[k].get) if toptr[k] else None,
                    "monthly": {m: T.r1(month[k].get(m, 0)) for m in months}})
    return out


# Persönliche Live-Momente (vom Nutzer genannt). Berlin: Datum aus den Foto-Metadaten (24.01.2026, 22:35). Superbloom: laut Quellen Tag 1 (30.08.2025), bitte bestätigen.
RAYE_MOMENTS = [
    {"key": "superbloom", "date": "2025-08-30", "label": "Superbloom, Munich", "dateNote": "Day 1 of the festival per public listings; confirm with your own ticket."},
    {"key": "berlin", "date": "2026-01-24", "label": "Berlin concert", "dateNote": "From the photo metadata (24 Jan 2026, evening)."},
]


def build_raye_moments(events, span=14):
    """Tagesminuten (Listens >= 30 s) von RAYE im Fenster +-span Tage um jeden Live-Moment."""
    day = defaultdict(float)
    for e in events:
        if e["artist"] == FOCUS and e["ms"] >= T.LISTEN_MS:
            day[e["end"].strftime("%Y-%m-%d")] += e["ms"] / 60000
    out = []
    for m in RAYE_MOMENTS:
        d0 = date.fromisoformat(m["date"])
        days = [{"offset": k, "date": (d0 + timedelta(days=k)).isoformat(), "minutes": T.r1(day.get((d0 + timedelta(days=k)).isoformat(), 0))} for k in range(-span, span + 1)]
        before = sum(x["minutes"] for x in days if x["offset"] < 0)
        after = sum(x["minutes"] for x in days if x["offset"] > 0)
        out.append({**m, "days": days, "beforeMinutes": T.r1(before), "afterMinutes": T.r1(after), "onTheDay": next(x["minutes"] for x in days if x["offset"] == 0)})
    return out


def build_raye(A):
    D = Directory(A["aid"])
    ry, rp = A["raye_month"], A["raye_plays"]
    first_m = min(ry)
    cal = [m for m in sorted(A["month_min"]) if m >= first_m]
    monthly, share = [], []
    for m in cal:
        monthly.append({"month": m, "minutes": T.r1(ry.get(m, 0)), "plays": rp.get(m, 0), "coverageDays": A["month_days"].get(m, 0)})
        share.append(round(ry.get(m, 0) / A["month_min"][m], 4) if A["month_min"].get(m) else 0)
    peak_i = max(range(len(cal)), key=lambda i: share[i] if A["month_min"][cal[i]] >= 300 else -1)
    yearly = []
    for y, (tot, ev, rm) in A["years"].items():
        if y >= int(first_m[:4]):
            yearly.append({"year": y, "minutes": T.r1(rm), "totalMinutes": T.r1(tot), "share": round(rm / tot, 4) if tot else 0})
    tracks = sorted(A["raye_tracks"].items(), key=lambda kv: -kv[1]["min"])
    seen_t, top_tracks = set(), []
    for uri, t in tracks:
        if t["title"] in seen_t:
            continue
        seen_t.add(t["title"])
        top_tracks.append({"title": t["title"], "minutes": T.r1(t["min"]), "plays": t["n"], "first": t["first"].isoformat()})
        if len(top_tracks) == 8:
            break
    first_track = min(A["raye_tracks"].values(), key=lambda t: t["first"])
    weeks = [{"week": w.isoformat(), "minutes": T.r1(v)} for w, v in sorted(A["raye_week"].items()) if w >= date(2025, 10, 1)]
    last = A["coverage"][1]
    cut = last - timedelta(days=1)
    def matched(y):
        t = r = 0.0
        for e in A["events"]:
            d = e["end"].date()
            if d.year == y and (d.month, d.day) <= (cut.month, cut.day):
                t += e["min"]
                if e["artist"] == FOCUS:
                    r += e["min"]
        return {"raye": T.r1(r), "total": T.r1(t), "share": round(r / t, 4) if t else 0}
    near = A["neighbours"]["all"].get(FOCUS, {}).get("near", [])
    near26 = A["neighbours"].get(str(A["cur_year"]), {}).get(FOCUS, {}).get("near", [])
    # Feature-Kandidaten: Titel anderer Künstler, die "RAYE" im Titel nennen (UNVERIFIZIERT)
    cands = Counter()
    for e in A["events"]:
        if e["artist"] != FOCUS and "raye" in e["title"].casefold():
            cands[(e["title"], e["artist"])] += e["min"]
    cl = [{"title": t, "artist": a, "minutes": T.r1(m), "verified": False} for (t, a), m in cands.most_common(8)]
    data = {
        "schemaVersion": 1,
        "provenance": provenance(A, "Minutes and plays of recorded playback with the album artist exactly 'RAYE'; share = RAYE minutes / music-only minutes of the same month.",
                                  ["Features on tracks credited to other artists are not counted until a song-collaboration match is verified.",
                                   "A personal memory (the concert) is a different kind of evidence than recorded playback; it does not establish causation."]),
        "sceneId": "raye",
        "artistId": D(FOCUS),
        "monthly": monthly,
        "artistCreditPolicy": "Album artist exactly RAYE. Features credited to other primary artists are listed only as unverified candidates.",
        "memoryIds": ["first-raye-stream", "berlin-concert-2026"],
        "peak": {"month": cal[peak_i], "sharePercent": round(share[peak_i] * 100, 2), "denominator": "music-only minutes in that month (months with 300+ minutes)"},
        "monthlyShare": share,
        "yearly": yearly,
        "topTracks": top_tracks,
        "firstObserved": {"title": first_track["title"], "date": first_track["first"].isoformat()},
        "weeks": weeks,
        "concert": {"month": "2026-01", "label": "Berlin concert · January 2026", "memoryId": "berlin-concert-2026",
                    "note": "Event date still to be checked before it is shown as exact. Memory marker, not recorded data."},
        "matchedPeriod": {"from": "01-01", "to": f"{cut.month:02d}-{cut.day:02d}", str(A["cur_year"] - 1): matched(A["cur_year"] - 1), str(A["cur_year"]): matched(A["cur_year"])},
        "neighboursAll": [[D(b), sh, sc, lf] for b, sh, sc, lf in near[:6]],
        "neighboursCurrent": [[D(b), sh, sc, lf] for b, sh, sc, lf in near26[:6]],
        "featureCandidates": cl,
    }
    data["directory"] = dict(sorted(D.used.items()))
    return data


def build_sessions(A):
    D = Directory(A["aid"])
    S = A["sessions"]
    spans, nart, starts, pattern = [], Counter(), [0] * 24, {}
    for s in S:
        ev = s["listens"]
        span = (s["end"] - s["start"]).total_seconds() / 60
        spans.append(span)
        nart[min(len(s["artists"]), 10)] += 1
        starts[s["start"].hour] += 1
        titles = Counter(e["uri"] for e in ev)
        top_share = max(s["artists"].values()) / sum(s["artists"].values())
        if max(titles.values()) >= 3:
            k = "loop"
        elif len(s["artists"]) >= 6:
            k = "wanderer"
        elif top_share >= 0.7 and len(ev) >= 3:
            k = "focus"
        elif span < 10:
            k = "quick"
        else:
            k = "steady"
        pattern[id(s)] = k
    edges = [0, 5, 15, 30, 60, 120, 240, 100000]
    dur = []
    for a, b in zip(edges[:-1], edges[1:]):
        dur.append({"minMinutes": a, "maxMinutes": b if b < 100000 else 1440, "count": sum(1 for x in spans if a <= x < b)})
    cnt = Counter(pattern.values())
    n = len(S)
    patterns = {k: {"count": cnt[k], "share": round(cnt[k] / n, 3)} for k in ("loop", "wanderer", "focus", "steady", "quick")}
    desc = {"loop": "A song comes back 3+ times", "wanderer": "6+ different artists", "focus": "70%+ of the time with one artist (3+ tracks)",
            "quick": "Under 10 minutes", "steady": "Everything in between"}
    for k in patterns:
        patterns[k]["description"] = desc[k]
    st_a, st_t = Counter(), Counter()
    stay = switch = 0
    for s in S:
        ev = s["listens"]
        st_a[ev[0]["artist"]] += 1
        st_t[(ev[0]["title"], ev[0]["artist"])] += 1
        for a, b in zip(ev, ev[1:]):
            if a["artist"] == b["artist"]:
                stay += 1
            else:
                switch += 1
    # Pfade
    def seq_of(s):
        tracks, idx, seq = [], {}, []
        for e in s["listens"]:
            if e["uri"] not in idx:
                idx[e["uri"]] = len(tracks)
                tracks.append({"t": e["title"], "a": D(e["artist"])})
            i = idx[e["uri"]]
            if seq and seq[-1][0] == i:
                seq[-1][1] += 1
            else:
                seq.append([i, 1])
        return tracks, seq

    def path(kind, label, s, note, cap=60):
        tracks, seq = seq_of(s)
        trunc = len(seq) > cap
        seq = seq[:cap]
        keep = sorted({i for i, _ in seq})
        remap = {o: k for k, o in enumerate(keep)}
        tracks = [tracks[i] for i in keep]
        seq = [[remap[i], c] for i, c in seq]
        artists_seq = [tracks[i]["a"] for i, _ in seq]
        return {"id": f"s-{kind}", "month": T.ym(s["start"]), "trackCount": len(s["listens"]), "distinctArtists": len(s["artists"]),
                "listeningMinutes": T.r1(sum(e["min"] for e in s["listens"])), "artistSequence": artists_seq,
                "kind": kind, "label": label, "note": note, "startHour": s["start"].hour, "tracks": tracks, "steps": seq, "truncated": trunc}
    cur = A["cur_year"]
    pool = [s for s in S if len(s["listens"]) >= 8]
    chosen = []
    def pick(kind, label, note, cond, key):
        c = [s for s in pool if cond(s)]
        if c:
            chosen.append(path(kind, label, max(c, key=key), note))
    rep = lambda s: max(Counter(e["uri"] for e in s["listens"]).values())
    pick("loop", "The loop", "One song kept coming back inside a single session.", lambda s: pattern[id(s)] == "loop" and len(s["listens"]) <= 80 and rep(s) <= 25, lambda s: (rep(s) >= 4, len(s["listens"])))
    pick("wanderer", "The wanderer", "Every few songs a new artist.", lambda s: pattern[id(s)] == "wanderer" and len(s["listens"]) <= 40, lambda s: len(s["artists"]) / len(s["listens"]) + 0.01 * len(s["listens"]))
    pick("focus", "The one-artist evening", "Almost everything from a single artist.", lambda s: pattern[id(s)] == "focus" and s["start"].year == cur and 20 <= len(s["listens"]) <= 70,
         lambda s: max(s["artists"].values()) / sum(s["artists"].values()) + len(s["listens"]) / 500)
    pick("night", "After midnight", "A session that began late at night.", lambda s: s["start"].hour in (22, 23, 0, 1, 2) and s["start"].year >= cur - 1 and 12 <= len(s["listens"]) <= 90, lambda s: len(s["listens"]))
    pick("morning", "The morning ritual", "A session that started before nine.", lambda s: 5 <= s["start"].hour <= 8 and s["start"].year >= cur - 1 and len(s["listens"]) <= 45, lambda s: len(s["listens"]))
    pick("recent", "The most recent long session", "The latest session with 15+ songs.", lambda s: len(s["listens"]) >= 15 and len(s["listens"]) <= 70, lambda s: s["start"])
    # Verteilungen je Gewohnheit (für das klickbare Sendepult in Welt 07)
    by = {}
    for k in patterns:
        sub = [s for s in S if pattern[id(s)] == k]
        sp = [(s["end"] - s["start"]).total_seconds() / 60 for s in sub]
        na = Counter(min(len(s["artists"]), 10) for s in sub)
        hs = [0] * 24
        sa, stt = Counter(), Counter()
        for s in sub:
            hs[s["start"].hour] += 1
            e0 = s["listens"][0]
            sa[e0["artist"]] += 1
            stt[(e0["title"], e0["artist"])] += 1
        by[k] = {"durationBins": [sum(1 for x in sp if a <= x < b) for a, b in zip(edges[:-1], edges[1:])],
                 "artistCountBins": [na[j] for j in range(1, 11)], "hourlySessionStarts": hs,
                 "startersArtists": [[D(a), c] for a, c in sa.most_common(5)],
                 "startersTracks": [[t, D(a), c] for (t, a), c in stt.most_common(3)],
                 "medianMinutes": round(float(np.median(sp)), 1) if sp else None}
    data = {
        "schemaVersion": 1,
        "provenance": provenance(A, "Sessions group recorded plays whose pause to the previous play is at most 30 minutes; start = ts - ms_played.",
                                  ["Session boundaries depend on the 30 minute threshold; a different threshold would change counts.",
                                   "Only a few illustrative sessions are published as paths; their track titles are personal and should be reviewed."]),
        "sceneId": "sessions",
        "method": {"gapThresholdMinutes": 30, "timestampField": "ts", "timestampSemantics": "playback_end", "durationField": "ms_played",
                   "policy": "Session = plays with at most 30 minutes between the previous play's end and this play's start; sessions need at least one listen of 30 s or more. Artist counts above 9 are grouped as 10."},
        "distributions": {"durationBins": dur, "artistCountBins": [{"artistCount": k, "sessions": nart[k]} for k in range(1, 11)]},
        "hourlySessionStarts": starts,
        "pathways": chosen,
        "sessionCount": n,
        "patterns": patterns,
        "byPattern": by,
        "starters": {"artists": [[D(a), c] for a, c in st_a.most_common(8)], "tracks": [[t, D(a), c] for (t, a), c in st_t.most_common(8)]},
        "stayRate": round(stay / (stay + switch), 3) if stay + switch else None,
        "medianMinutes": round(float(np.median(spans)), 1),
        "longestMinutes": round(float(max(spans)), 1),
    }
    data["directory"] = dict(sorted(D.used.items()))
    return data


def build_reveal(A, raye):
    cur = A["cur_year"]
    y = A["art_year"][cur]
    rank = 1 + sum(1 for v in y.values() if v > y[FOCUS])
    top3 = y.most_common(5)
    morning = sum(A["hours_end_cur"].get(h, (0, 0))[0] for h in range(7, 17))
    evening = sum(A["hours_end_cur"].get(h, (0, 0))[0] for h in range(17, 23))
    mp = raye["matchedPeriod"]
    s_prev, s_now = mp[str(cur - 1)], mp[str(cur)]
    last = A["coverage"][1]
    fmt = lambda x: f"{x:,.0f}".replace(",", ",")
    hyps = [
        {"id": "raye-top-three", "question": "RAYE in my top three?", "expected": "RAYE will be among my three most-listened-to artists in 2026, measured by total listening time.",
         "observed": f"RAYE ranks #{rank} in {cur} with about {fmt(y[FOCUS])} recorded minutes. Next: " + ", ".join([f"{n} ({fmt(m)})" for n, m in top3 if n != FOCUS][:3]) + ".",
         "outcome": "supported" if rank <= 3 else "contradicted", "evidenceDataset": "spotify-artist-minutes",
         "limitations": [f"History available through {last.strftime('%d %B %Y')}; {cur} is incomplete.", "Primary artist 'RAYE' only; features under other artists are not counted."],
         "metrics": {"rank": rank, "raye": T.r1(y[FOCUS]), "top": [[n, T.r1(m)] for n, m in top3]}, "testability": "full"},
        {"id": "more-music-in-daylight", "question": "More music in daylight?", "expected": "I will have spent more time listening to music in the morning & afternoon (07:00–16:00) than in the evening (17:00–22:00).",
         "observed": f"07:00–16:59 holds about {fmt(morning)} minutes against {fmt(evening)} for 17:00–22:59. Per clock hour: {morning / 10:,.0f} vs {evening / 6:,.0f} minutes.",
         "outcome": "supported" if morning / 10 > evening / 6 else "contradicted", "evidenceDataset": "spotify-hour-windows",
         "limitations": ["The two windows contain 10 and 6 clock hours; the per-hour comparison corrects for that.", "Minutes are assigned to the hour in which playback ended."],
         "metrics": {"morning": T.r1(morning), "evening": T.r1(evening), "morningPerHour": T.r1(morning / 10), "eveningPerHour": T.r1(evening / 6)}, "testability": "full"},
        {"id": "raye-share-grew", "question": "Did RAYE's share grow?", "expected": "RAYE's share of my total listening time will be higher in January–November 2026 than in January–November 2025.",
         "observed": f"In the matching period (1 Jan – {mp['to'][3:]}.{mp['to'][:2]}.), RAYE made up {s_prev['share'] * 100:.2f}% of my music minutes in {cur - 1} and {s_now['share'] * 100:.2f}% in {cur}.",
         "outcome": "supported" if s_now["share"] > s_prev["share"] else "contradicted", "evidenceDataset": "spotify-raye-share",
         "limitations": ["This is a matched-period comparison, not a full January–November result: the export ends before the end of November.", "Share = RAYE minutes / music-only minutes."],
         "metrics": {"prev": s_prev, "now": s_now, "to": mp["to"]}, "testability": "partial"},
    ]
    return {"schemaVersion": 1,
            "provenance": provenance(A, "Three original hypotheses written before the analysis, evaluated on the music-only Spotify history."),
            "sceneId": "expectation", "hypotheses": hyps, "closingQuestion": "What if my music remembers more than I do?"}


def build_rhythm_extras(A):
    D = Directory(A["aid"])
    names = ["winter", "spring", "summer", "autumn"]
    season_hours = {n: round_list(A["season_hours"][i], 2) for i, n in enumerate(names)}
    pulse = {m: round(v, 2) for m, v in A["season_months"].items()}
    month26 = []
    cur = A["cur_year"]
    for m in range(1, 13):
        k = f"{cur}-{m:02d}"
        if k in A["month_min"] and A["month_days"][k] >= 10:
            import calendar
            month26.append([m, round(A["month_min"][k] / calendar.monthrange(cur, m)[1], 2)])
    eh, eb = A["early_by_hour"], A["ev_by_hour"]
    hour_rate = [round(float(eh[h] / eb[h]), 3) if eb[h] >= 50 else None for h in range(24)]
    overall = float(eh.sum() / eb.sum())
    paradox = [{"title": p["title"], "artistId": D(p["artist"]), "events": p["events"], "earlyExits": p["early"], "listens": p["listens"],
                "earlyRate": round(p["rate"], 3), "years": p["years"]} for p in A["paradox"][:8]]
    return {
        "schemaVersion": 1,
        "provenance": provenance(A, "Minutes per calendar day (seasons, months) and share of plays under 30 s (early exits).",
                                  ["Seasons use complete years only (" + f"{A['full_years'][0]}–{A['full_years'][-1]}" + ").",
                                   "'Early exit' = under 30 s played. It approximates skipping; the export's own 'skipped' flag is incomplete."]),
        "sceneId": "rhythm-extras",
        "fullYears": A["full_years"],
        "seasonHours": season_hours,
        "monthPulse": pulse,
        "currentYearMonths": month26,
        "skips": {"definition": "Share of recorded plays shorter than 30 seconds.", "overall": round(overall, 3), "byHour": hour_rate},
        "skipParadox": {"definition": "Songs with 12+ plays, 40%+ early exits and 6+ full listens: skipped often, still chosen again.", "songs": paradox},
        "directory": dict(sorted(D.used.items())),
    }


def build_images(world_files):
    cache_path = os.path.join(HERE, ".artist_images_cache.json")
    cache = json.load(open(cache_path, encoding="utf-8")) if os.path.exists(cache_path) else {}
    dirs = {}
    for d in world_files.values():
        dirs.update(d.get("directory", {}))
    # Bereits vorhandene Bilder (z. B. von fetch_world_images.py) bleiben erhalten.
    prev_path = os.path.join(os.path.dirname(cache_path), "..", "src", "lib", "data", "worlds", "artist_images.json")
    prev = json.load(open(prev_path, encoding="utf-8")) if os.path.exists(prev_path) else {}
    merged = {i: (cache.get(n) or prev.get(i)) for i, n in sorted(dirs.items()) if cache.get(n) or prev.get(i)}
    return merged, [n for i, n in dirs.items() if i not in merged]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--out", default=os.path.join(HERE, "..", "src", "lib", "data", "worlds"))
    args = ap.parse_args()
    events, q, h = T.load_events(args.source)
    print("Regelwerk angewendet:", {k: v for k, v in q.items() if not k.startswith("_")})
    A = T.analyse(events, q, h)
    out = {}
    out["gravity"] = build_gravity(A)
    out["eras"] = build_eras(A)
    out["returning"] = build_returning(A)
    out["raye"] = build_raye(A)
    out["raye"]["albums"] = build_raye_albums(events)
    out["raye"]["moments"] = build_raye_moments(events)
    out["raye"]["concert"].update({"date": "2026-01-24", "note": "Date from the photo metadata of my own concert photos. Memory marker, not recorded data."})
    out["sessions"] = build_sessions(A)
    out["reveal"] = build_reveal(A, out["raye"])
    out["rhythm_extras"] = build_rhythm_extras(A)
    os.makedirs(args.out, exist_ok=True)
    for name, data in out.items():
        path = os.path.join(args.out, f"{name}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        print(f"{name}.json  {os.path.getsize(path) / 1024:.0f} KB")
    images, missing = build_images(out)
    with open(os.path.join(args.out, "artist_images.json"), "w", encoding="utf-8") as f:
        json.dump(images, f, ensure_ascii=False, separators=(",", ":"))
    print(f"artist_images.json  {len(images)} Bilder; {len(missing)} Künstler ohne Bild (-> Initialen-Kachel). Bilder holen: python3 scripts/fetch_world_images.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
