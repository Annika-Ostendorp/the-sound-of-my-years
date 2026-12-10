<script>
  import Ti from '../../hardware/Ti.svelte';
  // SPECIAL CHAPTER · RAYE: The Artist Who Stayed (Szene 06). Stil: ihre Shows (roter Satin, schwarze Bühne, Glühbirnen) plus Videokassetten-Rückblick.
  // Kapitel: 1 Regen unter der Wolke (Zeitleiste, Zoom) · 2 Rewind (Videorekorder, Tickets, Live) · 3 Sucher der Kamera (Daten und Erinnerung) · 4 Tapes (Tracklist).
  import { onDestroy, onMount } from 'svelte';
  import WorldEntrance from '../../shared/WorldEntrance.svelte';
  import { hoverPlay } from '../../hardware/hoverPlay.js';
  import SongPreview from '../../hardware/SongPreview.svelte';
  import RayeReveal from './RayeReveal.svelte';
  import RayeCurtain from './RayeCurtain.svelte';
  import BeatScreen from '../../shared/BeatScreen.svelte';
  import ChapterMark from '../../shared/ChapterMark.svelte';
  import { cinematicReveal } from '../../../motion/cinematicReveal.js';
  import { raye, nameOf, fmt, pct, monthLabel, dateLabel, albumCover } from '../../shared/data.js';

  // PERSÖNLICH: hier den eigenen Erinnerungstext eintragen. Er wird bewusst als Erinnerung gekennzeichnet, nicht als Messwert.
  const B = import.meta.env?.BASE_URL ?? '/'; // GitHub Pages: Projekt liegt unter /<repo>/
  const M = raye.monthly, share = raye.monthlyShare;
  const monthsBetween = (a, b) => { const x = new Date(a), y = new Date(b); return (y.getFullYear() - x.getFullYear()) * 12 + (y.getMonth() - x.getMonth()); };
  const fgap = monthsBetween(raye.firstObserved.date, raye.peak.month + '-01');
  const TLM = raye.monthly, TLMAX = Math.max(...TLM.map((m) => m.minutes)), TLB = TLM.findIndex((m) => m.minutes >= 300), TLP = TLM.findIndex((m) => m.month === raye.peak.month);
  const MOM = raye.moments, momOf = (k) => MOM.find((x) => x.key === k);
  let drawn = $state(false), host;
  onMount(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { drawn = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { drawn = true; io.disconnect(); } }, { threshold: 0.3 }); io.observe(host); return () => io.disconnect();
  });

  // ---------- Kapitel 1: Regen unter der Gewitterwolke, Albumcover stehen auf der Bühne ----------
  const ALB = raye.albums, albMonths = Object.keys(ALB[0].monthly).filter((m) => m >= '2023-01');
  const AC = { blues: '#E4405F', symphony: '#E9B96A', hope: '#F6E7CF', other: '#b9788a' };
  const ASHORT = { blues: 'Blues', symphony: 'Live album', hope: 'Hope', other: 'Everything else' };
  const ax = (k) => ALB.find((x) => x.key === k);
  const hopeMar = ax('hope').monthly['2026-03'], hopeApr = ax('hope').monthly['2026-04'];
  const tot = (m) => ALB.reduce((a, x) => a + (x.monthly[m] ?? 0), 0);
  const dom = (m) => ALB.reduce((best, x) => ((x.monthly[m] ?? 0) > (best.monthly[m] ?? 0) ? x : best), ALB[3]).key;
  let zoom = $state(false);
  const view = $derived(zoom ? albMonths.filter((m) => m >= '2025-08') : albMonths);
  const mxv = $derived(Math.max(...view.map(tot)));
  const X = (f) => 11 + f * 78; // Platz für die Vorhänge
  const vi = (iso) => view.indexOf(iso.slice(0, 7));
  const ROWS = 14, ORDER = ['blues', 'symphony', 'hope', 'other'];
  const pos = (iso) => ((vi(iso) + (+iso.slice(8, 10) - 1) / 30 + 0.5) / view.length) * 100;
  function segs(m, lit) {
    if (!lit) return [];
    const t = tot(m), out = []; let acc = 0;
    for (const k of ORDER) { acc += (ax(k).monthly[m] ?? 0) / t; while (out.length < Math.round(acc * lit) && out.length < lit) out.push(AC[k]); }
    while (out.length < lit) out.push(AC.other); return out;
  }
  const px = (iso) => X((vi(iso) + (+iso.slice(8, 10) - 1) / 30 + 0.5) / view.length);
  const sbM = momOf('superbloom'), beM = momOf('berlin');
  const hopeA = ax('hope'), relM = hopeA.release.slice(0, 7);
  const prevM = albMonths[albMonths.indexOf(relM) - 1];
  const afterAvg = (() => { const xs = albMonths.slice(albMonths.indexOf(relM) + 1); return xs.reduce((a, m) => a + tot(m), 0) / xs.length; })();
  const beforeAvg = (() => { const i = albMonths.indexOf(relM); const xs = albMonths.slice(Math.max(0, i - 12), i); return xs.reduce((a, m) => a + tot(m), 0) / xs.length; })();
  const FOUND = '2024-06';
  const quietMonths = albMonths.indexOf(FOUND) - albMonths.indexOf(ax('blues').release.slice(0, 7));
  const LOCALCOVER = { blues: B + 'raye/cover-blues.jpg', symphony: B + 'raye/cover-symphony.jpg', hope: B + 'raye/cover-hope.jpg' }; // Cover-Dateien von dir
  const SLEEVES = ['blues', 'symphony', 'hope'].map((k) => { const a = ax(k); return { k, a, cover: LOCALCOVER[k] ?? (a.coverTrack ? albumCover('raye', a.coverTrack) : null) }; });
  let hovC = $state(null), hovS = $state(null);

  // ---------- Kapitel 2: Rewind (Videorekorder) ----------
  const LOGO = true; // public/raye/superbloom-logo.png (Logo 2025, von dir geliefert; Nutzungsrechte vor Veröffentlichung prüfen)
  const dmax = Math.max(...MOM.flatMap((m) => m.days.map((d) => d.minutes)));
  const symA = ax('symphony');
  const bsRows = albMonths.filter((m) => m >= FOUND).map((m) => ({ m, b: ax('blues').monthly[m] ?? 0, l: ax('symphony').monthly[m] ?? 0, v: (ax('blues').monthly[m] ?? 0) + (ax('symphony').monthly[m] ?? 0) }));
  const bsYears = [...new Set(bsRows.map((r) => r.m.slice(0, 4)))].map((y) => { const rs = bsRows.filter((r) => r.m.startsWith(y)); return { y, rs, tot: rs.reduce((x, r) => x + r.v, 0), part: y === FOUND.slice(0, 4) }; });
  const bsYMax = Math.max(...bsYears.map((y) => y.tot)), bsTot = bsRows.reduce((x, r) => x + r.v, 0);
  const TAPES = [
    { id: 'superbloom', mom: sbM, osd: 'AUG 30 2025', label: 'SUPERBLOOM 25', items: [
      { kind: 'video', src: B + 'raye/superbloom-escapism.mp4', poster: B + 'raye/superbloom-escapism-poster.jpg', cap: 'Escapism.' },
      { src: B + 'raye/superbloom.jpg', cap: 'Superbloom, Munich: an evening set' }] },
    { id: 'symphony', mom: null, osd: 'LIVE ALBUM', label: 'SYMPHONY', items: [
      { kind: 'video', src: B + 'raye/rah-black-mascara.mp4', poster: B + 'raye/rah-black-mascara-poster.jpg', cap: 'Black Mascara.' },
      { kind: 'video', src: B + 'raye/rah-oscar-winning-tears.mp4', poster: B + 'raye/rah-oscar-winning-tears-poster.jpg', cap: 'Oscar Winning Tears.' },
      { kind: 'video', src: B + 'raye/rah-thrill-is-gone.mp4', poster: B + 'raye/rah-thrill-is-gone-poster.jpg', cap: 'The Thrill Is Gone, with Requiem.' }] },
    { id: 'berlin', mom: beM, osd: 'JAN 24 2026', label: 'BERLIN 26', items: [
      { kind: 'video', src: B + 'raye/berlin-concert.mp4', poster: B + 'raye/berlin-video-poster.jpg', cap: 'WHERE IS MY HUSBAND!' },
      { kind: 'video', src: B + 'raye/tour-nightclub.mp4', poster: B + 'raye/tour-nightclub-poster.jpg', cap: 'The nightclub section' },
      { src: B + 'raye/berlin-blue.jpg', cap: 'Blue hour on the big screen' }, { src: B + 'raye/berlin-red.jpg', cap: 'The red act' }, { src: B + 'raye/berlin-arches.jpg', cap: 'The arches' },
      { src: B + 'raye/berlin-clouds.jpg', cap: 'Clouds over the stage' }, { src: B + 'raye/berlin-arena.jpg', cap: 'After the show' }] },
  ];
  let tapeId = $state(null), phase = $state('idle'), itemIdx = $state(0), liveHost, timers = [];
  const tape = $derived(TAPES.find((t) => t.id === tapeId));
  const item = $derived(tape ? tape.items[itemIdx] : null);
  const clearT = () => { timers.forEach(clearTimeout); timers = []; };
  const insert = (id) => { clearT(); tapeId = id; itemIdx = 0; phase = 'load'; const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches; timers.push(setTimeout(() => (phase = 'play'), reduce ? 0 : 2200)); };
  const eject = () => { clearT(); tapeId = null; phase = 'idle'; };
  const rewind = () => { if (tapeId) insert(tapeId); };
  const pick = (i) => { itemIdx = i; };
  onDestroy(() => clearT());

  // ---------- Kapitel 3: Sucher ----------
    
  // ---------- Kapitel 4: Tapes ----------
  let tab = $state('solo');
  const y = (n) => raye.yearly.find((x) => x.year === n);
  const sh26 = Math.round(y(2026).share * 100), sh25 = Math.round(y(2025).share * 100);
  const fmax = Math.max(...raye.featureCandidates.map((f) => f.minutes));
  const tmax = Math.max(...raye.topTracks.map((t) => t.minutes)), shmax = Math.max(...raye.neighboursAll.slice(0, 5).map((x) => x[1]));
</script>

<section id="raye" style="--wa:#F25C6E" aria-label="Special chapter · RAYE, the artist who stayed">
  <RayeReveal />
  <WorldEntrance kind="curtain"
    eyebrow="WORLD SIX · THE ARTIST WHO STAYED" numeral="06" title="More than" em="a statistic."
    lead="A story told through listening patterns and one personal concert memory."
    chips={[{ id: 'raye-thread', n: '01', label: 'The stairs' }, { id: 'raye-live', n: '02', label: 'Rewind' }, { id: 'raye-orbit', n: '03', label: 'The tapes' }]}
    palette={{ a1: '#F25C6E', a2: '#FFC25C', a3: '#8a1634', bg: '#0b0206' }} />

  <div class="tw-sec flat rye" style="--a1:#E9B96A;--a2:#C2203F;--a3:#8a1634;--bg:#12050c">
    <div class="tw-glow" aria-hidden="true"></div>

    <!-- 01 REGEN UNTER DER WOLKE -->
    <div id="raye-thread" class="vch" bind:this={host}>
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={1} title="The stairs" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Out of the dark. <em>Up to the light.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Climb the stairs step by step, from the dark into her world.</p>
      </div>
      <RayeCurtain months={albMonths} rows={albMonths.map((m) => ({ s: share[M.findIndex((x) => x.month === m)] ?? 0, t: tot(m), blues: ax('blues')?.monthly[m] ?? 0, symphony: ax('symphony')?.monthly[m] ?? 0, hope: ax('hope')?.monthly[m] ?? 0, other: ax('other')?.monthly[m] ?? 0, mini: Object.fromEntries(raye.releases.map((x) => [x.key, x.monthly[m] ?? 0])) }))} minis={raye.releases.map((x) => ({ k: x.key, name: x.name, cover: albumCover('raye', x.coverTrack) }))} albums={SLEEVES.map((x) => ({ k: x.k, name: x.a.name, short: ASHORT[x.k], release: x.a.release, cover: x.cover }))} found={albMonths.indexOf(FOUND)} quiet={quietMonths} />
    </div>


      </div>

  <BeatScreen shape="pills" ask="What share of my 2026 listening was RAYE?" value={sh26} suffix=" %" guess="Maybe one in ten." line="of my minutes were RAYE." em={`In March alone: ${Math.round(raye.peak.sharePercent)} %.`} colors={['#FFC25C', '#E0263F', '#8a1634']} bpm={8} />

  <div class="tw-sec flat rye" style="--a1:#E9B96A;--a2:#C2203F;--a3:#8a1634;--bg:#12050c">
    <div class="tw-glow" aria-hidden="true"></div>

    <!-- 02 REWIND: VIDEORECORDER -->
    <div id="raye-live" class="vch" bind:this={liveHost}>
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={2} title="Rewind" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Three tapes, <em>two nights.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Pick a ticket to put the tape in the player, then see what my listening did around that day.</p>
      </div>
      <div class="vhs" use:cinematicReveal={{ y: 40 }}>
        
        <div class="tix" class:compact={!!tapeId}>
            <div class="tcol"><button class="tkt sb" class:on={tapeId === 'superbloom'} onclick={() => insert('superbloom')} aria-label="Superbloom Festival 2025, 30 August, Olympiapark Munich. Play the tape">
            <span class="main"><i class="c1"></i><i class="st"></i>
              <span class="lg">{#if LOGO}<img src={B + 'raye/superbloom-logo.png'} alt="Superbloom 2025" />{:else}SUPERBLOOM{/if}</span>
              <span class="ln"><b>WEEKEND TICKET · DAY 1</b>Olympiapark München</span></span>
            <span class="stub"><em>SAT</em><b>30</b><em>AUG 2025</em></span>
          </button></div>
            <div class="tcol"><button class="tkt be" class:on={tapeId === 'berlin'} onclick={() => insert('berlin')} aria-label="RAYE in Berlin, Uber Arena, 24 January 2026. Play the tape">
            <span class="main"><span class="oval"><small>THE OH-SO FABULOUS GAL</small><b>RAYE</b></span><span class="ph" style="--p:url('{B}raye/berlin-portrait.jpg')"></span><span class="ln"><b>LIVE IN BERLIN</b>Uber Arena</span><i class="s1">★</i><i class="s2">★</i></span>
            <span class="stub"><small>YOU WENT TO SEE</small><b>RAYE</b><em>★★★★★</em><span>SAT 24 JAN 2026</span><u></u></span>
          </button></div>
            <div class="tcol"><button class="tkt sy" class:on={tapeId === 'symphony'} onclick={() => insert('symphony')} aria-label="My 21st Century Symphony, live at the Royal Albert Hall. Play the tape">
            <span class="main"><span class="cv" style="--p:url('{B}raye/cover-symphony.jpg')"></span><span class="tt"><small>RAYE</small><b>My 21<sup>st</sup> Century Symphony.</b><i>LIVE · ROYAL ALBERT HALL</i></span><span class="so">THE ALBUM I HEARD LIVE ON SCREEN</span></span>
            <span class="stub"><small>LIVE ALBUM</small><b>♪</b><em>w/ The Heritage Orchestra</em><u></u></span>
          </button></div>
        </div>
        <div class="show" class:open={!!tapeId}>
          <div class="showin">
        <div class="deck">
          <div class="crt">
            <div class="scr" class:play={phase === 'play'}>
              {#if phase === 'play' && item}
                {#key tapeId + itemIdx}
                  <div class="bk" style="--bgimg:url('{item.poster ?? item.src}')"></div>
                  {#if item.kind === 'video'}<video controls playsinline preload="none" poster={item.poster} src={item.src} aria-label={item.cap}></video>{:else}<img src={item.src} alt={item.cap} />{/if}
                {/key}
                <span class="osd tl">PLAY <Ti kind="play" size=".8em" /></span><span class="osd br">{tape.osd}</span>
              {:else if phase === 'idle'}
                <span class="osd mid">INSERT TAPE</span>
              {/if}
              <div class="stat" class:on={phase !== 'play'}></div>
              <div class="trk" class:on={phase === 'load'}></div><div class="trk t2" class:on={phase === 'load'}></div>
              <div class="scan"></div><div class="vig"></div>
              {#if phase === 'load'}<span class="osd tl"><Ti kind="play" size=".8em" /> LOADING</span>{/if}
            </div>
          </div>
          <div class="vcr">
            <div class="slot"><span class="cass" class:in={!!tape}>{#if tape}<b>{tape.label}</b>{/if}</span></div>
            <div class="led" aria-hidden="true">{#if tape}{tape.osd}{:else}--:--:--{/if}</div>
            <div class="btns"><button onclick={rewind} aria-label="Rewind and play again"><Ti kind="rew" /></button><button onclick={rewind} aria-label="Play from the start"><Ti kind="play" /></button><button onclick={eject} aria-label="Eject tape"><Ti kind="eject" /></button></div>
          </div>
          <div class="reel" role="group" aria-label="Choose a clip on this tape">{#if tape && tape.items.length > 1}{#each tape.items as it, i}<button class="th" class:on={itemIdx === i} aria-pressed={itemIdx === i} aria-label={it.cap} onclick={() => pick(i)} style="--t:url('{it.poster ?? it.src}')">{#if it.kind === 'video'}<i>▶</i>{/if}</button>{/each}{/if}</div>
          {#if phase === 'play' && item && item.kind === 'video'}<p class="cap"><b>{item.cap}</b></p>{/if}
        </div>
          {#key tapeId}
          <div class="tdat">
            {#if tape}
              {#if tape.mom}{@const bf = tape.mom.beforeMinutes}{@const af = tape.mom.afterMinutes}{@const mx = Math.max(bf, af)}<p class="tag">TWO WEEKS EACH SIDE OF {tape.id === 'berlin' ? 'BERLIN' : 'SUPERBLOOM'}</p>
              <div class="ba"><div><span>14 days before</span><i style="--w:{(bf / mx) * 100}%"></i><b>{fmt(bf)}<small> min</small></b></div><div><span>14 days after</span><i style="--w:{(af / mx) * 100}%"></i><b>{fmt(af)}<small> min</small></b></div></div>
              <p class="ins">I played her <b>{Math.round(bf / Math.max(af, 1))}×</b> as much in the two weeks before the show as in the two weeks after.</p>
              {#if tape.id === 'berlin'}<p class="ins">Here she announced her new album, <i>THIS MUSIC MAY CONTAIN HOPE</i>. Once it came out I played it on repeat: <b>{fmt(hopeMar)} min</b> in March, <b>{fmt(hopeApr)} min</b> in April.</p>{/if}
              {:else}
              <p class="tag">MY 21ST CENTURY BLUES + SYMPHONY: THE SAME SONGS, STUDIO AND LIVE</p>
              <div class="pair"><div><img src={SLEEVES[0].cover} alt="Cover of My 21st Century Blues" /><span>Studio</span></div><i aria-hidden="true">+</i><div><img src={SLEEVES[1].cover} alt="Cover of My 21st Century Symphony" /><span>Live</span></div><div class="pt"><b>{fmt(bsTot)}<small> min</small></b><em>both together, since June 2024</em></div></div>
              <p class="ins">Of these, I played <b>{fmt(bsYears[0].tot)} min</b> in the first seven months, <b>{fmt(bsYears[1].tot)} min</b> in 2025 and <b>{fmt(bsYears[2].tot)} min</b> in 2026 so far.</p>
              {/if}
            {/if}
          </div>
          {/key}
          </div>
        </div>
      </div>
    </div>

      </div>

  <BeatScreen shape="pills" ask="How many minutes of RAYE did I play on the day of the Berlin concert?" value={Math.round(beM.onTheDay)} suffix=" min" guess="Maybe 30." line="Not a single one." em="I was busy being there." colors={['#FFC25C', '#E0263F', '#8a1634']} bpm={8} />

  <div class="tw-sec flat rye" style="--a1:#E9B96A;--a2:#C2203F;--a3:#8a1634;--bg:#12050c">
    <div class="tw-glow" aria-hidden="true"></div>

    <!-- 04 TAPES -->
    <div id="raye-orbit" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={3} title="The tapes" center /></div>
        <h3 class="vch-h" use:cinematicReveal>The tapes I <em>played most.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Ranked by minutes, not plays: short and sped-up songs get many plays but fewer minutes.</p>
      </div>
      <div class="rack" use:cinematicReveal={{ y: 40 }}>
        <div class="tapes">
          <div class="vbtn" role="group" aria-label="Tape type">{#each [['solo', 'Her songs'], ['feat', 'Features'], ['first', 'First heard']] as [k, l]}<button class:on={tab === k} aria-pressed={tab === k} onclick={() => (tab = k)}>{l}</button>{/each}</div>
          {#if tab === 'solo'}
            <ol class="vts">{#each raye.topTracks as t, i}<li style="--w:{(100 * t.minutes) / tmax}%;--i:{i}"><div class="vt" use:hoverPlay={{ title: t.title, artist: 'RAYE' }}><span class="win"></span><span class="lab"><b>{i + 1} · {t.title}</b><em>{t.plays} plays</em></span><span class="tp"><SongPreview title={t.title} artist="RAYE" size="sm" tone="#E9B96A" /></span><span class="strp"><b>{fmt(t.minutes)}</b>min</span></div></li>{/each}</ol>
          {:else if tab === 'feat'}
            <ol class="vts">{#each raye.featureCandidates.slice(0, 8) as f, i}<li style="--w:{(100 * f.minutes) / fmax}%;--i:{i}"><div class="vt" use:hoverPlay={{ title: f.title, artist: f.artist }}><span class="win"></span><span class="lab"><b>{i + 1} · {f.title.replace(/\s*\((feat|with)\.?[^)]*\)/i, '')}</b><em>{f.artist} · {f.plays} plays</em></span><span class="tp"><SongPreview title={f.title} artist={f.artist} size="sm" tone="#E9B96A" /></span><span class="strp"><b>{fmt(f.minutes)}</b>min</span></div></li>{/each}</ol>

          {:else}
            <ol class="vts"><li style="--w:90%;--i:0"><div class="vt" use:hoverPlay={{ title: raye.firstObserved.title, artist: 'RAYE' }}><span class="win"></span><span class="lab"><b>{raye.firstObserved.title}</b><em>First observed play: {dateLabel(raye.firstObserved.date)}</em></span><span class="tp"><SongPreview title={raye.firstObserved.title} artist="RAYE" size="sm" tone="#E9B96A" /></span></div></li></ol>
            <p class="ins">That was {Math.floor(fgap / 12)} years and {fgap % 12} months before she took over my listening.</p>
          {/if}
        </div>
        <div class="shelf">
          <p class="tag">NEXT TO HER ON THE SHELF</p>
          <p class="fine">Artists I played in the same sessions as her. A taller spine means more sessions together.</p>
          <div class="spines">{#each raye.neighboursAll.slice(0, 5) as [id, sh, , lift], i}<div class="sp" style="--f:{sh / shmax};--i:{i};--k:{['#E9B96A', '#E4405F', '#F6E7CF', '#D98C6A', '#B9788A'][i]}" title="{nameOf(id)}: {lift}× more often together than by chance"><b>{nameOf(id)}</b></div>{/each}</div>
          <div class="slabs">{#each raye.neighboursAll.slice(0, 5) as [id, sh]}<p><b>{sh}</b><small>sessions</small></p>{/each}</div>
        </div>
      </div>
    </div>
  </div>

  <BeatScreen shape="pills" kicker="One voice, all year" line="Now I know who stayed." em="But how does one song turn into hours?" next={{ to: 'rabbit-hole', label: 'Enter world 07' }} colors={['#E0263F', '#3a6a9c', '#FFC25C']} bpm={8} />
</section>

<style>
  :global(.rye) { background: linear-gradient(#100B1E, transparent min(18vh, 10rem), transparent calc(100% - min(18vh, 10rem)), #100B1E), radial-gradient(ellipse at 50% -10%, rgba(214,40,70,.42), transparent 62%), repeating-linear-gradient(90deg, #2b0612 0 44px, #3a0919 44px 88px, #2b0612 88px 132px) !important; }
  :global(.rye .vch-h) { font: 650 clamp(2.2rem, min(4vw, 6vh), 5.6rem)/1 var(--font-family, 'Syne', sans-serif) !important; letter-spacing: -.02em !important; color: #F6E7CF !important; }
  :global(.rye .vch-h em) { background: none !important; -webkit-text-fill-color: #E9B96A; color: #E9B96A !important; font-style: normal; }
  :global(.rye .how li::before) { background: #E9B96A; color: #2b0612; }
  :global(.rye .vch-q) { color: #F3C9A6; }
  .bulbs { position: absolute; top: 0; left: 0; right: 0; height: 22px; background: radial-gradient(circle at 11px 11px, #FFE9B8 0 3.5px, rgba(255,200,120,.45) 4px, transparent 9px) 0 0 / 34px 22px repeat-x; z-index: 5; animation: twinkle 3s ease-in-out infinite; }
  .bulbs.sm { height: 16px; background-size: 26px 16px; background-image: radial-gradient(circle at 8px 8px, #fff3d0 0 2.5px, rgba(255,200,120,.5) 3px, transparent 7px); }
  @keyframes twinkle { 50% { opacity: .65; } }
  /* ---- 01 Regen und Cover ---- */
  .rstage { position: relative; flex: 1; min-height: clamp(22rem, 44vh, 44rem); border-radius: 20px; overflow: hidden; background: radial-gradient(ellipse at 50% 0, rgba(120,150,255,.28), transparent 55%), linear-gradient(180deg, #12050c, #1c0710 60%, #0a0206); box-shadow: inset 0 0 120px rgba(0,0,0,.75), 0 0 0 1px rgba(233,185,106,.4); }
  .curt { position: absolute; top: 0; bottom: 0; width: 11%; background: repeating-linear-gradient(90deg, #5a0e22 0 16px, #340716 16px 32px); opacity: .92; z-index: 6; box-shadow: 0 0 40px rgba(0,0,0,.8); } .curt.l { left: 0; clip-path: polygon(0 0, 100% 0, 38% 100%, 0 100%); } .curt.r { right: 0; clip-path: polygon(0 0, 100% 0, 100% 100%, 62% 100%); }
  .smoke { position: absolute; inset: 0; z-index: 1; background: radial-gradient(ellipse 40% 24% at 20% 70%, rgba(255,214,170,.12), transparent), radial-gradient(ellipse 46% 26% at 78% 60%, rgba(255,160,150,.1), transparent); animation: drift 16s ease-in-out infinite alternate; } @keyframes drift { to { transform: translateX(4%); } }
  .cloud { position: absolute; left: 4%; right: 4%; top: 12px; width: 92%; height: 24%; z-index: 3; filter: drop-shadow(0 14px 34px rgba(120,150,255,.65)); }
  .flash { position: absolute; left: 0; right: 0; top: 0; height: 60%; z-index: 4; pointer-events: none; background: radial-gradient(ellipse at var(--fx, 45%) 0, rgba(210,225,255,.55), transparent 60%); opacity: 0; animation: zap 11s infinite; } @keyframes zap { 0%, 93%, 100% { opacity: 0; } 94% { opacity: 1; } 95% { opacity: .15; } 96.5% { opacity: .8; } }
  .rain { position: absolute; left: 0; right: 0; top: 0; bottom: 0; z-index: 5; }
  .dr { all: unset; position: absolute; top: 20%; height: var(--len); width: 14px; transform: translateX(-50%); cursor: pointer; display: block; }
  .dr i { position: absolute; left: 50%; top: 0; bottom: 0; width: 3px; transform: translateX(-50%) scaleY(0); transform-origin: top; border-radius: 3px; background: linear-gradient(transparent, var(--c) 40%, var(--c)); box-shadow: 0 0 10px color-mix(in oklab, var(--c) 60%, transparent); transition: transform 1.3s cubic-bezier(.3,.7,.2,1) var(--d), width .2s; }
  .dr i::after { content: ''; position: absolute; left: 50%; bottom: -3px; width: 9px; aspect-ratio: 1; border-radius: 50%; background: var(--c); transform: translateX(-50%); box-shadow: 0 0 12px var(--c); }
  .rstage.drawn .dr i { transform: translateX(-50%) scaleY(1); } .dr.on i { width: 6px; filter: brightness(1.4); } .dr:focus-visible { outline: 2px solid #fff; }
  .tk { position: absolute; top: 30%; z-index: 7; transform: translateX(-50%) rotate(-4deg); display: grid; padding: .35rem .8rem; background: linear-gradient(135deg, #F7ECD8, #E3C99A); color: #4b0f1e; border-radius: 6px; box-shadow: 0 8px 20px -6px #000; pointer-events: none; -webkit-mask: radial-gradient(circle at 0 50%, transparent 5px, #000 6px) left / 51% 100% no-repeat, radial-gradient(circle at 100% 50%, transparent 5px, #000 6px) right / 51% 100% no-repeat; mask: radial-gradient(circle at 0 50%, transparent 5px, #000 6px) left / 51% 100% no-repeat, radial-gradient(circle at 100% 50%, transparent 5px, #000 6px) right / 51% 100% no-repeat; }
  .tk.t2 { top: 20%; transform: translateX(-50%) rotate(3deg); }
  .tk b { font: 800 clamp(0.75rem, .9vw, 1.05rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .16em; } .tk span { font: 500 clamp(.95rem, 1.2vw, 1.5rem) var(--font-body, 'DM Sans', sans-serif); }
  .floor { position: absolute; left: 0; right: 0; bottom: 0; height: 30%; z-index: 4; background: linear-gradient(180deg, rgba(0,0,0,.05), rgba(0,0,0,.2) 12%, #2b0d12 13%, #4a1a1c 45%, #1a0608), repeating-linear-gradient(90deg, transparent 0 7%, rgba(0,0,0,.35) 7% calc(7% + 2px)); border-top: 2px solid rgba(233,185,106,.55); box-shadow: 0 -20px 50px rgba(233,185,106,.1); }
  .slv { all: unset; cursor: pointer; position: absolute; bottom: 7%; z-index: 8; width: clamp(7rem, 11vw, 14rem); transform: translateX(-50%) rotate(var(--rot, -3deg)); display: grid; gap: .45rem; transition: transform .35s cubic-bezier(.3,.8,.3,1); }
  .slv:nth-of-type(2n) { --rot: 3deg; } .slv.on, .slv:focus-visible { transform: translateX(-50%) translateY(-1.2rem) rotate(0) scale(1.07); }
  .cover { position: relative; display: block; aspect-ratio: 1; border-radius: 4px; overflow: hidden; background: linear-gradient(135deg, color-mix(in oklab, var(--c) 70%, #000), #1a0608); box-shadow: 0 24px 40px -14px #000, 0 0 0 1px rgba(255,255,255,.25), 0 0 50px -8px var(--c); }
  .cover img { width: 100%; height: 100%; object-fit: contain; display: block; background: #0a0206; } .cover em { position: absolute; inset: 0; display: grid; place-items: center; padding: .8rem; text-align: center; font: 500 clamp(1rem, 1.4vw, 1.7rem)/1.05 var(--font-body, 'DM Sans', sans-serif); color: #FFF3D8; }
  .cover::after { content: ''; position: absolute; inset: 0; background: linear-gradient(115deg, rgba(255,255,255,.28), transparent 35%); pointer-events: none; }
  .lbl { display: grid; text-align: center; font: 600 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; text-shadow: 0 2px 8px #000; } .lbl b { font: 500 clamp(1rem, 1.3vw, 1.6rem) var(--font-body, 'DM Sans', sans-serif); color: var(--c); }
  .dry { position: absolute; top: 38%; z-index: 7; padding: 0 1rem; box-sizing: border-box; text-align: center; font: 500 clamp(1.05rem, 1.35vw, 1.7rem)/1.15 var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; text-shadow: 0 0 14px #000; pointer-events: none; }
  .yl span { position: absolute; bottom: .5rem; z-index: 9; transform: translateX(-50%); font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; }
  .rd { margin: 0; text-align: center; font: 500 clamp(.95rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #F6E7CF; min-height: 2.6em; } .rd b { color: #FFE9B8; }

  /* ---- Gesamtlook: schwarze Bühne, roter Satin, Messing, Videokassette ---- */
  :global(.rye) { background: linear-gradient(#100B1E, transparent min(18vh, 10rem), transparent calc(100% - min(18vh, 10rem)), #100B1E), radial-gradient(ellipse at 50% -10%, rgba(214,40,70,.5), transparent 60%), radial-gradient(ellipse at 50% 110%, rgba(214,40,70,.3), transparent 60%), #0b0206 !important; }
  .tag { margin: 0; font: 700 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; color: #FFC25C; }
  .fine { margin: 0; font: 500 clamp(.8rem, .95vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #d8c6a8; }
  .zbtn { position: absolute; left: 12%; top: 2.2rem; z-index: 9; display: flex; gap: .5rem; } .zb { all: unset; cursor: pointer; padding: .4rem 1rem; border-radius: 999px; background: rgba(10,2,6,.75); border: 1.5px solid rgba(233,185,106,.6); font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .08em; text-transform: uppercase; color: #F6E7CF; } .zb.on { background: #E9B96A; color: #2a0a10; } .zb:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  .dr i { width: var(--w, 3px); } .dr { width: max(14px, var(--w, 3px)); }

  /* ---- 02 Videorekorder ---- */
  .vhs { display: grid; grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr); gap: clamp(1rem, 2vw, 2.6rem); flex: 1; min-height: 0; } @media (max-width: 1000px) { .vhs { grid-template-columns: 1fr; } }
  .deck { display: grid; grid-template-rows: auto auto auto auto; gap: .6rem; align-content: start; min-height: 0; }
  .crt { padding: clamp(.8rem, 1.2vw, 1.6rem); border-radius: 34px; background: linear-gradient(145deg, #4a4a4f, #1d1d20); box-shadow: 0 0 0 3px #0b0b0d, 0 30px 70px -26px #000, inset 0 0 20px rgba(255,255,255,.08); }
  .scr { position: relative; height: clamp(17rem, 35vh, 36rem); border-radius: 26px / 20px; overflow: hidden; background: #050507; box-shadow: inset 0 0 60px #000, 0 0 40px rgba(120,160,255,.15); display: grid; place-items: center; isolation: isolate; }
  .scr .bk { position: absolute; inset: 0; background: var(--bgimg) center / cover; filter: blur(26px) brightness(.45); transform: scale(1.2); }
  .scr img, .scr video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; display: block; filter: contrast(1.08) saturate(1.15) sepia(.12); z-index: 1; animation: vhsin .9s steps(14) 1; } @keyframes vhsin { 0% { transform: translateX(-3%) skewX(4deg); filter: hue-rotate(40deg) blur(3px); } 40% { transform: translateX(2%); } }
  .osd { position: absolute; z-index: 6; font: 700 clamp(1.1rem, 1.7vw, 2.2rem) 'Courier New', ui-monospace, monospace; letter-spacing: .08em; color: #FFB43A; text-shadow: 0 0 8px rgba(255,160,40,.8), 2px 0 0 rgba(255,0,60,.5), -2px 0 0 rgba(0,200,255,.4); } .osd.tl { left: 1.4rem; top: 1.1rem; } .osd.br { right: 1.4rem; top: 1.1rem; } .osd.mid { position: relative; font-size: clamp(1.6rem, 2.6vw, 3.4rem); animation: blink 1.1s steps(2) infinite; } @keyframes blink { 50% { opacity: .15; } }
  .stat { position: absolute; inset: 0; z-index: 3; opacity: 0; pointer-events: none; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.4 -.35'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); animation: noise .35s steps(4) infinite; transition: opacity .5s; } .stat.on { opacity: .75; } @keyframes noise { 25% { background-position: -40px 30px; } 50% { background-position: 60px -50px; } 75% { background-position: -80px -20px; } }
  .trk { position: absolute; left: 0; right: 0; height: 12%; z-index: 4; opacity: 0; pointer-events: none; background: linear-gradient(transparent, rgba(255,255,255,.55), rgba(255,255,255,.1), transparent); filter: blur(1px); mix-blend-mode: screen; } .trk.on { opacity: 1; animation: roll 1.1s linear infinite; } .trk.t2 { height: 3%; animation-duration: .6s; animation-direction: reverse; } @keyframes roll { from { top: -14%; } to { top: 104%; } }
  .scan { position: absolute; inset: 0; z-index: 5; pointer-events: none; background: repeating-linear-gradient(transparent 0 2px, rgba(0,0,0,.22) 2px 3px); mix-blend-mode: multiply; } .vig { position: absolute; inset: 0; z-index: 5; pointer-events: none; background: radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.65)); }
  .vcr { display: grid; grid-template-columns: minmax(0, 1.2fr) auto auto; align-items: center; gap: 1rem; padding: .8rem 1.2rem; border-radius: 10px; background: linear-gradient(#37373b, #202023); box-shadow: 0 0 0 2px #0b0b0d, 0 14px 30px -14px #000; }
  .slot { position: relative; height: 3.2rem; border-radius: 4px; background: #060607; box-shadow: inset 0 3px 8px #000; overflow: hidden; } .cass { position: absolute; left: 6%; right: 6%; top: 14%; bottom: -80%; background: #121214; border: 2px solid #3a3a3e; border-radius: 4px; display: grid; place-items: start center; padding-top: .45rem; transform: translateY(120%); transition: transform 1s cubic-bezier(.3,.8,.3,1); } .cass.in { transform: translateY(0); } .cass b { font: 500 clamp(.9rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #2a0a10; background: #F1E6C8; padding: .15rem .7rem; border-radius: 3px; }
  .led { font: 700 clamp(1rem, 1.3vw, 1.6rem) 'Courier New', ui-monospace, monospace; color: #ff4b3a; background: #0a0304; padding: .2rem .8rem; border-radius: 4px; text-shadow: 0 0 8px #ff3a2a; letter-spacing: .1em; }
  .btns { display: flex; gap: .4rem; } .btns button { all: unset; cursor: pointer; width: 2.6rem; height: 2.2rem; display: grid; place-items: center; border-radius: 4px; background: linear-gradient(#55555a, #2a2a2d); box-shadow: 0 2px 0 #000; color: #eee; font-size: 1rem; } .btns button:hover { filter: brightness(1.3); } .btns button:focus-visible { outline: 2px solid #FFC25C; outline-offset: 2px; }
  .reel { display: flex; gap: .5rem; min-height: clamp(3.2rem, 7vh, 5rem); } .th { all: unset; cursor: pointer; position: relative; flex: 1; max-width: 9rem; height: clamp(3.2rem, 7vh, 5rem); border-radius: 6px; background: #0a0206 var(--t) center / cover no-repeat; box-shadow: 0 0 0 1px rgba(255,255,255,.25); opacity: .6; transition: opacity .2s, transform .2s; display: grid; place-items: center; } .th:hover { opacity: 1; transform: translateY(-2px); } .th.on { opacity: 1; box-shadow: 0 0 0 2px #FFC25C; } .th i { font-style: normal; color: #fff; background: rgba(0,0,0,.55); border-radius: 50%; width: 1.6rem; height: 1.6rem; display: grid; place-items: center; font-size: .75rem; }
  .cap { margin: 0; } .cap b { font: 500 clamp(1.05rem, 1.3vw, 1.5rem) var(--font-body, 'DM Sans', sans-serif); color: #F6E7CF; }
  .side { display: grid; grid-template-rows: auto auto auto minmax(0, 1fr); gap: clamp(.6rem, 1.2vw, 1.4rem); min-height: 0; align-content: start; }
  /* Tickets */
 .side { container-type: inline-size; }
  .tkt { all: unset; cursor: pointer; box-sizing: border-box; display: grid; grid-template-columns: minmax(0, 1fr) 22cqw; aspect-ratio: 4.3 / 1; filter: drop-shadow(0 18px 24px rgba(0,0,0,.55)); transition: transform .3s cubic-bezier(.3,.8,.3,1); } .tkt:hover, .tkt.on { transform: translateY(-4px) rotate(-.6deg); } .tkt.on { filter: drop-shadow(0 0 22px rgba(255,194,92,.5)) drop-shadow(0 18px 24px rgba(0,0,0,.55)); } .tkt:focus-visible { outline: 3px solid #fff; outline-offset: 4px; }
  .tkt .main, .tkt .stub { position: relative; overflow: hidden; display: grid; min-width: 0; } .tkt .main { border-radius: 14px 0 0 14px; padding: 2.2cqw 3cqw; } .tkt .stub { border-radius: 0 14px 14px 0; border-left: 3px dotted rgba(0,0,0,.45); place-content: center; text-align: center; gap: .4cqw; padding: 1.4cqw; }
  .tkt .main::after, .tkt .stub::before { content: ''; position: absolute; top: 50%; width: 3.4cqw; aspect-ratio: 1; margin-top: -1.7cqw; border-radius: 50%; background: #0b0206; z-index: 3; } .tkt .main::after { right: -1.7cqw; } .tkt .stub::before { left: -1.7cqw; }
  /* Superbloom 2025 */
  .sb .main { background: linear-gradient(135deg, #F9CFE3, #D3C0F2); align-content: space-between; } .sb .stub { background: #261B5E; color: #F9CFE3; } .sb .stub b { font: 800 8cqw/.9 var(--font-family, 'Syne', sans-serif); color: #14B09A; -webkit-text-stroke: 2px #261B5E; paint-order: stroke fill; } .sb .stub em { font: normal 800 2.2cqw var(--font-family, 'Syne', sans-serif); letter-spacing: .12em; }
  .sb .c1 { position: absolute; right: -5cqw; top: -5cqw; width: 18cqw; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle, #E91E7A 0 28%, #8C1F80 29% 52%, #EB5C57 53%); } .sb .st { position: absolute; right: 12%; bottom: 1.4cqw; width: 5.4cqw; aspect-ratio: 1; background: #BBA8D8; clip-path: polygon(50% 0, 62% 30%, 98% 20%, 72% 48%, 100% 78%, 62% 68%, 50% 100%, 38% 68%, 0 78%, 28% 48%, 2% 20%, 38% 30%); }
  .sb .lg { position: relative; z-index: 2; display: block; } .sb .lg img { height: 11cqw; width: auto; display: block; } .sb .ln { position: relative; z-index: 2; display: grid; font: 600 2.1cqw var(--font-body, 'DM Sans', sans-serif); color: #261B5E; } .sb .ln b { font: 800 1.9cqw var(--font-family, 'Syne', sans-serif); letter-spacing: .12em; }
  /* Tour Berlin */
  .be .main { background: #E8261E; color: #17090b; grid-template-columns: auto auto 1fr; grid-template-rows: 1fr auto; gap: 1cqw 2.6cqw; align-items: center; } .be .stub { background: #FF7A8F; color: #17090b; }
  .be .oval { display: grid; place-content: center; text-align: center; padding: .6cqw 3cqw; border-radius: 50%; border: 3px solid #17090b; box-shadow: inset 0 0 0 3px #F3E6A8; } .be .oval small { font: 700 1.25cqw var(--font-body, 'DM Sans', sans-serif); letter-spacing: .05em; white-space: nowrap; } .be .oval b { font: 800 5.4cqw/.9 var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; }
  .be .ph { width: 13.5cqw; aspect-ratio: 1; border-radius: 50%; background: var(--p) center / cover; border: 3px solid #F3E6A8; box-shadow: 0 0 0 3px #17090b; } .be .ln { grid-column: 1 / -1; display: flex; flex-wrap: wrap; gap: 0 2cqw; align-items: baseline; font: 600 2.1cqw var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; } .be .ln b { font: 800 3.1cqw var(--font-family, 'Syne', sans-serif); letter-spacing: .05em; }
  .pair { display: flex; align-items: flex-end; gap: 1.2rem; margin-top: .9rem; } .pair > div { display: grid; gap: .3rem; justify-items: start; } .pair img { width: clamp(5rem, 8vw, 9rem); aspect-ratio: 1; object-fit: cover; border-radius: 4px; box-shadow: 0 0 0 2px rgba(255,240,220,.5), 0 8px 18px -8px #000; } .pair b { font: 650 clamp(1.4rem, 2vw, 2.4rem)/1 var(--font-family, 'Syne', sans-serif); color: #FFF0DC; letter-spacing: -.02em; } .pair b small { font: 600 .75em var(--font-body, 'DM Sans', sans-serif); opacity: .6; } .pair span { font: 700 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #FFC25C; } .pt { display: grid; gap: .3rem; align-self: center; margin-left: 1rem; } .pt em { font: 500 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #EBD7C2; } .pair i { font-style: normal; align-self: center; font: 700 2rem var(--font-body, 'DM Sans', sans-serif); color: #FFC25C; }
  .ins { margin: .9rem 0 0; font: 500 clamp(1rem, 1.25vw, 1.4rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; } .ins b { color: #FFD9A0; font-weight: 700; }
  .shelf .fine { margin: 0 0 1.4rem; } .shelf { gap: .9rem; } .spines .sp { position: relative; display: grid; place-items: end center; padding-bottom: .9rem; box-sizing: border-box; background: linear-gradient(90deg, #0d0a0c, #26191d 40%, #0d0a0c) !important; box-shadow: inset 0 0 0 1px rgba(241,230,200,.28); border-radius: 3px 3px 0 0; } .spines .sp b { writing-mode: vertical-rl; transform: rotate(180deg); font: 700 clamp(1rem, 1.2vw, 1.45rem) var(--font-body, 'DM Sans', sans-serif); color: #F6E7CF; letter-spacing: .06em; white-space: nowrap; } .slabs b { font: 800 clamp(1.1rem, 1.5vw, 1.8rem)/1 var(--font-family, 'Syne', sans-serif) !important; }
  .tl { margin-top: 1.4rem; } .tlb { display: flex; align-items: end; gap: 2px; height: clamp(5rem, 11vh, 8rem); border-bottom: 1px solid rgba(233,185,106,.4); } .tlb i { flex: 1; height: var(--h); background: #7a4a55; border-radius: 2px 2px 0 0; } .tlb i.mk { background: #FFD9A0; box-shadow: 0 0 10px rgba(255,217,160,.6); } .tll { position: relative; height: 4.6rem; margin-top: .5rem; } .tll p { position: absolute; top: 0; margin: 0; width: 12rem; transform: translateX(-50%); text-align: center; font: 500 clamp(.85rem, 1vw, 1.1rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; } .tll p b { display: block; color: #FFD9A0; letter-spacing: .12em; text-transform: uppercase; font-size: .85em; } .tll p.l { transform: none; text-align: left; } .tll p.r { transform: translateX(-100%); text-align: right; }
  .bsy2 { display: grid; grid-template-columns: 7fr 12fr 11fr; gap: .9rem; align-items: end; } .by .bsb { margin: 0; } .yl { margin: .35rem 0 0; font: 700 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; } .yl small { margin-left: .4rem; font-weight: 500; color: #D9C3AE; } .yt { margin: 0; font: 700 clamp(1.1rem, 1.5vw, 1.8rem)/1.1 var(--font-family, 'Syne', sans-serif); color: #FFF0DC; } .yt small { font: 600 .75em var(--font-body, 'DM Sans', sans-serif); opacity: .65; }
  .bsb i { position: relative; } .bsb i u { position: absolute; left: 0; right: 0; top: 0; background: #FFC25C; border-radius: 2px 2px 0 0; } .lgd { margin: .2rem 0 .4rem; font: 500 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #D9C3AE; } .lgd span { display: inline-block; width: .8em; height: .8em; border-radius: 2px; margin: 0 .4em 0 .8em; vertical-align: -.05em; } .lgd .k1 { background: #F25C6E; margin-left: 0; } .lgd .k2 { background: #FFC25C; }
  .bsb { display: flex; align-items: flex-end; gap: 2px; height: clamp(4.5rem, 11vh, 7rem); border-bottom: 1px solid rgba(243,217,184,.45); } .bsb i { flex: 1; height: max(var(--h), 2px); background: linear-gradient(0deg, #8a1634, #F25C6E); border-radius: 2px 2px 0 0; } .bsy { display: flex; justify-content: space-between; font: 600 clamp(0.75rem,.85vw,1rem) var(--font-body,'DM Sans',sans-serif); color: #D9C3AE; margin: .3rem 0 .6rem; }
  .tix.compact .be .ph { width: 11cqw; } .tix.compact .be .ln { display: none; }
  .be .s1, .be .s2 { position: absolute; font-style: normal; color: #F3E6A8; font-size: 3cqw; } .be .s1 { right: 2cqw; top: 1cqw; } .be .s2 { left: 40%; bottom: 7cqw; font-size: 2.2cqw; }
  .be .stub small { font: 700 1.4cqw var(--font-body, 'DM Sans', sans-serif); letter-spacing: .08em; white-space: nowrap; } .be .stub b { font: 800 5.6cqw/1 var(--font-family, 'Syne', sans-serif); color: #F3E6A8; } .be .stub em { font-style: normal; font-size: 1.9cqw; } .be .stub span { font: 800 1.8cqw var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; } .be .stub u { display: block; height: 3cqw; margin-top: .6cqw; background: repeating-linear-gradient(90deg, #17090b 0 2px, transparent 2px 4px, #17090b 4px 5px, transparent 5px 8px); }
  /* Symphony */
  .sy .main { background: #5C0F1E; color: #F3DDC8; grid-template-columns: auto 1fr; grid-template-rows: 1fr auto; gap: .8cqw 2.6cqw; align-items: center; } .sy .stub { background: #F3DDC8; color: #5C0F1E; }
  .sy .cv { width: 13cqw; aspect-ratio: 1; background: var(--p) center / cover #2a0610; border-radius: 4px; box-shadow: 0 0 0 2px #F3DDC8; } .sy .tt { display: grid; gap: .5cqw; } .sy .tt small { font: 800 1.9cqw var(--font-family, 'Syne', sans-serif); letter-spacing: .1em; } .sy .tt b { font: 800 4.2cqw/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.01em; } .sy .tt sup { font-size: .55em; } .sy .tt i { font: 700 1.7cqw var(--font-body, 'DM Sans', sans-serif); font-style: normal; letter-spacing: .1em; opacity: .85; }
  .sy .so { grid-column: 1 / -1; font: 700 1.55cqw var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; border-top: 1px solid rgba(243,221,200,.4); padding-top: .8cqw; white-space: nowrap; }
  .sy .stub small { font: 800 1.4cqw var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; } .sy .stub b { font: 500 7cqw/1 var(--font-body, 'DM Sans', sans-serif); } .sy .stub em { font: normal 600 1.5cqw var(--font-body, 'DM Sans', sans-serif); } .sy .stub u { display: block; height: 3cqw; margin-top: .6cqw; background: repeating-linear-gradient(90deg, #5C0F1E 0 2px, transparent 2px 4px, #5C0F1E 4px 5px, transparent 5px 8px); }
  .tdat { display: grid; gap: .5rem; padding: clamp(.8rem, 1.2vw, 1.4rem); border-radius: 14px; background: linear-gradient(160deg, rgba(10,2,6,.82), rgba(60,10,26,.5)); border: 1px solid rgba(233,185,106,.4); min-height: 0; align-content: start; animation: dkin .5s ease; } @keyframes dkin { from { opacity: 0; transform: translateY(10px); } }
  .tbars { position: relative; display: flex; align-items: end; gap: 2px; height: clamp(4rem, 9vh, 8rem); border-bottom: 1px solid rgba(233,185,106,.45); } .tbars i { flex: 1; height: var(--h); border-radius: 3px 3px 0 0; background: #b2455a; } .tbars i.day { background: #FF3B4E; box-shadow: 0 0 14px #FF3B4E; min-height: 100%; opacity: .4; }
  .wt { position: absolute; top: 0; transform: translateX(-50%); white-space: nowrap; font: 500 clamp(1rem, 1.3vw, 1.6rem) var(--font-body, 'DM Sans', sans-serif); color: #FFE9B8; text-shadow: 0 0 10px #000; }
  .nums b { white-space: nowrap; } .nums { column-gap: 3.2rem !important; } .nums { display: grid; grid-template-columns: repeat(2, auto); justify-content: start; gap: 1rem 2.4rem; gap: .6rem; } .nums b { display: block; font: 650 clamp(1.6rem, 2.3vw, 2.9rem)/1 var(--font-family, 'Syne', sans-serif); color: #FFF3D8; } .nums span { font: 500 clamp(0.75rem, .85vw, 1rem)/1.25 var(--font-body, 'DM Sans', sans-serif); color: #D9BFA8; }
  .tdat small { font: 500 clamp(0.75rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A08C; } .tx2 { margin: 0; font: 500 clamp(1.1rem, 1.5vw, 1.8rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9C4; }

  /* ---- 03 Kamera und Sucher ---- */
  .cam { display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 2.2fr); gap: clamp(1rem, 2vw, 2.6rem); flex: 1; min-height: 0; align-items: center; } @media (max-width: 1000px) { .cam { grid-template-columns: 1fr; } .camsvg { max-height: 16rem; } }
  .camsvg { width: 100%; max-height: 46vh; filter: drop-shadow(0 30px 40px rgba(0,0,0,.6)); } .recd { animation: blink 1.1s steps(2) infinite; }
  .cright { display: grid; grid-template-rows: auto auto; gap: clamp(.8rem, 1.6vw, 1.8rem); min-height: 0; }
  .vf { position: relative; min-height: clamp(12rem, 22vh, 22rem); padding: clamp(1.4rem, 2vw, 2.4rem); border-radius: 12px; background: radial-gradient(ellipse at 50% 40%, #2a1a1d, #0a0506 75%); box-shadow: inset 0 0 80px #000, 0 0 0 4px #1c1c1f, 0 0 0 6px #3a3a3f; overflow: hidden; display: grid; align-content: center; gap: .4rem; } .vf::after { content: ''; position: absolute; inset: 0; background: repeating-linear-gradient(transparent 0 2px, rgba(0,0,0,.25) 2px 3px); pointer-events: none; }
  .vf .cn { position: absolute; width: 2.4rem; height: 2.4rem; border: 3px solid rgba(255,255,255,.85); } .cn.tl { left: 1rem; top: 1rem; border-right: 0; border-bottom: 0; } .cn.tr { right: 1rem; top: 1rem; border-left: 0; border-bottom: 0; } .cn.bl { left: 1rem; bottom: 1rem; border-right: 0; border-top: 0; } .cn.br { right: 1rem; bottom: 1rem; border-left: 0; border-top: 0; }
  .vf .bat { display: inline-flex; gap: 2px; } .vf .bat i { width: .5em; height: .9em; background: #fff; display: block; } .vf .bat i.e { background: transparent; box-shadow: inset 0 0 0 1px #fff; }
  .vf .rec, .vf .bat, .vf .dt, .vf .mt { position: absolute; z-index: 2; font: 700 clamp(.9rem, 1.2vw, 1.5rem) 'Courier New', ui-monospace, monospace; color: #fff; text-shadow: 0 0 6px rgba(255,255,255,.6); } .vf .rec { left: 4rem; top: 1.2rem; display: flex; align-items: center; gap: .5rem; } .vf .rec i { width: .9rem; height: .9rem; border-radius: 50%; background: #FF2B3B; box-shadow: 0 0 10px #FF2B3B; animation: blink 1.1s steps(2) infinite; } .vf .bat { right: 4rem; top: 1.2rem; } .vf .dt { left: 4rem; bottom: 1.2rem; color: #FFB43A; } .vf .mt { right: 4rem; bottom: 1.2rem; font-size: clamp(0.75rem, .9vw, 1.1rem); }
  .vf .bt { margin: 0; font: 650 clamp(2rem, 3vw, 3.8rem)/1.05 var(--font-family, 'Syne', sans-serif); color: #FFF3D8; position: relative; z-index: 2; } .vf .bw { margin: 0; font: 700 clamp(.8rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #FFC25C; position: relative; z-index: 2; } .vf .memtxt { margin: .4rem 0 0; font: 500 clamp(1.3rem, 1.9vw, 2.3rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #F6E7CF; max-width: 38ch; position: relative; z-index: 2; }
  .film { position: relative; padding: clamp(1.4rem, 1.8vw, 2.2rem) clamp(.8rem, 1.2vw, 1.4rem); background: #0d0d10; border-radius: 6px; box-shadow: 0 20px 40px -20px #000; display: grid; gap: .8rem; } .film::before, .film::after { content: ''; position: absolute; left: 0; right: 0; height: .9rem; background: repeating-linear-gradient(90deg, transparent 0 .5rem, #f1e6c8 .5rem 1.1rem, transparent 1.1rem 1.8rem); opacity: .85; -webkit-mask: linear-gradient(#000 0 0); } .film::before { top: .35rem; } .film::after { bottom: .35rem; }
  .frames { display: grid; grid-template-columns: repeat(2, 1fr); gap: .8rem; } .fr { display: grid; gap: .1rem; padding: .7rem .9rem; border-radius: 4px; background: linear-gradient(135deg, #2b1a1c, #170b0d); border: 2px solid #3a2a2c; } .fr.peak { background: linear-gradient(135deg, #5b1625, #2a0a10); border-color: #FFC25C; box-shadow: 0 0 26px -6px #FFC25C; }
  .fr b { font: 650 clamp(2rem, 3vw, 3.8rem)/1 var(--font-family, 'Syne', sans-serif); color: #FFF3D8; } .fr span { font: 700 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #E7C9B4; } .fr em { font: normal 600 clamp(.85rem, 1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #FFC25C; }
  .wk { width: 100%; height: clamp(4rem, 9vh, 8rem); display: block; } .fn { margin: 0; font: 500 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #C9B49E; }

  /* ---- 04 Videokassetten ---- */
  .rack { display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr); gap: clamp(1rem, 2vw, 2.6rem); flex: 1; min-height: 0; } @media (max-width: 1000px) { .rack { grid-template-columns: 1fr; } }
  .tapes { display: grid; gap: .7rem; align-content: start; min-height: 0; }
  .vbtn { display: flex; gap: .5rem; flex-wrap: wrap; } .vbtn button { all: unset; cursor: pointer; padding: .45rem 1.1rem; border-radius: 4px; background: linear-gradient(#55555a, #2a2a2d); box-shadow: 0 2px 0 #000; font: 700 clamp(.78rem, .92vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-transform: uppercase; color: #eee; } .vbtn button.on { background: linear-gradient(#E0263F, #8a1634); color: #fff; } .vbtn button:focus-visible { outline: 2px solid #FFC25C; outline-offset: 2px; }
  .vts { list-style: none; margin: 0; padding: 0; display: grid; gap: .5rem; }
  .vts li { width: max(var(--w), 30rem); transition: transform .3s cubic-bezier(.3,.8,.3,1); animation: tin .6s cubic-bezier(.2,.8,.2,1) both; animation-delay: calc(var(--i) * 70ms); } @keyframes tin { from { opacity: 0; transform: translateX(-30px); } } .vts li:hover { transform: translateX(14px); }
  .vt { display: grid; grid-template-columns: 2.6rem minmax(0, 1fr) clamp(4.4rem, 6vw, 6.4rem); align-items: stretch; gap: .5rem; padding: .35rem .5rem; border-radius: 8px; background: linear-gradient(#26262a, #0d0d0f); box-shadow: 0 0 0 2px #0b0b0d, 0 10px 18px -10px #000, inset 0 1px 0 rgba(255,255,255,.12); }
  .vt { position: relative; } .vt .tp { position: absolute; left: .6rem; top: 50%; transform: translateY(-50%); z-index: 2; }
  .vt .win { align-self: center; height: 1.6rem; border-radius: 3px; background: #050506; box-shadow: inset 0 0 0 2px #3a3a3e; }
  .vt .lab { display: grid; align-content: center; gap: 0; padding: .1rem .8rem; border-radius: 3px; background: repeating-linear-gradient(transparent 0 1.4rem, rgba(70,90,140,.25) 1.4rem calc(1.4rem + 1px)), #F1E6C8; color: #2a0a10; min-width: 0; } .vt .lab b { font: 500 clamp(1rem, 1.3vw, 1.6rem)/1.1 var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .vt .lab em { font: normal 600 clamp(0.75rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #7a3a3a; }
  .vt .strp { display: grid; place-content: center; text-align: center; border-radius: 3px; background: #E0563F; color: #fff; font: 700 clamp(0.75rem, .75vw, .85rem)/1.1 var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; } .vt .strp b { display: block; font: 800 clamp(1.5rem, 2.1vw, 2.5rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; }
  .shelf { align-self: start; display: grid; grid-template-rows: auto auto auto auto; align-content: start; gap: .6rem; padding: clamp(1rem, 1.6vw, 2rem); border-radius: 14px; background: linear-gradient(180deg, rgba(10,2,6,.7), rgba(60,10,26,.45)); border: 1px solid rgba(233,185,106,.4); min-height: 0; }
  .spines { display: flex; align-items: end; gap: clamp(.4rem, .8vw, 1rem); border-bottom: 10px solid #5a2f1e; padding: 0 .6rem; box-shadow: 0 10px 0 -4px #2a140c; min-height: clamp(12rem, 30vh, 26rem); }
  .sp { position: relative; flex: 1; max-width: 6.4rem; height: var(--h); border-radius: 5px 5px 0 0; background: linear-gradient(90deg, #0b0b0d, #2b2b2f 40%, #0b0b0d); box-shadow: inset 0 0 0 2px #1a1a1d; display: grid; place-items: center; animation: tin .7s cubic-bezier(.2,.8,.2,1) both; animation-delay: calc(var(--i) * 90ms); transition: transform .3s; } .sp:hover { transform: translateY(-.8rem); }
  .sp span { writing-mode: vertical-rl; transform: rotate(180deg); padding: .8rem .3rem; background: #F1E6C8; border-radius: 3px; height: 72%; display: grid; place-items: center; } .sp span b { font: 500 clamp(1.1rem, 1.5vw, 1.8rem) var(--font-body, 'DM Sans', sans-serif); color: #2a0a10; white-space: nowrap; }
  .sp small { position: absolute; bottom: -4.4rem; left: 50%; transform: translateX(-50%); width: calc(100% + 1.4rem); text-align: center; font: 500 clamp(0.75rem, .72vw, .85rem)/1.25 var(--font-body, 'DM Sans', sans-serif); color: #d8c6a8; } .spines { margin-bottom: 0; } .sp small b { display: block; font: 800 clamp(1.4rem, 1.9vw, 2.3rem)/1 var(--font-family, 'Syne', sans-serif); color: #F1E6C8; letter-spacing: -.02em; }
  @media (prefers-reduced-motion: reduce) { .bulbs, .lp i { animation: none; } .dr i, .slv, .flash, .smoke, .stat, .trk, .osd, .scr img, .scr video, .vts li, .sp, .tdat, .recd, .vf .rec i { transition: none !important; animation: none !important; } .trk.on { opacity: 0; } }

  /* ---- Kapitel 1, Aufwertung: Scheinwerfer, Blitz, Regenvorhang, Publikum ---- */
  .rstage { background: radial-gradient(ellipse at 50% 0, rgba(233,120,170,.32), transparent 58%), radial-gradient(ellipse at 50% 100%, rgba(224,38,63,.28), transparent 60%), linear-gradient(180deg, #0a0309, #1a0612 55%, #070206); }
  .cloud { filter: drop-shadow(0 16px 40px rgba(240,110,170,.55)) drop-shadow(0 -4px 14px rgba(255,214,170,.35)); }
  .dr i { width: var(--w); border-radius: 0; background: repeating-linear-gradient(101deg, transparent 0 5px, var(--c) 5px 6.4px, transparent 6.4px 11px), linear-gradient(90deg, transparent, color-mix(in oklab, var(--c) 28%, transparent), transparent); -webkit-mask-image: linear-gradient(transparent, #000 28%, #000 88%, transparent); mask-image: linear-gradient(transparent, #000 28%, #000 88%, transparent); box-shadow: none; animation: fall .55s linear infinite; filter: drop-shadow(0 0 5px color-mix(in oklab, var(--c) 70%, transparent)); }
  .dr i::after { bottom: -2px; width: 130%; aspect-ratio: 5; border-radius: 50%; background: radial-gradient(ellipse, color-mix(in oklab, var(--c) 80%, #fff) 0, transparent 70%); box-shadow: none; opacity: .75; -webkit-mask: none; mask: none; }
  .dr.on i { width: var(--w); filter: brightness(1.7) drop-shadow(0 0 14px var(--c)); }
  @keyframes fall { to { background-position: -11px 56px, 0 0; } }
  .beam { position: absolute; top: 4%; bottom: 8%; width: 24%; transform: translateX(-50%); z-index: 4; pointer-events: none; mix-blend-mode: screen; clip-path: polygon(45% 0, 55% 0, 100% 100%, 0 100%); background: linear-gradient(180deg, color-mix(in oklab, var(--c) 40%, #fff) 0, color-mix(in oklab, var(--c) 55%, transparent) 40%, transparent 96%); opacity: .34; filter: blur(1.5px); animation: sway 7s ease-in-out infinite alternate; } .beam:nth-of-type(2) { animation-delay: -2.5s; } .beam:nth-of-type(3) { animation-delay: -5s; }
  @keyframes sway { from { transform: translateX(-50%) skewX(-3deg); opacity: .26; } to { transform: translateX(-50%) skewX(3deg); opacity: .4; } }
  .bolt { position: absolute; left: 45%; top: 12%; height: 48%; width: auto; z-index: 4; pointer-events: none; opacity: 0; overflow: visible; filter: drop-shadow(0 0 10px #fff) drop-shadow(0 0 26px rgba(255,170,210,.9)); animation: zap 11s infinite; } .bolt polyline { fill: none; stroke: #fff; stroke-width: 3.4; stroke-linejoin: bevel; }
  .crowd { position: absolute; left: 0; right: 0; bottom: 0; height: 9%; z-index: 7; pointer-events: none; background: radial-gradient(circle at 50% 120%, rgba(255,194,92,.0), transparent), radial-gradient(circle 15px at 18px 26px, #050104 0 14px, transparent 15px) 0 0 / 56px 100% repeat-x, radial-gradient(ellipse 30px 40px at 18px 74px, #050104 0 29px, transparent 30px) 0 0 / 56px 100% repeat-x, radial-gradient(circle 17px at 46px 40px, #0a0206 0 16px, transparent 17px) 0 0 / 71px 100% repeat-x, radial-gradient(ellipse 34px 46px at 46px 90px, #0a0206 0 33px, transparent 34px) 0 0 / 71px 100% repeat-x, linear-gradient(180deg, transparent 55%, #050104 56%); } 
  .yl span { text-shadow: 0 0 8px #000; }
  @media (prefers-reduced-motion: reduce) { .beam, .bolt, .dr i { animation: none !important; } .bolt { opacity: 0; } }

  /* ---- Ruhe-Pass Kapitel 1: Regen oben, Cover unten, große Hover-Spalten, keine Streifen/Linien ---- */
  .rstage { min-height: clamp(27rem, 58vh, 48rem); }
  .dr { top: 14%; height: 56%; width: var(--slot); min-width: 12px; }
  .dr i { top: 0; bottom: auto; height: var(--len); }
  .dr::before { content: ''; position: absolute; inset: 0 8% 0; border-radius: 10px; background: linear-gradient(180deg, transparent, color-mix(in oklab, var(--c) 22%, transparent) 70%, color-mix(in oklab, var(--c) 6%, transparent)); opacity: 0; transition: opacity .2s; } .dr.on::before, .dr:hover::before { opacity: 1; }
  .floor { height: 32%; background: linear-gradient(180deg, transparent, rgba(30,8,14,.7) 40%, #1a0608); border-top: 0; box-shadow: none; }
  .slv { bottom: 9%; width: clamp(6rem, 8.6vw, 11rem); } .beam { opacity: .18; } .dry { top: 30%; }

  /* ---- Ruhe-Pass Kapitel 2: erst Ticket wählen, dann Player und Diagramm ---- */
  .vhs { display: flex; flex-direction: column; gap: clamp(1.4rem, 3.4vh, 2.4rem); } .tix { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(1rem, 2vw, 2.2rem); } .tcol { container-type: inline-size; }
  .step { margin: 0; display: flex; align-items: center; gap: .8rem; font: 500 clamp(.95rem, 1.15vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9C4; } .step b { display: grid; place-items: center; width: 1.9rem; aspect-ratio: 1; border-radius: 50%; border: 1px solid rgba(233,185,106,.7); color: #E9B96A; font-size: .85rem; }
  .step.s2 { grid-column: 1 / -1; } .tix { align-items: start; } .tcol :global(.tkt) { width: 100%; display: grid; }
  .show { display: grid; grid-template-rows: 0fr; opacity: 0; transition: grid-template-rows .8s cubic-bezier(.3,.8,.3,1), opacity .6s ease .15s; } .show.open { grid-template-rows: 1fr; opacity: 1; }
  .showin { overflow: hidden; min-height: 0; display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); gap: clamp(1.4rem, 3vw, 3rem); align-items: start; padding-bottom: .5rem; }
  .expl { margin: 0; font: 500 clamp(1.05rem, 1.35vw, 1.6rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #F3D9C4; }
  @media (max-width: 1000px) { .tix { grid-template-columns: 1fr; } .showin { grid-template-columns: 1fr; } }

  /* ---- Kapitel 1 neu: die Leuchttafel. Eine Glühbirnen-Säule pro Monat, Farbe = Album, Poster darunter ---- */
  .mqb { position: relative; display: grid; gap: 0; } .mqf { position: relative; border-radius: 1.2rem; padding: clamp(3.4rem, 7vh, 4.6rem) clamp(1rem, 2.4vw, 2.6rem) clamp(2rem, 4vh, 2.8rem); background: linear-gradient(180deg, #1c0610, #12040a); border: 1px solid rgba(233,185,106,.55); box-shadow: 0 0 0 5px #12040a, 0 0 0 6px rgba(233,185,106,.25), 0 30px 60px -30px #000, inset 0 0 90px rgba(224,38,63,.12); }
  .mqf::before, .mqf::after { content: ''; position: absolute; left: 1.2rem; right: 1.2rem; height: 10px; background: radial-gradient(circle at 50% 50%, #FFE9B8 0 2.2px, rgba(255,200,120,.35) 3px, transparent 6px) 0 0 / 26px 10px repeat-x; animation: twinkle 3s ease-in-out infinite; } .mqf::before { top: .7rem; } .mqf::after { bottom: .7rem; animation-delay: -1.4s; }
  .zbtn { position: absolute; left: clamp(1rem, 2.4vw, 2.6rem); top: 1.8rem; z-index: 3; } .tgs { position: absolute; left: clamp(1rem, 2.4vw, 2.6rem); right: clamp(1rem, 2.4vw, 2.6rem); top: 1.9rem; height: 2.6rem; pointer-events: none; } .tgs span { position: absolute; top: 0; transform: translateX(-50%); display: grid; text-align: center; padding: .25rem .7rem; border-radius: 6px; background: linear-gradient(135deg, #F7ECD8, #E3C99A); color: #4b0f1e; font: 500 .85rem var(--font-body, 'DM Sans', sans-serif); box-shadow: 0 6px 14px -6px #000; } .tgs b { font: 800 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; }
  .cols { position: relative; display: grid; grid-template-columns: repeat(var(--n), minmax(0, 1fr)); gap: 0; margin-top: 2.2rem; }
  .col { all: unset; position: relative; cursor: pointer; display: grid; align-items: end; justify-items: center; padding: .5rem 0 1.6rem; border-radius: .6rem; transition: background .2s, opacity .25s; } .col:hover, .col.on, .col:focus-visible { background: rgba(255,226,170,.09); } .col:focus-visible { outline: 2px solid #FFE9B8; }
  .cols.hov .col:not(.on) { opacity: .6; }
  .stack { width: 100%; display: flex; flex-direction: column-reverse; align-items: center; gap: clamp(.14rem, .3vw, .3rem); }
  .bb { width: min(62%, 1.5rem); aspect-ratio: 1; border-radius: 50%; background: rgba(255,226,170,.1); box-shadow: inset 0 0 0 1px rgba(255,226,170,.16); } .bb.lit { background: radial-gradient(circle at 35% 30%, #fff, var(--c) 55%, color-mix(in oklab, var(--c) 60%, #000)); box-shadow: 0 0 10px color-mix(in oklab, var(--c) 70%, transparent), 0 0 2px #fff6; opacity: 0; transition: opacity .35s ease calc(var(--i, 0) * 0ms); }
  .mqb.drawn .bb.lit { opacity: 1; transition: opacity .45s ease calc(var(--r) * 24ms + var(--di, 0ms)); } .col:nth-child(n) .bb.lit { --di: calc(var(--i) * 14ms); } .col.on .bb.lit { filter: brightness(1.35); }
  .mk { position: absolute; left: 50%; bottom: .2rem; transform: translateX(-50%); white-space: nowrap; font: 700 clamp(0.75rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; pointer-events: none; }
  .dry { position: absolute; left: 0; top: 24%; padding: 0 1.2rem; box-sizing: border-box; text-align: center; font: 500 clamp(1.05rem, 1.35vw, 1.7rem)/1.15 var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; text-shadow: 0 0 14px #000, 0 0 4px #000; pointer-events: none; }
  .posters { position: relative; height: clamp(10rem, 18vw, 14rem); margin: 0 clamp(1rem, 2.4vw, 2.6rem); }
  .pst { all: unset; cursor: pointer; position: absolute; top: .9rem; transform: translateX(-50%); display: grid; justify-items: center; gap: .4rem; width: clamp(5.6rem, 8vw, 9rem); transition: transform .3s cubic-bezier(.3,.8,.3,1); } .pst:hover, .pst.on, .pst:focus-visible { transform: translateX(-50%) translateY(-.4rem); } .pst:focus-visible .cv2 { outline: 2px solid #FFE9B8; }
  .nt { position: absolute; top: -.9rem; width: 0; height: 0; border: .45rem solid transparent; border-bottom: .6rem solid var(--c); border-top: 0; }
  .cv2 { display: block; width: 100%; aspect-ratio: 1; border-radius: 4px; overflow: hidden; background: linear-gradient(135deg, color-mix(in oklab, var(--c) 70%, #000), #1a0608); box-shadow: 0 20px 30px -14px #000, 0 0 0 1px rgba(255,255,255,.25), 0 0 34px -10px var(--c); } .cv2 img { width: 100%; height: 100%; object-fit: contain; display: block; background: #0a0206; } .cv2 em { display: grid; place-items: center; height: 100%; padding: .5rem; text-align: center; font: 500 1rem/1.05 var(--font-body, 'DM Sans', sans-serif); color: #FFF3D8; }
  .lb2 { display: grid; text-align: center; font: 600 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; } .lb2 b { font: 500 clamp(1rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: var(--c); }
  @media (max-width: 800px) { .mqf { padding-top: 5.2rem; } .zbtn { flex-wrap: wrap; } }
  @media (prefers-reduced-motion: reduce) { .mqf::before, .mqf::after { animation: none; } .bb.lit { transition: none !important; opacity: 1 !important; } }
  .tix:not(.compact) { grid-template-columns: minmax(0, 1fr); width: min(48rem, 100%); margin-inline: auto; gap: clamp(.9rem, 2vh, 1.5rem); } .tix { animation: tixin .5s cubic-bezier(.2,.8,.2,1); } @keyframes tixin { from { opacity: .4; transform: translateY(10px); } }
  .vch-sub { max-width: 60rem; margin-inline: auto; text-wrap: balance; }
  .ins { font-size: clamp(1rem, 1.25vw, 1.45rem); line-height: 1.4; color: #F3D9C4; } .ins b { color: #E9B96A; }
  .fine.first { margin: .8rem 0 0; font-size: clamp(.9rem, 1.05vw, 1.2rem); color: #D9C3AE; } .fine.first b { color: #E9B96A; }
  .ba { display: grid; gap: 1rem; } .ba div { display: grid; grid-template-columns: 9rem minmax(0, 1fr) auto; align-items: center; gap: 1rem; } .ba span { font: 600 clamp(1rem, 1.25vw, 1.45rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9C4; } .ba i { display: block; height: clamp(1.4rem, 3vh, 2.2rem); width: var(--w); min-width: 4px; border-radius: 4px; background: linear-gradient(90deg, #8a1634, #E0263F 60%, #FFC25C); } .ba b { font: 700 clamp(1.6rem, 2.3vw, 2.9rem)/1 var(--font-family, 'Syne', sans-serif); color: #FFF3D8; } .ba b small { font: 600 .75em var(--font-body, 'DM Sans', sans-serif); opacity: .7; }
  .memtxt { font-size: clamp(1.25rem, 1.8vw, 2.1rem) !important; line-height: 1.35 !important; }
  .spines { --H: clamp(11rem, 28vh, 20rem); height: var(--H); min-height: 0 !important; } .spines .sp { height: calc(var(--H) * var(--f)) !important; max-width: none; } .slabs { display: flex; gap: clamp(.4rem, .8vw, 1rem); padding: .8rem .6rem 0; } .slabs p { flex: 1; margin: 0; min-width: 0; display: grid; justify-items: center; text-align: center; gap: .15rem; } .slabs b { font: 700 clamp(1rem, 1.25vw, 1.45rem)/1.15 var(--font-body, 'DM Sans', sans-serif); color: #FFF3D8; overflow-wrap: normal; hyphens: none; font-size: clamp(.85rem, 1vw, 1.2rem); } .slabs small { font: 500 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #D9C3AE; }
</style>
