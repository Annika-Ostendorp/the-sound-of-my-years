#!/usr/bin/env python3
"""
Prüft previews_all.json gegen die Songs der Website:
  1. Suchbegriffe (python3 scripts/audit_previews.py mascara rise "who says") zeigen, welche Probe zu einem Song gespeichert ist (Titel, Artist, Anbieter, Link erreichbar?).
  2. Ohne Begriffe: listet alle Songs, bei denen die gespeicherte Probe NICHT derselbe Titel ist (falscher Song / Fassung) und alle Songs ohne Probe.
Link-Test (--links) fragt je Link die ersten Bytes ab und meldet tote Links (403/404). Dauert einige Minuten.
"""
import sys, os, json, importlib.util, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("fp", os.path.join(HERE, "fetch_all_previews.py")); fp = importlib.util.module_from_spec(sp); sp.loader.exec_module(fp)
out = json.load(open(fp.OUT, encoding="utf-8")); pairs = dict(fp.collect()); args = [a for a in sys.argv[1:] if not a.startswith("--")]; links = "--links" in sys.argv

def alive(u):
    if not u.startswith("http"): return "lokal"
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Range": "bytes=0-1023"})
        with urllib.request.urlopen(req, timeout=15, context=fp.hourly.ssl_context()) as r: return f"ok ({r.status})"
    except urllib.error.HTTPError as e: return f"TOT ({e.code})"
    except Exception as e: return "Fehler " + repr(e)[:40]

def show(k, t, a):
    v = out.get(k); host = ("Deezer" if "dzcdn" in v["url"] else "Apple" if "apple" in v["url"] else "lokal") if v else "-"
    print(f"  {t} – {a}\n     -> " + (f'{v["title"]} – {v["artist"]} [{host}] ' + (alive(v["url"]) if links or args else "") + ("  (Original statt Fassung)" if v.get("original") else "") if v else "KEINE PROBE"))

if args:
    for term in args:
        print(f"== {term}")
        hits = [(k, t, a) for k, (t, a) in pairs.items() if term.lower() in (t + " " + a).lower()]
        for k, t, a in hits[:25]: show(k, t, a)
        if not hits: print("  (kein Song mit diesem Begriff auf der Website)")
else:
    bad = [(k, t, a) for k, (t, a) in pairs.items() if out.get(k) and not out[k].get("original") and fp.norm(out[k]["title"]) != fp.norm(t) and fp.base(out[k]["title"]) != fp.norm(t)]
    print(f"{len(bad)} Songs mit abweichendem Titel in der Probe:"); [show(*x) for x in bad]
    none = [(k, t, a) for k, (t, a) in pairs.items() if not out.get(k)]
    print(f"\n{len(none)} Songs ganz ohne Probe:"); [print("  ", t, "–", a) for k, t, a in none]
    if links:
        dead = [(k, t, a) for k, (t, a) in pairs.items() if out.get(k) and alive(out[k]["url"]).startswith(("TOT", "Fehler"))]
        print(f"\n{len(dead)} tote Links:"); [show(*x) for x in dead]
