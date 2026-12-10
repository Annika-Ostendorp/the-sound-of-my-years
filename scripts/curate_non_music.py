#!/usr/bin/env python3
"""
Entfernt alles, was keine eigene Musik ist (Comedy, Hörspiele/Hörbücher, Naturgeräusche, Schlaf-/Meditations- und Stock-Musik),
aus den Daten der Website. Läuft idempotent (mehrfach ausführbar). Die Liste NON_MUSIC unten ist anpassbar (Artist-IDs).
    python3 scripts/curate_non_music.py
Hinweis: Gesamtsummen (Minuten, Plays) bleiben unverändert; sie werden beim nächsten Export mit demselben Filter neu berechnet.
"""
import json, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); WD = os.path.join(ROOT, "src/lib/data/worlds")
NON_MUSIC = {
    # Comedy / Kabarett
    "eckart-von-hirschhausen", "dr-eckart-von-hirschhausen", "mario-barth", "barth", "chris-tall", "paul-panzer", "michael-mittermeier",
    "markus-krebs", "willy-astor",
    # Hörspiele / Kinderaudio
    "pittiplatsch", "deepwater-audioplays", "nomi-tales", "harmony-tales", "lucky-luke", "kinderchor-gemeinsam",
    # Naturgeräusche, Schlaf, Meditation
    "regengeraeusche-zum-einschlafen-franco-rodewig", "regengeraeusche-zur-entspannung-helge-patt", "einschlafmusik-fuer-dich",
    "schlafmusik", "ruhe-im-kopf", "meditative-lounge-music", "mandala-dreams",
    # Stock-/Hintergrundmusik
    "lofi-fruits-music", "jazz-fruits-music", "chill-fruits-music", "dance-fruits-music", "study-fruits-music", "tabata-songs",
    "music-factory", "music-for-u",
}
ID_KEYS = ("id", "artistId", "a", "artist")

def bad_item(x):
    if isinstance(x, str): return x in NON_MUSIC
    if isinstance(x, list) and x and isinstance(x[0], str): return x[0] in NON_MUSIC
    if isinstance(x, dict): return any(isinstance(x.get(k), str) and x[k] in NON_MUSIC for k in ID_KEYS)
    return False

removed = 0
def clean(o):
    global removed
    if isinstance(o, dict):
        for k in list(o):
            if k in NON_MUSIC or (isinstance(k, str) and "|" in k and k.split("|")[-1] in NON_MUSIC): del o[k]; removed += 1; continue
            if k in ("directory", "images"): continue
            o[k] = clean(o[k])
        return o
    if isinstance(o, list):
        keep = []
        for x in o:
            if bad_item(x): removed += 1; continue
            keep.append(clean(x))
        if keep and all(isinstance(x, dict) and "rank" in x for x in keep):
            for i, x in enumerate(keep, 1): x["rank"] = i
        return keep
    return o

def clean_sessions_by_year(d):
    """Sessions bestehen aus Songliste + Schritten (Index, n): Songs entfernen und Indizes neu setzen; reine Stock-Musik-Sessions entfallen."""
    global removed
    for y, ss in d["byYear"].items():
        out = []
        for s in ss:
            bad = [t for t in s["tracks"] if t.get("a") in NON_MUSIC]
            if not bad: out.append(s); continue
            if len(bad) / max(1, len(s["tracks"])) > .25: removed += 1; continue   # überwiegend Nicht-Musik → Session entfällt
            idx = {}; tr = []
            for i, t in enumerate(s["tracks"]):
                if t.get("a") not in NON_MUSIC: idx[i] = len(tr); tr.append(t)
            s["steps"] = [[idx[st[0]]] + st[1:] for st in s["steps"] if st[0] in idx]
            s["tracks"] = tr; s["trackCount"] = len(tr); removed += len(bad); out.append(s)
        d["byYear"][y] = out
    return d

for f in sorted(glob.glob(os.path.join(WD, "*.json"))):
    name = os.path.basename(f)
    if name.startswith("previews") or "covers" in name or name in ("artist_images.json", "artist_instruments.json"): continue
    d = json.load(open(f, encoding="utf-8")); before = removed
    d = clean_sessions_by_year(d) if name == "sessions_by_year.json" else d
    d = clean(d)
    if removed != before:
        json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(f"  {name}: {removed - before} Einträge entfernt")
hp = os.path.join(ROOT, "src/lib/data/hourly_top_tracks.json")
d = json.load(open(hp, encoding="utf-8")); b = removed; d = clean(d)
if removed != b: json.dump(d, open(hp, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print("  hourly_top_tracks.json:", removed - b)
print("Fertig:", removed, "Einträge entfernt.")
