<script>
  import Ti from '../../hardware/Ti.svelte';
  // WORLD 05 · The Songs That Found Their Way Back. Kapitel 1: Jukebox (Plattenschiene, Teller, Neon-Lebenslinie) · 2: First Spark (Wahltasten) · 3: Invisible Favourites (Plattenregal).
  import { onDestroy } from 'svelte';
  import { fly, fade } from 'svelte/transition';
  import WorldEntrance from '../../shared/WorldEntrance.svelte';
  import BeatScreen from '../../shared/BeatScreen.svelte';
  import ChapterMark from '../../shared/ChapterMark.svelte';
  import Cover from '../../portal/Cover.svelte';
  import { hoverPlay } from '../../hardware/hoverPlay.js';
  import SongPreview from '../../hardware/SongPreview.svelte';
  import { setSound } from '../../hardware/soundFx.js';
  import { cinematicReveal } from '../../../motion/cinematicReveal.js';
  import pickFile from '../../../data/worlds/spark_picker.json';
  import monthTop from '../../../data/worlds/month_top10.json';
  import { returning, nameOf, imgOf, coverOf, fmt, pct, monthLabel, dateLabel } from '../../shared/data.js';

  const tracks = returning.tracks, reel = returning.reel;
  let selId = $state(reel[0]?.trackId ?? tracks[0].track.id);
  const sel = $derived(tracks.find((t) => t.track.id === selId) ?? tracks[0]);
  const selIdx = $derived(tracks.findIndex((t) => t.track.id === selId));
  function monthsBetween(a, b) { const o = []; let [y, m] = a.split('-').map(Number); const [y1, m1] = b.split('-').map(Number); while (y < y1 || (y === y1 && m <= m1)) { o.push(`${y}-${String(m).padStart(2, '0')}`); m++; if (m > 12) { m = 1; y++; } } return o; }
  const life = $derived.by(() => { const d = Object.fromEntries(sel.life); const ms = monthsBetween(sel.life[0][0], sel.life.at(-1)[0]); const mx = Math.max(...sel.life.map((l) => l[1])); const ri = ms.indexOf(sel.returnDate.slice(0, 7)); const li = ms.indexOf(sel.lastBeforeReturn.slice(0, 7)); return { ms, d, mx, ri, li }; });
  const after = $derived(sel.aftermath);
  const artistName = $derived(nameOf(sel.track.artistId));
  const ev = $derived(after.outcome === 'artist-revival'
    ? { h: 'The whole artist came back', t: `${after.artistTracks14d} other ${artistName} songs in the two weeks after the return${after.sameSession ? `, ${after.sameSession} of them in the very same session` : ''}.`, dots: true }
    : after.outcome === 'lasting-return'
      ? { h: 'It came back and stayed', t: `I played it again on ${sel.returnDays90} different days within 90 days.`, dots: false }
      : { h: 'A short visit', t: `It came back, but I did not keep playing it.`, dots: false });

  // Auswahl-Schiene & Daten-Walze (landet nicht zufällig, sondern auf dem nächsten Eintrag einer Rangliste)
  let rail, cursor = $state(0), running = $state(false), tm;
  const scrollTo = (i) => { const el = rail?.children[i]; if (el) rail.scrollTo({ left: el.offsetLeft - rail.clientWidth / 2 + el.clientWidth / 2, behavior: 'smooth' }); };
  const code = (i) => String.fromCharCode(65 + Math.floor(i / 3)) + (i % 3 + 1);
  const gmax = Math.max(...tracks.map((t) => t.gapDays)), gmin = Math.min(...tracks.map((t) => t.gapDays));
  const SP = 30; const spoke = $derived(Math.round((selIdx / Math.max(1, tracks.length - 1)) * (SP - 1)));
  $effect(() => { selIdx; scrollTo(selIdx); });
  function pull() {
    if (running) return; running = true;
    const target = tracks.findIndex((t) => t.track.id === reel[cursor % reel.length].trackId);
    const steps = tracks.length + ((target - selIdx + tracks.length) % tracks.length); let k = 0, cur = selIdx;
    const go = () => { cur = (cur + 1) % tracks.length; selId = tracks[cur].track.id; k++; if (k < steps) tm = setTimeout(go, 45 + (k / steps) ** 3 * 360); else { running = false; cursor += 1; } };
    go();
  }
  onDestroy(() => clearTimeout(tm));
  const go = (n) => { if (running) return; const k = Math.max(0, Math.min(tracks.length - 1, selIdx + n)); if (k !== selIdx) pick(tracks[k].track.id); };
  const digKey = (e) => { if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); go(-1); } };
  let dragX = null, dragAcc = 0;
  const digDown = (e) => { dragX = e.clientX; dragAcc = 0; };
  const digMove = (e) => { if (dragX == null) return; dragAcc += dragX - e.clientX; dragX = e.clientX; const st = Math.trunc(dragAcc / 70); if (st) { go(st); dragAcc -= st * 70; } };
  const digUp = () => (dragX = null);
  const pick = (id) => { if (!running) selId = id; };

  // ---------- First Spark ----------------------------------------------------------------------------------------
  const ST = returning.firstSpark.types;
  // Nur der Anfang zählt (nicht, wie lange ein Song blieb): Gipfel im Monat der ersten Wiedergabe oder im Monat danach = sofort, sonst gewachsen.
  const KINDS = [['fast', 'Love at first listen', 'My peak month came within 2 months of the first listen.'], ['grow', 'Grew on me', 'My peak month came 2 to 11 months later.'], ['late', 'Late bloomer', 'My peak month came a year or more later.']];
  function startKind(e) { const m = (ym) => { const [y, mo] = ym.split('-').map(Number); return y * 12 + mo; }; const d = m(e.peak) - m(e.first.slice(0, 7)); return d <= 1 ? 'fast' : d <= 11 ? 'grow' : 'late'; }
  // Ratespiel: erst Künstler:in, dann Song, dann raten. Auswahl kommt aus spark_picker.json (scripts/build_spark_picker.py, privat, nicht in Git).
  const roster = (() => {
    if (pickFile) return pickFile.artists.filter((a) => a.artistId !== 'julien-bam').map((a) => ({ id: a.artistId, name: pickFile.directory?.[a.artistId] ?? nameOf(a.artistId), songs: a.songs.map((e) => ({ ...e, kind: startKind(e) })) }));
    const by = {};
    for (const k of ['immediate', 'slow', 'lasting']) for (const e of ST[k].examples) (by[e.artistId] ??= []).push({ ...e, kind: startKind(e), lastMonth: e.life.at(-1)[0] });
    return Object.entries(by).map(([id, songs]) => ({ id, name: nameOf(id), songs }));
  })();
  let pa = $state(null), ps = $state(null), guess = $state(null);
  const ex = $derived(pa && ps != null ? { ...pa.songs[ps], artistId: pa.id } : null);
  const mIdx = (ym) => { const [y, m] = ym.split('-').map(Number); return y * 12 + m; };
  const kindName = (k) => KINDS.find((x) => x[0] === k)[1];
  const fact = $derived.by(() => {
    if (!ex) return '';
    const pm = Math.max(0, mIdx(ex.peak) - mIdx(ex.first.slice(0, 7))), first = dateLabel(ex.first);
    if (ex.kind === 'fast') return `First played on ${first}. I played it most in ${monthLabel(ex.peak)}${pm === 0 ? ', the same month' : ', a month later'}.`;
    return `First played on ${first}. I played it most in ${monthLabel(ex.peak)}, ${pm >= 24 ? `${Math.floor(pm / 12)} years` : `${pm} months`} later.`;
  });
  const choose = (a) => { pa = a; ps = null; guess = null; };
  const another = () => { ps = null; guess = null; };

  // ---------- Top ten pro Monat (2026) ----------------------------------------------------------------------------
  const tmonths = monthTop.months, tmax = Math.max(...tmonths.flatMap((m) => m.tracks.map((t) => t.minutes)));
  const tnm = (id) => monthTop.directory?.[id] ?? nameOf(id);
  let tsel = $state(tmonths.length - 1);
  const tmo = $derived(tsel == null ? null : tmonths[tsel]);
  const mshort = (ym) => monthLabel(ym, true), mlong = (ym) => new Date(ym + '-15T12:00:00').toLocaleString('en-US', { month: 'long' });
  const partial = (ym) => ym === monthTop.coverageEnd.slice(0, 7);

  // Was sich zwischen den Monaten verändert: neu, zurück nach Pause, hoch/runter. Daraus kommen auch die Einstiegssätze.
  const keyOf = (t) => `${t.artistId}|${t.title}`;
  const ranks = {};
  tmonths.forEach((m, mi) => m.tracks.forEach((t) => (ranks[keyOf(t)] ??= []).push({ mi, rank: t.rank, t })));
  const tagOf = (mi, t) => {
    const h = ranks[keyOf(t)].filter((x) => x.mi < mi);
    if (!h.length) return mi === 0 ? null : { k: 'new', n: 0, tip: 'New in the top ten' };
    const last = h.at(-1);
    if (last.mi < mi - 1) { const g = mi - last.mi - 1; return { k: 'back', n: g, tip: `Back after ${g} ${g === 1 ? 'month' : 'months'} away` }; }
    if (last.rank > t.rank) return { k: 'up', n: last.rank - t.rank, tip: `Up ${last.rank - t.rank} from last month` };
    if (last.rank < t.rank) return { k: 'down', n: t.rank - last.rank, tip: `Down ${t.rank - last.rank} from last month` };
    return { k: 'same', n: 0, tip: 'Same place as last month' };
  };
  const mixOf = (mi) => { const c = { new: 0, back: 0 }; if (mi > 0) tmonths[mi].tracks.forEach((t) => { const g = tagOf(mi, t); if (g && c[g.k] !== undefined) c[g.k]++; }); return c; };
  const tinsLine = (() => { const all = Object.values(ranks), multi = all.filter((r) => r.length > 1).length; return `${multi} of ${all.length} songs that made a top ten came back to one in another month.`; })();
  // ---------- Invisible favourites ---------------------------------------------------------------------------------
  const inv = returning.invisibleFavourites;
  const BAR = 100; // volle Balkenlänge = 100 Listens, damit die Länge dem Zahlenwert entspricht
  let sh = $state(0);
  const invTotal = inv.reduce((n, x) => n + x.listens, 0);
</script>

<section id="returning" style="--wa:#8DB8A2" aria-label="World 05 · The songs that found their way back">
  <WorldEntrance kind="comeback"
    eyebrow="WORLD FIVE · REDISCOVERY" numeral="05" title="The songs that" em="found their way back."
    lead="Songs fall silent for years and then return. Others never reach the top and still never leave."
    chips={[{ id: 'returning-arcs', n: '01', label: 'The record crate' }, { id: 'returning-spark', n: '02', label: 'Two kinds of songs' }, { id: 'returning-top', n: '03', label: 'Top of the month' }, { id: 'returning-invisible', n: '04', label: 'Invisible favourites' }]}
    palette={{ a1: '#8DB8A2', a2: '#CFE3D8', a3: '#4F7F6A' }} />

  <BeatScreen shape="rings" ask={`Of ${fmt(returning.returnsFound)} songs that went quiet for a year, how many came back and stayed?`} value={returning.strongReturns} line="came back and stayed." em="Which ones?" guess="A handful." colors={['#8DB8A2', '#4F7F6A', '#CFE3D8']} bpm={8} />

  <div class="tw-sec flat" style="--a1:#8DB8A2;--a2:#6FA08A;--a3:#4F7F6A">
    <div class="tw-glow" aria-hidden="true"></div>

    <!-- 01 JUKEBOX -->
    <div id="returning-arcs" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={1} title="The record crate" center /></div>
        <h3 class="vch-h" use:cinematicReveal>A long silence. <em>Then the return.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Of the {returning.strongReturns} songs that came back after a year of silence, I picked {tracks.length}: the longest silences, the strongest returns and the latest comebacks. <br />Dig through the crate, or let the data pick one.</p>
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
          <div class="dctl"><button onclick={() => go(-1)} aria-label="Previous record" disabled={selIdx === 0}>←</button><button class="coin" onclick={pull} disabled={running}>{running ? 'searching…' : '● Let the data pick'}</button><button onclick={() => go(1)} aria-label="Next record" disabled={selIdx === tracks.length - 1}>→</button></div>
        </div>
        <div class="dt">
          <p class="tw-big">{sel.track.title}</p>
          <p class="tw-note">{nameOf(sel.track.artistId)}</p>
          <SongPreview title={sel.track.title} artist={nameOf(sel.track.artistId)} tone="#8DB8A2" auto />
          <div class="gapbox">
            <p class="gbig"><b>{fmt(sel.gapDays)}</b> days of silence</p>
            <div class="gl" aria-hidden="true"><i class="dtl"></i><i class="ln"></i><i class="dtl"></i></div>
            <div class="gd"><span><b>{dateLabel(sel.firstPlayed)}</b>first played</span><span><b>{dateLabel(sel.returnDate)}</b>came back</span></div>
          </div>
          <div class="ev">
            <p class="evh">★ {ev.h}</p>
            <p class="evt">{ev.t}</p>
          </div>
        </div>
      </div>
    </div>

    <!-- 02 SONG LIVES -->
    <div id="returning-spark" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={2} title="Three kinds of songs" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Some hit at once. <em>Some grow. Some bloom late.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Every song I played 8+ times since 2018 began in one of three ways. Pick one of my {roster.length} most played music artists, then a song, and guess.</p>
      </div>
      <div class="stage2" use:cinematicReveal={{ y: 40 }}>
        {#if !pa}
          <div class="pick" in:fly={{ y: 20, duration: 420 }}>
            <p class="gask">Choose an artist.</p>
            <div class="aps">
              {#each roster as a}
                <button class="ap" onclick={() => choose(a)} aria-label={a.name}><Cover src={imgOf(a.id)} label={a.name} round size="clamp(6.5rem, 15vh, 10rem)" /><span>{a.name}</span></button>
              {/each}
            </div>
          </div>
        {:else if ps == null}
          <div class="pick" in:fly={{ y: 20, duration: 420 }}>
            <p class="gask">Choose a song by {pa.name}.</p>
            <div class="sgs">
              {#each pa.songs as sg, i}
                <button class="sgb" onclick={() => { setSound(true); ps = i; }}><Cover src={coverOf(pa.id, sg.title)} label={pa.name} size="clamp(3rem, 6vh, 4.4rem)" /><b>{sg.title}</b></button>
              {/each}
            </div>
            <button class="again" onclick={() => (pa = null)}>Other artist</button>
          </div>
        {:else}
          <div class="game" in:fly={{ y: 20, duration: 420 }}>
            <div class="gq">
              <Cover src={coverOf(ex.artistId, ex.title)} label={pa.name} size="clamp(11rem, 32vh, 21rem)" />
              <p class="tw-big">{ex.title}</p><p class="tw-note">{pa.name}</p>
              <SongPreview title={ex.title} artist={pa.name} tone="#8DB8A2" auto />
            </div>
            <div class="ga">
              <p class="gask">How did my story with this song begin?</p>
              <div class="kinds">
                {#each KINDS as [k, label, rule]}
                  <button class="kc" class:right={guess && k === ex.kind} class:wrong={guess === k && k !== ex.kind} class:dim={guess && guess !== k && k !== ex.kind} disabled={!!guess} onclick={() => (guess = k)}>
                    <span class="kl">{label}</span><small>{rule}</small>
                    
                  </button>
                {/each}
              </div>
              <div class="gr">
                {#if guess}
                  <div class="grev" in:fly={{ y: 16, duration: 420 }}>
                    <p class="gres">{guess === ex.kind ? 'Right.' : 'Not quite.'} <em>{kindName(ex.kind)}.</em></p>
                    <p class="gfact">{fact}</p>
                    <span class="gnav"><button class="again" onclick={another}>Another song by {pa.name}</button><button class="again" onclick={() => (pa = null)}>Other artist</button></span>
                  </div>
                {/if}
              </div>
            </div>
          </div>
        {/if}
      </div>
    </div>


    <!-- 03 TOP OF THE MONTH -->
    <div id="returning-top" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={3} title="Top of the month" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Who ruled <em>each month.</em></h3>
        <p class="vch-sub" use:cinematicReveal>My ten most played songs of every month in {monthTop.year}. Pick a month and hover a song to hear it.</p>
      </div>
      <div class="tmon" use:cinematicReveal={{ y: 30 }}>
        {#each tmonths as m, i}<button class="tmb" class:on={tsel === i} aria-pressed={tsel === i} onclick={() => (tsel = i)}>{mshort(m.month)}</button>{/each}
      </div>
      <div class="ttop">
        {#if tmo}
          {#key tsel}
            <div class="tth" in:fly={{ y: 14, duration: 380 }}>
              <h4>{mlong(tmo.month)}</h4>
              <p>{partial(tmo.month) ? `until ${dateLabel(monthTop.coverageEnd)} · ` : ''}{fmt(tmo.totalMinutes)} minutes of music</p>
            </div>
            <ol class="tl10">
              {#each tmo.tracks as t, i (t.rank)}
                <li style="--i:{i}" in:fade={{ duration: 520, delay: 120 + i * 110 }} use:hoverPlay={{ title: t.title, artist: tnm(t.artistId) }}>
                  <span class="r">{t.rank}</span>
                  <Cover src={coverOf(t.artistId, t.title)} label={tnm(t.artistId)} size="clamp(2.8rem, 5.4vh, 4rem)" />
                  <span class="tn2"><b>{t.title}</b><small>{tnm(t.artistId)}</small><i class="mb"><u style="width:{(t.minutes / tmo.tracks[0].minutes) * 100}%"></u></i></span>
                  <em><span class="mm"><b>{Math.round(t.minutes)}</b> min</span></em>
                </li>
              {/each}
            </ol>
            {@const bk = tsel > 0 ? tmo.tracks.map((t) => [t, tagOf(tsel, t)]).filter(([, g]) => g?.k === 'back') : []}
            {#if bk.length}<div class="tback" in:fade={{ duration: 700, delay: 1200 }}><span class="tbh">Back this month</span><div class="tbc">{#each bk as [t, g]}<div class="tbi"><Cover src={coverOf(t.artistId, t.title)} label={tnm(t.artistId)} size="clamp(3rem, 6vh, 4.4rem)" /><span><b>{t.title}</b><small>{tnm(t.artistId)}</small><em>away {g.n} {g.n === 1 ? 'month' : 'months'}</em></span></div>{/each}</div></div>{/if}
          {/key}
        {:else}
          <p class="tpick" aria-hidden="true"></p>
        {/if}
      </div>
      {#if tmo}<div class="lkey" aria-label="How to read the lists">
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#8DB8A2"></i><i style="height:1.2rem;background:#8DB8A2"></i></span><span><b>Bar:</b> minutes that month; full bar = the month’s number one</span></span>
        </div>{/if}
    </div>
  </div>

  <BeatScreen shape="rings" ask="But how often did songs outside every top ten get played?" value={invTotal} line="listens for twelve songs." em="Who were they?" guess="Hardly at all." colors={['#4F7F6A', '#6FA08A', '#CFE3D8']} bpm={7} />

  <div class="tw-sec flat" style="--a1:#8DB8A2;--a2:#6FA08A;--a3:#4F7F6A">
    <div class="tw-glow" aria-hidden="true"></div>
    <!-- 03 REGAL -->
    <div id="returning-invisible" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={4} title="Invisible favourites" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Never on top, <em>never gone.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Played 25+ times in at least three different years, yet never in a monthly top ten. These twelve stayed the longest.</p>
      </div>
      <div class="vch-split inv-split">
        <div class="pull tw-card vch-side" aria-live="polite">
          <Cover src={coverOf(inv[sh].artistId, inv[sh].title)} label={nameOf(inv[sh].artistId)} size="clamp(7rem, 16vh, 14rem)" />
          <p class="tw-big">{inv[sh].title}</p><p class="tw-note">{nameOf(inv[sh].artistId)}</p>
          <SongPreview title={inv[sh].title} artist={nameOf(inv[sh].artistId)} tone="#8DB8A2" />
          <div class="pf"><p class="pf1"><b>{inv[sh].listens}</b> listens</p><p class="pf2">Heard from {inv[sh].from} until {inv[sh].to}.</p></div>
        </div>
        <div class="crate vch-stage" use:cinematicReveal={{ y: 40 }}>
          {#each inv as s, i}
            <button class="sl" class:on={sh === i} onclick={() => (sh = i)} onmouseenter={() => (sh = i)} use:hoverPlay={{ title: s.title, artist: nameOf(s.artistId) }} aria-label="{s.title}, {nameOf(s.artistId)}, {s.listens} listens">
              <span class="sv"><Cover src={coverOf(s.artistId, s.title)} label={nameOf(s.artistId)} size="100%" /></span>
              <span class="lb"><i style="width:{(s.listens / BAR) * 100}%"></i><b>{s.listens}×</b></span>
            </button>
          {/each}
        </div>
      </div>
      <div class="lkey" aria-label="How to read the sleeves">
        <span class="lk"><span class="ic" aria-hidden="true"><i style="height:.5rem;background:#8DB8A2"></i><i style="height:1.2rem;background:#8DB8A2"></i></span><span><b>Bar and number:</b> how often I played the song in total; a full bar is 100 listens</span></span>
      </div>
    </div>
  </div>
  <BeatScreen shape="rings" kicker="Some stay away, some stay forever" line="Songs come back." em="One artist never left." next={{ to: 'raye', label: 'Enter world 06' }} colors={['#8DB8A2', '#a8283e', '#CFE3D8']} bpm={8} />
</section>

<style>
  .info { display: grid; gap: .7rem; align-content: center; } .facts { display: flex; flex-wrap: wrap; gap: .8rem 2.4rem; margin-top: .4rem; } .facts div { display: grid; gap: .1rem; } .facts span { font: 700 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #C3D2C9; } .facts b { font: 800 clamp(1.4rem, 2.2vw, 2.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .facts small { color: #8DB8A2; font: 600 1rem var(--font-body, 'DM Sans', sans-serif); }
  .story { margin: .4rem 0 0; font: 500 clamp(1.1rem, 1.5vw, 1.7rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #e6efe9; max-width: 40ch; }
  .btns { display: grid; grid-template-columns: repeat(auto-fit, minmax(clamp(9rem, 12vw, 16rem), 1fr)); gap: 1rem; margin-top: 2rem; }
  .bt { all: unset; box-sizing: border-box; cursor: pointer; position: relative; display: grid; gap: .35rem; justify-items: start; padding: 1.3rem 1.2rem 1.5rem; border-radius: 20px; background: linear-gradient(180deg, #1a2823, #131e1a); border: 1px solid rgba(255,255,255,.16); box-shadow: 0 6px 0 #0a120f, 0 16px 24px -10px #000; transition: transform .15s, box-shadow .15s, border-color .3s; } .bt:hover { border-color: #8DB8A2; } .bt:active { transform: translateY(5px); box-shadow: 0 1px 0 #0a120f; } .bt:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .led { position: absolute; right: 1rem; top: 1rem; width: .9rem; aspect-ratio: 1; border-radius: 50%; background: #2c4238; } .bt.on .led { background: #6FA08A; box-shadow: 0 0 14px #6FA08A, 0 0 30px #6FA08A; } .bt.on { border-color: #6FA08A; background: linear-gradient(180deg, #2c4238, #16221d); }
  .bt b { font: 800 clamp(2rem, 3.2vw, 4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #fff; } .bl { font: 700 clamp(.9rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #CFE3D8; } .bt small { font: 400 clamp(.78rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #C3D2C9; } .bt i { position: absolute; left: 1.2rem; bottom: .7rem; height: 4px; width: min(calc(100% - 2.4rem), var(--w)); min-width: 6px; border-radius: 4px; background: linear-gradient(90deg, #4F7F6A, #6FA08A); }
  .ex { display: grid; gap: 1rem; margin-top: 1.4rem; } .tk { display: grid; grid-template-columns: auto minmax(0, 1fr) minmax(0, 1.2fr); gap: 1.4rem; align-items: center; } @media (max-width: 900px) { .tk { grid-template-columns: auto 1fr; } .sp { grid-column: 1 / -1; } }
  .sp { display: flex; align-items: end; gap: 2px; height: clamp(4rem, 6vw, 7rem); } .sp i { flex: 1; min-width: 2px; background: linear-gradient(#8DB8A2, #4F7F6A); border-radius: 2px 2px 0 0; }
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
  .rule { margin: 0; font: 500 clamp(1rem, 1.3vw, 1.5rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #e6efe9; } .rule b { color: #CFE3D8; }
  .tk { grid-template-columns: auto minmax(0, .8fr) minmax(0, 1.4fr); padding: .6rem 1.2rem; gap: 1.2rem; }
  .cv { position: relative; height: clamp(4.4rem, 8vh, 7rem); padding-bottom: 1.3rem; box-sizing: border-box; } .cv svg { width: 100%; height: 100%; display: block; border-bottom: 1px solid rgba(255,255,255,.25); }
  .pk { position: absolute; width: .9rem; height: .9rem; border-radius: 50%; background: #fff; box-shadow: 0 0 0 4px rgba(141,184,162,.4), 0 0 14px #4F7F6A; transform: translate(-50%, -50%); } .pk em { position: absolute; left: 50%; bottom: 140%; transform: translateX(-50%); font: 700 .75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: #CFE3D8; font-style: normal; }
  .ax { position: absolute; bottom: 0; font: 600 clamp(0.75rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #A9BCB1; } .ax.l { left: 0; } .ax.r { right: 0; }
  .inv-split { grid-template-columns: minmax(17rem, 26%) minmax(0, 1fr); min-height: 0; } .ex.vch-stage, .crate.vch-stage { min-height: 0; flex: none; }
  .pull { display: grid; gap: .8rem; align-content: start; justify-items: start; padding: clamp(1rem, 1.6vw, 1.8rem); }
  .crate { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: clamp(.7rem, 1.4vw, 1.6rem); align-content: center; min-height: 0; }
  .sl { all: unset; box-sizing: border-box; cursor: pointer; display: grid; gap: .45rem; transition: transform .35s cubic-bezier(.3,.8,.2,1), filter .3s; filter: saturate(.75) brightness(.82); transform: perspective(900px) rotateY(-8deg); } .sl :global(.cov) { width: 100%; height: auto; aspect-ratio: 1; }
  .sl:hover, .sl.on { transform: translateY(-.8rem) scale(1.04); filter: none; } .sl.on :global(.cov) { box-shadow: 0 0 0 3px #6FA08A, 0 0 36px rgba(141,184,162,.6); } .sl:focus-visible { outline: 3px solid #fff; outline-offset: 4px; }
  .lb { position: relative; display: block; height: 1.4rem; border-radius: 6px; background: rgba(255,255,255,.1); overflow: hidden; } .lb i { position: absolute; left: 0; top: 0; bottom: 0; background: linear-gradient(90deg, #4F7F6A, #6FA08A); opacity: .85; } .lb b { position: relative; padding-left: .5rem; font: 700 .85rem/1.4rem var(--font-body, 'DM Sans', sans-serif); color: #fff; }

  /* ---------- Kapitel 2: Chart ---------- */
  .sheet { background: #F8EEE8; color: #1b1030; border-radius: 12px; padding: 0 clamp(1rem, 1.6vw, 2rem) 1rem; border-top: .9rem solid #d9262c; box-shadow: 0 30px 50px -30px #000; align-content: start; }
  .sheet .hd { margin: 0; display: flex; flex-wrap: wrap; gap: .3rem 1.2rem; align-items: baseline; padding: .7rem 0; border-bottom: 3px solid #1b1030; font: 800 clamp(.8rem, 1vw, 1.15rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .14em; } .sheet .hd span { color: #d9262c; } .sheet .hd .cols { margin-left: auto; color: #6b5a7a; letter-spacing: .1em; font-weight: 700; }
  .sheet .rule { color: #3a2a4f; } .sheet .rule b { color: #d9262c; }
  .tk.chart { position: relative; background: transparent; border: 0; border-bottom: 2px solid rgba(27,16,48,.2); border-radius: 0; box-shadow: none; padding: .5rem 0 .5rem clamp(3.4rem, 5vw, 6rem); grid-template-columns: auto minmax(0, .9fr) minmax(0, 1.3fr); } .tk.chart :global(.tw-big) { color: #1b1030; } .tk.chart :global(.tw-note) { color: #5a4a6a; }
  .rk { position: absolute; left: 0; top: 50%; transform: translateY(-50%); font: 800 clamp(2.4rem, 4.4vw, 5.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.06em; color: #1b1030; line-height: 1; }
  .tag { position: absolute; left: clamp(3.4rem, 5vw, 6rem); top: .35rem; font: 800 clamp(0.75rem, .72vw, .85rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; color: #fff; background: #d9262c; border-radius: 3px; padding: .1rem .45rem; z-index: 1; } .tag[data-k='slow'], .tag[data-k='lasting'] { background: #2d8aa3; } .tag[data-k='returning'] { background: #2c4238; } .tk.chart .cv svg path:first-child { opacity: .22; }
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
  .cd { font: 800 max(0.75rem, 1.2cqw) 'Courier New', monospace; color: #fff; background: #2d8aa3; padding: .1cqw .5cqw; border-radius: .3cqw; } .tx { display: grid; line-height: 1.15; min-width: 0; } .tx span { font: 800 max(0.75rem, 1.3cqw) var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .tx i { font: 500 max(0.75rem, 1.05cqw) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #6b4a3a; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .st em { width: 1.8cqw; height: .4cqw; background: #d9432b; position: relative; } .st em::after { content: ''; position: absolute; right: -.1cqw; top: 50%; border: .6cqw solid transparent; border-left: .9cqw solid #d9432b; border-right: 0; transform: translateY(-50%); }
  .st.on { background: linear-gradient(180deg, #fff1b8, #f0c85a); box-shadow: 0 0 0 .3cqw #4F7F6A, 0 0 2cqw #6FA08A; }
  .dt { display: grid; gap: .55rem; align-content: center; min-width: 0; } .dt :global(p) { margin: 0; }
  .top { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: .8rem 1.6rem; padding: .6rem 1.2rem; border-radius: 14px; background: #0a120f; border: 1px solid color-mix(in oklab, var(--a2) 50%, transparent); }
  .neon { font: 800 clamp(.8rem, 1vw, 1.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .3em; color: #4F7F6A; text-shadow: 0 0 12px #4F7F6A, 0 0 28px #4F7F6A; }
  .coin { cursor: pointer; font: 700 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; color: #1b1030; padding: .7rem 1.3rem; border-radius: 999px; border: 0; background: linear-gradient(180deg, #CFE3D8, #6FA08A); box-shadow: 0 5px 0 #3f6b58, 0 0 24px rgba(255,148,90,.5); } .coin:disabled { opacity: .6; cursor: wait; } .coin:active { transform: translateY(4px); box-shadow: 0 1px 0 #3f6b58; } .coin:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .evh-old { font: 500 clamp(1.05rem, 1.5vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); color: #8DB8A2; } .dnote { font: 500 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #A9BCB1; }
  .tube { display: grid; gap: .4rem; padding: .8rem 1rem; border-radius: 16px; background: #0a120f; border: 1px solid rgba(255,255,255,.12); } .tube .bars { display: flex; align-items: end; gap: 1px; height: clamp(4rem, 8vh, 8rem); } .tube i { flex: 1; min-width: 2px; border-radius: 2px 2px 0 0; background: #2c4238; transition: height .5s; } .tube i.ret { background: var(--c); } .tube i.gap { background: transparent; }
  .tl { display: flex; justify-content: space-between; font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #A9BCB1; } .gp { color: #8DB8A2; letter-spacing: .14em; text-transform: uppercase; }
  @media (max-width: 1000px) { .jb { grid-template-columns: 1fr; } }
  @media (min-width: 1001px) and (max-height: 1000px) { .tk.chart .cv { height: 9.5rem; min-height: 0; align-self: center; } .tk.chart { padding-top: .25rem; padding-bottom: .25rem; } .tk.chart :global(.tw-big) { font-size: 1.05rem; line-height: 1.1; } .tk.chart :global(.tw-note) { font-size: .75rem; margin: .15rem 0 0; } }
  .dig { position: relative; min-width: 0; height: clamp(24rem, 54vh, 34rem); outline: none; cursor: grab; touch-action: pan-y; user-select: none; display: grid; align-items: end; } .dig:active { cursor: grabbing; } .dig:focus-visible { outline: 2px solid #FFC79A; outline-offset: 6px; border-radius: 1rem; }
  .dz { position: absolute; inset: 0 0 4.2rem; perspective: 1100px; perspective-origin: 50% 40%; overflow: hidden; }
  .sl5 { all: unset; position: absolute; left: 50%; bottom: 3.4rem; width: clamp(8.6rem, 15vw, 13rem); aspect-ratio: 1; margin-left: calc(clamp(8.6rem, 15vw, 13rem) / -2); z-index: calc(20 - var(--ad)); cursor: pointer; transform-origin: 50% 100%; transform: translateX(calc(var(--d) * clamp(2rem, 3.4vw, 3.4rem) + var(--s) * clamp(3rem, 6vw, 5.4rem))) translateZ(calc(var(--ad) * -3.2rem)) rotateY(calc(var(--s) * -52deg)); transition: transform .65s cubic-bezier(.2,.9,.2,1); border-radius: .35rem; box-shadow: 0 1.6rem 2.4rem -1rem #000; overflow: hidden; opacity: calc(1 - var(--ad) * .1); }
  .sl5.front { transform: translateY(-2.6rem) scale(1.18); box-shadow: 0 2.4rem 3.4rem -1rem #000, 0 0 3rem color-mix(in oklab, var(--a2) 40%, transparent); }
  .sl5 :global(img), .sl5 :global(.cov) { border-radius: 0; box-shadow: none; }
  .dctl { position: absolute; z-index: 50; left: 0; right: 0; bottom: -3.2rem; display: flex; justify-content: center; align-items: center; gap: 1rem; font: 500 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; } .dctl button { width: 2.4rem; height: 2.4rem; border-radius: 50%; border: 1px solid rgba(141,184,162,.45); background: rgba(255,255,255,.05); color: #f8eee8; cursor: pointer; } .dctl button:disabled { opacity: .3; cursor: default; }
  @media (max-width: 1000px) { .dig { margin-bottom: 3rem; } }
  .dt :global(.spw), .pull :global(.spw) { margin-top: .6rem; }
  /* ---------- Kapitel 2 neu: drei Muster ---------- */
  .sp3 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(1rem, 2.4vw, 3rem); width: min(96rem, 100%); margin: 0 auto; }
  .sc { display: grid; gap: .7rem; align-content: start; padding: clamp(1.2rem, 2vw, 2.2rem); border-radius: 22px; background: rgba(255,255,255,.05); border: 1px solid rgba(141,184,162,.25); }
  .sc .shr { margin: 0; font: 600 clamp(1rem, 1.2vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #C3D2C9; } .sc .shr b { font: 800 clamp(2.4rem, 3.6vw, 4.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #8DB8A2; margin-right: .4rem; }
  .sc h4 { margin: 0; font: 800 clamp(1.4rem, 1.9vw, 2.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; color: #fff; } .sc .rl { margin: 0; font: 500 clamp(1rem, 1.15vw, 1.3rem)/1.35 var(--font-body, 'DM Sans', sans-serif); color: #dbe6df; min-height: 2.7em; }
  .sc .cv { height: clamp(6rem, 12vh, 10rem); margin-top: .6rem; } .sc .pk { background: #fff; box-shadow: 0 0 0 4px rgba(141,184,162,.5), 0 0 14px #8DB8A2; }
  .sg { display: flex; align-items: center; gap: 1rem; margin-top: .4rem; } .sg p { margin: 0; display: grid; gap: .1rem; min-width: 0; } .sg b { font: 700 clamp(1.05rem, 1.3vw, 1.5rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .sg small { font: 400 clamp(.9rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #C3D2C9; }
  .tw-row.mid { display: flex; justify-content: center; margin: clamp(.8rem, 2vh, 1.6rem) 0 .4rem; }
  .dtl { display: inline-block; width: .9rem; height: .9rem; border-radius: 50%; background: #fff; box-shadow: 0 0 0 4px rgba(141,184,162,.5); flex: none; }
  .tube i.ret { background: #8DB8A2; }
  .sl { transform: none !important; filter: none !important; } .sl:hover, .sl.on { transform: translateY(-.6rem) !important; } .sv { display: block; padding: 0; background: none; box-shadow: none; } .sv::before, .sv::after { content: none !important; }
  .dt { gap: .8rem; } .gapbox { display: grid; gap: .7rem; margin-top: .6rem; } .gbig { margin: 0; font: 500 clamp(1.1rem, 1.4vw, 1.6rem) var(--font-body, 'DM Sans', sans-serif); color: #dbe6df; } .gbig b { font: 800 clamp(2.6rem, 4.4vw, 5rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #8DB8A2; margin-right: .4rem; }
  .gl { display: flex; align-items: center; } .gl .ln { flex: 1; height: 3px; margin: 0 .2rem; background: repeating-linear-gradient(90deg, rgba(141,184,162,.6) 0 8px, transparent 8px 16px); } .gd { display: flex; justify-content: space-between; gap: 1rem; } .gd span { display: grid; font: 600 clamp(.9rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #A9BCB1; } .gd b { font: 800 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: #fff; } .gd span:last-child { text-align: right; }
  .dctl .coin { background: linear-gradient(180deg, #CFE3D8, #6FA08A); color: #1b1030; border: 0; box-shadow: 0 4px 0 #3f6b58, 0 0 22px rgba(141,184,162,.4); width: auto; height: auto; white-space: nowrap; border-radius: 999px; padding: .6rem 1.2rem; font-size: clamp(.8rem, .95vw, 1.05rem); } .dctl { gap: 1.2rem; }
  .tw-glow.calm { opacity: .6; animation: drift 80s ease-in-out infinite alternate; will-change: transform; }
  @keyframes drift { from { transform: translate3d(-2%, -1%, 0) scale(1.04); } to { transform: translate3d(2.5%, 1.5%, 0) scale(1.1); } }
  @media (prefers-reduced-motion: reduce) { .tw-glow.calm { animation: none; } }
  .ev { display: grid; gap: .5rem; margin-top: .3rem; } .evh { margin: 0; font: 700 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); color: #8DB8A2; }
  .evd { display: flex; flex-wrap: wrap; gap: .32rem; max-width: 30rem; } .evd i { width: .55rem; height: .55rem; border-radius: 50%; background: rgba(141,184,162,.3); } .evd i.s { background: #CFE3D8; box-shadow: 0 0 8px rgba(207,227,216,.5); }
  .evt { margin: 0; font: 500 clamp(.95rem, 1.15vw, 1.3rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #dbe6df; max-width: 34rem; }
  .game { display: grid; grid-template-columns: minmax(18rem, 30rem) minmax(24rem, 38rem); justify-content: center; align-items: center; gap: clamp(2rem, 6vw, 7rem); width: min(86rem, 92vw); margin: clamp(1.4rem, 3vh, 2.4rem) auto 0; } .ga { display: grid; gap: 1rem; }
  .gq { display: grid; justify-items: start; gap: .4rem; } .gask { margin: 0; font: 500 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); color: #CFE3D8; }
  .kinds { display: grid; gap: .8rem; width: 100%; }
  .kc { all: unset; box-sizing: border-box; cursor: pointer; display: grid; gap: .3rem; justify-items: start; text-align: left; padding: clamp(1rem, 2vh, 1.6rem) 1.2rem; border-radius: 22px; background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.1); transition: background .3s, border-color .3s, opacity .3s; }
  .kc:not(:disabled):hover { border-color: rgba(141,184,162,.6); background: rgba(141,184,162,.08); } .kc:focus-visible { outline: 2px solid #8DB8A2; outline-offset: 3px; } .kc:disabled { cursor: default; } .kc.right { background: rgba(141,184,162,.16); border-color: #8DB8A2; } .kc.wrong { border-color: rgba(255,255,255,.35); opacity: .75; } .kc.dim { opacity: .4; }
  .kc .kl { font: 800 clamp(1.3rem, 1.8vw, 2.1rem) var(--font-family, 'Syne', sans-serif); color: #fff; } .kc small { font: 500 clamp(.85rem, 1vw, 1.15rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #C3D2C9; max-width: 22rem; } .kc b { font: 700 clamp(.9rem, 1.05vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #8DB8A2; }
  .gr { min-height: 9rem; display: grid; align-content: start; } .grev { display: grid; justify-items: start; gap: .5rem; }
  .gres { margin: 0; font: 800 clamp(1.8rem, 3vw, 3.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .gres em { font-style: normal; color: #8DB8A2; } .gfact { margin: 0; font: 500 clamp(1rem, 1.3vw, 1.5rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #dbe6df; max-width: 46rem; }
  .again { all: unset; cursor: pointer; margin-top: .4rem; font: 700 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #8DB8A2; border-bottom: 1px solid rgba(141,184,162,.5); padding-bottom: .15rem; } .again:hover { color: #CFE3D8; } .again:focus-visible { outline: 2px solid #8DB8A2; outline-offset: 4px; }
  .pull .facts { display: grid; grid-template-columns: repeat(3, auto); justify-content: start; gap: .5rem 2.2rem; align-items: start; } .pull .facts small { display: block; }
  .lk .ic .ed { display: inline-block; width: .55rem; height: .55rem; border-radius: 50%; background: rgba(141,184,162,.35); margin-right: .25rem; } .lk .ic .ed.s { background: #CFE3D8; }
  .pf { display: grid; gap: .4rem; margin-top: .6rem; } .pf1 { margin: 0; font: 600 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); color: #dbe6df; } .pf1 b { font: 800 clamp(2.4rem, 3.6vw, 4.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #8DB8A2; margin-right: .3rem; } .pf2 { margin: 0; font: 500 clamp(.95rem, 1.15vw, 1.3rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #C3D2C9; }
  .stage2 { width: min(86rem, 92vw); margin: clamp(1.4rem, 3vh, 2.4rem) auto 0; min-height: 28rem; display: grid; align-items: center; } .pick { display: grid; justify-items: center; gap: 1.4rem; text-align: center; width: 100%; }
  .aps { display: grid; grid-template-columns: repeat(6, 1fr); gap: 1.2rem 1rem; width: 100%; } .ap { all: unset; cursor: pointer; display: grid; justify-items: center; gap: .5rem; padding: .6rem .4rem; border-radius: 18px; transition: background .3s; } .ap:hover { background: rgba(141,184,162,.1); } .ap:focus-visible { outline: 2px solid #8DB8A2; } .ap span { font: 700 clamp(.9rem, 1.05vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; }
  .sgs { display: grid; grid-template-columns: repeat(2, minmax(0, 24rem)); gap: .8rem 1.2rem; } .sgb { all: unset; cursor: pointer; display: flex; align-items: center; gap: 1rem; text-align: left; padding: .6rem 1rem .6rem .6rem; border-radius: 16px; background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.1); transition: border-color .3s, background .3s; } .sgb:hover { border-color: rgba(141,184,162,.6); background: rgba(141,184,162,.08); } .sgb:focus-visible { outline: 2px solid #8DB8A2; } .sgb b { font: 700 clamp(1rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; }
  .gnav { display: flex; gap: 2rem; flex-wrap: wrap; }
  .inv-crate { width: min(86rem, 92vw); margin: clamp(1.4rem, 3vh, 2.4rem) auto 0; } .invinfo { display: grid; justify-items: center; gap: .3rem; text-align: center; margin-top: clamp(1.2rem, 3vh, 2rem); min-height: 5.5rem; } .invinfo :global(p) { margin: 0; }
  .tmon { display: flex; flex-wrap: wrap; justify-content: center; gap: .5rem; margin: clamp(1.2rem, 3vh, 2rem) auto 0; } .tmb { all: unset; cursor: pointer; padding: .5rem 1.1rem; border-radius: 999px; font: 700 clamp(.9rem, 1.05vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #C3D2C9; border: 1px solid rgba(255,255,255,.14); transition: background .3s, color .3s, border-color .3s; } .tmb:hover { border-color: rgba(141,184,162,.6); } .tmb:focus-visible { outline: 2px solid #8DB8A2; outline-offset: 3px; } .tmb.on { background: #8DB8A2; color: #0a120f; border-color: #8DB8A2; }
  .ttop { width: min(86rem, 92vw); margin: clamp(1.2rem, 3vh, 2rem) auto 0; min-height: 26rem; } .tth { display: flex; align-items: baseline; gap: 1.2rem; margin-bottom: 1rem; } .tth h4 { margin: 0; font: 800 clamp(2rem, 3.4vw, 4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .tth p { margin: 0; font: 500 clamp(.95rem, 1.15vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #A9BCB1; }
  .tl10 { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); grid-auto-flow: column; grid-template-rows: repeat(5, auto); gap: .6rem 2.4rem; } .tl10 li { display: grid; grid-template-columns: 2rem auto minmax(0, 1fr) auto; align-items: center; gap: .9rem; padding: .35rem .6rem; border-radius: 14px; transition: background .3s; } .tl10 li:hover { background: rgba(141,184,162,.1); }
  .tl10 .r { font: 800 clamp(1.1rem, 1.5vw, 1.7rem) var(--font-family, 'Syne', sans-serif); color: #8DB8A2; text-align: right; } .tn2 { display: grid; gap: .1rem; min-width: 0; } .tn2 b { font: 700 clamp(1rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .tn2 small { font: 500 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #A9BCB1; } .tn2 .mb { display: block; height: .4rem; border-radius: 4px; background: rgba(255,255,255,.1); margin-top: .25rem; overflow: hidden; } .tn2 .mb u { display: block; height: 100%; background: linear-gradient(90deg, #4F7F6A, #8DB8A2); border-radius: 4px; } .tl10 em { font: 600 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #dbe6df; }
  .tins { display: grid; gap: .9rem; justify-items: center; text-align: center; margin-top: clamp(1.4rem, 4vh, 3rem); } .tins p { margin: 0; max-width: 52rem; font: 500 clamp(1.1rem, 1.5vw, 1.7rem)/1.35 var(--font-body, 'DM Sans', sans-serif); color: #dbe6df; } .tins .tins-h { color: #8DB8A2; margin-top: .6rem; }
  .tl10 em .tg { display: block; font: 600 clamp(.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #8DB8A2; text-align: right; }
  .sy { width: 1.15em; height: 1.15em; flex: none; } .hc { display: inline-flex; align-items: center; gap: .35rem; margin-left: 1.1rem; color: #CFE3D8; } .hc .sy { color: #8DB8A2; width: 1.2rem; height: 1.2rem; }
  .tl10 em { display: flex; align-items: center; gap: .9rem; } .tl10 em .tg { display: inline-flex; align-items: center; justify-content: flex-end; gap: .25rem; min-width: 3.6rem; font: 700 clamp(1rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #8DB8A2; text-align: right; } .tl10 em .tg .sy { width: clamp(1.2rem, 1.5vw, 1.7rem); height: clamp(1.2rem, 1.5vw, 1.7rem); } .tl10 em .tg i { font-style: normal; }
  .tl10 em .mm { font: 500 clamp(.95rem, 1.15vw, 1.35rem) var(--font-body, 'DM Sans', sans-serif); color: #C3D2C9; min-width: 5.4rem; text-align: right; } .tl10 em .mm b { font-weight: 800; color: #fff; font-size: 1.15em; }
  .k-new { color: #EAF4EE; } .k-back { color: #8DB8A2; filter: drop-shadow(0 0 6px rgba(141,184,162,.7)); } .k-up { color: #8DB8A2; } .k-down { color: #D49A9A; } .k-same { color: #7f9288; }
  .lkey .lk.k-new .sy, .lkey .lk.k-back .sy, .lkey .lk.k-up .sy, .lkey .lk.k-down .sy, .lkey .lk.k-same .sy { width: 1.3rem; height: 1.3rem; }
  .lkey .lk[class*="k-"] > span:not(.sy) { color: #C3D2C9; filter: none; } .gq { align-content: center; } .inv-split .pull { align-content: center; }
  .tmon { gap: .8rem; margin-top: clamp(2rem, 6vh, 4rem); } .tmb { padding: .8rem 1.7rem; font-size: clamp(1.1rem, 1.5vw, 1.7rem); border-color: rgba(141,184,162,.45); background: rgba(141,184,162,.08); } .tmb:hover { background: rgba(141,184,162,.2); }
  .ttop { min-height: 0; } .tpick { display: none; }
  .tback { width: min(86rem, 92vw); margin: 1.8rem auto 0; display: grid; justify-items: center; gap: .9rem; } .tbh { font: 700 clamp(.8rem, .95vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; text-transform: uppercase; color: #8DB8A2; }
  .tbc { display: flex; flex-wrap: wrap; justify-content: center; gap: 1rem; } .tbi { display: flex; align-items: center; gap: .9rem; padding: .7rem 1.3rem .7rem .7rem; border-radius: 1.1rem; border: 1px solid rgba(141,184,162,.4); background: rgba(141,184,162,.08); } .tbi span { display: grid; gap: .1rem; } .tbi b { font: 700 clamp(1rem, 1.25vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .tbi small { font: 400 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #A9BCB1; } .tbi em { font: 700 clamp(.9rem, 1.05vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #8DB8A2; }
  .tmon { margin-top: clamp(.8rem, 2.4vh, 1.6rem); } .tl10 { gap: .35rem 2.4rem; } .tback { margin-top: 1.1rem; gap: .6rem; } .tbi { padding: .5rem 1.1rem .5rem .5rem; }
</style>
