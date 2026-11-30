<script>
  // WORLD 02 · The Gravity of Music (Szene 03). Kapitel: 1 Orbital Artist Race · 2 Reveal my Musical Neighbours · 3 Discovery vs. Comfort.
  import { onMount, onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { gravity, nameOf, imgOf, fmt, pct, monthLabel, selectedArtist, colorOf, coverage } from './data.js';

  // ---------- Kapitel 1: Orbital Artist Race ----------------------------------------------------------
  const months = gravity.orbitMonths;
  const ids = [...new Set(months.flatMap((m) => m.artists.map((a) => a.artistId)))];
  const maxMin = Math.max(...months.flatMap((m) => m.artists.map((a) => a.minutes)));
  const byMonth = months.map((m) => Object.fromEntries(m.artists.map((a) => [a.artistId, a])));
  const SP = 74;
  const pos = (rank) => { const k = rank - 1, ang = k * 2.399963 - 0.5, r = SP * Math.sqrt(k + 0.55); return [Math.cos(ang) * r, Math.sin(ang) * r * 0.82]; };
  const rad = (min) => 15 + 38 * Math.sqrt(min / maxMin);

  let mi = $state(months.length - 1);
  let playing = $state(false), timer = null;
  let picked = $state(null);
  const cur = $derived(byMonth[mi]);
  const prev = $derived(mi > 0 ? byMonth[mi - 1] : null);
  const info = $derived(picked && cur[picked] ? cur[picked] : null);
  const move = $derived(info && prev?.[picked] ? prev[picked].rank - info.rank : null);

  function play() {
    if (playing) { clearInterval(timer); playing = false; return; }
    playing = true; if (mi >= months.length - 1) mi = 0;
    timer = setInterval(() => { if (mi < months.length - 1) mi += 1; else { clearInterval(timer); playing = false; } }, 1500);
  }
  onDestroy(() => clearInterval(timer));
  const focusNeighbours = (id) => { selectedArtist.set(id); document.getElementById('gravity-neighbours')?.scrollIntoView({ behavior: 'smooth' }); };

  // ---------- Kapitel 2: Nachbarn ---------------------------------------------------------------------------
  const periods = gravity.periods;
  let period = $state('all');
  let sel = $state('raye');
  const table = $derived(gravity.neighbours[period] ?? {});
  const nodes = $derived(Object.entries(table).sort((a, b) => b[1].sessions - a[1].sessions).slice(0, 24).map(([id]) => id));
  const entry = $derived(table[sel] ?? null);
  const near = $derived(entry ? entry.near.map(([id, shared, score, lift]) => ({ id, shared, score, lift })) : []);
  const maxScore = $derived(Math.max(0.01, ...near.map((n) => n.score)));
  const nextList = $derived(period === 'all' ? gravity.nextArtist[sel] ?? [] : []);
  const outer = $derived(nodes.filter((id) => id !== sel && !near.some((n) => n.id === id)));
  const place = $derived.by(() => {
    const m = { [sel]: [0, 0, 1] };
    near.forEach((n, i) => { const a = (i / near.length) * Math.PI * 2 - Math.PI / 2 + 0.3, r = 120 + (1 - n.score / maxScore) * 70; m[n.id] = [Math.cos(a) * r, Math.sin(a) * r * 0.86, 2]; });
    outer.forEach((id, i) => { const a = (i / outer.length) * Math.PI * 2 + 0.1, r = 262; m[id] = [Math.cos(a) * r, Math.sin(a) * r * 0.86, 3]; });
    return m;
  });
  const visibleIds = $derived(Object.keys(place));
  const sessionsOf = (id) => table[id]?.sessions ?? 12;
  const pick = (id) => { if (table[id]) sel = id; };
  $effect(() => { if (!table[sel]) sel = nodes[0]; });
  let unsub;
  onMount(() => { unsub = selectedArtist.subscribe((id) => { if (id && gravity.neighbours.all[id]) { period = 'all'; sel = id; } }); });
  onDestroy(() => unsub?.());
  const chips = $derived(nodes.slice(0, 14));

  // ---------- Kapitel 3: Discovery vs. Comfort -----------------------------------------------------------------
  const dc = gravity.discoveryComfort;
  const DW = 1000, DH = 230, dcMax = 0.75;
  const dx = (i) => 40 + (i / (dc.length - 1)) * (DW - 60);
  const dy = (v) => DH - 28 - (Math.min(v, dcMax) / dcMax) * (DH - 56);
  const dcPath = dc.map((r, i) => `${i ? 'L' : 'M'}${dx(i).toFixed(1)} ${dy(r.newShare).toFixed(1)}`).join(' ');
  let hov = $state(null);
  const tick = dc.map((r, i) => ({ r, i })).filter(({ r }) => r.month.endsWith('-01'));
</script>

<section id="gravity" aria-label="World 02 · The gravity of music">
  <WorldEntrance
    eyebrow="WORLD TWO · ARTIST GRAVITY" numeral="02" title="The gravity" em="of music."
    lead="Which artists keep finding their way into the same listening universe?"
    chips={[{ id: 'gravity-race', n: '01', label: 'Orbital artist race' }, { id: 'gravity-neighbours', n: '02', label: 'Musical neighbours' }, { id: 'gravity-discovery', n: '03', label: 'Discovery vs. comfort' }]}
    palette={{ a1: '#C39BFF', a2: '#F660B9', a3: '#FF945A' }} />

  <div class="tw-sec" style="--a1:#C39BFF;--a2:#F660B9;--a3:#FF945A">
    <div class="tw-glow"></div>
    <div class="tw-wrap">
      <!-- 01 ORBITAL RACE -->
      <div id="gravity-race">
        <div use:cinematicReveal><ChapterMark n={1} total={3} title="Orbital artist race" /></div>
        <h3 class="tw-h" use:cinematicReveal>Who pulled <em>hardest</em>, month by month?</h3>
        <p class="tw-lead" use:cinematicReveal>Each planet is an artist. Its size is recorded minutes, its distance from the centre is rank. Press play or drag through {months[0].month.slice(0, 4)}.</p>

        <div class="tw-two race" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-card stage">
            <svg class="tw-svg" viewBox="-380 -300 760 600" role="img" aria-label="Top twelve artists of {monthLabel(months[mi].month)} as planets by recorded minutes">
              <defs>
                {#each ids as id}<clipPath id="cp-{id}" clipPathUnits="objectBoundingBox"><circle cx=".5" cy=".5" r=".5" /></clipPath>{/each}
              </defs>
              {#each [1, 3, 6, 10] as rk}<ellipse rx={SP * Math.sqrt(rk - 0.45)} ry={SP * Math.sqrt(rk - 0.45) * 0.82} fill="none" stroke="rgba(195,155,255,.14)" stroke-dasharray="2 7" />{/each}
              {#each ids as id (id)}
                {@const a = cur[id]}
                {@const p = a ? pos(a.rank) : [0, 0]}
                {@const r = a ? rad(a.minutes) : 4}
                <g class="pl" class:gone={!a} class:sel={picked === id} style="transform:translate({p[0]}px,{p[1]}px)" role="button" tabindex={a ? 0 : -1} aria-label="{nameOf(id)}, rank {a?.rank}" onclick={() => (picked = picked === id ? null : id)} onkeydown={(e) => (e.key === 'Enter' || e.key === ' ') && (e.preventDefault(), (picked = picked === id ? null : id))}>
                  <circle class="halo" {r} style="r:{r + 7}px" fill={colorOf(id)} opacity=".16" />
                  <circle class="body" style="r:{r}px" fill={colorOf(id)} fill-opacity=".38" stroke={colorOf(id)} stroke-width="1.6" />
                  {#if imgOf(id)}<image href={imgOf(id)} x={-r} y={-r} width={r * 2} height={r * 2} clip-path="url(#cp-{id})" preserveAspectRatio="xMidYMid slice" />{:else}<text class="ini" text-anchor="middle" dy=".35em" style="font-size:{Math.max(10, r * 0.7)}px">{nameOf(id).slice(0, 2).toUpperCase()}</text>{/if}
                  <text class="lab" text-anchor="middle" y={r + 15}>{a ? (a.rank <= 8 || picked === id ? nameOf(id) : '') : ''}</text>
                  <text class="rk" text-anchor="middle" y={-r - 6}>{a ? a.rank : ''}</text>
                </g>
              {/each}
            </svg>
            <div class="ctrl">
              <button class="tw-btn" onclick={play} aria-pressed={playing}>{playing ? 'Pause' : 'Play the year'}</button>
              <div class="sl"><input class="tw-range" type="range" min="0" max={months.length - 1} bind:value={mi} aria-label="Month" />
                <div class="mt">{#each months as m, i}<button class:on={i === mi} onclick={() => (mi = i)}>{monthLabel(m.month.slice(0, 7), true)}</button>{/each}</div></div>
            </div>
          </div>
          <aside class="tw-card side">
            <p class="tw-over">{monthLabel(months[mi].month)}</p>
            {#if picked && info}
              <div class="who"><Cover src={imgOf(picked)} label={nameOf(picked)} round size="3.4rem" /><div><div class="tw-big">{nameOf(picked)}</div><p class="tw-note">Rank {info.rank} · {fmt(info.minutes)} min</p></div></div>
              <p class="mv">{#if move === null}First month in the top twelve{:else if move > 0}▲ up {move} since {monthLabel(months[mi - 1].month, true)}{:else if move < 0}▼ down {-move}{:else}Holding rank {info.rank}{/if}</p>
              {#if gravity.neighbours.all[picked]}<button class="tw-btn" onclick={() => focusNeighbours(picked)}>Reveal my musical neighbours ↗</button>{/if}
            {:else}
              <p class="tw-big">{nameOf(Object.values(cur).sort((a, b) => a.rank - b.rank)[0].artistId)}</p>
              <p class="tw-note">leads {monthLabel(months[mi].month)} with {fmt(Object.values(cur).sort((a, b) => a.rank - b.rank)[0].minutes)} minutes. Select a planet to see how it moved.</p>
              <ol class="top">{#each Object.values(cur).sort((a, b) => a.rank - b.rank).slice(0, 5) as a}<li><i style="background:{colorOf(a.artistId)}"></i>{nameOf(a.artistId)}<b>{fmt(a.minutes)}</b></li>{/each}</ol>
            {/if}
            <p class="tw-note small">Recorded minutes, music-only. {months[mi].month === months[months.length - 1].month ? `History ends ${coverage.to}; this month is incomplete.` : ''}</p>
          </aside>
        </div>
      </div>

      <!-- 02 NEIGHBOURS -->
      <div id="gravity-neighbours" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={2} total={3} title="Reveal my musical neighbours" /></div>
        <h3 class="tw-h" use:cinematicReveal>The artists that <em>travel together.</em></h3>
        <p class="tw-lead" use:cinematicReveal>Pick an artist. Its neighbours are the ones that show up in the <b>same listening session</b> more than their own popularity explains.</p>
        <div class="tw-row per" use:cinematicReveal>
          <span class="tw-over">Period</span>
          {#each periods as p}<button class="tw-btn" aria-pressed={period === p} onclick={() => (period = p)}>{p === 'all' ? 'All years' : p}</button>{/each}
        </div>
        <div class="tw-two nb" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-card stage">
            <svg class="tw-svg" viewBox="-380 -290 760 580" role="img" aria-label="Neighbours of {nameOf(sel)}">
              {#each near as n (n.id)}{@const q = place[n.id]}<line class="edge" x1="0" y1="0" x2={q?.[0] ?? 0} y2={q?.[1] ?? 0} stroke={colorOf(sel)} stroke-width={1 + Math.min(5, n.shared / 30)} />{/each}
              {#each visibleIds as id (id)}
                {@const q = place[id]}
                {@const r = 8 + 20 * Math.sqrt(sessionsOf(id) / Math.max(1, ...Object.values(table).map((t) => t.sessions)))}
                <g class="nd t{q[2]}" style="transform:translate({q[0]}px,{q[1]}px)" role="button" tabindex="0" aria-label={nameOf(id)} onclick={() => pick(id)} onkeydown={(e) => (e.key === 'Enter' || e.key === ' ') && (e.preventDefault(), pick(id))}>
                  <circle style="r:{id === sel ? 34 : r}px" fill={colorOf(id)} fill-opacity={q[2] === 3 ? 0.22 : 0.45} stroke={colorOf(id)} stroke-width={id === sel ? 3 : 1.4} />
                  <text text-anchor="middle" dy={id === sel ? 52 : r + 14} class="nl">{nameOf(id)}</text>
                </g>
              {/each}
            </svg>
            <div class="tw-row chp">{#each chips as id}<button class="tw-pick" class:on={id === sel} onclick={() => pick(id)}>{nameOf(id)}</button>{/each}</div>
          </div>
          <aside class="tw-card side">
            <p class="tw-over">Selected · {period === 'all' ? 'all years' : period}</p>
            <div class="who"><Cover src={imgOf(sel)} label={nameOf(sel)} round size="3.4rem" /><div><div class="tw-big">{nameOf(sel)}</div><p class="tw-note">in {entry?.sessions ?? 0} sessions</p></div></div>
            <ol class="nbl">{#each near as n}<li><button onclick={() => pick(n.id)}><span>{nameOf(n.id)}</span><em>{n.shared} sessions together · {n.lift}× expected</em><i style="--w:{(n.score / maxScore) * 100}%"></i></button></li>{/each}</ol>
            {#if nextList.length}<p class="tw-over">Most often played right after</p><p class="tw-note">{nextList.map(([id, c]) => `${nameOf(id)} (${c})`).join(' · ')}</p>{/if}
            <p class="tw-note small">Neighbours emerge from same-session listening, not from musical similarity. Strength = shared sessions / √(sessions of both).</p>
          </aside>
        </div>
      </div>

      <!-- 03 DISCOVERY vs COMFORT -->
      <div id="gravity-discovery" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={3} total={3} title="Discovery vs. comfort" /></div>
        <h3 class="tw-h" use:cinematicReveal>New voices, or <em>old friends?</em></h3>
        <p class="tw-lead" use:cinematicReveal>How much of each month went to artists that appear for the first time in my history?</p>
        <div class="tw-card dcw" use:cinematicReveal={{ y: 40 }}>
          <svg class="tw-svg" viewBox="0 0 {DW} {DH}" role="img" aria-label="Share of listening time spent on artists first observed in the same month">
            <rect x="40" y="10" width={dx(dc.findIndex((r) => r.month >= '2020-02')) - 40} height={DH - 38} fill="rgba(255,199,154,.07)" />
            <text x="48" y="28" class="cap">first observed ≠ first discovered — early years are inflated</text>
            {#each [0, 0.25, 0.5, 0.75] as g}<line x1="40" x2={DW - 20} y1={dy(g)} y2={dy(g)} stroke="rgba(255,255,255,.08)" /><text x="32" y={dy(g) + 4} text-anchor="end" class="cap">{g * 100}%</text>{/each}
            <path d={dcPath} fill="none" stroke="url(#dcg)" stroke-width="2.4" />
            <defs><linearGradient id="dcg" x1="0" x2="1"><stop offset="0" stop-color="#C39BFF" /><stop offset="1" stop-color="#F660B9" /></linearGradient></defs>
            {#each dc as r, i}<circle cx={dx(i)} cy={dy(r.newShare)} r={hov === i ? 6 : 2.6} fill="#FFD0A8" role="presentation" onmouseenter={() => (hov = i)} onmouseleave={() => (hov = null)} />{/each}
            {#each tick as t}<text x={dx(t.i)} y={DH - 6} text-anchor="middle" class="cap">{t.r.month.slice(0, 4)}</text>{/each}
          </svg>
          <p class="tw-note rd">{#if hov !== null}<b>{monthLabel(dc[hov].month)}</b> · {pct(dc[hov].newShare, 0)} of {fmt(dc[hov].totalMinutes)} minutes went to {dc[hov].newArtists} artists heard for the first time.{:else}Hover a point. Peaks are months of exploration; valleys are months with familiar artists.{/if}</p>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  .race, .nb { margin-top: 2.4rem; }
  .stage { padding: .8rem; }
  .pl { transition: transform 1.1s cubic-bezier(.22,.8,.22,1), opacity .7s; cursor: pointer; }
  .pl.gone { opacity: 0; pointer-events: none; }
  .pl .body, .pl .halo { transition: r 1.1s cubic-bezier(.22,.8,.22,1); }
  .pl.sel .body { stroke-width: 3.4; filter: drop-shadow(0 0 14px currentColor); }
  .pl:focus-visible .body { stroke: #fff; stroke-width: 3; }
  .ini { fill: rgba(255,244,250,.92) !important; font-weight: 700; pointer-events: none; }
  .lab { font-size: 11.5px; font-weight: 600; pointer-events: none; paint-order: stroke; stroke: #100B1E; stroke-width: 3px; }
  .rk { font-size: 9px; letter-spacing: .1em; fill: #CDB5D2 !important; pointer-events: none; }
  .ctrl { display: flex; gap: 1rem; align-items: center; padding: .4rem .6rem .2rem; }
  .sl { flex: 1; }
  .mt { display: flex; justify-content: space-between; }
  .mt button { background: none; border: 0; color: #B8A2C6; font: 600 .6rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; cursor: pointer; padding: .2rem; }
  .mt button.on { color: #FFD0A8; }
  .side { display: flex; flex-direction: column; gap: .8rem; }
  .who { display: flex; align-items: center; gap: .9rem; }
  .who .tw-big { font-size: 1.5rem; }
  .mv { margin: 0; font: 700 .85rem var(--font-body, 'DM Sans', sans-serif); color: #FFD0A8; }
  .top { margin: 0; padding: 0; list-style: none; display: grid; gap: .45rem; }
  .top li { display: flex; align-items: center; gap: .6rem; font: 600 .9rem var(--font-body, 'DM Sans', sans-serif); }
  .top i { width: 10px; height: 10px; border-radius: 50%; } .top b { margin-left: auto; font-weight: 600; color: #B8A2C6; }
  .small { font-size: .7rem; }
  .per { margin-top: 1.6rem; }
  .edge { opacity: .55; transition: all .8s; }
  .nd { transition: transform 1s cubic-bezier(.22,.8,.22,1); cursor: pointer; }
  .nd circle { transition: r .8s cubic-bezier(.22,.8,.22,1), fill-opacity .6s; }
  .nd.t3 .nl { opacity: .0; } .nd.t3:hover .nl, .nd.t3:focus-visible .nl { opacity: 1; }
  .nl { font-size: 11.5px; font-weight: 600; paint-order: stroke; stroke: #100B1E; stroke-width: 3px; transition: opacity .3s; }
  .nd:focus-visible circle { stroke: #fff; }
  .chp { padding: .4rem .6rem .5rem; }
  .nbl { margin: 0; padding: 0; list-style: none; display: grid; gap: .5rem; }
  .nbl button { position: relative; display: grid; gap: .1rem; width: 100%; text-align: left; background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.1); border-radius: 12px; padding: .5rem .7rem .7rem; color: inherit; cursor: pointer; overflow: hidden; }
  .nbl button:hover { border-color: var(--a1); }
  .nbl span { font: 700 .95rem var(--font-body, 'DM Sans', sans-serif); } .nbl em { font: normal 400 .72rem var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; }
  .nbl i { position: absolute; left: 0; bottom: 0; height: 3px; width: var(--w); background: linear-gradient(90deg, var(--a1), var(--a2)); }
  .dcw { margin-top: 2.2rem; padding: 1rem 1.2rem; }
  .cap { font-size: 11px; fill: #B8A2C6 !important; }
  .rd { margin: .6rem 0 0; min-height: 2.4em; } .rd b { color: #FFD0A8; font-weight: 700; }
</style>
