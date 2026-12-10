#!/usr/bin/env python3
"""Top-10-Songs pro Monat des aktuellen Jahres (nach gespielten Minuten) für World 05.
Nutzt dieselbe Analyse und dasselbe music-only-Regelwerk wie build_world_data.py.
Aufruf: python3 scripts/build_month_top10.py <Export-Ordner oder ZIP> [--year 2026]
Schreibt src/lib/data/worlds/month_top10.json (privat, nicht committen)."""
import argparse, json, os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tsmy_analysis as T


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--year", type=int, default=None)
    ap.add_argument("--out", default=os.path.join(HERE, "..", "src", "lib", "data", "worlds"))
    args = ap.parse_args()
    events, q, h = T.load_events(args.source)
    A = T.analyse(events, q, h)
    year = args.year or A["cur_year"]
    aid, used, months = A["aid"], {}, []
    for m in sorted({T.ym(e["end"]) for e in events if e["end"].year == year}):
        ev = T.events_by_month(events, m)
        mins, listens, meta = Counter(), Counter(), {}
        for e in ev:
            mins[e["uri"]] += e["min"]
            listens[e["uri"]] += 1 if e["listen"] else 0
            meta[e["uri"]] = (e["title"], e["artist"])
        top = []
        for rank, (u, v) in enumerate(mins.most_common(10), 1):
            title, artist = meta[u]
            used[aid[artist]] = artist
            top.append({"rank": rank, "title": title, "artistId": aid[artist], "minutes": T.r1(v), "listens": listens[u]})
        months.append({"month": m, "totalMinutes": T.r1(sum(mins.values())), "tracks": top})
    out = {"schemaVersion": 1, "year": year, "definition": "Top ten songs of each month by minutes played (music-only rulebook applied). The last month may be incomplete.",
           "coverageEnd": A["coverage"][1].isoformat(), "months": months, "directory": dict(sorted(used.items()))}
    os.makedirs(args.out, exist_ok=True)
    path = os.path.join(args.out, "month_top10.json")
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(path, f"{os.path.getsize(path) / 1024:.0f} KB", len(months), "Monate")


if __name__ == "__main__":
    sys.exit(main())
