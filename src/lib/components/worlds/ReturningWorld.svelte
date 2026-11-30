<script>
  // WORLD 05 · The Songs That Found Their Way Back. Kapitel 1: Jukebox (Plattenschiene, Teller, Neon-Lebenslinie) · 2: First Spark (Wahltasten) · 3: Invisible Favourites (Plattenregal).
  import { onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { returning, nameOf, imgOf, coverOf, fmt, pct, monthLabel, dateLabel } from './data.js';

  const tracks = returning.tracks, reel = returning.reel;
  const OUT = { 'artist-revival': { c: '#F660B9', l: 'The whole artist came back' }, 'lasting-return': { c: '#FF945A', l: 'It stayed for weeks' }, 'single-return': { c: '#C39BFF', l: 'A single visit' } };
  let selId = $state(reel[0]?.trackId ?? tracks[0].track.id);
  const sel = $derived(tracks.find((t) => t.track.id === selId) ?? tracks[0]);
  const selIdx = $derived(tracks.findIndex((t) => t.track.id === selId));
  const out = $derived(OUT[sel.aftermath.outcome]);
  function monthsBetween(a, b) { const o = []; let [y, m] = a.split('-').map(Number); const [y1, m1] = b.split('-').map(Number); while (y < y1 || (y === y1 && m <= m1)) { o.push(`${y}-${String(m).padStart(2, '0')}`); m++; if (m > 12) { m = 1; y++; } } return o; }
  const life = $derived.by(() => { const d = Object.fromEntries(sel.life); const ms = monthsBetween(sel.life[0][0], sel.life.at(-1)[0]); const mx = Math.max(...sel.life.map((l) => l[1])); const ri = ms.indexOf(sel.returnDate.slice(0, 7)); const li = ms.indexOf(sel.lastBeforeReturn.slice(0, 7)); return { ms, d, mx, ri, li }; });
  const after = $derived(sel.aftermath);
  const story = $derived(after.outcome === 'artist-revival' ? `After it came back, ${after.sameSession} other songs by the artist followed in the same session and ${after.artistTracks14d} different ones within two weeks.` : after.outcome === 'lasting-return' ? `It stayed: listened to on ${sel.returnDays90} different days within 90 days of coming back.` : 'A single visit: it came back, but did not stay.');

  // Auswahl-Schiene & Daten-Walze (landet nicht zufällig, sondern auf dem nächsten Eintrag einer Rangliste)
  let rail, cursor = $state(0), running = $state(false), tm, why = $state(reel[0]?.reason ?? '');
  const scrollTo = (i) => { const el = rail?.children[i]; if (el) rail.scrollTo({ left: el.offsetLeft - rail.clientWidth / 2 + el.clientWidth / 2, behavior: 'smooth' }); };
  $effect(() => { selIdx; scrollTo(selIdx); });
  function pull() {
    if (running) return; running = true; why = '';
    const target = tracks.findIndex((t) => t.track.id === reel[cursor % reel.length].trackId);
    const steps = tracks.length + ((target - selIdx + tracks.length) % tracks.length); let k = 0, cur = selIdx;
    const go = () => { cur = (cur + 1) % tracks.length; selId = tracks[cur].track.id; k++; if (k < steps) tm = setTimeout(go, 45 + (k / steps) ** 3 * 360); else { running = false; why = reel[cursor % reel.length].reason; cursor += 1; } };
    go();
  }
  onDestroy(() => clearTimeout(tm));
  const pick = (id) => { if (!running) { selId = id; why = reel.find((r) => r.trackId === id)?.reason ?? ''; } };

  // ---------- First Spark ----------------------------------------------------------------------------------------
  const KINDS = [['immediate', 'Immediate favourites', 'Loved within a week'], ['slow', 'Slow burners', 'Peaked months after the first listen'], ['lasting', 'Long companions', 'Heard in four or more years'], ['returning', 'Returners', 'Went quiet, then came back'], ['other', 'Everything else', 'No clear pattern']];
  const ST = returning.firstSpark.types;
  let kind = $state('immediate');
  const RULE = { immediate: 'Three or more listens in the first week, and the peak within the first two months.', slow: 'A quiet first month, then the peak at least three months after the first listen.', lasting: 'Listened to in four or more different years.', returning: 'A silence of a year or more, then at least three listening days within 90 days.', other: 'None of the other patterns fits clearly.' };
  const examples = $derived(ST[kind].examples.slice(0, 3));
  function curve(e) {
    const ms = monthsBetween(e.life[0][0], e.life.at(-1)[0]), d = Object.fromEntries(e.life), mx = Math.max(...e.life.map((l) => l[1]));
    const pts = ms.map((m, i) => [ms.length > 1 ? (i / (ms.length - 1)) * 300 : 0, 84 - ((d[m] ?? 0) / mx) * 76]);
    const pk = ms.indexOf(e.peak) >= 0 ? ms.indexOf(e.peak) : pts.findIndex((p) => p[1] === Math.min(...pts.map((q) => q[1])));
    const line = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
    return { line, area: `${line} L300 88 L0 88 Z`, px: pts[pk][0], py: pts[pk][1], n: ms.length, pk };
  }

  // ---------- Invisible favourites ---------------------------------------------------------------------------------
  const inv = returning.invisibleFavourites;
  const lmax = Math.max(...inv.map((s) => s.listens));
  let sh = $state(0);
</script>

<section id="returning" aria-label="World 05 · The songs that found their way back">
  <WorldEntrance kind="jukebox"
    eyebrow="WORLD FIVE · REDISCOVERY" numeral="05" title="The songs that" em="found their way back."
    lead="Some songs disappear for years. Then, suddenly, someone presses their button again."
    chips={[{ id: 'returning-arcs', n: '01', label: 'The jukebox' }, { id: 'returning-spark', n: '02', label: 'The first spark' }, { id: 'returning-invisible', n: '03', label: 'Invisible favourites' }]}
    palette={{ a1: '#FFB98E', a2: '#FF945A', a3: '#F660B9' }} />

  <div class="tw-sec flat" style="--a1:#FFB98E;--a2:#FF945A;--a3:#F660B9">
    <div class="tw-glow"></div>

    <!-- 01 JUKEBOX -->
    <div id="returning-arcs" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={1} total={3} title="The jukebox" /></div>
          <h3 class="vch-h" use:cinematicReveal>A long silence. <em>Then the return.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Which songs vanished for a year, then came back?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>{fmt(returning.returnsFound)} songs</b> went quiet for 365+ days. These {tracks.length} came back loudest.</span></li>
          <li><span><b>Pick a record</b> from the rail, or press <b>Let the data pick</b>.</span></li>
          <li><span>The bars at the bottom are <b>minutes per month</b>: first encounter, the gap, the return.</span></li>
        </ol>
      </div>
      <div class="juke" use:cinematicReveal={{ y: 50 }}>
        <div class="top"><span class="neon">NOW PLAYING</span><span class="np"><b>{sel.track.title}</b> · {nameOf(sel.track.artistId)}</span><button class="coin" onclick={pull} disabled={running}>{running ? 'searching…' : '● Let the data pick'}</button></div>
        <div class="rail" bind:this={rail} role="listbox" aria-label="Returning songs">
          {#each tracks as t (t.track.id)}
            <button class="rc" class:on={t.track.id === selId} role="option" aria-selected={t.track.id === selId} onclick={() => pick(t.track.id)} aria-label="{t.track.title}, {nameOf(t.track.artistId)}">
              <span class="vin"><Cover src={coverOf(t.track.artistId, t.track.title)} label={nameOf(t.track.artistId)} round size="46%" /></span>
              <span class="rt">{t.track.title}</span>
            </button>
          {/each}
        </div>
        {#if why}<p class="why">★ {why}</p>{:else}<p class="why">&nbsp;</p>{/if}
        <div class="stage">
          <div class="plat"><div class="disc" class:spin={true} style="--c:{out.c}"><span class="lab"><Cover src={coverOf(sel.track.artistId, sel.track.title)} label={nameOf(sel.track.artistId)} round size="100%" /></span></div><i class="tone"></i></div>
          <div class="info">
            <p class="tw-over" style="color:{out.c}">{out.l}</p>
            <p class="tw-big">{sel.track.title}</p>
            <p class="tw-note">{nameOf(sel.track.artistId)}</p>
            <div class="facts"><div><span>First observed</span><b>{dateLabel(sel.firstPlayed)}</b></div><div><span>Silence</span><b>{fmt(sel.gapDays)} days</b><small>{(sel.gapDays / 365).toFixed(1)} years</small></div><div><span>Came back</span><b>{dateLabel(sel.returnDate)}</b></div></div>
            <p class="story">{story}</p>
          </div>
        </div>
        <div class="tube" role="img" aria-label="Minutes per month for {sel.track.title}: first encounter, silence, return">
          <div class="bars">{#each life.ms as m, i}{@const v = life.d[m] ?? 0}<i class:ret={i >= life.ri} class:gap={i > life.li && i < life.ri} style="height:{v ? Math.max(8, (v / life.mx) * 100) : 0}%;--c:{out.c}"></i>{/each}</div>
          <div class="tl"><span>{monthLabel(sel.life[0][0])}</span><span class="gp">⏩ {fmt(sel.gapDays)} days of silence</span><span>{monthLabel(sel.life.at(-1)[0])}</span></div>
        </div>
      </div>
      <p class="tw-note foot">A recorded gap is not proof that a song was forgotten. First observed is not first ever heard.</p>
    </div>

    <!-- 02 SPARK -->
    <div id="returning-spark" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={2} total={3} title="The first spark" /></div>
          <h3 class="vch-h" use:cinematicReveal>How does a song <em>begin?</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Do songs hit me at once, or grow on me slowly?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>Press a button.</b> Each one is a way a song enters my life, counted over {fmt(returning.firstSpark.total)} songs with 8+ listens.</span></li>
          <li><span>Each <b>curve</b> shows one song: minutes per month, from the first listen (left) to today (right).</span></li>
          <li><span>The <b>dot</b> marks the peak month. Early dot: love at first listen. Late dot: a slow burner.</span></li>
        </ol>
      </div>
      <div class="vch-split spark-split">
        <div class="btns vch-side" use:cinematicReveal={{ y: 40 }}>
          {#each KINDS as [k, l, d]}
            <button class="bt" class:on={kind === k} onclick={() => (kind = k)} aria-pressed={kind === k}>
              <span class="led"></span><b>{fmt(ST[k].count)}</b><span class="bl">{l}<small>{d}</small></span><i style="--w:{ST[k].share * 100}%"></i>
            </button>
          {/each}
        </div>
        <div class="vch-stage ex">
          <p class="rule"><b>{KINDS.find((x) => x[0] === kind)[1]} · {pct(ST[kind].share, 0)} of songs.</b> {RULE[kind]}</p>
          {#each examples as e (kind + e.title)}
            {@const c = curve(e)}
            <article class="tk tw-card">
              <Cover src={coverOf(e.artistId, e.title)} label={nameOf(e.artistId)} size="clamp(4rem, 7vh, 6.4rem)" />
              <div><p class="tw-big">{e.title}</p><p class="tw-note">{nameOf(e.artistId)} · {e.listens} listens · {fmt(e.minutes)} min</p><p class="tw-note">First listen {monthLabel(e.life[0][0])} · peak {monthLabel(e.peak)}</p></div>
              <div class="cv">
                <svg viewBox="0 0 300 96" preserveAspectRatio="none" aria-hidden="true"><path d={c.area} fill="url(#cva)" /><path d={c.line} fill="none" stroke="#FFB98E" stroke-width="2" vector-effect="non-scaling-stroke" /><defs><linearGradient id="cva" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F660B9" stop-opacity=".55" /><stop offset="1" stop-color="#F660B9" stop-opacity="0" /></linearGradient></defs></svg>
                <i class="pk" style="left:{(c.px / 300) * 100}%;top:{(c.py / 96) * 100}%"><em>peak</em></i>
                <span class="ax l">first listen</span><span class="ax r">{c.n} months later</span>
              </div>
            </article>
          {/each}
        </div>
      </div>
    </div>

    <!-- 03 REGAL -->
    <div id="returning-invisible" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={3} total={3} title="Invisible favourites" /></div>
          <h3 class="vch-h" use:cinematicReveal>Never on top, <em>never gone.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Which songs stayed with me for years without ever being a hit?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span>Each sleeve is a song with <b>25+ listens</b> over at least three years that never made a monthly top ten.</span></li>
          <li><span><b>Hover or click a sleeve</b> to pull it out of the shelf and read its numbers.</span></li>
        </ol>
      </div>
      <div class="vch-split inv-split">
        <div class="pull tw-card vch-side" aria-live="polite">
          <Cover src={coverOf(inv[sh].artistId, inv[sh].title)} label={nameOf(inv[sh].artistId)} size="clamp(7rem, 16vh, 14rem)" />
          <p class="tw-big">{inv[sh].title}</p><p class="tw-note">{nameOf(inv[sh].artistId)}</p>
          <div class="facts"><div><span>Listens</span><b>{inv[sh].listens}</b></div><div><span>Months</span><b>{inv[sh].months}</b></div><div><span>Years</span><b>{inv[sh].years}</b><small>{inv[sh].from}–{inv[sh].to}</small></div></div>
        </div>
        <div class="crate vch-stage" use:cinematicReveal={{ y: 40 }}>
          {#each inv as s, i}
            <button class="sl" class:on={sh === i} onclick={() => (sh = i)} onmouseenter={() => (sh = i)} aria-label="{s.title}, {nameOf(s.artistId)}, {s.listens} listens">
              <Cover src={coverOf(s.artistId, s.title)} label={nameOf(s.artistId)} size="100%" />
              <span class="lb"><i style="width:{(s.listens / lmax) * 100}%"></i><b>{s.listens}×</b></span>
            </button>
          {/each}
        </div>
      </div>
      <p class="tw-note foot">{returning.invisibleDefinition} The bar under each sleeve shows its listens.</p>
    </div>
  </div>
</section>

<style>
  .juke { position: relative; margin-top: 2.6rem; padding: clamp(1.2rem, 2.4vw, 2.6rem); border-radius: 36px 36px 22px 22px; background: linear-gradient(180deg, rgba(246,96,185,.14), rgba(16,11,30,.9) 30%), #140c22; border: 3px solid var(--a1); box-shadow: 0 0 30px color-mix(in oklab, var(--a1) 55%, transparent), inset 0 0 60px color-mix(in oklab, var(--a2) 22%, transparent), 0 50px 90px -40px #000; display: grid; gap: 1.2rem; }
  .top { display: flex; flex-wrap: wrap; align-items: center; gap: .8rem 1.6rem; padding: .8rem 1.4rem; border-radius: 14px; background: #0b0713; border: 1px solid color-mix(in oklab, var(--a2) 50%, transparent); }
  .neon { font: 800 clamp(.8rem, 1vw, 1.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .3em; color: #F660B9; text-shadow: 0 0 12px #F660B9, 0 0 28px #F660B9; } .np { flex: 1; min-width: 12rem; font: 500 clamp(1.05rem, 1.5vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); color: #ffe3d0; } .np b { color: #fff; }
  .coin { cursor: pointer; font: 700 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: #1b1030; padding: .8rem 1.4rem; border-radius: 999px; border: 0; background: linear-gradient(180deg, #FFD0A8, #FF945A); box-shadow: 0 5px 0 #8a4a2a, 0 0 24px rgba(255,148,90,.5); transition: transform .12s, box-shadow .12s; } .coin:active:not(:disabled) { transform: translateY(4px); box-shadow: 0 1px 0 #8a4a2a; } .coin:disabled { opacity: .7; } .coin:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .rail { display: flex; gap: clamp(.6rem, 1.2vw, 1.4rem); overflow-x: auto; padding: 1.4rem .6rem 1rem; scrollbar-width: thin; scrollbar-color: #FF945A #1a1230; border-radius: 16px; background: rgba(0,0,0,.28); }
  .rc { all: unset; box-sizing: border-box; cursor: pointer; flex: none; width: clamp(7rem, 9vw, 11rem); display: grid; gap: .5rem; justify-items: center; opacity: .6; transition: opacity .3s, transform .3s; } .rc:hover { opacity: 1; } .rc.on { opacity: 1; transform: translateY(-8px) scale(1.06); } .rc:focus-visible .vin { outline: 3px solid #fff; outline-offset: 4px; }
  .vin { width: 100%; aspect-ratio: 1; border-radius: 50%; display: grid; place-items: center; background: repeating-radial-gradient(circle, #0b0716 0 3px, #1d1432 3px 4px); box-shadow: 0 10px 18px -8px #000; } .rc.on .vin { box-shadow: 0 0 0 3px #FF945A, 0 0 36px #FF945A; }
  .rt { font: 600 clamp(.72rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); text-align: center; line-height: 1.15; color: #f5e9f7; max-height: 2.4em; overflow: hidden; }
  .why { margin: 0; font: italic 400 clamp(1.1rem, 1.6vw, 1.8rem) var(--font-editorial, 'Instrument Serif', serif); color: #FFB98E; min-height: 1.4em; }
  .stage { display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 1.2fr); gap: clamp(1rem, 3vw, 3rem); align-items: center; } @media (max-width: 900px) { .stage { grid-template-columns: 1fr; } }
  .plat { position: relative; width: min(100%, clamp(16rem, 28vw, 34rem)); aspect-ratio: 1; margin: 0 auto; border-radius: 50%; background: #1d1432; box-shadow: 0 0 0 .6rem #261b40, 0 40px 60px -20px #000; display: grid; place-items: center; }
  .disc { width: 94%; aspect-ratio: 1; border-radius: 50%; display: grid; place-items: center; background: conic-gradient(from 30deg, rgba(255,255,255,.16), transparent 14%, transparent 50%, rgba(255,255,255,.16) 64%, transparent 78%), repeating-radial-gradient(circle, #05030a 0 3px, #2a1f45 3px 4px), conic-gradient(from 0deg, transparent, color-mix(in oklab, var(--c) 50%, transparent), transparent 40%); box-shadow: 0 0 60px color-mix(in oklab, var(--c) 40%, transparent); } .disc.spin { animation: spin 5s linear infinite; }
  .lab { display: block; width: 54%; aspect-ratio: 1; box-shadow: 0 0 0 5px color-mix(in oklab, var(--c) 70%, #000); border-radius: 50%; }
  .tone { position: absolute; right: -4%; top: 4%; width: 9px; height: 50%; background: linear-gradient(#e8dff0, #8c7fae); border-radius: 6px; transform-origin: top; transform: rotate(28deg); box-shadow: 0 6px 10px #0008; }
  .info { display: grid; gap: .7rem; align-content: center; } .facts { display: flex; flex-wrap: wrap; gap: .8rem 2.4rem; margin-top: .4rem; } .facts div { display: grid; gap: .1rem; } .facts span { font: 700 clamp(.7rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #CDB5D2; } .facts b { font: 800 clamp(1.4rem, 2.2vw, 2.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .facts small { color: #FFB98E; font: 600 1rem var(--font-body, 'DM Sans', sans-serif); }
  .story { margin: .4rem 0 0; font: 400 clamp(1.1rem, 1.5vw, 1.7rem)/1.3 var(--font-editorial, 'Instrument Serif', serif); color: #f0dde8; max-width: 40ch; }
  .tube { display: grid; gap: .5rem; padding: 1rem 1.2rem; border-radius: 16px; background: #0b0713; border: 1px solid rgba(255,255,255,.12); } .tube .bars { display: flex; align-items: end; gap: 1px; height: clamp(7rem, 10vw, 12rem); } .tube i { flex: 1; min-width: 2px; border-radius: 2px 2px 0 0; background: #6a4ba8; transition: height .6s; } .tube i.ret { background: var(--c); box-shadow: 0 0 10px var(--c); } .tube i.gap { background: transparent; }
  .tl { display: flex; justify-content: space-between; font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; } .gp { color: #FFB98E; letter-spacing: .14em; text-transform: uppercase; }
  .btns { display: grid; grid-template-columns: repeat(auto-fit, minmax(clamp(9rem, 12vw, 16rem), 1fr)); gap: 1rem; margin-top: 2rem; }
  .bt { all: unset; box-sizing: border-box; cursor: pointer; position: relative; display: grid; gap: .35rem; justify-items: start; padding: 1.3rem 1.2rem 1.5rem; border-radius: 20px; background: linear-gradient(180deg, #2c2148, #1a1230); border: 1px solid rgba(255,255,255,.16); box-shadow: 0 6px 0 #0b0716, 0 16px 24px -10px #000; transition: transform .15s, box-shadow .15s, border-color .3s; } .bt:hover { border-color: #FFB98E; } .bt:active { transform: translateY(5px); box-shadow: 0 1px 0 #0b0716; } .bt:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .led { position: absolute; right: 1rem; top: 1rem; width: .9rem; aspect-ratio: 1; border-radius: 50%; background: #3a2d5c; } .bt.on .led { background: #FF945A; box-shadow: 0 0 14px #FF945A, 0 0 30px #FF945A; } .bt.on { border-color: #FF945A; background: linear-gradient(180deg, #4a2c3c, #261629); }
  .bt b { font: 800 clamp(2rem, 3.2vw, 4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #fff; } .bl { font: 700 clamp(.9rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #FFD0A8; } .bt small { font: 400 clamp(.78rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; } .bt i { position: absolute; left: 1.2rem; bottom: .7rem; height: 4px; width: min(calc(100% - 2.4rem), var(--w)); min-width: 6px; border-radius: 4px; background: linear-gradient(90deg, #F660B9, #FF945A); }
  .ex { display: grid; gap: 1rem; margin-top: 1.4rem; } .tk { display: grid; grid-template-columns: auto minmax(0, 1fr) minmax(0, 1.2fr); gap: 1.4rem; align-items: center; } @media (max-width: 900px) { .tk { grid-template-columns: auto 1fr; } .sp { grid-column: 1 / -1; } }
  .sp { display: flex; align-items: end; gap: 2px; height: clamp(4rem, 6vw, 7rem); } .sp i { flex: 1; min-width: 2px; background: linear-gradient(#FFB98E, #F660B9); border-radius: 2px 2px 0 0; }
  .shelf { margin-top: 2.4rem; display: grid; gap: 1.4rem; } .spines { display: flex; align-items: end; gap: clamp(.4rem, .8vw, 1rem); height: clamp(16rem, 24vw, 30rem); padding: 0 1rem; }
  .sp2 { all: unset; box-sizing: border-box; cursor: pointer; flex: 1; max-width: 8rem; height: var(--h); border-radius: 6px 6px 0 0; background: linear-gradient(90deg, color-mix(in oklab, var(--c) 70%, #000), var(--c) 40%, color-mix(in oklab, var(--c) 60%, #000)); display: grid; place-items: center; transition: transform .35s cubic-bezier(.3,.8,.2,1), filter .3s; filter: saturate(.7) brightness(.8); box-shadow: inset 0 0 0 1px rgba(255,255,255,.2); } .sp2:hover, .sp2.on { transform: translateY(-1.6rem); filter: none; } .sp2:focus-visible { outline: 3px solid #fff; }
  .sp2 span { writing-mode: vertical-rl; transform: rotate(180deg); font: 700 clamp(.8rem, 1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; text-shadow: 0 1px 4px #000a; max-height: 90%; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; padding: .4rem 0; }
  .board { height: 1.1rem; border-radius: 6px; background: linear-gradient(#5b3a2a, #2a1810); box-shadow: 0 14px 20px -8px #000; margin-top: -1.4rem; }
  .pull { display: flex; gap: 1.4rem; align-items: center; padding: clamp(1.1rem, 2vw, 2rem); }
  /* viewport-chapter overrides */
  .info { gap: .35rem; } .info :global(p) { margin: 0; } .facts b { font-size: clamp(1.2rem, 1.8vw, 2.1rem); } .stage { gap: 1.5rem; } .why { min-height: 0; line-height: 1.2; }
  .juke { margin-top: 0; padding: clamp(.8rem, 1.4vw, 1.6rem); gap: .7rem; flex: 1; }
  .rail { padding: 1rem .6rem .6rem; } .rc { width: clamp(5.4rem, 6.4vw, 8.4rem); }
  .plat { width: min(100%, 20.5vh); }
  .tube .bars { height: clamp(3.5rem, 5.2vh, 7rem); }
  .spark-split { grid-template-columns: minmax(18rem, 28%) minmax(0, 1fr); min-height: 0; }
  .btns { display: grid; gap: .7rem; margin: 0; grid-template-columns: 1fr; align-content: start; }
  .bt { grid-template-columns: auto 1fr; align-items: center; gap: 1rem; padding: .8rem 1.2rem 1.1rem; justify-items: start; } .bt b { font-size: clamp(1.6rem, 2.6vw, 3rem); } .bl { display: grid; } .bt small { display: block; }
  .ex { display: grid; gap: .8rem; align-content: start; margin: 0; min-height: 0; }
  .rule { margin: 0; font: 500 clamp(1rem, 1.3vw, 1.5rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #EBD9EA; } .rule b { color: #FFD0A8; }
  .tk { grid-template-columns: auto minmax(0, .8fr) minmax(0, 1.4fr); padding: .6rem 1.2rem; gap: 1.2rem; }
  .cv { position: relative; height: clamp(4.4rem, 8vh, 7rem); padding-bottom: 1.3rem; box-sizing: border-box; } .cv svg { width: 100%; height: 100%; display: block; border-bottom: 1px solid rgba(255,255,255,.25); }
  .pk { position: absolute; width: .9rem; height: .9rem; border-radius: 50%; background: #fff; box-shadow: 0 0 0 4px rgba(246,96,185,.5), 0 0 14px #F660B9; transform: translate(-50%, -50%); } .pk em { position: absolute; left: 50%; bottom: 140%; transform: translateX(-50%); font: 700 .75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: #FFD0A8; font-style: normal; }
  .ax { position: absolute; bottom: 0; font: 600 clamp(.7rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; } .ax.l { left: 0; } .ax.r { right: 0; }
  .inv-split { grid-template-columns: minmax(17rem, 26%) minmax(0, 1fr); min-height: 0; } .ex.vch-stage, .crate.vch-stage { min-height: 0; flex: none; }
  .pull { display: grid; gap: .8rem; align-content: start; justify-items: start; padding: clamp(1rem, 1.6vw, 1.8rem); }
  .crate { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: clamp(.7rem, 1.4vw, 1.6rem); align-content: center; min-height: 0; }
  .sl { all: unset; box-sizing: border-box; cursor: pointer; display: grid; gap: .45rem; transition: transform .35s cubic-bezier(.3,.8,.2,1), filter .3s; filter: saturate(.75) brightness(.82); transform: perspective(900px) rotateY(-8deg); } .sl :global(.cov) { width: 100%; height: auto; aspect-ratio: 1; }
  .sl:hover, .sl.on { transform: translateY(-.8rem) scale(1.04); filter: none; } .sl.on :global(.cov) { box-shadow: 0 0 0 3px #FF945A, 0 0 36px rgba(255,148,90,.7); } .sl:focus-visible { outline: 3px solid #fff; outline-offset: 4px; }
  .lb { position: relative; display: block; height: 1.4rem; border-radius: 6px; background: rgba(255,255,255,.1); overflow: hidden; } .lb i { position: absolute; left: 0; top: 0; bottom: 0; background: linear-gradient(90deg, #F660B9, #FF945A); opacity: .85; } .lb b { position: relative; padding-left: .5rem; font: 700 .85rem/1.4rem var(--font-body, 'DM Sans', sans-serif); color: #fff; }
  @media (max-width: 1000px) { .spark-split, .inv-split { grid-template-columns: 1fr; } .crate { grid-template-columns: repeat(3, 1fr); } .tk { grid-template-columns: auto 1fr; } .cv { grid-column: 1 / -1; } }
  @keyframes spin { to { transform: rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .disc.spin { animation: none; } .rc, .sp2, .tube i { transition: none; } }
</style>
