<script>
  import Ti from '../../hardware/Ti.svelte';
  // WORLD 04 · The Eras I Never Named. Kapitel 1: Plattenspieler (Epochen als Rillenringe, nur die aktive Epoche leuchtet) · 2: Plattenregal (zwei Epochen/Jahre ziehen, Slope-Graph) · 3: Musical Déjà vu.
  import { onDestroy } from 'svelte';
  import { Tween } from 'svelte/motion';
  import { cubicOut } from 'svelte/easing';
  import { flip } from 'svelte/animate';
  import WorldEntrance from '../../shared/WorldEntrance.svelte';
  import SongPreview from '../../hardware/SongPreview.svelte';
  import dejaTracks from '../../../data/worlds/deja_tracks.json';
  import BeatScreen from '../../shared/BeatScreen.svelte';
  import ChapterMark from '../../shared/ChapterMark.svelte';
  import Cover from '../../portal/Cover.svelte';
  import { cinematicReveal } from '../../../motion/cinematicReveal.js';
  import { eras, nameOf, imgOf, fmt, pct, monthLabel, dateLabel, colorOf, coverOf } from '../../shared/data.js';

  const months = eras.months, n = months.length;
  const idx = Object.fromEntries(months.map((m, i) => [m.month, i]));

  // ---------- Kapitel 1: die Platte spielt von außen (2018) nach innen (heute) ---------------------------------
  const RO = 470, RI = 160;
  const rAt = (i) => RO - ((RO - RI) * i) / n;
  const EC = Array(8).fill('#8FCBFF');
  const bands = eras.eras.map((e, k) => { const i0 = idx[e.from], i1 = idx[e.to] + 1; return { ...e, k, i0, i1, rOut: rAt(i0), rIn: rAt(i1), col: k % 2 ? '#26405f' : '#1b2f49', c: EC[k % EC.length] }; });
  const eraAtR = (r) => { const i = ((RO - r) / (RO - RI)) * n; return bands.find((b) => i >= b.i0 && i < b.i1) ?? bands[bands.length - 1]; };
  const needle = new Tween(rAt(bands[bands.length - 1].i0 + 2), { duration: 900, easing: cubicOut });
  const era = $derived(eraAtR(needle.current));
  const mIdx = $derived(Math.max(0, Math.min(n - 1, Math.floor(((RO - needle.current) / (RO - RI)) * n))));
  let playing = $state(false), raf = 0, svgEl, dragging = false;
  const fromEvent = (e) => { const b = svgEl.getBoundingClientRect(), s = 1000 / b.width; return Math.hypot((e.clientX - b.left) * s - 500, (e.clientY - b.top) * s - 500); };
  const place = (e, d = 140) => { const r = fromEvent(e); if (r > RO + 30 || r < RI - 40) return; const b = eraAtR(Math.max(RI + 1, Math.min(RO - 1, r))); needle.set((b.rOut + b.rIn) / 2, { duration: Math.max(d, 380) }); };
  const setMonth = (k) => { stop(); needle.set(rAt(Math.max(0, Math.min(n - 1, k)) + 0.5), { duration: 350 }); };
  const down = (e) => { stop(); dragging = true; svgEl.setPointerCapture(e.pointerId); place(e, 300); };
  const move = (e) => { if (dragging) place(e, 90); };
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
  const yearMarks = eras.years.map((y, i) => ({ y, lab: i % 2 === 0, r: rAt(idx[`${y}-01`] ?? months.findIndex((m) => m.month.startsWith(String(y)))) })).filter((m) => m.r > RI + 6);

  // ---------- Kapitel 2: Then and now – ein Jahr wählen, mit heute vergleichen -----------------------------------------
  const canon = {};
  function rangeTop(i0, i1) {
    const acc = {}; let tot = 0;
    for (const m of months.slice(i0, i1)) { tot += m.totalMinutes; for (const a of m.artistMinutes) { const id = (canon[nameOf(a.artistId)] ??= a.artistId); acc[id] = (acc[id] ?? 0) + a.minutes; } }
    return Object.fromEntries(Object.entries(acc).map(([id, mn]) => [id, tot ? mn / tot : 0]));
  }
  const nowYear = String(eras.years.at(-1));
  const thenYears = eras.years.filter((y) => String(y) !== nowYear);
  const yRange = (y) => { const i0 = months.findIndex((m) => m.month.startsWith(String(y))), i1 = months.length - [...months].reverse().findIndex((m) => m.month.startsWith(String(y))); return [i0, i1]; };
  let thenY = $state(thenYears.includes(2022) ? 2022 : thenYears.at(-3));
  const NOW = rangeTop(...yRange(nowYear));
  const movers = $derived.by(() => {
    const A = rangeTop(...yRange(thenY)), ids = [...new Set([...Object.keys(A), ...Object.keys(NOW)])];
    const rows = ids.map((id) => ({ id, a: A[id] ?? 0, b: NOW[id] ?? 0, d: (NOW[id] ?? 0) - (A[id] ?? 0) }));
    return { up: rows.filter((r) => r.d > 0).sort((p, q) => q.d - p.d).slice(0, 5), down: rows.filter((r) => r.d < 0).sort((p, q) => p.d - q.d).slice(0, 5) };
  });
  const yearShares = Object.fromEntries(thenYears.map((y) => [y, rangeTop(...yRange(y))]));
  const channels = (() => {
    const ids = new Set([...Object.keys(NOW), ...Object.values(yearShares).flatMap((o) => Object.keys(o))]);
    const top = [...ids].map((id) => ({ id, sc: Math.max(...thenYears.map((y) => Math.abs((yearShares[y][id] ?? 0) - (NOW[id] ?? 0)))) })).sort((p, q) => q.sc - p.sc).slice(0, 8).map((x) => x.id);
    return top.sort((p, q) => (NOW[q] ?? 0) - (NOW[p] ?? 0));
  })();
  const cmax = Math.max(...channels.flatMap((id) => [NOW[id] ?? 0, ...thenYears.map((y) => yearShares[y][id] ?? 0)]));
  const sp = (v) => (v < 0.0005 ? '0' : v < 0.095 ? (v * 100).toFixed(1) : Math.round(v * 100)) + '%';
  let mixT = $state(0);
  const top4 = (o) => Object.entries(o).sort((p, q) => q[1] - p[1]).slice(0, 4).map((e) => e[0]);
  const mixAll = $derived.by(() => { const A = yearShares[thenY]; return [...new Set([...Object.keys(A), ...Object.keys(NOW)])].map((id) => ({ id, a: A[id] ?? 0, b: NOW[id] ?? 0 })); });
  const mixRows = $derived([...mixAll].sort((p, q) => (q.a + (q.b - q.a) * mixT) - (p.a + (p.b - p.a) * mixT)).slice(0, 6));
  const mmax = $derived(Math.max(0.01, ...mixAll.map((x) => Math.max(x.a, x.b))));

  // ---------- Kapitel 3: Déjà vu ---------------------------------------------------------------------------------------
  const pairs = eras.dejaVu, pairOf = Object.fromEntries(pairs.map((p) => [p.dateA, p]));
  const dayList = pairs.map((p) => p.dateA).sort();
  const year = dayList[0].slice(0, 4);
  const mNames = [...new Set(dayList.map((d) => d.slice(0, 7)))];
  let chosen = $state(pairs[0].dateA), spinning = $state(false), shown = $state(pairs[0].dateB), tmr;
  const pr = $derived(pairOf[chosen]);
  const dj = $derived(dejaTracks[pr.dateA + '|' + pr.dateB]);
  const idByName = Object.fromEntries(Object.keys(eras.directory).map((id) => [nameOf(id), id]));
  const albumOf = $derived(dj ? coverOf(idByName[dj.artist] ?? pr.sharedArtistId, dj.title) : null);
  // Deck-Song: meistgehörter Song des Top-Artists genau in diesem Zeitraum (aus meiner History, nicht irgendein Hit des Artists)
  const dA = $derived(eras.dejaVuDays[pr.dateA]), dB = $derived(eras.dejaVuDays[pr.dateB]);
  const venn = $derived.by(() => {
    const a = dA.top.map((t) => t[0]), b = dBshow.top.map((t) => t[0]);
    const both = [...new Set([...a.filter((x) => b.includes(x)), ...(spinning ? [] : [pr.sharedArtistId])])];
    return { both, onlyA: a.filter((x) => !both.includes(x)), onlyB: b.filter((x) => !both.includes(x)) };
  });
  const hmax = (d) => Math.max(1, ...d.h);
  const ROWS5 = 10;
  const dBshow = $derived(spinning ? eras.dejaVuDays[shown] ?? dB : dB);
  function choose(d) {
    if (d === chosen && !spinning) return; chosen = d; spinning = true; clearInterval(tmr);
    const pool = Object.keys(eras.dejaVuDays); let k = 0;
    tmr = setInterval(() => { shown = pool[Math.floor(Math.random() * pool.length)]; if (++k > 16) { clearInterval(tmr); shown = pairOf[d].dateB; spinning = false; } }, 90);
  }
  onDestroy(() => clearInterval(tmr));
  const surprise = () => choose(pairs[Math.floor(Math.random() * Math.min(40, pairs.length))].dateA);
  const sims = pairs.map((p) => p.cosineSimilarity), smin = Math.min(...sims), smax = Math.max(...sims);
  const tOf = (v) => (smax > smin ? (v - smin) / (smax - smin) : 1);
  const echoYears = [...new Set(pairs.map((p) => p.dateB.slice(0, 4)))].sort();
  const echoN = Object.fromEntries(echoYears.map((y) => [y, pairs.filter((p) => p.dateB.startsWith(y)).length]));
  const maxN = Math.max(...Object.values(echoN));
  let yr = $state(null);
  const inYr = (d) => !yr || pairOf[d].dateB.startsWith(yr);
  function chooseYear(y) {
    yr = yr === y ? null : y; if (!yr) return;
    const best = pairs.filter((p) => p.dateB.startsWith(y)).sort((a, b) => b.cosineSimilarity - a.cosineSimilarity)[0]; choose(best.dateA);
  }
  const recent = Math.round(((echoN['2024'] + echoN['2025']) / pairs.length) * 100);
  const leaders = new Set(eras.eras.map((e) => e.top[0][0])).size;
  const gauge = (v) => { const a = Math.PI * (1 - v); return `M 20 100 A 80 80 0 0 1 ${100 + 80 * Math.cos(a)} ${100 - 80 * Math.sin(a)}`; };
</script>

<section id="eras" style="--wa:#8FCBFF" aria-label="World 04 · The eras I never named">
  <WorldEntrance kind="vinyl"
    eyebrow="WORLD FOUR · TIME LENS" numeral="04" title="The eras" em="I never named."
    lead="Where each phase began, who left, who stayed, and which days sound like each other."
    chips={[{ id: 'eras-stream', n: '01', label: 'The record of my years' }, { id: 'eras-lens', n: '02', label: 'Then and now' }, { id: 'eras-deja', n: '03', label: 'Musical déjà vu' }]}
    palette={{ a1: '#8FCBFF', a2: '#D6EEFF', a3: '#5E9BD6' }} />

  <BeatScreen shape="ribbon" ask="How many different artists have been my number one, month after month, since February 2018?" value={leaders} line="different names have been on top." em="So when did my taste shift?" guess="Maybe three or four." colors={['#8FCBFF', '#5E9BD6', '#2f5b8c']} bpm={8} />

  <div class="tw-sec flat" style="--a1:#8FCBFF;--a2:#5E9BD6;--a3:#3b6ea8">
    <div class="tw-glow" aria-hidden="true"></div>

    <!-- 01 PLATTE -->
    <div id="eras-stream" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={1} title="The record of my years" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Eight eras, <em>pressed into one record.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Each ring is an era: a stretch of months with a similar mix of artists. Press play and hear 2018 turn into today.</p>
      </div>
      <div class="era-split">
        <div class="rec" use:cinematicReveal={{ y: 40 }}>
          <svg bind:this={svgEl} viewBox="0 0 1000 1000" role="slider" tabindex="0" aria-label="Needle position in time" aria-valuetext="{monthLabel(months[mIdx].month)}, era {era.k + 1}"
            onpointerdown={down} onpointermove={move} onpointerup={up} onpointercancel={up} onkeydown={(e) => { if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); setMonth(mIdx + 1); } if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); setMonth(mIdx - 1); } }}>
            <defs>
              <radialGradient id="gv" cx="500" cy="500" r="7" gradientUnits="userSpaceOnUse" spreadMethod="repeat"><stop offset="0" stop-color="#000" stop-opacity="0" /><stop offset=".55" stop-color="#000" stop-opacity=".42" /><stop offset="1" stop-color="#000" stop-opacity="0" /></radialGradient>
              <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".0" /><stop offset=".5" stop-color="#fff" stop-opacity=".2" /><stop offset="1" stop-color="#fff" stop-opacity="0" /></linearGradient>
              <radialGradient id="lg" cx=".38" cy=".3"><stop offset="0" stop-color="#D6EEFF" /><stop offset="1" stop-color="#8FCBFF" /></radialGradient>
              <linearGradient id="plinth" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22344f" /><stop offset="1" stop-color="#0f1726" /></linearGradient>
              <radialGradient id="gv2" cx="500" cy="500" r="3.2" gradientUnits="userSpaceOnUse" spreadMethod="repeat"><stop offset="0" stop-color="#fff" stop-opacity=".07" /><stop offset="1" stop-color="#fff" stop-opacity="0" /></radialGradient>
              <filter id="dsh"><feDropShadow dx="0" dy="10" stdDeviation="8" flood-opacity=".6" /></filter>
            </defs>
            <!-- Plattenteller: Zarge, Metallring, schwarzes Vinyl -->
            <rect x="4" y="4" width="992" height="992" rx="64" fill="url(#plinth)" stroke="rgba(255,255,255,.16)" stroke-width="2" />
            <circle cx="70" cy="70" r="9" fill="#1b1230" stroke="#6d5c93" /><circle cx="930" cy="930" r="9" fill="#1b1230" stroke="#6d5c93" /><circle cx="70" cy="930" r="9" fill="#1b1230" stroke="#6d5c93" />
            <circle cx="500" cy="500" r={RO + 14} fill="#1f3047" stroke="#7f9bbd" stroke-opacity=".6" stroke-width="2" />
            <circle cx="500" cy="500" r={RO + 5} fill="#050309" />
            <g class="spinlayer" class:spin={playing}>
              {#each bands as b}
                <circle class="ring" class:on={b.k === era.k} style="--g:{b.c}" cx="500" cy="500" r={(b.rOut + b.rIn) / 2} fill="none" stroke={b.k === era.k ? b.c : b.col} stroke-opacity={b.k === era.k ? .78 : .5} stroke-width={Math.max(2, b.rOut - b.rIn - 3)} />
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
                <line x1={m.lab ? 470 : 482} x2="500" y1={500 - m.r} y2={500 - m.r} stroke="rgba(255,255,255,.85)" stroke-width={m.lab ? 3 : 2} />
                {#if m.lab}<text x="462" y={500 - m.r + 9} text-anchor="end" class="ym">{m.y}</text>{/if}
              {/each}
            </g>
            <circle cx="500" cy="500" r={RI - 14} fill="#1a1230" />
            <circle cx="500" cy="500" r={RI - 40} fill={era.c} style="transition: fill .6s" />
            {#if imgOf(era.top[0][0])}<clipPath id="lcl"><circle cx="500" cy="500" r={RI - 40} /></clipPath><image href={imgOf(era.top[0][0])} x={500 - (RI - 40)} y={500 - (RI - 40)} width={(RI - 40) * 2} height={(RI - 40) * 2} clip-path="url(#lcl)" preserveAspectRatio="xMidYMid slice" opacity=".55" style="pointer-events:none" />{/if}
            <text x="500" y="486" text-anchor="middle" class="lb1">ERA {String(era.k + 1).padStart(2, '0')}</text>
            <text x="500" y="526" text-anchor="middle" class="lb2">{era.from.slice(0, 4)}–{era.to.slice(2, 4)}</text>
            <g filter="url(#dsh)" style="pointer-events:none">
              <line x1="905" y1="95" x2={arm.x} y2={arm.y} stroke="#e8dff0" stroke-width="11" stroke-linecap="round" />
              <circle cx="905" cy="95" r="44" fill="#2a2142" stroke="#8c7fae" stroke-width="3" /><circle cx="905" cy="95" r="14" fill="#e8dff0" />
              <circle cx={arm.x} cy={arm.y} r="56" fill="#8FCBFF" fill-opacity=".18" stroke="#fff" stroke-opacity=".7" stroke-width="4" /><circle cx={arm.x} cy={arm.y} r="36" fill="#fff" /><circle cx={arm.x} cy={arm.y} r="11" fill="#1b2f49" />
            </g>
          </svg>
          <div class="estrip" role="group" aria-label="Eras">{#each bands as b}<button class:on={b.k === era.k} onclick={() => goEra(b)} style="--g:{b.c}"><i></i><span>{b.from.slice(0, 4)}{#if bands.filter((x) => x.from.slice(0, 4) === b.from.slice(0, 4)).length > 1}<small>{bands[b.k - 1]?.from.slice(0, 4) === b.from.slice(0, 4) ? 'late' : 'early'}</small>{/if}</span></button>{/each}</div>
        </div>
        <div class="card2 tw-card" aria-live="polite" use:cinematicReveal={{ y: 40 }}>
          <div class="ctrl"><button class="tw-btn" onclick={play} aria-pressed={playing}><Ti kind={playing ? 'pause' : 'play'} size=".9em" /> {playing ? 'Pause' : 'Play the record'}</button><span class="now">{monthLabel(months[mIdx].month)}</span></div>
          <p class="tw-over" style="color:{era.c}">Era {String(era.k + 1).padStart(2, '0')} · {monthLabel(era.from)} – {monthLabel(era.to)}</p>
          <p class="cap2">Share of the {fmt(era.minutes)} minutes I listened in this era</p>
          <ol class="tr">
            {#each era.top.slice(0, 4) as t}
              <li><Cover src={imgOf(t[0])} label={nameOf(t[0])} round size="clamp(2.6rem, 4.4vh, 4rem)" /><span class="tn"><b>{nameOf(t[0])}</b><i style="--w:{(t[2] / era.top[0][2]) * 100}%"></i></span><em>{pct(t[2], 0)}</em></li>
            {/each}
          </ol>
          {#if era.rising.length}<p class="newline"><span class="tw-over">New at the top</span>{era.rising.map((id) => nameOf(id)).join('  ·  ')}</p>{:else}<p class="tw-note">The first era in the archive.</p>{/if}
        </div>
      </div>
      <div class="lkey" aria-label="How to read the record">
        <span class="lk"><span class="rg" aria-hidden="true"></span><span><b>Ring:</b> one era, a thicker ring is a longer era. Outside is 2018, the centre is today</span></span>
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#8FCBFF"></i><i style="height:1.2rem;background:#8FCBFF"></i></span><span><b>Bar and %:</b> how much of the era's listening time went to that artist</span></span>
      </div>
    </div>

    <!-- 02 REGAL -->
    <div id="eras-lens" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={2} title="Then and now" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Who got louder, <em>and who faded out?</em></h3>
        <p class="vch-sub" use:cinematicReveal>Deck A is an earlier year, deck B is {nowYear}. The fader mixes their listening: left is that year alone, right is {nowYear} alone, in between a blend of both.</p>
      </div>
      <div class="tn mixer" use:cinematicReveal={{ y: 40 }}>
        <div class="decks">
          <div class="deck a"><span class="tw-over">Deck A</span><div class="dyr"><button class="stp" aria-label="Earlier year" disabled={thenY === thenYears[0]} onclick={() => (thenY = thenYears[Math.max(0, thenYears.indexOf(thenY) - 1)])}>‹</button><b>{thenY}</b><button class="stp" aria-label="Later year" disabled={thenY === thenYears.at(-1)} onclick={() => (thenY = thenYears[Math.min(thenYears.length - 1, thenYears.indexOf(thenY) + 1)])}>›</button></div></div>
          <div class="xf"><input type="range" min="0" max="1" step="0.005" bind:value={mixT} aria-label="Crossfader from deck A to deck B" /><div class="xl"><span>A · {thenY}</span><span class="xm">{mixT < 0.02 ? `only ${thenY}` : mixT > 0.98 ? `only ${nowYear}` : `${Math.round((1 - mixT) * 100)}% ${thenY} · ${Math.round(mixT * 100)}% ${nowYear}`}</span><span>B · {nowYear}</span></div></div>
          <div class="deck b"><span class="tw-over">Deck B</span><div class="dyr"><b>{nowYear}</b></div></div>
        </div>
        <div class="mrows">
          {#each mixRows as m (m.id)}
            {@const v = m.a + (m.b - m.a) * mixT}
            <div class="mrow" animate:flip={{ duration: 350 }}><Cover src={imgOf(m.id)} label={nameOf(m.id)} round size="clamp(2.6rem, 4.8vh, 3.8rem)" /><b>{nameOf(m.id)}</b>
              <span class="mbar"><i style="width:{(v / mmax) * 100}%;background:color-mix(in srgb, #FFE3C2 {Math.round(mixT * 100)}%, #8FCBFF)"></i></span><em>{sp(v)}</em></div>
          {/each}
        </div>
      </div>
      <div class="lkey" aria-label="How to read the mix">
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#8FCBFF"></i><i style="height:1.2rem;background:#FFE3C2"></i></span><span><b>Bar and %:</b> the artist's share of my listening, blended by the fader. Shown are the six biggest at that mix</span></span>
      </div>
    </div>

  </div>

  <BeatScreen shape="ribbon" ask="For how many days in 2026 is the closest twin a day from 2024 or 2025?" value={recent} suffix=" %" line="of my 2026 days have their closest twin in the last two years." em="Here is how a twin looks." guess="Maybe half of them." colors={['#8FCBFF', '#5E9BD6', '#2f5b8c']} bpm={9} />

  <div class="tw-sec flat" style="--a1:#8FCBFF;--a2:#5E9BD6;--a3:#3b6ea8">
    <div class="tw-glow" aria-hidden="true"></div>
    <!-- 03 DEJA VU -->
    <div id="eras-deja" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={3} title="Musical déjà vu" center /></div>
        <h3 class="vch-h" use:cinematicReveal>A day in {year} that <em>sounds like another.</em></h3>
        <p class="vch-sub" use:cinematicReveal>For every day in 2026 I looked for the earlier day with the most similar mix of artists. Pick a day to meet its twin.</p>
      </div>
      <div class="vch-split dj-split">
        <div class="vch-side">
          <span class="tw-over">My days in 2026 · pick one</span>
          <div class="cal" role="group" aria-label="Days in {year} with enough listening">
            {#each mNames as mn}
              <div class="mc"><span>{monthLabel(mn, true)}</span>
                <div class="dd">{#each dayList.filter((d) => d.startsWith(mn)) as d}<button class="dot" class:dim={!inYr(d)} class:on={d === chosen} title={dateLabel(d)} aria-label={dateLabel(d)} onclick={() => choose(d)}></button>{/each}</div></div>
            {/each}
          </div>
          <div class="twy2" role="group" aria-label="Which year the twin days come from"><span class="tw-over">Which year the twin days are from</span>
        <div class="tb">{#each echoYears as y}<button class:on={yr === y} class:off={yr && yr !== y} onclick={() => chooseYear(y)} title="{echoN[y]} days in {year} sound most like a day in {y}"><b>{echoN[y]}</b><i style="height:{6 + (echoN[y] / maxN) * 50}px"></i><span>{y}</span></button>{/each}</div></div>
          <div class="tw-row"><button class="tw-btn" onclick={surprise}>Surprise me</button><button class="tw-btn" onclick={() => choose(pairs[0].dateA)}>Strongest twin</button></div>
        </div>
        <div class="venn" class:fog={spinning} aria-live="polite">
          <p class="vdates"><span class="da">{dateLabel(pr.dateA)}</span><i>and</i><span class="db">{dateLabel(spinning ? shown : pr.dateB)}</span></p>
          <p class="vsim">{#if spinning}looking for the twin…{:else}<b>{pct(pr.cosineSimilarity, 0)}</b> match between these two days{/if}</p>
          <p class="tw-over vb">Artists I played on both days</p>
          <div class="both big">{#each venn.both as id}<div class="va"><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(5.5rem, 12vh, 9rem)" /><b>{nameOf(id)}</b></div>{/each}</div>
          {#if !spinning && dj}<div class="lnk h"><Cover src={albumOf} label={dj.title} size="clamp(4.6rem, 8.4vh, 6.6rem)" /><div class="lt"><span class="tw-over">The song that connects them</span><b>{dj.title}</b><small>{dj.both ? `by ${dj.artist}` : `by ${dj.artist}, my most played of the two days`}</small></div><SongPreview title={dj.title} artist={dj.artist} label="Hear the song" tone="#8FCBFF" /></div>{/if}
        </div>
      </div>
      <div class="lkey one" aria-label="How to read the days">
        <span class="lk"><i class="td a" aria-hidden="true"></i><span><b>Blue dot:</b> a day in {year}</span></span>
        <span class="lk"><i class="td b" aria-hidden="true"></i><span><b>Sand dot:</b> the day I picked</span></span>
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#6f9fd0"></i><i style="height:1.2rem;background:#6f9fd0"></i></span><span><b>Number and bar:</b> how many of my 2026 days have their twin in that year. Click to grey out the rest</span></span>
      </div>
    </div>
  </div>
  <BeatScreen shape="ribbon" kicker="One record, eight eras" line="Eras end." em="Some songs don’t." next={{ to: 'returning', label: 'Enter world 05' }} colors={['#8FCBFF', '#5E9BD6', '#2f5b8c']} bpm={8} />
</section>

<style>
  .era-split { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); gap: clamp(1rem, 3vw, 4rem); align-items: center; flex: 1; min-height: 0; } @media (max-width: 1000px) { .era-split { grid-template-columns: 1fr; } }
  .rec { display: grid; place-items: center; height: max(26rem, calc(100svh - 33rem)); } .rec svg { height: 100%; max-width: 100%; aspect-ratio: 1; width: auto; display: block; cursor: grab; touch-action: none; filter: drop-shadow(0 30px 50px rgba(0,0,0,.6)); } .rec svg:focus-visible { outline: 3px solid #D6EEFF; outline-offset: 6px; border-radius: 50%; }
  .ring { transition: opacity .4s; opacity: .95; } .ring.on { filter: drop-shadow(0 0 18px var(--g)); }
  .spinlayer { transform-origin: 500px 500px; } .spinlayer.spin { animation: spin 5s linear infinite; }
  .ym { font: 700 30px var(--font-body, 'DM Sans', sans-serif); fill: #fff !important; paint-order: stroke; stroke: #050309; stroke-width: 6px; stroke-linejoin: round; } .lb1 { font: 800 30px var(--font-family, 'Syne', sans-serif); fill: #1a1030 !important; letter-spacing: .1em; } .lb2 { font: 700 26px var(--font-body, 'DM Sans', sans-serif); fill: #1a1030 !important; }
  .ctrl { display: flex; align-items: center; gap: 1.2rem; flex-wrap: wrap; } .now { font: 800 clamp(1.4rem, 2vw, 2.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #D6EEFF; }
  .card2 { display: grid; gap: clamp(.7rem, 1.6vh, 1.1rem); padding: clamp(1rem, 2vw, 2rem); align-content: start; }
  .tr { list-style: none; margin: 0; padding: 0; display: grid; gap: clamp(.5rem, 1.2vh, .9rem); } .tr li { display: grid; grid-template-columns: auto 1fr auto; gap: 1rem; align-items: center; } .tn { display: grid; gap: .4rem; } .tn b { font: 700 clamp(1.05rem, 1.4vw, 1.6rem) var(--font-body, 'DM Sans', sans-serif); } .tr .tn i { display: block; height: 6px; width: var(--w); border-radius: 6px; background: #8FCBFF; transition: width .6s; } .tr em { font: normal 800 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: #D6EEFF; }
  .up { margin: 0; } .tw-pick :global(.cov) { display: inline-block; vertical-align: middle; margin-right: .5rem; }
  /* ---------- Kapitel 2: Then and now ---------- */
  .tn { display: grid; gap: clamp(.8rem, 1.8vh, 1.3rem); } .tn-yrs { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; justify-content: center; } .tn-yrs .tw-over { margin-right: .5rem; }
  .fader { display: grid; gap: .5rem; justify-items: center; } .fd { width: min(46rem, 90%); } .fd input { width: 100%; height: 3rem; margin: 0; background: transparent; cursor: pointer; accent-color: #8FCBFF; appearance: none; } .fd input::-webkit-slider-runnable-track { height: 8px; border-radius: 8px; background: linear-gradient(90deg, #8FCBFF55, #FFE3C255); } .fd input::-webkit-slider-thumb { appearance: none; width: 2.6rem; height: 3.4rem; margin-top: -1.4rem; border-radius: 10px; background: #fff; box-shadow: 0 0 0 4px #8FCBFF, 0 6px 18px #0008; } .fd input::-moz-range-track { height: 8px; border-radius: 8px; background: #8FCBFF55; } .fd input::-moz-range-thumb { width: 2.6rem; height: 3.4rem; border-radius: 10px; background: #fff; border: 4px solid #8FCBFF; }
  .ft { display: flex; justify-content: space-between; padding: 0 .2rem; } .ft button { all: unset; cursor: pointer; font: 700 1rem var(--font-body, 'DM Sans', sans-serif); color: #9fb4cc; padding: .2rem .3rem; } .ft button.on { color: #fff; }
  .tn-track .tl, .tn-track .td { transition: left .6s cubic-bezier(.2,.7,.2,1), width .6s cubic-bezier(.2,.7,.2,1); }
  .chs { display: grid; grid-template-columns: repeat(8, minmax(0, 1fr)); gap: clamp(.6rem, 1.6vw, 2rem); padding: 1rem 1.5rem 1.2rem; border-radius: 22px; background: linear-gradient(180deg, rgba(255,255,255,.06), rgba(255,255,255,.02)); border: 1px solid rgba(255,255,255,.12); } .chn { display: grid; justify-items: center; gap: .55rem; } .chn .rd { font: 800 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: #D6EEFF; } .chn .nm { font: 700 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); text-align: center; color: #fff; }
  .trk { position: relative; width: 14px; height: clamp(11rem, 29vh, 19rem); border-radius: 8px; background: rgba(0,0,0,.45); box-shadow: inset 0 0 0 1px rgba(255,255,255,.14); } .trk i { position: absolute; display: block; } .trk .fill { left: 0; right: 0; bottom: 0; border-radius: 8px; background: linear-gradient(0deg, #5E9BD6, #8FCBFF); transition: height .7s cubic-bezier(.2,.7,.2,1); } .trk .cap { left: 50%; width: 3rem; height: 2rem; margin-left: -1.5rem; border-radius: 8px; background: #fff; box-shadow: 0 0 0 3px #8FCBFF, 0 6px 14px #0009; transition: bottom .7s cubic-bezier(.2,.7,.2,1); } .trk .cap::after { content: ''; position: absolute; left: 20%; right: 20%; top: 50%; height: 3px; background: #1b2f49; } .trk .gh { left: -1.2rem; right: -1.2rem; height: 4px; border-radius: 4px; background: #FFE3C2; box-shadow: 0 0 10px #FFE3C2aa; }
  .nt { display: inline-block; width: 1.6rem; height: 4px; border-radius: 4px; background: #FFE3C2; vertical-align: .25rem; }
  .twy { display: flex; gap: .6rem; align-items: end; margin-top: 1rem; } .twy button { all: unset; cursor: pointer; display: grid; justify-items: center; gap: .3rem; font: 700 .9rem var(--font-body, 'DM Sans', sans-serif); color: #cfd9e6; } .twy button i { display: block; width: 1.9rem; border-radius: 6px 6px 0 0; background: #8FCBFF88; } .twy button.on { color: #fff; } .twy button.on i { background: #FFE3C2; } .dot.dim { opacity: .18; }
  .tn-key { margin: 0; text-align: center; color: #cfd9e6; font: 500 1rem var(--font-body, 'DM Sans', sans-serif); } .tn-key span { margin: 0 .4rem; opacity: .6; }
  .lk .td { flex: none; } .tn .td, .lk .td { display: inline-block; width: .9rem; height: .9rem; border-radius: 50%; vertical-align: -.1rem; } .tn .td.a, .lk .td.a { background: #8FCBFF; } .tn .td.b, .lk .td.b { background: #FFE3C2; }
  .tn-cols { margin-top: clamp(.6rem, 2vh, 1.6rem); display: grid; grid-template-columns: 1fr 1fr; gap: clamp(1rem, 3vw, 3.5rem); } .tn-col { display: grid; gap: clamp(.7rem, 2vh, 1.4rem); align-content: start; } .tn-col .tw-over { margin: 0; }
  .tn-row { display: grid; grid-template-columns: auto minmax(7rem, 11rem) minmax(0, 1fr) 6.4rem; gap: 1rem; align-items: center; } .tn-row b { font: 700 clamp(1rem, 1.25vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); } .tn-row em { font: 700 1rem var(--font-body, 'DM Sans', sans-serif); font-style: normal; text-align: right; white-space: nowrap; color: #e6eef8; }
  .tn-track { position: relative; height: 1.4rem; } .tn-track::before { content: ''; position: absolute; left: 0; right: 0; top: 50%; height: 2px; background: rgba(255,255,255,.12); } .tn-track .tl { position: absolute; top: 50%; height: 4px; margin-top: -2px; background: linear-gradient(90deg, #8FCBFF, #FFE3C2); border-radius: 4px; } .tn-track .td { position: absolute; top: 50%; margin: -.5rem 0 0 -.5rem; width: 1rem; height: 1rem; transition: left .5s; } .tn-track .tl { transition: left .5s, width .5s; }
  /* ---------- Kapitel 3: Venn ---------- */
  .venn { display: grid; gap: clamp(.8rem, 2vh, 1.4rem); align-content: center; transition: opacity .3s; } .venn.fog { }
  .vsim { margin: 0; text-align: center; font: 500 1.2rem var(--font-body, 'DM Sans', sans-serif); color: #d9e4f2; } .vsim b { font: 800 clamp(2rem, 3.2vw, 3.6rem) var(--font-family, 'Syne', sans-serif); color: #fff; margin-right: .3rem; }
  .vcols { display: grid; grid-template-columns: 1fr 1.25fr 1fr; gap: clamp(.8rem, 1.6vw, 2rem); align-items: start; } .vcol { display: grid; gap: .8rem; justify-items: center; text-align: center; padding: 1rem .6rem; border-radius: 18px; } .vcol .tw-over { margin: 0; } .vcol.a .tw-over { color: #8FCBFF; } .vcol.b .tw-over { color: #FFE3C2; } .vcol.mid { background: rgba(214,238,255,.08); box-shadow: inset 0 0 0 1.5px rgba(214,238,255,.35); } .vcol.mid .tw-over { color: #fff; }
  .va { display: grid; gap: .4rem; justify-items: center; } .va b { font: 700 clamp(1rem, 1.2vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); }
  .vcol .lnk { display: grid; gap: .4rem; justify-items: center; margin-top: .4rem; } .vcol .lnk p { margin: 0; display: grid; gap: .15rem; } .vcol .lnk b { font: 700 1.05rem var(--font-body, 'DM Sans', sans-serif); } .vcol .lnk small { font-size: .9rem; color: #cfd9e6; }
  .dot { background: rgba(143,203,255,.72) !important; } .dot:hover { background: #D6EEFF !important; } .dot.on { background: #FFE3C2 !important; box-shadow: 0 0 14px #FFE3C2; outline: 2px solid #FFE3C2; outline-offset: 3px; transform: scale(1.2); }
  .dj-split { grid-template-columns: minmax(19rem, 28%) minmax(0, 1fr); min-height: 0; }
  .cal { display: grid; grid-template-columns: repeat(auto-fill, minmax(6.4rem, 1fr)); gap: .5rem .8rem; } .mc > span { font: 700 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; color: #CDB5D2; text-transform: uppercase; } .dd { display: flex; flex-wrap: wrap; gap: 5px; margin-top: .35rem; }
  .dot { width: clamp(1rem, 1.1vw, 1.3rem); aspect-ratio: 1; border-radius: 50%; border: 0; padding: 0; cursor: pointer; transition: transform .2s; } .dot:hover { transform: scale(1.4); } .dot:focus-visible { outline: 3px solid #fff; }
  .chip { all: unset; cursor: pointer; display: inline-flex; padding: .45rem .95rem; border-radius: 99px; border: 1px solid rgba(143,203,255,.5); color: #e6eef8; font: 700 1rem var(--font-body, 'DM Sans', sans-serif); background: rgba(255,255,255,.04); transition: background .25s, color .25s; } .chip:hover { background: rgba(143,203,255,.18); } .chip[aria-pressed='true'] { background: #8FCBFF; color: #0c1a2c; } .chip:focus-visible { outline: 2px solid #D6EEFF; outline-offset: 2px; }
  .nw { display: grid; gap: .4rem; } .lk .rg { width: 1.9rem; aspect-ratio: 1; border-radius: 50%; border: 5px solid #8FCBFF; box-shadow: 0 0 0 3px #1b2f49; } .lkey { margin-top: 1rem; }
  .twy2 { display: grid; gap: .6rem; justify-items: center; margin-bottom: .4rem; } .tb { display: flex; gap: clamp(.8rem, 2vw, 2rem); align-items: end; } .tb button { all: unset; cursor: pointer; display: grid; justify-items: center; gap: .25rem; color: #cfd9e6; transition: opacity .25s; } .tb b { font: 700 1.05rem var(--font-body, 'DM Sans', sans-serif); color: #fff; } .tb i { display: block; width: 3.2rem; border-radius: 6px 6px 0 0; background: #8FCBFF99; } .tb span { font: 700 1rem var(--font-body, 'DM Sans', sans-serif); } .tb button.on i { background: #FFE3C2; } .tb button.off { opacity: .45; } .tb button:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }
  .dj-split { grid-template-columns: minmax(24rem, 44%) minmax(0, 1fr); } .cal { grid-template-columns: repeat(4, minmax(0, 1fr)); gap: .8rem 1rem; } .dd { display: grid; grid-template-columns: repeat(7, 1fr); gap: 4px; } .dd .dot { width: auto; }
  .rec { grid-template-rows: minmax(0, 1fr) auto; row-gap: 1.2rem; place-items: center; } .rec svg { height: 100%; }
  .estrip { display: grid; grid-template-columns: repeat(8, 1fr); gap: .5rem; width: min(100%, 36rem); } .estrip button { all: unset; cursor: pointer; display: grid; gap: .45rem; justify-items: center; font: 700 1rem var(--font-body, 'DM Sans', sans-serif); color: #9fb4cc; } .estrip i { display: block; width: 100%; height: 8px; border-radius: 8px; background: rgba(143,203,255,.28); transition: background .3s; } .estrip button:hover i { background: rgba(143,203,255,.6); } .estrip button.on { color: #fff; } .estrip button.on i { background: #8FCBFF; box-shadow: 0 0 14px #8FCBFF; } .estrip button:focus-visible { outline: 2px solid #D6EEFF; outline-offset: 4px; }
  .card2 { gap: clamp(1rem, 2.4vh, 1.8rem); } .card2 .tr { gap: clamp(.9rem, 2vh, 1.4rem); } .newline { margin: 0; display: grid; gap: .4rem; font: 700 1.15rem var(--font-body, 'DM Sans', sans-serif); color: #fff; } .newline .tw-over { margin: 0; }
  .venn { transition: none; } .venn.fog { opacity: 1; } .venn.fog .va, .venn.fog .lnk, .venn.fog .vsim { opacity: .4; } .vcols { align-items: stretch; min-height: clamp(20rem, 40vh, 27rem); }
  .mixer { gap: clamp(1rem, 2.4vh, 1.8rem); } .decks { display: grid; grid-template-columns: 1fr minmax(18rem, 34rem) 1fr; gap: clamp(1rem, 3vw, 3rem); align-items: center; }
  .deck { display: grid; gap: .3rem; padding: 1rem 1.4rem; border-radius: 18px; background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.14); justify-items: center; } .deck.a .tw-over { color: #8FCBFF; } .deck.b .tw-over { color: #FFE3C2; } .deck .tw-over { margin: 0; } .dyr { display: flex; align-items: center; gap: 1rem; } .dyr b { font: 800 clamp(2rem, 3.4vw, 3.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .deck.a b { color: #8FCBFF; } .deck.b b { color: #FFE3C2; }
  .stp { all: unset; cursor: pointer; width: 2.6rem; height: 2.6rem; display: grid; place-items: center; border-radius: 50%; border: 1px solid rgba(143,203,255,.55); color: #fff; font: 700 1.6rem/1 var(--font-body, 'DM Sans', sans-serif); } .stp:hover:not(:disabled) { background: rgba(143,203,255,.2); } .stp:disabled { opacity: .3; cursor: default; } .stp:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  .xf { display: grid; gap: .3rem; } .xf input { width: 100%; height: 3.4rem; margin: 0; background: transparent; cursor: ew-resize; appearance: none; } .xf input::-webkit-slider-runnable-track { height: 10px; border-radius: 10px; background: linear-gradient(90deg, #8FCBFF, #FFE3C2); } .xf input::-webkit-slider-thumb { appearance: none; width: 2.2rem; height: 3.6rem; margin-top: -1.3rem; border-radius: 8px; background: #fff; box-shadow: 0 0 0 4px #1b2f49, 0 6px 16px #000a; } .xf input::-moz-range-track { height: 10px; border-radius: 10px; background: linear-gradient(90deg, #8FCBFF, #FFE3C2); } .xf input::-moz-range-thumb { width: 2.2rem; height: 3.6rem; border-radius: 8px; background: #fff; border: 0; } .xl { display: flex; justify-content: space-between; font: 700 1rem var(--font-body, 'DM Sans', sans-serif); color: #cfd9e6; }
  .mrows { display: grid; gap: clamp(.7rem, 1.8vh, 1.3rem); width: min(60rem, 100%); margin: 0 auto; } .mrow { display: grid; grid-template-columns: auto minmax(8rem, 13rem) minmax(0, 1fr) 4.6rem; gap: 1.2rem; align-items: center; } .mrow b { font: 700 clamp(1rem, 1.25vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); } .mbar { height: 14px; border-radius: 14px; background: rgba(255,255,255,.08); overflow: hidden; } .mbar i { display: block; height: 100%; border-radius: 14px; transition: width .12s linear; } .mrow em { font: normal 800 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: #fff; text-align: right; }
  .vch-side .twy2 { justify-items: start; margin: .2rem 0 .4rem; } .vch-side .tb { gap: .9rem; } .vch-side .tb i { width: 2.6rem; }
  .estrip small { display: block; font: 600 .85rem var(--font-body, 'DM Sans', sans-serif); color: #9fb4cc; margin-top: -.15rem; } .estrip button span { text-align: center; }
  .era-split { grid-template-columns: minmax(0, 1.25fr) minmax(0, .85fr); } .rec { height: max(30rem, calc(100svh - 22rem)); } .card2 { gap: clamp(.7rem, 1.6vh, 1.2rem); padding: clamp(1rem, 1.6vw, 1.6rem); } .card2 .tr { gap: clamp(.6rem, 1.3vh, 1rem); }
  .vcol.mid { background: none; box-shadow: none; padding-top: 1rem; } .vcol .both { display: flex; flex-wrap: wrap; justify-content: center; gap: .8rem 1.4rem; } .vcol .lnk { padding: 1rem 1.2rem; border-radius: 18px; background: rgba(214,238,255,.08); box-shadow: inset 0 0 0 1.5px rgba(214,238,255,.35); margin-top: 1rem; } .vcol .lnk .tw-over { margin: 0; color: #D6EEFF; }
  .venn .vdates { margin: 0; display: flex; justify-content: center; align-items: baseline; gap: .8rem; font: 800 clamp(1.1rem, 1.6vw, 1.7rem) var(--font-family, 'Syne', sans-serif); } .venn .vdates i { font: 500 1rem var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #9fb4cc; } .vdates .da { color: #8FCBFF; } .vdates .db { color: #FFE3C2; } .venn .vb { text-align: center; margin: .6rem 0 0; color: #D6EEFF; }
  .both.big { display: flex; flex-wrap: wrap; justify-content: center; gap: 1.2rem 2.4rem; } .both.big .va b { font-size: clamp(1.1rem, 1.4vw, 1.5rem); }
  .lnk.h { display: flex; align-items: center; gap: 1.4rem; justify-content: center; padding: 1rem 1.6rem; border-radius: 18px; background: rgba(214,238,255,.08); box-shadow: inset 0 0 0 1.5px rgba(214,238,255,.35); margin: .8rem auto 0; max-width: 100%; } .lnk.h .lt { display: grid; gap: .25rem; text-align: left; } .lnk.h .lt .tw-over { margin: 0; color: #D6EEFF; } .lnk.h .lt b { font: 700 1.3rem var(--font-body, 'DM Sans', sans-serif); } .lnk.h .lt small { font-size: 1rem; color: #cfd9e6; }
  .lkey .lk { white-space: nowrap; } .dj-split ~ .lkey { gap: .6rem 2rem; }
  .lkey.one { white-space: nowrap; gap: 1rem 2.4rem; } .lkey.one .lk span { white-space: nowrap; }
  .xl .xm { color: #fff; font-weight: 800; }
</style>
