#!/usr/bin/env python3
"""World 05, Kapitel 4: wann die Listens der Invisible Favourites passiert sind (je Jahr) und der stärkste Monat.
Gleiche Auswahl wie build_world_data.invisible_favourites. Aufruf: python3 scripts/build_invisible_detail.py <Export-Ordner oder ZIP>
Schreibt src/lib/data/worlds/invisible_detail.json (privat, nicht committen)."""
import argparse, json, os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tsmy_analysis as T
import build_world_data as B


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--out", default=os.path.join(HERE, "..", "src", "lib", "data", "worlds"))
    a = ap.parse_args()
    events, q, h = T.load_events(a.source)
    A = T.analyse(events, q, h)
    D = B.Directory(A["aid"])
    tr, top10 = A["tracks"], A["month_top10"]
    rows = []
    for uri, t in tr.items():
        L = t["listens"]
        if len(L) < 25: continue
        months = Counter(T.ym(e["end"]) for e in L)
        years = Counter(e["end"].year for e in L)
        if len(months) < 16 or len(years) < 3: continue
        if any(uri in top10.get(m, ()) for m in months): continue
        pm, pl = months.most_common(1)[0]
        rows.append((len(months), len(L), {"title": t["title"], "artistId": D(t["artist"]), "listens": len(L), "byYear": {str(y): n for y, n in sorted(years.items())},
                                           "peakMonth": pm, "peakMonthListens": pl}))
    rows.sort(key=lambda r: (-r[0], -r[1]))
    out = {"schemaVersion": 1, "definition": "Listens (30 s or more) of each invisible favourite per calendar year, plus its busiest month.", "songs": [r[2] for r in rows[:12]]}
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, "invisible_detail.json")
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(path, len(out["songs"]), "Songs")


if __name__ == "__main__":
    sys.exit(main())
