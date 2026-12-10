<script>
  // Metall-Sammelkarte: Kippen mit dem Zeiger, wandernder Glanz, Folien-Schimmer, Umdrehen per Klick/Enter.
  // Vorderseite = Slot "front" (Messung), Rückseite = Slot "back" (Erinnerung vs. Messung).
  let { width = '19rem', serial = '', label = 'Karte', front, back, flipped = $bindable(false), variant = 'card', flippable = true, tint = ['#4a3a8c', '#1d1240', '#3a1f5c'], glow = '#c39bff', onhover = () => {}, onleave = () => {} } = $props();
  let el, rx = $state(0), ry = $state(0), mx = $state(50), my = $state(50), hov = $state(false);
  const calm = typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Glanz und Folie folgen dem Zeiger mit Trägheit (sanftes Nachziehen statt 1:1), damit nichts flackert.
  let tx = 50, ty = 50, raf = 0;
  const glide = () => {
    mx += (tx - mx) * .07; my += (ty - my) * .07;
    if (Math.abs(tx - mx) + Math.abs(ty - my) > .08) raf = requestAnimationFrame(glide); else { mx = tx; my = ty; raf = 0; }
  };
  function move(e) {
    if (calm) return; const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    ry = (x - .5) * 14; rx = (.5 - y) * 11; tx = x * 100; ty = y * 100; if (!raf) raf = requestAnimationFrame(glide); if (!hov) onhover(); hov = true;
  }
  const leave = () => { rx = ry = 0; tx = ty = 50; if (!raf) raf = requestAnimationFrame(glide); if (hov) onleave(); hov = false; };
  const key = (e) => { if (e.target === e.currentTarget && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); flip(); } };
  const flip = () => { if (flippable) flipped = !flipped; };
</script>

<div class="card3d {variant}" style="--w:{width}">
  <div class="tilt" bind:this={el} style="--hc:{glow};--rx:{rx}deg;--ry:{ry}deg;--mx:{mx}%;--my:{my}%;--ca:{tint[0]};--cb:{tint[1]};--cc:{tint[2]}" onpointermove={move} onpointerleave={leave}>
    <div class="flipper" class:flipped class:hov onclick={flip} onkeydown={key} role={flippable ? 'button' : 'group'} tabindex={flippable ? 0 : -1} aria-label={flippable ? `${label} – umdrehen` : label} aria-pressed={flippable ? flipped : undefined}>
      <span class="face front"><span class="in">{@render front?.()}</span><i class="foil"></i><i class="glare"></i>{#if serial}<em class="serial">{serial}</em>{/if}</span>
      {#if flippable}<span class="face back"><span class="in">{@render back?.()}</span><i class="foil"></i><i class="glare"></i></span>{/if}
    </div>
  </div>
</div>

<style>
  .card3d { width: var(--w); aspect-ratio: 5 / 7.4; perspective: 1100px; }
  .tilt { width: 100%; height: 100%; transform-style: preserve-3d; transform: rotateX(var(--rx)) rotateY(var(--ry)); transition: transform .35s cubic-bezier(.2,.8,.2,1); }
  .flipper { will-change: transform; position: relative; display: block; width: 100%; height: 100%; padding: 0; border: 0; background: none; cursor: pointer; transform-style: preserve-3d; transition: transform .62s cubic-bezier(.3,1.05,.4,1); text-align: left; color: inherit; font: inherit; }
  .flipper.flipped { transform: rotateY(180deg); } .flipper:focus-visible { outline: 2px solid #f2eadb; outline-offset: 6px; border-radius: 1.4rem; }
  .face { position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden; overflow: hidden; border-radius: 1.5rem 1.5rem 1.5rem 3.2rem;
    background: linear-gradient(155deg, var(--ca) 0%, var(--cb) 38%, #100b1e 62%, var(--cc) 100%);
    box-shadow: 0 0 0 1px rgba(230,220,255,.6), 0 0 0 .32rem #120c24, 0 0 0 .38rem rgba(195,155,255,.75), 0 1.6rem 3rem rgba(0,0,0,.7); }
  /* Rückseite/Vorderseite zusätzlich per visibility ausblenden (backface-visibility reicht mit Blend-Modes nicht). Der Wechsel passiert beim 90°-Durchgang der Drehung (Kurve .3,1.05,.4,1 über .62 s erreicht 90° nach ca. .1 s); ein längerer Versatz ließ die Vorderseite durchscheinen. */
  .face.front { transition: visibility 0s linear .095s; } .flipper.flipped .face.front { visibility: hidden; }
  .face.back { visibility: hidden; transition: visibility 0s linear .095s; } .flipper.flipped .face.back { visibility: visible; }
  .face.back { transform: rotateY(180deg); background: linear-gradient(155deg, var(--cb), #100b1e 55%, var(--cc)); }
  .in { position: absolute; inset: 0; display: block; padding: 7% 8%; z-index: 2; }
  .foil { position: absolute; inset: 0; z-index: 3; pointer-events: none; mix-blend-mode: color-dodge; opacity: .0; transition: opacity .4s;
    background: linear-gradient(115deg, transparent 20%, rgba(255,150,160,.55) 34%, rgba(255,230,150,.55) 42%, rgba(140,230,200,.55) 50%, rgba(150,180,255,.5) 58%, transparent 72%);
    background-size: 220% 220%; background-position: calc(var(--mx) * .6) calc(var(--my) * .6); filter: saturate(.4) brightness(.85); }
  .glare { position: absolute; inset: 0; z-index: 4; pointer-events: none; opacity: 0; transition: opacity .3s; background: radial-gradient(circle at var(--mx) var(--my), rgba(255,244,210,.26), transparent 24%); mix-blend-mode: soft-light; }
  .hov .foil { opacity: .32; } .hov .glare { opacity: 1; }
  .flipper:not(.hov) .foil { opacity: .1; }
  .serial { position: absolute; z-index: 5; right: .9rem; bottom: .7rem; font: 600 0.75rem var(--font-body, sans-serif); letter-spacing: .22em; text-transform: uppercase; color: #8f8670; font-style: normal; }
  /* Variante "door": Eingang statt Sammelkarte – Torbogen-Form, keine Metallfassung, kein Folienrand */
  .door .face { border-radius: 50% 50% 1.1rem 1.1rem / 22% 22% 1.1rem 1.1rem; background: radial-gradient(120% 70% at 50% 0%, color-mix(in oklab, var(--ca) 80%, #fff 8%), transparent 70%), linear-gradient(180deg, var(--cb), #0b0716 78%); box-shadow: 0 0 0 1.5px color-mix(in oklab, var(--ca) 70%, #fff 20%), 0 1.4rem 2.6rem rgba(0,0,0,.6), 0 0 3rem color-mix(in oklab, var(--ca) 45%, transparent); }
  .door .face.back { background: linear-gradient(180deg, var(--cb), #0b0716 80%); }
  .door .foil, .door .glare { display: none; }
  /* Eigene Weltfarbe erscheint erst beim Hovern/Fokussieren (Ruhezustand bleibt neutral) */
  .door .face.front::after { content: ''; position: absolute; inset: 0; z-index: 1; pointer-events: none; opacity: 0; transition: opacity .5s ease; border-radius: inherit;
    background: radial-gradient(55% 38% at var(--mx, 50%) var(--my, 20%), rgba(255,255,255,.34), transparent 70%),
      linear-gradient(160deg, rgba(255,255,255,.22), rgba(255,255,255,0) 38%),
      radial-gradient(120% 70% at 50% 0%, color-mix(in oklab, var(--hc) 78%, #fff 8%), transparent 74%),
      linear-gradient(180deg, color-mix(in oklab, var(--hc) 38%, #0b0716), color-mix(in oklab, var(--hc) 8%, transparent) 85%);
    backdrop-filter: blur(7px) saturate(1.35); -webkit-backdrop-filter: blur(7px) saturate(1.35);
    box-shadow: inset 0 0 0 1.5px rgba(255,255,255,.38), inset 0 1.6rem 3rem -1rem rgba(255,255,255,.22); }
  .door .flipper.hov .face.front::after, .door .tilt:focus-within .face.front::after { opacity: .9; }
  @media (prefers-reduced-motion: reduce) { .tilt, .flipper { transition: none; } }
</style>
