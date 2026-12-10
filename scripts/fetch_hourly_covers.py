#!/usr/bin/env python3
"""Holt Albumcover für die Top-Songs je Stunde (Uhr in Welt 02) und speichert sie in src/lib/data/worlds/hourly_covers.json (Schlüssel = Spotify-URI).
Quelle: Spotify oEmbed über die Song-URI. Aufruf im Projektordner:  python3 scripts/fetch_hourly_covers.py   (Wiederholen ist gefahrlos)"""
import json, subprocess, urllib.parse, os
H = 'src/lib/data/hourly_top_tracks.json'; OUT = 'src/lib/data/worlds/hourly_covers.json'
data = json.load(open(H)); covers = json.load(open(OUT)) if os.path.exists(OUT) else {}
uris = {}
for profile in data.values():
    for row in profile:
        for a in row.get('artists', []): uris[a['uri']] = a['track']
todo = [u for u in uris if u not in covers]; print(len(uris), 'Songs,', len(todo), 'ohne Cover')
for u in todo:
    r = subprocess.run(['curl', '-sS', '-L', '--max-time', '20', '-A', 'Mozilla/5.0', 'https://open.spotify.com/oembed?url=' + urllib.parse.quote(u)], capture_output=True, text=True)
    try: t = json.loads(r.stdout).get('thumbnail_url')
    except Exception: t = None
    if t: covers[u] = t
    else: print('kein Cover:', uris[u])
json.dump(covers, open(OUT, 'w'), indent=1, ensure_ascii=False); print(len(covers), 'Cover gespeichert')
