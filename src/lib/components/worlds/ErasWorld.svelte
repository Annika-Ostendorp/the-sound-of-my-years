<script>
  // WORLD 04 · The Eras I Never Named. Kapitel 1: Plattenspieler (Epochen als Rillenringe, nur die aktive Epoche leuchtet) · 2: Plattenregal (zwei Epochen/Jahre ziehen, Slope-Graph) · 3: Musical Déjà vu.
  import { onDestroy } from 'svelte';
  import { Tween } from 'svelte/motion';
  import { cubicOut } from 'svelte/easing';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { eras, nameOf, imgOf, fmt, pct, monthLabel, dateLabel, colorOf } from './data.js';
  import { flip } from 'svelte/animate';

  const months = eras.months, n = months.length;
  const idx = Object.fromEntries(months.map((m, i) => [m.month, i]));

  // ---------- Kapitel 1: die Platte spielt von außen (2018) nach innen (heute) ---------------------------------
  const RO = 470, RI = 160;
  const rAt = (i) => RO - ((RO - RI) * i) / n;
  const bands = eras.eras.map((e, k) => { const i0 = idx[e.from], i1 = idx[e.to] + 1; return { ...e, k, i0, i1, rOut: rAt(i0), rIn: rAt(i1), col: k % 2 ? '#3b2d63' : '#2b2049' }; });
  const eraAtR = (r) => { const i = ((RO - r) / (RO - RI)) * n; return bands.find((b) => i >= b.i0 && i < b.i1) ?? bands[bands.length - 1]; };
  const needle = new Tween(rAt(bands[bands.length - 1].i0 + 2), { duration: 900, easing: cubicOut });
  const era = $derived(eraAtR(needle.current));
  const mIdx = $derived(Math.max(0, Math.min(n - 1, Math.floor(((RO - needle.current) / (RO - RI)) * n))));
  let playing = $state(false), raf = 0, svgEl, dragging = false;
  const fromEvent = (e) => { const b = svgEl.getBoundingClientRect(), s = 1000 / b.width; return Math.hypot((e.clientX - b.left) * s - 500, (e.clientY - b.top) * s - 500); };
  const place = (e) => { const r = fromEvent(e); if (r > RO + 14 || r < RI - 30) return; needle.set(Math.max(RI + 4, Math.min(RO - 4, r)), { duration: dragging ? 0 : 700 }); };
  const down = (e) => { stop(); dragging = true; svgEl.setPointerCapture(e.pointerId); place(e); };
  const move = (e) => { if (dragging) place(e); };
  const up = () => (dragging = false);
  function stop() { playing = false; cancelAnimationFrame(raf); }
  function play() {
    if (playing) return stop();
    playing = true; const t0 = performance.now(), from = needle.current > RI + 40 ? RO - 4 : RO - 4, dur = 30000;
    needle.set(from, { duration: 0 });
    const tick = (t) => { const p = Math.min(1, (t - t0) / dur); needle.set(RO - 4 - p * (RO - RI - 8), { duration: 0 }); if (p < 1 && playing) raf = requestAnimationFrame(tick); else playing = false; };
    raf = requestAnimationFrame(tick);
  }
  const goEra = (b) => { stop(); needle.set((b.rOut + b.rIn) / 2, { duration: 900 }); };
  onDestroy(() => cancelAnimationFrame(raf));
  const arm = $derived({ x: 500, y: 500 - needle.current });
  const yearMarks = eras.years.map((y) => ({ y, r: rAt(idx[`${y}-01`] ?? months.findIndex((m) => m.month.startsWith(String(y)))) })).filter((m) => m.r > RI + 6);

  // ---------- Kapitel 2: Zwei Schallplatten aus dem Regal ziehen und vergleichen ------------------------------------
  // Regal = acht Epochen oder neun Jahre. Zwei Klicks wählen A und B, darunter vergleicht ein Slope-Graph die Top 7.
  let mode = $state('era');
  const shelf = $derived(mode === 'era'
    ? bands.map((b) => ({ key: 'e' + b.k, label: `${b.from.slice(0, 4)}–${b.to.slice(2, 4)}`, sub: `Era ${String(b.k + 1).padStart(2, '0')}`, i0: b.i0, i1: b.i1, cover: b.top[0][0] }))
    : eras.years.map((y) => { const ix = months.map((m, i) => (m.month.startsWith(String(y)) ? i : -1)).filter((i) => i >= 0); return { key: 'y' + y, label: String(y), sub: `${ix.length} months`, i0: ix[0], i1: ix[ix.length - 1] + 1, cover: null }; }));
  let picks = $state(['e' + Math.min(3, bands.length - 1), 'e' + (bands.length - 1)]);
  $effect(() => { mode; picks = mode === 'era' ? ['e' + Math.min(3, bands.length - 1), 'e' + (bands.length - 1)] : ['y' + eras.years[Math.max(0, eras.years.length - 4)], 'y' + eras.years.at(-1)]; });
  function rangeTop(i0, i1) {
    const acc = {}; let tot = 0;
    for (const m of months.slice(i0, i1)) { tot += m.totalMinutes; for (const a of m.artistMinutes) acc[a.artistId] = (acc[a.artistId] ?? 0) + a.minutes; }
    const sorted = Object.entries(acc).sort((a, b) => b[1] - a[1]);
    return { tot, top: sorted.slice(0, 7).map(([id, mn], r) => ({ id, mn, share: tot ? mn / tot : 0, rank: r + 1 })), from: months[i0].month, to: months[i1 - 1].month, rank: Object.fromEntries(sorted.map(([id], r) => [id, r + 1])) };
  }
  const sel2 = (k) => shelf.find((x) => x.key === k) ?? shelf[0];
  const A = $derived(rangeTop(sel2(picks[0]).i0, sel2(picks[0]).i1)), B = $derived(rangeTop(sel2(picks[1]).i0, sel2(picks[1]).i1));
  const clickShelf = (k) => { if (picks[0] === k || picks[1] === k) return; picks = [picks[1], k]; };
  const coverFor = (x) => x.cover ?? rangeTop(x.i0, x.i1).top[0].id;
  const yA = (r) => 6 + (r - 1) * 14.6, SLOPE = 560;
  const links = $derived(A.top.filter((t) => B.top.some((u) => u.id === t.id)).map((t) => ({ id: t.id, ra: t.rank, rb: B.top.find((u) => u.id === t.id).rank })));

  // ---------- Kapitel 3: Déjà vu ---------------------------------------------------------------------------------------
  const pairs = eras.dejaVu, pairOf = Object.fromEntries(pairs.map((p) => [p.dateA, p]));
  const dayList = pairs.map((p) => p.dateA).sort();
  const year = dayList[0].slice(0, 4);
  const mNames = [...new Set(dayList.map((d) => d.slice(0, 7)))];
  let chosen = $state(pairs[0].dateA), spinning = $state(false), shown = $state(pairs[0].dateB), tmr;
  const pr = $derived(pairOf[chosen]);
  const dA = $derived(eras.dejaVuDays[pr.dateA]), dB = $derived(eras.dejaVuDays[pr.dateB]);
  const hmax = (d) => Math.max(1, ...d.h);
  function choose(d) {
    if (d === chosen && !spinning) return; chosen = d; spinning = true; clearInterval(tmr);
    const pool = Object.keys(eras.dejaVuDays); let k = 0;
    tmr = setInterval(() => { shown = pool[Math.floor(Math.random() * pool.length)]; if (++k > 16) { clearInterval(tmr); shown = pairOf[d].dateB; spinning = false; } }, 90);
  }
  onDestroy(() => clearInterval(tmr));
  const surprise = () => choose(pairs[Math.floor(Math.random() * Math.min(40, pairs.length))].dateA);
  const gauge = (v) => { const a = Math.PI * (1 - v); return `M 20 100 A 80 80 0 0 1 ${100 + 80 * Math.cos(a)} ${100 - 80 * Math.sin(a)}`; };
</script>

<section id="eras" aria-label="World 04 · The eras I never named">
  <WorldEntrance kind="vinyl"
    eyebrow="WORLD FOUR · TIME LENS" numeral="04" title="The eras" em="I never named."
    lead="My years pressed onto one record: the needle starts in 2018 and travels inward."
    chips={[{ id: 'eras-stream', n: '01', label: 'The record of my years' }, { id: 'eras-lens', n: '02', label: 'Record shelf' }, { id: 'eras-deja', n: '03', label: 'Musical déjà vu' }]}
    palette={{ a1: '#F660B9', a2: '#C39BFF', a3: '#FF945A' }} />

  <div class="tw-sec flat" style="--a1:#F660B9;--a2:#C39BFF;--a3:#FF945A">
    <div class="tw-glow"></div>

    <!-- 01 PLATTE -->
    <div id="eras-stream" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={1} total={3} title="The record of my years" /></div>
          <h3 class="vch-h" use:cinematicReveal>Eight chapters <em>pressed into vinyl.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Did my taste change slowly, or in clear phases?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>The needle travels through time:</b> outside is 2018, the centre is today. The years sit along the scale.</span></li>
          <li><span>Each <b>ring</b> is one era, a stretch of months with a similar artist mix. The lit ring is where the needle is.</span></li>
          <li><span><b>Drag the needle</b> across the record, press <b>Play</b>, or pick an era below.</span></li>
        </ol>
      </div>
      <div class="era-split">
        <div class="rec" use:cinematicReveal={{ y: 40 }}>
          <svg bind:this={svgEl} viewBox="0 0 1000 1000" role="slider" tabindex="0" aria-label="Needle position in time" aria-valuetext="{monthLabel(months[mIdx].month)}, era {era.k + 1}"
            onpointerdown={down} onpointermove={move} onpointerup={up} onpointercancel={up} onkeydown={(e) => { if (e.key === 'ArrowRight' || e.key === 'ArrowDown') goEra(bands[Math.min(7, era.k + 1)]); if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') goEra(bands[Math.max(0, era.k - 1)]); }}>
            <defs>
              <radialGradient id="gv" cx="500" cy="500" r="7" gradientUnits="userSpaceOnUse" spreadMethod="repeat"><stop offset="0" stop-color="#000" stop-opacity="0" /><stop offset=".55" stop-color="#000" stop-opacity=".42" /><stop offset="1" stop-color="#000" stop-opacity="0" /></radialGradient>
              <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".0" /><stop offset=".5" stop-color="#fff" stop-opacity=".2" /><stop offset="1" stop-color="#fff" stop-opacity="0" /></linearGradient>
              <radialGradient id="lg" cx=".38" cy=".3"><stop offset="0" stop-color="#FF945A" /><stop offset="1" stop-color="#F660B9" /></radialGradient>
              <linearGradient id="plinth" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2d2349" /><stop offset="1" stop-color="#150f26" /></linearGradient>
              <radialGradient id="gv2" cx="500" cy="500" r="3.2" gradientUnits="userSpaceOnUse" spreadMethod="repeat"><stop offset="0" stop-color="#fff" stop-opacity=".07" /><stop offset="1" stop-color="#fff" stop-opacity="0" /></radialGradient>
              <filter id="dsh"><feDropShadow dx="0" dy="10" stdDeviation="8" flood-opacity=".6" /></filter>
            </defs>
            <!-- Plattenteller: Zarge, Metallring, schwarzes Vinyl -->
            <rect x="4" y="4" width="992" height="992" rx="64" fill="url(#plinth)" stroke="rgba(255,255,255,.16)" stroke-width="2" />
            <circle cx="70" cy="70" r="9" fill="#1b1230" stroke="#6d5c93" /><circle cx="930" cy="930" r="9" fill="#1b1230" stroke="#6d5c93" /><circle cx="70" cy="930" r="9" fill="#1b1230" stroke="#6d5c93" />
            <circle cx="500" cy="500" r={RO + 14} fill="#2a2142" stroke="#8c7fae" stroke-opacity=".6" stroke-width="2" />
            <circle cx="500" cy="500" r={RO + 5} fill="#050309" />
            <g class="spinlayer" class:spin={playing}>
              {#each bands as b}
                <circle class="ring" class:on={b.k === era.k} cx="500" cy="500" r={(b.rOut + b.rIn) / 2} fill="none" stroke={b.k === era.k ? '#F660B9' : b.col} stroke-opacity={b.k === era.k ? .78 : .5} stroke-width={Math.max(2, b.rOut - b.rIn - 3)} />
              {/each}
              <circle cx="500" cy="500" r={RO} fill="url(#gv)" style="pointer-events:none" />
              <circle cx="500" cy="500" r={RO} fill="url(#gv2)" style="pointer-events:none" />
              {#each bands as b}
                <circle cx="500" cy="500" r={b.rOut} fill="none" stroke="#000" stroke-width="5" style="pointer-events:none" />
                <circle cx="500" cy="500" r={b.rOut - 3.5} fill="none" stroke="rgba(255,255,255,.3)" stroke-width="1.2" style="pointer-events:none" />
              {/each}
            </g>
            <path d="M500 500 L{500 + RO * 0.87} {500 - RO * 0.5} A{RO} {RO} 0 0 0 {500 + RO * 0.5} {500 - RO * 0.87} Z" fill="url(#sheen)" style="pointer-events:none" />
            <path d="M500 500 L{500 - RO * 0.87} {500 + RO * 0.5} A{RO} {RO} 0 0 0 {500 - RO * 0.5} {500 + RO * 0.87} Z" fill="url(#sheen)" style="pointer-events:none" />
            <circle cx="500" cy="500" r={RO} fill="none" stroke="rgba(255,255,255,.28)" stroke-width="2" style="pointer-events:none" />
            <!-- Jahresskala links neben dem Nadelweg -->
            <g style="pointer-events:none">
              {#each yearMarks as m}
                <line x1="470" x2="500" y1={500 - m.r} y2={500 - m.r} stroke="rgba(255,255,255,.85)" stroke-width="2.5" />
                <text x="462" y={500 - m.r + 9} text-anchor="end" class="ym">{m.y}</text>
              {/each}
            </g>
            <circle cx="500" cy="500" r={RI - 14} fill="#1a1230" />
            <circle cx="500" cy="500" r={RI - 40} fill="url(#lg)" />
            <text x="500" y="486" text-anchor="middle" class="lb1">ERA {String(era.k + 1).padStart(2, '0')}</text>
            <text x="500" y="526" text-anchor="middle" class="lb2">{era.from.slice(0, 4)}–{era.to.slice(2, 4)}</text>
            <g filter="url(#dsh)" style="pointer-events:none">
              <line x1="905" y1="95" x2={arm.x} y2={arm.y} stroke="#e8dff0" stroke-width="9" stroke-linecap="round" />
              <circle cx="905" cy="95" r="44" fill="#2a2142" stroke="#8c7fae" stroke-width="3" /><circle cx="905" cy="95" r="14" fill="#e8dff0" />
              <circle cx={arm.x} cy={arm.y} r="13" fill="#fff" /><circle cx={arm.x} cy={arm.y} r="26" fill="none" stroke="#fff" stroke-opacity=".5" />
            </g>
          </svg>
        </div>
        <div class="card2 tw-card" aria-live="polite" use:cinematicReveal={{ y: 40 }}>
          <div class="ctrl"><button class="tw-btn" onclick={play} aria-pressed={playing}>{playing ? '❚❚ Pause' : '▶ Play the record'}</button><span class="now">{monthLabel(months[mIdx].month)}</span></div>
          <p class="tw-over">Era {String(era.k + 1).padStart(2, '0')} · {monthLabel(era.from)} – {monthLabel(era.to)} · {fmt(era.minutes)} min</p>
          <ol class="tr">
            {#each era.top.slice(0, 4) as t}
              <li><Cover src={imgOf(t[0])} label={nameOf(t[0])} round size="clamp(2.6rem, 4.4vh, 4rem)" /><span class="tn"><b>{nameOf(t[0])}</b><i style="--w:{(t[2] / era.top[0][2]) * 100}%"></i></span><em>{pct(t[2], 0)}</em></li>
            {/each}
          </ol>
          {#if era.rising.length}<p class="tw-over up">New at the top</p><div class="tw-row">{#each era.rising as id}<span class="tw-pick on"><Cover src={imgOf(id)} label={nameOf(id)} round size="1.8rem" />{nameOf(id)}</span>{/each}</div>{:else}<p class="tw-note">The first era in the archive.</p>{/if}
          <div class="tw-row eb">{#each bands as b}<button class="tw-pick" class:on={b.k === era.k} onclick={() => goEra(b)}>{String(b.k + 1).padStart(2, '0')} · {b.from.slice(0, 4)}</button>{/each}</div>
        </div>
      </div>
      <p class="tw-note foot">Method: monthly artist shares (Hellinger distance), 8 segments of at least 4 months.</p>
    </div>

    <!-- 02 REGAL -->
    <div id="eras-lens" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={2} total={3} title="The record shelf" /></div>
          <h3 class="vch-h" use:cinematicReveal>Pull two records, <em>compare them.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Who did I leave behind, and who moved in?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>Click a record</b> in the shelf. It becomes <b>A</b> (left) or <b>B</b> (right).</span></li>
          <li><span>A third click replaces the older pick. Switch the shelf between <b>eras</b> and <b>years</b>.</span></li>
          <li><span><b>The lines show the change:</b> who rose, who fell, who disappeared from the top seven.</span></li>
        </ol>
      </div>
      <div class="shelf" use:cinematicReveal>
        <div class="tw-row"><button class="tw-btn" aria-pressed={mode === 'era'} onclick={() => (mode = 'era')}>Eras</button><button class="tw-btn" aria-pressed={mode === 'year'} onclick={() => (mode = 'year')}>Years</button></div>
        <div class="slv">
          {#each shelf as x (x.key)}
            <button class="sleeve" class:a={picks[0] === x.key} class:b={picks[1] === x.key} onclick={() => clickShelf(x.key)} aria-pressed={picks.includes(x.key)} animate:flip={{ duration: 400 }}>
              <Cover src={imgOf(coverFor(x))} label={nameOf(coverFor(x))} size="clamp(3.4rem, 7vh, 6rem)" />
              <b>{x.label}</b><small>{x.sub}</small>
              {#if picks[0] === x.key}<span class="tag a">A</span>{:else if picks[1] === x.key}<span class="tag b">B</span>{/if}
            </button>
          {/each}
        </div>
      </div>
      <div class="heads"><p class="tw-over" style="color:#FF945A">A · {monthLabel(A.from)} – {monthLabel(A.to)}</p><p class="tw-over" style="color:#F660B9;text-align:right">B · {monthLabel(B.from)} – {monthLabel(B.to)}</p></div>
      <div class="slope">
        <svg viewBox="0 0 1000 {SLOPE}" preserveAspectRatio="none" aria-hidden="true">
          {#each A.top.filter((t) => !B.rank[t.id] || B.rank[t.id] > 7) as t (t.id)}<path d="M 270 {(yA(t.rank) / 100) * SLOPE} L 430 {(yA(t.rank) / 100) * SLOPE}" fill="none" stroke="#8f7fb8" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" stroke-opacity=".7" vector-effect="non-scaling-stroke" />{/each}
          {#each B.top.filter((t) => !A.rank[t.id] || A.rank[t.id] > 7) as t (t.id)}<path d="M 730 {(yA(t.rank) / 100) * SLOPE} L 570 {(yA(t.rank) / 100) * SLOPE}" fill="none" stroke="#F660B9" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" stroke-opacity=".7" vector-effect="non-scaling-stroke" />{/each}
          {#each links as l (l.id)}<path d="M 270 {(yA(l.ra) / 100) * SLOPE} C 480 {(yA(l.ra) / 100) * SLOPE}, 520 {(yA(l.rb) / 100) * SLOPE}, 730 {(yA(l.rb) / 100) * SLOPE}" fill="none" stroke={l.ra === l.rb ? '#8f7fb8' : l.rb < l.ra ? '#FF945A' : '#F660B9'} stroke-width={l.ra === l.rb ? 3 : 6} stroke-opacity=".85" vector-effect="non-scaling-stroke" />{/each}
        </svg>
        {#each A.top as t (t.id)}
          <div class="it l" style="top:{yA(t.rank)}%"><span class="rk">{t.rank}</span><Cover src={imgOf(t.id)} label={nameOf(t.id)} round size="clamp(2.6rem, 5vh, 4.6rem)" /><span class="in"><b>{nameOf(t.id)}</b><em>{pct(t.share, 0)}{#if B.rank[t.id]}&ensp;· #{B.rank[t.id]} in B{:else}&ensp;· gone in B{/if}</em></span></div>
        {/each}
        {#each B.top as t (t.id)}
          <div class="it r" style="top:{yA(t.rank)}%"><span class="in"><b>{nameOf(t.id)}</b><em>{pct(t.share, 0)}{#if A.rank[t.id]}&ensp;· #{A.rank[t.id]} in A{:else}&ensp;· new in B{/if}</em></span><Cover src={imgOf(t.id)} label={nameOf(t.id)} round size="clamp(2.6rem, 5vh, 4.6rem)" /><span class="rk">{t.rank}</span></div>
        {/each}
      </div>
    </div>

    <!-- 03 DEJA VU -->
    <div id="eras-deja" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={3} total={3} title="Musical déjà vu" /></div>
          <h3 class="vch-h" use:cinematicReveal>A day in {year} that <em>sounds like another.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Is there a day in my past that sounded like today?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>Pick a day</b> in {year}. The darker pink the dot, the stronger its twin.</span></li>
          <li><span>The second record spins back through the years and stops at the day with the <b>most similar mix of artists</b>.</span></li>
          <li><span>Each spoke is one hour of the day, longer means more listening.</span></li>
        </ol>
      </div>
      <div class="vch-split dj-split">
        <div class="vch-side">
          <div class="cal" role="group" aria-label="Days in {year} with enough listening">
            {#each mNames as mn}
              <div class="mc"><span>{monthLabel(mn, true)}</span>
                <div class="dd">{#each dayList.filter((d) => d.startsWith(mn)) as d}<button class="dot" class:on={d === chosen} style="--s:{pairOf[d].cosineSimilarity}" title="{dateLabel(d)} · {pct(pairOf[d].cosineSimilarity, 0)}" aria-label="{dateLabel(d)}, similarity {pct(pairOf[d].cosineSimilarity, 0)}" onclick={() => choose(d)}></button>{/each}</div></div>
            {/each}
          </div>
          <div class="tw-row"><button class="tw-btn" onclick={surprise}>Surprise me</button><button class="tw-btn" onclick={() => choose(pairs[0].dateA)}>Strongest twin</button></div>
          <p class="tw-note chk">{#if !spinning}Shared artists: {pr.sharedArtists}. Without {nameOf(pr.sharedArtistId)}, the strongest link, the match is still {pct(pr.withoutTop, 0)}{pr.withoutTop > 0.35 ? ': it does not hang on one artist.' : ': this twin leans on that one artist.'}{/if}</p>
        </div>
        <div class="duo">
          {#each [{ d: dA, date: pr.dateA, col: '#FF945A', lab: `A day in ${year}`, spin: false }, { d: dB, date: spinning ? shown : pr.dateB, col: '#F660B9', lab: 'The echo from the past', spin: spinning }] as r, i}
            <div class="disc" class:fog={r.spin}>
              <p class="tw-over" style="color:{r.col}">{r.lab}</p>
              <div class="vd">
                <svg viewBox="-100 -100 200 200" class:spin={r.spin}>
                  <circle r="96" fill="#0a0612" stroke="rgba(255,255,255,.14)" /><circle r="30" fill={r.col} fill-opacity=".8" />
                  {#each (r.spin ? dB : r.d).h as v, h}<line x1="0" y1="-38" x2="0" y2={-38 - (v / hmax(r.spin ? dB : r.d)) * 52} stroke={r.col} stroke-width="5" stroke-linecap="round" transform="rotate({h * 15})" />{/each}
                  <circle r="4" fill="#0a0612" />
                </svg>
              </div>
              <p class="tw-big">{dateLabel(r.date)}</p>
              <div class="tops">{#each r.d.top.slice(0, 4) as [id]}<span><Cover src={imgOf(id)} label={nameOf(id)} round size="2.4rem" />{nameOf(id)}</span>{/each}</div>
            </div>
            {#if i === 0}
            <div class="gauge" aria-live="polite">
            <svg viewBox="0 0 200 120"><path d="M 20 100 A 80 80 0 0 1 180 100" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="14" stroke-linecap="round" /><path d={gauge(spinning ? 0.02 : pr.cosineSimilarity)} fill="none" stroke="url(#gg)" stroke-width="14" stroke-linecap="round" style="transition:d 1s" /><defs><linearGradient id="gg"><stop offset="0" stop-color="#F660B9" /><stop offset="1" stop-color="#FF945A" /></linearGradient></defs></svg>
            <p class="sc">{#if spinning}turning back…{:else}<b>{pct(pr.cosineSimilarity, 0)}</b> alike{/if}</p>
          </div>
            {/if}
          {/each}
        </div>
      </div>
      <p class="tw-note foot">{eras.dejaVuMethod}</p>
    </div>
  </div>
</section>

<style>
  .era-split { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); gap: clamp(1rem, 3vw, 4rem); align-items: center; flex: 1; min-height: 0; } @media (max-width: 1000px) { .era-split { grid-template-columns: 1fr; } }
  .rec { display: grid; place-items: center; height: max(26rem, calc(100svh - 33rem)); } .rec svg { height: 100%; max-width: 100%; aspect-ratio: 1; width: auto; display: block; cursor: crosshair; touch-action: none; filter: drop-shadow(0 30px 50px rgba(0,0,0,.6)); } .rec svg:focus-visible { outline: 3px solid #FFC79A; outline-offset: 6px; border-radius: 50%; }
  .ring { transition: opacity .4s; opacity: .95; } .ring.on { filter: drop-shadow(0 0 18px #F660B9); }
  .spinlayer { transform-origin: 500px 500px; } .spinlayer.spin { animation: spin 5s linear infinite; }
  .ym { font: 700 30px var(--font-body, 'DM Sans', sans-serif); fill: #fff !important; paint-order: stroke; stroke: #050309; stroke-width: 6px; stroke-linejoin: round; } .lb1 { font: 800 30px var(--font-family, 'Syne', sans-serif); fill: #1a1030 !important; letter-spacing: .1em; } .lb2 { font: 700 26px var(--font-body, 'DM Sans', sans-serif); fill: #1a1030 !important; }
  .ctrl { display: flex; align-items: center; gap: 1.2rem; flex-wrap: wrap; } .now { font: 800 clamp(1.4rem, 2vw, 2.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #FFE0C8; }
  .card2 { display: grid; gap: clamp(.7rem, 1.6vh, 1.1rem); padding: clamp(1rem, 2vw, 2rem); align-content: start; }
  .tr { list-style: none; margin: 0; padding: 0; display: grid; gap: clamp(.5rem, 1.2vh, .9rem); } .tr li { display: grid; grid-template-columns: auto 1fr auto; gap: 1rem; align-items: center; } .tn { display: grid; gap: .4rem; } .tn b { font: 700 clamp(1.05rem, 1.4vw, 1.6rem) var(--font-body, 'DM Sans', sans-serif); } .tn i { display: block; height: 6px; width: var(--w); border-radius: 6px; background: linear-gradient(90deg, #F660B9, #FF945A); transition: width .6s; } .tr em { font: normal 800 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: #FFD0A8; }
  .up { margin: 0; } .tw-pick :global(.cov) { display: inline-block; vertical-align: middle; margin-right: .5rem; }
  .shelf { display: flex; align-items: center; gap: 1.2rem; flex-wrap: wrap; }
  .slv { display: flex; gap: clamp(.5rem, 1vw, 1.2rem); flex-wrap: wrap; flex: 1; }
  .sleeve { position: relative; display: grid; justify-items: center; gap: .15rem; padding: .5rem .6rem; border-radius: 12px; background: rgba(255,255,255,.05); border: 1.5px solid rgba(255,255,255,.14); color: #fff; cursor: pointer; font-family: var(--font-body, 'DM Sans', sans-serif); transition: transform .25s, border-color .25s, background .25s; }
  .sleeve:hover { transform: translateY(-4px); } .sleeve b { font-weight: 800; font-size: clamp(.9rem, 1.1vw, 1.3rem); } .sleeve small { font-size: clamp(.7rem, .8vw, .95rem); color: #CDB5D2; }
  .sleeve.a { border-color: #FF945A; background: rgba(255,148,90,.14); } .sleeve.b { border-color: #F660B9; background: rgba(246,96,185,.14); }
  .tag { position: absolute; top: -.6rem; right: -.4rem; width: 1.7rem; height: 1.7rem; border-radius: 50%; display: grid; place-items: center; font: 800 .9rem var(--font-family, 'Syne', sans-serif); color: #1a0f2c; } .tag.a { background: #FF945A; } .tag.b { background: #F660B9; }
  .heads { display: flex; justify-content: space-between; }
  .slope { position: relative; flex: 1; min-height: 22rem; } .slope svg { position: absolute; inset: 0; width: 100%; height: 100%; }
  .it { position: absolute; display: flex; align-items: center; gap: .8rem; transform: translateY(-50%); transition: top .8s cubic-bezier(.3,.8,.2,1); } .it.l { left: 0; } .it.r { right: 0; flex-direction: row; text-align: right; }
  .in { display: grid; } .in b { font: 700 clamp(1rem, 1.3vw, 1.5rem) var(--font-body, 'DM Sans', sans-serif); } .in em { font: normal 600 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #FFD0A8; } .rk { font: 800 1rem var(--font-family, 'Syne', sans-serif); color: #B8A2C6; width: 1.2rem; text-align: center; }
  .dj-split { grid-template-columns: minmax(19rem, 30%) minmax(0, 1fr); min-height: 0; }
  .cal { display: grid; grid-template-columns: repeat(auto-fill, minmax(6.4rem, 1fr)); gap: .5rem .8rem; }
  .mc > span { font: 700 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; color: #CDB5D2; text-transform: uppercase; }
  .dd { display: flex; flex-wrap: wrap; gap: 5px; margin-top: .35rem; }
  .dot { width: clamp(.8rem, .9vw, 1.1rem); aspect-ratio: 1; border-radius: 50%; border: 0; padding: 0; cursor: pointer; background: color-mix(in oklab, #F660B9 calc(var(--s) * 140%), #4a3a73); transition: transform .2s; }
  .dot:hover { transform: scale(1.4); } .dot.on { outline: 3px solid #FFD0A8; outline-offset: 3px; transform: scale(1.3); } .dot:focus-visible { outline: 3px solid #fff; }
  .duo { display: grid; grid-template-columns: 1fr minmax(9rem, .45fr) 1fr; gap: clamp(1rem, 2vw, 2.4rem); align-items: center; } @media (max-width: 900px) { .duo { grid-template-columns: 1fr; } }
  .disc { text-align: center; display: grid; gap: .5rem; justify-items: center; } .vd { width: min(100%, 31vh); filter: drop-shadow(0 20px 30px rgba(0,0,0,.5)); } .vd svg { width: 100%; display: block; } .vd svg.spin { animation: spin .5s linear infinite; } .disc.fog .tw-big { opacity: .55; }
  .tops { display: flex; flex-wrap: wrap; gap: .4rem 1rem; justify-content: center; } .tops span { display: inline-flex; align-items: center; gap: .5rem; font: 600 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); }
  .gauge { text-align: center; } .gauge svg { width: 100%; max-width: 10rem; } .sc { margin: 0; font: 400 clamp(1.2rem, 1.8vw, 2rem) var(--font-editorial, 'Instrument Serif', serif); color: #E6D0E4; } .sc b { font: 800 clamp(2rem, 3vw, 3.6rem) var(--font-family, 'Syne', sans-serif); color: #FFD0A8; letter-spacing: -.04em; }
  .chk { color: #E6D0E4; }
  @keyframes spin { to { transform: rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .spinlayer.spin, .vd svg.spin { animation: none; } }
</style>
