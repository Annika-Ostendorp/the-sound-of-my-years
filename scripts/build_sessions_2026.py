#!/usr/bin/env python3
"""Erzeugt src/lib/data/worlds/sessions.json nur aus Sessions, die 2026 begonnen haben (World 07 handelt von 2026),
inklusive `year`: jede Session als eine Zahlenzeile (für das Sessionfeld in Welt 07).
Aufruf:  python3 scripts/build_sessions_2026.py '<Ordner mit Streaming_History_Audio_*.json>'
"""
import json, os, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import build_world_data as B, tsmy_analysis as T

def kind(s):
    ev = s["listens"]; span = (s["end"] - s["start"]).total_seconds() / 60
    if max(Counter(e["uri"] for e in ev).values()) >= 3: return "loop"
    if len(s["artists"]) >= 6: return "wanderer"
    if max(s["artists"].values()) / sum(s["artists"].values()) >= 0.7 and len(ev) >= 3: return "focus"
    if span < 10: return "quick"
    return "steady"

events, q, h = T.load_events(sys.argv[1])
A = T.analyse(events, q, h)
S = [s for s in A["sessions"] if s["start"].year == 2026]
A["sessions"] = S
d = B.build_sessions(A)
D = B.Directory(A["aid"])
G = {}
for s in S: G.setdefault(kind(s), []).append(s)
ORDER = ["wanderer", "quick", "loop", "steady", "focus"]
# Jede Session 2026 als eine Zeile (nur Zahlen, keine Titel): Tag im Jahr, Startminute, Dauer in Minuten, Künstler, Songs, Gewohnheit (Index in ORDER)
d["year"] = {"habits": ORDER, "cols": ["dayOfYear", "startMinute", "minutes", "artists", "songs", "habit"],
             "rows": [[s["start"].timetuple().tm_yday - 1, s["start"].hour * 60 + s["start"].minute, round((s["end"] - s["start"]).total_seconds() / 60, 1),
                       len(s["artists"]), len(s["listens"]), ORDER.index(kind(s))] for s in S]}
d["directory"].update(D.used)
d["directory"] = dict(sorted(d["directory"].items()))
d["provenance"]["coverage"]["from"] = "2026-01-01"
d["provenance"]["limitations"].insert(0, "Only sessions that started in 2026 are counted; the year is incomplete (data ends 2026-11-17).")
p = os.path.join(HERE, "..", "src", "lib", "data", "worlds", "sessions.json")
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("sessions.json", d["sessionCount"], "Sessions 2026", len(d["year"]["rows"]), "Zeilen")
