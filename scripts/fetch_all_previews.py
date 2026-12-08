#!/usr/bin/env python3
"""
Holt für ALLE Songs, die auf der Website vorkommen, eine 30-s-Hörprobe (iTunes Search API, kein Schlüssel nötig) und speichert sie in
src/lib/data/worlds/previews_all.json  { "<titel normalisiert>|<artist normalisiert>": {title, artist, url} | null }

Aufruf (im Projektordner):   python3 scripts/fetch_all_previews.py
- Läuft mit Pausen (iTunes begrenzt Anfragen), ca. 5–15 Minuten (mit --retry pro Song bis zu 3 Stores: DE, US, GB), und kann jederzeit mit Strg+C abgebrochen und neu gestartet werden:
  bereits gefundene Songs werden übersprungen. Mit --retry werden auch frühere Nicht-Treffer erneut versucht.
- NEU: Findet Apple nichts, fragt das Skript Deezer. Schnell nur für die bisherigen Nicht-Treffer:  python3 scripts/fetch_all_previews.py --retry --deezer-only
- Bevorzugt die Original-Version (keine Acoustic-/Live-/Remix-/Sped-up-Fassung), wenn der gesuchte Titel keine solche Angabe trägt.
"""
import json, os, re, sys, time, glob, urllib.parse, urllib.request, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); WD = os.path.join(ROOT, "src/lib/data/worlds")
# gleiche Netzwerk-/Zertifikatslogik wie fetch_previews.py (löst SSL-Fehler auf dem Mac)
_sp = importlib.util.spec_from_file_location("hourly", os.path.join(HERE, "export_hourly_top_tracks.py"))
hourly = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(hourly)
OUT = os.path.join(WD, "previews_all.json")
VERS = re.compile(r"acoustic|live|remix|sped|slowed|instrumental|karaoke|cover|version|edit|mix\b", re.I)

def norm(s): return re.sub(r"[^a-z0-9]+", " ", re.sub(r"[.'’]", "", re.sub(r"\(.*?\)|\[.*?\]|- .*remaster.*", "", (s or "").lower()))).strip()
def clean(s): return re.sub(r"\s+", " ", re.sub(r"\(.*?\)|\[.*?\]", "", s or "")).strip()

def collect():
    pairs = {}
    def add(t, a):
        if t and a: pairs.setdefault(norm(t) + "|" + norm(a), (t, a))
    for f in glob.glob(os.path.join(WD, "*.json")):
        if os.path.basename(f).startswith("previews") or "covers" in f: continue
        try: data = json.load(open(f, encoding="utf-8"))
        except Exception: continue
        d = {}
        def gather(o):
            if isinstance(o, dict):
                if isinstance(o.get("directory"), dict): d.update({k: v for k, v in o["directory"].items() if isinstance(v, str)})
                for v in o.values(): gather(v)
            elif isinstance(o, list):
                for v in o: gather(v)
        gather(data)
        name = lambda i: d.get(i, i.replace("-", " ").title() if isinstance(i, str) else i)
        def walk(o):
            if isinstance(o, dict):
                t = o.get("title") or o.get("t") or o.get("track") if isinstance(o.get("title") or o.get("t") or o.get("track"), str) else None
                a = o.get("artist") if isinstance(o.get("artist"), str) else (name(o["artistId"]) if isinstance(o.get("artistId"), str) else (name(o["a"]) if isinstance(o.get("a"), str) else None))
                if t and a: add(t, a)
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(data)
        if os.path.basename(f) == "raye.json":
            for k in ("topTracks",):
                for x in data.get(k, []): add(x.get("title"), "RAYE")
            fo = data.get("firstObserved")
            if fo: add(fo.get("title"), "RAYE")
    try:
        h = json.load(open(os.path.join(ROOT, "src/lib/data/hourly_top_tracks.json")))
        for lst in h.values():
            for x in lst:
                add(x.get("track"), x.get("artist"))
                for y in x.get("artists", []): add(y.get("track"), y.get("artist"))
    except Exception: pass
    for fn in glob.glob(os.path.join(WD, "previews.json")):
        for k, v in json.load(open(fn, encoding="utf-8")).items(): pass
    return list(pairs.items())

_err_shown = False
def get(url):
    global _err_shown
    for i in range(4):
        try:
            return json.loads(hourly.http_get(url)).get("results", [])
        except Exception as e:
            if not _err_shown: print("  Netzfehler:", repr(e)); _err_shown = True
            time.sleep(2 + 3 * i)
    return None

_artist_cache = {}
def base(tn): return norm(re.sub(r"\s*[\(\[].*$|\s+[-–—]\s+.*$", "", tn or ""))   # "Wild Ones (feat. Sia)" / "Song - Live" -> "wild ones"/"song"

def choose(res, title, artist):
    a0 = norm(artist).split(" ")[0]; w = norm(title); want_v = bool(VERS.search(title))
    ok = [x for x in res if x.get("previewUrl") and a0 in norm(x.get("artistName"))]
    cands = []
    for i, x in enumerate(ok):
        tn = x.get("trackName", "")
        if norm(tn) != w and base(tn) != w: continue            # nur exakt dieser Titel (kein "Genesis pt. iii" für "pt. ii", kein "Ego Vincere" für "Ego")
        cands.append(((0 if (want_v or not VERS.search(tn)) else 1), (0 if tn.lower().strip() == title.lower().strip() else 1), i, x))
    cands.sort(key=lambda z: z[:3])
    return cands[0][3] if cands else None

def deezer(title, artist):
    """Zweite Quelle für Songs, die Apple nicht hat: Deezer (öffentliche Suche, 30-s-Probe, kein Schlüssel)."""
    seen = []
    for q in (f'artist:"{artist}" track:"{clean(title)}"', f"{clean(title)} {artist}", f"{re.sub(r'[.]', ' ', clean(title))} {artist}"):
        try: r = json.loads(hourly.http_get("https://api.deezer.com/search?" + urllib.parse.urlencode({"q": q, "limit": 25}))).get("data", [])
        except Exception as e: print("  Deezer-Fehler:", repr(e)[:80]); return None
        time.sleep(.35); seen += r
        res = [{"trackName": x.get("title", ""), "artistName": (x.get("artist") or {}).get("name", ""), "previewUrl": x.get("preview")} for x in seen]
        x = choose(res, title, artist)
        if x: return {"title": x["trackName"], "artist": x["artistName"], "url": x["previewUrl"]}
    return None

COUNTRIES = ("DE", "US", "GB")   # manche Songs haben nur in einem Store eine Hörprobe

def find(title, artist):
    if "--deezer-only" in sys.argv: return deezer(title, artist) or None
    for cc in COUNTRIES:
        res = []
        for term in (f"{clean(title)} {artist}", clean(title), re.sub(r"[.]", " ", clean(title)) + " " + artist):
            r = get("https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": term, "entity": "song", "limit": 30, "country": cc}))
            time.sleep(.6)
            if r is None: return "ERR"
            res += r
            x = choose(res, title, artist)
            if x: return {"title": x["trackName"], "artist": x["artistName"], "url": x["previewUrl"]}
        # Alle Songs des Artists in diesem Store (bis 200), einmal pro Artist und Store geladen
        ck = (cc, artist)
        if ck not in _artist_cache:
            r = get("https://itunes.apple.com/search?" + urllib.parse.urlencode({"term": artist, "entity": "song", "attribute": "artistTerm", "limit": 200, "country": cc}))
            time.sleep(.6); _artist_cache[ck] = r
        if _artist_cache[ck] is None: return "ERR"
        x = choose(_artist_cache[ck], title, artist)
        if x: return {"title": x["trackName"], "artist": x["artistName"], "url": x["previewUrl"]}
    return deezer(title, artist) or None

def main():
    out = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    retry = "--retry" in sys.argv; pairs = collect()
    for k in [k for k, v in out.items() if v and not v.get("original") and norm(v["title"]) != k.split("|")[0] and base(v["title"]) != k.split("|")[0]]: del out[k]   # frühere Fehltreffer verwerfen
    todo = [(k, t, a) for k, (t, a) in pairs if k not in out or (retry and out[k] is None)]
    print(f"{len(pairs)} Songs auf der Website, {len(todo)} noch zu holen.")
    miss = []
    todo = [x for x in todo if True]
    for n, (k, t, a) in enumerate(todo, 1):
        try:
            r = find(t, a)
            if r == "ERR": print(f"  [{n}/{len(todo)}] Netzfehler bei {t} – {a}, später mit --retry erneut"); continue
            out[k] = r
            if not r: miss.append(f"{t} – {a}")
            print(f"  [{n}/{len(todo)}] {'OK  ' if r else 'fehlt'} {t} – {a}")
        except KeyboardInterrupt: break
        if n % 20 == 0: json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
    # Fassungen ohne eigene Probe (Remix, Live, Sped Up, Radio Edit …): Probe des Originals nehmen (gleicher Song, gleicher Artist)
    pt = {k: (t, a) for k, (t, a) in pairs}; fb = 0
    for k, v in list(out.items()):
        if v or k not in pt: continue
        t, a = pt[k]; bt = re.sub(r"\s*[\(\[].*$|\s+[-–—]\s+.*$", "", t).strip()
        if not bt or norm(bt) == norm(t): continue
        bk = norm(bt) + "|" + norm(a)
        r = out.get(bk) or (find(bt, a) if bk not in out else None)
        if r and r != "ERR": out[bk] = out.get(bk) or r; out[k] = dict(r, original=True); fb += 1; print(f"  Original statt Fassung: {t} -> {r['title']}")
    if fb: print(f"{fb} Fassungen nutzen jetzt die Probe des Originals.")
    json.dump(out, open(OUT, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"Gespeichert: {sum(1 for v in out.values() if v)} Hörproben, {sum(1 for v in out.values() if not v)} ohne Treffer -> {OUT}")
    miss = [f"{pt[k][0]} – {pt[k][1]}" for k, v in out.items() if not v and k in pt]
    if miss:
        open(os.path.join(ROOT, "previews_missing.txt"), "w", encoding="utf-8").write("\n".join(miss))
        print(f"Ohne Treffer: {len(miss)} (komplette Liste in previews_missing.txt). Die ersten 40:\n  " + "\n  ".join(miss[:40]))

if __name__ == "__main__":
    main()
