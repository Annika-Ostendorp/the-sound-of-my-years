<script>
  // WORLD 03 · The Eras I Never Named (Szene 04). Kapitel: 1 Streamgraph der Epochen · 2 Time Lens · 3 Musical Déjà Vu.
  import { stack, area, curveBasis, stackOffsetWiggle, stackOrderInsideOut } from 'd3';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { eras, nameOf, fmt, pct, monthLabel, dateLabel, colorOf } from './data.js';

  const months = eras.months;
  const N = 12;
  const totals = {};
  for (const m of months) for (const a of m.artistMinutes) totals[a.artistId] = (totals[a.artistId] ?? 0) + a.minutes;
  const topIds = Object.entries(totals).sort((a, b) => b[1] - a[1]).slice(0, N).map(([id]) => id);
  const rows = months.map((m) => {
    const r = { other: 0 }; let s = 0;
    for (const id of topIds) r[id] = 0;
    for (const a of m.artistMinutes) { if (topIds.includes(a.artistId)) { r[a.artistId] = a.minutes; s += a.minutes; } }
    r.other = Math.max(0, m.totalMinutes - s);
    return r;
  });
  const keys = [...topIds, 'other'];
  const layers = stack().keys(keys).offset(stackOffsetWiggle).order(stackOrderInsideOut)(rows);
  const W = 1000, H = 330, PADX = 20;
  const ext = [Math.min(...layers.flatMap((l) => l.map((p) => p[0]))), Math.max(...layers.flatMap((l) => l.map((p) => p[1])))];
  const X = (i) => PADX + (i / (months.length - 1)) * (W - 2 * PADX);
  const Y = (v) => 20 + (1 - (v - ext[0]) / (ext[1] - ext[0])) * (H - 60);
  const gen = area().x((d, i) => X(i)).y0((d) => Y(d[0])).y1((d) => Y(d[1])).curve(curveBasis);
  const idx = Object.fromEntries(months.map((m, i) => [m.month, i]));
  const eraBands = eras.eras.map((e) => ({ ...e, i0: idx[e.from], i1: idx[e.to] }));
  let era = $state(eraBands[eraBands.length - 1]);
  const yearTicks = eras.years.map((y) => ({ y, i: idx[`${y}-01`] ?? months.findIndex((m) => m.month.startsWith(String(y))) }));

  // ---------- Time Lens ----------------------------------------------------------------------------------------
  let win = $state(6);
  let aStart = $state(Math.max(0, idx['2024-01'] ?? 60));
  let bStart = $state(months.length - 6);
  $effect(() => { aStart = Math.min(aStart, months.length - win); bStart = Math.min(bStart, months.length - win); });
  function windowTop(start) {
    const sl = months.slice(start, start + win);
    const acc = {}; let tot = 0;
    for (const m of sl) { tot += m.totalMinutes; for (const a of m.artistMinutes) acc[a.artistId] = (acc[a.artistId] ?? 0) + a.minutes; }
    return { tot, top: Object.entries(acc).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([id, mn], r) => ({ id, mn, share: tot ? mn / tot : 0, rank: r + 1 })), from: sl[0]?.month, to: sl[sl.length - 1]?.month, acc };
  }
  const A = $derived(windowTop(aStart));
  const B = $derived(windowTop(bStart));
  const rankIn = (w, id) => { const o = Object.entries(w.acc).sort((a, b) => b[1] - a[1]).findIndex(([k]) => k === id); return o < 0 ? null : o + 1; };

  // ---------- Déjà vu ---------------------------------------------------------------------------------------------------
  const pairs = eras.dejaVu;
  const pairOf = Object.fromEntries(pairs.map((p) => [p.dateA, p]));
  const dayList = pairs.map((p) => p.dateA).sort();
  const year = dayList[0].slice(0, 4);
  const mNames = [...new Set(dayList.map((d) => d.slice(0, 7)))];
  let chosen = $state(pairs[0].dateA);
  let spinning = $state(false);
  let revealed = $state(true);
  const pr = $derived(pairOf[chosen]);
  const dA = $derived(eras.dejaVuDays[pr.dateA]);
  const dB = $derived(eras.dejaVuDays[pr.dateB]);
  const yrFrac = (iso) => { const d = new Date(iso + 'T12:00:00'); return d.getFullYear() + (d.getMonth() + d.getDate() / 31) / 12; };
  const angle = (iso) => ((yrFrac(iso) - 2018) / 9) * 330 - 5;
  function choose(d) { if (d === chosen && revealed) return; chosen = d; revealed = false; spinning = true; setTimeout(() => { spinning = false; revealed = true; }, 1500); }
  const best = pairs[0].dateA;
  const surprise = () => choose(pairs[Math.floor(Math.random() * Math.min(40, pairs.length))].dateA);
  const hmax = (d) => Math.max(1, ...d.h);
  const sim = (p) => p.cosineSimilarity;
</script>

<section id="eras" aria-label="World 03 · The eras I never named">
  <WorldEntrance
    eyebrow="WORLD THREE · TIME LENS" numeral="03" title="The eras" em="I never named."
    lead="A shifting landscape of discoveries, returns and musical chapters."
    chips={[{ id: 'eras-stream', n: '01', label: 'The stream of years' }, { id: 'eras-lens', n: '02', label: 'Time lens' }, { id: 'eras-deja', n: '03', label: 'Musical déjà vu' }]}
    palette={{ a1: '#F660B9', a2: '#C39BFF', a3: '#FF945A' }} />

  <div class="tw-sec" style="--a1:#F660B9;--a2:#C39BFF;--a3:#FF945A">
    <div class="tw-glow"></div>
    <div class="tw-wrap">
      <!-- 01 STREAM -->
      <div id="eras-stream">
        <div use:cinematicReveal><ChapterMark n={1} total={3} title="The stream of years" /></div>
        <h3 class="tw-h" use:cinematicReveal>Eight chapters <em>found in the data.</em></h3>
        <p class="tw-lead" use:cinematicReveal>Months that sound alike are grouped into eras. The method is fixed; the names are still mine to give.</p>
        <div class="tw-card sg" use:cinematicReveal={{ y: 40 }}>
          <svg class="tw-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Streamgraph of the twelve most listened artists by month, with eight era bands">
            {#each eraBands as e, k}
              <rect class="band" class:on={era.id === e.id} x={X(e.i0) - 3} y="6" width={Math.max(6, X(e.i1) - X(e.i0) + 6)} height={H - 32} rx="8" role="button" tabindex="0" aria-label="Era {k + 1}: {monthLabel(e.from)} to {monthLabel(e.to)}" onclick={() => (era = e)} onkeydown={(ev) => ev.key === 'Enter' && (era = e)} onmouseenter={() => (era = e)} />
              <text class="eno" x={(X(e.i0) + X(e.i1)) / 2} y={H - 14} text-anchor="middle">{String(k + 1).padStart(2, '0')}</text>
            {/each}
            {#each layers as l, k}<path d={gen(l)} fill={keys[k] === 'other' ? 'rgba(255,255,255,.07)' : colorOf(keys[k])} fill-opacity={keys[k] === 'other' ? 1 : 0.82} stroke="rgba(16,11,30,.7)" stroke-width=".6" style="pointer-events:none"><title>{keys[k] === 'other' ? 'everyone else' : nameOf(keys[k])}</title></path>{/each}
            {#each yearTicks as t}{#if t.i >= 0}<text class="yt" x={X(t.i)} y={H + 14} text-anchor="middle">{t.y}</text>{/if}{/each}
          </svg>
          <div class="leg">{#each topIds as id}<span><i style="background:{colorOf(id)}"></i>{nameOf(id)}</span>{/each}</div>
        </div>
        <div class="tw-card eracard" use:cinematicReveal>
          <p class="tw-over">Era {era.id.slice(-2)} · {monthLabel(era.from)} – {monthLabel(era.to)} · {era.months} observed months</p>
          <p class="tw-big">Led by {era.top.slice(0, 3).map((t) => nameOf(t[0])).join(', ')}</p>
          <p class="tw-note">{#if era.rising.length}New at the top compared with the era before: {era.rising.map(nameOf).join(', ')}.{:else}The first era of the archive.{/if} Share of the era's {fmt(era.minutes)} minutes: {era.top.map((t) => `${nameOf(t[0])} ${pct(t[2], 0)}`).join(' · ')}.</p>
          <p class="tw-flag">Unnamed era — your name goes here</p>
        </div>
        <p class="tw-note under">Method: monthly artist shares (Hellinger distance) cut into 8 contiguous segments by dynamic programming, at least 4 months each. Months under 30 recorded minutes are skipped; unobserved months are gaps, not silence.</p>
      </div>

      <!-- 02 LENS -->
      <div id="eras-lens" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={2} total={3} title="Time lens" /></div>
        <h3 class="tw-h" use:cinematicReveal>Put two <em>moments</em> side by side.</h3>
        <p class="tw-lead" use:cinematicReveal>Drag the two lenses across the years and see who stepped forward and who stepped back.</p>
        <div class="tw-card lens" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-row"><span class="tw-over">Window</span>{#each [3, 6, 12] as w}<button class="tw-btn" aria-pressed={win === w} onclick={() => (win = w)}>{w} months</button>{/each}</div>
          <svg class="tw-svg mini" viewBox="0 0 {W} 70" aria-hidden="true">
            {#each layers as l, k}<path d={gen(l)} transform="translate(0,-110) scale(1,.5) translate(0,110)" fill={keys[k] === 'other' ? 'rgba(255,255,255,.05)' : colorOf(keys[k])} fill-opacity=".45" />{/each}
            <rect x={X(aStart)} y="2" width={X(Math.min(months.length - 1, aStart + win - 1)) - X(aStart) + 4} height="64" rx="8" fill="rgba(255,148,90,.28)" stroke="#FF945A" stroke-width="2" />
            <rect x={X(bStart)} y="2" width={X(Math.min(months.length - 1, bStart + win - 1)) - X(bStart) + 4} height="64" rx="8" fill="rgba(246,96,185,.28)" stroke="#F660B9" stroke-width="2" />
            <text x={X(aStart) + 6} y="18" class="ln" fill="#FFD0A8">A</text><text x={X(bStart) + 6} y="18" class="ln" fill="#F8B8DB">B</text>
          </svg>
          <div class="sl2">
            <label><span class="tw-over">Lens A · {monthLabel(A.from)} – {monthLabel(A.to)}</span><input class="tw-range" type="range" min="0" max={months.length - win} bind:value={aStart} /></label>
            <label><span class="tw-over">Lens B · {monthLabel(B.from)} – {monthLabel(B.to)}</span><input class="tw-range" type="range" min="0" max={months.length - win} bind:value={bStart} /></label>
          </div>
          <div class="cmp">
            {#each [{ w: A, k: 'A', c: '#FF945A', o: B }, { w: B, k: 'B', c: '#F660B9', o: A }] as side}
              <div>
                <p class="tw-over" style="color:{side.c}">Lens {side.k} · {fmt(side.w.tot)} min</p>
                <ol>{#each side.w.top as t}{@const ro = rankIn(side.o, t.id)}<li><span class="rk">{t.rank}</span><b>{nameOf(t.id)}</b><i style="--w:{t.share * 220}%;background:{side.c}"></i><em>{pct(t.share, 0)}{#if ro}<small> · #{ro} in {side.k === 'A' ? 'B' : 'A'}</small>{:else}<small> · absent in {side.k === 'A' ? 'B' : 'A'}</small>{/if}</em></li>{/each}</ol>
              </div>
            {/each}
          </div>
          <p class="tw-note">Shares use the top 15 artists stored per month; the rest of each month stays in "everyone else".</p>
        </div>
      </div>

      <!-- 03 DEJA VU -->
      <div id="eras-deja" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={3} total={3} title="Musical déjà vu" /></div>
        <h3 class="tw-h" use:cinematicReveal>A day in {year} that <em>sounds like another.</em></h3>
        <p class="tw-lead" use:cinematicReveal>Pick a day. The wheel turns back through the years to the day with the most similar mix of artists.</p>
        <div class="tw-card dj" use:cinematicReveal={{ y: 40 }}>
          <div class="cal" role="group" aria-label="Days in {year} with enough listening">
            {#each mNames as mn}
              <div class="mc"><span>{monthLabel(mn, true)}</span>
                <div class="dd">{#each dayList.filter((d) => d.startsWith(mn)) as d}<button class="dot" class:on={d === chosen} style="--s:{sim(pairOf[d])}" title="{dateLabel(d)} · {pct(sim(pairOf[d]), 0)}" aria-label="{dateLabel(d)}, similarity {pct(sim(pairOf[d]), 0)}" onclick={() => choose(d)}></button>{/each}</div></div>
            {/each}
          </div>
          <div class="tw-row"><button class="tw-btn" onclick={surprise}>Surprise me</button><button class="tw-btn" onclick={() => choose(best)}>Strongest twin of the year</button><span class="tw-note">{eras.eligibleDays} days qualify (45+ min, 5+ artists, none above half the day).</span></div>

          <div class="stageDj">
            <div class="fp"><p class="tw-over">A day in {year}</p><p class="tw-big">{dateLabel(pr.dateA)}</p>
              <svg viewBox="-100 -100 200 200" class="tw-svg ring" aria-label="Hourly fingerprint">{#each dA.h as v, h}<line x1="0" y1="-34" x2="0" y2={-34 - (v / hmax(dA)) * 56} stroke="#FF945A" stroke-width="5" stroke-linecap="round" transform="rotate({h * 15})" opacity={0.35 + 0.65 * (v / hmax(dA))} />{/each}<text y="4" text-anchor="middle" class="ctr">{fmt(dA.m)} min</text></svg>
              <p class="tw-note">{dA.top.map(([id]) => nameOf(id)).join(' · ')}</p></div>

            <div class="wheel" aria-live="polite">
              <svg viewBox="-110 -110 220 220" class="tw-svg">
                <circle r="92" fill="none" stroke="rgba(255,255,255,.12)" />
                {#each eras.years as y}<g transform="rotate({((y - 2018) / 9) * 330 - 5})"><line y1="-92" y2="-84" stroke="rgba(255,255,255,.4)" /><text y="-98" text-anchor="middle" class="wy">{y}</text></g>{/each}
                <g class="hand" style="transform:rotate({spinning ? angle(pr.dateB) + 1080 : angle(pr.dateB)}deg);transition:transform {spinning ? 1.4 : 0}s cubic-bezier(.2,.7,.1,1)"><line y2="-80" stroke="#F660B9" stroke-width="3" stroke-linecap="round" /><circle cy="-80" r="6" fill="#F660B9" /></g>
                <circle r="4" fill="#FFD0A8" />
              </svg>
              <p class="sc">{#if revealed}<b>{pct(pr.cosineSimilarity, 0)}</b> alike{:else}turning back through time…{/if}</p>
            </div>

            <div class="fp"><p class="tw-over" style="color:#F660B9">A day in the past</p><p class="tw-big">{revealed ? dateLabel(pr.dateB) : '—'}</p>
              <svg viewBox="-100 -100 200 200" class="tw-svg ring" aria-label="Hourly fingerprint" style="opacity:{revealed ? 1 : 0.2};transition:opacity .6s">{#each dB.h as v, h}<line x1="0" y1="-34" x2="0" y2={-34 - (v / hmax(dB)) * 56} stroke="#F660B9" stroke-width="5" stroke-linecap="round" transform="rotate({h * 15})" opacity={0.35 + 0.65 * (v / hmax(dB))} />{/each}<text y="4" text-anchor="middle" class="ctr">{fmt(dB.m)} min</text></svg>
              <p class="tw-note">{dB.top.map(([id]) => nameOf(id)).join(' · ')}</p></div>
          </div>
          <p class="tw-note chk">{#if revealed}Shared artists: {pr.sharedArtists}. Without {nameOf(pr.sharedArtistId)}, the strongest link, the match is still {pct(pr.withoutTop, 0)}{pr.withoutTop > 0.35 ? ' — it does not hang on one artist.' : ' — this twin leans on that one artist.'}{/if}</p>
          <p class="tw-note">{eras.dejaVuMethod}</p>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  .sg, .lens, .dj { margin-top: 2.4rem; padding: 1.1rem; }
  .band { fill: transparent; stroke: transparent; cursor: pointer; transition: fill .3s, stroke .3s; }
  .band.on { fill: rgba(255,255,255,.07); stroke: rgba(255,199,154,.6); }
  .eno { font-size: 10px; letter-spacing: .12em; fill: #CDB5D2 !important; pointer-events: none; }
  .yt { font-size: 11px; fill: #B8A2C6 !important; }
  .leg { display: flex; flex-wrap: wrap; gap: .4rem 1rem; margin-top: 1.3rem; font: 600 .72rem var(--font-body, 'DM Sans', sans-serif); } .leg i { display: inline-block; width: 9px; height: 9px; border-radius: 50%; margin-right: .35rem; }
  .eracard { margin-top: 1rem; display: grid; gap: .5rem; } .under { margin-top: 1rem; }
  .mini { margin-top: 1rem; } .ln { font: 700 12px var(--font-family, 'Syne', sans-serif); }
  .sl2 { display: grid; grid-template-columns: 1fr 1fr; gap: 1.4rem; margin-top: .6rem; } @media (max-width: 700px) { .sl2 { grid-template-columns: 1fr; } }
  .cmp { display: grid; grid-template-columns: 1fr 1fr; gap: 1.6rem; margin-top: 1.4rem; } @media (max-width: 700px) { .cmp { grid-template-columns: 1fr; } }
  .cmp ol { list-style: none; margin: .6rem 0 0; padding: 0; display: grid; gap: .55rem; }
  .cmp li { position: relative; display: grid; grid-template-columns: 1.6rem 1fr auto; align-items: baseline; gap: .4rem; padding-bottom: .5rem; font: 600 .9rem var(--font-body, 'DM Sans', sans-serif); }
  .cmp li i { position: absolute; left: 0; bottom: 0; height: 3px; width: min(100%, var(--w)); border-radius: 3px; opacity: .8; transition: width .5s; }
  .cmp .rk { font: 700 .7rem var(--font-family, 'Syne', sans-serif); color: #B8A2C6; } .cmp em { font-style: normal; color: #FFD0A8; } .cmp small { color: #B8A2C6; font-size: .68rem; }
  .cal { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: .9rem 1rem; margin-bottom: 1rem; }
  .mc > span { font: 700 .6rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; color: #CDB5D2; text-transform: uppercase; }
  .dd { display: flex; flex-wrap: wrap; gap: 4px; margin-top: .35rem; }
  .dot { width: 13px; height: 13px; border-radius: 50%; border: 0; padding: 0; cursor: pointer; background: color-mix(in oklab, #F660B9 calc(var(--s) * 140%), #4a3a73); transition: transform .2s; }
  .dot:hover { transform: scale(1.5); } .dot.on { outline: 2px solid #FFD0A8; outline-offset: 2px; transform: scale(1.4); } .dot:focus-visible { outline: 2px solid #fff; }
  .stageDj { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1rem; align-items: center; margin-top: 1.6rem; } @media (max-width: 800px) { .stageDj { grid-template-columns: 1fr; } }
  .fp { text-align: center; } .ring { max-width: 240px; margin: .4rem auto; } .ctr { font: 700 13px var(--font-family, 'Syne', sans-serif); fill: #FFF3EE !important; }
  .wheel { text-align: center; } .wheel svg { max-width: 260px; margin: 0 auto; } .wy { font-size: 9px; fill: #CDB5D2 !important; }
  .hand { transform-origin: 0 0; }
  .sc { margin: .4rem 0 0; font: 400 1.3rem var(--font-editorial, 'Instrument Serif', serif); color: #E6D0E4; } .sc b { font: 700 2rem var(--font-family, 'Syne', sans-serif); color: #FFD0A8; letter-spacing: -.04em; }
  .chk { margin-top: 1.2rem; color: #E6D0E4; }
  @media (prefers-reduced-motion: reduce) { .hand { transition: none !important; } }
</style>
