<script>
  // WORLD 04 · The Songs That Found Their Way Back (Szene 05). Kapitel: 1 Rückkehr-Bögen + Daten-Walze · 2 The First Spark · 3 Invisible Favourites.
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { returning, nameOf, fmt, pct, monthLabel, dateLabel } from './data.js';

  const tracks = returning.tracks;
  const T0 = new Date('2018-02-01').getTime(), T1 = new Date(returning.provenance.coverage.to).getTime();
  const W = 1000, H = 330, BASE = H - 36, PX = 24;
  const xOf = (iso) => PX + ((new Date(iso).getTime() - T0) / (T1 - T0)) * (W - 2 * PX);
  const maxGap = Math.max(...tracks.map((t) => t.gapDays));
  const arc = (t) => { const x0 = xOf(t.lastBeforeReturn), x1 = xOf(t.returnDate), h = 30 + Math.sqrt(t.gapDays / maxGap) * (BASE - 60); return `M${x0} ${BASE} C${x0} ${BASE - h * 1.3} ${x1} ${BASE - h * 1.3} ${x1} ${BASE}`; };
  const OUT = { 'artist-revival': { c: '#F660B9', l: 'The whole artist came back' }, 'lasting-return': { c: '#FF945A', l: 'It stayed for weeks' }, 'single-return': { c: '#C39BFF', l: 'A single return' } };
  const years = [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026];

  let selId = $state(returning.reel[0]?.trackId ?? tracks[0].track.id);
  const sel = $derived(tracks.find((t) => t.track.id === selId) ?? tracks[0]);
  const byId = Object.fromEntries(tracks.map((t) => [t.track.id, t]));
  // Song life journey: Monatsreihe von der ersten bis zur letzten Beobachtung
  function monthsBetween(a, b) { const out = []; let [y, m] = a.split('-').map(Number); const [y1, m1] = b.split('-').map(Number); while (y < y1 || (y === y1 && m <= m1)) { out.push(`${y}-${String(m).padStart(2, '0')}`); m++; if (m > 12) { m = 1; y++; } } return out; }
  const life = $derived.by(() => { const d = Object.fromEntries(sel.life); const ms = monthsBetween(sel.life[0][0], sel.life[sel.life.length - 1][0]); const mx = Math.max(...sel.life.map((l) => l[1])); return { ms, d, mx, peak: sel.life.reduce((a, b) => (b[1] > a[1] ? b : a))[0] }; });
  const after = $derived(sel.aftermath);
  const aftermathText = $derived(after.outcome === 'artist-revival' ? `After it came back, ${after.sameSession} other songs by the artist followed in the same session and ${after.artistTracks14d} different ones within two weeks.` : after.outcome === 'lasting-return' ? `It did not come alone, but it stayed: ${sel.returnDays90} listening days within three months.` : `It came back for a moment: ${sel.returnDays90} listening days in three months, no artist revival.`);

  // ---------- Daten-Walze --------------------------------------------------------------------------------------------
  const ROW = 64, reel = returning.reel, REP = 8;
  const items = Array.from({ length: REP }, () => reel).flat();
  let cursor = $state(0), idx = $state(0), animating = $state(false), landed = $state(true);
  const offset = $derived(-(idx * ROW) + ROW);
  function spin() {
    if (animating) return;
    const target = cursor % reel.length;
    const base = idx % reel.length;
    idx = base; animating = false;
    requestAnimationFrame(() => requestAnimationFrame(() => { animating = true; landed = false; idx = base + reel.length * 3 + ((target - base + reel.length) % reel.length); }));
  }
  function done() { if (!animating) return; animating = false; landed = true; selId = reel[idx % reel.length].trackId; cursor += 1; }
  const landedItem = $derived(reel[idx % reel.length]);
  const reduce = typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- First Spark ---------------------------------------------------------------------------------------------------
  const sparkOrder = [['immediate', 'Immediate favourites', 'Loved within a week'], ['slow', 'Slow burners', 'Peaked months after the first listen'], ['lasting', 'Long companions', 'Heard in four or more years'], ['returning', 'Returners', 'Gone for a year or more, then back']];
  const ST = returning.firstSpark.types;
  let kind = $state('immediate');
  const examples = $derived(ST[kind].examples);
  const sparkMax = (e) => Math.max(...e.life.map((l) => l[1]));
</script>

<section id="returning" aria-label="World 04 · The songs that found their way back">
  <WorldEntrance
    eyebrow="WORLD FOUR · REDISCOVERY" numeral="04" title="The songs that" em="found their way back."
    lead="Some songs disappear for years. Then, suddenly, they return."
    chips={[{ id: 'returning-arcs', n: '01', label: 'The return arcs' }, { id: 'returning-spark', n: '02', label: 'The first spark' }, { id: 'returning-invisible', n: '03', label: 'Invisible favourites' }]}
    palette={{ a1: '#FFB98E', a2: '#FF945A', a3: '#F660B9' }} />

  <div class="tw-sec" style="--a1:#FFB98E;--a2:#FF945A;--a3:#F660B9">
    <div class="tw-glow"></div>
    <div class="tw-wrap">
      <div id="returning-arcs">
        <div use:cinematicReveal><ChapterMark n={1} total={3} title="The return arcs" /></div>
        <h3 class="tw-h" use:cinematicReveal>A long silence. <em>Then the return.</em></h3>
        <p class="tw-lead" use:cinematicReveal>Each arc spans the recorded silence of one song — {fmt(returning.returnsFound)} songs went quiet for a year or more; these {tracks.length} came back loudest.</p>
        <div class="tw-card arcs" use:cinematicReveal={{ y: 40 }}>
          <svg class="tw-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Arcs from the last play before a silence to the return of {tracks.length} songs">
            {#each years as y}<line x1={xOf(`${y}-01-01`)} x2={xOf(`${y}-01-01`)} y1="10" y2={BASE} stroke="rgba(255,255,255,.07)" /><text x={xOf(`${y}-01-01`)} y={H - 12} class="yt" text-anchor="middle">{y}</text>{/each}
            <line x1={PX} x2={W - PX} y1={BASE} y2={BASE} stroke="rgba(255,255,255,.25)" />
            {#each tracks as t (t.track.id)}
              <g class="arc" class:sel={t.track.id === selId} style="--c:{OUT[t.aftermath.outcome].c}">
                <path d={arc(t)} fill="none" stroke-width="1.6" />
                <path d={arc(t)} fill="none" stroke="transparent" stroke-width="14" role="button" tabindex="0" aria-label="{t.track.title}, silent {fmt(t.gapDays)} days" onclick={() => (selId = t.track.id)} onkeydown={(e) => e.key === 'Enter' && (selId = t.track.id)} />
                <circle cx={xOf(t.returnDate)} cy={BASE} r={t.track.id === selId ? 6 : 3.2} />
              </g>
            {/each}
          </svg>
          <div class="leg">{#each Object.values(OUT) as o}<span><i style="background:{o.c}"></i>{o.l}</span>{/each}</div>
        </div>

        <div class="tw-two jr" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-card">
            <p class="tw-over">Song life journey</p>
            <p class="tw-big">{sel.track.title}</p>
            <p class="tw-note">{nameOf(sel.track.artistId)}</p>
            <svg class="tw-svg" viewBox="0 0 {Math.max(300, life.ms.length * 12)} 120" role="img" aria-label="Minutes per month for {sel.track.title}" preserveAspectRatio="none" style="height:120px;margin-top:1rem">
              {#each life.ms as m, i}{@const v = life.d[m] ?? 0}<rect x={i * 12 + 1} width="10" y={100 - (v / life.mx) * 88} height={Math.max(v ? 2 : 0, (v / life.mx) * 88)} rx="2" fill={m === life.peak ? '#FFD0A8' : '#FF945A'} opacity={v ? 0.9 : 0} />{/each}
              <line x1="0" x2="100%" y1="100" y2="100" stroke="rgba(255,255,255,.25)" />
            </svg>
            <ol class="ph">
              <li><b>First encounter</b>{monthLabel(sel.life[0][0])}</li>
              <li><b>Peak</b>{monthLabel(life.peak)}</li>
              <li><b>Silence</b>{fmt(sel.gapDays)} days</li>
              <li><b>Return</b>{dateLabel(sel.returnDate)}</li>
            </ol>
          </div>
          <div class="tw-card">
            <p class="tw-over">A song returns</p>
            <dl class="dl"><dt>First observed play</dt><dd>{dateLabel(sel.firstPlayed)}</dd><dt>Longest listening gap</dt><dd>{fmt(sel.gapDays)} days ({(sel.gapDays / 365).toFixed(1)} years)</dd><dt>Return</dt><dd>{dateLabel(sel.returnDate)} · {fmt(sel.returnListeningMinutes)} min in the next 30 days vs. {fmt(sel.initialSparkMinutes)} in the first 30</dd><dt>Aftermath</dt><dd>{aftermathText}</dd></dl>
            <p class="tw-note">A recorded gap is not proof that a song was forgotten. First observed ≠ first ever heard.</p>
          </div>
        </div>

        <div class="reelwrap tw-card" use:cinematicReveal={{ y: 40 }}>
          <div>
            <p class="tw-over">The data reel</p>
            <p class="tw-big">Let the data pick a song.</p>
            <p class="tw-note">Not random: each pull lands on the next entry of a ranked list — longest silence, strongest return, most recent, and so on.</p>
            <button class="tw-btn" onclick={spin} disabled={animating}>{animating ? 'Spinning…' : 'Pull the reel'}</button>
            {#if landed}<p class="why">{landedItem.reason}</p>{/if}
          </div>
          <div class="win" aria-hidden="true">
            <div class="strip" class:anim={animating && !reduce} style="transform:translateY({offset}px)" ontransitionend={done}>
              {#each items as r, i}<div class="ri" class:hit={landed && i === idx}><span>{byId[r.trackId].track.title}</span><em>{nameOf(byId[r.trackId].track.artistId)}</em></div>{/each}
            </div>
            <i class="mark"></i>
          </div>
        </div>
      </div>

      <div id="returning-spark" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={2} total={3} title="The first spark" /></div>
        <h3 class="tw-h" use:cinematicReveal>How does a song <em>become a favourite?</em></h3>
        <p class="tw-lead" use:cinematicReveal>{fmt(returning.firstSpark.total)} songs with at least eight listens, sorted by how they grew.</p>
        <div class="tw-card sp" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-row">{#each sparkOrder as [k, label]}<button class="tw-btn" aria-pressed={kind === k} onclick={() => (kind = k)}>{label} · {pct(ST[k].share, 0)}</button>{/each}</div>
          <p class="tw-note">{sparkOrder.find((s) => s[0] === kind)[2]}. {fmt(ST[kind].count)} songs.</p>
          <div class="ex">
            {#each examples as e}
              <div class="tw-card ec">
                <p class="tw-big sm">{e.title}</p><p class="tw-note">{nameOf(e.artistId)} · first heard {dateLabel(e.first)}</p>
                <svg viewBox="0 0 {Math.max(120, e.life.length * 10)} 50" preserveAspectRatio="none" class="tw-svg" style="height:56px">{#each e.life as l, i}<rect x={i * 10 + 1} width="8" y={46 - (l[1] / sparkMax(e)) * 42} height={Math.max(2, (l[1] / sparkMax(e)) * 42)} rx="1.5" fill={l[0] === e.peak ? '#FFD0A8' : '#FF945A'} />{/each}</svg>
                <p class="tw-note">{fmt(e.minutes)} min · {e.listens} listens · peak {monthLabel(e.peak)}</p>
              </div>
            {/each}
          </div>
          <p class="tw-note">{returning.firstSpark.definition}</p>
        </div>
      </div>

      <div id="returning-invisible" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={3} total={3} title="Invisible favourites" /></div>
        <h3 class="tw-h" use:cinematicReveal>Never on top. <em>Never gone.</em></h3>
        <p class="tw-lead" use:cinematicReveal>Songs that quietly appear month after month, year after year, without ever reaching a monthly top ten.</p>
        <div class="tw-card inv" use:cinematicReveal={{ y: 40 }}>
          <ol>{#each returning.invisibleFavourites.slice(0, 8) as s}<li><div><b>{s.title}</b><span>{nameOf(s.artistId)}</span></div><div class="dots" aria-hidden="true">{#each Array.from({ length: Math.min(40, s.months) }) as _, i}<i style="--i:{i}"></i>{/each}</div><em>{s.months} months · {s.from}–{s.to}</em></li>{/each}</ol>
          <p class="tw-note">{returning.invisibleDefinition}</p>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  .arcs { margin-top: 2.4rem; padding: 1rem; }
  .yt { font-size: 11px; fill: #B8A2C6 !important; }
  .arc path { stroke: var(--c); opacity: .45; transition: opacity .3s, stroke-width .3s; cursor: pointer; }
  .arc circle { fill: var(--c); transition: r .3s; }
  .arc.sel path:first-child { opacity: 1; stroke-width: 3.2; filter: drop-shadow(0 0 8px var(--c)); }
  .arc:hover path:first-child { opacity: .9; }
  .leg { display: flex; flex-wrap: wrap; gap: .4rem 1.2rem; margin-top: .6rem; font: 600 .74rem var(--font-body, 'DM Sans', sans-serif); } .leg i { display: inline-block; width: 18px; height: 3px; border-radius: 3px; margin-right: .4rem; vertical-align: middle; }
  .jr { margin-top: 1.4rem; }
  .ph { list-style: none; margin: .8rem 0 0; padding: 0; display: grid; grid-template-columns: repeat(4, 1fr); gap: .5rem; font: 600 .78rem var(--font-body, 'DM Sans', sans-serif); } .ph b { display: block; font: 700 .55rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: var(--a1); margin-bottom: .2rem; }
  .dl { display: grid; gap: .3rem; margin: .8rem 0; } .dl dt { font: 700 .58rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; text-transform: uppercase; color: var(--a1); margin-top: .5rem; } .dl dd { margin: 0; font: 400 1.1rem/1.3 var(--font-editorial, 'Instrument Serif', serif); color: #F1DFF0; }
  .reelwrap { margin-top: 1.4rem; display: grid; grid-template-columns: 1fr 1.2fr; gap: 2rem; align-items: center; } @media (max-width: 800px) { .reelwrap { grid-template-columns: 1fr; } }
  .reelwrap button { margin-top: 1rem; } .reelwrap button:disabled { opacity: .5; cursor: default; }
  .why { margin: 1rem 0 0; font: 400 1.3rem var(--font-editorial, 'Instrument Serif', serif); color: #FFD0A8; font-style: italic; }
  .win { position: relative; height: 192px; overflow: hidden; border-radius: 16px; background: rgba(0,0,0,.28); border: 1px solid rgba(255,255,255,.14); -webkit-mask: linear-gradient(transparent, #000 25%, #000 75%, transparent); mask: linear-gradient(transparent, #000 25%, #000 75%, transparent); }
  .strip { will-change: transform; } .strip.anim { transition: transform 3.2s cubic-bezier(.1,.75,.15,1); }
  .ri { height: 64px; padding: 0 1.2rem; display: grid; align-content: center; opacity: .5; transition: opacity .4s; } .ri.hit { opacity: 1; }
  .ri span { font: 700 1.05rem var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; color: #FFF3EE; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .ri em { font: normal 600 .72rem var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; }
  .mark { position: absolute; left: 0; right: 0; top: 64px; height: 64px; border-block: 1.5px solid rgba(255,185,142,.7); pointer-events: none; }
  .sp { margin-top: 2.2rem; display: grid; gap: .9rem; }
  .ex { display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 1rem; margin-top: .6rem; }
  .ec { padding: .9rem; display: grid; gap: .3rem; } .sm { font-size: 1.05rem; }
  .inv { margin-top: 2.2rem; } .inv ol { list-style: none; margin: 0 0 1rem; padding: 0; display: grid; gap: .9rem; }
  .inv li { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1.4fr) auto; gap: 1rem; align-items: center; padding-bottom: .8rem; border-bottom: 1px solid rgba(255,255,255,.08); } @media (max-width: 800px) { .inv li { grid-template-columns: 1fr; } }
  .inv b { display: block; font: 700 1rem var(--font-body, 'DM Sans', sans-serif); } .inv span { font: 400 .8rem var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; } .inv em { font: normal 600 .72rem var(--font-body, 'DM Sans', sans-serif); color: #FFD0A8; }
  .dots { display: flex; flex-wrap: wrap; gap: 3px; } .dots i { width: 7px; height: 7px; border-radius: 50%; background: var(--a2); opacity: .85; }
</style>
