<script>
  // SPECIAL CHAPTER · RAYE: The Artist Who Stayed (Szene 06). Stil: ihre Shows (roter Satin, schwarze Bühne, Glühbirnen) plus Videokassetten-Rückblick.
  // Kapitel: 1 Regen unter der Wolke (Zeitleiste, Zoom) · 2 Rewind (Videorekorder, Tickets, Live) · 3 Sucher der Kamera (Daten und Erinnerung) · 4 Tapes (Tracklist).
  import { onMount } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { raye, nameOf, fmt, pct, monthLabel, dateLabel, albumCover } from './data.js';

  // PERSÖNLICH: hier den eigenen Erinnerungstext eintragen. Er wird bewusst als Erinnerung gekennzeichnet, nicht als Messwert.
  const MEMORY = { title: 'A concert in Berlin', when: 'January 2026', text: 'Add your own words here: what the evening was like.' };
  const B = import.meta.env?.BASE_URL ?? '/'; // GitHub Pages: Projekt liegt unter /<repo>/
  const M = raye.monthly, share = raye.monthlyShare;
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
  const tot = (m) => ALB.reduce((a, x) => a + (x.monthly[m] ?? 0), 0);
  const dom = (m) => ALB.reduce((best, x) => ((x.monthly[m] ?? 0) > (best.monthly[m] ?? 0) ? x : best), ALB[3]).key;
  let zoom = $state(false);
  const view = $derived(zoom ? albMonths.filter((m) => m >= '2025-08') : albMonths);
  const mxv = $derived(Math.max(...view.map(tot)));
  const X = (f) => 11 + f * 78; // Platz für die Vorhänge
  const vi = (iso) => view.indexOf(iso.slice(0, 7));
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
  const TAPES = [
    { id: 'superbloom', mom: sbM, osd: 'AUG 30 2025', label: 'SUPERBLOOM 25', items: [
      { kind: 'video', src: B + 'raye/superbloom-escapism.mp4', poster: B + 'raye/superbloom-escapism-poster.jpg', cap: 'Escapism. on the red stage, Superbloom (100 s)' },
      { src: B + 'raye/superbloom.jpg', cap: 'Superbloom, Munich: an evening set' }] },
    { id: 'symphony', mom: null, osd: 'LIVE ALBUM', label: 'SYMPHONY', items: [
      { kind: 'video', src: B + 'raye/rah-black-mascara.mp4', poster: B + 'raye/rah-black-mascara-poster.jpg', cap: 'Black Mascara., Royal Albert Hall (100 s)' },
      { kind: 'video', src: B + 'raye/rah-oscar-winning-tears.mp4', poster: B + 'raye/rah-oscar-winning-tears-poster.jpg', cap: 'Oscar Winning Tears., Royal Albert Hall (100 s)' },
      { kind: 'video', src: B + 'raye/rah-thrill-is-gone.mp4', poster: B + 'raye/rah-thrill-is-gone-poster.jpg', cap: 'The Thrill Is Gone, with Requiem., Royal Albert Hall (100 s)' }] },
    { id: 'berlin', mom: beM, osd: 'JAN 24 2026', label: 'BERLIN 26', items: [
      { kind: 'video', src: B + 'raye/berlin-concert.mp4', poster: B + 'raye/berlin-video-poster.jpg', cap: 'The red act, in motion' },
      { kind: 'video', src: B + 'raye/tour-nightclub.mp4', poster: B + 'raye/tour-nightclub-poster.jpg', cap: 'Tour, nightclub section (100 s)' },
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
  onMount(() => {
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting && !tapeId) { insert('berlin'); io.disconnect(); } }, { threshold: 0.5 }); io.observe(liveHost);
    return () => { io.disconnect(); clearT(); };
  });

  // ---------- Kapitel 3: Sucher ----------
  const around = ['2025-12', '2026-01', '2026-02'].map((k) => { const i = M.findIndex((m) => m.month === k); return { ...M[i], share: share[i] }; });
  const wk = raye.weeks, wmax = Math.max(...wk.map((w) => w.minutes));
  const inJan = (w) => { const d = new Date(w + 'T12:00:00'); const e = new Date(d.getTime() + 6 * 864e5); return (d.getFullYear() === 2026 && d.getMonth() === 0) || (e.getFullYear() === 2026 && e.getMonth() === 0 && e.getDate() >= 1 && d.getMonth() === 0); };

  // ---------- Kapitel 4: Tapes ----------
  let tab = $state('solo');
  const tmax = Math.max(...raye.topTracks.map((t) => t.minutes));
</script>

<section id="raye" aria-label="Special chapter · RAYE, the artist who stayed">
  <WorldEntrance kind="marquee"
    eyebrow="WORLD SIX · THE ARTIST WHO STAYED" numeral="06" title="Some artists become" em="more than a statistic."
    lead="A story told through listening patterns and one personal concert memory."
    chips={[{ id: 'raye-thread', n: '01', label: 'Rain under the cloud' }, { id: 'raye-live', n: '02', label: 'Rewind' }, { id: 'raye-note', n: '03', label: 'The viewfinder' }, { id: 'raye-orbit', n: '04', label: 'The tapes' }]}
    palette={{ a1: '#FFC25C', a2: '#E0263F', a3: '#8a1634', bg: '#0b0206' }} hint="the house lights go down" />

  <div class="tw-sec flat rye" style="--a1:#E9B96A;--a2:#C2203F;--a3:#8a1634;--bg:#12050c">
    <div class="tw-glow"></div>

    <!-- 01 REGEN UNTER DER WOLKE -->
    <div id="raye-thread" class="vch" bind:this={host}>
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={1} total={4} title="Rain under the cloud" /></div>
          <h3 class="vch-h" use:cinematicReveal>Sixteen dry months. <em>Then it rained RAYE.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>When did RAYE become my artist, and what did each album change?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span><b>Each drop is one month.</b> The longer it falls, the more minutes of RAYE.</span></li>
          <li><span>Hover a <b>cover</b> for its numbers. <b>Zoom in</b> to see her second album land in 2026.</span></li>
        </ol></details>
      </div>
      <div class="rstage" class:drawn use:cinematicReveal={{ y: 40 }}>
        <div class="curt l" aria-hidden="true"></div><div class="curt r" aria-hidden="true"></div>
        <div class="bulbs" aria-hidden="true"></div>
        <div class="smoke" aria-hidden="true"></div>
        <div class="zbtn"><button class="zb" class:on={!zoom} aria-pressed={!zoom} onclick={() => { zoom = false; hovC = null; }}>All years</button><button class="zb" class:on={zoom} aria-pressed={zoom} onclick={() => { zoom = true; hovC = null; }}>Zoom in: since Aug 2025</button></div>
        <svg class="cloud" viewBox="0 0 1000 150" preserveAspectRatio="none" aria-hidden="true">
          <defs><filter id="cl" x="-5%" y="-30%" width="110%" height="170%"><feTurbulence type="fractalNoise" baseFrequency=".011 .028" numOctaves="4" seed="7" result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale="34" /><feGaussianBlur stdDeviation="2.2" /></filter>
          <linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9c8d8" /><stop offset=".35" stop-color="#6d3f78" /><stop offset="1" stop-color="#1b0f2c" /></linearGradient></defs>
          <g filter="url(#cl)" fill="url(#cg)">{#each Array(24) as _, k}<ellipse cx={20 + k * 42} cy={50 + ((k * 37) % 5) * 6} rx={60 + ((k * 13) % 4) * 10} ry={34 + ((k * 7) % 3) * 9} />{/each}</g>
        </svg>
        <div class="flash" aria-hidden="true"></div>
        <svg class="bolt" viewBox="0 0 100 300" aria-hidden="true"><polyline points="54,0 41,66 60,70 33,148 53,152 20,282" /></svg>
        <div class="rain">
          {#each view as m, i}{@const t = tot(m)}{#if t >= 2}
            <button class="dr" class:on={hovC === i} style="left:{X((i + .5) / view.length)}%;--len:{Math.max(3, Math.sqrt(t / mxv) * 56)}%;--d:{i * (zoom ? 50 : 16)}ms;--w:{zoom ? 22 : 12}px;--c:{AC[dom(m)]}" aria-label="{monthLabel(m)}: {fmt(t)} minutes" onmouseenter={() => (hovC = i)} onfocus={() => (hovC = i)} onmouseleave={() => (hovC = null)}><i></i></button>
          {/if}{/each}
        </div>
        {#if zoom}<div class="tk" style="left:{px(sbM.date)}%"><b>SUPERBLOOM</b><span>{dateLabel(sbM.date)}</span></div>
        <div class="tk t2" style="left:{px(beM.date)}%"><b>BERLIN</b><span>{dateLabel(beM.date)}</span></div>{/if}
        <div class="floor" aria-hidden="true"></div>
        {#each SLEEVES.filter((x) => vi(x.a.release) >= 0) as sl}<span class="beam" style="left:{px(sl.a.release)}%;--c:{AC[sl.k]}" aria-hidden="true"></span>{/each}
        <div class="crowd" aria-hidden="true"></div>
        {#each SLEEVES.filter((x) => vi(x.a.release) >= 0) as sl}
          <button class="slv" class:on={hovS === sl.k} style="left:{px(sl.a.release)}%;--c:{AC[sl.k]}" aria-label="{sl.a.name}, released {dateLabel(sl.a.release)}" onmouseenter={() => (hovS = sl.k)} onfocus={() => (hovS = sl.k)} onmouseleave={() => (hovS = null)}>
            <span class="cover">{#if sl.cover}<img src={sl.cover} alt="Cover of {sl.a.name}" />{:else}<em>{sl.a.name}</em>{/if}</span>
            <span class="lbl"><b>{dateLabel(sl.a.release)}</b>{ASHORT[sl.k]}</span>
          </button>
        {/each}
        {#if !zoom}<span class="dry" style="left:{X(0)}%;width:{X(albMonths.indexOf(FOUND) / albMonths.length) - X(0)}%" aria-hidden="true">{quietMonths} months. The albums were out. I was not listening yet.</span>{/if}
        <div class="yl" aria-hidden="true">{#each view as m, i}{#if m.endsWith('-01') || (zoom && i % 2 === 0)}<span style="left:{X((i + .5) / view.length)}%">{zoom ? monthLabel(m, true) + " " + m.slice(2, 4) : m.slice(0, 4)}</span>{/if}{/each}</div>
      </div>
      <p class="rd" aria-live="polite">{#if hovS}{@const a = ax(hovS)}<b>{a.name}</b> · released {dateLabel(a.release)} · first played {dateLabel(a.firstListen)} · {fmt(a.totalMinutes)} min in total{#if hovS === 'hope'} · the month of release: {fmt(tot(prevM))} → {fmt(tot(relM))} min, then {fmt(afterAvg)} a month on average, against {fmt(beforeAvg)} before{/if}{:else if hovC !== null}<b>{monthLabel(view[hovC])}</b> · {fmt(tot(view[hovC]))} min of RAYE{#each ['blues', 'symphony', 'hope', 'other'] as k}{#if (ax(k).monthly[view[hovC]] ?? 0) >= 1} · <span style="color:{AC[k]}">{ASHORT[k]} {fmt(ax(k).monthly[view[hovC]])}</span>{/if}{/each}{:else}Hover a drop or a cover. Drop colour is the album that month belonged to most.{/if}</p>
    </div>


    <!-- 02 REWIND: VIDEORECORDER -->
    <div id="raye-live" class="vch" bind:this={liveHost}>
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={2} total={4} title="Rewind" /></div>
          <h3 class="vch-h" use:cinematicReveal>Three tapes, <em>two nights.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>What does my listening do around the days I actually see her?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span><b>Pick a ticket</b> and the tape goes into the player: my own video and photos.</span></li>
          <li><span>Below the tickets: <b>one bar per day</b>, 14 days before and after. The red bar is the show.</span></li>
        </ol></details>
      </div>
      <div class="vhs" use:cinematicReveal={{ y: 40 }}>
        <div class="deck">
          <div class="crt">
            <div class="scr" class:play={phase === 'play'}>
              {#if phase === 'play' && item}
                {#key tapeId + itemIdx}
                  <div class="bk" style="--bgimg:url('{item.poster ?? item.src}')"></div>
                  {#if item.kind === 'video'}<video controls playsinline preload="none" poster={item.poster} src={item.src} aria-label={item.cap}></video>{:else}<img src={item.src} alt={item.cap} />{/if}
                {/key}
                <span class="osd tl">PLAY ▶</span><span class="osd br">{tape.osd}</span>
              {:else if phase === 'idle'}
                <span class="osd mid">INSERT TAPE</span>
              {/if}
              <div class="stat" class:on={phase !== 'play'}></div>
              <div class="trk" class:on={phase === 'load'}></div><div class="trk t2" class:on={phase === 'load'}></div>
              <div class="scan"></div><div class="vig"></div>
              {#if phase === 'load'}<span class="osd tl">▶ LOADING</span>{/if}
            </div>
          </div>
          <div class="vcr">
            <div class="slot"><span class="cass" class:in={!!tape}>{#if tape}<b>{tape.label}</b>{/if}</span></div>
            <div class="led" aria-hidden="true">{#if tape}{tape.osd}{:else}--:--:--{/if}</div>
            <div class="btns"><button onclick={rewind} aria-label="Rewind and play again">⏪</button><button onclick={rewind} aria-label="Play from the start">▶</button><button onclick={eject} aria-label="Eject tape">⏏</button></div>
          </div>
          <div class="reel" role="group" aria-label="Choose a clip on this tape">{#if tape && tape.items.length > 1}{#each tape.items as it, i}<button class="th" class:on={itemIdx === i} aria-pressed={itemIdx === i} aria-label={it.cap} onclick={() => pick(i)} style="--t:url('{it.poster ?? it.src}')">{#if it.kind === 'video'}<i>▶</i>{/if}</button>{/each}{/if}</div>
          {#if phase === 'play' && item}<p class="cap"><b>{item.cap}</b></p>{/if}
        </div>
        <div class="side">
          <button class="tkt sb" class:on={tapeId === 'superbloom'} onclick={() => insert('superbloom')} aria-label="Superbloom Festival 2025, 30 August, Olympiapark Munich. Play the tape">
            <span class="main"><i class="c1"></i><i class="st"></i>
              <span class="lg">{#if LOGO}<img src={B + 'raye/superbloom-logo.png'} alt="Superbloom 2025" />{:else}SUPERBLOOM{/if}</span>
              <span class="ln"><b>WEEKEND TICKET · DAY 1</b>Olympiapark München</span></span>
            <span class="stub"><em>SAT</em><b>30</b><em>AUG 2025</em></span>
          </button>
          <button class="tkt be" class:on={tapeId === 'berlin'} onclick={() => insert('berlin')} aria-label="RAYE in Berlin, Uber Arena, 24 January 2026. Play the tape">
            <span class="main"><span class="oval"><small>THE OH-SO FABULOUS GAL</small><b>RAYE</b></span><span class="ph" style="--p:url('{B}raye/berlin-red.jpg')"></span><span class="ln"><b>LIVE IN BERLIN</b>Uber Arena · my own memory</span><i class="s1">★</i><i class="s2">★</i></span>
            <span class="stub"><small>YOU WENT TO SEE</small><b>RAYE</b><em>★★★★★</em><span>SAT 24 JAN 2026</span><u></u></span>
          </button>
          <button class="tkt sy" class:on={tapeId === 'symphony'} onclick={() => insert('symphony')} aria-label="My 21st Century Symphony, live at the Royal Albert Hall. Play the tape">
            <span class="main"><span class="cv" style="--p:url('{B}raye/cover-symphony.jpg')"></span><span class="tt"><small>RAYE</small><b>My 21<sup>st</sup> Century Symphony.</b><i>LIVE · ROYAL ALBERT HALL</i></span><span class="so">THE ALBUM I HEARD LIVE ON SCREEN</span></span>
            <span class="stub"><small>LIVE ALBUM</small><b>♪</b><em>w/ The Heritage Orchestra</em><u></u></span>
          </button>
          {#key tapeId}
          <div class="tdat">
            {#if tape}
              {#if tape.mom}<p class="tag">THE 29 DAYS AROUND {tape.id === 'berlin' ? 'BERLIN' : 'SUPERBLOOM'}</p>
              <div class="tbars" aria-hidden="true">{#each tape.mom.days as d}<i class:day={d.offset === 0} style="--h:{Math.max(d.minutes ? 3 : 0, (d.minutes / dmax) * 100)}%"></i>{/each}<span class="wt" style="left:{((14 + .5) / 29) * 100}%">I was there</span></div>
              <div class="nums"><div><b>{fmt(tape.mom.beforeMinutes)}</b><span>min in the 14 days before</span></div><div><b>{fmt(tape.mom.onTheDay)}</b><span>min on the day itself</span></div><div><b>{fmt(tape.mom.afterMinutes)}</b><span>min in the 14 days after</span></div></div>
              <details class="dsc noted"><summary>Note</summary><small>{tape.mom.dateNote}</small></details>{:else}
              <p class="tag">THE ALBUM I FOUND ON SCREEN</p>
              <div class="nums"><div><b>{dateLabel(symA.firstListen)}</b><span>first time I played it</span></div><div><b>{fmt(symA.totalMinutes)}</b><span>min in total</span></div></div>
              <details class="dsc noted"><summary>Note</summary><small>I was not in the hall. This album is how I first heard how she sounds live. The numbers are my listening; the feeling is mine.</small></details>{/if}
            {:else}<p class="tag">PICK A TICKET</p><p class="tx2">Each ticket is a tape. Put one in the player.</p>{/if}
          </div>
          {/key}
        </div>
      </div>
    </div>

    <!-- 03 SUCHER DER KAMERA -->
    <div id="raye-note" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={3} total={4} title="The viewfinder" /></div>
          <h3 class="vch-h" use:cinematicReveal>January 2026, <em>through the viewfinder.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>What does the data show around my concert, and what can only I tell?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span>The <b>film strip</b> is the recorded data: December to February, then week by week.</span></li>
          <li><span>The <b>viewfinder</b> is my memory. It is not a measurement.</span></li>
        </ol></details>
      </div>
      <div class="cam" use:cinematicReveal={{ y: 40 }}>
        <svg class="camsvg" viewBox="0 0 420 460" role="img" aria-label="An old 8 millimetre film camera">
          <defs>
            <linearGradient id="sv" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f4f6" /><stop offset=".5" stop-color="#b9bcc4" /><stop offset="1" stop-color="#7d818c" /></linearGradient>
            <radialGradient id="gl" cx=".38" cy=".34"><stop offset="0" stop-color="#6d8bd8" /><stop offset=".5" stop-color="#1b2347" /><stop offset="1" stop-color="#05060f" /></radialGradient>
            <linearGradient id="gr" x1="0" x2="1"><stop offset="0" stop-color="#0c0c0e" /><stop offset=".35" stop-color="#3a3a42" /><stop offset=".6" stop-color="#101012" /><stop offset="1" stop-color="#050506" /></linearGradient>
          </defs>
          <rect x="150" y="70" width="240" height="150" rx="10" fill="#141416" /><rect x="150" y="70" width="240" height="150" rx="10" fill="none" stroke="#2c2c31" stroke-width="3" />
          <rect x="330" y="46" width="62" height="40" rx="8" fill="#0b0b0d" /><circle cx="360" cy="62" r="6" fill="#e0263f" class="recd" />
          <rect x="40" y="86" width="150" height="150" rx="12" fill="url(#sv)" />
          <rect x="150" y="104" width="130" height="118" rx="8" fill="url(#sv)" /><rect x="212" y="124" width="62" height="20" rx="3" fill="#0b0b0d" /><text x="243" y="139" font-size="12" text-anchor="middle" fill="#fff" font-style="italic" font-family="serif">Memory 8</text>
          <circle cx="112" cy="166" r="74" fill="url(#sv)" /><circle cx="112" cy="166" r="62" fill="#0b0b0d" />
          {#each Array(36) as _, k}<rect x="110" y="104" width="4" height="10" fill="#2e2e34" transform="rotate({k * 10} 112 166)" />{/each}
          <circle cx="112" cy="166" r="46" fill="url(#sv)" /><circle cx="112" cy="166" r="40" fill="url(#gl)" /><ellipse cx="96" cy="150" rx="12" ry="7" fill="#fff" opacity=".35" />
          <circle cx="260" cy="170" r="14" fill="url(#sv)" /><circle cx="260" cy="170" r="8" fill="#0b0b0d" /><circle cx="226" cy="200" r="11" fill="url(#sv)" /><circle cx="226" cy="200" r="6" fill="#0b0b0d" /><circle cx="262" cy="200" r="11" fill="url(#sv)" /><circle cx="262" cy="200" r="6" fill="#0b0b0d" />
          <rect x="300" y="150" width="60" height="30" rx="4" fill="#d9d4c2" /><rect x="308" y="156" width="44" height="3" fill="#8a1634" /><rect x="308" y="164" width="30" height="3" fill="#555" />
          <path d="M120 236 L196 236 L214 440 L136 440 Q128 440 126 430 Z" fill="url(#gr)" /><path d="M176 236 L240 236 L252 440 L214 440 Z" fill="#0a0a0c" /><rect x="140" y="250" width="6" height="170" rx="3" fill="#fff" opacity=".18" />
        </svg>
        <div class="cright">
          <div class="vf">
            <i class="cn tl"></i><i class="cn tr"></i><i class="cn bl"></i><i class="cn br"></i>
            <span class="rec"><i></i>REC</span><span class="bat">▮▮▮▯</span><span class="dt">JAN 24 2026</span><span class="mt">MEMORY · NOT DATA</span>
            <p class="bt">{MEMORY.title}</p><p class="bw">{MEMORY.when} · Berlin</p>
            <p class="memtxt">{MEMORY.text}</p>
          </div>
          <div class="film">
            <div class="frames">{#each around as m}<div class="fr" class:peak={m.month === '2026-01'}><b>{fmt(m.minutes)}</b><span>{monthLabel(m.month, true)} {m.month.slice(0, 4)}</span><em>{pct(m.share, 1)} share</em></div>{/each}</div>
            <svg class="wk" viewBox="0 0 {wk.length * 14} 80" preserveAspectRatio="none" role="img" aria-label="Weekly minutes since October 2025">
              {#each wk as w, i}<rect x={i * 14 + 1} width="11" y={74 - (w.minutes / wmax) * 70} height={Math.max(1.5, (w.minutes / wmax) * 70)} rx="2" fill={inJan(w.week) ? '#E9B96A' : '#8a3a4c'} />{/each}
            </svg>
            <details class="dsc noted"><summary>Note</summary><p class="fn">Minutes per month, then per week since October 2025 (January in gold). Recorded data does not equal personal memory, and the memory does not establish causation.</p></details>
          </div>
        </div>
      </div>
    </div>

    <!-- 04 TAPES -->
    <div id="raye-orbit" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={4} total={4} title="The tapes" /></div>
          <h3 class="vch-h" use:cinematicReveal>The tapes I <em>played most.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Which of her songs did I play most, and who plays alongside her?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span>Each <b>tape</b> is one song. The longer the tape, the more minutes I played it.</span></li>
          <li><span>The tapes on the right stand on the shelf <b>next to her</b>: artists from the same session.</span></li>
        </ol></details>
      </div>
      <div class="rack" use:cinematicReveal={{ y: 40 }}>
        <div class="tapes">
          <div class="vbtn" role="group" aria-label="Tape type">{#each [['solo', 'Solo tracks'], ['feat', 'Features'], ['first', 'First heard']] as [k, l]}<button class:on={tab === k} aria-pressed={tab === k} onclick={() => (tab = k)}>{l}</button>{/each}</div>
          {#if tab === 'solo'}
            <ol class="vts">{#each raye.topTracks as t, i}<li style="--w:{55 + 45 * (t.minutes / tmax)}%;--i:{i}"><div class="vt"><span class="win"></span><span class="lab"><b>{i + 1} · {t.title}</b><em>{fmt(t.minutes)} min · {t.plays} plays</em></span><span class="strp">VIDEO<br />CASSETTE</span></div></li>{/each}</ol>
            <details class="dsc noted"><summary>Note</summary><p class="fine">{raye.artistCreditPolicy}</p></details>
          {:else if tab === 'feat'}
            {#if raye.featureCandidates.length}<ol class="vts">{#each raye.featureCandidates.slice(0, 6) as f, i}<li style="--w:{70}%;--i:{i}"><div class="vt"><span class="win"></span><span class="lab"><b>? · {f.title}</b><em>{f.artist} · {fmt(f.minutes)} min</em></span><span class="strp">UNSURE</span></div></li>{/each}</ol>{:else}<details class="dsc noted"><summary>Note</summary><p class="fine">No verified feature matches yet.</p></details>{/if}
            <details class="dsc noted"><summary>Note</summary><p class="fine">Features need a verified collaboration match. Candidates are not counted anywhere until confirmed.</p></details>
          {:else}
            <ol class="vts"><li style="--w:90%;--i:0"><div class="vt"><span class="win"></span><span class="lab"><b>{raye.firstObserved.title}</b><em>First observed play: {dateLabel(raye.firstObserved.date)}</em></span><span class="strp">FIRST<br />TAPE</span></div></li></ol>
            <details class="dsc noted"><summary>Note</summary><p class="fine">First observed is not first ever heard: the archive may start later than the music did.</p></details>
          {/if}
        </div>
        <div class="shelf">
          <p class="tag">NEXT TO HER ON THE SHELF</p>
          <div class="spines">{#each raye.neighboursAll.slice(0, 5) as [id, sh, , lift], i}<div class="sp" style="--h:{60 + Math.min(40, lift * 5)}%;--i:{i}"><span><b>{nameOf(id)}</b></span><small>{sh} sessions · {lift}×</small></div>{/each}</div>
          <details class="dsc noted"><summary>Note</summary><p class="fine">Height shows how much more often the artist appears in her sessions than by chance.</p></details>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  :global(.rye) { background: radial-gradient(ellipse at 50% -10%, rgba(214,40,70,.42), transparent 62%), repeating-linear-gradient(90deg, #2b0612 0 44px, #3a0919 44px 88px, #2b0612 88px 132px) !important; }
  :global(.rye .vch-h) { font: 400 clamp(2.2rem, min(4vw, 6vh), 5.6rem)/1 var(--font-editorial, 'Instrument Serif', serif) !important; letter-spacing: -.02em !important; color: #F6E7CF !important; }
  :global(.rye .vch-h em) { background: none !important; -webkit-text-fill-color: #E9B96A; color: #E9B96A !important; font-style: italic; }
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
  .tk b { font: 800 clamp(.72rem, .9vw, 1.05rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .16em; } .tk span { font: 400 clamp(.95rem, 1.2vw, 1.5rem) var(--font-hand, 'Mansalva', cursive); }
  .floor { position: absolute; left: 0; right: 0; bottom: 0; height: 30%; z-index: 4; background: linear-gradient(180deg, rgba(0,0,0,.05), rgba(0,0,0,.2) 12%, #2b0d12 13%, #4a1a1c 45%, #1a0608), repeating-linear-gradient(90deg, transparent 0 7%, rgba(0,0,0,.35) 7% calc(7% + 2px)); border-top: 2px solid rgba(233,185,106,.55); box-shadow: 0 -20px 50px rgba(233,185,106,.1); }
  .slv { all: unset; cursor: pointer; position: absolute; bottom: 7%; z-index: 8; width: clamp(7rem, 11vw, 14rem); transform: translateX(-50%) rotate(var(--rot, -3deg)); display: grid; gap: .45rem; transition: transform .35s cubic-bezier(.3,.8,.3,1); }
  .slv:nth-of-type(2n) { --rot: 3deg; } .slv.on, .slv:focus-visible { transform: translateX(-50%) translateY(-1.2rem) rotate(0) scale(1.07); }
  .cover { position: relative; display: block; aspect-ratio: 1; border-radius: 4px; overflow: hidden; background: linear-gradient(135deg, color-mix(in oklab, var(--c) 70%, #000), #1a0608); box-shadow: 0 24px 40px -14px #000, 0 0 0 1px rgba(255,255,255,.25), 0 0 50px -8px var(--c); }
  .cover img { width: 100%; height: 100%; object-fit: contain; display: block; background: #0a0206; } .cover em { position: absolute; inset: 0; display: grid; place-items: center; padding: .8rem; text-align: center; font: 400 clamp(1rem, 1.4vw, 1.7rem)/1.05 var(--font-editorial, 'Instrument Serif', serif); color: #FFF3D8; }
  .cover::after { content: ''; position: absolute; inset: 0; background: linear-gradient(115deg, rgba(255,255,255,.28), transparent 35%); pointer-events: none; }
  .lbl { display: grid; text-align: center; font: 600 clamp(.72rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; text-shadow: 0 2px 8px #000; } .lbl b { font: 400 clamp(1rem, 1.3vw, 1.6rem) var(--font-hand, 'Mansalva', cursive); color: var(--c); }
  .dry { position: absolute; top: 38%; z-index: 7; padding: 0 1rem; box-sizing: border-box; text-align: center; font: 400 clamp(1.05rem, 1.35vw, 1.7rem)/1.15 var(--font-hand, 'Mansalva', cursive); color: #EBD7C2; text-shadow: 0 0 14px #000; pointer-events: none; }
  .yl span { position: absolute; bottom: .5rem; z-index: 9; transform: translateX(-50%); font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; }
  .rd { margin: 0; text-align: center; font: 500 clamp(.95rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #F6E7CF; min-height: 2.6em; } .rd b { color: #FFE9B8; }

  /* ---- Gesamtlook: schwarze Bühne, roter Satin, Messing, Videokassette ---- */
  :global(.rye) { background: radial-gradient(ellipse at 50% -10%, rgba(214,40,70,.5), transparent 60%), radial-gradient(ellipse at 50% 110%, rgba(214,40,70,.3), transparent 60%), #0b0206 !important; }
  .tag { margin: 0; font: 700 clamp(.7rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; color: #FFC25C; }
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
  .osd { position: absolute; z-index: 6; font: 700 clamp(1.1rem, 1.7vw, 2.2rem) 'Courier New', ui-monospace, monospace; letter-spacing: .08em; color: #FFB43A; text-shadow: 0 0 8px rgba(255,160,40,.8), 2px 0 0 rgba(255,0,60,.5), -2px 0 0 rgba(0,200,255,.4); } .osd.tl { left: 1.4rem; top: 1.1rem; } .osd.br { right: 1.4rem; bottom: 1.1rem; } .osd.mid { position: relative; font-size: clamp(1.6rem, 2.6vw, 3.4rem); animation: blink 1.1s steps(2) infinite; } @keyframes blink { 50% { opacity: .15; } }
  .stat { position: absolute; inset: 0; z-index: 3; opacity: 0; pointer-events: none; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.4 -.35'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); animation: noise .35s steps(4) infinite; transition: opacity .5s; } .stat.on { opacity: .75; } @keyframes noise { 25% { background-position: -40px 30px; } 50% { background-position: 60px -50px; } 75% { background-position: -80px -20px; } }
  .trk { position: absolute; left: 0; right: 0; height: 12%; z-index: 4; opacity: 0; pointer-events: none; background: linear-gradient(transparent, rgba(255,255,255,.55), rgba(255,255,255,.1), transparent); filter: blur(1px); mix-blend-mode: screen; } .trk.on { opacity: 1; animation: roll 1.1s linear infinite; } .trk.t2 { height: 3%; animation-duration: .6s; animation-direction: reverse; } @keyframes roll { from { top: -14%; } to { top: 104%; } }
  .scan { position: absolute; inset: 0; z-index: 5; pointer-events: none; background: repeating-linear-gradient(transparent 0 2px, rgba(0,0,0,.22) 2px 3px); mix-blend-mode: multiply; } .vig { position: absolute; inset: 0; z-index: 5; pointer-events: none; background: radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,.65)); }
  .vcr { display: grid; grid-template-columns: minmax(0, 1.2fr) auto auto; align-items: center; gap: 1rem; padding: .8rem 1.2rem; border-radius: 10px; background: linear-gradient(#37373b, #202023); box-shadow: 0 0 0 2px #0b0b0d, 0 14px 30px -14px #000; }
  .slot { position: relative; height: 2.6rem; border-radius: 4px; background: #060607; box-shadow: inset 0 3px 8px #000; overflow: hidden; } .cass { position: absolute; left: 6%; right: 6%; top: 18%; bottom: -60%; background: #121214; border: 2px solid #3a3a3e; border-radius: 4px; display: grid; place-items: center; transform: translateY(120%); transition: transform 1s cubic-bezier(.3,.8,.3,1); } .cass.in { transform: translateY(0); } .cass b { font: 400 clamp(.9rem, 1.1vw, 1.3rem) var(--font-hand, 'Mansalva', cursive); color: #2a0a10; background: #F1E6C8; padding: 0 .6rem; border-radius: 3px; transform: translateY(-.35rem); }
  .led { font: 700 clamp(1rem, 1.3vw, 1.6rem) 'Courier New', ui-monospace, monospace; color: #ff4b3a; background: #0a0304; padding: .2rem .8rem; border-radius: 4px; text-shadow: 0 0 8px #ff3a2a; letter-spacing: .1em; }
  .btns { display: flex; gap: .4rem; } .btns button { all: unset; cursor: pointer; width: 2.6rem; height: 2.2rem; display: grid; place-items: center; border-radius: 4px; background: linear-gradient(#55555a, #2a2a2d); box-shadow: 0 2px 0 #000; color: #eee; font-size: 1rem; } .btns button:hover { filter: brightness(1.3); } .btns button:focus-visible { outline: 2px solid #FFC25C; outline-offset: 2px; }
  .reel { display: flex; gap: .5rem; min-height: clamp(3.2rem, 7vh, 5rem); } .th { all: unset; cursor: pointer; position: relative; flex: 1; max-width: 9rem; height: clamp(3.2rem, 7vh, 5rem); border-radius: 6px; background: #0a0206 var(--t) center / contain no-repeat; box-shadow: 0 0 0 1px rgba(255,255,255,.25); opacity: .6; transition: opacity .2s, transform .2s; display: grid; place-items: center; } .th:hover { opacity: 1; transform: translateY(-2px); } .th.on { opacity: 1; box-shadow: 0 0 0 2px #FFC25C; } .th i { font-style: normal; color: #fff; background: rgba(0,0,0,.55); border-radius: 50%; width: 1.6rem; height: 1.6rem; display: grid; place-items: center; font-size: .75rem; }
  .cap { margin: 0; } .cap b { font: 400 clamp(1.3rem, 1.7vw, 2rem) var(--font-hand, 'Mansalva', cursive); color: #F6E7CF; }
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
  .be .ph { width: 11cqw; aspect-ratio: 1; border-radius: 50%; background: var(--p) center / cover; border: 3px solid #F3E6A8; box-shadow: 0 0 0 3px #17090b; } .be .ln { grid-column: 1 / -1; display: flex; flex-wrap: wrap; gap: 0 2cqw; align-items: baseline; font: 600 2.1cqw var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; } .be .ln b { font: 800 3.1cqw var(--font-family, 'Syne', sans-serif); letter-spacing: .05em; }
  .be .s1, .be .s2 { position: absolute; font-style: normal; color: #F3E6A8; font-size: 3cqw; } .be .s1 { right: 2cqw; top: 1cqw; } .be .s2 { left: 40%; bottom: 7cqw; font-size: 2.2cqw; }
  .be .stub small { font: 700 1.4cqw var(--font-body, 'DM Sans', sans-serif); letter-spacing: .08em; white-space: nowrap; } .be .stub b { font: 800 5.6cqw/1 var(--font-family, 'Syne', sans-serif); color: #F3E6A8; } .be .stub em { font-style: normal; font-size: 1.9cqw; } .be .stub span { font: 800 1.8cqw var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; } .be .stub u { display: block; height: 3cqw; margin-top: .6cqw; background: repeating-linear-gradient(90deg, #17090b 0 2px, transparent 2px 4px, #17090b 4px 5px, transparent 5px 8px); }
  /* Symphony */
  .sy .main { background: #5C0F1E; color: #F3DDC8; grid-template-columns: auto 1fr; grid-template-rows: 1fr auto; gap: .8cqw 2.6cqw; align-items: center; } .sy .stub { background: #F3DDC8; color: #5C0F1E; }
  .sy .cv { width: 13cqw; aspect-ratio: 1; background: var(--p) center / cover #2a0610; border-radius: 4px; box-shadow: 0 0 0 2px #F3DDC8; } .sy .tt { display: grid; gap: .5cqw; } .sy .tt small { font: 800 1.9cqw var(--font-family, 'Syne', sans-serif); letter-spacing: .1em; } .sy .tt b { font: 800 4.2cqw/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.01em; } .sy .tt sup { font-size: .55em; } .sy .tt i { font: 700 1.7cqw var(--font-body, 'DM Sans', sans-serif); font-style: normal; letter-spacing: .1em; opacity: .85; }
  .sy .so { grid-column: 1 / -1; font: 700 1.55cqw var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; border-top: 1px solid rgba(243,221,200,.4); padding-top: .8cqw; white-space: nowrap; }
  .sy .stub small { font: 800 1.4cqw var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; } .sy .stub b { font: 400 7cqw/1 var(--font-editorial, 'Instrument Serif', serif); } .sy .stub em { font: normal 600 1.5cqw var(--font-body, 'DM Sans', sans-serif); } .sy .stub u { display: block; height: 3cqw; margin-top: .6cqw; background: repeating-linear-gradient(90deg, #5C0F1E 0 2px, transparent 2px 4px, #5C0F1E 4px 5px, transparent 5px 8px); }
  .tdat { display: grid; gap: .5rem; padding: clamp(.8rem, 1.2vw, 1.4rem); border-radius: 14px; background: linear-gradient(160deg, rgba(10,2,6,.82), rgba(60,10,26,.5)); border: 1px solid rgba(233,185,106,.4); min-height: 0; align-content: start; animation: dkin .5s ease; } @keyframes dkin { from { opacity: 0; transform: translateY(10px); } }
  .tbars { position: relative; display: flex; align-items: end; gap: 2px; height: clamp(4rem, 9vh, 8rem); border-bottom: 1px solid rgba(233,185,106,.45); } .tbars i { flex: 1; height: var(--h); border-radius: 3px 3px 0 0; background: #b2455a; } .tbars i.day { background: #FF3B4E; box-shadow: 0 0 14px #FF3B4E; min-height: 100%; opacity: .4; }
  .wt { position: absolute; top: 0; transform: translateX(-50%); white-space: nowrap; font: 400 clamp(1rem, 1.3vw, 1.6rem) var(--font-hand, 'Mansalva', cursive); color: #FFE9B8; text-shadow: 0 0 10px #000; }
  .nums { display: grid; grid-template-columns: repeat(3, 1fr); gap: .6rem; } .nums b { display: block; font: 400 clamp(1.6rem, 2.3vw, 2.9rem)/1 var(--font-editorial, 'Instrument Serif', serif); color: #FFF3D8; } .nums span { font: 500 clamp(.72rem, .85vw, 1rem)/1.25 var(--font-body, 'DM Sans', sans-serif); color: #D9BFA8; }
  .tdat small { font: 500 clamp(.7rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A08C; } .tx2 { margin: 0; font: 400 clamp(1.1rem, 1.5vw, 1.8rem) var(--font-editorial, 'Instrument Serif', serif); color: #F3D9C4; }

  /* ---- 03 Kamera und Sucher ---- */
  .cam { display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 2.2fr); gap: clamp(1rem, 2vw, 2.6rem); flex: 1; min-height: 0; align-items: center; } @media (max-width: 1000px) { .cam { grid-template-columns: 1fr; } .camsvg { max-height: 16rem; } }
  .camsvg { width: 100%; max-height: 46vh; filter: drop-shadow(0 30px 40px rgba(0,0,0,.6)); } .recd { animation: blink 1.1s steps(2) infinite; }
  .cright { display: grid; grid-template-rows: auto auto; gap: clamp(.8rem, 1.6vw, 1.8rem); min-height: 0; }
  .vf { position: relative; min-height: clamp(12rem, 22vh, 22rem); padding: clamp(1.4rem, 2vw, 2.4rem); border-radius: 12px; background: radial-gradient(ellipse at 50% 40%, #2a1a1d, #0a0506 75%); box-shadow: inset 0 0 80px #000, 0 0 0 4px #1c1c1f, 0 0 0 6px #3a3a3f; overflow: hidden; display: grid; align-content: center; gap: .4rem; } .vf::after { content: ''; position: absolute; inset: 0; background: repeating-linear-gradient(transparent 0 2px, rgba(0,0,0,.25) 2px 3px); pointer-events: none; }
  .vf .cn { position: absolute; width: 2.4rem; height: 2.4rem; border: 3px solid rgba(255,255,255,.85); } .cn.tl { left: 1rem; top: 1rem; border-right: 0; border-bottom: 0; } .cn.tr { right: 1rem; top: 1rem; border-left: 0; border-bottom: 0; } .cn.bl { left: 1rem; bottom: 1rem; border-right: 0; border-top: 0; } .cn.br { right: 1rem; bottom: 1rem; border-left: 0; border-top: 0; }
  .vf .rec, .vf .bat, .vf .dt, .vf .mt { position: absolute; z-index: 2; font: 700 clamp(.9rem, 1.2vw, 1.5rem) 'Courier New', ui-monospace, monospace; color: #fff; text-shadow: 0 0 6px rgba(255,255,255,.6); } .vf .rec { left: 4rem; top: 1.2rem; display: flex; align-items: center; gap: .5rem; } .vf .rec i { width: .9rem; height: .9rem; border-radius: 50%; background: #FF2B3B; box-shadow: 0 0 10px #FF2B3B; animation: blink 1.1s steps(2) infinite; } .vf .bat { right: 4rem; top: 1.2rem; } .vf .dt { left: 4rem; bottom: 1.2rem; color: #FFB43A; } .vf .mt { right: 4rem; bottom: 1.2rem; font-size: clamp(.7rem, .9vw, 1.1rem); }
  .vf .bt { margin: 0; font: 400 clamp(2rem, 3vw, 3.8rem)/1.05 var(--font-hand, 'Mansalva', cursive); color: #FFF3D8; position: relative; z-index: 2; } .vf .bw { margin: 0; font: 700 clamp(.8rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #FFC25C; position: relative; z-index: 2; } .vf .memtxt { margin: .4rem 0 0; font: 400 clamp(1.3rem, 1.9vw, 2.3rem)/1.4 var(--font-hand, 'Mansalva', cursive); color: #F6E7CF; max-width: 38ch; position: relative; z-index: 2; }
  .film { position: relative; padding: clamp(1.4rem, 1.8vw, 2.2rem) clamp(.8rem, 1.2vw, 1.4rem); background: #0d0d10; border-radius: 6px; box-shadow: 0 20px 40px -20px #000; display: grid; gap: .8rem; } .film::before, .film::after { content: ''; position: absolute; left: 0; right: 0; height: .9rem; background: repeating-linear-gradient(90deg, transparent 0 .5rem, #f1e6c8 .5rem 1.1rem, transparent 1.1rem 1.8rem); opacity: .85; -webkit-mask: linear-gradient(#000 0 0); } .film::before { top: .35rem; } .film::after { bottom: .35rem; }
  .frames { display: grid; grid-template-columns: repeat(3, 1fr); gap: .8rem; } .fr { display: grid; gap: .1rem; padding: .7rem .9rem; border-radius: 4px; background: linear-gradient(135deg, #2b1a1c, #170b0d); border: 2px solid #3a2a2c; } .fr.peak { background: linear-gradient(135deg, #5b1625, #2a0a10); border-color: #FFC25C; box-shadow: 0 0 26px -6px #FFC25C; }
  .fr b { font: 400 clamp(2rem, 3vw, 3.8rem)/1 var(--font-editorial, 'Instrument Serif', serif); color: #FFF3D8; } .fr span { font: 700 clamp(.7rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #E7C9B4; } .fr em { font: normal 600 clamp(.85rem, 1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #FFC25C; }
  .wk { width: 100%; height: clamp(4rem, 9vh, 8rem); display: block; } .fn { margin: 0; font: 500 clamp(.72rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #C9B49E; }

  /* ---- 04 Videokassetten ---- */
  .rack { display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr); gap: clamp(1rem, 2vw, 2.6rem); flex: 1; min-height: 0; } @media (max-width: 1000px) { .rack { grid-template-columns: 1fr; } }
  .tapes { display: grid; gap: .7rem; align-content: start; min-height: 0; }
  .vbtn { display: flex; gap: .5rem; flex-wrap: wrap; } .vbtn button { all: unset; cursor: pointer; padding: .45rem 1.1rem; border-radius: 4px; background: linear-gradient(#55555a, #2a2a2d); box-shadow: 0 2px 0 #000; font: 700 clamp(.78rem, .92vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-transform: uppercase; color: #eee; } .vbtn button.on { background: linear-gradient(#E0263F, #8a1634); color: #fff; } .vbtn button:focus-visible { outline: 2px solid #FFC25C; outline-offset: 2px; }
  .vts { list-style: none; margin: 0; padding: 0; display: grid; gap: .5rem; }
  .vts li { width: var(--w); transition: transform .3s cubic-bezier(.3,.8,.3,1); animation: tin .6s cubic-bezier(.2,.8,.2,1) both; animation-delay: calc(var(--i) * 70ms); } @keyframes tin { from { opacity: 0; transform: translateX(-30px); } } .vts li:hover { transform: translateX(14px); }
  .vt { display: grid; grid-template-columns: 2.6rem minmax(0, 1fr) 3.6rem; align-items: stretch; gap: .5rem; padding: .35rem .5rem; border-radius: 8px; background: linear-gradient(#26262a, #0d0d0f); box-shadow: 0 0 0 2px #0b0b0d, 0 10px 18px -10px #000, inset 0 1px 0 rgba(255,255,255,.12); }
  .vt .win { align-self: center; height: 1.6rem; border-radius: 3px; background: #050506; box-shadow: inset 0 0 0 2px #3a3a3e; }
  .vt .lab { display: grid; align-content: center; gap: 0; padding: .1rem .8rem; border-radius: 3px; background: repeating-linear-gradient(transparent 0 1.4rem, rgba(70,90,140,.25) 1.4rem calc(1.4rem + 1px)), #F1E6C8; color: #2a0a10; min-width: 0; } .vt .lab b { font: 400 clamp(1.15rem, 1.55vw, 1.9rem)/1.1 var(--font-hand, 'Mansalva', cursive); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .vt .lab em { font: normal 600 clamp(.68rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #7a3a3a; }
  .vt .strp { display: grid; place-items: center; text-align: center; border-radius: 3px; background: #E0563F; color: #fff; font: 800 .5rem/1.1 var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; }
  .shelf { display: grid; grid-template-rows: auto minmax(0, 1fr) auto; gap: .6rem; padding: clamp(1rem, 1.6vw, 2rem); border-radius: 14px; background: linear-gradient(180deg, rgba(10,2,6,.7), rgba(60,10,26,.45)); border: 1px solid rgba(233,185,106,.4); min-height: 0; }
  .spines { display: flex; align-items: end; gap: clamp(.4rem, .8vw, 1rem); border-bottom: 10px solid #5a2f1e; padding: 0 .6rem; box-shadow: 0 10px 0 -4px #2a140c; min-height: clamp(12rem, 30vh, 26rem); }
  .sp { position: relative; flex: 1; max-width: 6.4rem; height: var(--h); border-radius: 5px 5px 0 0; background: linear-gradient(90deg, #0b0b0d, #2b2b2f 40%, #0b0b0d); box-shadow: inset 0 0 0 2px #1a1a1d; display: grid; place-items: center; animation: tin .7s cubic-bezier(.2,.8,.2,1) both; animation-delay: calc(var(--i) * 90ms); transition: transform .3s; } .sp:hover { transform: translateY(-.8rem); }
  .sp span { writing-mode: vertical-rl; transform: rotate(180deg); padding: .8rem .3rem; background: #F1E6C8; border-radius: 3px; height: 72%; display: grid; place-items: center; } .sp span b { font: 400 clamp(1.1rem, 1.5vw, 1.8rem) var(--font-hand, 'Mansalva', cursive); color: #2a0a10; white-space: nowrap; }
  .sp small { position: absolute; bottom: -2.4rem; left: 50%; transform: translateX(-50%); width: 7rem; text-align: center; font: 600 clamp(.62rem, .72vw, .85rem)/1.2 var(--font-body, 'DM Sans', sans-serif); color: #d8c6a8; } .spines { margin-bottom: 2.6rem; }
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
</style>
