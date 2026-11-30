<script>
  // Eingang einer Welt: gleiche Sprache wie World 01 (Eyebrow, große Outline-Zahl, Titel, Chips), aber ohne Pin,
  // damit sechs weitere Welten nicht sechs lange Scroll-Passagen bedeuten. Inhalte setzen sich beim Scrollen scharf.
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import './world.css';
  let { id = '', eyebrow = '', numeral = '02', title = '', em = '', lead = '', chips = [], palette = {}, hint = 'scroll to enter' } = $props();
</script>

<header class="we" {id} style="--a1:{palette.a1 ?? '#FF945A'};--a2:{palette.a2 ?? '#F660B9'};--a3:{palette.a3 ?? '#C39BFF'};--bg:{palette.bg ?? '#100B1E'}">
  <div class="rings" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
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
  .we { position: relative; min-height: 92vh; display: grid; align-items: center; padding: clamp(5rem, 11vw, 9rem) clamp(1.2rem, 5vw, 5rem); background:
      radial-gradient(ellipse 70% 45% at 50% 0%, color-mix(in oklab, var(--a1) 34%, transparent), transparent 70%),
      radial-gradient(ellipse 60% 50% at 50% 55%, color-mix(in oklab, var(--a2) 22%, transparent), transparent 72%), var(--bg);
    color: #f5e9f7; overflow: hidden; isolation: isolate; }
  .rings { position: absolute; inset: 0; display: grid; place-items: center; pointer-events: none; z-index: -1; }
  .rings i { position: absolute; width: 60vmin; height: 60vmin; border-radius: 50%; border: 1px solid color-mix(in oklab, var(--a3) 45%, transparent); animation: pull 9s linear infinite; opacity: 0; }
  .rings i:nth-child(2) { animation-delay: -2.2s; } .rings i:nth-child(3) { animation-delay: -4.5s; } .rings i:nth-child(4) { animation-delay: -6.7s; }
  @keyframes pull { 0% { transform: scale(2.4); opacity: 0; } 25% { opacity: .55; } 100% { transform: scale(.08); opacity: 0; } }
  .num { position: absolute; right: -2vw; top: 6vh; font: 800 clamp(12rem, 34vw, 32rem)/.8 var(--font-family, 'Syne', sans-serif); letter-spacing: -.08em; color: transparent; -webkit-text-stroke: 1.5px color-mix(in oklab, var(--a1) 40%, transparent); opacity: .5; z-index: -1; user-select: none; }
  .in { max-width: 1180px; width: 100%; margin: 0 auto; }
  .eye { display: flex; align-items: center; gap: .9rem; margin: 0; font: 700 .72rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; color: var(--a1); }
  .eye span { width: 40px; height: 1.5px; background: var(--a1); }
  h2 { margin: 1.4rem 0 0; font: 650 clamp(3rem, 9vw, 8.4rem)/.94 var(--font-family, 'Syne', sans-serif); letter-spacing: -.06em; color: #FFF3EE; }
  h2 em { font: italic 400 1.04em/1 var(--font-editorial, 'Instrument Serif', serif); letter-spacing: -.02em; background: linear-gradient(90deg, var(--a1), var(--a2)); -webkit-background-clip: text; background-clip: text; color: transparent; padding-right: .16em; }
  .lead { margin: 1.6rem 0 0; max-width: 34ch; font: 400 clamp(1.3rem, 2.4vw, 2.1rem)/1.22 var(--font-editorial, 'Instrument Serif', serif); color: #E6D0E4; }
  .chips { display: flex; flex-wrap: wrap; gap: .7rem; margin-top: 2.4rem; }
  .chip { display: inline-flex; align-items: baseline; gap: .55rem; padding: .55rem 1.1rem; border-radius: 999px; text-decoration: none; color: #FFE0C8; border: 1.5px solid color-mix(in oklab, var(--a1) 60%, transparent); font: 700 .66rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; transition: background .25s, transform .25s; background: rgba(255,255,255,.04); }
  .chip b { font: 700 .95rem var(--font-family, 'Syne', sans-serif); color: var(--a1); letter-spacing: 0; }
  .chip:hover { background: color-mix(in oklab, var(--a1) 22%, transparent); transform: translateY(-2px); }
  .chip:focus-visible { outline: 2px solid #FFC79A; outline-offset: 3px; }
  .hint { position: absolute; left: 0; right: 0; bottom: 2.2rem; text-align: center; margin: 0; font: 700 .62rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .26em; text-transform: uppercase; color: #CDB5D2; }
  .hint span { display: inline-block; margin-left: .4rem; animation: bob 1.8s ease-in-out infinite; color: var(--a1); }
  @keyframes bob { 50% { transform: translateY(5px); } }
  @media (prefers-reduced-motion: reduce) { .rings i, .hint span { animation: none; } .rings i:first-child { opacity: .4; transform: scale(.8); } }
</style>
