<script>
  // Welt 06, erster Auftritt: Spannung vor dem Namen. Erst die Frage im Dunkeln, dann Scheinwerfer, dann leuchten die vier Buchstaben nacheinander auf.
  import { onMount } from 'svelte';
  import gravity from '../../data/worlds/gravity.json';
  const top = gravity.artists[0];
  let stage = $state(0), host, plays = $state(0);
  const L = ['R', 'A', 'Y', 'E'];
  onMount(() => {
    const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (still) { stage = 4; plays = top.plays; return; }
    let tms = [];
    const io = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return; io.disconnect();
      stage = 1;
      tms.push(setTimeout(() => (stage = 2), 2200), setTimeout(() => (stage = 3), 3400), setTimeout(() => { stage = 4; const t0 = performance.now(); const step = (n) => { const k = Math.min(1, (n - t0) / 1800); plays = Math.round(top.plays * (1 - Math.pow(1 - k, 4))); if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step); }, 3400 + 4 * 650 + 500));
    }, { threshold: 0.35 }); io.observe(host);
    return () => { io.disconnect(); tms.forEach(clearTimeout); };
  });
</script>

<section class="rr s{stage}" bind:this={host} aria-label="RAYE">
  <div class="drape" aria-hidden="true"></div>
  <div class="beam l" aria-hidden="true"></div><div class="beam r" aria-hidden="true"></div>
  <p class="q" aria-hidden={stage > 1}>Who walked next to me, all year?</p>
  <h2 class="mq" aria-label="RAYE">{#each L as c, i}<span style="--i:{i}" data-t={c} aria-hidden="true">{c}</span>{/each}</h2>
  <p class="cap" aria-live="polite"><span>My most played artist</span><b>{plays.toLocaleString('en-US')}</b><small>plays in 2026</small></p>
  <div class="steps" aria-hidden="true"></div>
  <p class="hint" aria-hidden="true">the house lights go down <span>↓</span></p>
</section>

<style>
  .rr { position: relative; min-height: 100svh; display: grid; place-items: center; overflow: hidden; background: #12050c; color: #efe3d2; isolation: isolate; }
  .rr::after { content: ''; position: absolute; left: 0; right: 0; bottom: 0; height: 22vh; z-index: 5; pointer-events: none; background: linear-gradient(transparent, #100B1E); }
  .drape { position: absolute; inset: 0; z-index: -2; background: repeating-linear-gradient(90deg, #2a050d 0, #8d1127 2.6vw, #e0263f 3.7vw, #9c1429 4.8vw, #2a050d 7.4vw), #2a050d; opacity: 0; transition: opacity 1.8s ease; } .s3 .drape, .s4 .drape { opacity: .9; }
  .drape::after { content: ''; position: absolute; inset: 0; background: radial-gradient(ellipse 55% 60% at 50% 48%, transparent, rgba(8,1,4,.85) 88%), linear-gradient(#000 0, transparent 22%, transparent 68%, #12050c); }
  .beam { position: absolute; top: 0; width: 26vw; height: 100%; z-index: -1; background: linear-gradient(rgba(255,214,170,.55), transparent 82%); clip-path: polygon(48% 0, 52% 0, 100% 100%, 0 100%); filter: blur(6px); opacity: 0; transition: opacity 2.2s ease .5s; } .s3 .beam, .s4 .beam { opacity: .5; }
  .beam.l { left: 18vw; transform: rotate(8deg); transform-origin: 50% 0; } .beam.r { right: 18vw; transform: rotate(-8deg); transform-origin: 50% 0; }
  .mq { margin: 0; width: 100%; display: flex; justify-content: center; align-items: center; gap: .02em; font: 800 min(21vw, 40vh)/.9 var(--font-family, 'Syne', sans-serif); letter-spacing: 0; position: relative; padding: 0 2vw; box-sizing: border-box; white-space: nowrap; }
  .mq span { position: relative; display: block; color: #efe3d2; opacity: 0; transform: scale(.9); text-shadow: 0 .03em 0 #b9a58f, 0 .06em 0 #8b7a68, 0 .1em .12em rgba(0,0,0,.7), 0 0 .5em rgba(255,200,120,.35); transition: opacity .12s linear, transform .7s cubic-bezier(.2,.8,.2,1); transition-delay: calc(var(--i) * .65s); }
  .s3 .mq span, .s4 .mq span { opacity: 1; transform: none; animation: flash 1.1s ease-out both; animation-delay: calc(var(--i) * .65s); }
  @keyframes flash { 0% { filter: brightness(3.2) blur(2px); } 100% { filter: none; } }
  .mq span::after { content: attr(data-t); position: absolute; inset: 0; background: radial-gradient(circle, #fff6d0 0 .016em, #ffc86a .026em, rgba(255,160,70,0) .045em) 0 0 / .085em .085em; -webkit-background-clip: text; background-clip: text; color: transparent; animation: twk 2.8s ease-in-out infinite; text-shadow: none; } @keyframes twk { 50% { filter: brightness(.75); } }
  .q { position: absolute; left: 0; right: 0; top: 50%; margin: -1.6rem 0 0; text-align: center; padding: 0 1.4rem; font: italic 400 clamp(1.8rem, 4.2vw, 4.4rem)/1.1 var(--font-editorial, 'Instrument Serif', serif); color: #F6E7CF; opacity: 0; transform: translateY(14px); filter: blur(8px); transition: opacity 1.1s ease, transform 1.2s ease, filter 1.1s ease; }
  .s1 .q { opacity: 1; transform: none; filter: none; } .s2 .q, .s3 .q, .s4 .q { opacity: 0; filter: blur(10px); transition-duration: .8s; }
  .cap { position: absolute; left: 0; right: 0; bottom: clamp(5.5rem, 17vh, 9rem); margin: 0; display: grid; justify-items: center; gap: .1rem; text-align: center; opacity: 0; transform: translateY(14px); transition: opacity 1.2s ease, transform 1.2s ease; }
  .s4 .cap { opacity: 1; transform: none; }
  .cap span { font: 700 clamp(.7rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; text-transform: uppercase; color: #E9B96A; }
  .cap b { font: 800 clamp(2.2rem, 5vw, 4.6rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #FFF3E0; font-variant-numeric: tabular-nums; }
  .cap small { font: 500 clamp(.8rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; color: #F3C9A6; }
  .steps { position: absolute; left: 0; right: 0; bottom: 0; height: 15vh; z-index: -1; background: repeating-linear-gradient(180deg, #e0263f 0 1.5vh, #9c1429 1.5vh 2.6vh, #5c0a18 2.6vh 3vh); -webkit-mask: linear-gradient(transparent, #000 80%); mask: linear-gradient(transparent, #000 80%); opacity: .8; }
  .hint { position: absolute; left: 0; right: 0; bottom: clamp(1.2rem, 4vh, 2.6rem); margin: 0; text-align: center; font: 600 .72rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; text-transform: uppercase; color: #F3D9B8; opacity: 0; transition: opacity 1.2s ease 2s; } .s4 .hint { opacity: .9; } .hint span { display: inline-block; animation: bob 1.8s ease-in-out infinite; } @keyframes bob { 50% { transform: translateY(5px); } }
  @media (prefers-reduced-motion: reduce) { .mq span::after, .hint span, .mq span { animation: none !important; } .drape, .beam, .mq span, .hint, .q, .cap { transition: none; } .q { display: none; } }
</style>
