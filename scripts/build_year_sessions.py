#!/usr/bin/env python3
"""Erzeugt src/lib/data/worlds/sessions_by_year.json: pro Jahr (2021-2026) sechs echte Sessions fuer den Rabbit-Dive in Welt 07.
Aufruf:  python3 scripts/build_year_sessions.py '<Ordner mit Streaming_History_Audio_*.json>'
"""
import argparse, json, os, sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tsmy_analysis as T  # noqa: E402
from build_world_data import Directory  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
YEARS = [2021, 2022, 2023, 2024, 2025, 2026]
KINDS = [("loop", "The loop"), ("wanderer", "The wanderer"), ("focus", "One artist"), ("night", "Deep night"), ("morning", "Morning"), ("recent", "Latest")]
NOTE = {"loop": "My three favourites of the year, taking turns.", "wanderer": "Every few songs a new artist.", "focus": "Almost everything from a single artist.",
        "night": "A session that began late at night.", "morning": "A session that started before nine.", "recent": "The last long session of the year."}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("source"); a = ap.parse_args()
    events, q, h = T.load_events(a.source)
    A = T.analyse(events, q, h)
    D = Directory(A["aid"]); S = A["sessions"]
    mins = {y: Counter() for y in YEARS}
    for e in A["events"]:
        if e["end"].year in mins: mins[e["end"].year][e["artist"]] += e["min"]

    def path(kind, s):
        tracks, idx, seq = [], {}, []
        for e in s["listens"]:
            if e["uri"] not in idx:
                idx[e["uri"]] = len(tracks); tracks.append({"t": e["title"], "a": D(e["artist"])})
            i = idx[e["uri"]]
            if seq and seq[-1][0] == i: seq[-1][1] += 1
            else: seq.append([i, 1])
        trunc = len(seq) > 60; seq = seq[:60]
        keep = sorted({i for i, _ in seq}); rm = {o: k for k, o in enumerate(keep)}
        tracks = [tracks[i] for i in keep]; seq = [[rm[i], c] for i, c in seq]
        return {"id": f"y-{kind}", "month": T.ym(s["start"]), "trackCount": len(s["listens"]), "distinctArtists": len(s["artists"]),
                "listeningMinutes": T.r1(sum(e["min"] for e in s["listens"])), "kind": kind, "note": NOTE[kind], "startHour": s["start"].hour,
                "tracks": tracks, "steps": seq, "truncated": trunc}

    out = {}
    for y in YEARS:
        pool = [s for s in S if s["start"].year == y and 8 <= len(s["listens"]) <= 80]
        fav = [n for n, _ in mins[y].most_common(3)]
        def turns(s):
            seq = [e["artist"] for e in s["listens"] if e["artist"] in fav]
            sw = sum(1 for p, n in zip(seq, seq[1:]) if p != n)
            share = len(seq) / len(s["listens"])
            return (share >= .85 and len(seq) >= 12 and len(set(seq)) >= 2, sw * share + .05 * len(set(seq)))
        pick = {
            "loop": max(pool, key=turns, default=None),
            "wanderer": max([s for s in pool if len(s["listens"]) <= 40], key=lambda s: len(s["artists"]) / len(s["listens"]) + .01 * len(s["listens"]), default=None),
            "focus": max([s for s in pool if len(s["listens"]) >= 20 and len(s["artists"]) >= 1], key=lambda s: max(s["artists"].values()) / sum(s["artists"].values()) + len(s["listens"]) / 500, default=None),
            "night": max([s for s in pool if s["start"].hour in (22, 23, 0, 1, 2) and len(s["listens"]) >= 12], key=lambda s: len(s["listens"]), default=None),
            "morning": max([s for s in pool if 5 <= s["start"].hour <= 8 and len(s["listens"]) <= 45], key=lambda s: len(s["listens"]), default=None),
            "recent": max([s for s in pool if 15 <= len(s["listens"]) <= 70], key=lambda s: s["start"], default=None),
        }
        out[str(y)] = [path(k, pick[k]) | {"label": lab} for k, lab in KINDS if pick[k]]
        print(y, [(p["kind"], p["month"], p["trackCount"], p["distinctArtists"]) for p in out[str(y)]])
    data = {"schemaVersion": 1, "years": [str(y) for y in YEARS], "byYear": out, "directory": dict(D.used),
            "note": "Real sessions (pause between plays <= 30 min). Titles are personal; review before publishing."}
    p = os.path.join(HERE, "..", "src", "lib", "data", "worlds", "sessions_by_year.json")
    json.dump(data, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(os.path.getsize(p) // 1024, "KB")

if __name__ == "__main__":
    main()
