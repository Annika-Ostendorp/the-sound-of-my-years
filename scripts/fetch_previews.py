#!/usr/bin/env python3
"""
Holt je Welt eine 30-Sekunden-Hörprobe (der passende Song zum Thema der Welt) über die öffentliche iTunes Search API.
Spotify liefert seit Ende 2024 für neue Apps keine preview_url mehr, deshalb kommt die Probe von Apple (kein Schlüssel nötig).

Aufruf (im Projektordner):
  python3 scripts/fetch_previews.py        (kein Datenordner nötig, die Songs stehen in PICKS)

Welcher Song pro Welt (aus deinen Daten gewählt, in PICKS unten änderbar; picks() ist die Berechnung dahinter):
  rhythm      meistgehörter Song um 17:00 (deine lauteste Stunde), nicht von RAYE
  gravity     der Artist, der neben RAYE am stärksten kreist, mit seinem meistgehörten Song
  eras        meistgehörter Song des Künstlers, der die erste Ära anführt, in dieser Ära
  returning   Song mit der längsten Stille vor dem Comeback
  raye        RAYE, Song Nr. 2
  rabbit      am häufigsten wiederholter Song der Loop-Session 2026, nicht von RAYE
  <welt>:entry  zweiter, anderer Song für den Eintritt jeder Welt (PICKS_ENTRY)
  expectation Überraschung abseits von RAYE: Felicia Lu, sonst Agnes, sonst Michael Jackson

Ergebnis: src/lib/data/worlds/previews.json  { weltId: { title, artist, url, cover } }
Es werden nur Links gespeichert, keine Audiodaten.
"""
import json, os, sys, glob, re, urllib.parse, importlib.util
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); WD = os.path.join(ROOT, "src/lib/data/worlds")
sp = importlib.util.spec_from_file_location("hourly", os.path.join(HERE, "export_hourly_top_tracks.py"))
hourly = importlib.util.module_from_spec(sp); sp.loader.exec_module(hourly)

# Die gewählten Songs (aus deiner History berechnet, Stand 04.12.2026). Frei änderbar: ("Songtitel", "Artist").
PICKS = {
    "rhythm":      ("Mixer", "Amber Mark"),                       # Sept-2025-Dauerschleife
    "gravity":     ("I Just Don't Know You Yet", "Absolutely"),   # Nr. 1 neben RAYE
    "eras":        ("Too Much", "Dove Cameron"),                  # Leaderin der ersten Ära ("It's Goin' Down" hat bei Apple keine Probe)
    "returning":   ("Something Just Like This", "The Chainsmokers"),  # längste Stille vor dem Comeback
    "raye":        ("WHERE IS MY HUSBAND!", "RAYE"),
    "rabbit":      ("Blame Game", "Amma"),           # meistwiederholt in der Loop-Session 2026 (außer RAYE)
    "expectation": ("TRIGGER", "Agnes"),           # Überraschung abseits von RAYE
}

# Eintritts-Hörproben je Welt (andere Songs als die Türkarten oben). Schlüssel in previews.json: "<welt>:entry".
PICKS_ENTRY = {
    "rhythm":      ("Click Clack Symphony. (feat. Hans Zimmer)", "RAYE"),  # dein Morgen- und Mittagssong
    "gravity":     ("Here Comes The Night", "Agnes"),
    "eras":        ("Overdrive", "Maggie Rogers"),                # Ära 06, ab Jan 2024
    "returning":   ("Eastside", "benny blanco"),                  # Comeback-Song (Labrinth "When I R.I.P." fehlt bei Apple)
    "raye":        ("I Will Overcome.", "RAYE"),
    "rabbit":      ("Champion", "BLACKPINK"),
    "expectation": ("Merry Go Round", "BTS"),
}

def load(n): return json.load(open(os.path.join(WD, n), encoding="utf-8"))
def norm(s): return re.sub(r"[^a-z0-9]+", " ", re.sub(r"[.'’]", "", re.sub(r"\(.*?\)|\[.*?\]|- .*remaster.*", "", (s or "").lower()))).strip()

def history(folder):
    rows = []
    for f in sorted(glob.glob(os.path.join(folder, "**", "Streaming_History_Audio_*.json"), recursive=True)):
        for r in json.load(open(f, encoding="utf-8")):
            if r.get("master_metadata_track_name"): rows.append(r)
    if not rows: sys.exit("Keine Streaming_History_Audio_*.json in " + folder)
    return rows

def top_track(rows, artist, start=None, end=None):
    c = Counter()
    for r in rows:
        if norm(r.get("master_metadata_album_artist_name")) != norm(artist): continue
        m = (r.get("ts") or "")[:7]
        if start and m < start: continue
        if end and m > end: continue
        c[r["master_metadata_track_name"]] += r.get("ms_played", 0)
    return c.most_common(1)[0][0] if c else None

def picks(rows):
    """Absichtlich unterschiedliche Künstler:innen pro Welt. Künstler:innen-Namen unten in WUNSCH ändern, falls gewünscht."""
    d = {}
    for fn in ("gravity", "eras", "returning", "raye", "sessions", "sessions_by_year", "rhythm_extras"): d.update(load(fn + ".json")["directory"])
    name = lambda i: d.get(i, i)
    raye = load("raye.json")["topTracks"]; out = {}
    # rhythm: lauteste Stunde (17:00), aber ein anderer Artist als RAYE: der erste weitere Artist dieser Stunde
    h17 = next((x for x in json.load(open(os.path.join(ROOT, "src/lib/data/hourly_top_tracks.json")))["ALL"] if x["hour"] == 17), None)
    if h17:
        alt = next((a for a in h17.get("artists", []) if norm(a.get("artist")) != "raye" and a.get("track")), None)
        out["rhythm"] = (alt["track"], alt["artist"]) if alt else (h17["track"], h17["artist"])
    # gravity: der Artist, der am stärksten neben RAYE kreist (Nr. 2), mit seinem meistgehörten Song
    arts = load("gravity.json")["artists"]
    second = next((a for a in arts if norm(a.get("name") or name(a.get("id"))) != "raye"), None)
    if second:
        n2 = second.get("name") or name(second.get("id")); t = top_track(rows, n2)
        if t: out["gravity"] = (t, n2)
    e1 = load("eras.json")["eras"][0]; lead = name(e1["top"][0][0]); t = top_track(rows, lead, e1["from"], e1["to"])
    if t: out["eras"] = (t, lead)
    rt = max(load("returning.json")["tracks"], key=lambda x: x["gapDays"])["track"]; out["returning"] = (rt["title"], name(rt["artistId"]))
    out["raye"] = (raye[1]["title"], "RAYE")
    ses = load("sessions_by_year.json")["byYear"]["2026"][0]; cnt = Counter(ti for ti, n in ses["steps"])
    used = {norm(a) for _, a in out.values()}
    cand = ([(c, ti) for ti, c in cnt.items() if norm(name(ses["tracks"][ti]["a"])) not in used | {"raye"}]
            or [(c, ti) for ti, c in cnt.items() if ses["tracks"][ti]["a"] != "raye"] or [(c, ti) for ti, c in cnt.items()])
    tr = ses["tracks"][max(cand)[1]]; out["rabbit"] = (tr["t"], name(tr["a"]))
    # expectation: eine Überraschung abseits von RAYE: erste Wahl aus dieser Liste, die in deiner History vorkommt
    for wish in ("Felicia Lu", "Agnes", "Michael Jackson"):
        t = top_track(rows, wish)
        if t: out["expectation"] = (t, wish); break
    return out

def itunes(title, artist):
    seen, res = set(), []
    for term in (f"{title} {artist}", f"{artist} {title}", title, f"{title.replace('.', '')} {artist}"):
        q = urllib.parse.urlencode({"term": term, "entity": "song", "limit": 25, "country": "DE"})
        for r in json.loads(hourly.http_get("https://itunes.apple.com/search?" + q)).get("results", []):
            if r.get("trackId") not in seen: seen.add(r.get("trackId")); res.append(r)
    # Zusatz: alle Songs des Artists (bis 200), falls der Titel in der normalen Suche nicht oben steht
    q = urllib.parse.urlencode({"term": artist, "entity": "song", "attribute": "artistTerm", "limit": 200, "country": "DE"})
    try:
        for r in json.loads(hourly.http_get("https://itunes.apple.com/search?" + q)).get("results", []):
            if r.get("trackId") not in seen: seen.add(r.get("trackId")); res.append(r)
    except Exception: pass
    ok = [r for r in res if r.get("previewUrl") and norm(artist) in norm(r.get("artistName"))]
    for r in ok:
        if norm(r.get("trackName")) == norm(title): return r
    for r in ok:
        if norm(r.get("trackName")).startswith(norm(title)): return r
    for r in ok:  # Titel enthalten (z. B. "It's Goin' Down - From ...")
        if norm(title) in norm(r.get("trackName")): return r
    print("     Kandidaten:", [(r.get("trackName"), r.get("artistName")) for r in res[:6]], "| passende Artists:", len(ok))
    return None  # lieber keine Probe als ein falscher Song

def main():
    out = {}
    allp = [(w, t, a) for w, (t, a) in PICKS.items()] + [(w + ":entry", t, a) for w, (t, a) in PICKS_ENTRY.items()]
    for wid, title, artist in allp:
        try: r = itunes(title, artist)
        except Exception as e: print(f"  {wid}: Fehler {e}"); continue
        if not r: print(f"  {wid}: keine Probe gefunden für {title} – {artist}"); continue
        out[wid] = {"title": r["trackName"], "artist": r["artistName"], "url": r["previewUrl"], "cover": r.get("artworkUrl100")}
        print(f"  {wid:18} {r['trackName']} – {r['artistName']}")
    json.dump(out, open(os.path.join(WD, "previews.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("Gespeichert:", len(out), "Hörproben -> src/lib/data/worlds/previews.json")

if __name__ == "__main__":
    main()
