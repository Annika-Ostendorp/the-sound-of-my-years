<script>
  import ShapeGlow from '../hardware/ShapeGlow.svelte';
  import Ti from '../hardware/Ti.svelte';
  // WORLD 04 · The Eras I Never Named. Kapitel 1: Plattenspieler (Epochen als Rillenringe, nur die aktive Epoche leuchtet) · 2: Plattenregal (zwei Epochen/Jahre ziehen, Slope-Graph) · 3: Musical Déjà vu.
  import { onDestroy } from 'svelte';
  import { Tween } from 'svelte/motion';
  import { cubicOut } from 'svelte/easing';
  import WorldEntrance from './WorldEntrance.svelte';
  import SongPreview from '../hardware/SongPreview.svelte';
  import deckTracks from '../../data/worlds/deck_tracks.json';
  import dejaTracks from '../../data/worlds/deja_tracks.json';
  import BeatScreen from '../world01/BeatScreen.svelte';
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
  const EC = ['#F660B9', '#FF945A', '#C39BFF', '#7fc8ff', '#FFD0A8', '#9c89dc', '#e08ad0', '#b9a8ff'];
  const bands = eras.eras.map((e, k) => { const i0 = idx[e.from], i1 = idx[e.to] + 1; return { ...e, k, i0, i1, rOut: rAt(i0), rIn: rAt(i1), col: k % 2 ? '#3b2d63' : '#2b2049', c: EC[k % EC.length] }; });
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
  const yearMarks = eras.years.map((y, i) => ({ y, lab: i % 2 === 0, r: rAt(idx[`${y}-01`] ?? months.findIndex((m) => m.month.startsWith(String(y)))) })).filter((m) => m.r > RI + 6);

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
    const all = Object.fromEntries(Object.entries(acc).map(([id, mn]) => [id, tot ? mn / tot : 0]));
    return { all, tot, top: sorted.slice(0, 7).map(([id, mn], r) => ({ id, mn, share: tot ? mn / tot : 0, rank: r + 1 })), from: months[i0].month, to: months[i1 - 1].month, rank: Object.fromEntries(sorted.map(([id], r) => [id, r + 1])) };
  }
  const sel2 = (k) => shelf.find((x) => x.key === k) ?? shelf[0];
  const A = $derived(rangeTop(sel2(picks[0]).i0, sel2(picks[0]).i1)), B = $derived(rangeTop(sel2(picks[1]).i0, sel2(picks[1]).i1));
  const clickShelf = (k) => { if (picks[0] === k || picks[1] === k) return; picks = [picks[1], k]; };
  const coverFor = (x) => x.cover ?? rangeTop(x.i0, x.i1).top[0].id;
  const setPick = (d, k) => { picks = d ? [picks[0], k] : [k, picks[1]]; };
  const PADC = ['#F660B9', '#FF945A', '#C39BFF', '#7fc8ff', '#FFD0A8', '#9c89dc', '#e08ad0', '#b9a8ff', '#e8d36a'];
  let xf = $state(50), mixing = $state(false), mraf = 0;
  const xv = $derived(xf / 100);
  const mixRows = $derived.by(() => {
    const ids = [...new Set([...A.top.map((t) => t.id), ...B.top.map((t) => t.id)])];
    return ids.map((id) => { const a = A.all[id] ?? 0, b = B.all[id] ?? 0; return { id, a, b, v: (1 - xv) * a + xv * b }; }).sort((p, q) => q.v - p.v).slice(0, 8);
  });
  const mmax = $derived(Math.max(0.01, ...mixRows.map((x) => x.v)));
  function automix() {
    cancelAnimationFrame(mraf); mixing = true; const from = xf, to = xf < 50 ? 100 : 0, t0 = performance.now(), dur = 4200;
    const tick = (t) => { const p = Math.min(1, (t - t0) / dur), e = p < .5 ? 2 * p * p : 1 - (-2 * p + 2) ** 2 / 2; xf = from + (to - from) * e; if (p < 1) mraf = requestAnimationFrame(tick); else mixing = false; };
    mraf = requestAnimationFrame(tick);
  }
  onDestroy(() => cancelAnimationFrame(mraf));

  // ---------- Kapitel 3: Déjà vu ---------------------------------------------------------------------------------------
  const pairs = eras.dejaVu, pairOf = Object.fromEntries(pairs.map((p) => [p.dateA, p]));
  const dayList = pairs.map((p) => p.dateA).sort();
  const year = dayList[0].slice(0, 4);
  const mNames = [...new Set(dayList.map((d) => d.slice(0, 7)))];
  let chosen = $state(pairs[0].dateA), spinning = $state(false), shown = $state(pairs[0].dateB), tmr;
  const pr = $derived(pairOf[chosen]);
  const dj = $derived(dejaTracks[pr.dateA + '|' + pr.dateB]);
  // Deck-Song: meistgehörter Song des Top-Artists genau in diesem Zeitraum (aus meiner History, nicht irgendein Hit des Artists)
  const dt = (X) => deckTracks[`${X.from}|${X.to}|${X.top[0].id}`];
  const dA = $derived(eras.dejaVuDays[pr.dateA]), dB = $derived(eras.dejaVuDays[pr.dateB]);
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
  const echoYears = [...new Set(pairs.map((p) => p.dateB.slice(0, 4)))].sort();
  const echoN = Object.fromEntries(echoYears.map((y) => [y, pairs.filter((p) => p.dateB.startsWith(y)).length]));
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

<section id="eras" aria-label="World 04 · The eras I never named">
  <WorldEntrance kind="vinyl"
    eyebrow="WORLD FOUR · TIME LENS" numeral="04" title="The eras" em="I never named."
    lead="My years pressed onto one record: the needle starts in 2018 and travels inward."
    chips={[{ id: 'eras-stream', n: '01', label: 'The record of my years' }, { id: 'eras-lens', n: '02', label: 'Two decks' }, { id: 'eras-deja', n: '03', label: 'Musical déjà vu' }]}
    palette={{ a1: '#F660B9', a2: '#C39BFF', a3: '#FF945A' }} />

  <BeatScreen ask="How many different artists have been my number one, month after month, since February 2018?" value={leaders} line="different names have been on top." em="Did I ever really change?" guess="Maybe three or four." colors={['#7fc8ff', '#C39BFF', '#F660B9']} bpm={8} />

  <div class="tw-sec flat" style="--a1:#F660B9;--a2:#C39BFF;--a3:#FF945A">
    <ShapeGlow shape="ribbon" />

    <!-- 01 PLATTE -->
    <div id="eras-stream" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={1} total={3} title="The record of my years" /></div>
          <h3 class="vch-h" use:cinematicReveal>Eight chapters <em>pressed into vinyl.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Did my taste change slowly, or in clear phases?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span><b>The needle travels through time:</b> outside is 2018, the centre is today. The years sit along the scale.</span></li>
          <li><span>Each <b>ring</b> is one era, a stretch of months with a similar artist mix. The lit ring is where the needle is.</span></li>
          <li><span><b>Drag the needle</b> across the record, press <b>Play</b>, or pick an era below.</span></li>
        </ol></details>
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
              <line x1="905" y1="95" x2={arm.x} y2={arm.y} stroke="#e8dff0" stroke-width="9" stroke-linecap="round" />
              <circle cx="905" cy="95" r="44" fill="#2a2142" stroke="#8c7fae" stroke-width="3" /><circle cx="905" cy="95" r="14" fill="#e8dff0" />
              <circle cx={arm.x} cy={arm.y} r="13" fill="#fff" /><circle cx={arm.x} cy={arm.y} r="26" fill="none" stroke="#fff" stroke-opacity=".5" />
            </g>
          </svg>
        </div>
        <div class="card2 tw-card" aria-live="polite" use:cinematicReveal={{ y: 40 }}>
          <div class="ctrl"><button class="tw-btn" onclick={play} aria-pressed={playing}><Ti kind={playing ? 'pause' : 'play'} size=".9em" /> {playing ? 'Pause' : 'Play the record'}</button><span class="now">{monthLabel(months[mIdx].month)}</span></div>
          <p class="tw-over" style="color:{era.c}">Era {String(era.k + 1).padStart(2, '0')} · {monthLabel(era.from)} – {monthLabel(era.to)} · {fmt(era.minutes)} min</p>
          <ol class="tr">
            {#each era.top.slice(0, 4) as t}
              <li><Cover src={imgOf(t[0])} label={nameOf(t[0])} round size="clamp(2.6rem, 4.4vh, 4rem)" /><span class="tn"><b>{nameOf(t[0])}</b><i style="--w:{(t[2] / era.top[0][2]) * 100}%"></i></span><em>{pct(t[2], 0)}</em></li>
            {/each}
          </ol>
          {#if era.rising.length}<details class="dsc noted"><summary>New at the top</summary><p class="tw-over up">New at the top</p><div class="tw-row">{#each era.rising as id}<span class="tw-pick on"><Cover src={imgOf(id)} label={nameOf(id)} round size="1.8rem" />{nameOf(id)}</span>{/each}</div></details>{:else}<p class="tw-note">The first era in the archive.</p>{/if}
          <div class="tw-row eb">{#each bands as b}<button class="tw-pick" class:on={b.k === era.k} onclick={() => goEra(b)}>{String(b.k + 1).padStart(2, '0')} · {b.from.slice(0, 4)}</button>{/each}</div>
        </div>
      </div>
      <details class="dsc noted"><summary>Method &amp; notes</summary><p class="tw-note foot">Method: monthly artist shares (Hellinger distance), 8 segments of at least 4 months.</p></details>
    </div>

    <!-- 02 REGAL -->
    <div id="eras-lens" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={2} total={3} title="Two decks" /></div>
          <h3 class="vch-h" use:cinematicReveal>Two decks, <em>one crossfader.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Who did I leave behind, and who moved in?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span><b>Press a pad</b> on deck A or deck B to load an era or a year onto that deck.</span></li>
          <li><span>Switch the pads between <b>eras</b> and <b>years</b> in the mixer.</span></li>
          <li><span><b>Move the crossfader</b> (or press Mix): the artists blend from A to B and re-sort. The numbers show A → B.</span></li>
        </ol></details>
      </div>
      <div class="booth" use:cinematicReveal={{ y: 40 }}>
        {#each [0, 1] as d}
          {@const X = d ? B : A}
          <section class="dk" class:b={d === 1} style="--dc:{d ? '#F660B9' : '#FF945A'}" aria-label="Deck {d ? 'B' : 'A'}">
            <p class="tw-over dh"><b>DECK {d ? 'B' : 'A'}</b> · {monthLabel(X.from)} – {monthLabel(X.to)}</p>
            <div class="jog"><div class="plat5 spin"><span class="lb5"><Cover src={imgOf(X.top[0].id)} label={nameOf(X.top[0].id)} round size="100%" /></span></div><i class="ring5"></i><span class="tn5">{nameOf(X.top[0].id)}</span></div>
            {#if dt(X)}<div class="dp"><SongPreview title={dt(X).title} artist={dt(X).artist} label="Hear {dt(X).title}" tone={d ? '#F660B9' : '#FF945A'} /></div>{/if}
            <div class="pads" role="group" aria-label="Choose deck {d ? 'B' : 'A'}">
              {#each shelf as x, i (x.key)}
                <button class="pad" class:on={picks[d] === x.key} style="--pc:{PADC[i % PADC.length]}" onclick={() => setPick(d, x.key)} aria-pressed={picks[d] === x.key}><b>{x.label}</b><small>{x.sub}</small></button>
              {/each}
            </div>
          </section>
          {#if d === 0}
            <section class="mxr" aria-label="Mixer">
              <div class="mh"><span>MIXER</span><div class="tw-row"><button class="tw-btn" aria-pressed={mode === 'era'} onclick={() => (mode = 'era')}>Eras</button><button class="tw-btn" aria-pressed={mode === 'year'} onclick={() => (mode = 'year')}>Years</button></div></div>
              <ol class="mrows">
                {#each mixRows as m, i (m.id)}
                  <li animate:flip={{ duration: 450 }}><span class="mk">{i + 1}</span><Cover src={imgOf(m.id)} label={nameOf(m.id)} round size="clamp(2.4rem, 4.6vh, 4rem)" /><span class="mn"><b>{nameOf(m.id)}</b><i style="width:{(m.v / mmax) * 100}%;background:color-mix(in oklab, #F660B9 {xf}%, #FF945A)"></i></span><em>{pct(m.a, 0)}<s>→</s>{pct(m.b, 0)}</em></li>
                {/each}
              </ol>
              <div class="xfw">
                <div class="xfl"><span style="color:#FF945A">A</span><span>CROSSFADER</span><span style="color:#F660B9">B</span></div>
                <input class="xf" type="range" min="0" max="100" step="1" bind:value={xf} oninput={() => { cancelAnimationFrame(mraf); mixing = false; }} aria-label="Crossfader between deck A and deck B" aria-valuetext="{100 - Math.round(xf)} percent A, {Math.round(xf)} percent B" />
                <button class="tw-btn mixb" onclick={automix} disabled={mixing}>{#if mixing}mixing…{:else if xf < 50}<Ti kind="play" size=".9em" /> Mix A into B{:else}<span style="display:inline-block;transform:scaleX(-1)"><Ti kind="play" size=".9em" /></span> Mix B into A{/if}</button>
              </div>
            </section>
          {/if}
        {/each}
      </div>
    </div>

  </div>

  <BeatScreen ask="On how many days in 2026 did I sound like a day from 2024 or 2025?" value={recent} suffix=" %" line="echo 2024 or 2025." em="Which year do I sound like?" guess="Maybe half of them." colors={['#F660B9', '#FF945A', '#C39BFF']} bpm={9} />

  <div class="tw-sec flat" style="--a1:#F660B9;--a2:#C39BFF;--a3:#FF945A">
    <ShapeGlow shape="bands" />
    <!-- 03 DEJA VU -->
    <div id="eras-deja" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={3} total={3} title="Musical déjà vu" /></div>
          <h3 class="vch-h" use:cinematicReveal>A day in {year} that <em>sounds like another.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Is there a day in my past that sounded like today?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span><b>Pick a year chip</b> to see which of my {year} days echo it, or <b>pick a day</b> in {year}. The darker pink the dot, the stronger its twin.</span></li>
          <li><span>The lower spectrogram spins back through the years and stops at the day with the <b>most similar mix of artists</b>.</span></li>
          <li><span>Each <b>column</b> is one hour of the day, the taller it glows the more I listened. The <b>similarity line</b> between the two spectrograms shows how alike the two days are by artists.</span></li>
        </ol></details>
      </div>
      <div class="vch-split dj-split">
        <div class="vch-side">
          <div class="yrs" role="group" aria-label="Year the echo comes from"><span class="tw-over">The echo comes from</span>
            <div class="yc">{#each echoYears as y}<button class="chip" aria-pressed={yr === y} onclick={() => chooseYear(y)}>{y}<small>{echoN[y]}</small></button>{/each}</div>
          </div>
          <div class="cal" role="group" aria-label="Days in {year} with enough listening">
            {#each mNames as mn}
              <div class="mc"><span>{monthLabel(mn, true)}</span>
                <div class="dd">{#each dayList.filter((d) => d.startsWith(mn)) as d}<button class="dot" class:on={d === chosen} class:dim={!inYr(d)} style="--s:{pairOf[d].cosineSimilarity}" title="{dateLabel(d)} · {pct(pairOf[d].cosineSimilarity, 0)}" aria-label="{dateLabel(d)}, similarity {pct(pairOf[d].cosineSimilarity, 0)}" onclick={() => choose(d)}></button>{/each}</div></div>
            {/each}
          </div>
          <div class="tw-row"><button class="tw-btn" onclick={surprise}>Surprise me</button><button class="tw-btn" onclick={() => choose(pairs[0].dateA)}>Strongest twin</button></div>
          <details class="dsc noted"><summary>Check</summary><p class="tw-note chk">{#if !spinning}Shared artists: {pr.sharedArtists}. Without {nameOf(pr.sharedArtistId)}, the strongest link, the match is still {pct(pr.withoutTop, 0)}{pr.withoutTop > 0.35 ? ': it does not hang on one artist.' : ': this twin leans on that one artist.'}{/if}</p></details>
        </div>
        <div class="duo">
          {#each [{ d: dA, date: pr.dateA, col: '#FF945A', lab: `A day in ${year}`, spin: false }, { d: dBshow, date: spinning ? shown : pr.dateB, col: '#F660B9', lab: 'The echo from the past', spin: spinning }] as r, i}
            <div class="spec" class:fog={r.spin} style="--pc:{r.col}">
              <div class="sp-h"><p class="tw-over" style="color:{r.col}">{r.lab}</p><p class="tw-big">{dateLabel(r.date)}</p>
                <div class="tops">{#each r.d.top.slice(0, 3) as [id]}<span><Cover src={imgOf(id)} label={nameOf(id)} round size="2rem" />{nameOf(id)}</span>{/each}</div></div>
              <div class="sp-g">
                <div class="sg5" class:flick={r.spin} role="img" aria-label="Spectrogram of {dateLabel(r.date)}: minutes listened in each hour of the day">
                  {#each r.d.h as v, h}
                    {@const lit = Math.round((v / hmax(r.d)) * ROWS5)}
                    <div class="sc5" title="{String(h).padStart(2, '0')}:00 · {Math.round(v)} min">{#each Array(ROWS5) as _, k}<i class:on={k < lit} style="--k:{k / (ROWS5 - 1)}"></i>{/each}</div>
                  {/each}
                </div>
                <div class="hx" aria-hidden="true">{#each [0, 6, 12, 18, 23] as h}<span style="left:{(h + .5) / 24 * 100}%">{String(h).padStart(2, '0')}</span>{/each}</div>
              </div>
            </div>
            {#if i === 0}
              <div class="sim" aria-live="polite">
                <span class="pl">SIMILARITY</span>
                <div class="trk" role="img" aria-label="Similarity of the two days by artists: {spinning ? 'searching' : pct(pr.cosineSimilarity, 0)}">
                  <b style="width:{spinning ? 0 : pr.cosineSimilarity * 100}%"></b><i style="left:{spinning ? 0 : pr.cosineSimilarity * 100}%"></i>
                  <svg viewBox="0 0 100 8" preserveAspectRatio="none" aria-hidden="true">{#each Array(24) as _, h}<line x1={(h + .5) / 24 * 100} y1="0" x2={(h + .5) / 24 * 100} y2="8" />{/each}</svg>
                </div>
                <p class="sc">{#if spinning}turning back…{:else}<b>{pct(pr.cosineSimilarity, 0)}</b> alike{/if}</p>
                {#if !spinning && dj}<div class="lnk"><SongPreview title={dj.title} artist={dj.artist} label="Hear the link" tone="#C39BFF" /><p><b>{dj.title}</b> · {dj.artist}<small>{dj.both ? 'Played on both days.' : 'The shared artist\'s most played song on these days.'}</small></p></div>{/if}
              </div>
            {/if}
          {/each}
        </div>
      </div>
      <details class="dsc noted"><summary>Method &amp; notes</summary><p class="tw-note foot">{eras.dejaVuMethod}</p></details>
    </div>
  </div>
  <BeatScreen kicker="One record, eight eras" line="Eras end." em="Some songs don’t." next={{ to: 'returning', label: 'Enter world 05' }} colors={['#C39BFF', '#8b5bc9', '#F660B9']} bpm={8} />
</section>

<style>
  .era-split { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); gap: clamp(1rem, 3vw, 4rem); align-items: center; flex: 1; min-height: 0; } @media (max-width: 1000px) { .era-split { grid-template-columns: 1fr; } }
  .rec { display: grid; place-items: center; height: max(26rem, calc(100svh - 33rem)); } .rec svg { height: 100%; max-width: 100%; aspect-ratio: 1; width: auto; display: block; cursor: crosshair; touch-action: none; filter: drop-shadow(0 30px 50px rgba(0,0,0,.6)); } .rec svg:focus-visible { outline: 3px solid #FFC79A; outline-offset: 6px; border-radius: 50%; }
  .ring { transition: opacity .4s; opacity: .95; } .ring.on { filter: drop-shadow(0 0 18px var(--g)); }
  .spinlayer { transform-origin: 500px 500px; } .spinlayer.spin { animation: spin 5s linear infinite; }
  .ym { font: 700 30px var(--font-body, 'DM Sans', sans-serif); fill: #fff !important; paint-order: stroke; stroke: #050309; stroke-width: 6px; stroke-linejoin: round; } .lb1 { font: 800 30px var(--font-family, 'Syne', sans-serif); fill: #1a1030 !important; letter-spacing: .1em; } .lb2 { font: 700 26px var(--font-body, 'DM Sans', sans-serif); fill: #1a1030 !important; }
  .ctrl { display: flex; align-items: center; gap: 1.2rem; flex-wrap: wrap; } .now { font: 800 clamp(1.4rem, 2vw, 2.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #FFE0C8; }
  .card2 { display: grid; gap: clamp(.7rem, 1.6vh, 1.1rem); padding: clamp(1rem, 2vw, 2rem); align-content: start; }
  .tr { list-style: none; margin: 0; padding: 0; display: grid; gap: clamp(.5rem, 1.2vh, .9rem); } .tr li { display: grid; grid-template-columns: auto 1fr auto; gap: 1rem; align-items: center; } .tn { display: grid; gap: .4rem; } .tn b { font: 700 clamp(1.05rem, 1.4vw, 1.6rem) var(--font-body, 'DM Sans', sans-serif); } .tn i { display: block; height: 6px; width: var(--w); border-radius: 6px; background: linear-gradient(90deg, #F660B9, #FF945A); transition: width .6s; } .tr em { font: normal 800 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: #FFD0A8; }
  .up { margin: 0; } .tw-pick :global(.cov) { display: inline-block; vertical-align: middle; margin-right: .5rem; }
  /* ---------- Kapitel 2: DJ-Pult (Referenz: Pioneer DDJ-FLX4, Denon Prime) ---------- */
  .booth { flex: 1; min-height: 0; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr) minmax(0, 1fr); gap: clamp(.6rem, 1.2vw, 1.6rem); padding: clamp(.8rem, 1.4vw, 1.8rem); border-radius: 22px; background: linear-gradient(180deg, #1d1d22, #101013); border: 2px solid #2a2a31; box-shadow: 0 40px 70px -30px #000, inset 0 2px 0 rgba(255,255,255,.1), inset 0 0 0 5px #09090b; }
  .dk { display: grid; grid-template-rows: auto 1fr auto; gap: .7rem; min-width: 0; } .dh { margin: 0; color: var(--dc); } .dh b { color: #fff; }
  .jog { position: relative; display: grid; place-items: center; min-height: 0; }
  .plat5 { width: max(13rem, min(94%, calc(100svh - 47rem))); aspect-ratio: 1; border-radius: 50%; display: grid; place-items: center; background: conic-gradient(from 20deg, #2a2a30, #151518 20%, #2f2f36 40%, #141416 60%, #2c2c33 80%, #2a2a30); box-shadow: 0 0 0 .5rem #0b0b0d, 0 20px 30px -10px #000, inset 0 0 0 .4rem #1c1c20; } .plat5.spin { animation: spin 6s linear infinite; }
  .plat5::before { content: ''; position: absolute; inset: 7%; border-radius: 50%; background: repeating-radial-gradient(circle, #060608 0 3px, #17171b 3px 4px); }
  .lb5 { position: relative; width: 44%; aspect-ratio: 1; border-radius: 50%; box-shadow: 0 0 0 .35rem var(--dc), 0 0 28px color-mix(in oklab, var(--dc) 70%, transparent); overflow: hidden; display: block; }
  .ring5 { position: absolute; width: max(13rem, min(94%, calc(100svh - 47rem))); aspect-ratio: 1; border-radius: 50%; box-shadow: inset 0 0 0 .3rem color-mix(in oklab, var(--dc) 55%, transparent); pointer-events: none; opacity: .0; }
  .tn5 { position: absolute; bottom: 0; left: 50%; transform: translateX(-50%); padding: .2rem .9rem; border-radius: 999px; background: rgba(0,0,0,.75); font: 700 clamp(.8rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; white-space: nowrap; }
  .pads { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: .5rem; }
  .pad { all: unset; min-width: 0; box-sizing: border-box; cursor: pointer; display: grid; justify-items: center; align-content: center; gap: .1rem; padding: .7rem .2rem; border-radius: 8px; background: color-mix(in oklab, var(--pc) 16%, #17171b); box-shadow: inset 0 0 0 2px color-mix(in oklab, var(--pc) 40%, #000), 0 3px 0 #050506; color: #f4efe9; transition: background .2s, box-shadow .2s, transform .1s; } .pad b { font: 800 clamp(.85rem, 1.05vw, 1.25rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; } .pad small { font: 600 clamp(.62rem, .75vw, .9rem) var(--font-body, 'DM Sans', sans-serif); opacity: .75; }
  .pad:hover { transform: translateY(-1px); background: color-mix(in oklab, var(--pc) 30%, #17171b); } .pad.on { background: var(--pc); color: #1a0f2c; box-shadow: 0 0 22px color-mix(in oklab, var(--pc) 85%, transparent), inset 0 0 0 2px rgba(255,255,255,.5); transform: translateY(2px); } .pad:focus-visible { outline: 3px solid #fff; outline-offset: 2px; }
  .mxr { display: grid; grid-template-rows: auto 1fr auto; gap: .7rem; min-width: 0; padding: clamp(.7rem, 1.1vw, 1.3rem); border-radius: 14px; background: #0b0b0e; box-shadow: inset 0 0 0 1px #2d2d35; }
  .mh { display: flex; align-items: center; justify-content: space-between; } .mh > span { font: 800 clamp(.8rem, 1vw, 1.15rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .3em; color: #9d9da9; }
  .mrows { list-style: none; margin: 0; padding: 0; display: grid; gap: clamp(.3rem, .8vh, .6rem); align-content: start; min-height: 0; } .mrows li { display: grid; grid-template-columns: 1.4rem auto minmax(0, 1fr) auto; gap: .8rem; align-items: center; }
  .mk { font: 800 1rem var(--font-family, 'Syne', sans-serif); color: #6f6f7b; text-align: center; } .mn { display: grid; gap: .3rem; min-width: 0; } .mn b { font: 700 clamp(.95rem, 1.25vw, 1.45rem) var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .mn i { display: block; height: .55rem; border-radius: 3px; transition: width .15s; background-size: 100%; box-shadow: 0 0 10px rgba(255,255,255,.12); }
  .mrows em { font: normal 700 clamp(.8rem, 1vw, 1.15rem) 'Courier New', monospace; color: #cbd0ff; white-space: nowrap; } .mrows em s { text-decoration: none; padding: 0 .3rem; color: #6f6f7b; }
  .xfw { display: grid; gap: .5rem; justify-items: center; } .xfl { display: flex; width: 100%; justify-content: space-between; font: 800 clamp(.8rem, 1vw, 1.15rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .2em; color: #8f8f9b; }
  .xf { -webkit-appearance: none; appearance: none; width: 100%; height: 3.2rem; background: transparent; cursor: ew-resize; } .xf::-webkit-slider-runnable-track { height: .5rem; border-radius: 3px; background: linear-gradient(90deg, #FF945A, #F660B9); box-shadow: 0 0 0 2px #000; } .xf::-moz-range-track { height: .5rem; border-radius: 3px; background: linear-gradient(90deg, #FF945A, #F660B9); }
  .xf::-webkit-slider-thumb { -webkit-appearance: none; width: 3.2rem; height: 3rem; margin-top: -1.25rem; border-radius: 6px; background: linear-gradient(90deg, #111 0 38%, #fff 38% 46%, #111 46% 54%, #fff 54% 62%, #111 62%), #222; box-shadow: 0 6px 10px #000a, inset 0 0 0 2px #555; } .xf::-moz-range-thumb { width: 3.2rem; height: 3rem; border-radius: 6px; border: 2px solid #555; background: linear-gradient(90deg, #111 0 38%, #fff 38% 46%, #111 46% 54%, #fff 54% 62%, #111 62%), #222; } .xf:focus-visible { outline: 3px solid #fff; outline-offset: 4px; }
  .mixb:disabled { opacity: .6; }
  @media (max-width: 1000px) { .booth { grid-template-columns: 1fr; } .plat5 { max-height: 16rem; } }
  .dj-split { grid-template-columns: minmax(19rem, 30%) minmax(0, 1fr); min-height: 0; }
  .cal { display: grid; grid-template-columns: repeat(auto-fill, minmax(6.4rem, 1fr)); gap: .5rem .8rem; }
  .mc > span { font: 700 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; color: #CDB5D2; text-transform: uppercase; }
  .dd { display: flex; flex-wrap: wrap; gap: 5px; margin-top: .35rem; }
  .dot { width: clamp(.8rem, .9vw, 1.1rem); aspect-ratio: 1; border-radius: 50%; border: 0; padding: 0; cursor: pointer; background: color-mix(in oklab, #F660B9 calc(var(--s) * 140%), #4a3a73); transition: transform .2s; }
  .dot:hover { transform: scale(1.4); } .dot.on { outline: 3px solid #FFD0A8; outline-offset: 3px; transform: scale(1.3); } .dot:focus-visible { outline: 3px solid #fff; }
  .duo { display: grid; grid-template-rows: auto auto auto; gap: clamp(.6rem, 1.6vh, 1.4rem); align-content: center; min-width: 0; }
  .tops { display: flex; flex-wrap: wrap; gap: .4rem 1rem; justify-content: center; } .tops span { display: inline-flex; align-items: center; gap: .5rem; font: 600 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); }
  .chk { color: #E6D0E4; }
  .spec { display: grid; grid-template-columns: minmax(11rem, 24%) minmax(0, 1fr); gap: clamp(.8rem, 1.6vw, 2rem); align-items: center; padding: clamp(.7rem, 1.2vw, 1.4rem); border-radius: 16px; background: #0b0b10; box-shadow: inset 0 0 0 1px #2a2a33; } .spec.fog .tw-big { opacity: .55; } .sp-h { display: grid; gap: .35rem; justify-items: start; text-align: left; } .sp-h .tops { justify-content: flex-start; }
  .sg5 { display: grid; grid-template-columns: repeat(24, minmax(0, 1fr)); gap: clamp(2px, .25vw, 4px); height: clamp(5rem, 13vh, 11rem); } .sc5 { display: flex; flex-direction: column-reverse; gap: clamp(1px, .2vh, 3px); min-width: 0; } .sc5 i { flex: 1; border-radius: 2px; background: #17171d; } .sc5 i.on { background: color-mix(in oklab, var(--pc) calc(55% + var(--k) * 45%), #fff calc(var(--k) * 22%)); box-shadow: 0 0 8px color-mix(in oklab, var(--pc) 55%, transparent); }
  .sg5.flick .sc5 i.on { animation: fl5 .18s steps(2) infinite; } @keyframes fl5 { 50% { opacity: .4; } }
  .hx { position: relative; height: 1.1rem; margin-top: .25rem; } .hx span { position: absolute; transform: translateX(-50%); font: 700 .72rem 'Courier New', monospace; color: #8f8f9c; }
  .sim { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: clamp(.8rem, 1.6vw, 2rem); align-items: center; padding: 0 clamp(.7rem, 1.2vw, 1.4rem); }
    .trk { position: relative; height: .9rem; border-radius: 999px; background: linear-gradient(90deg, #4a3a8c, #C39BFF 38%, #F660B9 72%, #FFD0A8); box-shadow: inset 0 0 0 1px #0006; } .trk b { position: absolute; inset: 0 auto 0 0; border-radius: 999px; background: transparent; transition: width 1s cubic-bezier(.3,1.2,.4,1); } .trk i { position: absolute; top: 50%; width: 1.3rem; aspect-ratio: 1; border-radius: 50%; background: #fff; box-shadow: 0 0 0 3px #1a1426, 0 0 14px #fff8; transform: translate(-50%, -50%); transition: left 1s cubic-bezier(.3,1.2,.4,1); } .trk svg { position: absolute; left: 0; top: -.5rem; width: 100%; height: calc(100% + 1rem); overflow: visible; opacity: .35; pointer-events: none; } .trk line { stroke: #fff; stroke-width: 1; vector-effect: non-scaling-stroke; }
  #eras-deja .foot { max-width: none; margin: 0; }
  @media (max-height: 1000px) { .sg5 { height: 4.2rem; } .spec { padding: .5rem .8rem; } .spec { grid-template-columns: minmax(13rem, 30%) minmax(0, 1fr); } .sp-h { gap: .15rem; } .sp-h .tw-big { font-size: 1.3rem; margin: 0; } .sp-h .tops { gap: .15rem .7rem; } .sp-h .tops span { font-size: .8rem; } .sp-h .tops span:nth-child(n+3) { display: none; } .duo { gap: .4rem; } .cal { grid-template-columns: repeat(auto-fill, minmax(5.4rem, 1fr)); gap: .2rem .6rem; } .dd { gap: 3px; margin-top: .15rem; } .dot { width: .7rem; } .mc > span { font-size: .7rem; } .chk { font-size: .85rem; } }
  @keyframes spin { to { transform: rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .spinlayer.spin, .plat5.spin, .sg5.flick .sc5 i.on { animation: none; } }
  .yrs { display: grid; gap: .5rem; } .yc { display: flex; flex-wrap: wrap; gap: .4rem; }
  .chip { all: unset; cursor: pointer; display: inline-flex; align-items: baseline; gap: .4rem; padding: .4rem .8rem; border-radius: 99px; border: 1px solid rgba(195,155,255,.45); color: #e6d0e4; font: 700 .8rem var(--font-body, 'DM Sans', sans-serif); background: rgba(255,255,255,.04); transition: background .25s, color .25s; }
  .chip small { font: 600 .6rem var(--font-body, 'DM Sans', sans-serif); opacity: .65; } .chip:hover { background: rgba(195,155,255,.18); } .chip[aria-pressed='true'] { background: #C39BFF; color: #1b0c2c; } .chip:focus-visible { outline: 2px solid #FFC79A; outline-offset: 2px; }
  .dot.dim { opacity: .2; }
  .dp { display: flex; justify-content: center; margin-top: .6rem; }
  .tops :global(.spw) { margin-left: .3rem; }
  .lnk { grid-column: 1 / -1; justify-self: center; display: flex; align-items: center; gap: 1rem; margin: .2rem 0 0; padding: .45rem 1.3rem .45rem .5rem; border-radius: 999px; background: rgba(195,155,255,.1); border: 1px solid rgba(195,155,255,.28); text-align: left; } .lnk p { margin: 0; font: 400 clamp(.8rem, .95vw, 1.05rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #d9c8e6; } .lnk p small { display: block; font-size: .85em; opacity: .75; } .lnk b { color: #fff; font-weight: 700; }
</style>
