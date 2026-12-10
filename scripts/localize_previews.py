#!/usr/bin/env python3
"""
Legt die Hörproben der Deezer-Songs (deren Links ablaufen) als Datei im Projekt ab: public/previews/<id>.mp3
und schreibt in previews_all.json statt des Deezer-Links den lokalen Pfad "previews/<id>.mp3". Danach spielen diese Songs immer,
unabhängig von Deezer, und die Beats werden gleich aus der Datei berechnet (beats.json).

    python3 scripts/localize_previews.py            (ca. 5–15 Minuten, Strg+C möglich, macht beim Neustart weiter)
Apple-Links bleiben unverändert (dauerhaft). Hörspiele/Fokus-Musik werden übersprungen.
Hinweis: Es sind 30-Sekunden-Ausschnitte (je ca. 0,5 MB). Sie gehören den Rechteinhabern; für ein nichtkommerzielles Studienprojekt mit
Quellenangabe ist das üblich, für eine öffentliche Veröffentlichung wäre eine Lizenz nötig.
"""
import os, sys, json, re, time, hashlib, shutil, tempfile, urllib.request, urllib.parse, urllib.error, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def load(name):
    sp = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + ".py")); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
fp = load("fetch_all_previews"); ab = load("analyse_beats"); hourly = fp.hourly
DIR = os.path.join(ROOT, "public/previews"); os.makedirs(DIR, exist_ok=True)
AUDIOBOOK = re.compile(r"hanni und nanni|die drei !!!|ponyhof|\belena\b|nele neuhaus|lisa & fiona|zeitdetektive|detective constable|5 geschwister|kati & azuro|erin hunter|brainy|zenliferelax", re.I)

def fetch(url, k, v):
    for attempt in range(4):
        link = url
        try:
            if attempt:   # frische Adresse über Titel + Artist
                q = urllib.parse.urlencode({"q": f'artist:"{v["artist"]}" track:"{v["title"]}"', "limit": 15})
                d = json.loads(hourly.http_get("https://api.deezer.com/search?" + q)).get("data", [])
                hit = next((x for x in d if x.get("preview") and x.get("title") == v["title"]), None); link = hit["preview"] if hit else url
            with urllib.request.urlopen(urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0"}), timeout=25, context=hourly.ssl_context()) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (403, 404): raise
            time.sleep(3 * (attempt + 1))
    raise RuntimeError("nicht erreichbar")

def main():
    out = json.load(open(fp.OUT, encoding="utf-8")); beats_p = ab.OUT; beats = json.load(open(beats_p, encoding="utf-8")) if os.path.exists(beats_p) else {}
    todo = [(k, v) for k, v in out.items() if isinstance(v, dict) and v.get("url") and "dzcdn" in v["url"] and not AUDIOBOOK.search(v.get("artist", ""))]
    print(f"{len(todo)} Deezer-Songs zu sichern."); tmp = tempfile.mkdtemp(); ok = 0
    for n, (k, v) in enumerate(todo, 1):
        name = "previews/" + hashlib.sha1(k.encode()).hexdigest()[:12] + ".mp3"; path = os.path.join(ROOT, "public", name)
        try:
            if not os.path.exists(path): open(path, "wb").write(fetch(v["url"], k, v)); time.sleep(.4)
            if name not in beats:
                dst = os.path.join(tmp, "a.wav"); ab.to_wav(path, dst); beats[name] = ab.beats_from_wav(dst)
            old = v["url"]; v["url"] = name; v.pop("dz", None); ok += 1; print(f"  [{n}/{len(todo)}] OK  {v['title']} – {v['artist']}")
        except KeyboardInterrupt: break
        except Exception as e:
            if os.path.exists(path) and os.path.getsize(path) < 1000: os.remove(path)
            print(f"  [{n}/{len(todo)}] FEHLT {v['title']} – {v['artist']}: {repr(e)[:70]}")
        if n % 20 == 0: json.dump(out, open(fp.OUT, "w", encoding="utf-8"), ensure_ascii=False); json.dump(beats, open(beats_p, "w"), separators=(",", ":"))
    json.dump(out, open(fp.OUT, "w", encoding="utf-8"), ensure_ascii=False); json.dump(beats, open(beats_p, "w"), separators=(",", ":"))
    shutil.rmtree(tmp, ignore_errors=True)
    mb = sum(os.path.getsize(os.path.join(DIR, f)) for f in os.listdir(DIR)) / 1e6
    print(f"Gesichert: {ok} von {len(todo)}. public/previews/ ist jetzt {mb:.0f} MB groß.")

if __name__ == "__main__": main()
