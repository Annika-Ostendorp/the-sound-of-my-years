<script>
  import ShapeGlow from '../../hardware/ShapeGlow.svelte';
  import Ti from '../../hardware/Ti.svelte';
  // WORLD 02 · Kapitel 4: Skips — ein analoges VU-Meter zeigt je Stunde, wie ungeduldig ich bin (Anteil der Plays unter 30 s),
  // darunter ein Coverflow mit den Songs des Skip-Paradox (oft übersprungen, trotzdem immer wieder gewählt).
  import { onDestroy } from 'svelte';
  import '../../shared/world.css';
  import Cover from '../../portal/Cover.svelte';
  import SongPreview from '../../hardware/SongPreview.svelte';
  import ChapterMark from '../../shared/ChapterMark.svelte';
  import { cinematicReveal } from '../../../motion/cinematicReveal.js';
  import { extras, nameOf, coverOf, pct } from '../../shared/data.js';

  const sk = extras.skips.byHour, kmax = Math.max(...sk);
  let hr = $state(17), playing = $state(false), timer = null;
  const hh = (h) => String(h).padStart(2, '0') + ':00';
  const needle = $derived(-62 + sk[hr] * 124);                       // 0 % -> -62°, 100 % -> +62°
  const quiet = (h) => [1, 2, 3, 4, 5].includes(h);
  function play() {
    if (playing) { clearInterval(timer); playing = false; return; }
    playing = true; hr = 0;
    timer = setInterval(() => { if (hr < 23) hr += 1; else { clearInterval(timer); playing = false; } }, 800);
  }
  onDestroy(() => clearInterval(timer));
  const pick = (h) => { if (playing) play(); hr = h; };

  const songs = extras.skipParadox.songs;
  let ci = $state(0);
  const go = (d) => (ci = (ci + d + songs.length) % songs.length);
  const key = (e) => { if (e.key === 'ArrowRight') go(1); if (e.key === 'ArrowLeft') go(-1); };
  const off = (i) => { let d = i - ci; const n = songs.length; if (d > n / 2) d -= n; if (d < -n / 2) d += n; return d; };
</script>

<section id="rhythm-skips" class="sk tw-sec flat" style="--a1:#F660B9;--a2:#FF945A;--a3:#C39BFF">
  <ShapeGlow shape="pills" />
  <div class="vch">
    <div class="vch-head center">
      <div use:cinematicReveal><ChapterMark n={4} title="The skip meter" center /></div>
      <h3 class="vch-h" use:cinematicReveal>At which hours do I <em>skip the most?</em></h3>
      <p class="vch-sub" use:cinematicReveal>Pick an hour, or play through the day. <em>And which songs do I skip, yet keep choosing?</em></p>
    </div>

    <div class="vch-split skx" use:cinematicReveal={{ y: 40 }}>
      <div class="vu" use:cinematicReveal={{ y: 40 }}>
        <svg viewBox="0 0 400 250" class="gauge" role="img" aria-label="Early exits at {hh(hr)}: {pct(sk[hr], 0)}">
          <defs><linearGradient id="vug" x1="0" x2="1"><stop offset="0" stop-color="#C39BFF"/><stop offset=".6" stop-color="#F660B9"/><stop offset="1" stop-color="#ff3b30"/></linearGradient></defs>
          <rect x="6" y="6" width="388" height="238" rx="22" fill="#f3e4c4"/><rect x="6" y="6" width="388" height="238" rx="22" fill="none" stroke="#6a5530" stroke-width="3"/>
          {#each [0, 25, 50, 75, 100] as t}
            {@const a = ((-62 + (t / 100) * 124) - 0) * Math.PI / 180}
            <line x1={200 + Math.sin(a) * 128} y1={215 - Math.cos(a) * 128} x2={200 + Math.sin(a) * 148} y2={215 - Math.cos(a) * 148} stroke="#3a2c14" stroke-width="3"/>
            <text x={200 + Math.sin(a) * 172} y={221 - Math.cos(a) * 172} text-anchor="middle" font-size="15" font-weight="800" fill="#3a2c14">{t}%</text>
          {/each}
          <path d="M 200 215 m 0 0" /><path id="redz" d={`M ${200 + Math.sin((-62 + .6 * 124) * Math.PI / 180) * 112} ${215 - Math.cos((-62 + .6 * 124) * Math.PI / 180) * 112} A 112 112 0 0 1 ${200 + Math.sin(62 * Math.PI / 180) * 112} ${215 - Math.cos(62 * Math.PI / 180) * 112}`} fill="none" stroke="#D9358F" stroke-width="10" stroke-linecap="butt"/>
          <text x="200" y="239" text-anchor="middle" font-size="13" font-weight="800" fill="#3a2c14" letter-spacing="3">EARLY EXITS</text>
          <g class="nd" style="transform:rotate({needle}deg);transform-origin:200px 215px"><line x1="200" y1="215" x2="200" y2="92" stroke="#D9358F" stroke-width="3.5" stroke-linecap="round"/></g>
          <circle cx="200" cy="215" r="13" fill="#2a2214"/><circle cx="200" cy="215" r="5" fill="#8a7448"/>
        </svg>
        <div class="vr"><b>{hh(hr)}</b><span><em>{pct(sk[hr], 0)}</em> of plays end before 30 s</span></div>
        {#if quiet(hr)}<p class="warn">Very few plays at this hour, treat the number with care.</p>{/if}
        <div class="hsl">
          <input type="range" min="0" max="23" step="1" value={hr} aria-label="Hour of the day" oninput={(e) => pick(+e.currentTarget.value)} />
          <div class="tk" aria-hidden="true"><span>00</span><span>06</span><span>12</span><span>18</span><span>23</span></div>
        </div>
        <button type="button" class="tw-btn" aria-pressed={playing} onclick={play}><Ti kind={playing ? 'pause' : 'play'} size=".9em" /> {playing ? 'Pause' : 'Play through the day'}</button>
      </div>

      <div class="flow" use:cinematicReveal={{ y: 40 }} role="group" aria-label="Skip paradox songs" tabindex="0" onkeydown={key}>
        <p class="tw-over">The skip paradox</p>
        <div class="stage3d">
          {#each songs as s, i (s.title)}
            {@const d = off(i)}
            <button type="button" class="sleeve" class:c={d === 0} style="--d:{d};--ad:{Math.abs(d)}" onclick={() => (ci = i)} aria-label="{s.title}" tabindex={d === 0 ? 0 : -1}>
              <span class="art"><Cover src={coverOf(s.artistId, s.title)} label={nameOf(s.artistId)} size="100%" /></span>
                          </button>
          {/each}
        </div>
        {#key ci}
        <div class="info">
          <b class="t">{songs[ci].title}</b>
          <span class="ar">{nameOf(songs[ci].artistId)} · chosen again over {songs[ci].years} years</span>
          <SongPreview title={songs[ci].title} artist={nameOf(songs[ci].artistId)} auto />
          <div class="split" aria-label="{songs[ci].earlyExits} early exits, {songs[ci].listens} full listens">
            <i class="ex" style="flex:{songs[ci].earlyExits}"><span>{songs[ci].earlyExits}× skipped early</span></i><i class="li" style="flex:{songs[ci].listens}"><span>{songs[ci].listens}× played on</span></i>
          </div>
        </div>
        {/key}
        <div class="nav"><button type="button" class="tw-btn" onclick={() => go(-1)} aria-label="Previous song">←</button><span>{ci + 1} / {songs.length}</span><button type="button" class="tw-btn" onclick={() => go(1)} aria-label="Next song">→</button></div>
      </div>
    <div class="lkey" style="grid-column:1/-1;margin-top:1.2rem" aria-label="How to read the chart">
      <span class="lk"><svg class="ndl" viewBox="0 0 44 28" width="44" height="28" aria-hidden="true"><path d="M5 25 A19 19 0 0 1 39 25" fill="none" stroke="#CDB5D2" stroke-width="2"/><line x1="22" y1="25" x2="30" y2="11" stroke="#D9358F" stroke-width="3" stroke-linecap="round"/></svg><span><b>Needle:</b> plays under 30 s at the hour you pick (all years, 2018–2026; overall {pct(extras.skips.overall, 0)})</span></span>
      <span class="lk"><span class="sp" aria-hidden="true"><i></i><i></i></span><span><b>Pink</b> = skipped early, <b>peach</b> = played on</span></span>
    </div>
    </div>
  </div>
</section>

<style>
  .sk :global(.spw .sp) { border-color: transparent; background: none; padding: .2rem 0; transform: none; }
  .sk :global(.spw .sp:hover), .sk :global(.spw .sp.on) { background: none; transform: none; }
  .sk :global(.spw .eq) { background: transparent; width: 1.3rem; height: 1.3rem; padding: .1rem; }
  .sk :global(.spw .eq svg) { fill: #FFB98E; } .sk :global(.spw .eq s) { background: #FFB98E; }
  .sk :global(.spw .tx) { font: 600 .85rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; color: #CDB5D2; }
  .sk :global(.spw .sp:hover .tx), .sk :global(.spw .sp.on .tx) { color: #FFE9DA; }
  .sk :global(.vch) { padding-bottom: clamp(5rem, 12vh, 9rem); }
  .rcw { display: grid; justify-items: center; padding: .6rem 0; }
  .skx { grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); }
  .vu { display: grid; gap: clamp(.5rem, 1.2vh, 1rem); align-content: center; justify-items: center; padding: clamp(1rem, 1.8vw, 2.2rem); border-radius: 30px; background: linear-gradient(160deg, #2b2418, #14100a); border: 1px solid rgba(255,255,255,.12); box-shadow: 0 50px 90px -40px #000; }
  .gauge { width: min(100%, 62vh, 40rem); height: auto; } .nd { transition: transform 1.3s cubic-bezier(.3,1.5,.4,1); }
  .vr { display: grid; justify-items: center; gap: .1rem; } .vr b { font: 800 clamp(2rem, min(3.4vw, 6vh), 4.2rem)/1 var(--font-family, 'Syne', sans-serif); color: #FFD0A8; letter-spacing: -.03em; font-variant-numeric: tabular-nums; } .vr span { font: 600 clamp(1rem, 1.25vw, 1.5rem) var(--font-body, 'DM Sans', sans-serif); color: #EBD9EA; } .vr em { font-style: normal; font-weight: 800; color: #F660B9; }
  .warn { margin: 0; font: 600 clamp(.85rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #FFC79A; }
  .hrs { display: grid; grid-template-columns: repeat(24, 1fr); gap: 3px; width: 100%; height: clamp(4rem, 9vh, 7rem); }
  .hb { all: unset; box-sizing: border-box; cursor: pointer; position: relative; display: flex; align-items: flex-end; border-radius: 3px; background: rgba(255,255,255,.04); } .hb i { display: block; width: 100%; border-radius: 3px; background: #7d63d6; transition: background .3s; } .hb:hover i { background: #C39BFF; } .hb.on i { background: linear-gradient(180deg, #FFB98E, #F660B9); box-shadow: 0 0 14px rgba(246,96,185,.7); }
  .hb span { position: absolute; top: calc(100% + .25rem); left: 0; font: 700 clamp(.85rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; } .hb:focus-visible { outline: 2px solid #FFC79A; }
  .cap { margin: 0; text-align: center; font: 500 clamp(.85rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; max-width: 60ch; }
  .hrs { margin-bottom: 1.2rem; }
  .flow { display: grid; grid-template-rows: auto 1fr auto auto auto; gap: clamp(.4rem, 1vh, .9rem); padding: clamp(1rem, 1.8vw, 2.2rem); border-radius: 30px; background: #0b0713; border: 1px solid rgba(255,255,255,.1); min-height: 0; overflow: hidden; }
  .flow:focus-visible { outline: 2px solid #FFC79A; }
  .stage3d { position: relative; perspective: 1400px; min-height: 14rem; }
  .sleeve { all: unset; position: absolute; left: 50%; top: 50%; width: min(40%, 30vh); aspect-ratio: 1; cursor: pointer; transform: translate(-50%, -50%) translateX(calc(var(--d) * 58%)) translateZ(calc(var(--ad) * -160px)) rotateY(calc(var(--d) * -32deg)) scale(calc(1 - var(--ad) * .1)); z-index: calc(10 - var(--ad)); opacity: calc(1 - var(--ad) * .28); transition: transform 1.1s cubic-bezier(.3,.9,.2,1), opacity .8s; }
  .sleeve:nth-child(n) { visibility: visible; } .sleeve[style*="--ad:4"], .sleeve[style*="--ad:5"] { opacity: 0; pointer-events: none; }
  .art { position: absolute; inset: 0; border-radius: 10px; overflow: hidden; box-shadow: 0 30px 60px -20px #000; z-index: 2; } .art :global(.cov) { border-radius: 10px; }
  .sleeve.c .art { box-shadow: 0 40px 80px -20px #000, 0 0 60px rgba(246,96,185,.4); }
  .info { display: grid; gap: .3rem; animation: up .8s ease; } .t { font: 700 clamp(1.4rem, min(2.2vw, 3.8vh), 2.6rem)/1.05 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .ar { font: 500 clamp(1rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; }
  .split { display: flex; height: clamp(2.2rem, 4.4vh, 3.4rem); border-radius: 99px; overflow: hidden; margin-top: .3rem; } .split i { display: grid; align-items: center; padding: 0 1rem; font-style: normal; transition: flex .8s; } .split span { font: 700 clamp(.85rem, 1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #1a0f2c; white-space: nowrap; overflow: hidden; }
  .ex { background: #F660B9; } .li { background: #FFB98E; }
  .nav { display: flex; align-items: center; justify-content: center; gap: 1.2rem; } .nav span { font: 700 clamp(.9rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; color: #CDB5D2; }
  @keyframes spin { to { transform: rotate(360deg); } } @keyframes up { from { opacity: 0; transform: translateY(12px); } }
  @media (max-width: 1000px) { .skx { grid-template-columns: 1fr; } .stage3d { min-height: 18rem; } }
  @media (prefers-reduced-motion: reduce) { .nd, .sleeve { transition: none; animation: none !important; } }
  .info :global(.spw) { margin: .4rem 0; }
  .hsl { width: 100%; margin-bottom: .6rem; } .hsl input { width: 100%; accent-color: #F660B9; height: 2rem; cursor: pointer; }
  .tk { display: flex; justify-content: space-between; font: 700 clamp(.8rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; }
  .sk .vch { padding-top: clamp(3.4rem, 6vh, 5rem); padding-bottom: clamp(4rem, 9vh, 7rem); gap: clamp(1.2rem, 2.4vh, 2rem); }
</style>
