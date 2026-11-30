<script>
  // WORLD 03 · The Gravity of Music. Kapitel 1: Mischpult (Orbital Artist Race) · 2: Konstellation (Musical Neighbours) · 3: LED-Matrix (Discovery vs. Comfort).
  import { onMount, onDestroy } from 'svelte';
  import { flip } from 'svelte/animate';
  import { fade } from 'svelte/transition';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { gravity, nameOf, imgOf, fmt, pct, monthLabel, selectedArtist, colorOf, coverage } from './data.js';

  // ---------- Kapitel 1: Mischpult --------------------------------------------------------------------
  const months = gravity.orbitMonths;
  const CH = 8, LEDS = 18;
  const maxMin = Math.max(...months.flatMap((m) => m.artists.slice(0, CH).map((a) => a.minutes)));
  let mi = $state(months.length - 1);
  let playing = $state(false), timer = null, armed = $state(false), desk;
  let picked = $state(null);
  const cur = $derived(months[mi]);
  const prevRank = $derived(mi > 0 ? Object.fromEntries(months[mi - 1].artists.map((a) => [a.artistId, a.rank])) : {});
  const chans = $derived(cur.artists.slice(0, CH));
  const lead = $derived(picked ? (cur.artists.find((a) => a.artistId === picked) ?? chans[0]) : chans[0]);
  const delta = (a) => (prevRank[a.artistId] ? prevRank[a.artistId] - a.rank : null);
  const level = (a) => (armed ? Math.pow(a.minutes / maxMin, 0.75) : 0);

  function play() {
    if (playing) { clearInterval(timer); playing = false; return; }
    playing = true; if (mi >= months.length - 1) mi = 0;
    timer = setInterval(() => { if (mi < months.length - 1) mi += 1; else { clearInterval(timer); playing = false; } }, 3800);
  }
  onDestroy(() => clearInterval(timer));

  // Jog-Wheel: Ziehen im Kreis dreht durch die Monate
  let rot = $state(0), dragging = false, lastA = 0, acc = 0, wheel;
  const angle = (e) => { const r = wheel.getBoundingClientRect(); return Math.atan2(e.clientY - (r.top + r.height / 2), e.clientX - (r.left + r.width / 2)); };
  const down = (e) => { dragging = true; lastA = angle(e); acc = 0; wheel.setPointerCapture(e.pointerId); if (playing) play(); };
  const move = (e) => {
    if (!dragging) return; const a = angle(e); let d = a - lastA; if (d > Math.PI) d -= 2 * Math.PI; if (d < -Math.PI) d += 2 * Math.PI; lastA = a;
    rot += (d * 180) / Math.PI; acc += d; const step = Math.trunc(acc / 0.5); if (step) { mi = Math.max(0, Math.min(months.length - 1, mi + step)); acc -= step * 0.5; }
  };
  const up = () => (dragging = false);
  const key = (e) => { if (e.key === 'ArrowRight' || e.key === 'ArrowUp') mi = Math.min(months.length - 1, mi + 1); if (e.key === 'ArrowLeft' || e.key === 'ArrowDown') mi = Math.max(0, mi - 1); };
  $effect(() => { mi; if (!dragging) rot = mi * 30; });
  const focusNeighbours = (id) => { selectedArtist.set(id); document.getElementById('gravity-neighbours')?.scrollIntoView({ behavior: 'smooth' }); };

  // ---------- Kapitel 2: Konstellation ----------------------------------------------------------------
  const periods = gravity.periods;
  let period = $state('all');
  let sel = $state('raye');
  const table = $derived(gravity.neighbours[period] ?? {});
  const nodes = $derived(Object.entries(table).sort((a, b) => b[1].sessions - a[1].sessions).slice(0, 10).map(([id]) => id));
  const entry = $derived(table[sel] ?? null);
  const near = $derived(entry ? entry.near.map(([id, shared, score, lift]) => ({ id, shared, score, lift })) : []);
  const maxScore = $derived(Math.max(0.01, ...near.map((n) => n.score)));
  const maxSess = $derived(Math.max(1, ...Object.values(table).map((t) => t.sessions)));
  const shown = $derived([...new Set([sel, ...near.map((n) => n.id), ...nodes])]);
  const outer = $derived(shown.filter((id) => id !== sel && !near.some((n) => n.id === id)));
  // Positionen in Prozent der Bühne: Mitte = gewählter Künstler, Ring 1 = engste Nachbarn, Ring 2 = weitere Planeten.
  const place = $derived.by(() => {
    const m = { [sel]: [50, 50, 0] };
    near.forEach((n, i) => { const a = (i / near.length) * Math.PI * 2 - Math.PI / 2 + 0.35, k = 0.8 + (1 - n.score / maxScore) * 0.24; m[n.id] = [50 + Math.cos(a) * 30 * k, 50 + Math.sin(a) * 33 * k, 1]; });
    // Äußere Planeten nehmen nur Winkel, die nicht in der Nähe eines engen Nachbarn liegen (damit sich Namen nicht überdecken).
    const NA = near.map((_, i) => (i / near.length) * Math.PI * 2 - Math.PI / 2 + 0.35);
    const TAU = Math.PI * 2, dist = (a, b) => Math.abs((((a - b + Math.PI) % TAU) + TAU) % TAU - Math.PI);
    const slots = Array.from({ length: 28 }, (_, k) => (k / 28) * TAU + 0.05).filter((a) => NA.every((b) => dist(a, b) > 0.5));
    outer.forEach((id, i) => { const a = slots[Math.floor((i * slots.length) / Math.max(1, outer.length))] ?? 0; m[id] = [50 + Math.cos(a) * 45, 50 + Math.sin(a) * 39, 2]; });
    return m;
  });
  const sizeOf = (id) => (id === sel ? 19 : near.some((n) => n.id === id) ? 11 + 5 * Math.sqrt((table[id]?.sessions ?? 12) / maxSess) : 5.5 + 3 * Math.sqrt((table[id]?.sessions ?? 12) / maxSess)); // in cqmin
  const nextList = $derived(period === 'all' ? gravity.nextArtist[sel] ?? [] : []);
  let W = $state(1000), H = $state(600);
  // Label-Seiten: jede Beschriftung probiert unten, oben, rechts, links und nimmt die erste, die weder andere Labels noch Planeten berührt.
  const labelSide = $derived.by(() => {
    const cq = Math.min(W, H) / 100, clampF = (lo, v, hi) => Math.max(lo, Math.min(hi, v));
    const out = {}, boxes = [], discs = [];
    const order = [sel, ...near.map((n) => n.id), ...outer];
    for (const id of order) { const q = place[id]; if (!q) continue; discs.push({ id, x: (q[0] / 100) * W, y: (q[1] / 100) * H, r: (sizeOf(id) * cq) / 2 }); }
    const hit = (a, b) => Math.max(0, Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0)) * Math.max(0, Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0));
    for (const d of discs) {
      const t = d.id === sel ? 0 : place[d.id][2];
      const fs = t === 0 ? clampF(22.4, 2.8 * cq + 6.4, 41.6) : t === 1 ? clampF(16, 1.5 * cq + 4.8, 24) : clampF(14.4, 1.2 * cq + 4.8, 19.2);
      const ps = t === 1 ? clampF(13.6, 1.1 * cq + 4.8, 19.2) : 0;
      const w = Math.max(nameOf(d.id).length * fs * 0.6, ps ? 21 * ps * 0.55 : 0) + 22, h = fs * 1.3 + (ps ? ps * 1.3 : 0) + 8, g = 8;
      const cand = { b: { x0: d.x - w / 2, y0: d.y + d.r + g }, t: { x0: d.x - w / 2, y0: d.y - d.r - g - h }, r: { x0: d.x + d.r + g, y0: d.y - h / 2 }, l: { x0: d.x - d.r - g - w, y0: d.y - h / 2 } };
      let best = 'b', bs = Infinity;
      for (const k of ['b', 't', 'r', 'l']) {
        const c = cand[k], box = { x0: c.x0, y0: c.y0, x1: c.x0 + w, y1: c.y0 + h };
        let sc = 0;
        for (const o of boxes) sc += hit(box, o);
        for (const o of discs) sc += hit(box, { x0: o.x - o.r, y0: o.y - o.r, x1: o.x + o.r, y1: o.y + o.r }) * 1.5;
        sc += (Math.max(0, -box.x0) + Math.max(0, box.x1 - W) + Math.max(0, -box.y0) + Math.max(0, box.y1 - H)) * h * 2;
        if (sc < bs - 0.01) { bs = sc; best = k; }
        if (sc === 0) break;
      }
      const c = cand[best]; boxes.push({ x0: c.x0, y0: c.y0, x1: c.x0 + w, y1: c.y0 + h }); out[d.id] = best;
    }
    return out;
  });
  const pick = (id) => { if (table[id]) sel = id; };
  $effect(() => { if (!table[sel]) sel = nodes[0]; });
  let unsub;
  onMount(() => {
    unsub = selectedArtist.subscribe((id) => { if (id && gravity.neighbours.all[id]) { period = 'all'; sel = id; } });
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { setTimeout(() => (armed = true), 400); io.disconnect(); } }, { threshold: 0.35 });
    io.observe(desk);
    return () => io.disconnect();
  });
  onDestroy(() => unsub?.());

  // ---------- Kapitel 3: LED-Matrix -------------------------------------------------------------------
  const dc = gravity.discoveryComfort;
  const ROWS = 20;
  let hov = $state(dc.length - 1);
  const hr = $derived(dc[hov]);
  const years = [...new Set(dc.map((r) => r.month.slice(0, 4)))];
  const jump = (k) => { hov = k === 'peak' ? dc.reduce((b, r, i) => (r.newShare > dc[b].newShare ? i : b), 0) : k === 'low' ? dc.reduce((b, r, i) => (r.newShare < dc[b].newShare && r.totalMinutes > 600 ? i : b), 0) : dc.length - 1; };
  const avgNew = dc.reduce((s, r) => s + r.newShare * r.totalMinutes, 0) / dc.reduce((s, r) => s + r.totalMinutes, 0);
</script>

<section id="gravity" aria-label="World 03 · The gravity of music">
  <WorldEntrance kind="rings"
    eyebrow="WORLD THREE · ARTIST GRAVITY" numeral="03" title="The gravity" em="of music."
    lead="Which artists pull hardest, and which ones always show up together?"
    chips={[{ id: 'gravity-race', n: '01', label: 'The mixing desk' }, { id: 'gravity-neighbours', n: '02', label: 'Musical neighbours' }, { id: 'gravity-discovery', n: '03', label: 'Discovery vs. comfort' }]}
    palette={{ a1: '#C39BFF', a2: '#F660B9', a3: '#FF945A' }} />

  <div class="tw-sec flat" style="--a1:#C39BFF;--a2:#F660B9;--a3:#FF945A">
    <div class="tw-glow"></div>

    <!-- 01 MISCHPULT -->
    <div id="gravity-race" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={1} total={3} title="The mixing desk" /></div>
          <h3 class="vch-h" use:cinematicReveal>Who was <em>loudest</em> this month?</h3>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>Each channel is one artist.</b> More lit LEDs and a higher fader mean more minutes.</span></li>
          <li><span><b>Turn the wheel</b> (drag in a circle) or press a month pad to change the month.</span></li>
          <li><span>Press <b>Play</b> to watch the year, channels slide up and down the ranking.</span></li>
        </ol>
      </div>

      <div class="desk" bind:this={desk} use:cinematicReveal={{ y: 50 }}>
        <div class="lcd" aria-live="polite">
          <span class="lm">{monthLabel(cur.month)}</span>
          <span class="ln"><b>{nameOf(lead.artistId)}</b> · {fmt(lead.minutes)} min · rank {lead.rank}{#if delta(lead) > 0} · ▲ up {delta(lead)}{:else if delta(lead) < 0} · ▼ down {-delta(lead)}{/if}</span>
          {#if picked && gravity.neighbours.all[picked]}<button class="tw-btn go" onclick={() => focusNeighbours(picked)}>Who travels with {nameOf(picked)}? ↓</button>{/if}
        </div>
        <div class="deckrow">
          <div class="deck">
            <div class="jog">
              <div class="wheel" bind:this={wheel} role="slider" tabindex="0" aria-label="Month" aria-valuemin="0" aria-valuemax={months.length - 1} aria-valuenow={mi} aria-valuetext={monthLabel(cur.month)}
                onpointerdown={down} onpointermove={move} onpointerup={up} onpointercancel={up} onkeydown={key} style="transform:rotate({rot}deg)">
                <div class="grooves" class:spin={playing}></div>
                <div class="label"><i></i></div>
                <div class="cue"></div>
              </div>
              <div class="lab2"><b>{monthLabel(cur.month, true)}</b><span>{cur.month.slice(0, 4)}</span></div>
            </div>
            <button class="pad play" onclick={play} aria-pressed={playing}>{playing ? '❚❚ Pause' : '▶ Play the year'}</button>
            <div class="pads" role="group" aria-label="Choose month">{#each months as m, i}<button class="pad" class:on={i === mi} onclick={() => { if (playing) play(); mi = i; }}>{monthLabel(m.month, true)}</button>{/each}</div>
          </div>
          <div class="strips">
            {#each chans as a (a.artistId)}
              <button class="strip" class:sel={picked === a.artistId} animate:flip={{ duration: 1500 }} onclick={() => (picked = picked === a.artistId ? null : a.artistId)} style="--c:{colorOf(a.artistId)};--lv:{level(a)}" aria-label="{nameOf(a.artistId)}, rank {a.rank}, {fmt(a.minutes)} minutes">
                <span class="rk">{a.rank}</span>
                <span class="knob"><Cover src={imgOf(a.artistId)} label={nameOf(a.artistId)} round size="var(--knob)" /></span>
                <span class="meter">
                  <span class="leds">{#each Array(LEDS) as _, k}<i class:on={level(a) * LEDS > k} style="--k:{k};--d:{k * 70}ms"></i>{/each}</span>
                  <span class="fader"><i class="cap" style="bottom:calc({level(a) * 100}% - 1.1rem)"></i></span>
                </span>
                <span class="nm">{nameOf(a.artistId)}</span>
                <span class="mn">{fmt(a.minutes)} min</span>
              </button>
            {/each}
          </div>
        </div>
      </div>
      <p class="tw-note foot">Recorded minutes, music only. Select a channel to follow one artist. {cur.month === months[months.length - 1].month ? `History ends ${coverage.to}; this month is incomplete.` : ''}</p>
    </div>

    <!-- 02 KONSTELLATION -->
    <div id="gravity-neighbours" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={2} total={3} title="Musical neighbours" /></div>
          <h3 class="vch-h" use:cinematicReveal>The artists that <em>travel together.</em></h3>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>Click a planet.</b> It flies to the centre.</span></li>
          <li><span>The planets around it are the artists I play <b>in the same session</b>. Closer and thicker line: more sessions together.</span></li>
        </ol>
      </div>
      <div class="vch-split">
        <div class="vch-side">
          <div class="tw-row per">{#each periods as p}<button class="tw-btn" aria-pressed={period === p} onclick={() => (period = p)}>{p === 'all' ? 'All years' : p}</button>{/each}</div>
          {#if nextList.length}
            <div class="next">
              <span class="tw-over">After {nameOf(sel)} comes most often</span>
              {#each nextList as [id, c]}<button class="nx" onclick={() => pick(id)}><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(2.6rem, 4vh, 3.6rem)" /><b>{nameOf(id)}</b><small>{c}×</small></button>{/each}
            </div>
          {/if}
          <p class="fl-t">{gravity.neighbourDefinition}</p>
        </div>
        <div class="space" bind:clientWidth={W} bind:clientHeight={H} use:cinematicReveal={{ y: 40 }}>
          <div class="neb a" aria-hidden="true"></div><div class="neb b" aria-hidden="true"></div>
          <div class="stars s1" aria-hidden="true"></div><div class="stars s2" aria-hidden="true"></div><i class="shoot" aria-hidden="true"></i>
          <svg class="orbits" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
            <ellipse cx="50" cy="50" rx="17" ry="18.5" /><ellipse cx="50" cy="50" rx="30" ry="33" /><ellipse cx="50" cy="50" rx="45" ry="39" />
          </svg>
          <svg class="links" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
            {#key sel + period}
              {#each near as n (n.id)}{@const q = place[n.id]}
                <line x1="50" y1="50" x2={q[0]} y2={q[1]} stroke={colorOf(n.id)} stroke-width={2 + Math.min(9, n.shared / 24)} vector-effect="non-scaling-stroke" in:fade={{ duration: 900, delay: 700 }} />
              {/each}
            {/key}
          </svg>
          {#each shown as id (id)}
            {@const q = place[id]}
            <button class="planet t{q[2]}" class:sel={id === sel} style="left:{q[0]}%;top:{q[1]}%;--s:{sizeOf(id)}cqmin;--c:{colorOf(id)}" onclick={() => pick(id)} aria-label={nameOf(id)}>
              <span class="orb"><Cover src={imgOf(id)} label={nameOf(id)} round size="100%" /></span>
              <span class="pl {labelSide[id] ?? 'b'}"><span class="pn">{nameOf(id)}</span>{#if q[2] === 1}<span class="ps">{near.find((n) => n.id === id)?.shared} sessions together</span>{/if}</span>
            </button>
          {/each}
        </div>
      </div>
    </div>

    <!-- 03 LED-MATRIX -->
    <div id="gravity-discovery" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={3} total={3} title="Discovery vs. comfort" /></div>
          <h3 class="vch-h" use:cinematicReveal>New voices, <em>or old friends?</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Do I mostly play artists I already know, or keep finding new ones?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>One column = one month</b>, 2019 to today. A full column is 100% of that month's minutes.</span></li>
          <li><span><b class="pk">Pink</b> lights: minutes with artists I played for the very first time that month. <b class="vi">Violet</b>: artists I already knew.</span></li>
          <li><span>Hover a column to see <b>who was new</b> that month.</span></li>
        </ol>
      </div>
      <div class="vch-split dsp">
        <div class="vch-side">
          <div class="read tw-card">
            <b>{monthLabel(hr.month)}</b>
            <span class="big"><em>{Math.round(hr.newShare * 100)}%</em> new</span>
            <span class="sm">{hr.newArtists} new artist{hr.newArtists === 1 ? '' : 's'} · {Math.round(hr.totalMinutes)} min in total</span>
            {#if hr.newTop?.length}
              <p class="tw-over">The newcomers with most minutes</p>
              <ul class="newl">{#each hr.newTop as [id, m]}<li><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(2.6rem, 4.2vh, 3.8rem)" /><b>{nameOf(id)}</b><small>{Math.round(m)} min</small></li>{/each}</ul>
            {/if}
          </div>
          <div class="tw-row">
            <button class="tw-btn" onclick={() => jump('peak')}>Most discovery</button>
            <button class="tw-btn" onclick={() => jump('low')}>Most comfort</button>
            <button class="tw-btn" onclick={() => jump('now')}>Latest month</button>
          </div>
        </div>
        <div class="matrix">
          <div class="cols" role="group" aria-label="Months">
            {#each dc as r, i}
              <button class="col" class:cur={i === hov} onmouseenter={() => (hov = i)} onfocus={() => (hov = i)} onclick={() => (hov = i)} aria-label="{monthLabel(r.month)}: {Math.round(r.newShare * 100)} percent new" class:yr={r.month.endsWith('-01')}>
                {#each Array(ROWS) as _, k}<i class:new={k < Math.round(r.newShare * ROWS)} style="--d:{(i % 24) * 18 + k * 22}ms"></i>{/each}
              </button>
            {/each}
          </div>
          <div class="ys">{#each years as y}<span>{y}</span>{/each}</div>
          <p class="fl-t">Across all years, {pct(avgNew, 0)} of my minutes went to artists in their first month with me. "New" means the first month an artist appears in the history. Early years count too many artists as new because the archive starts in 2018.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  .desk { position: relative; flex: 1; padding: clamp(.9rem, 1.8vw, 2rem); border-radius: 28px; background: linear-gradient(180deg, #2a2142, #17102a 40%, #120c22); border: 1px solid rgba(255,255,255,.16); box-shadow: inset 0 1px 0 rgba(255,255,255,.25), inset 0 0 80px rgba(0,0,0,.4), 0 50px 90px -40px #000; display: grid; grid-template-rows: auto 1fr; gap: clamp(.7rem, 1.6vh, 1.4rem); --knob: clamp(3.2rem, 7vh, 6rem); }
  .desk::before, .desk::after { content: ''; position: absolute; top: 12px; width: 12px; height: 12px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #8c7fae, #2b2144); box-shadow: 0 0 0 1px #0007; } .desk::before { left: 14px; } .desk::after { right: 14px; }
  .lcd { display: flex; flex-wrap: wrap; gap: .3rem 2rem; align-items: baseline; justify-content: space-between; padding: clamp(.6rem, 1.2vh, 1rem) 1.4rem; border-radius: 14px; background: #0b0713; border: 1px solid rgba(255,148,90,.35); box-shadow: inset 0 0 28px rgba(255,148,90,.12); font-family: var(--font-body, 'DM Sans', sans-serif); font-variant-numeric: tabular-nums; }
  .lm { font: 800 clamp(1.4rem, min(2.2vw, 3.6vh), 2.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .06em; color: #FFB98E; text-shadow: 0 0 14px rgba(255,148,90,.7); text-transform: uppercase; } .ln { font-size: clamp(1.05rem, min(1.5vw, 2.6vh), 1.9rem); color: #ffe3d0; } .ln b { color: #fff; }
  .deckrow { display: grid; grid-template-columns: minmax(15rem, 24%) minmax(0, 1fr); gap: clamp(.8rem, 2vw, 2.4rem); min-height: 0; }
  .deck { display: grid; gap: clamp(.6rem, 1.4vh, 1.2rem); align-content: start; justify-items: center; }
  .jog { position: relative; width: clamp(9.5rem, 27vh, 22rem); aspect-ratio: 1; }
  .wheel { position: absolute; inset: 0; border-radius: 50%; cursor: grab; touch-action: none; transition: transform 1.4s cubic-bezier(.3,.7,.2,1); background: radial-gradient(circle, #1a1230 0 30%, #0c0816 31% 100%); box-shadow: 0 0 0 .5rem #231a3a, 0 0 0 calc(.5rem + 2px) rgba(255,255,255,.14), 0 30px 60px -20px #000, 0 0 50px rgba(195,155,255,.2); }
  .wheel:active { cursor: grabbing; transition: none; } .wheel:focus-visible { outline: 3px solid #FFC79A; outline-offset: 10px; }
  .grooves { position: absolute; inset: 3%; border-radius: 50%; background: repeating-radial-gradient(circle, transparent 0 .35rem, rgba(255,255,255,.07) .35rem .4rem), conic-gradient(from 20deg, rgba(246,96,185,.35), transparent 22%, rgba(195,155,255,.3) 50%, transparent 72%, rgba(255,148,90,.3)); } .grooves.spin { animation: spin 6s linear infinite; }
  .label { position: absolute; inset: 33%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #FF945A, #F660B9 70%); display: grid; place-items: center; } .label i { width: 12%; aspect-ratio: 1; border-radius: 50%; background: #120c22; }
  .cue { position: absolute; left: 50%; top: 4%; width: 4.5%; aspect-ratio: 1; margin-left: -2.25%; border-radius: 50%; background: #fff; box-shadow: 0 0 14px #fff, 0 0 30px #F660B9; }
  .lab2 { position: absolute; inset: 0; display: grid; place-content: center; text-align: center; pointer-events: none; } .lab2 b { font: 800 clamp(1.4rem, 2.6vw, 3rem) var(--font-family, 'Syne', sans-serif); color: #fff; letter-spacing: -.03em; text-shadow: 0 2px 10px rgba(0,0,0,.4); } .lab2 span { font: 700 .85rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; color: #ffe8da; }
  .pad { cursor: pointer; font: 700 clamp(.85rem, min(.95vw, 1.8vh), 1.15rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: #E6D0E4; padding: clamp(.45rem, 1.1vh, .85rem) .9rem; border-radius: 12px; border: 1px solid rgba(255,255,255,.18); background: linear-gradient(180deg, #342a52, #20183a); box-shadow: 0 5px 0 #0b0716, 0 10px 18px -8px #000; transition: transform .12s, box-shadow .12s, background .2s; }
  .pad:hover { background: linear-gradient(180deg, #44376a, #2a2048); } .pad:active { transform: translateY(4px); box-shadow: 0 1px 0 #0b0716; }
  .pad.on, .pad[aria-pressed="true"] { color: #1b1030; background: linear-gradient(180deg, #FFB98E, #FF945A); box-shadow: 0 5px 0 #8a4a2a, 0 0 24px rgba(255,148,90,.55); }
  .play { font-size: clamp(1rem, 1.15vw, 1.35rem); padding: clamp(.6rem, 1.4vh, 1rem) 1.6rem; width: 100%; } .pads { display: grid; grid-template-columns: repeat(4, 1fr); gap: .5rem; width: 100%; }
  .strips { display: grid; grid-template-columns: repeat(8, minmax(0, 1fr)); gap: clamp(.4rem, 1vw, 1.2rem); min-height: 0; }
  .strip { all: unset; box-sizing: border-box; cursor: pointer; display: grid; grid-template-rows: auto auto 1fr auto auto; justify-items: center; gap: clamp(.3rem, .8vh, .6rem); padding: .8rem .3rem .9rem; border-radius: 18px; background: linear-gradient(180deg, rgba(255,255,255,.07), rgba(255,255,255,.02)); border: 1px solid rgba(255,255,255,.1); transition: border-color .3s, background .3s; min-height: 0; }
  .strip:hover { border-color: var(--c); } .strip.sel { border-color: var(--c); background: color-mix(in oklab, var(--c) 18%, transparent); box-shadow: 0 0 36px -8px var(--c); } .strip:focus-visible { outline: 3px solid #FFC79A; }
  .rk { font: 800 clamp(1.1rem, 1.4vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: var(--c); } .knob { filter: drop-shadow(0 0 14px color-mix(in oklab, var(--c) 70%, transparent)); }
  .meter { display: flex; gap: .9rem; align-items: stretch; min-height: 7rem; }
  .leds { display: flex; flex-direction: column-reverse; gap: 3px; width: clamp(.9rem, 1.3vw, 1.6rem); } .leds i { flex: 1; border-radius: 3px; background: #231a3a; transition: background .6s, box-shadow .6s; transition-delay: var(--d); }
  .leds i.on { background: hsl(calc(265 + var(--k) * 6.8) 92% 66%); box-shadow: 0 0 10px hsl(calc(265 + var(--k) * 6.8) 92% 62%); }
  .fader { position: relative; width: .5rem; border-radius: 99px; background: #0a0612; box-shadow: inset 0 0 0 1px rgba(255,255,255,.18); }
  .cap { position: absolute; left: 50%; width: clamp(1.7rem, 2.3vw, 2.8rem); height: 2.2rem; margin-left: calc(clamp(1.7rem, 2.3vw, 2.8rem) / -2); border-radius: 6px; background: linear-gradient(180deg, #e9e3f3, #8c7fae 55%, #5c4f80); box-shadow: 0 6px 14px -4px #000, inset 0 1px 0 #fff; transition: bottom 1.8s cubic-bezier(.3,.9,.3,1.05); } .cap::after { content: ''; position: absolute; left: 12%; right: 12%; top: 50%; height: 2px; background: #2a2142; }
  .nm { font: 700 clamp(.9rem, min(1.1vw, 2vh), 1.35rem) var(--font-body, 'DM Sans', sans-serif); text-align: center; line-height: 1.15; color: #fff; } .mn { font: 600 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; }
  .go { flex: 0 0 auto; padding: .35rem 1rem; font-size: clamp(.85rem, 1vw, 1.15rem); }
  .foot { margin: 0; }
  .per { margin: 0; }
  .space { container-type: size; position: relative; border-radius: 28px; background: radial-gradient(ellipse at 50% 50%, rgba(246,96,185,.14), transparent 60%), radial-gradient(circle at 20% 20%, rgba(195,155,255,.12), transparent 40%), #0d0818; border: 1px solid rgba(255,255,255,.12); overflow: hidden; min-height: 0; }
  .space { background: radial-gradient(ellipse at 50% 50%, rgba(246,96,185,.2), transparent 55%), radial-gradient(circle at 18% 22%, rgba(195,155,255,.2), transparent 38%), radial-gradient(circle at 85% 85%, rgba(255,148,90,.14), transparent 40%), #090514; }
  .neb { position: absolute; border-radius: 50%; filter: blur(46px); pointer-events: none; animation: drift 38s ease-in-out infinite alternate; } .neb.a { width: 46%; height: 60%; left: -8%; top: -12%; background: rgba(195,155,255,.22); } .neb.b { width: 40%; height: 50%; right: -6%; bottom: -10%; background: rgba(246,96,185,.2); animation-delay: -14s; }
  .stars { position: absolute; inset: 0; pointer-events: none; } .stars.s1 { background: radial-gradient(circle, #fff 0 1px, transparent 1.6px) 0 0 / 73px 61px, radial-gradient(circle, #ffd9c4 0 1.2px, transparent 1.8px) 31px 17px / 119px 97px; opacity: .55; animation: twinkle 6s ease-in-out infinite; } .stars.s2 { background: radial-gradient(circle, #e6d0ff 0 1px, transparent 1.6px) 11px 40px / 53px 83px, radial-gradient(circle, #fff 0 1.6px, transparent 2.4px) 70px 5px / 157px 131px; opacity: .4; animation: twinkle 9s ease-in-out -3s infinite; }
  .shoot { position: absolute; left: 12%; top: 14%; width: 14%; height: 2px; background: linear-gradient(90deg, #fff, transparent); transform: rotate(24deg); opacity: 0; animation: shoot 11s ease-in 2s infinite; pointer-events: none; }
  .orbits { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; } .orbits ellipse { fill: none; stroke: rgba(230,208,228,.2); stroke-width: 1; stroke-dasharray: 3 9; vector-effect: non-scaling-stroke; }
  .space::before { content: ''; position: absolute; inset: 0; background: radial-gradient(circle, rgba(255,255,255,.5) 0 1px, transparent 1.6px) 0 0 / 60px 60px, radial-gradient(circle, rgba(255,255,255,.3) 0 1px, transparent 1.6px) 30px 30px / 90px 90px; opacity: .25; }
  .links { position: absolute; inset: 0; width: 100%; height: 100%; } .links line { opacity: .6; stroke-dasharray: 2 10; stroke-linecap: round; animation: flow 1.8s linear infinite; }
  .planet { all: unset; cursor: pointer; position: absolute; width: var(--s); height: var(--s); transform: translate(-50%, -50%); transition: left 1.6s cubic-bezier(.3,.8,.2,1), top 1.6s cubic-bezier(.3,.8,.2,1), width 1.6s cubic-bezier(.3,.8,.2,1), height 1.6s cubic-bezier(.3,.8,.2,1), opacity .8s; }
  .orb { display: block; width: 100%; height: 100%; border-radius: 50%; box-shadow: 0 0 0 2px var(--c), 0 0 calc(var(--s) * .35) color-mix(in oklab, var(--c) 60%, transparent); transition: transform .3s; } .planet:hover .orb { transform: scale(1.1); } .planet:focus-visible .orb { outline: 3px solid #FFC79A; outline-offset: 4px; }
  .planet .orb { animation: bob 7s ease-in-out infinite; } .planet:nth-of-type(3n) .orb { animation-delay: -2.3s; } .planet:nth-of-type(3n+1) .orb { animation-delay: -4.6s; animation-duration: 9s; }
  .planet.t2 { opacity: .78; } .planet.t2:hover { opacity: 1; z-index: 3; }
  .planet.sel { z-index: 2; } .planet.sel .orb { animation: pulse 3.4s ease-in-out infinite; box-shadow: 0 0 0 3px #fff, 0 0 60px var(--c), 0 0 130px color-mix(in oklab, var(--c) 55%, transparent); }
  .pl { position: absolute; top: calc(100% + .35rem); left: 50%; transform: translateX(-50%); transition: opacity .4s; display: grid; justify-items: center; gap: .1rem; padding: .2rem .65rem .25rem; border-radius: 12px; background: rgba(13,8,24,.72); backdrop-filter: blur(4px); white-space: nowrap; }
  .pn { font: 700 clamp(1rem, 1.5cqmin + .3rem, 1.5rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .planet.sel .pn { font-size: clamp(1.4rem, 2.8cqmin + .4rem, 2.6rem); font-family: var(--font-family, 'Syne', sans-serif); } .planet.t2 .pn { font-size: clamp(.9rem, 1.2cqmin + .3rem, 1.2rem); font-weight: 600; }
  .pl.t { top: auto; bottom: calc(100% + .35rem); } .pl.r { top: 50%; left: calc(100% + .5rem); transform: translateY(-50%); justify-items: start; } .pl.l { top: 50%; left: auto; right: calc(100% + .5rem); transform: translateY(-50%); justify-items: end; }
  .ps { font: 600 clamp(.85rem, 1.1cqmin + .3rem, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9EE; }
  .next { display: grid; gap: .55rem; justify-items: start; } .nx { all: unset; cursor: pointer; display: inline-flex; align-items: center; gap: .7rem; padding: .4rem 1.1rem .4rem .4rem; border-radius: 999px; border: 1px solid rgba(255,255,255,.2); background: rgba(255,255,255,.05); transition: background .2s, transform .2s; } .nx:hover { background: rgba(255,255,255,.12); transform: translateY(-2px); } .nx:focus-visible { outline: 2px solid #FFC79A; } .nx b { font: 700 clamp(1rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); } .nx small { color: #FF945A; font: 700 1rem var(--font-body, 'DM Sans', sans-serif); }
  .read { display: grid; gap: .45rem; background: #0d0818; } .read > b { font: 800 clamp(1.4rem, min(2vw, 3.4vh), 2.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; }
  .read .big { font: 700 clamp(1.5rem, min(2.4vw, 4vh), 3rem)/1 var(--font-family, 'Syne', sans-serif); color: #E6D0E4; } .read em { font-style: normal; font-weight: 800; color: #F660B9; } .read .sm { font: 500 clamp(.95rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #C9B4D3; }
  .newl { list-style: none; margin: .3rem 0 0; padding: 0; display: grid; gap: .55rem; } .newl li { display: grid; grid-template-columns: auto 1fr auto; gap: .8rem; align-items: center; } .newl b { font: 700 clamp(1rem, 1.15vw, 1.35rem) var(--font-body, 'DM Sans', sans-serif); } .newl small { font: 600 .95rem var(--font-body, 'DM Sans', sans-serif); color: #F660B9; }
  .how :global(.pk) { color: #F660B9; } .how :global(.vi) { color: #C39BFF; }
  .matrix { display: grid; grid-template-rows: 1fr auto auto; gap: .8rem; min-height: 0; padding: clamp(1rem, 1.8vw, 2rem); border-radius: 24px; background: #0d0818; border: 1px solid rgba(255,255,255,.1); }
  .cols { display: flex; gap: clamp(1px, .2vw, 4px); min-height: 14rem; } .col { all: unset; box-sizing: border-box; cursor: pointer; flex: 1; display: flex; flex-direction: column-reverse; gap: 2px; padding: 0 .5px; } .col.yr { margin-left: clamp(2px, .5vw, 8px); }
  .col i { flex: 1; border-radius: 2px; background: #C39BFF; opacity: .5; transition: opacity .5s, transform .5s; transition-delay: var(--d); } .col i.new { background: #F660B9; opacity: 1; box-shadow: 0 0 6px rgba(246,96,185,.6); }
  .col:hover i, .col.cur i { opacity: 1; } .col.cur { outline: 2px solid #fff; outline-offset: 2px; border-radius: 3px; }
  .ys { display: flex; justify-content: space-between; font: 700 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; color: #CDB5D2; }
  @keyframes spin { to { transform: rotate(360deg); } } @keyframes flow { to { stroke-dashoffset: -24; } } @keyframes twinkle { 50% { opacity: .15; } } @keyframes drift { to { transform: translate(6%, 5%) scale(1.15); } } @keyframes bob { 50% { transform: translateY(-.5cqmin); } } @keyframes shoot { 0%, 92% { opacity: 0; transform: translate(0,0) rotate(24deg); } 94% { opacity: .9; } 100% { opacity: 0; transform: translate(60cqw, 28cqh) rotate(24deg); } } @keyframes pulse { 50% { transform: scale(1.05); } }
  @media (max-width: 1000px) { .deckrow { grid-template-columns: 1fr; } .strips { grid-template-columns: repeat(4, 1fr); } .space { min-height: 30rem; } .vch { min-height: 0; } }
  @media (prefers-reduced-motion: reduce) { .grooves.spin, .links line, .planet.sel .orb, .planet .orb, .neb, .stars, .shoot { animation: none; } .planet, .cap, .wheel { transition: none; } }
</style>
