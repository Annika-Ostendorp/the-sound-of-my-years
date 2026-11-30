<script>
  // Eingang einer Welt: jede Welt hat ihr eigenes Eingangsbild (kind), das beim Betreten weich einläuft.
  // kind: rings | vinyl | jukebox | curtain | spiral | sleeves
  import { onMount } from 'svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import './world.css';
  let { id = '', kind = 'rings', eyebrow = '', numeral = '02', title = '', em = '', lead = '', chips = [], palette = {}, hint = 'scroll to enter' } = $props();
  let on = $state(false), host;
  onMount(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { on = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { on = true; io.disconnect(); } }, { threshold: 0.2 }); io.observe(host); return () => io.disconnect();
  });
</script>

<header class="we {kind}" class:on bind:this={host} {id} style="--a1:{palette.a1 ?? '#FF945A'};--a2:{palette.a2 ?? '#F660B9'};--a3:{palette.a3 ?? '#C39BFF'};--bg:{palette.bg ?? '#100B1E'}">
  <div class="vis" aria-hidden="true">
    {#if kind === 'rings'}<i></i><i></i><i></i><i></i>
    {:else if kind === 'vinyl'}<div class="rec"><div class="lbl"></div></div><div class="arm"></div>
    {:else if kind === 'jukebox'}<div class="arch"><span></span><span></span><span></span><span></span></div>
    {:else if kind === 'curtain'}<div class="cur l"></div><div class="cur r"></div><div class="spot"></div>
    {:else if kind === 'spiral'}<div class="sw"></div><div class="sw s2"></div>
    {:else if kind === 'sleeves'}<div class="sl a"></div><div class="sl b"></div><div class="sl c"></div>{/if}
  </div>
  <div class="num" aria-hidden="true">{numeral}</div>
  <div class="in">
    <p class="eye" use:cinematicReveal={{ y: 20, blur: 8 }}><span></span>{eyebrow}</p>
    <h2 use:cinematicReveal={{ y: 50, blur: 16 }}>{title}<br /><em>{em}</em></h2>
    <p class="lead" use:cinematicReveal={{ y: 36 }}>{lead}</p>
    {#if chips.length}
      <div class="chips" use:cinematicReveal={{ y: 30 }}>
        {#each chips as c}<a class="chip" href={`#${c.id}`}><b>{c.n}</b>{c.label}</a>{/each}
      </div>
    {/if}
  </div>
  <p class="hint" aria-hidden="true">{hint} <span>↓</span></p>
</header>

<style>
  .we { position: relative; min-height: 96vh; display: grid; align-items: center; padding: clamp(5rem, 11vw, 9rem) clamp(1.2rem, 5vw, 5rem); background: var(--bg); color: #f5e9f7; overflow: hidden; isolation: isolate; }
  .we::before { content: ''; position: absolute; inset: 0; z-index: -2; background: radial-gradient(ellipse 70% 45% at 50% 18%, color-mix(in oklab, var(--a1) 30%, transparent), transparent 70%), radial-gradient(ellipse 60% 50% at 50% 60%, color-mix(in oklab, var(--a2) 20%, transparent), transparent 72%); opacity: 0; transition: opacity 2.2s ease; }
  .we.on::before { opacity: 1; }
  /* weiche Kanten: oben aus dem Dunkel hinein, unten in die Fläche der Welt */
  .we::after { content: ''; position: absolute; left: 0; right: 0; top: 0; height: 24vh; z-index: -1; background: linear-gradient(#100B1E, transparent); pointer-events: none; }
  .vis { position: absolute; inset: 0; z-index: -1; pointer-events: none; -webkit-mask-image: linear-gradient(#000 62%, transparent 98%); mask-image: linear-gradient(#000 62%, transparent 98%); opacity: 0; transition: opacity 2s ease .2s; } .on .vis { opacity: 1; }
  .num { position: absolute; right: -2vw; top: 6vh; font: 800 clamp(12rem, 34vw, 40rem)/.8 var(--font-family, 'Syne', sans-serif); letter-spacing: -.08em; color: transparent; -webkit-text-stroke: 1.5px color-mix(in oklab, var(--a1) 40%, transparent); opacity: .5; z-index: -1; user-select: none; }
  .in { max-width: min(1900px, 92vw); width: 100%; margin: 0 auto; position: relative; }
  .eye { display: flex; align-items: center; gap: .9rem; margin: 0; font: 700 clamp(.8rem, .9vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; color: var(--a1); }
  .eye span { width: 40px; height: 1.5px; background: var(--a1); }
  h2 { margin: 1.4rem 0 0; font: 650 clamp(3.2rem, 9vw, 11rem)/.94 var(--font-family, 'Syne', sans-serif); letter-spacing: -.06em; color: #FFF3EE; }
  h2 em { font: italic 400 1.04em/1 var(--font-editorial, 'Instrument Serif', serif); letter-spacing: -.02em; background: linear-gradient(90deg, var(--a1), var(--a2)); -webkit-background-clip: text; background-clip: text; color: transparent; padding-right: .16em; }
  .lead { margin: 1.6rem 0 0; max-width: 36ch; font: 400 clamp(1.4rem, 2.5vw, 3rem)/1.2 var(--font-editorial, 'Instrument Serif', serif); color: #E6D0E4; }
  .chips { display: flex; flex-wrap: wrap; gap: .8rem; margin-top: 2.6rem; }
  .chip { display: inline-flex; align-items: baseline; gap: .6rem; padding: .7rem 1.3rem; border-radius: 999px; text-decoration: none; color: #FFE0C8; border: 1.5px solid color-mix(in oklab, var(--a1) 60%, transparent); font: 700 clamp(.78rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; transition: background .25s, transform .25s; background: rgba(255,255,255,.04); }
  .chip b { font: 700 1.15em var(--font-family, 'Syne', sans-serif); color: var(--a1); letter-spacing: 0; }
  .chip:hover { background: color-mix(in oklab, var(--a1) 22%, transparent); transform: translateY(-2px); }
  .chip:focus-visible { outline: 2px solid #FFC79A; outline-offset: 3px; }
  .hint { position: absolute; left: 0; right: 0; bottom: 2.2rem; text-align: center; margin: 0; font: 700 clamp(.7rem, .8vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .26em; text-transform: uppercase; color: #CDB5D2; }
  .hint span { display: inline-block; margin-left: .4rem; animation: bob 1.8s ease-in-out infinite; color: var(--a1); }
  @keyframes bob { 50% { transform: translateY(5px); } }

  /* rings */
  .rings i, .vis > i { position: absolute; left: 50%; top: 50%; width: 60vmin; height: 60vmin; margin: -30vmin; border-radius: 50%; border: 1px solid color-mix(in oklab, var(--a3) 45%, transparent); animation: pull 9s linear infinite; opacity: 0; }
  .vis > i:nth-child(2) { animation-delay: -2.2s; } .vis > i:nth-child(3) { animation-delay: -4.5s; } .vis > i:nth-child(4) { animation-delay: -6.7s; }
  @keyframes pull { 0% { transform: scale(2.4); opacity: 0; } 25% { opacity: .55; } 100% { transform: scale(.08); opacity: 0; } }
  /* vinyl */
  .rec { position: absolute; right: -14vmin; top: 50%; width: 84vmin; aspect-ratio: 1; margin-top: -42vmin; border-radius: 50%; background: repeating-radial-gradient(circle, #0b0716 0 5px, #1b1230 5px 6px), #0b0716; box-shadow: 0 0 0 2px rgba(255,255,255,.08), 0 0 120px color-mix(in oklab, var(--a2) 35%, transparent); transform: scale(.7) rotate(-40deg); transition: transform 2.6s cubic-bezier(.2,.8,.2,1); animation: spin 14s linear infinite; } .on .rec { transform: scale(1) rotate(0); }
  .rec::before { content: ''; position: absolute; inset: 0; border-radius: 50%; background: conic-gradient(from 30deg, transparent, color-mix(in oklab, var(--a1) 35%, transparent) 12%, transparent 28%, color-mix(in oklab, var(--a3) 30%, transparent) 55%, transparent 70%); }
  .lbl { position: absolute; inset: 34%; border-radius: 50%; background: radial-gradient(circle at 38% 30%, var(--a1), var(--a2) 70%); } .lbl::after { content: ''; position: absolute; inset: 44%; border-radius: 50%; background: #0b0716; }
  .arm { position: absolute; right: 6vmin; top: 8vh; width: 4px; height: 52vmin; background: linear-gradient(#e8dff0, #8c7fae); border-radius: 4px; transform-origin: top; transform: rotate(40deg); transition: transform 2.8s cubic-bezier(.3,.8,.2,1) .6s; opacity: .8; } .on .arm { transform: rotate(18deg); }
  /* jukebox */
  .arch { position: absolute; right: 7vw; bottom: -2vh; width: min(46vmin, 38vw); height: 82vmin; border-radius: 50% 50% 0 0 / 28% 28% 0 0; border: 3px solid var(--a1); box-shadow: 0 0 30px var(--a1), inset 0 0 40px color-mix(in oklab, var(--a1) 45%, transparent), 0 0 90px color-mix(in oklab, var(--a2) 50%, transparent); background: linear-gradient(180deg, color-mix(in oklab, var(--a2) 18%, transparent), transparent); transform: translateY(14%); transition: transform 2.4s cubic-bezier(.2,.8,.2,1); display: flex; justify-content: space-around; padding: 0 8%; } .on .arch { transform: translateY(0); }
  .arch span { width: 8%; margin-top: 22%; border-radius: 99px; background: linear-gradient(var(--a3), var(--a1), var(--a2), var(--a3)); background-size: 100% 300%; animation: bub 3.4s linear infinite; opacity: .75; } .arch span:nth-child(2) { animation-delay: -1s; } .arch span:nth-child(3) { animation-delay: -2s; } .arch span:nth-child(4) { animation-delay: -.5s; }
  @keyframes bub { to { background-position: 0 -300%; } }
  /* curtain */
  .cur { position: absolute; top: 0; bottom: 0; width: 52%; background: repeating-linear-gradient(90deg, #6d0f26 0 2.2rem, #8f1a35 2.2rem 4.4rem, #5a0b1d 4.4rem 6.6rem); box-shadow: inset 0 -80px 120px #12050c; transition: transform 3.2s cubic-bezier(.6,.05,.2,1) .3s; z-index: 2; } .cur.l { left: 0; } .cur.r { right: 0; } .on .cur.l { transform: translateX(-88%); } .on .cur.r { transform: translateX(88%); }
  .spot { position: absolute; left: 50%; top: -10%; width: 70vmin; height: 120%; margin-left: -35vmin; background: conic-gradient(from 160deg at 50% 0, transparent 0 5%, rgba(233,185,106,.35) 8% 12%, transparent 15% 100%); filter: blur(14px); opacity: 0; transition: opacity 3s ease 1.2s; z-index: 1; } .on .spot { opacity: 1; }
  /* spiral */
  .sw { position: absolute; right: -10vmin; top: 50%; width: 100vmin; aspect-ratio: 1; margin-top: -50vmin; border-radius: 50%; background: repeating-conic-gradient(from 0deg, color-mix(in oklab, var(--a1) 40%, transparent) 0 6deg, transparent 6deg 18deg); -webkit-mask: radial-gradient(circle, transparent 6%, #000 7%, transparent 68%); mask: radial-gradient(circle, transparent 6%, #000 7%, transparent 68%); animation: swirl 24s linear infinite; transform: scale(.4); transition: transform 3s cubic-bezier(.2,.8,.2,1); } .on .sw { transform: scale(1); } .sw.s2 { animation-direction: reverse; animation-duration: 40s; width: 70vmin; margin-top: -35vmin; right: 4vmin; opacity: .7; background: repeating-conic-gradient(from 6deg, color-mix(in oklab, var(--a2) 45%, transparent) 0 4deg, transparent 4deg 14deg); }
  @keyframes swirl { to { rotate: 360deg; } }
  /* sleeves */
  .sl { position: absolute; right: 6vw; top: 50%; width: 30vmin; aspect-ratio: 1; margin-top: -15vmin; border-radius: 6px; background: linear-gradient(135deg, var(--a1), var(--a2)); box-shadow: 0 30px 60px -20px #000; transition: transform 2.2s cubic-bezier(.2,.8,.2,1); transform: translateX(0) rotate(0) scale(.8); } .sl.b { background: linear-gradient(135deg, var(--a2), var(--a3)); } .sl.c { background: linear-gradient(135deg, var(--a3), var(--a1)); }
  .on .sl.a { transform: translateX(-34vmin) rotate(-10deg); } .on .sl.b { transform: translateX(-16vmin) rotate(0deg) translateY(-3vmin); } .on .sl.c { transform: translateX(2vmin) rotate(10deg); }
  @keyframes spin { to { rotate: 360deg; } }
  @media (max-width: 900px) { .vis { opacity: .5 !important; } }
  @media (prefers-reduced-motion: reduce) { .vis > i, .rec, .sw, .arch span, .hint span { animation: none; } .rec, .sw, .arch, .cur, .sl, .arm { transition: none; } }
</style>
