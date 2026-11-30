<script>
  // WORLD 01 · Kapitel 4: Seasons & Skips (Jahreszeiten, Early Exits, Skip-Paradox). Datenbasis: rhythm_extras.json (music-only, volle Jahre 2020–2025).
  import ChapterMark from './ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import Cover from '../portal/Cover.svelte';
  import { extras, nameOf, imgOf, pct, monthLabel } from '../worlds/data.js';

  const SEASONS = [['winter', '#9ad0ff'], ['spring', '#F660B9'], ['summer', '#FFD0A8'], ['autumn', '#FF945A']];
  let on = $state({ winter: true, spring: true, summer: true, autumn: true });
  const W = 800, H = 240, PX = 20;
  const smax = Math.max(...SEASONS.flatMap(([s]) => extras.seasonHours[s]));
  const path = (arr) => arr.map((v, h) => `${h ? 'L' : 'M'}${(PX + (h / 23) * (W - 2 * PX)).toFixed(1)} ${(H - 30 - (v / smax) * (H - 50)).toFixed(1)}`).join(' ');
  const mp = extras.monthPulse, mmax = Math.max(...Object.values(mp));
  const MN = ['J', 'F', 'M', 'A', 'M', 'J', 'J', 'A', 'S', 'O', 'N', 'D'];
  const sk = extras.skips.byHour, kmax = Math.max(...sk);
  let hov = $state(null);
</script>

<div id="rhythm-seasons" class="sx">
  <div use:cinematicReveal><ChapterMark n={4} total={4} title="Seasons & skips" /></div>
  <h3 class="h" use:cinematicReveal>The year has a pulse. <em>So does impatience.</em></h3>
  <p class="lead" use:cinematicReveal>Complete years {extras.fullYears[0]}–{extras.fullYears.at(-1)}, music only. Average minutes per day.</p>

  <div class="card" use:cinematicReveal={{ y: 40 }}>
    <div class="row">{#each SEASONS as [s, c]}<button class="pk" class:on={on[s]} style="--c:{c}" aria-pressed={on[s]} onclick={() => (on[s] = !on[s])}>{s}</button>{/each}</div>
    <svg viewBox="0 0 {W} {H}" role="img" aria-label="Listening by hour of day for each season">
      {#each [0, 6, 12, 18, 23] as h}<text x={PX + (h / 23) * (W - 2 * PX)} y={H - 8} class="ax" text-anchor="middle">{String(h).padStart(2, '0')}</text>{/each}
      {#each SEASONS as [s, c]}{#if on[s]}<path d={path(extras.seasonHours[s])} fill="none" stroke={c} stroke-width="2.4" />{/if}{/each}
    </svg>
    <div class="mp">{#each Object.entries(mp) as [m, v]}<div title="{v} min/day"><i style="height:{(v / mmax) * 100}%"></i><span>{MN[m - 1]}</span></div>{/each}</div>
    <p class="note">Bars: average minutes per day by calendar month.</p>
  </div>

  <div class="two" use:cinematicReveal={{ y: 40 }}>
    <div class="card">
      <p class="ov">Early exits by hour</p>
      <p class="note">{pct(extras.skips.overall, 0)} of recorded plays end before 30 seconds. {extras.skips.definition}</p>
      <div class="hb">{#each sk as v, h}<div role="presentation" onmouseenter={() => (hov = h)} onmouseleave={() => (hov = null)}><i style="height:{(v / kmax) * 100}%"></i><span>{h % 6 === 0 ? String(h).padStart(2, '0') : ''}</span></div>{/each}</div>
      <p class="note">{hov !== null ? `${String(hov).padStart(2, '0')}:00 · ${pct(sk[hov], 0)} early exits` : 'Hover an hour. Very quiet hours have few plays.'}</p>
    </div>
    <div class="card">
      <p class="ov">The skip paradox</p>
      <p class="note">{extras.skipParadox.definition}</p>
      <ol class="sp">{#each extras.skipParadox.songs as s}<li><Cover src={imgOf(s.artistId)} label={nameOf(s.artistId)} round size="clamp(3rem, 3.6vw, 4.8rem)" /><b>{s.title}</b><span>{nameOf(s.artistId)}</span><em>{pct(s.earlyRate, 0)} skipped · {s.listens} full listens</em></li>{/each}</ol>
    </div>
  </div>
</div>

<style>
  .sx { position: relative; margin-top: 6rem; color: #fff; }
  .h { margin: 1rem 0 0; font: 700 clamp(2rem, 5vw, 3.4rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; } .h em { font: italic 400 1.05em var(--font-editorial, 'Instrument Serif', serif); color: #FFB98E; }
  .lead { margin: .8rem 0 0; font: 400 clamp(1.2rem, 1.6vw, 1.9rem)/1.5 var(--font-body, 'DM Sans', sans-serif); color: #E8D6F0; max-width: 46rem; }
  .card { margin-top: 1.6rem; padding: 1.2rem; border-radius: 22px; background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.14); display: grid; gap: .8rem; align-content: start; }
  .row { display: flex; gap: .5rem; flex-wrap: wrap; } .pk { all: unset; cursor: pointer; padding: .5rem 1.2rem; border-radius: 999px; border: 1.5px solid var(--c); color: var(--c); font: 700 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; opacity: .45; } .pk.on { opacity: 1; background: color-mix(in srgb, var(--c) 22%, transparent); } .pk:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  svg { width: 100%; height: auto; } .ax { font: 600 15px var(--font-body, 'DM Sans', sans-serif); fill: #CDB5D2; }
  .mp, .hb { display: flex; align-items: end; gap: 4px; height: 90px; } .mp div, .hb div { flex: 1; height: 100%; display: grid; grid-template-rows: 1fr auto; text-align: center; } .mp i, .hb i { align-self: end; background: linear-gradient(#FF945A, #8b5bc9); border-radius: 4px 4px 1px 1px; min-height: 2px; } .hb { height: 120px; gap: 2px; } .mp span, .hb span { font: 600 clamp(.7rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; height: 1.2em; }
  .ov { margin: 0; font: 700 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; text-transform: uppercase; color: #FFB98E; } .note { margin: 0; font: 400 clamp(.95rem, 1.1vw, 1.3rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; }
  .two { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1rem; }
  .sp { list-style: none; margin: 0; padding: 0; display: grid; gap: .6rem; } .sp li { display: grid; grid-template-columns: auto 1fr; column-gap: 1rem; align-items: center; padding-bottom: .5rem; border-bottom: 1px solid rgba(255,255,255,.08); } .sp li :global(.cov) { grid-row: span 3; } .sp b { font: 700 clamp(1.1rem, 1.4vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); } .sp span { font: 400 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; } .sp em { font: normal 600 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #FF945A; }
</style>
