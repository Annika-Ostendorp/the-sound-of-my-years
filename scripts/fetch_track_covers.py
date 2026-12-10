#!/usr/bin/env python3
"""Holt Albumcover für alle Session-Songs, die in track_covers.json noch fehlen.
Quelle 1: Spotify oEmbed (über die Song-ID aus spotify_ids.json, trifft genau den Song), Quelle 2: Apple iTunes Search.
Aufruf im Projektordner:  python3 scripts/fetch_track_covers.py   (Wiederholen ist gefahrlos; schon vorhandene Cover bleiben)"""
import json, re, time, urllib.parse, urllib.request
W = 'src/lib/data/worlds/'
norm = lambda s: re.sub(r'[^a-z0-9]+', ' ', re.sub(r"[.'’]", '', re.sub(r'\(.*?\)|\[.*?\]|- .*remaster.*', '', (s or '').lower()))).strip()
covers = json.load(open(W + 'track_covers.json'))
ids = json.load(open(W + 'spotify_ids.json'))
sess = json.load(open(W + 'sessions.json')); by = json.load(open(W + 'sessions_by_year.json'))['byYear']
names = sess['directory']
want = {}
for plist in [sess['pathways']] + list(by.values()):
    for p in plist:
        for t in p['tracks']:
            k = f"{t['a']}|{t['t']}"
            if k not in covers: want[k] = (t['t'], names.get(t['a'], t['a']))
# Weitere Quellen: Ratespiel-Auswahl (World 05), Returning-Songs und Monats-Top-10, soweit die Dateien existieren
import os
def add(aid, title, names_):
    k = f"{aid}|{title}"
    if k not in covers and k not in want: want[k] = (title, names_.get(aid, aid))
def load(fn):
    return json.load(open(W + fn)) if os.path.exists(W + fn) else None
sp = load('spark_picker.json')
if sp:
    for a in sp['artists']:
        for t in a['songs']: add(a['artistId'], t['title'], sp['directory'])
rt = load('returning.json')
if rt:
    for t in rt['tracks']: add(t['track']['artistId'], t['track']['title'], rt['directory'])
    for t in rt['invisibleFavourites']: add(t['artistId'], t['title'], rt['directory'])
    for k in rt['firstSpark']['types'].values():
        for t in k['examples']: add(t['artistId'], t['title'], rt['directory'])
mt = load('month_top10.json')
if mt:
    for m in mt['months']:
        for t in m['tracks']: add(t['artistId'], t['title'], mt['directory'])
print(len(want), 'Songs ohne Cover')
import subprocess
err = []
def get(u):
    # curl statt urllib: auf dem Mac fehlen Python oft die SSL-Zertifikate (dann schlägt jeder Abruf lautlos fehl)
    r = subprocess.run(['curl', '-sS', '-L', '--max-time', '20', '-A', 'Mozilla/5.0', u], capture_output=True, text=True)
    if r.returncode != 0:
        if len(err) < 3: err.append(r.stderr.strip()); print('Abruf-Fehler:', r.stderr.strip())
        raise RuntimeError(r.stderr)
    return json.loads(r.stdout)
got = miss = 0
for k, (title, artist) in want.items():
    url = None
    sid = ids.get(norm(title) + '|' + norm(artist))
    if sid:
        try: url = get('https://open.spotify.com/oembed?url=' + urllib.parse.quote('spotify:track:' + sid)).get('thumbnail_url')
        except Exception: pass
    if not url:
        for c in ('de', 'us'):
            try:
                q = urllib.parse.quote(f'{title} {artist}')
                rs = get(f'https://itunes.apple.com/search?term={q}&entity=song&limit=3&country={c}').get('results', [])
                if rs: url = rs[0]['artworkUrl100'].replace('100x100', '600x600'); break
            except Exception: pass
    if url: covers[k] = url; got += 1
    else: miss += 1; print('kein Cover:', title, '-', artist)
    time.sleep(.15)
json.dump(covers, open(W + 'track_covers.json', 'w'), ensure_ascii=False, indent=1)
print(f'fertig: {got} neu, {miss} ohne Cover, gesamt {len(covers)}')
