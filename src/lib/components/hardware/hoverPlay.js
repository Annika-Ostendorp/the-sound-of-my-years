// Svelte-Aktion: Beim Drüberfahren (Maus) bzw. Antippen startet sofort die Hörprobe des Songs; beim Verlassen stoppt sie wieder.
// use:hoverPlay={{ title, artist, len: 30 }}   title = null → bekannter Song des Künstlers
import { findPreview } from '../../audio/preview.js';
import { playSample, preload, stop, soundOn } from './soundFx.js';
export function hoverPlay(node, opts) {
  let o = opts, pv = null, key = '', over = false;
  const load = () => { const k = (o.title ?? '') + '|' + o.artist; if (k === key) return; key = k; pv = null; findPreview(o.title, o.artist).then((r) => { if (key === k) { pv = r; if (r) { preload(r.url); if (over) go(); } } }); };
  const go = () => { if (pv && soundOn()) playSample('hv', pv.url, 0, o.len ?? 30, false, null, true); };
  const enter = () => { over = true; stop(); load(); go(); }, leave = () => { over = false; if (pv) stop(); };
  node.addEventListener('pointerenter', enter); node.addEventListener('pointerleave', leave); node.addEventListener('focusin', enter); node.addEventListener('focusout', leave);
  const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) load(); else if (over) leave(); }, { rootMargin: '300px' }); io.observe(node);
  return { update(n) { o = n; load(); }, destroy() { if (over) stop(); io.disconnect(); node.removeEventListener('pointerenter', enter); node.removeEventListener('pointerleave', leave); node.removeEventListener('focusin', enter); node.removeEventListener('focusout', leave); if (over) stop(); } };
}
