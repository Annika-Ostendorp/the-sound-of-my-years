<script>
  // Drehknopf im Stil eines Hi-Fi-Verstärkers: geriffelter Messingkörper, Skala 0–10, Zeigerstrich.
  // Bedienung: ziehen (Winkel um die Mitte), Pfeiltasten, Mausrad. steps = Anzahl fester Rasterpunkte (optional).
  let { value = $bindable(0), min = 0, max = 10, steps = 0, label = '', size = '5.2rem', decor = false, valueText = '', onchange = () => {} } = $props();
  const A0 = -135, A1 = 135;
  let el, drag = false;
  const frac = $derived((value - min) / (max - min || 1));
  const rot = $derived(A0 + frac * (A1 - A0));
  const ticks = Array.from({ length: 11 }, (_, i) => i);
  function snap(v) { v = Math.min(max, Math.max(min, v)); if (steps > 1) { const s = (max - min) / (steps - 1); v = min + Math.round((v - min) / s) * s; } return v; }
  function set(v) { v = snap(v); if (v !== value) { value = v; onchange(v); } }
  function fromPointer(e) {
    const r = el.getBoundingClientRect();
    let a = (Math.atan2(e.clientY - (r.top + r.height / 2), e.clientX - (r.left + r.width / 2)) * 180) / Math.PI + 90; // 0 = oben
    if (a > 180) a -= 360;
    const f = (Math.min(A1, Math.max(A0, a)) - A0) / (A1 - A0); set(min + f * (max - min));
  }
  const down = (e) => { if (decor) return; drag = true; el.setPointerCapture(e.pointerId); fromPointer(e); };
  const move = (e) => { if (drag) fromPointer(e); };
  const up = () => (drag = false);
  const step = () => (steps > 1 ? (max - min) / (steps - 1) : (max - min) / 20);
  function key(e) {
    if (decor) return;
    const d = { ArrowRight: 1, ArrowUp: 1, ArrowLeft: -1, ArrowDown: -1 }[e.key];
    if (d) { e.preventDefault(); set(value + d * step()); }
    else if (e.key === 'Home') set(min); else if (e.key === 'End') set(max);
  }
  function wheel(e) { if (decor) return; e.preventDefault(); set(value + (e.deltaY < 0 ? 1 : -1) * step()); }
</script>

<div class="kb" class:decor style="--s:{size};--rot:{rot}deg">
  <div class="scale" aria-hidden="true">{#each ticks as t}<i style="--a:{A0 + (t / 10) * (A1 - A0)}deg" class:big={t % 5 === 0}></i>{/each}<b class="n0">0</b><b class="n10">10</b></div>
  <div class="body" bind:this={el} role={decor ? 'presentation' : 'slider'} tabindex={decor ? -1 : 0} aria-label={label} aria-valuemin={min} aria-valuemax={max} aria-valuenow={value} aria-valuetext={valueText || undefined}
    onpointerdown={down} onpointermove={move} onpointerup={up} onpointercancel={up} onkeydown={key} onwheel={wheel}>
    <span class="knurl"></span><span class="cap"></span><span class="ptr"></span>
  </div>
  {#if label}<span class="lab">{label}</span>{/if}
</div>

<style>
  .kb { position: relative; display: inline-grid; justify-items: center; gap: .5em; width: var(--s); }
  .scale { position: absolute; inset: 0; aspect-ratio: 1; pointer-events: none; }
  .scale i { position: absolute; left: 50%; top: 50%; width: 1.5px; height: 6%; margin-left: -.75px; background: #6b5a36; transform: rotate(var(--a)) translateY(calc(var(--s) * -.5)); transform-origin: 50% 0; }
  .scale i { transform-origin: 50% 0; transform: translateY(calc(var(--s) * -.5 - .1rem)) rotate(0); }
  .scale i { transform: rotate(var(--a)) translateY(calc(var(--s) * -.5 - .1rem)); transform-origin: 50% 0; position: absolute; top: calc(50% + 0px); }
  .scale i.big { height: 9%; background: #c9a45c; width: 2px; }
  .scale b { position: absolute; bottom: -.1em; font: 600 .55rem var(--font-body, sans-serif); color: #8f8670; letter-spacing: .06em; } .n0 { left: 6%; } .n10 { right: 6%; }
  .body { position: relative; width: 76%; aspect-ratio: 1; margin-top: 12%; border-radius: 50%; cursor: grab; touch-action: none; outline: none; transform: rotate(var(--rot)); transition: transform .12s linear;
    background: conic-gradient(from 0deg, #e9d8a8, #8c7440, #f3e6bd, #6e5a2e, #e9d8a8 25%, #8c7440 35%, #f3e6bd 50%, #6e5a2e 65%, #e9d8a8 75%, #8c7440, #e9d8a8);
    box-shadow: 0 .9rem 1.4rem rgba(0,0,0,.7), 0 0 0 .22rem #17130d, 0 0 0 .3rem #3a2f1c, inset 0 0 0 1px rgba(255,255,255,.35); }
  .body:active { cursor: grabbing; } .body:focus-visible { box-shadow: 0 .9rem 1.4rem rgba(0,0,0,.7), 0 0 0 .22rem #17130d, 0 0 0 .4rem #f2eadb; }
  .decor .body { cursor: default; }
  .knurl { position: absolute; inset: 0; border-radius: 50%; background: repeating-conic-gradient(rgba(0,0,0,.34) 0 2.5deg, transparent 2.5deg 5deg); -webkit-mask: radial-gradient(circle, transparent 66%, #000 67%); mask: radial-gradient(circle, transparent 66%, #000 67%); }
  .cap { position: absolute; inset: 18%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #fff6dc, #c9a45c 45%, #6e5a2e 100%), conic-gradient(#fff, #bbb, #fff); box-shadow: inset 0 0 0 1px rgba(0,0,0,.35), 0 .15rem .4rem rgba(0,0,0,.5); }
  .cap::after { content: ''; position: absolute; inset: 0; border-radius: 50%; background: repeating-radial-gradient(circle, rgba(255,255,255,.12) 0 1px, transparent 1px 3px); mix-blend-mode: overlay; }
  .ptr { position: absolute; left: 50%; top: 4%; width: 7%; height: 26%; margin-left: -3.5%; border-radius: 2px; background: #1a1409; box-shadow: 0 0 0 1px rgba(255,236,190,.25); }
  .lab { font: 600 .62rem var(--font-body, sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #b3a78f; margin-top: .3rem; }
  @media (prefers-reduced-motion: reduce) { .body { transition: none; } }
</style>
