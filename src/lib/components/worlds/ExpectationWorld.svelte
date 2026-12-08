<script>
  import ShapeGlow from '../hardware/ShapeGlow.svelte';
  // WORLD 08 · Expectation vs. Reality (Szene 08): sieben vorab formulierte Hypothesen, aufgedeckt per Flip-Karte.
  import { onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { reveal, fmt, pct } from './data.js';

  import { H } from './expectationData.js';

  // Geführt: eine Vermutung pro Bildschirm. Erst die Vermutung lesen, dann die Daten ansehen, dann weiter.
  let cur = $state(0), shown = $state(false), seen = $state([]);
  const OUT = { supported: 'Supported', not_supported: 'Not supported', mixed: 'Mixed' };
  const MARK = { supported: '✓', not_supported: '✗', mixed: '~' };
  const num = (h) => (h.num ? h.num : h.id === 'raye-top-three' ? `#1 = ${fmt(h.metrics.top[0][1])} min` : h.id === 'more-music-in-daylight' ? `${fmt(h.metrics.morningPerHour)} vs ${fmt(h.metrics.eveningPerHour)} min/h` : `${pct(h.metrics.prev.share, 1)} → ${pct(h.metrics.now.share, 1)}`);
  const check = () => { shown = true; if (!seen.includes(cur)) seen = [...seen, cur]; };
  const next = () => { if (cur < H.length - 1) { cur += 1; shown = false; } };
  const back = () => { if (cur > 0) { cur -= 1; shown = seen.includes(cur); } };
  const count = (o) => H.filter((h, i) => h.outcome === o && seen.includes(i)).length;
  const h = $derived(H[cur]);
  const POS = { not_supported: 0, mixed: 50, supported: 100 };
</script>

<section id="expectation" aria-label="World 08 · Expectation versus reality">
  <WorldEntrance kind="scale"
    eyebrow="WORLD EIGHT · THE REVEAL" numeral="08" title="Expectation" em="vs. reality."
    lead="Seven guesses written down before looking at the data."
    chips={[{ id: 'expectation-cards', n: '01', label: 'Guess, then look' }]}
    palette={{ a1: '#FF945A', a2: '#F660B9', a3: '#C39BFF', bg: '#100B1E' }} />

  <div class="tw-sec flat" style="--a1:#FF945A;--a2:#F660B9;--a3:#C39BFF;--bg:#100B1E">
    <ShapeGlow shape="sun" />
    <div id="expectation-cards" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={1} total={1} title="Guess, then look" /></div>
          <h3 class="vch-h" use:cinematicReveal>What I expected. <em>What the data says.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>Was I right about my own listening?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span>One guess per screen, written down <b>before</b> I looked at the data.</span></li>
          <li><span>Press <b>Check the data</b>. The measurement appears on the same card, with a scale that shows how close I was.</span></li>
          <li><span>The verdict says <b>✓ supported, ~ mixed or ✗ not supported</b>.</span></li>
        </ol></details>
      </div>

      <div class="gd">
        <div class="dots" role="group" aria-label="Guess {cur + 1} of {H.length}">{#each H as _, i}<i class:on={i === cur} class:dn={seen.includes(i)}></i>{/each}</div>
        {#key cur}
        <article class="slip" data-o={h.outcome}>
          <small>GUESS {String(cur + 1).padStart(2, '0')} OF {String(H.length).padStart(2, '0')}</small>
          <b class="qs">{h.question}</b>
          <span class="gs">{h.expected.replace(/^My guess: /, '')}</span>
          {#if !shown}
            <button class="st" onclick={check}>Check the data</button>
          {:else}
            <div class="res" aria-live="polite">
              <small>MEASURED</small>
              <b class="nu">{num(h)}</b>
              <span class="ob">{h.observed}</span>
              <div class="mt" aria-hidden="true"><i style="--p:{POS[h.outcome] ?? 50}%"></i><span>Not supported</span><span>Mixed</span><span>Supported</span></div>
              <span class="vd"><b>{MARK[h.outcome] ?? '?'}</b> {OUT[h.outcome] ?? h.outcome}</span>
            </div>
          {/if}
        </article>
        {/key}
        <div class="nav">
          <button class="ghost" onclick={back} disabled={cur === 0}>Back</button>
          {#if shown && cur < H.length - 1}<button class="st next" onclick={next}>Next guess</button>{/if}
        </div>
      </div>

      <p class="close" use:cinematicReveal>{reveal.closingQuestion}</p>
      <details class="dsc noted"><summary>Method &amp; notes</summary><p class="tw-note foot">{reveal.provenance.limitations[0]}</p></details>
    </div>
  </div>
</section>

<style>
  .gd { display: grid; justify-items: center; gap: clamp(1rem, 3vh, 2rem); max-width: 52rem; margin: 0 auto; padding: clamp(.4rem, 2vh, 1.4rem) 0; }
  .dots { display: flex; gap: .6rem; } .dots i { width: .7rem; height: .7rem; border-radius: 50%; background: rgba(205,181,210,.25); transition: background .3s, transform .3s; } .dots i.dn { background: #CDB5D2; } .dots i.on { background: #FF945A; transform: scale(1.5); }
  .slip { position: relative; width: 100%; min-height: clamp(20rem, 46vh, 28rem); display: flex; flex-direction: column; gap: .9rem; padding: clamp(1.4rem, 2.6vw, 2.6rem) clamp(1.4rem, 3vw, 3rem) clamp(1.4rem, 2.4vw, 2.4rem) clamp(3rem, 5vw, 5rem); border-radius: 8px; color: #15121c; box-shadow: 0 1.6rem 3rem -1rem rgba(0,0,0,.7); animation: dealt .6s cubic-bezier(.2,.9,.2,1) both;
    background: linear-gradient(90deg, transparent calc(clamp(2.2rem, 3.6vw, 4rem) - 1px), rgba(214,70,90,.55) calc(clamp(2.2rem, 3.6vw, 4rem) - 1px) calc(clamp(2.2rem, 3.6vw, 4rem) + 1px), transparent 0), repeating-linear-gradient(180deg, transparent 0 1.9rem, rgba(70,110,190,.18) 1.9rem calc(1.9rem + 1px)), linear-gradient(180deg, #fffaf0, #f3e9d6); }
  @keyframes dealt { from { opacity: 0; transform: translateY(1.6rem) rotate(-1.5deg); } to { opacity: 1; transform: none; } }
  small { font: 700 clamp(.62rem, .72vw, .8rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; color: #7a6d8c; }
  .qs { font: 800 clamp(1.6rem, 2.8vw, 3rem)/1.05 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; }
  .gs { font: 400 clamp(1.3rem, 2vw, 2.2rem)/1.2 var(--font-hand, 'Mansalva', cursive); color: #2b5fb0; }
  .res { display: grid; gap: .5rem; border-top: 2px dashed rgba(21,18,28,.25); padding-top: .9rem; margin-top: .3rem; animation: dealt .5s ease both; }
  .nu { font: 800 clamp(2.2rem, 4.4vw, 4.6rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; }
  .ob { font: 500 clamp(1rem, 1.2vw, 1.3rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #3a3248; max-width: 38rem; }
  .mt { position: relative; display: grid; grid-template-columns: repeat(3, 1fr); margin-top: .6rem; padding-top: 1rem; border-top: 3px solid rgba(21,18,28,.18); font: 700 .66rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #7a6d8c; } .mt span:nth-of-type(2) { text-align: center; } .mt span:nth-of-type(3) { text-align: right; }
  .mt i { position: absolute; top: -.55rem; left: 0; width: 1.1rem; height: 1.1rem; margin-left: -.55rem; border-radius: 50%; background: #15121c; box-shadow: 0 0 0 4px rgba(255,250,240,.9); animation: slide .9s cubic-bezier(.3,1.2,.4,1) .25s both; } @keyframes slide { from { left: 50%; } to { left: var(--p); } }
  .vd { font: 800 clamp(1rem, 1.3vw, 1.4rem) var(--font-family, 'Syne', sans-serif); } .vd b { margin-right: .3rem; }
  .slip[data-o='supported'] .vd { color: #1f7a4d; } .slip[data-o='not_supported'] .vd { color: #b02a3c; } .slip[data-o='mixed'] .vd { color: #a8742a; }
  .nav { display: flex; gap: 1rem; align-items: center; min-height: 3rem; }
  .st { all: unset; cursor: pointer; align-self: flex-start; margin-top: auto; padding: .7rem 1.6rem; border-radius: 999px; background: #15121c; color: #fff; font: 800 clamp(.9rem, 1.05vw, 1.15rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .03em; transition: background .2s, transform .2s; } .st:hover { background: #2b5fb0; transform: translateY(-2px); } .st:focus-visible { outline: 2px solid #2b5fb0; outline-offset: 3px; }
  .st.next { margin: 0; background: linear-gradient(135deg, #FF945A, #F660B9); color: #1a0f1e; } .st.next:hover { background: linear-gradient(135deg, #ffb07a, #ff80cc); }
  .ghost { all: unset; cursor: pointer; padding: .55rem 1.2rem; border-radius: 999px; border: 1.5px solid rgba(255,208,168,.5); color: #FFE0C8; font: 700 clamp(.75rem, .85vw, .95rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; } .ghost:hover:not(:disabled) { background: rgba(255,208,168,.16); } .ghost:disabled { opacity: .3; cursor: default; } .ghost:focus-visible { outline: 2px solid #FFC79A; outline-offset: 3px; }
  .close { margin: clamp(1.4rem, 4vh, 3rem) 0 0; text-align: center; font: italic 400 clamp(1.8rem, 3.6vw, 4.4rem)/1.05 var(--font-editorial, 'Instrument Serif', serif); background: linear-gradient(90deg, #FF945A, #F660B9); -webkit-background-clip: text; background-clip: text; color: transparent; }
  @media (prefers-reduced-motion: reduce) { .slip, .res, .mt i { animation: none; } }
</style>
