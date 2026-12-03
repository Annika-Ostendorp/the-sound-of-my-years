<script>
  // Metall-Sammelkarte: Kippen mit dem Zeiger, wandernder Glanz, Folien-Schimmer, Umdrehen per Klick/Enter.
  // Vorderseite = Slot "front" (Messung), Rückseite = Slot "back" (Erinnerung vs. Messung).
  let { width = '19rem', serial = '', label = 'Karte', front, back, flipped = $bindable(false), tint = ['#4a3a8c', '#1d1240', '#3a1f5c'], onhover = () => {}, onleave = () => {} } = $props();
  let el, rx = $state(0), ry = $state(0), mx = $state(50), my = $state(50), hov = $state(false);
  const calm = typeof matchMedia !== 'undefined' && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function move(e) {
    if (calm) return; const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    ry = (x - .5) * 22; rx = (.5 - y) * 18; mx = x * 100; my = y * 100; if (!hov) onhover(); hov = true;
  }
  const leave = () => { rx = ry = 0; mx = my = 50; if (hov) onleave(); hov = false; };
  const key = (e) => { if (e.target === e.currentTarget && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); flip(); } };
  const flip = () => (flipped = !flipped);
</script>

<div class="card3d" style="--w:{width}">
  <div class="tilt" bind:this={el} style="--rx:{rx}deg;--ry:{ry}deg;--mx:{mx}%;--my:{my}%;--ca:{tint[0]};--cb:{tint[1]};--cc:{tint[2]}" onpointermove={move} onpointerleave={leave}>
    <div class="flipper" class:flipped class:hov onclick={flip} onkeydown={key} role="button" tabindex="0" aria-label="{label} – umdrehen" aria-pressed={flipped}>
      <span class="face front"><span class="in">{@render front?.()}</span><i class="foil"></i><i class="glare"></i>{#if serial}<em class="serial">{serial}</em>{/if}</span>
      <span class="face back"><span class="in">{@render back?.()}</span><i class="foil"></i><i class="glare"></i></span>
    </div>
  </div>
</div>

<style>
  .card3d { width: var(--w); aspect-ratio: 5 / 7.4; perspective: 1100px; }
  .tilt { width: 100%; height: 100%; transform-style: preserve-3d; transform: rotateX(var(--rx)) rotateY(var(--ry)); transition: transform .35s cubic-bezier(.2,.8,.2,1); }
  .flipper { position: relative; display: block; width: 100%; height: 100%; padding: 0; border: 0; background: none; cursor: pointer; transform-style: preserve-3d; transition: transform .9s cubic-bezier(.3,1.1,.4,1); text-align: left; color: inherit; font: inherit; }
  .flipper.flipped { transform: rotateY(180deg); } .flipper:focus-visible { outline: 2px solid #f2eadb; outline-offset: 6px; border-radius: 1.4rem; }
  .face { position: absolute; inset: 0; backface-visibility: hidden; -webkit-backface-visibility: hidden; overflow: hidden; border-radius: 1.5rem 1.5rem 1.5rem 3.2rem;
    background: linear-gradient(155deg, var(--ca) 0%, var(--cb) 38%, #100b1e 62%, var(--cc) 100%);
    box-shadow: 0 0 0 1px rgba(230,220,255,.6), 0 0 0 .32rem #120c24, 0 0 0 .38rem rgba(195,155,255,.75), 0 1.6rem 3rem rgba(0,0,0,.7); }
  .face.back { transform: rotateY(180deg); background: linear-gradient(155deg, var(--cb), #100b1e 55%, var(--cc)); }
  .in { position: absolute; inset: 0; display: block; padding: 7% 8%; z-index: 2; }
  .foil { position: absolute; inset: 0; z-index: 3; pointer-events: none; mix-blend-mode: color-dodge; opacity: .0; transition: opacity .4s;
    background: linear-gradient(115deg, transparent 20%, rgba(255,150,160,.55) 34%, rgba(255,230,150,.55) 42%, rgba(140,230,200,.55) 50%, rgba(150,180,255,.5) 58%, transparent 72%);
    background-size: 220% 220%; background-position: calc(var(--mx) * 1.2) calc(var(--my) * 1.2); filter: saturate(.55) brightness(.9); }
  .glare { position: absolute; inset: 0; z-index: 4; pointer-events: none; opacity: 0; transition: opacity .3s; background: radial-gradient(circle at var(--mx) var(--my), rgba(255,244,210,.35), transparent 45%); mix-blend-mode: soft-light; }
  .hov .foil { opacity: .55; } .hov .glare { opacity: 1; }
  .flipper:not(.hov) .foil { opacity: .16; }
  .serial { position: absolute; z-index: 5; right: .9rem; bottom: .7rem; font: 600 .55rem var(--font-body, sans-serif); letter-spacing: .22em; text-transform: uppercase; color: #8f8670; font-style: normal; }
  @media (prefers-reduced-motion: reduce) { .tilt, .flipper { transition: none; } }
</style>
