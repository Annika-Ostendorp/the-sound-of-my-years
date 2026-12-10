#!/usr/bin/env python3
"""Zeigt, welche Hörproben noch keine Beat-Daten haben (nach Anbieter), und ob darunter wichtige Songs sind (Türkarten, Welt-Einstiege)."""
import json, os
WD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src/lib/data/worlds")
beats = json.load(open(os.path.join(WD, "beats.json"), encoding="utf-8")); miss = []; total = 0
for f in ("previews.json", "previews_all.json"):
    p = os.path.join(WD, f)
    if not os.path.exists(p): continue
    for k, v in json.load(open(p, encoding="utf-8")).items():
        if not (isinstance(v, dict) and v.get("url")): continue
        total += 1
        if v["url"] not in beats: miss.append((f == "previews.json" or ":" in k, "Deezer" if "dzcdn" in v["url"] else "Apple", v.get("title"), v.get("artist")))
print(f"{total} Hörproben, {len(miss)} ohne Beat-Daten (Apple: {sum(1 for m in miss if m[1]=='Apple')}, Deezer: {sum(1 for m in miss if m[1]=='Deezer')})")
key = [m for m in miss if m[0]]
print("Wichtige Songs (Türkarten/Einstiege) ohne Beats:", "keine" if not key else "")
for m in key: print("  ", m[2], "–", m[3])
print("Alle übrigen:")
for m in miss: print("  ", m[1], "|", m[2], "–", m[3])
