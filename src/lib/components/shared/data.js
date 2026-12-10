// Datenzugriff für die Welten. Alle Dateien werden von scripts/build_world_data.py erzeugt (Aggregate, REVIEW pending).
import './world.css';
import gravity from '../../data/worlds/gravity.json';
import eras from '../../data/worlds/eras.json';
import returning from '../../data/worlds/returning.json';
import raye from '../../data/worlds/raye.json';
import sessions from '../../data/worlds/sessions.json';
import sessionsByYear from '../../data/worlds/sessions_by_year.json';
import reveal from '../../data/worlds/reveal.json';
import extras from '../../data/worlds/rhythm_extras.json';
import images from '../../data/worlds/artist_images.json';
import trackCovers from '../../data/worlds/track_covers.json';
import { writable } from 'svelte/store';

export { gravity, eras, returning, raye, sessions, sessionsByYear, reveal, extras };
export const directory = { ...gravity.directory, ...eras.directory, ...returning.directory, ...raye.directory, ...sessions.directory, ...sessionsByYear.directory, ...extras.directory };
export const nameOf = (id) => directory[id] ?? id;
export const imgOf = (id) => images[id] ?? null;
/** Albumcover eines Songs (falls vorhanden), sonst das Künstlerbild. */
export const coverOf = (artistId, title) => trackCovers[`${artistId}|${title}`] ?? images[artistId] ?? null;
/** Nur echtes Albumcover (kein Künstlerbild als Ersatz). */
export const albumCover = (artistId, title) => trackCovers[`${artistId}|${title}`] ?? null;
export const fmt = (n) => Math.round(n).toLocaleString('en-US');
export const pct = (x, d = 1) => (x * 100).toFixed(d) + '%';
const MN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
export const monthLabel = (ym, short = false) => (short ? MN[+ym.slice(5) - 1] : `${MN[+ym.slice(5) - 1]} ${ym.slice(0, 4)}`);
export const dateLabel = (iso) => { const d = new Date(iso + 'T12:00:00'); return `${d.getDate()} ${MN[d.getMonth()]} ${d.getFullYear()}`; };
export const coverage = gravity.provenance.coverage;
/** Querverweis zwischen Kapiteln: Orbit-Rennen -> Nachbarn. */
export const selectedArtist = writable(null);
export const ARTIST_COLORS = ['#FF945A', '#F660B9', '#C39BFF', '#FFD0A8', '#8b5bc9', '#ed8fc7', '#FFB98E', '#9c89dc', '#f9a8d4', '#fcd34d', '#a78bfa', '#fb7185'];
export const colorOf = (id) => ARTIST_COLORS[[...id].reduce((s, c) => s + c.charCodeAt(0), 0) % ARTIST_COLORS.length];
