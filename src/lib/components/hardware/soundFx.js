// Kleine Klangprobe pro Welt per Web Audio (kein Download, keine Rechte). Läuft erst nach einer Nutzergeste (Browser-Regel) -> Schalter "Ton an".
// Für echte Hörproben: Datei unter public/audio/<id>.mp3 ablegen, sie wird bevorzugt (siehe playSample).
import { spPlay, spStop, spWarm } from '../../audio/spotifyPlayer.js';
let ctx, master, enabled = false, current = null;
const SCALES = { rhythm: [0, 4, 7, 11, 14], gravity: [0, 3, 7, 10, 15], eras: [0, 5, 7, 12, 17], returning: [0, 2, 7, 9, 14], raye: [0, 3, 7, 12, 19], rabbit: [0, 7, 12, 14, 19], expectation: [0, 4, 9, 12, 16], portal: [0, 7, 12] };
const ROOT = { rhythm: 220, gravity: 196, eras: 174.6, returning: 233.1, raye: 164.8, rabbit: 207.7, expectation: 246.9, portal: 130.8 };
const esubs = new Set(); let userOff = false;
export const subscribeEnabled = (fn) => { esubs.add(fn); fn(enabled); return () => esubs.delete(fn); };
export function setSound(on) { enabled = on; userOff = !on; esubs.forEach((f) => f(on)); if (on) { ctx ??= new (window.AudioContext || window.webkitAudioContext)(); ctx.resume(); if (!master) { master = ctx.createGain(); master.gain.value = .5; master.connect(ctx.destination); } } else stop(); return enabled; }
// Erste Nutzergeste irgendwo auf der Seite schaltet den Ton an (Browser erlauben Audio erst danach), außer sie hat ihn selbst ausgeschaltet.
if (typeof window !== 'undefined') { const first = () => { window.removeEventListener('pointerdown', first, true); window.removeEventListener('keydown', first, true); unlock(); if (!enabled && !userOff) setSound(true); }; window.addEventListener('pointerdown', first, true); window.addEventListener('keydown', first, true); }
export const soundOn = () => enabled;
function note(f, t0, dur, vol = .16) {
  const o = ctx.createOscillator(), o2 = ctx.createOscillator(), g = ctx.createGain(), lp = ctx.createBiquadFilter();
  o.type = 'triangle'; o2.type = 'sine'; o.frequency.value = f; o2.frequency.value = f * 2.003; lp.type = 'lowpass'; lp.frequency.value = 2200;
  g.gain.setValueAtTime(0, t0); g.gain.linearRampToValueAtTime(vol, t0 + .03); g.gain.exponentialRampToValueAtTime(.0008, t0 + dur);
  o.connect(lp); o2.connect(lp); lp.connect(g); g.connect(master); o.start(t0); o2.start(t0); o.stop(t0 + dur + .05); o2.stop(t0 + dur + .05);
}
export function playMotif(id) {
  if (!enabled || !ctx) return; stop(); const s = SCALES[id] || SCALES.portal, r = ROOT[id] || 220, t = ctx.currentTime + .02;
  s.forEach((st, i) => note(r * Math.pow(2, st / 12), t + i * .16, 1.6 - i * .15, .13));
  current = { kind: 'synth' };
}
const alts = new Map();   // Spotify-URI -> Apple/Deezer-Probe, falls Spotify nicht startet (Autoplay gesperrt, Spotify nicht erreichbar)
export const registerAlt = (spUri, url) => alts.set(spUri, url);
export const altOf = (spUri) => alts.get(spUri) ?? null;
let audioEl = null, nowSrc = null, tok = 0; const subs = new Set(), warmed = new Set();
const emit = (v) => { nowSrc = v; subs.forEach((f) => f(v)); };
// Zuhören, was gerade läuft (für Play-Buttons): liefert die aktuelle Quelle oder null.
export function subscribe(fn) { subs.add(fn); fn(nowSrc); return () => subs.delete(fn); }
// Ein einziges Audio-Element für alle Proben: Safari erlaubt Autoplay nur für ein Element, das einmal per Geste gestartet wurde ("entsperrt").
const shared = typeof Audio !== 'undefined' ? new Audio() : null;
const SILENT = 'data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAESsAACJWAAACABAAZGF0YQAAAAA=';
export function unlock() { if (!shared || shared.dataset.u) return; shared.dataset.u = '1'; shared.src = SILENT; shared.play().then(() => shared.pause()).catch(() => { delete shared.dataset.u; }); }
// Vorladen: Datei schon vorab in den Browser-Cache holen, damit der Start ohne Wartezeit klappt.
export function preload(src) { if (src?.startsWith?.('spotify:')) return spWarm(); if (!src || warmed.has(src)) return; warmed.add(src); fetch(src, { mode: 'no-cors' }).catch(() => {}); }
const VOL = .6;
export function playSample(id, src, from = 0, len = 6, fallback = true, onfail = null, loop = false) {
  if (!enabled) return; stop();
  if (src?.startsWith('spotify:')) {   // Spotify-Player: gleiche Schnittstelle (Start, Schleife, Stopp), Quelle ist die Spotify-URI
    const my = ++tok; current = { kind: 'spotify' }; emit(src);
    spPlay(src, loop).then((ok) => { if (ok || tok !== my) return; const alt = alts.get(src); if (alt) return playSample(id, alt, from, len, fallback, onfail, loop); emit(null); onfail?.(); if (fallback) playMotif(id); });
    return;
  }
  if (!src || !shared) return playMotif(id);
  const my = ++tok; audioEl = shared; current = { kind: 'sample' }; emit(src);
  const fade = (to, ms = 240) => { const v0 = shared.volume, t0 = performance.now(); const iv = setInterval(() => { if (tok !== my) return clearInterval(iv); const k = Math.min(1, (performance.now() - t0) / ms); shared.volume = v0 + (to - v0) * k; if (k >= 1) clearInterval(iv); }, 30); };
  const fail = () => { if (tok === my) { audioEl = null; emit(null); onfail?.(); if (fallback) playMotif(id); } };
  const start = () => {
    if (tok !== my) return;
    try { shared.currentTime = from; } catch {}
    shared.volume = 0;
    shared.play().then(() => {
      if (tok !== my) return; fade(VOL);
      if (!loop && Number.isFinite(len)) setTimeout(() => { if (tok === my) stop(); }, len * 1000);
    }).catch(fail);
  };
  shared.loop = !!loop && from === 0;   // native Schleife (zuverlässig auch in Safari); onended/Watchdog fangen den Rest ab
  shared.onended = () => { if (tok === my && loop) start(); else if (tok === my) stop(); };
  if (loop) { const wd = setInterval(() => { if (tok !== my) return clearInterval(wd); if ((shared.ended || shared.paused) && shared.readyState >= 2 && !shared.dataset.starting) { shared.dataset.starting = '1'; start(); setTimeout(() => delete shared.dataset.starting, 800); } }, 700); }
  // kurz vor dem Ende ausblenden, damit die Schleife nicht knackt
  shared.ontimeupdate = () => { if (tok !== my || !loop || !shared.duration) return; const left = shared.duration - shared.currentTime; if (left < .6) shared.volume = Math.max(0, VOL * (left / .6)); else if (shared.volume < VOL - .02 && shared.currentTime > 1) shared.volume = VOL; };
  shared.pause(); shared.src = src; shared.addEventListener('loadedmetadata', start, { once: true }); shared.load();
}
export function stop() {
  const t = ++tok; if (shared) shared.loop = false; spStop();
  if (audioEl && shared) { audioEl = null; shared.onended = shared.ontimeupdate = null; let v = shared.volume; const iv = setInterval(() => { if (t !== tok) return clearInterval(iv); v = Math.max(0, v - .12); shared.volume = v; if (v <= 0) { clearInterval(iv); shared.pause(); } }, 30); }
  current = null; emit(null);
}
