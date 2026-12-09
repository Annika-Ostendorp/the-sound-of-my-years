<script>
  import ShapeGlow from '../hardware/ShapeGlow.svelte';
  import Ti from '../hardware/Ti.svelte';
  // WORLD 05 · The Songs That Found Their Way Back. Kapitel 1: Jukebox (Plattenschiene, Teller, Neon-Lebenslinie) · 2: First Spark (Wahltasten) · 3: Invisible Favourites (Plattenregal).
  import { onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import BeatScreen from '../world01/BeatScreen.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import Cover from '../portal/Cover.svelte';
  import { hoverPlay } from '../hardware/hoverPlay.js';
  import SongPreview from '../hardware/SongPreview.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { returning, nameOf, imgOf, coverOf, fmt, pct, monthLabel, dateLabel } from './data.js';

  const tracks = returning.tracks, reel = returning.reel;
  let selId = $state(reel[0]?.trackId ?? tracks[0].track.id);
  const sel = $derived(tracks.find((t) => t.track.id === selId) ?? tracks[0]);
  const selIdx = $derived(tracks.findIndex((t) => t.track.id === selId));
  function monthsBetween(a, b) { const o = []; let [y, m] = a.split('-').map(Number); const [y1, m1] = b.split('-').map(Number); while (y < y1 || (y === y1 && m <= m1)) { o.push(`${y}-${String(m).padStart(2, '0')}`); m++; if (m > 12) { m = 1; y++; } } return o; }
  const life = $derived.by(() => { const d = Object.fromEntries(sel.life); const ms = monthsBetween(sel.life[0][0], sel.life.at(-1)[0]); const mx = Math.max(...sel.life.map((l) => l[1])); const ri = ms.indexOf(sel.returnDate.slice(0, 7)); const li = ms.indexOf(sel.lastBeforeReturn.slice(0, 7)); return { ms, d, mx, ri, li }; });
  const after = $derived(sel.aftermath);
  const story = $derived(after.outcome === 'artist-revival' ? `After it came back, ${after.sameSession} other songs by the artist followed in the same session and ${after.artistTracks14d} different ones within two weeks.` : after.outcome === 'lasting-return' ? `It stayed: listened to on ${sel.returnDays90} different days within 90 days of coming back.` : 'A single visit: it came back, but did not stay.');

  // Auswahl-Schiene & Daten-Walze (landet nicht zufällig, sondern auf dem nächsten Eintrag einer Rangliste)
  let rail, cursor = $state(0), running = $state(false), tm, why = $state(reel[0]?.reason ?? '');
  const scrollTo = (i) => { const el = rail?.children[i]; if (el) rail.scrollTo({ left: el.offsetLeft - rail.clientWidth / 2 + el.clientWidth / 2, behavior: 'smooth' }); };
  const code = (i) => String.fromCharCode(65 + Math.floor(i / 3)) + (i % 3 + 1);
  const gmax = Math.max(...tracks.map((t) => t.gapDays)), gmin = Math.min(...tracks.map((t) => t.gapDays));
  const SP = 30; const spoke = $derived(Math.round((selIdx / Math.max(1, tracks.length - 1)) * (SP - 1)));
  $effect(() => { selIdx; scrollTo(selIdx); });
  function pull() {
    if (running) return; running = true; why = '';
    const target = tracks.findIndex((t) => t.track.id === reel[cursor % reel.length].trackId);
    const steps = tracks.length + ((target - selIdx + tracks.length) % tracks.length); let k = 0, cur = selIdx;
    const go = () => { cur = (cur + 1) % tracks.length; selId = tracks[cur].track.id; k++; if (k < steps) tm = setTimeout(go, 45 + (k / steps) ** 3 * 360); else { running = false; why = reel[cursor % reel.length].reason; cursor += 1; } };
    go();
  }
  onDestroy(() => clearTimeout(tm));
  const go = (n) => { if (running) return; const k = Math.max(0, Math.min(tracks.length - 1, selIdx + n)); if (k !== selIdx) pick(tracks[k].track.id); };
  const digKey = (e) => { if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); go(-1); } };
  let dragX = null, dragAcc = 0;
  const digDown = (e) => { dragX = e.clientX; dragAcc = 0; };
  const digMove = (e) => { if (dragX == null) return; dragAcc += dragX - e.clientX; dragX = e.clientX; const st = Math.trunc(dragAcc / 70); if (st) { go(st); dragAcc -= st * 70; } };
  const digUp = () => (dragX = null);
  const pick = (id) => { if (!running) { selId = id; why = reel.find((r) => r.trackId === id)?.reason ?? ''; } };

  // ---------- First Spark ----------------------------------------------------------------------------------------
  const ST = returning.firstSpark.types;
  const KINDS = [['immediate', 'Love at first listen', 'Three plays in the first week, peak within two months.'], ['slow', 'Slow burners', 'A quiet first month, peak at least three months later.'], ['lasting', 'Long companions', 'Played in four or more different years.']];
  const otherShare = 1 - KINDS.reduce((n, k) => n + ST[k[0]].share, 0);
  const ordered = Object.fromEntries(KINDS.map(([k]) => [k, [...ST[k].examples].sort((a, b) => (a.artistId === 'raye') - (b.artistId === 'raye'))]));
  let ei = $state(0);
  const exOf = (k) => ordered[k][ei % ordered[k].length];
  function curve(e) {
    const ms = monthsBetween(e.life[0][0], e.life.at(-1)[0]), d = Object.fromEntries(e.life), mx = Math.max(...e.life.map((l) => l[1]));
    const pts = ms.map((m, i) => [ms.length > 1 ? (i / (ms.length - 1)) * 300 : 0, 84 - ((d[m] ?? 0) / mx) * 76]);
    const pk = ms.indexOf(e.peak) >= 0 ? ms.indexOf(e.peak) : pts.findIndex((p) => p[1] === Math.min(...pts.map((q) => q[1])));
    const line = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
    return { line, area: `${line} L300 88 L0 88 Z`, px: pts[pk][0], py: pts[pk][1], n: ms.length, pk, span: ms.length > 24 ? `${Math.round(ms.length / 12)} years later` : `${ms.length} months later` };
  }

  // ---------- Invisible favourites ---------------------------------------------------------------------------------
  const inv = returning.invisibleFavourites;
  const lmax = Math.max(...inv.map((s) => s.listens)), lmin = Math.min(...inv.map((s) => s.listens));
  let sh = $state(0);
  const invTotal = inv.reduce((n, x) => n + x.listens, 0);
</script>

<section id="returning" style="--wa:#7FE0B8" aria-label="World 05 · The songs that found their way back">
  <WorldEntrance kind="sleeves"
    eyebrow="WORLD FIVE · REDISCOVERY" numeral="05" title="The songs that" em="found their way back."
    lead="Songs fall silent for years and then return. Others never reach the top and still never leave."
    chips={[{ id: 'returning-arcs', n: '01', label: 'The record crate' }, { id: 'returning-spark', n: '02', label: 'Three kinds of songs' }, { id: 'returning-invisible', n: '03', label: 'Invisible favourites' }]}
    palette={{ a1: '#7FE0B8', a2: '#BFF3DD', a3: '#3FAE86' }} />

  <BeatScreen ask={`Of ${fmt(returning.returnsFound)} songs that went quiet for a year, how many came back and stayed?`} value={returning.strongReturns} line="came back and stayed." em="Which ones?" guess="A handful." colors={['#7FE0B8', '#3FAE86', '#BFF3DD']} bpm={8} />

  <div class="tw-sec flat" style="--a1:#7FE0B8;--a2:#5CCBA0;--a3:#3FAE86">
    <ShapeGlow shape="rays" />

    <!-- 01 JUKEBOX -->
    <div id="returning-arcs" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={1} title="The record crate" center /></div>
        <h3 class="vch-h" use:cinematicReveal>A long silence. <em>Then the return.</em></h3>
        <p class="vch-sub" use:cinematicReveal>{tracks.length} of the {returning.strongReturns} songs that came back after a year of silence, longest silence first. Dig through the crate, or let the data pick one.</p>
      </div>
      <div class="jb" use:cinematicReveal={{ y: 50 }}>
        <div class="dig" role="listbox" tabindex="0" aria-label="Record crate: songs that came back" onkeydown={digKey} onpointerdown={digDown} onpointermove={digMove} onpointerup={digUp} onpointercancel={digUp}>
          <div class="dz" aria-hidden="false">
            {#each tracks as t, i (t.track.id)}
              {@const d = i - selIdx}
              {#if Math.abs(d) <= 5}
                <button class="sl5" class:front={d === 0} tabindex="-1" role="option" aria-selected={d === 0} onclick={() => pick(t.track.id)} aria-label="{t.track.title}, {nameOf(t.track.artistId)}" style="--d:{d};--ad:{Math.abs(d)};--s:{Math.sign(d)}">
                  <Cover src={coverOf(t.track.artistId, t.track.title)} label={nameOf(t.track.artistId)} size="100%" />
                </button>
              {/if}
            {/each}
          </div>
          <div class="cfront"><span>BACK AGAIN</span><b>{selIdx + 1} / {tracks.length}</b></div>
          <div class="dctl"><button onclick={() => go(-1)} aria-label="Previous record" disabled={selIdx === 0}>←</button><span>Swipe or press ← → to dig</span><button onclick={() => go(1)} aria-label="Next record" disabled={selIdx === tracks.length - 1}>→</button></div>
        </div>
        <div class="dt">
          <div class="top"><span class="neon">NOW PLAYING</span><button class="coin" onclick={pull} disabled={running}>{running ? 'searching…' : '● Let the data pick'}</button></div>
          <p class="tw-big">{sel.track.title}</p>
          <p class="tw-note">{nameOf(sel.track.artistId)}</p>
          <SongPreview title={sel.track.title} artist={nameOf(sel.track.artistId)} tone="#7FE0B8" auto />
          <div class="facts"><div><span>First observed</span><b>{dateLabel(sel.firstPlayed)}</b></div><div><span>Silence</span><b>{fmt(sel.gapDays)} days</b><small>{(sel.gapDays / 365).toFixed(1)} years</small></div><div><span>Came back</span><b>{dateLabel(sel.returnDate)}</b></div></div>
          <p class="story">{story}</p>
          {#if why}<p class="why5">★ {why}</p>{/if}
          <div class="tube" role="img" aria-label="Minutes per month for {sel.track.title}: first encounter, silence, return">
            <div class="bars">{#each life.ms as m, i}{@const v = life.d[m] ?? 0}<i class:ret={i >= life.ri} class:gap={i > life.li && i < life.ri} style="height:{v ? Math.max(8, (v / life.mx) * 100) : 0}%"></i>{/each}</div>
            <div class="tl"><span>{monthLabel(sel.life[0][0])}</span><span class="gp"><Ti kind="ff" size=".9em" /> {fmt(sel.gapDays)} days of silence</span><span>{monthLabel(sel.life.at(-1)[0])}</span></div>
          </div>
        </div>
      </div>
      <div class="lkey" aria-label="How to read the crate">
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#7FE0B8"></i><i style="height:1.2rem;background:#7FE0B8"></i></span><span><b>Bar:</b> minutes I played the song in that month. The empty stretch is the silence</span></span>
        <span class="lk"><span><b>First observed</b> means first in my data, which starts in Feb 2018</span></span>
      </div>
    </div>

    <!-- 02 SONG LIVES -->
    <div id="returning-spark" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={2} title="Three kinds of songs" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Some hit at once. <em>Some grow. Some stay.</em></h3>
        <p class="vch-sub" use:cinematicReveal>I sorted the {fmt(returning.firstSpark.total)} songs I played at least eight times by how their story went. The other {pct(otherShare, 0)} fit no pattern, or are the returners from chapter 1.</p>
      </div>
      <div class="sp3" use:cinematicReveal={{ y: 40 }}>
        {#each KINDS as [k, label, rule]}
          {@const e = exOf(k)}
          {@const c = curve(e)}
          <article class="sc">
            <p class="shr"><b>{pct(ST[k].share, 0)}</b> of my songs</p>
            <h4>{label}</h4>
            <p class="rl">{rule}</p>
            <div class="cv">
              <svg viewBox="0 0 300 96" preserveAspectRatio="none" aria-hidden="true"><path d={c.area} fill="url(#cva)" /><path d={c.line} fill="none" stroke="#7FE0B8" stroke-width="2.4" vector-effect="non-scaling-stroke" /><defs><linearGradient id="cva" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FE0B8" stop-opacity=".4" /><stop offset="1" stop-color="#7FE0B8" stop-opacity="0" /></linearGradient></defs></svg>
              <i class="pk" style="left:{(c.px / 300) * 100}%;top:{(c.py / 96) * 100}%"></i>
              <span class="ax l">first listen</span><span class="ax r">{c.span}</span>
            </div>
            <div class="sg"><Cover src={coverOf(e.artistId, e.title)} label={nameOf(e.artistId)} size="clamp(3.6rem, 6.4vh, 5.4rem)" /><p><b>{e.title}</b><small>{nameOf(e.artistId)} · {e.listens} listens</small></p></div>
            <SongPreview title={e.title} artist={nameOf(e.artistId)} tone="#7FE0B8" />
          </article>
        {/each}
      </div>
      <div class="tw-row mid"><button class="tw-btn" onclick={() => (ei += 1)}>Show other songs</button></div>
      <div class="lkey" aria-label="How to read the curves">
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#7FE0B8"></i><i style="height:1.2rem;background:#7FE0B8"></i></span><span><b>Curve:</b> minutes I played the song each month, from its first listen</span></span>
        <span class="lk"><i class="dtl" aria-hidden="true"></i><span><b>Dot:</b> the peak month</span></span>
      </div>
    </div>

  </div>

  <BeatScreen ask="How many listens went to songs that never made a monthly top ten?" value={invTotal} line="listens went to songs that never charted." em="Who were they?" guess="Not many." colors={['#3FAE86', '#5CCBA0', '#BFF3DD']} bpm={7} />

  <div class="tw-sec flat" style="--a1:#7FE0B8;--a2:#5CCBA0;--a3:#3FAE86">
    <ShapeGlow shape="rings" />
    <!-- 03 REGAL -->
    <div id="returning-invisible" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={3} title="Invisible favourites" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Never on top, <em>never gone.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Songs I played 25+ times over at least three years that never made a monthly top ten. Hover a sleeve to hear it.</p>
      </div>
      <div class="vch-split inv-split">
        <div class="pull tw-card vch-side" aria-live="polite">
          <Cover src={coverOf(inv[sh].artistId, inv[sh].title)} label={nameOf(inv[sh].artistId)} size="clamp(7rem, 16vh, 14rem)" />
          <p class="tw-big">{inv[sh].title}</p><p class="tw-note">{nameOf(inv[sh].artistId)}</p>
          <SongPreview title={inv[sh].title} artist={nameOf(inv[sh].artistId)} tone="#7FE0B8" />
          <div class="facts"><div><span>Listens</span><b>{inv[sh].listens}</b></div><div><span>Months</span><b>{inv[sh].months}</b></div><div><span>Years</span><b>{inv[sh].years}</b><small>{inv[sh].from}–{inv[sh].to}</small></div></div>
        </div>
        <div class="crate vch-stage" use:cinematicReveal={{ y: 40 }}>
          {#each inv as s, i}
            <button class="sl" class:on={sh === i} onclick={() => (sh = i)} onmouseenter={() => (sh = i)} use:hoverPlay={{ title: s.title, artist: nameOf(s.artistId) }} aria-label="{s.title}, {nameOf(s.artistId)}, {s.listens} listens">
              <span class="sv" style="--w:{(s.listens - lmin) / Math.max(1, lmax - lmin)}"><Cover src={coverOf(s.artistId, s.title)} label={nameOf(s.artistId)} size="100%" /></span>
              <span class="lb"><i style="width:{(s.listens / lmax) * 100}%"></i><b>{s.listens}×</b></span>
            </button>
          {/each}
        </div>
      </div>
      <div class="lkey" aria-label="How to read the sleeves">
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#7FE0B8"></i><i style="height:1.2rem;background:#7FE0B8"></i></span><span><b>Bar and number:</b> how often I played the song</span></span>
        <span class="lk"><span><b>Worn sleeve:</b> the more listens, the more scuffed it looks</span></span>
      </div>
    </div>
  </div>
  <BeatScreen kicker="Some stay away, some stay forever" line="Songs come back." em="One artist never left." next={{ to: 'raye', label: 'Enter world 06' }} colors={['#7FE0B8', '#a8283e', '#BFF3DD']} bpm={8} />
</section>

<style>
  .info { display: grid; gap: .7rem; align-content: center; } .facts { display: flex; flex-wrap: wrap; gap: .8rem 2.4rem; margin-top: .4rem; } .facts div { display: grid; gap: .1rem; } .facts span { font: 700 clamp(.7rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #B9CFC8; } .facts b { font: 800 clamp(1.4rem, 2.2vw, 2.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .facts small { color: #7FE0B8; font: 600 1rem var(--font-body, 'DM Sans', sans-serif); }
  .story { margin: .4rem 0 0; font: 500 clamp(1.1rem, 1.5vw, 1.7rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #e4f2ec; max-width: 40ch; }
  .btns { display: grid; grid-template-columns: repeat(auto-fit, minmax(clamp(9rem, 12vw, 16rem), 1fr)); gap: 1rem; margin-top: 2rem; }
  .bt { all: unset; box-sizing: border-box; cursor: pointer; position: relative; display: grid; gap: .35rem; justify-items: start; padding: 1.3rem 1.2rem 1.5rem; border-radius: 20px; background: linear-gradient(180deg, #17302b, #0f211e); border: 1px solid rgba(255,255,255,.16); box-shadow: 0 6px 0 #07120f, 0 16px 24px -10px #000; transition: transform .15s, box-shadow .15s, border-color .3s; } .bt:hover { border-color: #7FE0B8; } .bt:active { transform: translateY(5px); box-shadow: 0 1px 0 #07120f; } .bt:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .led { position: absolute; right: 1rem; top: 1rem; width: .9rem; aspect-ratio: 1; border-radius: 50%; background: #2b4a42; } .bt.on .led { background: #5CCBA0; box-shadow: 0 0 14px #5CCBA0, 0 0 30px #5CCBA0; } .bt.on { border-color: #5CCBA0; background: linear-gradient(180deg, #1f4a3d, #12302a); }
  .bt b { font: 800 clamp(2rem, 3.2vw, 4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #fff; } .bl { font: 700 clamp(.9rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #BFF3DD; } .bt small { font: 400 clamp(.78rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #B9CFC8; } .bt i { position: absolute; left: 1.2rem; bottom: .7rem; height: 4px; width: min(calc(100% - 2.4rem), var(--w)); min-width: 6px; border-radius: 4px; background: linear-gradient(90deg, #3FAE86, #5CCBA0); }
  .ex { display: grid; gap: 1rem; margin-top: 1.4rem; } .tk { display: grid; grid-template-columns: auto minmax(0, 1fr) minmax(0, 1.2fr); gap: 1.4rem; align-items: center; } @media (max-width: 900px) { .tk { grid-template-columns: auto 1fr; } .sp { grid-column: 1 / -1; } }
  .sp { display: flex; align-items: end; gap: 2px; height: clamp(4rem, 6vw, 7rem); } .sp i { flex: 1; min-width: 2px; background: linear-gradient(#7FE0B8, #3FAE86); border-radius: 2px 2px 0 0; }
  .shelf { margin-top: 2.4rem; display: grid; gap: 1.4rem; } .spines { display: flex; align-items: end; gap: clamp(.4rem, .8vw, 1rem); height: clamp(16rem, 24vw, 30rem); padding: 0 1rem; }
  .sp2 { all: unset; box-sizing: border-box; cursor: pointer; flex: 1; max-width: 8rem; height: var(--h); border-radius: 6px 6px 0 0; background: linear-gradient(90deg, color-mix(in oklab, var(--c) 70%, #000), var(--c) 40%, color-mix(in oklab, var(--c) 60%, #000)); display: grid; place-items: center; transition: transform .35s cubic-bezier(.3,.8,.2,1), filter .3s; filter: saturate(.7) brightness(.8); box-shadow: inset 0 0 0 1px rgba(255,255,255,.2); } .sp2:hover, .sp2.on { transform: translateY(-1.6rem); filter: none; } .sp2:focus-visible { outline: 3px solid #fff; }
  .sp2 span { writing-mode: vertical-rl; transform: rotate(180deg); font: 700 clamp(.8rem, 1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; text-shadow: 0 1px 4px #000a; max-height: 90%; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; padding: .4rem 0; }
  .board { height: 1.1rem; border-radius: 6px; background: linear-gradient(#5b3a2a, #2a1810); box-shadow: 0 14px 20px -8px #000; margin-top: -1.4rem; }
  .pull { display: flex; gap: 1.4rem; align-items: center; padding: clamp(1.1rem, 2vw, 2rem); }
  /* viewport-chapter overrides */
  .info { gap: .35rem; } .info :global(p) { margin: 0; } .facts b { font-size: clamp(1.2rem, 1.8vw, 2.1rem); } .stage { gap: 1.5rem; } .why { min-height: 0; line-height: 1.2; }
  .spark-split { grid-template-columns: minmax(18rem, 28%) minmax(0, 1fr); min-height: 0; }
  .btns { display: grid; gap: .7rem; margin: 0; grid-template-columns: 1fr; align-content: start; }
  .bt { grid-template-columns: auto 1fr; align-items: center; gap: 1rem; padding: .8rem 1.2rem 1.1rem; justify-items: start; } .bt b { font-size: clamp(1.6rem, 2.6vw, 3rem); } .bl { display: grid; } .bt small { display: block; }
  .ex { display: grid; gap: .8rem; align-content: start; margin: 0; min-height: 0; }
  .rule { margin: 0; font: 500 clamp(1rem, 1.3vw, 1.5rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #e4f2ec; } .rule b { color: #BFF3DD; }
  .tk { grid-template-columns: auto minmax(0, .8fr) minmax(0, 1.4fr); padding: .6rem 1.2rem; gap: 1.2rem; }
  .cv { position: relative; height: clamp(4.4rem, 8vh, 7rem); padding-bottom: 1.3rem; box-sizing: border-box; } .cv svg { width: 100%; height: 100%; display: block; border-bottom: 1px solid rgba(255,255,255,.25); }
  .pk { position: absolute; width: .9rem; height: .9rem; border-radius: 50%; background: #fff; box-shadow: 0 0 0 4px rgba(127,224,184,.4), 0 0 14px #3FAE86; transform: translate(-50%, -50%); } .pk em { position: absolute; left: 50%; bottom: 140%; transform: translateX(-50%); font: 700 .75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: #BFF3DD; font-style: normal; }
  .ax { position: absolute; bottom: 0; font: 600 clamp(.7rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #9FB9B0; } .ax.l { left: 0; } .ax.r { right: 0; }
  .inv-split { grid-template-columns: minmax(17rem, 26%) minmax(0, 1fr); min-height: 0; } .ex.vch-stage, .crate.vch-stage { min-height: 0; flex: none; }
  .pull { display: grid; gap: .8rem; align-content: start; justify-items: start; padding: clamp(1rem, 1.6vw, 1.8rem); }
  .crate { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: clamp(.7rem, 1.4vw, 1.6rem); align-content: center; min-height: 0; }
  .sl { all: unset; box-sizing: border-box; cursor: pointer; display: grid; gap: .45rem; transition: transform .35s cubic-bezier(.3,.8,.2,1), filter .3s; filter: saturate(.75) brightness(.82); transform: perspective(900px) rotateY(-8deg); } .sl :global(.cov) { width: 100%; height: auto; aspect-ratio: 1; }
  .sl:hover, .sl.on { transform: translateY(-.8rem) scale(1.04); filter: none; } .sl.on :global(.cov) { box-shadow: 0 0 0 3px #5CCBA0, 0 0 36px rgba(127,224,184,.6); } .sl:focus-visible { outline: 3px solid #fff; outline-offset: 4px; }
  .lb { position: relative; display: block; height: 1.4rem; border-radius: 6px; background: rgba(255,255,255,.1); overflow: hidden; } .lb i { position: absolute; left: 0; top: 0; bottom: 0; background: linear-gradient(90deg, #3FAE86, #5CCBA0); opacity: .85; } .lb b { position: relative; padding-left: .5rem; font: 700 .85rem/1.4rem var(--font-body, 'DM Sans', sans-serif); color: #fff; }

  /* ---------- Kapitel 2: Chart ---------- */
  .sheet { background: #F8EEE8; color: #1b1030; border-radius: 12px; padding: 0 clamp(1rem, 1.6vw, 2rem) 1rem; border-top: .9rem solid #d9262c; box-shadow: 0 30px 50px -30px #000; align-content: start; }
  .sheet .hd { margin: 0; display: flex; flex-wrap: wrap; gap: .3rem 1.2rem; align-items: baseline; padding: .7rem 0; border-bottom: 3px solid #1b1030; font: 800 clamp(.8rem, 1vw, 1.15rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .14em; } .sheet .hd span { color: #d9262c; } .sheet .hd .cols { margin-left: auto; color: #6b5a7a; letter-spacing: .1em; font-weight: 700; }
  .sheet .rule { color: #3a2a4f; } .sheet .rule b { color: #d9262c; }
  .tk.chart { position: relative; background: transparent; border: 0; border-bottom: 2px solid rgba(27,16,48,.2); border-radius: 0; box-shadow: none; padding: .5rem 0 .5rem clamp(3.4rem, 5vw, 6rem); grid-template-columns: auto minmax(0, .9fr) minmax(0, 1.3fr); } .tk.chart :global(.tw-big) { color: #1b1030; } .tk.chart :global(.tw-note) { color: #5a4a6a; }
  .rk { position: absolute; left: 0; top: 50%; transform: translateY(-50%); font: 800 clamp(2.4rem, 4.4vw, 5.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.06em; color: #1b1030; line-height: 1; }
  .tag { position: absolute; left: clamp(3.4rem, 5vw, 6rem); top: .35rem; font: 800 clamp(.6rem, .72vw, .85rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; color: #fff; background: #d9262c; border-radius: 3px; padding: .1rem .45rem; z-index: 1; } .tag[data-k='slow'], .tag[data-k='lasting'] { background: #2d8aa3; } .tag[data-k='returning'] { background: #2b4a42; } .tk.chart .cv svg path:first-child { opacity: .22; }
  .tk.chart .pk { background: #d9262c; box-shadow: 0 0 0 4px rgba(217,38,44,.25); } .tk.chart .pk em { color: #d9262c; } .tk.chart .ax { color: #6b5a7a; }
  /* ---------- Kapitel 3: abgenutzte Hüllen ---------- */
  .sv { position: relative; display: block; padding: 7%; border-radius: 4px; background: linear-gradient(135deg, #f0e4cf, #cdb996 70%, #b8a27e); box-shadow: 0 10px 18px -8px #000, inset 0 0 0 1px rgba(0,0,0,.15); overflow: hidden; }
  .sv::after { content: ''; position: absolute; inset: 0; pointer-events: none; background: radial-gradient(circle at 50% 50%, transparent 0 63%, rgba(255,255,255,calc(.06 + var(--w) * .55)) 64% 66.5%, rgba(0,0,0,calc(var(--w) * .22)) 67% 69%, transparent 70%), radial-gradient(circle at 92% 6%, rgba(0,0,0,calc(var(--w) * .35)), transparent 14%), repeating-linear-gradient(115deg, transparent 0 9px, rgba(255,255,255,calc(var(--w) * .08)) 9px 10px); mix-blend-mode: normal; }
  .sv::before { content: ''; position: absolute; inset: 0; z-index: 1; pointer-events: none; opacity: calc(var(--w) * .45); background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='2'/%3E%3CfeColorMatrix values='0 0 0 0 .9  0 0 0 0 .85  0 0 0 0 .75  0 0 0 1.6 -.7'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
  @media (max-width: 1000px) { .spark-split, .inv-split { grid-template-columns: 1fr; } .crate { grid-template-columns: repeat(3, 1fr); } .tk { grid-template-columns: auto 1fr; } .cv { grid-column: 1 / -1; } }
  @keyframes spin { to { transform: rotate(360deg); } }
  @media (prefers-reduced-motion: reduce) { .disc.spin { animation: none; } .sp2, .tube i { transition: none; } .arm5, .beam5 { animation: none; } }

  /* ---------- Kapitel 1: Jukebox (Referenz: Wurlitzer-Mechanik, Marshall-Glaskuppel) ---------- */
  .jb { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr); gap: clamp(1.2rem, 2.4vw, 3rem); align-items: center; flex: 1; min-height: 0; }
  .cab5 { container-type: inline-size; position: relative; border-radius: 50cqw 50cqw 2cqw 2cqw / 17cqw 17cqw 2cqw 2cqw; padding: 1.3cqw 1.3cqw 1.5cqw; background: linear-gradient(135deg, #fdfdfd, #8f9aa0 18%, #f2f5f6 35%, #7b868c 55%, #eef2f3 75%, #8a949a); box-shadow: 0 5cqw 6cqw -3cqw #000, 0 0 30px color-mix(in oklab, var(--a2) 35%, transparent); display: grid; gap: .9cqw; }
  .crown { position: relative; height: 10.5cqw; margin: 0 4cqw; border-radius: 40cqw 40cqw 0 0 / 9cqw 9cqw 0 0; overflow: hidden; background: repeating-linear-gradient(45deg, rgba(255,255,255,.4) 0 .25cqw, transparent .25cqw 1.5cqw), repeating-linear-gradient(-45deg, rgba(0,0,0,.18) 0 .25cqw, transparent .25cqw 1.5cqw), linear-gradient(180deg, #62c7b8, #3f9d93); box-shadow: inset 0 0 0 .3cqw rgba(0,0,0,.35); display: grid; place-items: end center; }
  .crown span { margin-bottom: 1.1cqw; font: 800 max(1rem, 2.6cqw) var(--font-family, 'Syne', sans-serif); letter-spacing: .6em; padding-left: .6em; color: #2c1b02; text-shadow: 0 .15cqw 0 rgba(255,255,255,.45); }
  .win { padding: 1.4cqw; border-radius: 3cqw; background: radial-gradient(circle at 30% 30%, #d8955a 0 .5cqw, #8a4a22 .55cqw 1cqw, transparent 1.1cqw) 0 0 / 2.2cqw 2.2cqw, radial-gradient(circle at 70% 70%, #c07a42 0 .5cqw, #6d3517 .55cqw 1cqw, transparent 1.1cqw) 1.1cqw 1.1cqw / 2.2cqw 2.2cqw, #7a3d1c; box-shadow: inset 0 .6cqw 1.6cqw rgba(0,0,0,.55); }
  .mech { position: relative; height: 41cqw; border-radius: 2.4cqw; overflow: hidden; background: linear-gradient(180deg, #f4efe2, #d9d2bd 70%, #b5ac95); box-shadow: inset 0 0 0 .3cqw rgba(0,0,0,.25), inset 0 0 4cqw rgba(0,0,0,.25); }
  .fan { position: absolute; inset: 0; width: 100%; height: 100%; } .armg { transform-box: view-box; transform-origin: 820px 56px; animation: drop .9s cubic-bezier(.3,1.2,.4,1); filter: drop-shadow(0 6px 6px rgba(0,0,0,.35)); }
  .hifi { position: absolute; left: 7cqw; top: 3.6cqw; font: 500 max(1.2rem, 3.4cqw) var(--font-body, 'DM Sans', sans-serif); color: #2f8f93; transform: rotate(-4deg); }
  .rec { position: absolute; left: 50%; top: 54%; width: 31%; aspect-ratio: 1; transform: translate(-50%, -50%); border-radius: 50%; filter: drop-shadow(0 1.2cqw 1.2cqw rgba(0,0,0,.55)); }
  .disc5 { position: absolute; inset: 0; border-radius: 50%; display: grid; place-items: center; background: conic-gradient(from 30deg, rgba(255,255,255,.2), transparent 14%, transparent 50%, rgba(255,255,255,.2) 64%, transparent 78%), repeating-radial-gradient(circle, #05030a 0 .25cqw, #2a1f45 .25cqw .38cqw); } .disc5.spin { animation: spin 5s linear infinite; }
  .lab5 { display: block; width: 36%; aspect-ratio: 1; border-radius: 50%; box-shadow: 0 0 0 .5cqw color-mix(in oklab, var(--c) 75%, #000); }
  .arm5 { position: absolute; right: 10%; top: 6%; width: 28%; height: 36%; transform-origin: 88% 8%; animation: drop .9s cubic-bezier(.3,1.2,.4,1); } .arm5 i { position: absolute; inset: 0; border-radius: 3cqw 8cqw 8cqw 2cqw / 3cqw 8cqw 8cqw 2cqw; border: 1.1cqw solid #fff; border-left-color: transparent; border-bottom-color: transparent; border-top-color: #fff; transform: rotate(18deg); box-shadow: 0 .6cqw .8cqw rgba(0,0,0,.35); }
  @keyframes drop { from { transform: rotate(-24deg); } to { transform: rotate(0); } }
  .beam5 { position: absolute; left: 22%; right: 22%; top: 0; bottom: 30%; background: conic-gradient(from 180deg at 50% 0%, transparent 0 164deg, color-mix(in oklab, var(--c) 40%, #fff) 180deg, transparent 196deg 360deg); opacity: .0; mix-blend-mode: soft-light; pointer-events: none; animation: flash 1.4s ease-out; }
  @keyframes flash { 0% { opacity: .95; } 100% { opacity: 0; } }
  .sel { display: grid; grid-auto-flow: column; grid-template-rows: repeat(3, auto); grid-auto-columns: calc((100% - 3 * .6cqw) / 3.6); gap: .6cqw; overflow-x: auto; padding: 1cqw; border-radius: 1.4cqw; background: linear-gradient(180deg, #4fb1c7, #2d8aa3); box-shadow: inset 0 .4cqw 1cqw rgba(0,0,0,.4); scrollbar-width: thin; scrollbar-color: #fff #2d8aa3; }
  .st { all: unset; box-sizing: border-box; cursor: pointer; display: grid; grid-template-columns: auto minmax(0, 1fr) auto; align-items: center; gap: .8cqw; padding: .55cqw .9cqw; border-radius: .5cqw; background: linear-gradient(180deg, #fbf6e4, #e8dfc0); color: #2a1a0e; box-shadow: 0 .25cqw .4cqw rgba(0,0,0,.35), inset 0 0 0 1px rgba(0,0,0,.15); transition: transform .2s; } .st:hover { transform: translateY(-.2cqw); } .st:focus-visible { outline: 3px solid #fff; outline-offset: 2px; }
  .cd { font: 800 max(.7rem, 1.2cqw) 'Courier New', monospace; color: #fff; background: #2d8aa3; padding: .1cqw .5cqw; border-radius: .3cqw; } .tx { display: grid; line-height: 1.15; min-width: 0; } .tx span { font: 800 max(.72rem, 1.3cqw) var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .tx i { font: 500 max(.66rem, 1.05cqw) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #6b4a3a; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .st em { width: 1.8cqw; height: .4cqw; background: #d9432b; position: relative; } .st em::after { content: ''; position: absolute; right: -.1cqw; top: 50%; border: .6cqw solid transparent; border-left: .9cqw solid #d9432b; border-right: 0; transform: translateY(-50%); }
  .st.on { background: linear-gradient(180deg, #fff1b8, #f0c85a); box-shadow: 0 0 0 .3cqw #3FAE86, 0 0 2cqw #5CCBA0; }
  .dt { display: grid; gap: .55rem; align-content: center; min-width: 0; } .dt :global(p) { margin: 0; }
  .top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: .8rem 1.6rem; padding: .6rem 1.2rem; border-radius: 14px; background: #07120f; border: 1px solid color-mix(in oklab, var(--a2) 50%, transparent); }
  .neon { font: 800 clamp(.8rem, 1vw, 1.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .3em; color: #3FAE86; text-shadow: 0 0 12px #3FAE86, 0 0 28px #3FAE86; }
  .coin { cursor: pointer; font: 700 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: #1b1030; padding: .7rem 1.3rem; border-radius: 999px; border: 0; background: linear-gradient(180deg, #BFF3DD, #5CCBA0); box-shadow: 0 5px 0 #2d7a5c, 0 0 24px rgba(255,148,90,.5); } .coin:disabled { opacity: .6; cursor: wait; } .coin:active { transform: translateY(4px); box-shadow: 0 1px 0 #2d7a5c; } .coin:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .why5 { font: 500 clamp(1.05rem, 1.5vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); color: #7FE0B8; } .dnote { font: 500 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #9FB9B0; }
  .tube { display: grid; gap: .4rem; padding: .8rem 1rem; border-radius: 16px; background: #07120f; border: 1px solid rgba(255,255,255,.12); } .tube .bars { display: flex; align-items: end; gap: 1px; height: clamp(4rem, 8vh, 8rem); } .tube i { flex: 1; min-width: 2px; border-radius: 2px 2px 0 0; background: #2b4a42; transition: height .5s; } .tube i.ret { background: var(--c); } .tube i.gap { background: transparent; }
  .tl { display: flex; justify-content: space-between; font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #9FB9B0; } .gp { color: #7FE0B8; letter-spacing: .14em; text-transform: uppercase; }
  @media (max-width: 1000px) { .jb { grid-template-columns: 1fr; } }
  @media (min-width: 1001px) and (max-height: 1000px) { .tk.chart .cv { height: 9.5rem; min-height: 0; align-self: center; } .tk.chart { padding-top: .25rem; padding-bottom: .25rem; } .tk.chart :global(.tw-big) { font-size: 1.05rem; line-height: 1.1; } .tk.chart :global(.tw-note) { font-size: .75rem; margin: .15rem 0 0; } }
  .dig { position: relative; min-width: 0; height: clamp(24rem, 54vh, 34rem); outline: none; cursor: grab; touch-action: pan-y; user-select: none; display: grid; align-items: end; } .dig:active { cursor: grabbing; } .dig:focus-visible { outline: 2px solid #FFC79A; outline-offset: 6px; border-radius: 1rem; }
  .dz { position: absolute; inset: 0 0 4.2rem; perspective: 1100px; perspective-origin: 50% 40%; overflow: hidden; }
  .sl5 { all: unset; position: absolute; left: 50%; bottom: 3.4rem; width: clamp(8.6rem, 15vw, 13rem); aspect-ratio: 1; margin-left: calc(clamp(8.6rem, 15vw, 13rem) / -2); z-index: calc(20 - var(--ad)); cursor: pointer; transform-origin: 50% 100%; transform: translateX(calc(var(--d) * clamp(2rem, 3.4vw, 3.4rem) + var(--s) * clamp(3rem, 6vw, 5.4rem))) translateZ(calc(var(--ad) * -3.2rem)) rotateY(calc(var(--s) * -52deg)); transition: transform .65s cubic-bezier(.2,.9,.2,1); border-radius: .35rem; box-shadow: 0 1.6rem 2.4rem -1rem #000; overflow: hidden; opacity: calc(1 - var(--ad) * .1); }
  .sl5.front { transform: translateY(-2.6rem) scale(1.18); box-shadow: 0 2.4rem 3.4rem -1rem #000, 0 0 3rem color-mix(in oklab, var(--a2) 40%, transparent); }
  .sl5 :global(img), .sl5 :global(.cov) { border-radius: 0; box-shadow: none; }
  .cfront { position: relative; z-index: 40; display: flex; justify-content: space-between; align-items: center; height: 4.6rem; padding: 0 1.4rem; border-radius: .7rem .7rem 1.4rem 1.4rem; background: linear-gradient(180deg, #17302b, #0f211e); box-shadow: inset 0 1px 0 rgba(255,255,255,.2), 0 1.4rem 2.4rem -1rem #000; border: 1px solid rgba(127,224,184,.35); pointer-events: none; }
  .cfront span { font: 700 .7rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; color: #ffd0a8; } .cfront b { font: 600 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; color: #cdb5d2; }
  .dctl { position: absolute; z-index: 50; left: 0; right: 0; bottom: -3.2rem; display: flex; justify-content: center; align-items: center; gap: 1rem; font: 500 .62rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; } .dctl button { width: 2.4rem; height: 2.4rem; border-radius: 50%; border: 1px solid rgba(127,224,184,.45); background: rgba(255,255,255,.05); color: #f8eee8; cursor: pointer; } .dctl button:disabled { opacity: .3; cursor: default; }
  @media (max-width: 1000px) { .dig { margin-bottom: 3rem; } }
  .dt :global(.spw), .pull :global(.spw) { margin-top: .6rem; }
  /* ---------- Kapitel 2 neu: drei Muster ---------- */
  .sp3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(1rem, 2.4vw, 3rem); width: min(96rem, 100%); margin: 0 auto; }
  .sc { display: grid; gap: .7rem; align-content: start; padding: clamp(1.2rem, 2vw, 2.2rem); border-radius: 22px; background: rgba(255,255,255,.05); border: 1px solid rgba(127,224,184,.25); }
  .sc .shr { margin: 0; font: 600 clamp(1rem, 1.2vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #B9CFC8; } .sc .shr b { font: 800 clamp(2.4rem, 3.6vw, 4.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #7FE0B8; margin-right: .4rem; }
  .sc h4 { margin: 0; font: 800 clamp(1.4rem, 1.9vw, 2.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; color: #fff; } .sc .rl { margin: 0; font: 500 clamp(1rem, 1.15vw, 1.3rem)/1.35 var(--font-body, 'DM Sans', sans-serif); color: #cfe0d9; min-height: 2.7em; }
  .sc .cv { height: clamp(6rem, 12vh, 10rem); margin-top: .6rem; } .sc .pk { background: #fff; box-shadow: 0 0 0 4px rgba(127,224,184,.5), 0 0 14px #7FE0B8; }
  .sg { display: flex; align-items: center; gap: 1rem; margin-top: .4rem; } .sg p { margin: 0; display: grid; gap: .1rem; min-width: 0; } .sg b { font: 700 clamp(1.05rem, 1.3vw, 1.5rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .sg small { font: 400 clamp(.9rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #B9CFC8; }
  .tw-row.mid { display: flex; justify-content: center; margin: clamp(.8rem, 2vh, 1.6rem) 0 .4rem; }
  .dtl { display: inline-block; width: .9rem; height: .9rem; border-radius: 50%; background: #fff; box-shadow: 0 0 0 4px rgba(127,224,184,.5); flex: none; }
  .tube i.ret { background: #7FE0B8; }
</style>
