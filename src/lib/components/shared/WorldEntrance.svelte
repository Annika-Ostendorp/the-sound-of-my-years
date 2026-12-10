<script>
  // Eingang einer Welt: jede Welt hat ihr eigenes Eingangsbild (kind), das beim Betreten weich einläuft.
  // kind: rings | vinyl | jukebox | curtain | spiral | sleeves | marquee
  import { onMount } from 'svelte';
  import RayeDoorDemo from '../worlds/raye/RayeDoorDemo.svelte';
  import Aura from '../hardware/Aura.svelte';
  import previews from '../../data/worlds/previews.json';
  import { setSound, soundOn, playSample, preload, stop, subscribe, subscribeEnabled } from '../hardware/soundFx.js';
  import { findPreview } from '../../audio/preview.js';
  // Eintritts-Songs je Welt: Fallback, wenn previews.json keinen Eintrag hat (live bei Apple gesucht).
  const ENTRY_PICKS = { rhythm: ['Click Clack Symphony.', 'RAYE'], gravity: ['Here Comes The Night', 'Agnes'], eras: ['Overdrive', 'Maggie Rogers'], returning: ['Eastside', 'benny blanco'], raye: ['Winter Woman.', 'RAYE'], rabbit: ['Foreigner', 'BAYLI'], expectation: ['Merry Go Round', 'BTS'] };
  import raye from '../../data/worlds/raye.json';
  import './world.css';
  let { id = '', kind = 'rings', eyebrow = '', numeral = '02', title = '', em = '', lead = '', chips = [], palette = {}, hint = 'scroll to enter', bars = null } = $props();
  const HOURS = [.22, .14, .1, .08, .08, .12, .26, .42, .5, .46, .4, .44, .6, .52, .56, .62, .78, 1, .86, .7, .62, .5, .38, .3];
  const DESK = [1, .82, .66, .58, .46, .38, .3, .22];
  const COMEBACK = [0, 1, 2, 3, 4, 5, 6, 7, 8];
  const RM = raye.monthly.filter((m) => m.month >= '2023-01'), RMAX = Math.max(...RM.map((m) => m.minutes));
  const RPT = RM.map((m, i) => `${((i + 0.5) / RM.length) * 100},${100 - (m.minutes / RMAX) * 100}`).join(' L'), RAREA = `M0.5,100 L${RPT} L99.5,100 Z`, RLINE = `M${RPT}`;
  const ORBITS = [{ a: 44, b: 20, r: -25, t: 11, d: 2.6 }, { a: 66, b: 34, r: 40, t: 17, d: 2.2 }, { a: 86, b: 46, r: -60, t: 24, d: 3 }, { a: 102, b: 60, r: 12, t: 33, d: 2 }];
  let on = $state(false), host, now = $state(null), snd = $state(false), vis = $state(false), paused = $state(false), done = $state(false);
  const WID = { '02': 'rhythm', '03': 'gravity', '04': 'eras', '05': 'returning', '06': 'raye', '07': 'rabbit', '08': 'expectation' };
  let live = $state(null);
  const nz = (x) => (x || '').toLowerCase().replace(/\(.*?\)|\[.*?\]/g, '').replace(/[.'’]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  // Gespeicherte Probe nur nutzen, wenn sie zum gewünschten Song passt (nicht Acoustic/Live-Fassung, nicht ein alter Song)
  const stored = $derived.by(() => { const w = WID[numeral] ?? '', p = previews[w + ':entry'], pick = ENTRY_PICKS[w]; return p && (!pick || (nz(p.title).startsWith(nz(pick[0])) && /acoustic|live|remix|sped|slowed/i.test(p.title) === /acoustic|live|remix|sped|slowed/i.test(pick[0]))) ? p : null; });
  const pv = $derived(stored ?? live);
  // Eintritts-Hörprobe: eigener Song pro Welt (previews.json, Schlüssel "<welt>:entry"). Klick = an/aus, beim Verlassen der Welt stoppt sie.
  const nice = (t = '') => (/^where is my husband/i.test(t) ? 'WHERE IS MY HUSBAND!' : t);
  const playing = $derived(!!pv && now === pv.url);
  // Startet von selbst, sobald der Einstieg im Bild ist (Ton an); jederzeit pausierbar; beim Verlassen stoppt er.
  $effect(() => { if (playing) done = true; });
  $effect(() => { if (pv && vis && snd && !paused && !done && !playing) playSample(WID[numeral] + ':entry', pv.url, 0, 30, false, null, true); });
  function hear() {
    if (playing) { paused = true; stop(); return; }
    paused = false; setSound(true); playSample(WID[numeral] + ':entry', pv.url, 0, 30, true, null, true);
  }
  onMount(() => {
    if (pv) preload(pv.url);
    if (!stored) { const p = ENTRY_PICKS[WID[numeral]]; if (p) findPreview(p[0], p[1]).then((r) => { live = r; if (r) preload(r.url); }); }
    const lv = new IntersectionObserver(([e]) => { vis = e.isIntersecting; if (!e.isIntersecting) { paused = false; done = false; if (playing) stop(); } }, { threshold: .5 }); lv.observe(host);
    const un = subscribe((v) => (now = v)), un2 = subscribeEnabled((v) => (snd = v));
    return () => { lv.disconnect(); un(); un2(); if (playing) stop(); };
  });
  onMount(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { on = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { on = true; io.disconnect(); } }, { threshold: 0.04 }); io.observe(host); return () => io.disconnect();
  });
</script>

<header class="we {kind}" class:on bind:this={host} {id} style="--a1:{palette.a1 ?? '#FF945A'};--a2:{palette.a2 ?? '#F660B9'};--a3:{palette.a3 ?? '#C39BFF'};--bg:{palette.bg ?? '#100B1E'}">
  <div class="vis" aria-hidden="true">
    {#if kind === 'rings' || kind === 'day'}<Aura bg="transparent" pulse={.38} bpm={9} colors={[palette.a1 ?? '#FF945A', palette.a2 ?? '#F660B9', palette.a3 ?? '#C39BFF']} />
    {:else if kind === 'clock'}<div class="ck"><svg viewBox="-110 -110 220 220"><defs><radialGradient id="cksun"><stop offset="0" stop-color="#fff3ee" stop-opacity=".9" /><stop offset="1" stop-color="#ff945a" stop-opacity="0" /></radialGradient></defs><circle class="ring" r="62" /><circle class="ring" r="104" />{#each HOURS as h, i}<g transform="rotate({i * 15})"><line class="b" class:p={h === 1} style="--n:{i}" x1="0" y1="-66" x2="0" y2={-66 - 8 - h * 28} /></g>{/each}<line class="hand" x1="0" y1="0" x2="0" y2="-100" /><circle r="3" fill="#fff3ee" /></svg></div>
    {:else if kind === 'orbit'}<div class="ob"><svg viewBox="-110 -110 220 220"><defs><radialGradient id="obcore"><stop offset="0" stop-color="#fff3ee" /><stop offset=".35" stop-color="#c39bff" stop-opacity=".9" /><stop offset="1" stop-color="#f660b9" stop-opacity="0" /></radialGradient></defs>{#each ORBITS as o, i}<g transform="rotate({o.r})"><ellipse class="orb" rx={o.a} ry={o.b} /><circle class="dot" r={o.d}><animateMotion dur="{o.t}s" repeatCount="indefinite" path="M {o.a} 0 A {o.a} {o.b} 0 1 1 {-o.a} 0 A {o.a} {o.b} 0 1 1 {o.a} 0" /></circle></g>{/each}<circle class="core" r="26" /></svg></div>
    {:else if kind === 'desk'}<div class="dk" aria-hidden="true"><svg viewBox="0 0 220 150">{#each DESK as h, c}<g transform="translate({c * 27 + 6} 0)"><g class="ch" style="--c:{c};--h:{h}">{#each Array(14) as _, k}<rect class="led" x="0" y={132 - k * 9} width="14" height="6" rx="2" style="--k:{k}" data-on={k < Math.round(h * 14) ? 1 : 0} />{/each}<rect class="cap" x="-3" y={132 - h * 126 - 4} width="20" height="9" rx="3" /></g></g>{/each}</svg></div>
    {:else if kind === 'scale'}<div class="sc"><svg viewBox="-110 -105 220 125"><path class="arc" d="M -100 0 A 100 100 0 0 1 100 0" />{#each Array(31) as _, i}<line class="tk" x1="0" y1={i % 5 === 0 ? -100 : -96} x2="0" y2="-90" transform="rotate({-90 + i * 6})" />{/each}<line class="gs" x1="0" y1="0" x2="0" y2="-88" /><line class="ds" x1="0" y1="0" x2="0" y2="-92" /><circle class="pv" r="4" /></svg></div>
    {:else if kind === 'vinyl'}<div class="rec"><div class="lbl"></div></div><div class="arm"></div>
    {:else if kind === 'jukebox'}<div class="arch"><span></span><span></span><span></span><span></span></div>
    {:else if kind === 'curtain'}<div class="cur l"></div><div class="cur r"></div><div class="spot"></div><div class="rmo" aria-hidden="true"><RayeDoorDemo /></div>
    {:else if kind === 'marquee'}<div class="drape"></div><div class="steps"></div><div class="beamL"></div><div class="beamR"></div>
    {:else if kind === 'spiral'}<div class="sw"></div><div class="sw s2"></div>
    {:else if kind === 'comeback'}<div class="crt" aria-hidden="true">{#each COMEBACK as n}<i class:up={n === 5} style="--n:{n}"><b></b></i>{/each}</div>
    {:else if kind === 'sleeves'}<div class="sl a"></div><div class="sl b"></div><div class="sl c"></div>{/if}
  </div>
  {#if bars}<div class="daybars" aria-hidden="true"><div class="bars">{#each bars as b}<i class:peak={b.peak} style:--h={b.h}></i>{/each}</div><span class="axis"><span>00</span><span>06</span><span>12</span><span>18</span><span>23</span></span></div>{/if}
  <div class="in">
    <p class="eye rv" style="--i:0"><b class="en">{numeral}</b>{eyebrow.split(' · ').slice(1).join(' · ') || eyebrow}</p>
    <h2 class="rv" style="--i:1">{title}<br /><em>{em}</em></h2>
    <p class="lead rv" style="--i:3">{lead}</p>
    {#if chips.length}
      <div class="chips rv" style="--i:6">
        {#each chips as c}<a class="chip" href={`#${c.id}`}><b>{c.n}</b>{c.label}</a>{/each}
      </div>
    {/if}
    {#if pv}
      <button class="hear rv" class:on={playing} onclick={hear} aria-pressed={playing} style="--i:9">
        <span class="eq" aria-hidden="true"><s></s><s></s><s></s><s></s></span>
        <span class="tx"><b>{playing ? 'Playing' : 'Hear a bit'}</b><small>{nice(pv.title)} · {pv.artist}</small></span>
      </button>
    {/if}
  </div>
  <p class="hint" aria-hidden="true">{hint} <span>↓</span></p>
</header>

<style>
  .we { position: relative; min-height: 96vh; display: grid; align-items: center; padding: clamp(5rem, 11vw, 9rem) clamp(1.2rem, 5vw, 5rem); background: var(--bg); color: #f5e9f7; overflow: hidden; isolation: isolate; box-shadow: inset 0 -22vh 16vh -8vh #100B1E; }
  .we::before { content: ''; position: absolute; inset: 0; z-index: -2; background: radial-gradient(ellipse 70% 45% at 50% 18%, color-mix(in oklab, var(--a1) 30%, transparent), transparent 70%), radial-gradient(ellipse 60% 50% at 50% 60%, color-mix(in oklab, var(--a2) 20%, transparent), transparent 72%); opacity: 0; transition: opacity 2.2s ease; }
  .we.on::before { opacity: 1; }
  /* weiche Kanten: oben aus dem Dunkel hinein, unten in die Fläche der Welt */
  .we::after { content: ''; position: absolute; left: 0; right: 0; top: 0; height: 24vh; z-index: -1; background: linear-gradient(#100B1E, transparent); pointer-events: none; }
  .vis { position: absolute; inset: 0; z-index: -1; pointer-events: none; -webkit-mask-image: linear-gradient(#000 62%, transparent 98%); mask-image: linear-gradient(#000 62%, transparent 98%); opacity: 0; transition: opacity 2s ease .2s; } .on .vis { opacity: 1; }
  .eye .en { display: inline-flex; align-items: center; justify-content: center; min-width: 3rem; height: 2.1rem; margin-right: 1.1em; padding: 1px .9rem 0; border-radius: 999px; background: var(--wa, #FFB98E); color: #100B1E; font: 800 .95rem/1 var(--font-body, 'DM Sans', sans-serif); letter-spacing: .06em; }
  .in { max-width: min(1900px, 92vw); width: 100%; margin: 0 auto; position: relative; }
  .eye { display: flex; align-items: center; gap: .9rem; margin: 0; font: 700 clamp(.85rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; color: var(--a1); }
  .eye span { width: 40px; height: 1.5px; background: var(--a1); opacity: .7; }
  .eye .pl { font: 700 1.15em var(--font-family, 'Syne', sans-serif); letter-spacing: .06em; color: var(--bg); background: var(--a1); border-radius: 999px; padding: .28em .8em; margin-right: .3rem; }
  h2 { margin: 1.4rem 0 0; font: 650 clamp(3.2rem, 9vw, 11rem)/.94 var(--font-family, 'Syne', sans-serif); letter-spacing: -.06em; color: #FFF3EE; }
  h2 em { font: inherit; letter-spacing: inherit; background: linear-gradient(90deg, var(--a1), var(--a2)); -webkit-background-clip: text; background-clip: text; color: transparent; padding-right: .16em; }
  .lead { margin: 1.6rem 0 0; max-width: 36ch; font: italic 400 clamp(1.5rem, 2.3vw, 2.4rem)/1.25 var(--font-editorial, 'Instrument Serif', serif); color: #E6D0E4; }
  .chips { display: flex; flex-wrap: wrap; gap: .8rem; margin-top: 2.6rem; }
  .chip { display: inline-flex; align-items: baseline; gap: .6rem; padding: .7rem 1.3rem; border-radius: 999px; text-decoration: none; color: #FFE0C8; border: 1.5px solid color-mix(in oklab, var(--a1) 60%, transparent); font: 700 clamp(.85rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; transition: background .25s, transform .25s; background: rgba(255,255,255,.04); }
  .chip b { font: 700 1.15em var(--font-family, 'Syne', sans-serif); color: var(--a1); letter-spacing: 0; }
  .chip:hover { background: color-mix(in oklab, var(--a1) 22%, transparent); transform: translateY(-2px); }
  .chip:focus-visible { outline: 2px solid #FFC79A; outline-offset: 3px; }
  .hint { opacity: 0; transition: opacity 1.2s ease 2.4s; position: absolute; left: 0; right: 0; bottom: 2.2rem; text-align: center; margin: 0; font: 700 clamp(.85rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .26em; text-transform: uppercase; color: #CDB5D2; }
  .hint span { display: inline-block; margin-left: .4rem; animation: bob 1.8s ease-in-out infinite; color: var(--a1); }
  .on .hint { opacity: 1; }
  @keyframes bob { 50% { transform: translateY(5px); } }

  .daybars { position: absolute; right: clamp(1.4rem, 7vw, 8rem); bottom: clamp(5rem, 14vh, 9rem); z-index: 1; width: min(34vw, 30rem); }
  .daybars .bars { display: flex; align-items: flex-end; justify-content: space-between; height: clamp(90px, 18vh, 190px); }
  .daybars .bars i { display: block; width: 3.2%; height: calc(var(--h) * 100%); border-radius: 99px; background: linear-gradient(180deg, color-mix(in oklab, var(--a2) 80%, white), color-mix(in oklab, var(--a3) 85%, #000)); transform-origin: bottom; transform: scaleY(0); transition: transform 1.4s cubic-bezier(.16,1,.3,1); }
  .on .daybars .bars i { transform: scaleY(1); } .daybars .bars i:nth-child(n) { transition-delay: calc(.3s + var(--n, 0) * 0s); }
  .daybars .bars i.peak { background: linear-gradient(180deg, #FFD0A8, var(--a1)); box-shadow: 0 0 26px color-mix(in oklab, var(--a1) 70%, transparent); }
  .daybars .axis { display: flex; justify-content: space-between; margin-top: .6rem; font: 600 .85rem var(--font-body,'DM Sans',sans-serif); letter-spacing: .12em; color: #B9A3C6; }
  @media (max-width: 900px) { .daybars { left: 1.4rem; right: 1.4rem; width: auto; bottom: 6rem; opacity: .7; } }
  /* rings (ersetzt durch Aura, Klasse bleibt für alte Kinds) */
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
  /* marquee (RAYE): roter Satin-Vorhang, Art-deco-Lichtkästen, Glühbirnen-Schriftzug, rote Bühnenstufen */
  .marquee .drape { position: absolute; inset: 0; background: repeating-linear-gradient(90deg, #2a050d 0, #8d1127 2.6vw, #e0263f 3.7vw, #9c1429 4.8vw, #2a050d 7.4vw), #2a050d; opacity: .9; } .marquee .drape::after { content: ''; position: absolute; inset: 0; background: radial-gradient(ellipse 60% 70% at 70% 45%, transparent, rgba(8,1,4,.8) 85%), linear-gradient(#000 0, transparent 22%, transparent 70%, #12050c); }
  .marquee .deco { position: absolute; right: 5vw; top: 7vh; width: min(40vw, 70vh); display: flex; justify-content: space-between; gap: 1.4vw; } .marquee .deco i { flex: 1; aspect-ratio: 1; background: radial-gradient(circle, #ffe9b8 0 .22vw, transparent .3vw) 0 0 / 1.1vw 1.1vw, #1c0b10; border: 2px solid #E9B96A; border-radius: 4px; box-shadow: 0 0 2.4vw rgba(255,200,110,.35); transform: perspective(40vw) rotateX(34deg); animation: twk 3.4s ease-in-out infinite; } .marquee .deco i:nth-child(2n) { animation-delay: -1.3s; }
  @keyframes twk { 50% { filter: brightness(.7); } }
  .marquee .mq { position: absolute; right: 5vw; top: 50%; translate: 0 -40%; font: 800 min(15vw, 30vh)/.9 var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; color: #efe3d2; text-shadow: 0 .03em 0 #b9a58f, 0 .06em 0 #8b7a68, 0 .1em .12em rgba(0,0,0,.7), 0 0 .5em rgba(255,200,120,.35); }
  .marquee .mq::after { content: attr(data-t); position: absolute; inset: 0; background: radial-gradient(circle, #fff6d0 0 .016em, #ffc86a .026em, rgba(255,160,70,0) .045em) 0 0 / .085em .085em; -webkit-background-clip: text; background-clip: text; color: transparent; animation: twk 2.8s ease-in-out infinite; text-shadow: none; }
  .marquee .steps { position: absolute; right: 0; bottom: 0; width: 70vw; height: 17vh; background: repeating-linear-gradient(180deg, #e0263f 0 1.5vh, #9c1429 1.5vh 2.6vh, #5c0a18 2.6vh 3vh); -webkit-mask: linear-gradient(90deg, transparent, #000 25%); mask: linear-gradient(90deg, transparent, #000 25%); }
  .marquee .beamL, .marquee .beamR { position: absolute; top: 0; width: 22vw; height: 100%; background: linear-gradient(rgba(120,170,255,.5), transparent 80%); clip-path: polygon(48% 0, 52% 0, 100% 100%, 0 100%); filter: blur(5px); opacity: .5; } .marquee .beamL { left: 36vw; transform: rotate(10deg); transform-origin: 50% 0; } .marquee .beamR { right: -4vw; transform: rotate(-10deg); transform-origin: 50% 0; background: linear-gradient(rgba(255,120,120,.5), transparent 80%); }
  .marquee .drape { opacity: .45; } .marquee .in { margin: 0 auto 0 0; max-width: min(64vw, 1300px); } .marquee h2 { font-size: clamp(2.4rem, min(5.2vw, 11vh), 7rem); } .marquee .lead { max-width: 30ch; }
  @media (max-width: 900px) { .marquee .in { max-width: 100%; } .marquee .mq { font-size: 28vw; opacity: .5; } .marquee .deco { opacity: .4; } }
  /* spiral */
  .sw { position: absolute; right: -10vmin; top: 50%; width: 100vmin; aspect-ratio: 1; margin-top: -50vmin; border-radius: 50%; background: repeating-conic-gradient(from 0deg, color-mix(in oklab, var(--a1) 40%, transparent) 0 6deg, transparent 6deg 18deg); -webkit-mask: radial-gradient(circle, transparent 6%, #000 7%, transparent 68%); mask: radial-gradient(circle, transparent 6%, #000 7%, transparent 68%); animation: swirl 24s linear infinite; transform: scale(.4); transition: transform 3s cubic-bezier(.2,.8,.2,1); } .on .sw { transform: scale(1); } .sw.s2 { animation-direction: reverse; animation-duration: 40s; width: 70vmin; margin-top: -35vmin; right: 4vmin; opacity: .7; background: repeating-conic-gradient(from 6deg, color-mix(in oklab, var(--a2) 45%, transparent) 0 4deg, transparent 4deg 14deg); }
  @keyframes swirl { to { rotate: 360deg; } }
  /* sleeves */
  .sl { position: absolute; right: 6vw; top: 50%; width: 30vmin; aspect-ratio: 1; margin-top: -15vmin; border-radius: 6px; background: linear-gradient(135deg, var(--a1), var(--a2)); box-shadow: 0 30px 60px -20px #000; transition: transform 2.2s cubic-bezier(.2,.8,.2,1); transform: translateX(0) rotate(0) scale(.8); } .sl.b { background: linear-gradient(135deg, var(--a2), var(--a3)); } .sl.c { background: linear-gradient(135deg, var(--a3), var(--a1)); }
  .on .sl.a { transform: translateX(-34vmin) rotate(-10deg); } .on .sl.b { transform: translateX(-16vmin) rotate(0deg) translateY(-3vmin); } .on .sl.c { transform: translateX(2vmin) rotate(10deg); }
  @keyframes spin { to { rotate: 360deg; } }
  @media (max-width: 900px) { .vis { opacity: .5 !important; } }
  @media (prefers-reduced-motion: reduce) { .vis > i, .rec, .sw, .arch span, .hint span, .mq::after, .deco i { animation: none; } .rec, .sw, .arch, .cur, .sl, .arm { transition: none; } }
  .clock .chips { max-width: min(58vw, 860px); }
  /* Hörprobe: bewusst leise – kleiner Textlink unter den Kapiteln, keine Pille */
  .hear { display: inline-flex; align-items: center; gap: .7rem; margin-top: 1.6rem; padding: .3rem 0; border: 0; background: none; color: #CDB5D2; cursor: pointer; text-align: left; max-width: 100%; font: 500 .9rem/1.2 var(--font-body, 'DM Sans', sans-serif); transition: color .25s; }
  .hear:hover, .hear.on { color: #FFE9DA; }
  .hear:focus-visible { outline: 2px solid #FFC79A; outline-offset: 4px; border-radius: 6px; }
  .eq { display: flex; align-items: flex-end; gap: 2px; width: 1.1rem; height: 1rem; flex: none; }
  .eq s { display: block; flex: 1 1 0; min-width: 0; height: 40%; background: var(--a1); border-radius: 2px; text-decoration: none; }
  .hear.on .eq s { animation: eqb .9s ease-in-out infinite; } .hear.on .eq s:nth-child(2) { animation-delay: -.3s; } .hear.on .eq s:nth-child(3) { animation-delay: -.6s; } .hear.on .eq s:nth-child(4) { animation-delay: -.15s; }
  .tx { display: inline-flex; align-items: baseline; gap: .6rem; min-width: 0; } .tx b { font: 700 .85rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: var(--a1); white-space: nowrap; }
  .tx small { font: 500 .9rem var(--font-body, 'DM Sans', sans-serif); color: #B9A3C6; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  @keyframes eqb { 0%,100% { height: 25%; } 50% { height: 100%; } }
  @media (prefers-reduced-motion: reduce) { .hear.on .eq s { animation: none; height: 70%; } }
  /* Inhalte erscheinen von selbst, sobald der Einstieg im Bild ist (nicht erst nach weiterem Scrollen) */
  .rv { opacity: 0; transform: translateY(26px); filter: blur(10px); transition: opacity .9s ease, transform 1s cubic-bezier(.16,1,.3,1), filter .9s ease, background .25s; transition-delay: calc(var(--i, 0) * .2s); }
  .on .rv { opacity: 1; transform: none; filter: none; }
  @media (prefers-reduced-motion: reduce) { .rv { opacity: 1; transform: none; filter: none; transition: none; } }
  /* sleeves: unten rechts, damit keine Schrift überdeckt wird */
  .sl { right: 5vw !important; top: auto !important; bottom: 12vh; margin-top: 0 !important; width: 20vmin !important; }
  .sl::after { content: 'BACK AGAIN'; position: absolute; left: 10%; bottom: 8%; font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; color: rgba(16, 11, 30, .65); }
  /* clock: ein Tag als Ring aus 24 Stundenbalken, Zeiger läuft */
  .ck { position: absolute; right: -26vmin; top: 50%; width: 80vmin; aspect-ratio: 1; margin-top: -40vmin; }
  .ck svg { width: 100%; height: 100%; overflow: visible; } .ck .b { stroke-width: 3.2; stroke: var(--a1); stroke-linecap: round; opacity: .75; transform-origin: 0 0; transform: scale(0); transition: transform 1.4s cubic-bezier(.16,1,.3,1); transition-delay: calc(var(--n) * .04s); } .on .ck .b { transform: scale(1); }
  .ck .b.p { stroke: var(--a2); opacity: 1; filter: drop-shadow(0 0 6px var(--a2)); } .ck .ring { fill: none; stroke: color-mix(in oklab, var(--a3) 40%, transparent); stroke-width: .5; }
  .ck .hand { stroke: #fff3ee; stroke-width: 1.2; stroke-linecap: round; transform-origin: 0 0; animation: hand 48s linear infinite; filter: drop-shadow(0 0 5px var(--a1)); } @keyframes hand { to { transform: rotate(360deg); } }
  .ck .sun { fill: url(#cksun); }
  .clock .vis::before { content: ''; position: absolute; inset: 0; background: radial-gradient(ellipse 70% 45% at 85% 105%, color-mix(in oklab, var(--a1) 35%, transparent), transparent 70%); }
  /* orbit: Kern mit Bahnen, auf denen Punkte kreisen (Anziehung) */
  .ob { position: absolute; right: -16vmin; top: 50%; width: 88vmin; aspect-ratio: 1; margin-top: -44vmin; } .ob svg { width: 100%; height: 100%; overflow: visible; }
  .ob .orb { fill: none; stroke: color-mix(in oklab, var(--a1) 45%, transparent); stroke-width: .35; } .ob .dot { fill: #fff3ee; filter: drop-shadow(0 0 4px var(--a2)); } .ob .core { fill: url(#obcore); animation: breathe 5s ease-in-out infinite; transform-origin: 0 0; }
  @keyframes breathe { 50% { transform: scale(1.12); } }
  /* desk: acht Mischpult-Kanäle, LEDs steigen (Kapitel 1) */
  .dk { position: absolute; right: 4vmin; top: 50%; width: 76vmin; aspect-ratio: 220 / 150; margin-top: -30vmin; } .dk svg { width: 100%; height: 100%; overflow: visible; }
  .dk .led { fill: rgba(255,255,255,.07); } .dk .led[data-on="1"] { fill: var(--a1); opacity: 0; transform: translateY(6px); transition: opacity .6s, transform .6s; transition-delay: calc(var(--c) * .12s + var(--k) * .05s); } .on .dk .led[data-on="1"] { opacity: .9; transform: none; } .dk .led.top { fill: #fff3ee !important; filter: drop-shadow(0 0 4px var(--a1)); }
  .dk .cap { fill: #e9e3f3; opacity: .85; } .dk .ch { animation: dkbob 7s ease-in-out infinite; animation-delay: calc(var(--c) * -.9s); } @keyframes dkbob { 50% { transform: translateY(-4px); } }
  /* scale: Erwartung (gestrichelt) gegen Messung (durchgezogen) auf einer Skala */
  .sc { position: absolute; right: -6vmin; top: 50%; width: 68vmin; aspect-ratio: 1.6; margin-top: -20vmin; } .sc svg { width: 100%; height: 100%; overflow: visible; }
  .sc .arc { fill: none; stroke: color-mix(in oklab, var(--a3) 45%, transparent); stroke-width: .8; } .sc .tk { stroke: color-mix(in oklab, var(--a1) 60%, transparent); stroke-width: .5; }
  .sc .gs { stroke: var(--a3); stroke-width: 1; stroke-dasharray: 3 3; transform-origin: 0 0; transform: rotate(-52deg); } .sc .ds { stroke: var(--a1); stroke-width: 1.6; stroke-linecap: round; transform-origin: 0 0; transform: rotate(-110deg); transition: transform 2.6s cubic-bezier(.3,1.4,.4,1) .5s; filter: drop-shadow(0 0 6px var(--a1)); } .on .sc .ds { transform: rotate(14deg); }
  .sc .pv { fill: #fff3ee; }
  @media (prefers-reduced-motion: reduce) { .ck .hand, .ob .core, .dk .ch { animation: none; } .ck .b, .sc .ds { transition: none; } }
  /* comeback: Plattenkiste, eine Hülle taucht aus der Stille wieder auf */
  .crt { position: absolute; right: 5vw; top: 6vh; width: min(46vw, 58rem); height: 30vh; display: flex; align-items: end; gap: .9vw; }
  .crt i { position: relative; flex: 1; height: 78%; border-radius: .7rem; border: 1px solid color-mix(in oklab, var(--a1) 35%, transparent); background: linear-gradient(160deg, color-mix(in oklab, var(--a3) 38%, #0d0a18), #0d0a18); opacity: 0; transform: translateY(14%) rotate(calc((var(--n) - 4) * 1.6deg)); animation: crtIn 1.2s cubic-bezier(.16,1,.3,1) both; animation-delay: calc(var(--n) * .08s + .3s); }
  .crt i b { position: absolute; left: 14%; right: 14%; top: 14%; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle, color-mix(in oklab, var(--a1) 55%, #0d0a18) 0 14%, #151022 15% 100%); box-shadow: inset 0 0 0 1px rgba(255,255,255,.06); opacity: .55; }
  .crt i.up { animation: crtIn 1.2s cubic-bezier(.16,1,.3,1) both, crtUp 7s ease-in-out 2.4s infinite; border-color: var(--a1); }
  .crt i.up b { opacity: 1; background: radial-gradient(circle, var(--a2) 0 14%, var(--a1) 15% 100%); box-shadow: 0 0 2.4rem color-mix(in oklab, var(--a1) 60%, transparent); }
  @keyframes crtIn { to { opacity: .85; transform: translateY(0) rotate(calc((var(--n) - 4) * 1.6deg)); } } @keyframes crtUp { 0%, 100% { transform: translateY(0) rotate(1.6deg); } 40%, 70% { transform: translateY(-16%) rotate(0deg); } }
  .comeback .lead { max-width: 52ch; }
  /* curtain (RAYE): ihre Monate als Balken zwischen Glühbirnen, erst dunkel, dann Licht */
  .rmo { position: absolute; right: 8vw; top: 9vh; width: min(40vw, 62vh); height: auto; display: grid; grid-template-rows: 1fr auto; gap: .8rem; z-index: 1; }
  .rb { height: 100%; display: grid; align-content: center; gap: 1.4vh; } .rb i { display: block; height: 3.6vh; width: var(--w); border-radius: 0 6px 6px 0; background: linear-gradient(90deg, #8a1634, #F25C6E); box-shadow: 0 0 1.2rem rgba(242,92,110,.45); transform-origin: left; animation: rgrow 2.2s cubic-bezier(.3,.7,.2,1) calc(.5s + var(--d)) both; } @keyframes rgrow { from { transform: scaleX(0); } } .rb svg { width: 100%; height: 100%; display: block; overflow: visible; filter: drop-shadow(0 0 1.2rem rgba(255,138,152,.5)); animation: rwipe 2.6s cubic-bezier(.3,.7,.2,1) .6s both; } @keyframes rwipe { from { clip-path: inset(-10% 100% 0 0); } to { clip-path: inset(-10% 0 0 0); } }
  .rb:has(.eb) { display: flex; align-items: flex-end; justify-content: center; gap: 2.4vw; height: 100%; } .eb { --s: .5; flex: none; width: 8vw; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle at 50% 50%, #12050c 0 9%, #F25C6E 10% 100%); box-shadow: 0 0 0 3px rgba(255,240,220,.7), 0 0 2rem rgba(242,92,110,.4); transform-origin: 50% 100%; animation: ebg 7s cubic-bezier(.3,.7,.2,1) infinite; } .eb.e2 { --s: .75; background: radial-gradient(circle, #12050c 0 9%, #FFC25C 10% 100%); animation-delay: .4s; } .eb.e3 { --s: 1.25; background: radial-gradient(circle, #12050c 0 9%, #FFF3E4 10% 100%); animation-delay: .8s; } .eb.e4 { --s: .55; background: radial-gradient(circle, #12050c 0 9%, #8FA6E8 10% 100%); animation-delay: 1.2s; } @keyframes ebg { 0% { transform: scale(.05); } 55%, 85% { transform: scale(var(--s)); } 100% { transform: scale(.05); } }
  .bulbs { display: flex; justify-content: space-between; border-top: 1px solid rgba(233,185,106,.35); padding-top: .7rem; } .bulbs b { width: .55vw; min-width: .4rem; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle, #fff6d0 0 25%, #ffc25c 55%, rgba(255,160,70,0) 100%); animation: rtw 2.6s ease-in-out infinite; animation-delay: calc(var(--i) * .17s); } @keyframes rtw { 50% { opacity: .35; } }
  @media (prefers-reduced-motion: reduce) { .crt i.up { animation: crtIn 1.2s both; } }
</style>
