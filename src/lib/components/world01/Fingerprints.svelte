<script>
  import ShapeGlow from '../hardware/ShapeGlow.svelte';
  import Ti from '../hardware/Ti.svelte';
  // Kapitel 3 · Musical Fingerprint — sieben Wochentage als Spuren in einem Audio-Editor (wie GarageBand): jede Spur ist ein Tag, die Wellenform zeigt die 24 Stunden.
  // Spur wählen: die anderen färben sich umso pinker, je ähnlicher ihr Tagesverlauf ist (Korrelation der 24 Stundenwerte). Der Abspielkopf wandert durch den Tag.
  import { onMount } from 'svelte';
  import rhythmData from '../../data/rhythm_2026_preview.json';
  import '../worlds/world.css';
  import ChapterMark from './ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';

  const IDS = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
  const FULL = { MON: 'Monday', TUE: 'Tuesday', WED: 'Wednesday', THU: 'Thursday', FRI: 'Friday', SAT: 'Saturday', SUN: 'Sunday' };
  const prof = Object.fromEntries(rhythmData.profiles.map((p) => [p.id, p.hours]));
  const gMax = Math.max(...IDS.flatMap((d) => prof[d]));
  const corr = (a, b) => {
    const n = a.length, ma = a.reduce((s, v) => s + v, 0) / n, mb = b.reduce((s, v) => s + v, 0) / n;
    let num = 0, da = 0, db = 0;
    for (let i = 0; i < n; i++) { num += (a[i] - ma) * (b[i] - mb); da += (a[i] - ma) ** 2; db += (b[i] - mb) ** 2; }
    return num / Math.sqrt(da * db || 1);
  };
  const R = Object.fromEntries(IDS.map((a) => [a, Object.fromEntries(IDS.map((b) => [b, corr(prof[a], prof[b])]))]));
  const pairs = IDS.flatMap((a, i) => IDS.slice(i + 1).map((b) => ({ a, b, r: R[a][b] })));
  const best = pairs.reduce((x, y) => (y.r > x.r ? y : x));
  const worst = pairs.reduce((x, y) => (y.r < x.r ? y : x));
  const avg = (list) => list.reduce((s, p) => s + p.r, 0) / list.length;
  const wk = IDS.slice(0, 5), we = IDS.slice(5);
  const wkAvg = avg(pairs.filter((p) => wk.includes(p.a) && wk.includes(p.b)));
  const pct = (r) => Math.max(0, Math.round(r * 100));
  const peakOf = (d) => prof[d].indexOf(Math.max(...prof[d]));
  const hh = (h) => String(h).padStart(2, '0') + ':00';

  const BLD = [[1,7,34],[9,5,22],[15,8,40],[25,6,26],[32,9,44],[43,5,30],[49,8,38],[59,6,24],[66,9,46],[77,6,28],[84,7,36],[92,6,24]];
  let anchor = $state(best.a), moving = $state(false), flip = $state(false), mt;
  const goTo = (d) => { if (d === anchor) return; flip = IDS.indexOf(d) < IDS.indexOf(anchor); anchor = d; moving = true; clearTimeout(mt); mt = setTimeout(() => (moving = false), 1500); };
  let hover = $state(null);
  const active = $derived(hover ?? anchor);
  const others = $derived(IDS.filter((d) => d !== active));
  const nearest = $derived(others.reduce((x, y) => (R[active][y] > R[active][x] ? y : x)));
  const farthest = $derived(others.reduce((x, y) => (R[active][y] < R[active][x] ? y : x)));
  const lo = $derived(Math.min(...others.map((d) => R[active][d])));
  const hi = $derived(R[active][nearest]);
  const sim = (d) => (d === active ? 1 : hi === lo ? 1 : (R[active][d] - lo) / (hi - lo));   // 0..1 relativ, für die Färbung

  import { onDestroy } from 'svelte';
  let ph = $state(17), playing = $state(false), timer = null;
  const loudestAt = $derived(IDS.reduce((x, y) => (prof[y][ph] > prof[x][ph] ? y : x)));
  function play() {
    if (playing) { clearInterval(timer); playing = false; return; }
    playing = true; ph = 0;
    timer = setInterval(() => { if (ph < 23) ph += 1; else { clearInterval(timer); playing = false; } }, 650);
  }
  onDestroy(() => { clearInterval(timer); clearTimeout(mt); });
  const BARS = Array.from({ length: 24 }, (_, h) => h);
  let grid, shown = $state(false);
  onMount(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { shown = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { shown = true; io.disconnect(); } }, { threshold: 0.25 });
    io.observe(grid); return () => io.disconnect();
  });
</script>

<section id="chapter-3" class="fp tw-sec flat" style="--a1:#FFB98E;--a2:#F660B9;--a3:#C39BFF" aria-labelledby="fp-title">
  <ShapeGlow shape="waves" />
  <div class="vch">
    <div class="vch-head">
      <div>
        <div use:cinematicReveal={{ y: 20, blur: 6, start: 'top 98%', end: 'top 84%', lock: false }}><ChapterMark n={3} title="My musical fingerprint" /></div>
        <h3 id="fp-title" class="vch-h" use:cinematicReveal={{ y: 40, blur: 12, start: 'top 96%', end: 'top 66%' }}>Seven days, <em>seven arenas.</em></h3>
        <p class="vch-q"><b>THE QUESTION</b>Which days of the week sound the same?</p>
      </div>
      <details class="dsc howd"><summary>How to read this</summary><ol class="how">
        <li><span><b>Each arena is one weekday.</b> The lights on its front are the 24 hours, 00:00 to 23:00, a taller light means more listening in that hour.</span></li>
        <li><span><b>Click an arena</b> and the tour bus drives there. The crests and lights of the other days turn pinker the more their day sounds like it (♥ = closest twin).</span></li>
        <li><span>Move over an arena or press <b>Play</b> to sweep through the day.</span></li>
      </ol></details>
    </div>

    <div class="vch-split tour-split">
      <div class="vch-side">
        <div class="tw-card clk">
          <p class="tw-over">Playhead</p>
          <b class="time">{hh(ph)}</b>
          <p class="fl-t">At this hour <b>{FULL[loudestAt]}</b> is the loudest day.</p>
          <button type="button" class="tw-btn" aria-pressed={playing} onclick={play}><Ti kind={playing ? 'pause' : 'play'} size=".9em" /> {playing ? 'Pause' : 'Play through the day'}</button>
        </div>
        <div class="tw-card clk">
          <p class="tw-over">{FULL[active]} sounds most like</p>
          <b class="who">{FULL[nearest]} <em>{pct(R[active][nearest])}%</em></b>
          <details class="dsc noted"><summary>Details</summary><p class="fl-t">and least like <b>{FULL[farthest]}</b> ({pct(R[active][farthest])}%). Overall the closest twins are {FULL[best.a]} and {FULL[best.b]}, the odd pair {FULL[worst.a]} and {FULL[worst.b]}. Monday to Friday are {pct(wkAvg)}% alike on average, Saturday and Sunday {pct(R.SAT.SUN)}%.</p></details>
        </div>
      </div>

      <div class="tour" class:in={shown} bind:this={grid} role="group" aria-label="Weekday arenas on the tour">
        <div class="sky" aria-hidden="true">{#each BLD as b}<i style="left:{b[0]}%;width:{b[1]}%;height:{b[2]}%"></i>{/each}</div>
        <div class="row">
          {#each IDS as d, i (d)}
            {@const isA = d === active}
            {@const sm = sim(d)}
            <button type="button" class="arena" class:anchor={isA} class:twin={!isA && d === nearest} aria-pressed={d === anchor}
              style="--i:{i};--s:{sm.toFixed(3)}"
              aria-label="{FULL[d]}: peak at {hh(peakOf(d))}, {isA ? 'reference day' : pct(R[active][d]) + '% alike'}"
              onclick={() => goTo(d)} onpointerenter={() => (hover = d)} onpointerleave={() => (hover = null)} onfocus={() => (hover = d)} onblur={() => (hover = null)}
              onpointermove={(e) => { const r = e.currentTarget.querySelector('.mq').getBoundingClientRect(); ph = Math.max(0, Math.min(23, Math.floor(((e.clientX - r.left) / r.width) * 24))); }}>
              <span class="crest" aria-hidden="true"><svg viewBox="0 0 40 46"><path d="M20 2 L37 8 V24 C37 34 29 41 20 44 C11 41 3 34 3 24 V8 Z" /></svg><b>{isA ? '★' : d === nearest ? '♥' : sm > 0.66 ? '●●' : sm > 0.33 ? '●' : '○'}</b></span>
              <span class="roof" aria-hidden="true"></span>
              <span class="mq" aria-hidden="true">
                {#each BARS as h}<span class="col"><i class="ghost" style="--w:{(prof[active][h] / gMax).toFixed(3)}"></i><i class="bar" class:now={h === ph} style="--w:{(prof[d][h] / gMax).toFixed(3)}"></i></span>{/each}
                <span class="rl2"><em>00</em><em>12</em><em>23</em></span>
              </span>
              <span class="dn">{FULL[d].slice(0, 3).toUpperCase()}</span>
              <span class="tk"><small>SETLIST</small><span>Peak <b>{hh(peakOf(d))}</b></span><span>{isA ? 'Reference' : d === nearest ? 'Closest twin' : d === farthest ? 'Least alike' : pct(R[active][d]) + '% alike'}</span></span>
            </button>
          {/each}
        </div>
        <div class="road" class:go={moving} aria-hidden="true"><i class="dash"></i></div>
        <div class="bus" class:go={moving} class:rev={flip} style="left:calc(2cqw + 96cqw * {(IDS.indexOf(anchor) + 0.5) / 7})" aria-hidden="true">
          <svg viewBox="0 0 420 160">
            <defs><linearGradient id="bsw" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fbfbfd"/><stop offset="1" stop-color="#cfd0da"/></linearGradient><linearGradient id="bsg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#1c1630"/><stop offset="1" stop-color="#07050d"/></linearGradient></defs>
            <ellipse cx="210" cy="152" rx="200" ry="7" fill="#000" opacity=".4"/>
            <path d="M14 110 V44 Q14 22 40 20 H370 Q404 20 408 50 L410 116 Z" fill="url(#bsg)"/>
            <path d="M14 112 H408 V138 Q408 142 402 142 H22 Q14 142 14 134 Z" fill="url(#bsw)"/>
            <path d="M14 96 L96 96 Q118 96 132 112 H14 Z" fill="url(#bsw)"/>
            {#each Array(9) as _, k}<rect x={30 + k * 40} y="30" width="34" height="34" rx="3" fill="#2a2150" opacity=".55"/>{/each}
            {#each Array(7) as _, k}<rect x={150 + k * 38} y="74" width="32" height="30" rx="3" fill="#2a2150" opacity=".55"/>{/each}
            <rect x="372" y="70" width="30" height="42" rx="3" fill="#1b1535" stroke="#e8e8f2" stroke-width="2"/>
            <path d="M42 70 H120" stroke="#F660B9" stroke-width="3" stroke-linecap="round"/><path d="M42 80 H92" stroke="#FFB98E" stroke-width="3" stroke-linecap="round"/>
            <rect x="14" y="100" width="3" height="10" fill="#e0412f"/><rect x="404" y="124" width="6" height="8" rx="2" fill="#ffd89a"/>
            <g class="wh"><circle cx="76" cy="136" r="19" fill="#15121f"/><circle cx="76" cy="136" r="10" fill="#dfe0ea"/><path d="M76 126 V146 M66 136 H86" stroke="#9a9ab0" stroke-width="2"/></g>
            <g class="wh"><circle cx="130" cy="136" r="19" fill="#15121f"/><circle cx="130" cy="136" r="10" fill="#dfe0ea"/><path d="M130 126 V146 M120 136 H140" stroke="#9a9ab0" stroke-width="2"/></g>
            <g class="wh"><circle cx="340" cy="136" r="19" fill="#15121f"/><circle cx="340" cy="136" r="10" fill="#dfe0ea"/><path d="M340 126 V146 M330 136 H350" stroke="#9a9ab0" stroke-width="2"/></g>
          </svg>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  .clk { display: grid; gap: .6rem; justify-items: start; }
  .time { font: 700 clamp(2.4rem, min(4vw, 7vh), 5rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #FFD0A8; font-variant-numeric: tabular-nums; }
  .who { font: 700 clamp(1.4rem, min(1.9vw, 3.4vh), 2.3rem)/1.1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .who em { font-style: normal; color: #F660B9; }
  .tour { position: relative; container-type: size; min-height: 0; border-radius: 22px; overflow: hidden; background: radial-gradient(120% 80% at 50% 0%, #2c1d52, #120c24 62%, #0a0716); border: 1px solid rgba(255,255,255,.14); box-shadow: 0 40px 80px -40px #000; }
  .sky { position: absolute; inset: 0 0 25cqh 0; } .sky i { position: absolute; bottom: 0; background: linear-gradient(180deg, #1d1438, #120b26); border-radius: 3px 3px 0 0; opacity: .8; } .sky i::after { content: ''; position: absolute; inset: 8% 18%; background: repeating-linear-gradient(0deg, rgba(255,200,130,.3) 0 3px, transparent 3px 14px); opacity: .5; }
  .row { position: absolute; left: 2cqw; right: 2cqw; top: 3cqh; bottom: 25cqh; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 1cqw; }
  .arena { all: unset; box-sizing: border-box; cursor: pointer; position: relative; display: grid; grid-template-rows: auto auto 1fr auto auto; min-height: 0; padding: 0 .5cqw .6cqh; border-radius: 6px 6px 0 0; background: linear-gradient(180deg, color-mix(in oklab, color-mix(in oklab, #F660B9 calc(var(--s) * 100%), #7d63d6) 30%, #17121f), #0d0918); box-shadow: inset 0 0 0 1px rgba(255,255,255,.12), 0 14px 28px -10px #000; opacity: 0; transform: translateY(40px); transition: opacity .8s ease calc(var(--i) * 110ms), transform .8s cubic-bezier(.2,.8,.2,1) calc(var(--i) * 110ms), background .5s; }
  .tour.in .arena { opacity: 1; transform: none; } .arena:focus-visible { outline: 2px solid #FFC79A; outline-offset: 3px; }
  .arena.anchor { box-shadow: inset 0 0 0 3px #FF945A, 0 0 40px -6px rgba(255,148,90,.55), 0 14px 28px -10px #000; background: linear-gradient(180deg, color-mix(in oklab, #FF945A 26%, #17121f), #0d0918); } .arena.twin { box-shadow: inset 0 0 0 3px #F660B9, 0 0 30px -8px rgba(246,96,185,.6), 0 14px 28px -10px #000; }
  .crest { position: relative; justify-self: center; margin-top: -2.4cqw; width: 5cqw; min-width: 2.4rem; z-index: 2; } .crest svg { display: block; width: 100%; filter: drop-shadow(0 4px 6px #000a); } .crest path { fill: color-mix(in oklab, #F660B9 calc(var(--s) * 100%), #7d63d6); stroke: #FFE6C9; stroke-width: 2.2; } .anchor .crest path { fill: #FF945A; }
  .crest b { position: absolute; inset: 0 0 18% 0; display: grid; place-content: center; font: 800 clamp(.7rem, 1.6cqw, 1.3rem) var(--font-family, 'Syne', sans-serif); color: #fff; letter-spacing: -.1em; }
  .roof { height: .7cqh; margin: .4cqh -.5cqw 1cqh; background: repeating-linear-gradient(90deg, #FFE6C9 0 .5cqw, transparent .5cqw 1cqw); opacity: .35; }
  .mq { position: relative; display: grid; grid-template-columns: repeat(24, 1fr); gap: 1px; padding: 0 0 1.6cqh; margin: 0 .3cqw; min-height: 0; border-radius: 6px; background: #07050d; box-shadow: inset 0 0 0 1px rgba(255,255,255,.14); }
  .col { position: relative; display: block; } .col i { position: absolute; left: 8%; right: 8%; bottom: 1.6cqh; height: calc(var(--w) * (100% - 1.6cqh)); min-height: 3%; border-radius: 99px 99px 2px 2px; transition: height .6s cubic-bezier(.2,.8,.2,1), background .4s; }
  .ghost { border: 1.5px dashed rgba(255,199,154,.75); background: transparent; left: 0 !important; right: 0 !important; z-index: 2; border-radius: 3px !important; } .arena.anchor .ghost { display: none; }
  .bar { background: color-mix(in oklab, #F660B9 calc(var(--s) * 100%), #9a7cf0); opacity: calc(.62 + var(--s) * .38); } .arena.anchor .bar { background: linear-gradient(180deg, #FFB98E, #FF945A); opacity: 1; box-shadow: 0 0 10px rgba(255,148,90,.6); } .bar.now { background: #fff !important; box-shadow: 0 0 12px #fff, 0 0 24px #F660B9; opacity: 1; }
  .rl2 { position: absolute; left: 0; right: 0; bottom: .1cqh; display: flex; justify-content: space-between; padding: 0 .3rem; } .rl2 em { font: 700 max(.6rem, .85cqw) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #9d8cb2; }
  .dn { justify-self: center; margin-top: .8cqh; font: 800 clamp(1.3rem, 2.8cqw, 2.6rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: .04em; color: #FFF3EE; }
  .tk { display: grid; gap: .1rem; justify-items: center; margin: .8cqh .2cqw 0; padding: .5cqh .3cqw; border-radius: 4px; background: #f3e9d6; color: #2a1e12; text-align: center; transform: rotate(-1deg); box-shadow: 0 4px 8px #0008; } .arena:nth-child(even) .tk { transform: rotate(1deg); }
  .tk small { font: 800 max(.55rem, .75cqw) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; color: #8a6a3e; } .tk span { font: 600 clamp(.72rem, 1.05cqw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); line-height: 1.15; } .tk b { font-weight: 800; }
  .road { position: absolute; left: 0; right: 0; bottom: 0; height: 22cqh; background: linear-gradient(180deg, #2b2733, #15121b); border-top: .6cqh solid #4a4456; } .dash { position: absolute; left: 0; right: 0; top: 78%; height: .7cqh; background: repeating-linear-gradient(90deg, #ffd9a8 0 3cqw, transparent 3cqw 6cqw); opacity: .7; } .road.go .dash { animation: road .5s linear infinite; }
  .bus { position: absolute; bottom: 4cqh; width: 25cqw; min-width: 8rem; transform: translateX(-50%); transition: left 1.4s cubic-bezier(.55,0,.25,1); z-index: 3; } .bus svg { display: block; width: 100%; height: auto; filter: drop-shadow(0 10px 10px #000a); transition: transform .2s; } .bus.rev svg { transform: scaleX(-1); } .bus.go svg { animation: bounce .35s ease-in-out infinite; }
  .wh { transform-box: fill-box; transform-origin: center; } .bus.go .wh { animation: spin .45s linear infinite; }
  @keyframes road { to { background-position: -6cqw 0; } } @keyframes spin { to { transform: rotate(360deg); } } @keyframes bounce { 50% { transform: translateY(-2px); } } .bus.rev.go svg { animation-name: bounce2; } @keyframes bounce2 { 0%,100% { transform: scaleX(-1) translateY(0); } 50% { transform: scaleX(-1) translateY(-2px); } }
  @media (max-width: 1000px) { .vch { min-height: 0; } .tour { min-height: 30rem; } }
  @media (prefers-reduced-motion: reduce) { .arena { opacity: 1; transform: none; transition: none; } .bus { transition: none; } .road.go .dash, .bus.go svg, .bus.go .wh { animation: none; } }
  /* Fokus: Setlist-Zettel und Wappen nur beim aktiven/gehoverten Tag */
  .arena .tk { opacity: 0; transition: opacity .25s; }
  .arena:hover .tk, .arena:focus-visible .tk, .arena.anchor .tk, .arena.twin .tk { opacity: 1; }
  .arena .crest { opacity: 0; transition: opacity .25s; }
  .arena:hover .crest, .arena:focus-visible .crest, .arena.anchor .crest, .arena.twin .crest { opacity: 1; }
</style>
