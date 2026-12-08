#!/usr/bin/env python3
"""
Bestimmt für jede Hörprobe die Schlag-Zeitpunkte (Bass-Energie, Peaks) und speichert sie in src/lib/data/worlds/beats.json
{ "<previewUrl>": [Sekunden, …] }. Die Website pulsiert damit exakt im Beat des gerade laufenden Songs – ohne dass der Browser
die Audiodatei auslesen müsste (das erlauben die Anbieter nicht).

    python3 scripts/analyse_beats.py            (im Projektordner; ca. 10–25 Minuten, jederzeit mit Strg+C abbrechbar, macht beim Neustart weiter)
Braucht nur Python 3 und auf dem Mac das eingebaute `afconvert` (oder ffmpeg, falls installiert). Keine Pakete nötig.
"""
import json, os, sys, time, glob, urllib.parse, urllib.error, array, math, wave, subprocess, tempfile, shutil, urllib.request, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); WD = os.path.join(ROOT, "src/lib/data/worlds")
OUT = os.path.join(WD, "beats.json"); SR = 11025

def beats_from_wav(path):
    w = wave.open(path); n = w.getnframes(); a = array.array("h"); a.frombytes(w.readframes(n)); sr = w.getframerate(); w.close()
    hop = int(sr * .02); frames = len(a) // hop; k = 1 - math.exp(-2 * math.pi * 150 / sr); lp = 0.0; env = []
    for i in range(frames):                                   # Tiefpass ~150 Hz (Kick/Bass), dann Energie je 20 ms
        e = 0.0
        for j in range(i * hop, (i + 1) * hop):
            lp += k * (a[j] / 32768 - lp); e += lp * lp
        env.append(math.sqrt(e / hop))
    flux = [max(0.0, env[i] - env[i - 1]) if i else 0.0 for i in range(frames)]; beats = []
    for i in range(3, frames - 3):
        lo, hi = max(0, i - 25), min(frames, i + 25); m = sum(flux[lo:hi]) / (hi - lo)
        if flux[i] > m * 1.8 + 1e-4 and flux[i] >= flux[i - 1] and flux[i] >= flux[i + 1] and (not beats or (i - beats[-1]) * .02 > .27): beats.append(i)
    return [round(i * .02, 2) for i in beats]

def to_wav(src, dst):
    if shutil.which("afconvert"): cmd = ["afconvert", "-f", "WAVE", "-d", f"LEI16@{SR}", "-c", "1", src, dst]
    elif shutil.which("ffmpeg"): cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", str(SR), dst]
    else: sys.exit("Weder afconvert (macOS) noch ffmpeg gefunden.")
    subprocess.run(cmd, check=True, capture_output=True)

def main():
    _sp = importlib.util.spec_from_file_location("hourly", os.path.join(HERE, "export_hourly_top_tracks.py")); hourly = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(hourly)
    urls = set(); meta = {}
    for f in ("previews_all.json", "previews.json"):
        p = os.path.join(WD, f)
        if os.path.exists(p):
            for v in json.load(open(p, encoding="utf-8")).values():
                if isinstance(v, dict) and v.get("url"): urls.add(v["url"]); meta[v["url"]] = (v.get("title", ""), v.get("artist", ""))
    out = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    todo = sorted(u for u in urls if u not in out); print(f"{len(urls)} Hörproben, {len(todo)} noch zu analysieren.")
    tmp = tempfile.mkdtemp()
    for n, u in enumerate(todo, 1):
        try:
            ext = ".mp3" if "dzcdn" in u or u.split("?")[0].endswith(".mp3") else ".m4a"; src = os.path.join(tmp, "a" + ext); dst = os.path.join(tmp, "a.wav")
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            for attempt in range(3):   # Deezer begrenzt zu schnelle Abrufe (403): bis zu 3 Versuche mit wachsender Pause, ab dem 2. mit frischer Adresse
                try:
                    link = u
                    if attempt:
                        t, a = meta.get(u, ("", "")); q = urllib.parse.urlencode({"q": f'artist:"{a}" track:"{t}"', "limit": 15})
                        d = json.loads(hourly.http_get("https://api.deezer.com/search?" + q)).get("data", [])
                        hit = next((x for x in d if x.get("preview") and x.get("title") == t), None); link = hit["preview"] if hit else u
                    with urllib.request.urlopen(urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0"}), timeout=25, context=hourly.ssl_context()) as r: open(src, "wb").write(r.read())
                    break
                except urllib.error.HTTPError as e:
                    if e.code != 403 or "dzcdn" not in u or attempt == 2: raise
                    time.sleep(3 * (attempt + 1))
            to_wav(src, dst); out[u] = beats_from_wav(dst); print(f"  [{n}/{len(todo)}] {len(out[u])} Schläge")
        except KeyboardInterrupt: break
        except Exception as e: print(f"  [{n}/{len(todo)}] Fehler: {repr(e)[:90]}")
        if n % 25 == 0: json.dump(out, open(OUT, "w"), separators=(",", ":"))
    json.dump(out, open(OUT, "w"), separators=(",", ":")); print(f"Gespeichert: {len(out)} Songs -> {OUT}"); shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--test": print(beats_from_wav(sys.argv[2]))
    else: main()
