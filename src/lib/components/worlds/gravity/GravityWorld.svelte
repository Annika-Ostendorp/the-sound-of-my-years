<script>
  import Ti from '../../hardware/Ti.svelte';
  // WORLD 03 · The Gravity of Music. Kapitel 1: Mischpult (Orbital Artist Race) · 2: Konstellation (Musical Neighbours) · 3: LED-Matrix (Discovery vs. Comfort).
  import { onMount, onDestroy } from 'svelte';
  import { flip } from 'svelte/animate';
  import { fade } from 'svelte/transition';
  import WorldEntrance from '../../shared/WorldEntrance.svelte';
  import BeatScreen from '../../shared/BeatScreen.svelte';
  import ChapterMark from '../../shared/ChapterMark.svelte';
  import Cover from '../../portal/Cover.svelte';
  import { cinematicReveal } from '../../../motion/cinematicReveal.js';
  import { gravity, nameOf, imgOf, fmt, pct, monthLabel, selectedArtist, coverage } from '../../shared/data.js';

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
  const maxShared = $derived(Math.max(1, ...near.map((n) => n.shared)));
  const maxSess = $derived(Math.max(1, ...Object.values(table).map((t) => t.sessions)));
  // Amp-Bühne (Prozent der Bühne): oben das goldene Panel mit den Buchsen, unten die Pedale der Nachbarn.

  const tone = () => '#C39BFF';
  const NN = $derived(near.length);
  const sx = (i) => 3 + 0.94 * (NN > 1 ? 17 + (i * 76) / (NN - 1) : 55);
  const permi = (i) => i;
  const px = (i) => (NN > 1 ? 10 + (permi(i) * 80) / (NN - 1) : 55);
  const SY = 21, PY = 72;
  let plugged = $state([]), foc = $state(null), drag = $state(null), stage;
  $effect(() => { sel; period; plugged = near.map((n) => n.id); foc = null; });
  const plug = (id, on) => { plugged = on ? [...new Set([...plugged, id])] : plugged.filter((x) => x !== id); };
  const toggle = (id) => plug(id, !plugged.includes(id));
  const plugPos = (n, i) => (drag?.id === n.id && drag.moved ? [drag.x, drag.y] : plugged.includes(n.id) ? [sx(i), SY + 3.6] : [px(i) + (i % 2 ? 4 : -4), PY - 9]);
  const cable = (n, i) => { const [x, y] = plugPos(n, i), x0 = px(i), y0 = PY + 1; return `M${x0} ${y0} C ${x0} ${y0 - 34}, ${x} ${y + 34}, ${x} ${y}`; };
  const toPct = (e) => { const rc = stage.getBoundingClientRect(); return [((e.clientX - rc.left) / rc.width) * 100, ((e.clientY - rc.top) / rc.height) * 100]; };
  function pdown(e, n, i) { e.preventDefault(); const [x, y] = toPct(e); drag = { id: n.id, i, x, y, moved: false, cx: e.clientX, cy: e.clientY }; foc = n.id; window.addEventListener('pointermove', pmove); window.addEventListener('pointerup', pup, { once: true }); }
  function pmove(e) { if (!drag) return; const [x, y] = toPct(e); drag = { ...drag, x, y, moved: drag.moved || Math.hypot(e.clientX - drag.cx, e.clientY - drag.cy) > 6 }; }
  function pup() {
    window.removeEventListener('pointermove', pmove); if (!drag) return; const d = drag; drag = null;
    if (!d.moved) return toggle(d.id);
    const rc = stage.getBoundingClientRect(); plug(d.id, Math.hypot(((d.x - sx(d.i)) / 100) * rc.width, ((d.y - SY) / 100) * rc.height) < rc.width * 0.1);
  }
  onDestroy(() => { if (typeof window !== 'undefined') window.removeEventListener('pointermove', pmove); });
  const fn = $derived(near.find((n) => n.id === (foc ?? near[0]?.id)));
  const nextList = $derived(period === 'all' ? gravity.nextArtist[sel] ?? [] : []);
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
  const ROWS = 16;
  const tmax = Math.max(...dc.map((x) => x.totalMinutes));
  const lit = (x) => Math.max(1, Math.round((x.totalMinutes / tmax) * ROWS));
  const mins = (v) => (v < 0.5 ? '<1 min' : v < 10 ? `${v.toFixed(1)} min` : `${Math.round(v)} min`);
  const newRows = (x) => Math.round(lit(x) * x.newShare);
  let hov = $state(dc.length - 1);
  const hr = $derived(dc[hov]);
  const years = [...new Set(dc.map((r) => r.month.slice(0, 4)))];
  const jump = (k) => { hov = k === 'peak' ? dc.reduce((b, r, i) => (r.newShare > dc[b].newShare ? i : b), 0) : k === 'low' ? dc.reduce((b, r, i) => (r.newShare < dc[b].newShare && r.totalMinutes > 600 ? i : b), 0) : dc.length - 1; };
  const topId = gravity.artists[0].id;
  const wins = months.filter((m) => m.artists[0].artistId === topId).length;
  const newNow = Math.round((dc.filter((r) => r.month.startsWith('2026')).reduce((s, r) => s + r.newShare * r.totalMinutes, 0) / dc.filter((r) => r.month.startsWith('2026')).reduce((s, r) => s + r.totalMinutes, 0)) * 100);
  const newThen = Math.round((dc.filter((r) => r.month.startsWith('2019')).reduce((s, r) => s + r.newShare * r.totalMinutes, 0) / dc.filter((r) => r.month.startsWith('2019')).reduce((s, r) => s + r.totalMinutes, 0)) * 100);
  const avgNew = dc.reduce((s, r) => s + r.newShare * r.totalMinutes, 0) / dc.reduce((s, r) => s + r.totalMinutes, 0);
</script>

<section id="gravity" style="--wa:#C39BFF" aria-label="World 03 · The gravity of music">
  <WorldEntrance kind="desk"
    eyebrow="WORLD THREE · ARTIST GRAVITY" numeral="03" title="The gravity" em="of music."
    lead="Which artists pull hardest, and which ones always show up together?"
    chips={[{ id: 'gravity-race', n: '01', label: 'The mixing desk' }, { id: 'gravity-neighbours', n: '02', label: 'Musical neighbours' }, { id: 'gravity-discovery', n: '03', label: 'Discovery vs. comfort' }]}
    palette={{ a1: '#C39BFF', a2: '#E6D6FF', a3: '#8b5bc9' }} />

  <BeatScreen shape="blobs" ask="In how many of the 11 months of 2026 was the same artist on top?" value={wins} suffix=" of 11" guess="Maybe four or five." line="months had the same name on top." em="Who got in the way?" colors={['#C39BFF', '#8b5bc9', '#5b3f8f']} bpm={10} />

  <div class="tw-sec flat" style="--a1:#C39BFF;--a2:#A982E8;--a3:#8b5bc9">
    <div class="tw-glow" aria-hidden="true"></div>

    <!-- 01 MISCHPULT -->
    <div id="gravity-race" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={1} title="The mixing desk" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Who was on top, <em>month by month?</em></h3>
        <p class="vch-sub" use:cinematicReveal>Press a month, turn the wheel or play the year. Click a channel to follow one artist.</p>
      </div>

      <div class="desk" bind:this={desk} use:cinematicReveal={{ y: 50 }}>
        <div class="lcd" aria-live="polite">
          <span class="lm">{monthLabel(cur.month)}{#if cur.month === months[months.length - 1].month} <em>so far</em>{/if}</span>
          <span class="lf who"><small>ARTIST</small><b>{nameOf(lead.artistId)}</b></span>
          <span class="lf"><small>MINUTES</small><b>{fmt(lead.minutes)}</b></span>
          <span class="lf"><small>RANK</small><b>{lead.rank}{#if delta(lead) > 0} <i class="up">▲ {delta(lead)}</i>{:else if delta(lead) < 0} <i class="dn">▼ {-delta(lead)}</i>{/if}</b></span>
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
            <button class="pad play" onclick={play} aria-pressed={playing}><Ti kind={playing ? 'pause' : 'play'} size=".9em" /> {playing ? 'Pause' : 'Play the year'}</button>
            <div class="pads" role="group" aria-label="Choose month">{#each months as m, i}<button class="pad" class:on={i === mi} onclick={() => { if (playing) play(); mi = i; }}>{monthLabel(m.month, true)}</button>{/each}</div>
          </div>
          <div class="strips">
            {#each chans as a (a.artistId)}
              <button class="strip" class:sel={picked === a.artistId} animate:flip={{ duration: 1500 }} onclick={() => (picked = picked === a.artistId ? null : a.artistId)} style="--c:{tone(a.artistId)};--lv:{level(a)}" aria-label="{nameOf(a.artistId)}, rank {a.rank}, {fmt(a.minutes)} minutes">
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
      <div class="lkey" aria-label="How to read the mixing desk">
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#C39BFF"></i><i style="height:.9rem;background:#C39BFF"></i><i style="height:1.4rem;background:#C39BFF"></i></span><span><b>Lit LEDs and fader:</b> minutes in that month</span></span>
        <span class="lk"><b class="rkx" aria-hidden="true">1</b><span><b>Number above the cover:</b> rank in the month</span></span>
        <span class="lk"><b class="rkx ud" aria-hidden="true"><i class="up">▲</i><i class="dn">▼</i></b><span><b>Arrows:</b> places gained or lost since last month</span></span>
      </div>
    </div>

    <!-- 02 KONSTELLATION -->
    <div id="gravity-neighbours" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={2} title="Musical neighbours" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Who plays next to <em>{nameOf(sel)}?</em></h3>
        <p class="vch-sub" use:cinematicReveal>The amp is one artist, the pedals are the artists I heard in the same sessions. Pick another amp below.</p>
      </div>
      <div class="vch-split">
        <div class="vch-side">
          <div class="chs"><span class="tw-over">Choose the amp</span><div class="chg">{#each nodes as id}<button class="cb" class:on={id === sel} onclick={() => pick(id)} aria-label={nameOf(id)} aria-pressed={id === sel}><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(2.4rem, 4.2vh, 3.6rem)" /></button>{/each}</div></div>
          <div class="pr"><span class="tw-over">Years</span>
          <div class="tw-row per">{#each periods as p}<button class="tw-btn" aria-pressed={period === p} onclick={() => (period = p)}>{p === 'all' ? 'All' : p}</button>{/each}</div>
          </div>
          {#if nextList.length}
            <div class="next"><span class="tw-over">After {nameOf(sel)} comes most often</span>
              {#each nextList.slice(0, 3) as [id, c]}<button class="nx" onclick={() => pick(id)}><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(2.2rem, 3.6vh, 3.2rem)" /><b>{nameOf(id)}</b><small>{c}×</small></button>{/each}
            </div>
          {/if}
        </div>
        <div class="amp" bind:this={stage} use:cinematicReveal={{ y: 40 }}>
          <div class="gold">
            <div class="inp"><span class="jack in" aria-hidden="true"></span><small>INPUT</small></div>
            {#each near as n, i (n.id)}
              <div class="chn" style="left:{(sx(i) - 3) / 0.94}%">
                <span class="kb" style="--r:{plugged.includes(n.id) ? (n.shared / maxShared) * 270 - 135 : -135}deg" aria-hidden="true"><i></i></span>
                <span class="jack" class:on={plugged.includes(n.id)} style="--c:{tone(n.id)}" aria-hidden="true"></span>
                <small>{nameOf(n.id)}</small>
              </div>
            {/each}
          </div>
          <div class="cloth">
            <Cover src={imgOf(sel)} label={nameOf(sel)} round size="clamp(3rem, 8cqh, 6.4rem)" />
            <span class="logo">{nameOf(sel)}</span>
          </div>
          <svg class="cbl" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
            {#each near as n, i (n.id)}<path d={cable(n, i)} fill="none" stroke={tone(n.id)} stroke-width={3 + (n.shared / maxShared) * 11} stroke-linecap="round" vector-effect="non-scaling-stroke" opacity={plugged.includes(n.id) ? 0.95 : 0.4} style="transition: opacity .4s" />{/each}
          </svg>
          {#each near as n, i (n.id)}
            {@const pp = plugPos(n, i)}
            <div class="ped" class:on={plugged.includes(n.id)} style="left:{px(i)}%;top:{PY}%;--c:{tone(n.id)};--w:{NN > 1 ? 80 / (NN - 1) : 20}cqw">
              <span class="led"></span><Cover src={imgOf(n.id)} label={nameOf(n.id)} round size="clamp(2rem, 5cqh, 3.4rem)" /><b>{nameOf(n.id)}</b><span class="cnt"><strong>{n.shared}</strong> sessions together</span>
              <button class="mk" onclick={() => pick(n.id)} aria-label="Make {nameOf(n.id)} the amp" title="Make {nameOf(n.id)} the amp">↻ amp</button>
            </div>
            <button class="plg" class:drag={drag?.id === n.id && drag.moved} style="left:{pp[0]}%;top:{pp[1]}%;--c:{tone(n.id)}" onpointerdown={(e) => pdown(e, n, i)} onclick={(e) => { if (e.detail === 0) toggle(n.id); }} onfocus={() => (foc = n.id)} onmouseenter={() => (foc = n.id)} aria-pressed={plugged.includes(n.id)} aria-label="Cable of {nameOf(n.id)}: {plugged.includes(n.id) ? 'plugged in' : 'unplugged'}, {n.shared} sessions together"><i></i></button>
          {/each}
        </div>
      </div>
      <div class="lkey" aria-label="How to read the amp">
        <span class="lk"><span class="kbi" aria-hidden="true"><i></i></span><span><b>Knob, cable and number</b> show how often I played {nameOf(sel)} and that artist in the same session: more sessions, thicker cable, knob turned further</span></span>
        <span class="lk"><span><b>Click a plug</b> to unplug it · <b>↻ amp</b> makes that artist the amp</span></span>
      </div>
    </div>

  </div>

  <BeatScreen shape="blobs" ask="How much of my 2026 listening went to artists I met that same month?" value={newNow} suffix=" %" guess="About a third." line="of my 2026 minutes went to new voices." em={`In 2019 it was ${newThen} %.`} colors={['#C39BFF', '#8b5bc9', '#5b3f8f']} bpm={7} />

  <div class="tw-sec flat" style="--a1:#C39BFF;--a2:#A982E8;--a3:#8b5bc9">
    <div class="tw-glow" aria-hidden="true"></div>
    <!-- 03 LED-MATRIX -->
    <div id="gravity-discovery" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={3} title="Discovery vs. comfort" center /></div>
        <h3 class="vch-h" use:cinematicReveal>When did I explore, <em>and when did I stay put?</em></h3>
        <p class="vch-sub" use:cinematicReveal>Each column is one month. Hover a column to see who was new that month.</p>
      </div>
      <div class="vch-split dsp">
        <div class="vch-side">
          <div class="read tw-card">
            <b>{monthLabel(hr.month)}</b>
            {#if hr.totalMinutes < 30}<span class="big"><em>{mins(hr.totalMinutes)}</em> listened</span>{:else}<span class="big"><em>{Math.round(hr.newShare * 100)}%</em> new</span>{/if}
            <span class="sm">{#if hr.totalMinutes < 30}Too quiet a month to say anything about new or familiar.{:else}{hr.newArtists} new artist{hr.newArtists === 1 ? '' : 's'} · {mins(hr.totalMinutes)} in total{/if}</span>
            {#if hr.totalMinutes >= 30 && hr.newTop?.filter((t) => t[1] >= 1).length}
              <p class="tw-over">Newcomers with most minutes</p>
              <ul class="newl">{#each hr.newTop.filter((t) => t[1] >= 1).slice(0, 3) as [id, m]}<li><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(2.2rem, 3.6vh, 3.2rem)" /><b>{nameOf(id)}</b><small>{mins(m)}</small></li>{/each}</ul>
            {/if}
          </div>
          <div class="tw-row">
            <button class="tw-btn" onclick={() => jump('peak')}>Most discovery</button>
            <button class="tw-btn" onclick={() => jump('low')}>Most comfort</button>
            <button class="tw-btn" onclick={() => jump('now')}>Latest month</button>
          </div>
        </div>
        <div class="matrix an">
          <div class="cols" role="group" aria-label="Months">
            {#each dc as r, i}
              <button class="col" class:cur={i === hov} onmouseenter={() => (hov = i)} onfocus={() => (hov = i)} onclick={() => (hov = i)} aria-label="{monthLabel(r.month)}: {Math.round(r.newShare * 100)} percent new" class:yr={r.month.endsWith('-01')}>
                {#each Array(ROWS) as _, k}<i class:lit={k < lit(r)} class:new={k < lit(r) && k >= lit(r) - newRows(r)} style="--d:{(i % 24) * 18 + k * 22}ms"></i>{/each}
              </button>
            {/each}
          </div>
          <div class="ys">{#each years as y}<span>{y}</span>{/each}</div>
        </div>
      </div>
      <div class="lkey" aria-label="How to read the matrix">
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.6rem;background:#C39BFF"></i><i style="height:1.3rem;background:#C39BFF"></i></span><span><b>Column height:</b> minutes compared to my busiest month</span></span>
        <span class="lk"><span class="sp" aria-hidden="true"><i style="background:#EBDDFF"></i><i style="background:#7a58bb"></i></span><span><b>Light</b> = artists first played that month, <b>dark violet</b> = already known</span></span>
      </div>

    </div>
  </div>
  <BeatScreen shape="blobs" kicker="One pull, eight years" line="Now I know who pulls." em="But when was I who?" next={{ to: 'eras', label: 'Enter world 04' }} colors={['#C39BFF', '#8b5bc9', '#5b3f8f']} bpm={8} />
</section>

<style>
  .desk { position: relative; flex: 1; padding: clamp(.9rem, 1.8vw, 2rem); border-radius: 28px; background: linear-gradient(180deg, #2a2142, #17102a 40%, #120c22); border: 1px solid rgba(255,255,255,.16); box-shadow: inset 0 1px 0 rgba(255,255,255,.25), inset 0 0 80px rgba(0,0,0,.4), 0 50px 90px -40px #000; display: grid; grid-template-rows: auto 1fr; gap: clamp(.7rem, 1.6vh, 1.4rem); --knob: clamp(3.2rem, 7vh, 6rem); }
  .desk::before, .desk::after { content: ''; position: absolute; top: 12px; width: 12px; height: 12px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #8c7fae, #2b2144); box-shadow: 0 0 0 1px #0007; } .desk::before { left: 14px; } .desk::after { right: 14px; }
  .lcd { display: flex; flex-wrap: wrap; gap: .3rem 2.4rem; align-items: center; justify-content: flex-start; padding: clamp(.6rem, 1.2vh, 1rem) 1.4rem; border-radius: 14px; background: #0b0713; border: 1px solid rgba(255,148,90,.35); box-shadow: inset 0 0 28px rgba(255,148,90,.12); font-family: var(--font-body, 'DM Sans', sans-serif); font-variant-numeric: tabular-nums; }
  .lm { font: 800 clamp(1.4rem, min(2.2vw, 3.6vh), 2.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .06em; color: #FFB98E; text-shadow: 0 0 14px rgba(255,148,90,.7); text-transform: uppercase; } .lm em { font: 600 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-shadow: none; color: #E6D0E4; }
  .lcd { border-color: rgba(195,155,255,.4); box-shadow: inset 0 0 28px rgba(195,155,255,.12); } .lm { color: #D9C3FF; text-shadow: 0 0 14px rgba(195,155,255,.7); }
  .lf { display: grid; gap: .1rem; } .lf small { font: 700 .75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; color: #B8A6D6; } .lf b { font: 700 clamp(1.1rem, min(1.5vw, 2.6vh), 1.8rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .lf i { font-style: normal; font-size: .85em; margin-left: .3rem; } .up { color: #FFB98E; } .dn { color: #C39BFF; }
  .lkey { margin-top: 1rem; } .rkx { font: 800 1.2rem var(--font-family, 'Syne', sans-serif); color: #fff; } .rkx.ud { display: inline-flex; flex-direction: column; font-size: .8rem; line-height: 1; } .cav { text-align: center; margin: .8rem auto 0; max-width: none; width: 100%; font-size: 1rem; color: #D9C3DF; }
  .kbi { width: 1.9rem; aspect-ratio: 1; border-radius: 50%; position: relative; background: radial-gradient(circle at 35% 30%, #fff1c0, #d4a649 55%, #8a6320); box-shadow: 0 0 0 2px #3a270b; } .kbi i { position: absolute; left: 50%; top: 6%; width: 3px; height: 32%; margin-left: -1.5px; background: #1a1206; border-radius: 2px; transform-origin: 50% 160%; transform: rotate(40deg); }
  .deckrow { display: grid; grid-template-columns: minmax(15rem, 24%) minmax(0, 1fr); gap: clamp(.8rem, 2vw, 2.4rem); min-height: 0; }
  .deck { display: grid; gap: clamp(.6rem, 1.4vh, 1.2rem); align-content: start; justify-items: center; }
  .jog { position: relative; width: clamp(9.5rem, 27vh, 22rem); aspect-ratio: 1; }
  .wheel { position: absolute; inset: 0; border-radius: 50%; cursor: grab; touch-action: none; transition: transform 1.4s cubic-bezier(.3,.7,.2,1); background: radial-gradient(circle, #1a1230 0 30%, #0c0816 31% 100%); box-shadow: 0 0 0 .5rem #231a3a, 0 0 0 calc(.5rem + 2px) rgba(255,255,255,.14), 0 30px 60px -20px #000, 0 0 50px rgba(195,155,255,.2); }
  .wheel:active { cursor: grabbing; transition: none; } .wheel:focus-visible { outline: 3px solid #FFC79A; outline-offset: 10px; }
  .grooves { position: absolute; inset: 3%; border-radius: 50%; background: repeating-radial-gradient(circle, transparent 0 .35rem, rgba(255,255,255,.07) .35rem .4rem), conic-gradient(from 20deg, rgba(195,155,255,.3), transparent 25%, rgba(139,91,201,.3) 50%, transparent 75%); } .grooves.spin { animation: spin 6s linear infinite; }
  .label { position: absolute; inset: 33%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #E6D6FF, #8b5bc9 75%); display: grid; place-items: center; } .label i { width: 12%; aspect-ratio: 1; border-radius: 50%; background: #120c22; }
  .cue { position: absolute; left: 50%; top: 4%; width: 4.5%; aspect-ratio: 1; margin-left: -2.25%; border-radius: 50%; background: #fff; box-shadow: 0 0 14px #fff, 0 0 30px #C39BFF; }
  .lab2 { position: absolute; inset: 0; display: grid; place-content: center; text-align: center; pointer-events: none; } .lab2 b { font: 800 clamp(1.4rem, 2.6vw, 3rem) var(--font-family, 'Syne', sans-serif); color: #fff; letter-spacing: -.03em; text-shadow: 0 2px 10px rgba(0,0,0,.4); } .lab2 span { font: 700 .85rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; color: #ffe8da; }
  .pad { cursor: pointer; font: 700 clamp(.85rem, min(.95vw, 1.8vh), 1.15rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: #E6D0E4; padding: clamp(.45rem, 1.1vh, .85rem) .9rem; border-radius: 12px; border: 1px solid rgba(255,255,255,.18); background: linear-gradient(180deg, #342a52, #20183a); box-shadow: 0 5px 0 #0b0716, 0 10px 18px -8px #000; transition: transform .12s, box-shadow .12s, background .2s; }
  .pad:hover { background: linear-gradient(180deg, #44376a, #2a2048); } .pad:active { transform: translateY(4px); box-shadow: 0 1px 0 #0b0716; }
  .pad.on, .pad[aria-pressed="true"] { color: #1b1030; background: linear-gradient(180deg, #D9C3FF, #C39BFF); box-shadow: 0 5px 0 #5b3f8f, 0 0 24px rgba(195,155,255,.55); }
  .play { font-size: clamp(1rem, 1.15vw, 1.35rem); padding: clamp(.6rem, 1.4vh, 1rem) 1.6rem; width: 100%; } .pads { display: grid; grid-template-columns: repeat(4, 1fr); gap: .5rem; width: 100%; }
  .strips { display: grid; grid-template-columns: repeat(8, minmax(0, 1fr)); gap: clamp(.4rem, 1vw, 1.2rem); min-height: 0; }
  .strip { all: unset; box-sizing: border-box; cursor: pointer; display: grid; grid-template-rows: auto auto 1fr auto auto; justify-items: center; gap: clamp(.3rem, .8vh, .6rem); padding: .8rem .3rem .9rem; border-radius: 18px; background: linear-gradient(180deg, rgba(255,255,255,.07), rgba(255,255,255,.02)); border: 1px solid rgba(255,255,255,.1); transition: border-color .3s, background .3s; min-height: 0; }
  .strip:hover { border-color: var(--c); } .strip.sel { border-color: var(--c); background: color-mix(in oklab, var(--c) 18%, transparent); box-shadow: 0 0 36px -8px var(--c); } .strip:focus-visible { outline: 3px solid #FFC79A; }
  .rk { font: 800 clamp(1.1rem, 1.4vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: #fff; } .knob { filter: drop-shadow(0 0 14px color-mix(in oklab, var(--c) 70%, transparent)); }
  .meter { display: flex; gap: .9rem; align-items: stretch; min-height: 7rem; }
  .leds { display: flex; flex-direction: column-reverse; gap: 3px; width: clamp(.9rem, 1.3vw, 1.6rem); } .leds i { flex: 1; border-radius: 3px; background: #231a3a; transition: background .6s, box-shadow .6s; transition-delay: var(--d); }
  .leds i.on { background: hsl(calc(265 + var(--k) * 6.8) 92% 66%); box-shadow: 0 0 10px hsl(calc(265 + var(--k) * 6.8) 92% 62%); }
  .fader { position: relative; width: .5rem; border-radius: 99px; background: #0a0612; box-shadow: inset 0 0 0 1px rgba(255,255,255,.18); }
  .cap { position: absolute; left: 50%; width: clamp(1.7rem, 2.3vw, 2.8rem); height: 2.2rem; margin-left: calc(clamp(1.7rem, 2.3vw, 2.8rem) / -2); border-radius: 6px; background: linear-gradient(180deg, #e9e3f3, #8c7fae 55%, #5c4f80); box-shadow: 0 6px 14px -4px #000, inset 0 1px 0 #fff; transition: bottom 1.8s cubic-bezier(.3,.9,.3,1.05); } .cap::after { content: ''; position: absolute; left: 12%; right: 12%; top: 50%; height: 2px; background: #2a2142; }
  .nm { font: 700 clamp(.9rem, min(1.1vw, 2vh), 1.35rem) var(--font-body, 'DM Sans', sans-serif); text-align: center; line-height: 1.15; color: #fff; min-height: 2.3em; display: flex; align-items: flex-start; justify-content: center; } .mn { font: 600 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; }
  .go { flex: 0 0 auto; padding: .35rem 1rem; font-size: clamp(.85rem, 1vw, 1.15rem); }
  .foot { margin: 0; }
  .per { margin: 0; }
  .next { display: grid; gap: .55rem; justify-items: start; } .nx { all: unset; cursor: pointer; display: inline-flex; align-items: center; gap: .7rem; padding: .4rem 1.1rem .4rem .4rem; border-radius: 999px; border: 1px solid rgba(255,255,255,.2); background: rgba(255,255,255,.05); transition: background .2s, transform .2s; } .nx:hover { background: rgba(255,255,255,.12); transform: translateY(-2px); } .nx:focus-visible { outline: 2px solid #FFC79A; } .nx b { font: 700 clamp(1rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); } .nx small { color: #D9C3FF; font: 700 1rem var(--font-body, 'DM Sans', sans-serif); }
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

  /* ---------- Kapitel 1: Politur ---------- */
  .strip:hover .cap { filter: brightness(1.25); transform: translateY(-2px); } .strip:hover .leds i.on { filter: brightness(1.35); } .strip:hover .knob { transform: scale(1.06); } .knob { transition: transform .25s; }
  /* ---------- Kapitel 2: Verstärker (Referenz: Marshall JVM / JCM900, nur als Stimmung) ---------- */
  .amp { container-type: size; position: relative; border-radius: 18px; min-height: 0; overflow: hidden; background: radial-gradient(circle at 20% 20%, rgba(255,255,255,.07) 0 1px, transparent 1.5px) 0 0 / 7px 7px, radial-gradient(circle at 70% 60%, rgba(255,255,255,.05) 0 1px, transparent 1.5px) 3px 3px / 9px 9px, #0c0b0e; box-shadow: 0 40px 70px -30px #000, inset 0 0 0 4px #17161b, inset 0 0 40px #000; }
  .gold { position: absolute; left: 3%; right: 3%; top: 3%; height: 27%; border-radius: 6px; background: repeating-linear-gradient(180deg, rgba(255,255,255,.07) 0 1px, transparent 1px 3px), linear-gradient(180deg, #ecd392, #c79a45 55%, #a87a2c); box-shadow: inset 0 2px 0 rgba(255,255,255,.5), inset 0 -3px 0 rgba(0,0,0,.3), 0 6px 14px #000a; }
  .inp { position: absolute; left: 2.2%; top: 28%; display: grid; justify-items: center; gap: .3rem; } .gold small { font: 800 max(0.75rem, 1.05cqw) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .08em; color: #2a1b06; text-transform: uppercase; }
  .chn { position: absolute; top: 0; bottom: 0; width: 12cqw; transform: translateX(-50%); text-align: center; } .chn small { position: absolute; left: 0; right: 0; top: 6%; } .chn .kb { position: absolute; left: 50%; top: 22%; transform: translateX(-50%) rotate(var(--r)); } .chn .jack { position: absolute; left: 50%; top: 78%; margin: -1.8cqw 0 0 -1.8cqw; } .chn small { order: -1; white-space: nowrap; max-width: 100%; overflow: hidden; text-overflow: ellipsis; }
  .kb { width: 4.4cqw; aspect-ratio: 1; border-radius: 50%; position: relative; background: repeating-conic-gradient(from 0deg, #2b1c08 0 3deg, #8a6528 3deg 6deg); box-shadow: 0 4px 6px #0008, inset 0 0 0 2px #3a270b; transform: rotate(var(--r)); transition: transform .9s cubic-bezier(.3,1.3,.4,1); } .kb::before { content: ''; position: absolute; inset: 14%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #fff1c0, #d4a649 55%, #8a6320); } .kb i { position: absolute; left: 50%; top: 4%; width: 3px; height: 26%; margin-left: -1.5px; background: #1a1206; border-radius: 2px; z-index: 1; }
  .jack { width: 3.6cqw; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle, #050505 0 34%, #b7b7b7 36% 46%, #f4f4f4 48% 56%, #6b6b6b 58% 66%, #1d1d1d 68%); box-shadow: 0 3px 5px #0009, 0 0 0 2px rgba(0,0,0,.4); transition: box-shadow .4s; } .jack.on { box-shadow: 0 0 0 3px var(--c), 0 0 18px 2px var(--c), 0 3px 5px #0009; }
  .cloth { position: absolute; left: 3%; right: 3%; top: 31%; height: 37%; border-radius: 4px; display: grid; place-content: center; justify-items: center; gap: .15rem; overflow: hidden; padding: 0 1rem; text-align: center; background: repeating-linear-gradient(45deg, rgba(255,255,255,.04) 0 2px, transparent 2px 5px), repeating-linear-gradient(-45deg, rgba(255,255,255,.04) 0 2px, transparent 2px 5px), #0a0a0c; box-shadow: 0 0 0 .5cqw #efefef, 0 0 0 .8cqw #0a0a0c; }
  .logo { position: relative; z-index: 3; font: 650 clamp(1.8rem, 7.5cqh, 4.6rem)/1 var(--font-family, 'Syne', sans-serif); color: #f4efe4; text-shadow: 0 0 22px rgba(255,255,255,.18); letter-spacing: -.01em; } .rd { margin: 0; position: relative; z-index: 3; max-width: 96%; padding: .15rem .8rem; border-radius: 999px; background: rgba(10,10,12,.85); font: 600 clamp(0.75rem, 1.15cqw, 1rem)/1.25 var(--font-body, 'DM Sans', sans-serif); color: #cfcfd8; } .rd b { color: #fff; }
  .cbl { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 2; filter: drop-shadow(0 4px 4px rgba(0,0,0,.6)); }
  .ped { position: absolute; z-index: 1; transform: translate(-50%, 0); width: min(var(--w), 17cqw); display: grid; justify-items: center; gap: .15rem; padding: .4rem .3rem .35rem; border-radius: 10px; background: linear-gradient(180deg, #2a2830, #17161b); border: 1px solid rgba(255,255,255,.15); box-shadow: 0 8px 0 #050507, 0 14px 18px -6px #000; text-align: center; } .ped b { font: 700 clamp(.8rem, 1.3cqw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; line-height: 1.1; } .ped small { font: 600 max(0.75rem, 1cqw) var(--font-body, 'DM Sans', sans-serif); color: #aeaebb; }
  .ped .led { position: absolute; top: .45rem; right: .5rem; width: .6rem; aspect-ratio: 1; border-radius: 50%; background: #2a1a1a; } .ped.on .led { background: var(--c); box-shadow: 0 0 10px var(--c); }
  .mk { all: unset; cursor: pointer; margin-top: .2rem; padding: .1rem .55rem; border-radius: 999px; border: 1px solid rgba(255,255,255,.3); font: 700 max(0.75rem, .9cqw) var(--font-body, 'DM Sans', sans-serif); color: #e8e8f0; } .mk:hover { background: rgba(255,255,255,.14); } .mk:focus-visible { outline: 2px solid #fff; }
  .plg { all: unset; cursor: grab; position: absolute; z-index: 4; width: 3.2cqw; height: 5cqw; min-width: 1.4rem; transform: translate(-50%, -50%); transition: left .7s cubic-bezier(.3,1.2,.4,1), top .7s cubic-bezier(.3,1.2,.4,1); touch-action: none; } .plg.drag { transition: none; cursor: grabbing; z-index: 6; }
  .plg i { position: absolute; inset: 0; border-radius: .6cqw .6cqw 1.2cqw 1.2cqw; background: linear-gradient(90deg, #6e6e6e, #fafafa 40%, #8a8a8a); box-shadow: 0 0 0 .35cqw var(--c), 0 5px 8px #000a; } .plg i::after { content: ''; position: absolute; left: 30%; right: 30%; top: -26%; height: 30%; border-radius: .5cqw .5cqw 0 0; background: linear-gradient(90deg, #888, #fff 45%, #999); } .plg:focus-visible i { outline: 3px solid #fff; outline-offset: 3px; }
  .ci { position: relative; z-index: 3; font: 600 max(0.75rem, .95cqw) var(--font-body, 'DM Sans', sans-serif); color: #e8d6c2; }
  @media (max-height: 1000px) { #gravity-neighbours .fl-t { font-size: 0.75rem; line-height: 1.3; } #gravity-neighbours .vch-side { gap: .5rem; } #gravity-neighbours .nx { padding: .15rem .6rem .15rem .15rem; } #gravity-neighbours .next { gap: .3rem; } }
  .chs { display: grid; gap: .5rem; } .chg { display: flex; flex-wrap: wrap; gap: .5rem; } .cb { all: unset; cursor: pointer; border-radius: 50%; transition: transform .2s; } .cb:hover { transform: scale(1.08); } .cb.on :global(.cov) { box-shadow: 0 0 0 3px #C39BFF, 0 0 18px rgba(195,155,255,.7); } .cb:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  /* ---------- Kapitel 3: Spektrumanalyzer ---------- */
  .an { background: linear-gradient(180deg, #17151c, #0b0a0e); border: 2px solid #2b2933; box-shadow: inset 0 0 0 5px #08070a, 0 30px 50px -30px #000; position: relative; }
  .an .cols { position: relative; padding: .6rem; border-radius: 10px; background: linear-gradient(180deg, rgba(120,255,200,.05), transparent 30%), #050508; box-shadow: inset 0 0 0 2px #26252d, inset 0 0 40px rgba(0,0,0,.8); } .an .cols::before { content: ''; position: absolute; left: .6rem; right: .6rem; top: .6rem; bottom: .4rem; pointer-events: none; background: repeating-linear-gradient(to bottom, rgba(255,255,255,.06) 0 1px, transparent 1px 25%); } .an .cols::after { content: ''; white-space: pre; position: absolute; left: .5rem; top: .35rem; bottom: .2rem; display: flex; flex-direction: column; justify-content: space-between; font: 700 0.75rem/1 var(--font-body, 'DM Sans', sans-serif); color: #6d6d7a; pointer-events: none; }
  .an .col i { background: rgba(255,255,255,.018); opacity: 1; box-shadow: none; } .an .col i.lit { background: #C39BFF; opacity: .85; box-shadow: 0 0 5px rgba(195,155,255,.5); } .an .col i.lit.new { background: #F660B9; opacity: 1; box-shadow: 0 0 8px rgba(246,96,185,.8); } .an .col:hover i.lit, .an .col.cur i.lit { opacity: 1; filter: brightness(1.25); }
.sp i:first-child { background: #EBDDFF; }
  .pr { display: grid; gap: .5rem; } .per { gap: .35rem; flex-wrap: nowrap; } .per :global(.tw-btn) { padding: .4rem .6rem; font-size: .8rem; letter-spacing: .04em; }
  .cnt { font: 500 max(0.75rem, 1cqw) var(--font-body, 'DM Sans', sans-serif); color: #cfcfd8; } .cnt strong { display: block; font: 800 clamp(1.2rem, 2.2cqw, 2rem)/1 var(--font-family, 'Syne', sans-serif); color: #fff; }
  .lk :global(.sp i:first-child) { background: #EBDDFF; }
  .an .col i.lit { background: #7a58bb !important; opacity: .8 !important; box-shadow: none !important; } .an .col i.lit.new { background: #EBDDFF !important; opacity: 1 !important; box-shadow: none !important; }
  .an .col:hover i.lit, .an .col.cur i.lit { filter: brightness(1.2); }
  .read em { color: #EBDDFF; } .newl small { color: #D9C3FF; } .leds i.on { background: hsl(calc(262 + var(--k) * 1.4) 80% calc(58% + var(--k) * 1%)); box-shadow: none; }
  .desk::before, .desk::after { display: none; }
.newl small, .read .sm { font-size: .95rem; }
</style>
