#!/usr/bin/env python3
"""Listens pro Jahr für die zwölf Invisible Favourites (World 05, Kapitel 4).
Aufruf: python3 scripts/build_invisible_years.py <Export-Ordner oder ZIP>
Schreibt src/lib/data/worlds/invisible_years.json (privat, nicht committen)."""
import json, os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tsmy_analysis as T
import build_world_data as B


def main():
    src = sys.argv[1]
    events, q, h = T.load_events(src)
    A = T.analyse(events, q, h)
    D = B.Directory(A["aid"])
    out = {}
    for r in B.invisible_favourites(A):
        uri = next(u for u, t in A["tracks"].items() if t["title"] == r["title"] and t["artist"] == r["artist"] and len(t["listens"]) == r["listens"])
        by = Counter(e["end"].year for e in A["tracks"][uri]["listens"])
        out[f"{D(r['artist'])}|{r['title']}"] = {str(y): n for y, n in sorted(by.items())}
    res = {"schemaVersion": 1, "definition": "Listens (30 s or more) per calendar year for each invisible favourite. The last year is incomplete.",
           "coverageEnd": A["coverage"][1].isoformat(), "songs": out}
    path = os.path.join(HERE, "..", "src", "lib", "data", "worlds", "invisible_years.json")
    json.dump(res, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(path, len(out), "Songs")


if __name__ == "__main__":
    sys.exit(main())
