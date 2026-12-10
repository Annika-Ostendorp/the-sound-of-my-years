#!/usr/bin/env python3
"""
Holt Künstlerbilder und Albumcover für ALLE Künstler und Songs der Welten 02–08 (keine leeren Kacheln mehr).

Aufruf (im Projektordner):
  python3 scripts/fetch_world_images.py '<ordner_mit_Streaming_History_Audio_*.json>' [--only-missing] [--tracks-only] [--limit N]

Quellen (genau wie export_portal_cards.py / export_hourly_top_tracks.py):
  - ohne Schlüssel: öffentliche Spotify-Seiten (open.spotify.com/track/… -> Künstler-Seite -> oEmbed-Vorschaubild)
  - mit SPOTIFY_CLIENT_ID / SPOTIFY_CLIENT_SECRET in der Umgebung: offizielle Web API
    (Schlüssel NIE in eine Datei oder ins Repo schreiben, nur als Umgebungsvariable in der Shell setzen)

Ergebnis:
  src/lib/data/worlds/artist_images.json   { artistId: Bild-URL }      (bestehende Einträge bleiben, Lücken werden gefüllt)
  src/lib/data/worlds/track_covers.json    { "artistId|titel": Cover-URL }  (Albumcover für Returning/Skip/Rabbit-Hole/RAYE)
  scripts/.world_images_cache.json         Zwischenspeicher (in .gitignore), Fehlversuche werden beim nächsten Lauf wiederholt
  scripts/world_images_missing.txt         Liste der Künstler, für die kein Bild gefunden wurde (zur Kontrolle)

Es werden nur Bild-URLs gespeichert (i.scdn.co), keine Rohdaten aus der Streaming History.
"""
import json, os, sys, glob, re, time, base64, urllib.parse, urllib.error, importlib.util
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WD = os.path.join(ROOT, "src/lib/data/worlds")
sp = importlib.util.spec_from_file_location("hourly", os.path.join(HERE, "export_hourly_top_tracks.py"))
hourly = importlib.util.module_from_spec(sp); sp.loader.exec_module(hourly)
http_get, pick_image, CERT_HELP = hourly.http_get, hourly.pick_image, hourly.CERT_HELP

def load(name):
    with open(os.path.join(WD, name), encoding="utf-8") as f: return json.load(f)

def norm(s): return re.sub(r"\s+", " ", (s or "").strip().lower())

def wanted_tracks():
    """(artistId, title, uri|None) für alle in den Welten gezeigten Songs."""
    out = {}
    ret = load("returning.json")
    for t in ret.get("tracks", []):
        k = t["track"]; out[f'{k["artistId"]}|{k["title"]}'] = k.get("spotifyURI")
    for grp in (ret.get("invisibleFavourites") or []):
        if isinstance(grp, dict) and grp.get("title"): out.setdefault(f'{grp["artistId"]}|{grp["title"]}', grp.get("spotifyURI"))
    for ty in ret.get("firstSpark", {}).get("types", {}).values():
        for e in ty.get("examples", []): out.setdefault(f'{e["artistId"]}|{e["title"]}', None)
    for s in load("rhythm_extras.json").get("skipParadox", {}).get("songs", []): out.setdefault(f'{s["artistId"]}|{s["title"]}', None)
    for t in load("raye.json").get("topTracks", []):
        if isinstance(t, dict) and t.get("title"): out.setdefault(f'raye|{t["title"]}', t.get("spotifyURI"))
    for a in load("raye.json").get("releases", []):
        if a.get("coverTrack"): out.setdefault(f'raye|{a["coverTrack"]}', None)
    for a in load("raye.json").get("albums", []):
        if a.get("coverTrack"): out.setdefault(f'raye|{a["coverTrack"]}', None)
    ses = load("sessions.json")
    for p in ses.get("pathways", []):
        for t in p.get("tracks", []):
            if isinstance(t, dict) and t.get("a") and t.get("t"): out.setdefault(f'{t["a"]}|{t["t"]}', None)
    for ps in load("sessions_by_year.json").get("byYear", {}).values():
        for p in ps:
            for t in p.get("tracks", []):
                if t.get("a") and t.get("t"): out.setdefault(f'{t["a"]}|{t["t"]}', None)
    return out

def build_history_index(folder):
    files = sorted(glob.glob(os.path.join(folder, "**", "Streaming_History_Audio_*.json"), recursive=True))
    if not files: sys.exit("Keine Streaming_History_Audio_*.json in " + folder)
    artist_uri, track_uri = defaultdict(Counter), {}
    for f in files:
        for r in json.load(open(f, encoding="utf-8")):
            a, t, u = r.get("master_metadata_album_artist_name"), r.get("master_metadata_track_name"), r.get("spotify_track_uri")
            if not (a and t and u): continue
            artist_uri[norm(a)][u] += 1; track_uri.setdefault((norm(a), norm(t)), u)
    return artist_uri, track_uri

def spotify_token():
    cid, sec = os.environ.get("SPOTIFY_CLIENT_ID"), os.environ.get("SPOTIFY_CLIENT_SECRET")
    if not (cid and sec): return None
    auth = base64.b64encode(f"{cid}:{sec}".encode()).decode()
    tok = http_get("https://accounts.spotify.com/api/token", {"Authorization": "Basic " + auth, "Content-Type": "application/x-www-form-urlencoded"}, b"grant_type=client_credentials")
    return json.loads(tok)["access_token"]

def cover_via_public(uri):
    o = json.loads(http_get("https://open.spotify.com/oembed?url=" + urllib.parse.quote("https://open.spotify.com/track/" + uri.split(":")[-1], safe="")))
    return o.get("thumbnail_url")

def cover_via_api(token, uri):
    tr = json.loads(http_get("https://api.spotify.com/v1/tracks/" + uri.split(":")[-1], {"Authorization": "Bearer " + token}))
    return pick_image((tr.get("album") or {}).get("images"))

def main(folder, only_missing, tracks_only, limit):
    directory = {}
    for fn in ("gravity", "eras", "returning", "raye", "sessions", "sessions_by_year", "rhythm_extras"): directory.update(load(fn + ".json")["directory"])
    artist_uri, track_uri = build_history_index(folder)
    token = spotify_token()
    print("Bilder über:", "offizielle API" if token else "öffentliche Seiten")
    cpath = os.path.join(HERE, ".world_images_cache.json")
    cache = json.load(open(cpath, encoding="utf-8")) if os.path.exists(cpath) else {"artists": {}, "tracks": {}}
    imgs_path, cov_path = os.path.join(WD, "artist_images.json"), os.path.join(WD, "track_covers.json")
    imgs = json.load(open(imgs_path, encoding="utf-8")) if os.path.exists(imgs_path) else {}
    covers = json.load(open(cov_path, encoding="utf-8")) if os.path.exists(cov_path) else {}
    def save():
        json.dump(cache, open(cpath, "w", encoding="utf-8"), ensure_ascii=False)
        json.dump(imgs, open(imgs_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
        json.dump(covers, open(cov_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    n = 0
    try:
        # 1) Albumcover der gezeigten Songs
        for key, uri in wanted_tracks().items():
            if key in covers and only_missing: continue
            aid, title = key.split("|", 1)
            uri = uri or track_uri.get((norm(directory.get(aid, aid)), norm(title)))
            if not uri: continue
            if not cache["tracks"].get(uri):
                try: cache["tracks"][uri] = cover_via_api(token, uri) if token else cover_via_public(uri)
                except Exception as e:
                    print("  kein Cover:", key, "-", e); cache["tracks"][uri] = None
                    if "CERTIFICATE_VERIFY_FAILED" in str(e): sys.exit(CERT_HELP)
                time.sleep(0.15)
            if cache["tracks"].get(uri): covers[key] = cache["tracks"][uri]
        save()
        print(f"{len(covers)} Albumcover")
        if tracks_only: return
        # 2) Künstlerbilder, meistgehörte zuerst
        order = sorted(directory, key=lambda a: -sum(artist_uri[norm(directory[a])].values()))
        missing = []
        for aid in order:
            if limit and n >= limit: break
            name = directory[aid]
            if aid in imgs and imgs[aid]: continue
            uris = artist_uri.get(norm(name))
            if not uris: missing.append(name); continue
            uri = uris.most_common(1)[0][0]
            if not cache["artists"].get(aid):
                try: cache["artists"][aid] = hourly.image_via_api(token, name, uri) if token else hourly.image_via_public(name, uri)
                except Exception as e:
                    print("  kein Bild für", name, "-", e); cache["artists"][aid] = None
                    if "CERTIFICATE_VERIFY_FAILED" in str(e): sys.exit(CERT_HELP)
                time.sleep(0.15); n += 1
                if n % 25 == 0: save(); print(f"  … {n}")
            if cache["artists"].get(aid): imgs[aid] = cache["artists"][aid]
            else: missing.append(name)
    finally:
        save()
    open(os.path.join(HERE, "world_images_missing.txt"), "w", encoding="utf-8").write("\n".join(sorted(set(missing))) + "\n")
    print(f"{len(imgs)} von {len(directory)} Künstlern mit Bild · {len(set(missing))} ohne (siehe scripts/world_images_missing.txt)")

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if not a: sys.exit(__doc__)
    lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 0
    main(a[0], "--only-missing" in sys.argv, "--tracks-only" in sys.argv, lim)
