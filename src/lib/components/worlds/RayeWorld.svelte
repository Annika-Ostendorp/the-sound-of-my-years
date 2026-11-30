<script>
  // SPECIAL CHAPTER · RAYE: The Artist Who Stayed (Szene 06). Atmosphärenwechsel: Burgund, Gold, Bühnenlicht.
  // Bühnenstil nach dem Moodboard: Samtvorhang, Scheinwerfer, Gewitterwolke mit Regen (Minuten pro Monat), Notizbuchseite (Erinnerung), Tracklist-Notizen.
  // Kapitel: 1 Regen unter der Wolke (goldener Faden) · 2 Daten vs. Erinnerung · 3 Tracklist (Solo / Features / First heard).
  import { onMount } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { raye, nameOf, fmt, pct, monthLabel, dateLabel } from './data.js';

  // PERSÖNLICH: hier den eigenen Erinnerungstext eintragen. Er wird bewusst als Erinnerung gekennzeichnet, nicht als Messwert.
  const MEMORY = { title: 'A concert in Berlin', when: 'January 2026', text: 'Add your own words here: what the evening was like.' };

  const M = raye.monthly, share = raye.monthlyShare;
  let zoom = $state(false);
  const start = $derived(zoom ? M.findIndex((m) => m.month === '2025-10') : 0);
  const view = $derived(M.slice(start));
  const maxV = $derived(Math.max(...view.map((m) => m.minutes)));
  const xp = (i) => 3 + (i / Math.max(1, view.length - 1)) * 94;
  const ci = $derived(view.findIndex((m) => m.month === raye.concert.month));
  const pi = $derived(view.findIndex((m) => m.month === raye.peak.month));
  let hov = $state(null);
  let drawn = $state(false), host;
  onMount(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { drawn = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { drawn = true; io.disconnect(); } }, { threshold: 0.3 }); io.observe(host); return () => io.disconnect();
  });
  const yrs = raye.yearly;
  const maxY = Math.max(...yrs.map((y) => y.minutes));
  const around = ['2025-12', '2026-01', '2026-02'].map((k) => { const i = M.findIndex((m) => m.month === k); return { ...M[i], share: share[i] }; });
  const wk = raye.weeks, wmax = Math.max(...wk.map((w) => w.minutes));
  const inJan = (w) => { const d = new Date(w + 'T12:00:00'); const e = new Date(d.getTime() + 6 * 864e5); return (d.getFullYear() === 2026 && d.getMonth() === 0) || (e.getFullYear() === 2026 && e.getMonth() === 0 && e.getDate() >= 1 && d.getMonth() === 0); };
  let tab = $state('solo');
</script>

<section id="raye" aria-label="Special chapter · RAYE, the artist who stayed">
  <WorldEntrance kind="curtain"
    eyebrow="SPECIAL CHAPTER · THE ARTIST WHO STAYED" numeral="06" title="Some artists become" em="more than a statistic."
    lead="A story told through listening patterns and one personal concert memory."
    chips={[{ id: 'raye-thread', n: '01', label: 'Rain under the cloud' }, { id: 'raye-note', n: '02', label: 'Data and memory' }, { id: 'raye-orbit', n: '03', label: 'The tracklist' }]}
    palette={{ a1: '#E9B96A', a2: '#C2203F', a3: '#8a1634', bg: '#12050c' }} hint="the light changes" />

  <div class="tw-sec flat rye" style="--a1:#E9B96A;--a2:#C2203F;--a3:#8a1634;--bg:#12050c">
    <div class="tw-glow"></div>

    <!-- 01 REGEN UNTER DER WOLKE -->
    <div id="raye-thread" class="vch" bind:this={host}>
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={1} total={3} title="Rain under the cloud" /></div>
          <h3 class="vch-h" use:cinematicReveal>A thread of rain <em>through the years.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>How much of my listening belongs to RAYE, and when?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>Each drop is one month.</b> The longer it falls, the more minutes of RAYE.</span></li>
          <li><span><b>Hover a drop</b> to read the month. The spotlight marks my concert memory.</span></li>
          <li><span>First recorded <b>{dateLabel(raye.firstObserved.date)}</b>. Since then {fmt(yrs.reduce((a, y) => a + y.minutes, 0))} minutes, {fmt(yrs[yrs.length - 1].minutes)} of them in {yrs[yrs.length - 1].year}.</span></li>
        </ol>
      </div>
      <div class="rstage" use:cinematicReveal={{ y: 40 }}>
        <div class="tw-row zbtn"><button class="tw-btn" aria-pressed={!zoom} onclick={() => (zoom = false)}>All years</button><button class="tw-btn" aria-pressed={zoom} onclick={() => (zoom = true)}>Zoom in: since October 2025</button></div>
        <div class="bulbs" aria-hidden="true"></div>
        <svg class="cloud" viewBox="0 0 1000 120" preserveAspectRatio="none" aria-hidden="true">
          <defs><filter id="cl" x="-5%" y="-30%" width="110%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".012 .03" numOctaves="3" seed="4" result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale="26" /><feGaussianBlur stdDeviation="2.4" /></filter>
          <linearGradient id="cg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9e3ff" /><stop offset=".45" stop-color="#7d8fd0" /><stop offset="1" stop-color="#2b2a66" /></linearGradient></defs>
          <g filter="url(#cl)" fill="url(#cg)">{#each Array(22) as _, k}<ellipse cx={30 + k * 44} cy={44 + ((k * 37) % 5) * 5} rx={58 + ((k * 13) % 4) * 9} ry={30 + ((k * 7) % 3) * 8} />{/each}</g>
        </svg>
        {#if ci >= 0}<div class="spot" style="left:{xp(ci)}%"></div><div class="mk" class:left={xp(ci) > 62} style="left:{xp(ci)}%"><b>MEMORY</b><span>{raye.concert.label}</span></div>{/if}
        <div class="rain" class:drawn>
          {#each view as m, i}
            <button class="dr" class:on={hov === i} class:pk={i === pi} class:cn={i === ci} style="left:{xp(i)}%;--len:{Math.max(2, Math.sqrt(m.minutes / maxV) * 72)}%;--d:{i * (zoom ? 70 : 14)}ms;--w:{zoom ? 7 : 3}px" aria-label="{monthLabel(m.month)}: {fmt(m.minutes)} minutes" onmouseenter={() => (hov = i)} onfocus={() => (hov = i)} onmouseleave={() => (hov = null)}><i></i></button>
          {/each}
        </div>
        <div class="floor"><div class="yl">{#each view as m, i}{#if m.month.endsWith('-01') || (zoom && i % 2 === 0)}<span style="left:{xp(i)}%">{zoom ? monthLabel(m.month, true) : m.month.slice(0, 4)}</span>{/if}{/each}</div></div>
        <p class="rd" aria-live="polite">{#if hov !== null}<b>{monthLabel(view[hov].month)}</b> · {fmt(view[hov].minutes)} min · {view[hov].plays} plays · {pct(share[start + hov], 1)} of that month's music{#if hov === pi} · <em>highest share ({raye.peak.sharePercent}%)</em>{/if}{:else}Hover a drop. The golden spotlight is a personal memory, not a measurement.{/if}</p>
      </div>
      <div class="yrs" use:cinematicReveal>{#each yrs as y}<div><b>{y.year}</b><i style="--n:{Math.max(4, (y.minutes / maxY) * 100)}%"></i><span>{fmt(y.minutes)} min · {pct(y.share, 1)}</span></div>{/each}</div>
    </div>

    <!-- 02 DATEN UND ERINNERUNG -->
    <div id="raye-note" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={2} total={3} title="Data and memory" /></div>
          <h3 class="vch-h" use:cinematicReveal>January 2026: <em>two kinds of evidence.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>What does the data show around my concert, and what can only I tell?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span>Left, the <b>programme</b>: what the recorded listening says about December to February.</span></li>
          <li><span>Right, the <b>notebook page</b>: my own memory. It is not a measurement.</span></li>
        </ol>
      </div>
      <div class="two">
        <article class="prog" use:cinematicReveal={{ y: 40 }}>
          <p class="tag">01 · WHAT THE DATA KNOWS</p>
          <p class="pl">Recorded listening shows when RAYE appeared in my history and how it changed.</p>
          <div class="tri">{#each around as m}<div class:peak={m.month === '2026-01'}><b>{fmt(m.minutes)}</b><span>{monthLabel(m.month, true)} {m.month.slice(0, 4)}</span><em>{pct(m.share, 1)} share</em></div>{/each}</div>
          <svg class="wk" viewBox="0 0 {wk.length * 14} 80" preserveAspectRatio="none" role="img" aria-label="Weekly minutes since October 2025">
            {#each wk as w, i}<rect x={i * 14 + 1} width="11" y={74 - (w.minutes / wmax) * 70} height={Math.max(1.5, (w.minutes / wmax) * 70)} rx="2" fill={inJan(w.week) ? '#E9B96A' : '#8a3a4c'} />{/each}
          </svg>
          <p class="tw-note">Weekly minutes since October 2025; January weeks in gold.</p>
        </article>
        <div class="neq" aria-hidden="true">≠</div>
        <article class="book" use:cinematicReveal={{ y: 40 }}>
          <div class="bulbs sm" aria-hidden="true"></div>
          <p class="tag dark">02 · WHAT I REMEMBER</p>
          <p class="bt">{MEMORY.title}</p>
          <p class="bw">{MEMORY.when} · Berlin</p>
          <p class="memtxt">{MEMORY.text}</p>
          <svg class="rose" viewBox="0 0 60 80" aria-hidden="true"><path d="M30 8c-10 2-14 14-6 20 6 5 16 2 18-6 2-8-6-14-12-14zm-3 6c6-2 10 4 7 9-3 4-9 3-10-1" fill="none" stroke="#7a1c2c" stroke-width="2" stroke-linecap="round" /><path d="M30 32c0 14-2 28-4 44M30 52c8-2 12-8 14-14-6 0-12 4-14 14z" fill="none" stroke="#3f5a2c" stroke-width="2" stroke-linecap="round" /></svg>
          <p class="flag">Personal memory · not recorded data</p>
        </article>
      </div>
      <p class="tw-note foot">Recorded data does not equal personal memory, and the memory does not establish causation. {raye.concert.note}</p>
    </div>

    <!-- 03 TRACKLIST -->
    <div id="raye-orbit" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={3} total={3} title="The tracklist" /></div>
          <h3 class="vch-h" use:cinematicReveal>Tracklist <em>notes.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Which of her songs did I play most, and who plays alongside her?</p>
        </div>
        <ol class="how" use:cinematicReveal>
          <li><span><b>Turn the page:</b> solo tracks, features, or the first song I heard.</span></li>
          <li><span>The lamps on the right show the artists that appear in <b>the same session</b> as RAYE.</span></li>
        </ol>
      </div>
      <div class="three">
        <div class="note" use:cinematicReveal={{ y: 40 }}>
          <div class="tabs">{#each [['solo', 'Solo tracks'], ['feat', 'Features'], ['first', 'First heard']] as [k, l]}<button class="tb" class:on={tab === k} aria-pressed={tab === k} onclick={() => (tab = k)}>{l}</button>{/each}</div>
          {#if tab === 'solo'}
            <ol class="hw">{#each raye.topTracks as t, i}<li><span>{i + 1}.</span><b>{t.title}</b><em>{fmt(t.minutes)} min · {t.plays} plays</em></li>{/each}</ol>
            <p class="fine">{raye.artistCreditPolicy}</p>
          {:else if tab === 'feat'}
            <p class="pl dk">Features need a verified song-collaboration match.</p>
            {#if raye.featureCandidates.length}<p class="tag dark">Unverified candidates (title mentions RAYE)</p><ol class="hw">{#each raye.featureCandidates.slice(0, 5) as f}<li><span>?</span><b>{f.title}</b><em>{f.artist} · {fmt(f.minutes)} min</em></li>{/each}</ol>{/if}
            <p class="fine">Candidates are not counted anywhere until you confirm them.</p>
          {:else}
            <p class="bt big">{raye.firstObserved.title}</p><p class="pl dk">First observed play on {dateLabel(raye.firstObserved.date)}.</p>
            <p class="fine">First observed is not first ever heard: the archive may start later than the music did.</p>
          {/if}
        </div>
        <div class="lamps" use:cinematicReveal={{ y: 40 }}>
          <p class="tag">WHO SHE TRAVELS WITH</p>
          <p class="pl">Artists in the same listening session as RAYE, all years{raye.neighboursCurrent.length ? ' and in 2026' : ''}.</p>
          {#each raye.neighboursAll.slice(0, 5) as [id, sh, , lift]}<div class="lp"><i></i><b>{nameOf(id)}</b><small>{sh} sessions · {lift}× more than chance</small></div>{/each}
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
  .rstage { position: relative; flex: 1; min-height: clamp(20rem, 38vh, 40rem); border-radius: 20px; overflow: hidden; background: linear-gradient(180deg, rgba(10,2,6,.55), rgba(40,6,18,.2) 45%, rgba(10,2,6,.7)); box-shadow: inset 0 0 90px rgba(0,0,0,.65), 0 0 0 1px rgba(233,185,106,.3); }
  .zbtn { position: absolute; left: 1rem; bottom: calc(12% + .8rem); z-index: 7; }
  .bulbs { position: absolute; top: 0; left: 0; right: 0; height: 22px; background: radial-gradient(circle at 11px 11px, #FFE9B8 0 3.5px, rgba(255,200,120,.45) 4px, transparent 9px) 0 0 / 34px 22px repeat-x; z-index: 5; animation: twinkle 3s ease-in-out infinite; }
  .bulbs.sm { height: 16px; background-size: 26px 16px; background-image: radial-gradient(circle at 8px 8px, #fff3d0 0 2.5px, rgba(255,200,120,.5) 3px, transparent 7px); }
  @keyframes twinkle { 50% { opacity: .65; } }
  .cloud { position: absolute; left: 0; right: 0; top: 20px; width: 100%; height: 15%; z-index: 3; filter: drop-shadow(0 12px 28px rgba(120,150,255,.55)); }
  .spot { position: absolute; top: 14%; bottom: 14%; width: 20%; transform: translateX(-50%); background: linear-gradient(rgba(255,236,190,.5), rgba(255,236,190,.05) 80%, transparent); clip-path: polygon(40% 0, 60% 0, 100% 100%, 0 100%); pointer-events: none; z-index: 1; filter: blur(2px); }
  .mk { position: absolute; top: 40%; transform: translate(10px, 0); z-index: 6; display: grid; gap: .1rem; pointer-events: none; } .mk.left { transform: translate(calc(-100% - 10px), 0); text-align: right; } .mk b { font: 700 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; color: #FFE9B8; } .mk span { font: 400 clamp(1.1rem, 1.5vw, 1.8rem) var(--font-hand, 'Mansalva', cursive); color: #FFF3D8; }
  .rain { position: absolute; inset: 0; z-index: 4; }
  .dr { all: unset; position: absolute; top: 15%; height: calc(var(--len) + 0%); width: max(12px, var(--w)); transform: translateX(-50%); cursor: pointer; display: block; }
  .dr i { position: absolute; left: 50%; top: 0; bottom: 0; width: var(--w); transform: translateX(-50%) scaleY(0); transform-origin: top; border-radius: 4px; background: linear-gradient(rgba(233,185,106,.15), #E9B96A 85%); transition: transform 1.4s cubic-bezier(.3,.7,.2,1) var(--d), filter .2s; }
  .dr i::after { content: ''; position: absolute; left: 50%; bottom: -3px; width: calc(var(--w) + 4px); aspect-ratio: 1; border-radius: 50%; background: #FFE9B8; transform: translateX(-50%); box-shadow: 0 0 10px #FFD98A; }
  .rain.drawn .dr i { transform: translateX(-50%) scaleY(1); }
  .dr.on i, .dr:focus-visible i { filter: brightness(1.5) drop-shadow(0 0 8px #FFD98A); } .dr.pk i::after { background: #ff6b88; box-shadow: 0 0 14px #ff3f63; } .dr.cn i { background: linear-gradient(rgba(255,255,255,.2), #fff 85%); } .dr:focus-visible { outline: 2px solid #fff; }
  .floor { position: absolute; left: 0; right: 0; bottom: 0; height: 12%; z-index: 4; background: linear-gradient(transparent, rgba(0,0,0,.75)); border-top: 1px solid rgba(233,185,106,.35); } .yl span { position: absolute; top: .5rem; transform: translateX(-50%); font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; }
  .rd { position: absolute; left: 0; right: 0; bottom: .3rem; margin: 0; text-align: center; z-index: 6; font: 500 clamp(.95rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #F6E7CF; } .rd b { color: #FFE9B8; } .rd em { color: #FFB4C0; }
  .yrs { display: grid; grid-template-columns: repeat(auto-fit, minmax(7rem, 1fr)); gap: .6rem; } .yrs div { display: grid; gap: .25rem; } .yrs b { font: 400 clamp(1.3rem, 1.8vw, 2.2rem) var(--font-editorial, 'Instrument Serif', serif); color: #F6E7CF; } .yrs i { display: block; height: .55rem; width: var(--n); border-radius: 6px; background: linear-gradient(90deg, #E9B96A, #C2203F); } .yrs span { font: 600 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #E7C9B4; }
  .tag { margin: 0; font: 700 clamp(.7rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; color: #E9B96A; } .tag.dark { color: #7a1c2c; }
  .pl { margin: .3rem 0; font: 400 clamp(1.15rem, 1.5vw, 1.8rem)/1.25 var(--font-editorial, 'Instrument Serif', serif); color: #F3D9C4; } .pl.dk { color: #3a2a22; }
  .two { display: grid; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); gap: clamp(1rem, 2.4vw, 3rem); align-items: stretch; flex: 1; } @media (max-width: 1000px) { .two { grid-template-columns: 1fr; } .neq { display: none; } }
  .prog { padding: clamp(1.2rem, 2vw, 2.4rem); border-radius: 18px; background: linear-gradient(160deg, rgba(10,2,6,.7), rgba(60,10,26,.5)); border: 1px solid rgba(233,185,106,.45); display: grid; gap: .8rem; align-content: start; }
  .tri { display: grid; grid-template-columns: repeat(3, 1fr); gap: .6rem; } .tri div { padding: .8rem; border-radius: 14px; background: rgba(255,255,255,.06); display: grid; gap: .1rem; } .tri .peak { background: rgba(233,185,106,.18); outline: 1px solid rgba(233,185,106,.65); }
  .tri b { font: 400 clamp(2rem, 3vw, 3.8rem)/1 var(--font-editorial, 'Instrument Serif', serif); color: #FFF3D8; } .tri span { font: 700 clamp(.7rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #E7C9B4; } .tri em { font: normal 600 clamp(.85rem, 1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #E9B96A; }
  .wk { width: 100%; height: clamp(5rem, 11vh, 9rem); display: block; }
  .neq { align-self: center; font: 400 clamp(3rem, 6vw, 7rem)/1 var(--font-editorial, 'Instrument Serif', serif); color: #E9B96A; }
  .book { position: relative; padding: clamp(1.4rem, 2.2vw, 2.8rem) clamp(1.4rem, 2.2vw, 3rem); border-radius: 8px 18px 18px 8px; background: repeating-linear-gradient(transparent 0 2.2rem, rgba(90,60,40,.16) 2.2rem calc(2.2rem + 1px)), linear-gradient(135deg, #F7ECD8, #E9D6B8); color: #2c1b14; box-shadow: 0 30px 60px -20px #000, inset 6px 0 0 rgba(0,0,0,.08); display: grid; gap: .5rem; align-content: start; transform: rotate(.6deg); } .book .bulbs { position: absolute; left: 0; right: 0; top: -8px; } 
  .bt { margin: 0; font: 400 clamp(1.8rem, 2.6vw, 3.2rem)/1.05 var(--font-hand, 'Mansalva', cursive); color: #5b1020; } .bt.big { font-size: clamp(2rem, 3vw, 3.6rem); } .bw { margin: 0; font: 700 clamp(.8rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #7a5a48; }
  .memtxt { margin: .4rem 0; font: 400 clamp(1.3rem, 1.9vw, 2.3rem)/1.45 var(--font-hand, 'Mansalva', cursive); color: #2c1b14; max-width: 32ch; } .rose { position: absolute; right: 1.6rem; bottom: 1rem; width: clamp(3rem, 5vw, 6rem); opacity: .85; }
  .flag { margin: auto 0 0; display: inline-block; justify-self: start; padding: .3rem .8rem; border: 1.5px dashed #7a1c2c; border-radius: 999px; font: 700 .75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #7a1c2c; }
  .three { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(16rem, 1fr); gap: clamp(1rem, 2.4vw, 3rem); flex: 1; align-items: stretch; } @media (max-width: 1000px) { .three { grid-template-columns: 1fr; } }
  .note { position: relative; padding: clamp(1.4rem, 2.2vw, 2.6rem); border-radius: 8px 18px 18px 8px; background: repeating-linear-gradient(transparent 0 2.4rem, rgba(90,60,40,.16) 2.4rem calc(2.4rem + 1px)), linear-gradient(135deg, #F7ECD8, #E9D6B8); color: #2c1b14; box-shadow: 0 30px 60px -20px #000; display: grid; gap: .8rem; align-content: start; }
  .tabs { display: flex; gap: .6rem; flex-wrap: wrap; } .tb { all: unset; cursor: pointer; padding: .4rem 1rem; border-radius: 999px; border: 1.5px solid #7a1c2c; font: 700 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-transform: uppercase; color: #7a1c2c; } .tb.on { background: #7a1c2c; color: #F7ECD8; } .tb:focus-visible { outline: 3px solid #E9B96A; outline-offset: 2px; }
  .hw { list-style: none; margin: 0; padding: 0; display: grid; gap: .3rem; } .hw li { display: grid; grid-template-columns: 2.4rem 1fr auto; gap: .8rem; align-items: baseline; } .hw span { font: 400 clamp(1.2rem, 1.6vw, 2rem) var(--font-hand, 'Mansalva', cursive); color: #7a1c2c; } .hw b { font: 400 clamp(1.3rem, 1.9vw, 2.3rem) var(--font-hand, 'Mansalva', cursive); color: #2c1b14; } .hw em { font: normal 600 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #7a5a48; }
  .fine { margin: 0; font: 500 clamp(.8rem, .95vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #6a4a38; }
  .lamps { display: grid; gap: .8rem; align-content: start; padding: clamp(1.2rem, 2vw, 2.4rem); border-radius: 18px; background: linear-gradient(160deg, rgba(10,2,6,.7), rgba(60,10,26,.5)); border: 1px solid rgba(233,185,106,.45); }
  .lp { display: grid; grid-template-columns: auto 1fr; gap: .1rem 1rem; align-items: center; } .lp i { grid-row: span 2; width: 1.5rem; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #fff, #FFD98A 45%, #c88a2a); box-shadow: 0 0 18px #FFD98A; animation: twinkle 3s ease-in-out infinite; } .lp b { font: 400 clamp(1.3rem, 1.8vw, 2.2rem) var(--font-editorial, 'Instrument Serif', serif); color: #F6E7CF; } .lp small { font: 600 clamp(.75rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #E7C9B4; }
  @media (prefers-reduced-motion: reduce) { .bulbs, .lp i { animation: none; } .dr i { transition: none; } }
</style>
