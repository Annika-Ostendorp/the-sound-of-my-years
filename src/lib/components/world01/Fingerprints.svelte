<script>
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

  let anchor = $state(best.a);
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
  onDestroy(() => clearInterval(timer));
  const BARS = Array.from({ length: 24 }, (_, h) => h);
  let grid, shown = $state(false);
  onMount(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { shown = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { shown = true; io.disconnect(); } }, { threshold: 0.25 });
    io.observe(grid); return () => io.disconnect();
  });
</script>

<section id="chapter-3" class="fp tw-sec flat" style="--a1:#FFB98E;--a2:#F660B9;--a3:#C39BFF" aria-labelledby="fp-title">
  <div class="tw-glow"></div>
  <div class="vch">
    <div class="vch-head">
      <div>
        <div use:cinematicReveal={{ y: 20, blur: 6, start: 'top 98%', end: 'top 84%', lock: false }}><ChapterMark n={3} title="My musical fingerprint" /></div>
        <h3 id="fp-title" class="vch-h" use:cinematicReveal={{ y: 40, blur: 12, start: 'top 96%', end: 'top 66%' }}>Seven days, <em>seven waveforms.</em></h3>
        <p class="vch-q"><b>THE QUESTION</b>Which days of the week sound the same?</p>
      </div>
      <ol class="how" use:cinematicReveal={{ y: 20, blur: 6, start: 'top 96%', end: 'top 72%', lock: false }}>
        <li><span><b>Each track is one weekday.</b> Left to right is the day from 00:00 to 23:00, a taller wave means more listening in that hour.</span></li>
        <li><span><b>Click a track</b> to make it the reference. The others turn pinker the more their day sounds like it.</span></li>
        <li><span>Move over the tracks or press <b>Play</b> to sweep through the day.</span></li>
      </ol>
    </div>

    <div class="vch-split lanes-split">
      <div class="vch-side">
        <div class="tw-card clk">
          <p class="tw-over">Playhead</p>
          <b class="time">{hh(ph)}</b>
          <p class="fl-t">At this hour <b>{FULL[loudestAt]}</b> is the loudest day.</p>
          <button type="button" class="tw-btn" aria-pressed={playing} onclick={play}>{playing ? '❚❚ Pause' : '▶ Play through the day'}</button>
        </div>
        <div class="tw-card clk">
          <p class="tw-over">{FULL[active]} sounds most like</p>
          <b class="who">{FULL[nearest]} <em>{pct(R[active][nearest])}%</em></b>
          <p class="fl-t">and least like <b>{FULL[farthest]}</b> ({pct(R[active][farthest])}%). Overall the closest twins are {FULL[best.a]} and {FULL[best.b]}, the odd pair {FULL[worst.a]} and {FULL[worst.b]}. Monday to Friday are {pct(wkAvg)}% alike on average, Saturday and Sunday {pct(R.SAT.SUN)}%.</p>
        </div>
      </div>

      <div class="daw" class:in={shown} bind:this={grid} role="group" aria-label="Weekday waveforms"
        onpointerleave={() => {}}>
        <div class="ruler" aria-hidden="true"><span class="rl"></span>{#each [0, 3, 6, 9, 12, 15, 18, 21] as h}<span class="rt" style="left:{(h / 24) * 100}%">{String(h).padStart(2, '0')}</span>{/each}</div>
        <div class="lanes">
          {#each IDS as d, i (d)}
            {@const isA = d === active}
            <button type="button" class="lane" class:anchor={isA} class:twin={!isA && d === nearest} aria-pressed={d === anchor}
              style="--i:{i};--s:{sim(d).toFixed(3)}"
              onclick={() => (anchor = d)} onpointerenter={() => (hover = d)} onpointerleave={() => (hover = null)} onfocus={() => (hover = d)} onblur={() => (hover = null)}
              onpointermove={(e) => { const r = e.currentTarget.querySelector('.wave').getBoundingClientRect(); ph = Math.max(0, Math.min(23, Math.floor(((e.clientX - r.left) / r.width) * 24))); }}>
              <span class="ln"><b>{FULL[d].slice(0, 3).toUpperCase()}</b><small>{isA ? 'reference' : d === nearest ? 'closest twin' : d === farthest ? 'least alike' : `${pct(R[active][d])}% alike`}</small></span>
              <span class="wave" aria-hidden="true">
                {#each BARS as h}
                  <span class="col"><i class="ghost" style="--w:{(prof[active][h] / gMax).toFixed(3)}"></i><i class="bar" style="--w:{(prof[d][h] / gMax).toFixed(3)}"></i></span>
                {/each}
              </span>
              <span class="pk">{isA ? `peaks ${hh(peakOf(d))}` : `${pct(R[active][d])}%`}</span>
            </button>
          {/each}
          <span class="head" style="left:calc(11.5rem + (100% - 11.5rem - 6.5rem) * {(ph + 0.5) / 24})" aria-hidden="true"><i></i></span>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  .clk { display: grid; gap: .6rem; justify-items: start; }
  .time { font: 700 clamp(2.4rem, min(4vw, 7vh), 5rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #FFD0A8; font-variant-numeric: tabular-nums; }
  .who { font: 700 clamp(1.4rem, min(1.9vw, 3.4vh), 2.3rem)/1.1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .who em { font-style: normal; color: #F660B9; }
  .daw { position: relative; display: grid; grid-template-rows: auto 1fr; gap: .5rem; padding: clamp(.8rem, 1.4vw, 1.6rem); border-radius: 22px; background: linear-gradient(180deg, #2b2b30, #1c1b22); border: 1px solid rgba(255,255,255,.14); box-shadow: 0 40px 80px -40px #000, inset 0 1px 0 rgba(255,255,255,.12); min-height: 0; border-left: 10px solid #a5551f; border-right: 10px solid #a5551f; }
  .ruler { position: relative; height: 1.6rem; margin-left: 11.5rem; margin-right: 6.5rem; border-bottom: 1px solid rgba(255,255,255,.2); }
  .rt { position: absolute; top: 0; transform: translateX(-2px); font: 700 clamp(.8rem, .9vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .08em; color: #C9B4D3; padding-left: .3rem; border-left: 1px solid rgba(255,255,255,.3); }
  .lanes { position: relative; display: grid; grid-template-rows: repeat(7, minmax(0, 1fr)); gap: clamp(.25rem, .6vh, .5rem); min-height: 0; }
  .lane { all: unset; box-sizing: border-box; cursor: pointer; display: grid; grid-template-columns: 11.5rem minmax(0, 1fr) 6.5rem; align-items: stretch; gap: 0; min-height: 0; opacity: 0; transform: translateX(-24px); transition: opacity .8s ease calc(var(--i) * 110ms), transform .8s cubic-bezier(.2,.8,.2,1) calc(var(--i) * 110ms); }
  .daw.in .lane { opacity: 1; transform: none; }
  .lane:focus-visible { outline: 2px solid #FFC79A; outline-offset: 2px; }
  .ln { display: grid; align-content: center; gap: .1rem; padding-left: .8rem; border-radius: 12px 0 0 12px; background: rgba(255,255,255,.05); }
  .ln b { font: 800 clamp(1.1rem, min(1.6vw, 3vh), 2rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: .04em; color: #FFF3EE; } .ln small { font: 600 clamp(.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .08em; text-transform: uppercase; color: #B8A2C6; }
  .wave { position: relative; display: grid; grid-template-columns: repeat(24, 1fr); gap: 3px; padding: 4px 6px; background: color-mix(in oklab, color-mix(in oklab, #F660B9 calc(var(--s) * 100%), #7d63d6) 22%, #17151c); transition: background .5s; }
  .col { position: relative; display: block; }
  .col i { position: absolute; left: 12%; right: 12%; top: 50%; height: calc(var(--w) * 100%); min-height: 6%; transform: translateY(-50%); border-radius: 99px; transition: height .6s cubic-bezier(.2,.8,.2,1), background .4s; }
  .ghost { border: 1.5px dashed rgba(255,199,154,.7); background: transparent; left: 4% !important; right: 4% !important; z-index: 2; }
  .lane.anchor .ghost { display: none; }
  .bar { background: color-mix(in oklab, #F660B9 calc(var(--s) * 100%), #9a7cf0); opacity: calc(.6 + var(--s) * .4); }
  .lane.anchor .bar { background: linear-gradient(180deg, #FFB98E, #FF945A); opacity: 1; box-shadow: 0 0 12px rgba(255,148,90,.5); }
  .lane.anchor .wave { background: color-mix(in oklab, #FF945A 20%, #17151c); }
  .lane.twin .wave { box-shadow: inset 0 0 0 2px #F660B9; }
  .pk { display: grid; place-content: center; padding-right: .5rem; text-align: right; border-radius: 0 12px 12px 0; background: rgba(255,255,255,.05); font: 700 clamp(1rem, min(1.4vw, 2.6vh), 1.7rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; color: #FFD0A8; justify-items: end; }
  .head { position: absolute; top: -1.6rem; bottom: 0; width: 0; pointer-events: none; transition: left .45s ease; } .head i { position: absolute; left: -1px; top: 0; bottom: 0; width: 2px; background: #fff; box-shadow: 0 0 14px #fff, 0 0 30px #F660B9; } .head i::before { content: ''; position: absolute; left: -.55rem; top: 0; border: .6rem solid transparent; border-top: .8rem solid #fff; }
  .groups { display: grid; grid-template-columns: 5fr 2fr; gap: .8rem; margin-left: 11.5rem; margin-right: 6.5rem; }
  .g { padding-top: .4rem; border-top: 1.5px solid rgba(255,199,154,.5); font: 700 clamp(.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; color: #FFC79A; }
  @media (max-width: 1000px) { .daw { border-width: 0; } .lane { grid-template-columns: 5rem 1fr 3.4rem; } .ruler, .groups { margin-left: 5rem; margin-right: 3.4rem; } .head { left: calc(5rem + (100% - 8.4rem) * var(--p, .7)) !important; } .vch { min-height: 0; } }
  @media (prefers-reduced-motion: reduce) { .lane { opacity: 1; transform: none; transition: none; } }
</style>
