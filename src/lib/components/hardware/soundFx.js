// Kleine Klangprobe pro Welt per Web Audio (kein Download, keine Rechte). Läuft erst nach einer Nutzergeste (Browser-Regel) -> Schalter "Ton an".
// Für echte Hörproben: Datei unter public/audio/<id>.mp3 ablegen, sie wird bevorzugt (siehe playSample).
let ctx, master, enabled = false, current = null;
const SCALES = { rhythm: [0, 4, 7, 11, 14], gravity: [0, 3, 7, 10, 15], eras: [0, 5, 7, 12, 17], returning: [0, 2, 7, 9, 14], raye: [0, 3, 7, 12, 19], rabbit: [0, 7, 12, 14, 19], expectation: [0, 4, 9, 12, 16], portal: [0, 7, 12] };
const ROOT = { rhythm: 220, gravity: 196, eras: 174.6, returning: 233.1, raye: 164.8, rabbit: 207.7, expectation: 246.9, portal: 130.8 };
export function setSound(on) { enabled = on; if (on) { ctx ??= new (window.AudioContext || window.webkitAudioContext)(); ctx.resume(); if (!master) { master = ctx.createGain(); master.gain.value = .5; master.connect(ctx.destination); } } else stop(); return enabled; }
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
let audioEl;
export function playSample(id, src, from = 0, len = 6) {
  if (!enabled) return; stop();
  if (!src) return playMotif(id);
  audioEl = new Audio(src); audioEl.volume = 0; audioEl.currentTime = from; audioEl.play().then(() => {
    let v = 0; const iv = setInterval(() => { v = Math.min(.55, v + .06); if (audioEl) audioEl.volume = v; if (v >= .55) clearInterval(iv); }, 60);
    setTimeout(() => { if (audioEl) stop(); }, len * 1000);
  }).catch(() => { audioEl = null; playMotif(id); });
  current = { kind: 'sample' };
}
export function stop() {
  if (audioEl) { const a = audioEl; audioEl = null; let v = a.volume; const iv = setInterval(() => { v = Math.max(0, v - .08); a.volume = v; if (v <= 0) { clearInterval(iv); a.pause(); } }, 40); }
  current = null;
}
