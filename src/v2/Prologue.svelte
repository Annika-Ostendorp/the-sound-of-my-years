<script>
  // Dachboden-Prolog: Kiste finden -> Kamerafahrt -> durchwühlen -> Tonband ins Gerät, Dia-Magazin in den Projektor.
  import { onMount } from 'svelte';
  let { ondone = () => {} } = $props();
  let stage = $state(0); // 0 weit · 1 Kiste offen · 2 beide eingelegt · 3 Licht
  let reel = $state({ x: 0, y: 0, in: false }), mag = $state({ x: 0, y: 0, in: false });
  let dust, scene, drag = null;
  const junk = [
    { t: 'Postkarten', r: -8, x: 14, y: 52 }, { t: 'Kabel', r: 6, x: 70, y: 60 }, { t: 'Quittung ’09', r: -3, x: 40, y: 72 },
  ];
  function down(e, o, name) {
    if (stage !== 1 || o.in) return;
    drag = { o, name, sx: e.clientX, sy: e.clientY, ox: o.x, oy: o.y }; e.currentTarget.setPointerCapture(e.pointerId);
  }
  function move(e) { if (!drag) return; drag.o.x = drag.ox + e.clientX - drag.sx; drag.o.y = drag.oy + e.clientY - drag.sy; }
  function up(e) {
    if (!drag) return; const { o, name } = drag; drag = null;
    const slot = scene?.querySelector(name === 'reel' ? '.slot.deck' : '.slot.proj')?.getBoundingClientRect();
    const r = e.currentTarget.getBoundingClientRect();
    if (slot && Math.abs(r.x + r.width / 2 - (slot.x + slot.width / 2)) < slot.width * .7 && Math.abs(r.y + r.height / 2 - (slot.y + slot.height / 2)) < slot.height * .7) dock(name);
  }
  function dock(name) { (name === 'reel' ? reel : mag).in = true; if (reel.in && mag.in) setTimeout(() => (stage = 2, setTimeout(finish, 1800)), 500); }
  function finish() { stage = 3; setTimeout(ondone, 1400); }
  onMount(() => {
    const c = dust, ctx = c.getContext('2d'); let w, h, raf; const P = Array.from({ length: 70 }, () => ({ x: Math.random(), y: Math.random(), s: Math.random() * 1.6 + .3, v: Math.random() * .0004 + .0001 }));
    const fit = () => { w = c.width = c.clientWidth; h = c.height = c.clientHeight; }; fit(); addEventListener('resize', fit);
    const loop = () => { ctx.clearRect(0, 0, w, h); for (const p of P) { p.y -= p.v; p.x += Math.sin(p.y * 40) * .0003; if (p.y < 0) p.y = 1; const a = Math.max(0, 1 - Math.abs(p.x - .62) * 3); ctx.fillStyle = `rgba(240,225,190,${a * .55})`; ctx.beginPath(); ctx.arc(p.x * w, p.y * h, p.s, 0, 7); ctx.fill(); } raf = requestAnimationFrame(loop); };
    loop(); return () => { cancelAnimationFrame(raf); removeEventListener('resize', fit); };
  });
</script>

<section class="pro" class:s1={stage >= 1} class:s2={stage >= 2} class:s3={stage >= 3} bind:this={scene} aria-label="Prolog: Dachboden">
  <div class="wall"></div>
  <div class="rafters"><i></i><i></i><i></i><i></i><i></i></div>
  <div class="win"></div><div class="beam"></div>
  <div class="floor"></div>
  <canvas bind:this={dust} class="dust"></canvas>

  <div class="cam">
    <button class="box" onclick={() => stage === 0 && (stage = 1)} aria-label="Kiste öffnen" disabled={stage > 0}>
      <span class="lid"></span><span class="body"><em>1987 – 2026</em></span>
    </button>
    {#each junk as j}<span class="junk" style="left:{j.x}%;top:{j.y}%;transform:rotate({j.r}deg)">{j.t}</span>{/each}
  </div>

    <div class="items">
      <div class="item reel" class:in={reel.in} style="transform:translate({reel.x}px,{reel.y}px)" role="button" tabindex="0" aria-label="Tonband" onpointerdown={(e) => down(e, reel, 'reel')} onpointermove={move} onpointerup={up} ondblclick={() => dock('reel')}>
        <svg viewBox="0 0 80 80"><circle cx="40" cy="40" r="36" fill="#1a1713" stroke="#c9a45c"/><circle cx="40" cy="40" r="26" fill="none" stroke="#6b5a36"/><circle cx="40" cy="40" r="7" fill="#c9a45c"/><g stroke="#c9a45c"><path d="M40 14v16M40 50v16M14 40h16M50 40h16"/></g></svg><b>Tonband</b></div>
      <div class="item mag" class:in={mag.in} style="transform:translate({mag.x}px,{mag.y}px)" role="button" tabindex="0" aria-label="Dia-Magazin" onpointerdown={(e) => down(e, mag, 'mag')} onpointermove={move} onpointerup={up} ondblclick={() => dock('mag')}>
        <svg viewBox="0 0 90 60"><rect x="2" y="8" width="86" height="44" rx="4" fill="#1a1713" stroke="#c9a45c"/><g fill="#2c261c" stroke="#6b5a36"><rect x="8" y="14" width="12" height="32"/><rect x="24" y="14" width="12" height="32"/><rect x="40" y="14" width="12" height="32"/><rect x="56" y="14" width="12" height="32"/><rect x="72" y="14" width="10" height="32"/></g></svg><b>Dia-Magazin</b></div>
    </div>
    <div class="slot deck" class:ok={reel.in}><svg viewBox="0 0 120 70"><rect x="2" y="2" width="116" height="66" rx="6" fill="none" stroke="currentColor" stroke-dasharray="4 4"/><circle cx="36" cy="35" r="18" fill="none" stroke="currentColor"/><circle cx="84" cy="35" r="18" fill="none" stroke="currentColor"/></svg><span>Tonbandgerät</span></div>
    <div class="slot proj" class:ok={mag.in}><svg viewBox="0 0 120 70"><rect x="2" y="14" width="86" height="46" rx="6" fill="none" stroke="currentColor" stroke-dasharray="4 4"/><circle cx="104" cy="37" r="12" fill="none" stroke="currentColor"/></svg><span>Diaprojektor</span></div>

  <p class="cap">
    {#if stage === 0}Auf dem Dachboden steht eine Kiste. <small>Öffne sie.</small>
    {:else if stage === 1}Beides gehört zusammen. <small>Zieh das Tonband ins Gerät und das Magazin in den Projektor.</small>
    {:else if stage === 2}Es knackt. Etwas läuft an.{/if}
  </p>
  <button class="skip" onclick={finish}>Überspringen</button>
  <div class="flash"></div>
</section>

<style>
  .pro { position: fixed; inset: 0; z-index: 50; background: #07060a; overflow: hidden; color: #f2eadb; font-family: 'Inter', system-ui, sans-serif; transition: opacity 1.2s; }
  .pro.s3 { opacity: 0; pointer-events: none; }
  .wall { position: absolute; inset: 0; background: radial-gradient(ellipse 60% 70% at 62% 30%, #1d2230 0%, #0c0a0a 62%, #050405 100%); }
  .rafters i { position: absolute; top: -10%; width: 3.2vw; height: 120%; background: linear-gradient(90deg, #0b0705, #1a110a 50%, #090604); transform-origin: top; }
  .rafters i:nth-child(1) { left: 6%; transform: skewX(-9deg); } .rafters i:nth-child(2) { left: 24%; transform: skewX(-4deg); } .rafters i:nth-child(3) { left: 46%; } .rafters i:nth-child(4) { left: 70%; transform: skewX(5deg); } .rafters i:nth-child(5) { left: 90%; transform: skewX(10deg); }
  .win { position: absolute; left: 56%; top: 8%; width: 12vw; height: 18vw; background: linear-gradient(#cfe0ff, #8fa6d6); opacity: .55; filter: blur(2px); clip-path: polygon(0 8%, 100% 0, 100% 100%, 0 92%); }
  .beam { position: absolute; left: 52%; top: 12%; width: 26vw; height: 100%; background: linear-gradient(180deg, rgba(190,210,255,.28), rgba(190,210,255,.02) 80%); clip-path: polygon(24% 0, 52% 0, 100% 100%, 0 100%); filter: blur(10px); mix-blend-mode: screen; }
  .floor { position: absolute; left: -10%; right: -10%; bottom: 0; height: 36%; background: repeating-linear-gradient(90deg, #120c08 0 9vw, #0a0705 9vw 9.3vw); transform: perspective(500px) rotateX(58deg); transform-origin: bottom; opacity: .9; }
  .dust { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
  .cam { position: absolute; inset: 0; transform-origin: 62% 74%; transition: transform 2.4s cubic-bezier(.6,.0,.2,1); }
  .s1 .cam { transform: scale(1.55) translateY(-4%); }
  .box { position: absolute; left: 50%; top: 66%; width: 22vw; min-width: 190px; aspect-ratio: 1.7; transform: translateX(-50%); background: none; border: 0; cursor: pointer; padding: 0; }
  .box:disabled { cursor: default; }
  .box .body { position: absolute; inset: 20% 0 0; background: linear-gradient(#2a1b10, #170e08); border: 1px solid #3a2815; display: grid; place-items: end center; padding-bottom: 8%; box-shadow: 0 30px 60px #000; }
  .box em { font: 400 .8rem 'Mansalva', cursive; color: #c9a45c; font-style: normal; }
  .box .lid { position: absolute; inset: 0 0 74%; background: linear-gradient(#3a2815, #22160c); border: 1px solid #4a3318; transform-origin: top; transition: transform 1.2s .8s; z-index: 2; }
  .s1 .box .lid { transform: perspective(300px) rotateX(-110deg); }
  .box:not(:disabled):hover .lid { transform: perspective(300px) rotateX(-12deg); }
  .box:not(:disabled) { animation: pulse 2.6s infinite; } @keyframes pulse { 50% { filter: drop-shadow(0 0 22px rgba(201,164,92,.35)); } }
  .junk { position: absolute; font: 400 .72rem 'Mansalva', cursive; color: #8a7a5a; opacity: 0; transition: opacity 1s 1.8s; border: 1px solid #3a2f1c; padding: .3rem .6rem; background: #14100a; }
  .s1 .junk { opacity: .85; }
  .items { position: absolute; left: 50%; top: 40%; width: 22vw; min-width: 190px; transform: translateX(-50%); display: flex; gap: 2vw; justify-content: center; opacity: 0; transition: opacity 1s 1.6s; z-index: 5; }
  .s1 .items { opacity: 1; }
  .item { width: 8vw; min-width: 76px; touch-action: none; cursor: grab; text-align: center; transition: filter .3s; }
  .item:hover { filter: drop-shadow(0 0 14px rgba(201,164,92,.5)); } .item:active { cursor: grabbing; }
  .item b { display: block; font: 400 .62rem 'Inter'; letter-spacing: .18em; text-transform: uppercase; color: #b3a78f; margin-top: .3rem; }
  .item.in { opacity: 0; pointer-events: none; transition: opacity .6s; }
  .slot { position: absolute; bottom: 4%; width: 15vw; min-width: 140px; color: #6b5a36; text-align: center; opacity: 0; transition: opacity 1s 2s, color .6s; font: 400 .62rem 'Inter'; letter-spacing: .18em; text-transform: uppercase; }
  .s1 .slot { opacity: 1; } .slot.ok { color: #e0be7e; filter: drop-shadow(0 0 16px rgba(224,190,126,.6)); }
  .slot.deck { left: 14%; } .slot.proj { right: 14%; } .slot svg { width: 100%; display: block; } .slot span { display: block; margin-top: .4rem; }
  .cap { position: absolute; left: 0; right: 0; top: 10%; text-align: center; font: 400 clamp(1.1rem, 2.4vw, 1.9rem) 'Mansalva', cursive; color: #e8dcc0; text-shadow: 0 0 20px #000; margin: 0; padding: 0 1rem; }
  .cap small { display: block; font: 400 .72rem 'Inter'; letter-spacing: .2em; text-transform: uppercase; color: #8f8670; margin-top: .6rem; }
  .skip { position: absolute; right: 1.2rem; top: 1.2rem; background: none; border: 1px solid #3a2f1c; color: #8f8670; padding: .4rem .9rem; border-radius: 99px; font: 400 .68rem 'Inter'; letter-spacing: .14em; text-transform: uppercase; cursor: pointer; }
  .skip:hover { color: #f2eadb; border-color: #c9a45c; }
  .flash { position: absolute; inset: 0; background: #f6ecd2; opacity: 0; pointer-events: none; }
  .s2 .flash { animation: fl 1.9s forwards; } @keyframes fl { 60% { opacity: 0 } 80% { opacity: .9 } 100% { opacity: 1 } }
  @media (prefers-reduced-motion: reduce) { .cam, .box .lid { transition-duration: .01s; } .box { animation: none; } }
</style>
