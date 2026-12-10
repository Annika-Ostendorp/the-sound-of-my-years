#!/usr/bin/env python3
"""Auswahl für das Ratespiel in World 05, Kapitel 2: pro Künstler:in bis zu 6 Songs mit Art (immediate/slow/lasting).
Aufruf: python3 scripts/build_spark_picker.py <Export-Ordner oder ZIP> [--artists 12]
Schreibt src/lib/data/worlds/spark_picker.json (privat, nicht committen)."""
import argparse, json, os, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tsmy_analysis as T
import build_world_data as B


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--artists", type=int, default=12)
    ap.add_argument("--per-artist", type=int, default=6)
    ap.add_argument("--exclude", nargs="*", default=["Julien Bam"], help="Namen, die nicht in die Auswahl kommen (keine Musik-Artists)")
    ap.add_argument("--out", default=os.path.join(HERE, "..", "src", "lib", "data", "worlds"))
    a = ap.parse_args()
    events, q, h = T.load_events(a.source)
    A = T.analyse(events, q, h)
    D = B.Directory(A["aid"])
    types = B.classify_songs(A)
    by = defaultdict(list)
    for k in ("immediate", "slow", "lasting"):
        for r in types.get(k, []):
            by[r["artist"]].append((k, r))
    # Künstler:innen mit den meisten gespielten Minuten in diesen Songs, mindestens 4 Songs
    ranked = sorted((x for x in by.items() if len(x[1]) >= 4 and str(x[0]).lower() not in {n.lower() for n in a.exclude}), key=lambda x: -sum(r["minutes"] for _, r in x[1]))[: a.artists]
    out = []
    for artist, rows in ranked:
        rows = sorted(rows, key=lambda kr: -kr[1]["minutes"])
        pick, seen = [], set()
        for k, r in rows:  # erst je Art der beste Song, dann nach Minuten auffüllen
            if k not in seen:
                pick.append((k, r)); seen.add(k)
        for k, r in rows:
            if len(pick) >= a.per_artist: break
            if (k, r) not in pick: pick.append((k, r))
        pick = sorted(pick, key=lambda kr: -kr[1]["minutes"])
        out.append({"artistId": D(artist), "songs": [{"title": r["title"], "kind": k, "minutes": T.r1(r["minutes"]), "listens": r["listens"], "first": r["first"].isoformat(), "peak": r["peak"], "years": r["years"],
                                                       "lastMonth": max(r["series"])} for k, r in pick]})
    res = {"schemaVersion": 1, "definition": "Per artist up to six songs with at least eight listens, labelled by how their story began (same rules as First Spark).", "directory": dict(sorted(D.used.items())), "artists": out}
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, "spark_picker.json")
    json.dump(res, open(path, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(path, len(out), "Künstler:innen", sum(len(x["songs"]) for x in out), "Songs")


if __name__ == "__main__":
    sys.exit(main())
