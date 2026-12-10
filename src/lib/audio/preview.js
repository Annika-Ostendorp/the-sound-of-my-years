// Hörprobe für beliebige Songs. Reihenfolge: 1) previews_all.json (vorab per Skript geholt, sofort da), 2) Browser-Cache,
// 3) Live-Abfrage der öffentlichen iTunes Search API (30 s, kein Schlüssel) – gedrosselt und mit Wiederholung, damit viele
// Songs auf einer Seite die Abfrage-Grenze von Apple nicht sprengen. Ohne Treffer liefert findPreview null (SongPreview zeigt dann nichts).
import all from '../data/worlds/previews_all.json';
import ids from '../data/worlds/spotify_ids.json';
import { registerAlt } from '../components/hardware/soundFx.js';
const norm = (s) => (s || '').toLowerCase().replace(/\(.*?\)|\[.*?\]|- .*remaster.*/g, '').replace(/[.'’]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
const clean = (s) => (s || '').replace(/\(.*?\)|\[.*?\]/g, '').replace(/\s+/g, ' ').trim();
const VERS = /acoustic|live|remix|sped|slowed|instrumental|karaoke|cover|version|edit|mix\b/i;
const memo = new Map();
const LS = 'tsomy-pv-v2';
let disk = {}; try { disk = JSON.parse(localStorage.getItem(LS) || '{}'); } catch {}
const save = () => { try { localStorage.setItem(LS, JSON.stringify(disk)); } catch {} };

// Warteschlange: eine Abfrage nach der anderen (ca. 3 pro Sekunde), bei Fehler bis zu 3 Wiederholungen mit Pause.
let chain = Promise.resolve();
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
function search(term, limit = 30, country = 'DE') {
  const job = chain.then(async () => {
    for (let i = 0; i < 4; i++) {
      try {
        const r = await fetch('https://itunes.apple.com/search?' + new URLSearchParams({ term, entity: 'song', limit, country }));
        if (!r.ok) throw new Error(String(r.status));
        const j = await r.json(); await sleep(330); return j.results ?? [];
      } catch { await sleep(1200 * (i + 1)); }
    }
    throw new Error('search failed');
  });
  chain = job.catch(() => {}); return job;
}
const base = (tn) => norm((tn || '').replace(/\s*[(\[].*$|\s+[-–—]\s+.*$/g, ''));
function pick(res, title, artist) {
  const a0 = norm(artist).split(' ')[0], w = norm(title), wantV = VERS.test(title);
  const ok = res.filter((r) => r.previewUrl && norm(r.artistName).includes(a0) && (norm(r.trackName) === w || base(r.trackName) === w));
  ok.sort((x, y) => (wantV || !VERS.test(x.trackName) ? 0 : 1) - (wantV || !VERS.test(y.trackName) ? 0 : 1) || (x.trackName.trim().toLowerCase() === title.trim().toLowerCase() ? 0 : 1) - (y.trackName.trim().toLowerCase() === title.trim().toLowerCase() ? 0 : 1));
  return ok[0] ?? null;
}
// Deezer-Links sind signiert und laufen ab (oder werden mit 403 abgewiesen). Deshalb wird die Adresse solcher Einträge beim ersten Gebrauch
// frisch geholt (JSONP, damit keine CORS-Freigabe nötig ist), gedrosselt und für die Sitzung gemerkt. Apple-Links sind dauerhaft und bleiben unberührt.
const isDz = (u) => /dzcdn\.net|deezer\./i.test(u || '');
let dzChain = Promise.resolve(), dzN = 0;
const jsonp = (url) => new Promise((res, rej) => {
  const cb = '__dz' + (++dzN) + '_' + Date.now(), sc = document.createElement('script'), done = (v, e) => { delete window[cb]; sc.remove(); clearTimeout(tm); e ? rej(e) : res(v); };
  const tm = setTimeout(() => done(null, new Error('timeout')), 8000); window[cb] = (v) => done(v);
  sc.onerror = () => done(null, new Error('script')); sc.src = url + (url.includes('?') ? '&' : '?') + 'output=jsonp&callback=' + cb; document.head.appendChild(sc);
});
// Lokale Proben (scripts/localize_previews.py): Pfad relativ zur Seite, funktioniert auch unter GitHub Pages (Unterordner).
const local = (e) => { if (!e || /^https?:/i.test(e.url || '')) return e; const full = (import.meta.env?.BASE_URL || '/') + e.url.replace(/^\//, ''); aliasBeat(full, e.url); return { ...e, url: full }; };
function fresh(e) {
  if (e && !/^https?:/i.test(e.url || '')) return Promise.resolve(local(e));
  if (!e || !isDz(e.url)) return Promise.resolve(e);
  const k = 'tsomy-dz|' + e.title + '|' + e.artist;
  try { const c = JSON.parse(sessionStorage.getItem(k) || 'null'); if (c) { return Promise.resolve({ ...e, url: c }); } } catch {}
  const job = dzChain.then(async () => {
    try {
      const j = await jsonp('https://api.deezer.com/search?limit=15&q=' + encodeURIComponent(`artist:"${e.artist}" track:"${e.title}"`));
      const hit = (j?.data ?? []).find((x) => x.preview && x.title === e.title) ?? (j?.data ?? []).find((x) => x.preview && norm(x.title) === norm(e.title) && norm(x.artist?.name) === norm(e.artist));
      await sleep(260);
      if (!hit) return e;
      try { sessionStorage.setItem(k, JSON.stringify(hit.preview)); } catch {}
      return { ...e, url: hit.preview };
    } catch { return e; }
  });
  dzChain = job.then(() => {}, () => {}); return job;
}
// title = null: irgendein bekannter Song des Künstlers (z. B. für Ären, Decks, Tage)
// Hörspiele/Hörbücher (Uhr-Welt) haben keine Hörprobe: sonst würde eine andere Folge derselben Reihe laufen
const AUDIOBOOK = /hanni und nanni|die drei !!!|ponyhof|\belena\b|nele neuhaus|lisa & fiona|zeitdetektive|detective constable|5 geschwister|kati & azuro|erin hunter|brainy|zenliferelax/i;
// Spotify-Modus: 'all' = jeder Song mit Spotify-Kennung läuft über den Spotify-Player; 'fallback' = Apple/Deezer zuerst, Spotify nur wenn dort keine Probe existiert; 'off' = nie Spotify.
export const SPOTIFY_MODE = 'all';
const spEntry = (title, artist) => { const id = spotifyId(title, artist); return id ? { url: 'spotify:track:' + id, title, artist, spotify: true } : null; };
export async function findPreview(title, artist) {
  const sp = SPOTIFY_MODE === 'off' ? null : spEntry(title, artist);
  const r = await findAudio(title, artist);
  if (sp && SPOTIFY_MODE === 'all' && !AUDIOBOOK.test(artist || '')) { if (r) registerAlt(sp.url, r.url); return sp; }   // Spotify zuerst, Apple/Deezer als Absicherung
  return r || (sp && !AUDIOBOOK.test(artist || '') ? sp : null);
}
function findAudio(title, artist) {
  if (AUDIOBOOK.test(artist || '')) return Promise.resolve(null);
  const key = norm(title) + '|' + norm(artist);
  if (all[key]) return fresh(all[key]);
  const bt = (title || '').replace(/\s*[(\[].*$|\s+[-–—]\s+.*$/g, '').trim();   // Fassung ohne eigene Probe (Remix, Live …): Original nehmen
  const bk = norm(bt) + '|' + norm(artist); if (title && norm(bt) !== norm(title) && all[bk]) return fresh(all[bk]);
  if (disk[key]) return Promise.resolve(disk[key]);   // (nur Apple-Treffer werden hier gemerkt)
  if (memo.has(key)) return memo.get(key);
  const p = (async () => {
    try {
      let hit = null;
      if (title) {
        let res = await search(`${clean(title)} ${artist}`); hit = pick(res, title, artist);
        if (!hit) { res = res.concat(await search(clean(title))); hit = pick(res, title, artist); }
        if (!hit) { res = (await search(`${clean(title)} ${artist}`, 30, 'US')); hit = pick(res, title, artist); }
        if (!hit && bt && norm(bt) !== norm(title)) hit = pick(res.concat(await search(`${bt} ${artist}`)), bt, artist);
      } else {
        const res = (await search(artist)).filter((r) => r.previewUrl && norm(r.artistName).includes(norm(artist).split(' ')[0])); hit = res[0] ?? null;
      }
      const out = hit ? { url: hit.previewUrl, title: hit.trackName, artist: hit.artistName } : null;
      if (out) { disk[key] = out; save(); }
      return out;
    } catch { memo.delete(key); return null; }
  })();
  memo.set(key, p); return p;
}

// Spotify-Kennung eines Songs (aus der eigenen Hörhistorie): Rückfall für Songs, zu denen weder Apple noch Deezer eine Hörprobe haben.
export const spotifyId = (title, artist) => (title ? ids[norm(title) + '|' + norm(artist)] ?? null : null);
