<script>
  // WORLD 08 · Expectation vs. Reality (Szene 08): drei vorab formulierte Hypothesen, aufgedeckt per Flip-Karte.
  import { onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { reveal, fmt, pct } from './data.js';

  const H = reveal.hypotheses;
  // Schallplatten-Prinzip: Hülle wählen, Platte legt sich auf, Tonarm setzt auf, Nadel zeigt das Ergebnis.
  let sel = $state(null), playing = $state(false), shown = $state(false), timers = [];
  const pick = (i) => {
    timers.forEach(clearTimeout); timers = [];
    if (sel === i) return;
    const quick = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    sel = i; playing = false; shown = false;
    timers.push(setTimeout(() => (playing = true), quick ? 0 : 1000), setTimeout(() => (shown = true), quick ? 0 : 2300));
  };
  const cur = $derived(sel === null ? null : H[sel]);
  const OUT = { supported: 'Supported', not_supported: 'Not supported', mixed: 'Mixed' };
  const SLV = ['linear-gradient(155deg,#FF945A,#c2406f 70%,#4a1f5c)','linear-gradient(155deg,#C39BFF,#6a3fb0 65%,#241046)','linear-gradient(155deg,#F660B9,#8a2a82 65%,#2b1046)'];
  const ANG = { supported: 62, mixed: 0, not_supported: -62 };
  onDestroy(() => timers.forEach(clearTimeout));
  const topMax = Math.max(...H[0].metrics.top.map((t) => t[1]));
</script>

<section id="expectation" aria-label="World 08 · Expectation versus reality">
  <WorldEntrance kind="sleeves"
    eyebrow="WORLD EIGHT · THE REVEAL" numeral="08" title="Expectation" em="vs. reality."
    lead="Three guesses written down before looking at the data."
    chips={[{ id: 'expectation-cards', n: '01', label: 'Guess, then look' }]}
    palette={{ a1: '#FF945A', a2: '#F660B9', a3: '#C39BFF', bg: '#100B1E' }} />

  <div class="tw-sec flat" style="--a1:#FF945A;--a2:#F660B9;--a3:#C39BFF;--bg:#100B1E">
    <div class="tw-glow"></div>
      <div id="expectation-cards" class="vch">
        <div class="vch-head">
          <div>
            <div use:cinematicReveal><ChapterMark n={1} total={1} title="Guess, then look" /></div>
            <h3 class="vch-h" use:cinematicReveal>What I expected. <em>What the data says.</em></h3>
            <p class="vch-q"><b>THE QUESTION</b>Was I right about my own listening?</p>
          </div>
          <ol class="how" use:cinematicReveal>
            <li><span>Three guesses I wrote down <b>before</b> looking at the data. Each one is a record sleeve.</span></li>
            <li><span><b>Pick a sleeve</b>. The record goes on the turntable and the needle drops.</span></li>
            <li><span>Where the needle lands: <b>supported, mixed or not supported</b>.</span></li>
          </ol>
        </div>

        <div class="xs" use:cinematicReveal={{ y: 40 }}>
          <div class="crate" role="group" aria-label="Three guesses, one per record sleeve">
            {#each H as h, i}
              <button class="sl" class:on={sel === i} class:dim={sel !== null && sel !== i} aria-pressed={sel === i} style="--slv:{SLV[i % 3]}" onclick={() => pick(i)}>
                <span class="rec" aria-hidden="true"><i></i></span>
                <span class="paper"><small>SIDE A · GUESS 0{i + 1}</small><span class="hand">what I guessed</span><b>{h.question}</b><em>{h.expected}</em><u>{sel === i ? 'On the turntable' : 'Pull the record →'}</u></span>
              </button>
            {/each}
          </div>

          <div class="deck" aria-hidden="true">
            <div class="plinth"></div>
            <div class="platter" class:spin={playing}>
              {#if cur}<div class="vin" style="--slv:{SLV[sel % 3]}"><span class="lab"><b>0{sel + 1}</b></span></div>{:else}<div class="mat"><em>no record</em></div>{/if}
            </div>
            <svg class="arm" viewBox="0 0 200 200"><g class="armg" class:down={playing} style="transform-origin: 168px 34px"><line x1="168" y1="34" x2="74" y2="138" stroke="#d9d4de" stroke-width="7" stroke-linecap="round" /><rect x="58" y="128" width="26" height="14" rx="3" transform="rotate(-48 71 135)" fill="#8d879a" /><circle cx="168" cy="34" r="15" fill="#2a2338" stroke="#d9d4de" stroke-width="3" /></g></svg>
            <span class="pw" class:on={playing}></span>
          </div>

          <div class="notes" aria-live="polite">
            {#if !cur}
              <p class="tag">LINER NOTES</p><p class="idle">Pick a sleeve on the left. The record goes on, the needle drops, and the data answers.</p>
            {:else}
              {#key sel}
              <div class="rl" class:shown>
                <p class="tag">REALITY 0{sel + 1}</p>
                <h4>{cur.question}</h4>
                <div class="gauge">
                  <svg viewBox="0 0 200 110" aria-hidden="true"><path d="M20 100 A80 80 0 0 1 180 100" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="14" stroke-linecap="round" /><path d="M20 100 A80 80 0 0 1 66 31" fill="none" stroke="#8b5bc9" stroke-width="14" stroke-linecap="round" /><path d="M72 28 A80 80 0 0 1 128 28" fill="none" stroke="#FFD0A8" stroke-width="14" /><path d="M134 31 A80 80 0 0 1 180 100" fill="none" stroke="#FF945A" stroke-width="14" stroke-linecap="round" /><g class="gn" style="transform: rotate({shown ? (ANG[cur.outcome] ?? 0) : -90}deg); transform-origin: 100px 100px"><line x1="100" y1="100" x2="100" y2="34" stroke="#fff" stroke-width="4" stroke-linecap="round" /></g><circle cx="100" cy="100" r="9" fill="#fff" /></svg>
                  <span class="oc oc-{cur.outcome}">{shown ? (OUT[cur.outcome] ?? cur.outcome) : 'Listening…'}</span>
                </div>
                <div class="res">
                  {#if cur.id === 'raye-top-three'}
                    <span class="mv">{#each cur.metrics.top as [n, v]}<span class="bar"><i style="--w:{(v / topMax) * 100}%"></i><b>{n}</b><em>{fmt(v)}</em></span>{/each}</span>
                  {:else if cur.id === 'more-music-in-daylight'}
                    <span class="mv two"><span><b>{fmt(cur.metrics.morningPerHour)}</b>min / hour<br />07–16</span><span><b>{fmt(cur.metrics.eveningPerHour)}</b>min / hour<br />17–22</span></span>
                  {:else}
                    <span class="mv two"><span><b>{pct(cur.metrics.prev.share, 1)}</b>2025</span><span><b>{pct(cur.metrics.now.share, 1)}</b>2026</span></span>
                  {/if}
                  <p class="obs">{cur.observed}</p>
                  {#if cur.testability === 'partial'}<span class="tw-flag">Partially testable</span>{/if}
                  <small class="lim">{cur.limitations[0]}</small>
                </div>
              </div>
              {/key}
            {/if}
          </div>
        </div>
        <p class="close" use:cinematicReveal>{reveal.closingQuestion}</p>
        <p class="tw-note foot">{reveal.provenance.limitations[0]}</p>
      </div>
  </div>
</section>

<style>
  .xs { display: grid; grid-template-columns: minmax(0, .95fr) minmax(0, 1fr) minmax(0, 1.05fr); gap: clamp(1.2rem, 2.4vw, 3.4rem); flex: 1; min-height: 0; align-items: center; }
  /* Plattenregal */
  .crate { display: grid; gap: clamp(.7rem, 1.4vh, 1.4rem); }
  .sl { all: unset; cursor: pointer; position: relative; display: block; height: clamp(6.5rem, 13vh, 11rem); transition: transform .5s cubic-bezier(.3,.8,.3,1), opacity .4s, filter .4s; } .sl:focus-visible { outline: 2px solid #FF945A; outline-offset: 4px; border-radius: 14px; }
  .sl:hover { transform: translateX(.6rem); } .sl.dim { opacity: .5; filter: saturate(.6); } .sl.on { transform: translateX(-.6rem); }
  .paper { position: absolute; inset: 0; z-index: 2; display: grid; align-content: space-between; padding: clamp(.8rem, 1.2vw, 1.6rem) clamp(1rem, 1.6vw, 2rem); border-radius: 14px; background: var(--slv); box-shadow: 0 24px 40px -22px #000, inset 0 0 0 1px rgba(255,255,255,.22), inset 0 -60px 60px -40px rgba(0,0,0,.45); gap: .25rem; }
  .paper small { font: 700 clamp(.62rem, .75vw, .9rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; color: rgba(255,255,255,.85); } .hand { font: 400 clamp(1.1rem, 1.5vw, 1.8rem) var(--font-hand, 'Mansalva', cursive); color: #fff3ea; transform: rotate(-2deg); transform-origin: left; }
  .paper b { font: 700 clamp(1.3rem, 2vw, 2.4rem)/1.05 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .paper em { font-style: normal; font: 400 clamp(.8rem, .95vw, 1.1rem)/1.35 var(--font-body, 'DM Sans', sans-serif); color: #F4E4F2; display: -webkit-box; -webkit-line-clamp: 2; line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; } .paper u { text-decoration: none; font: 700 clamp(.7rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #fff; }
  .rec { position: absolute; z-index: 1; top: 5%; bottom: 5%; right: 0; aspect-ratio: 1; border-radius: 50%; background: repeating-radial-gradient(circle, #05030a 0 3px, #2a1f45 3px 4px), #05030a; transform: translateX(32%); transition: transform .6s cubic-bezier(.3,.8,.3,1); } .rec i { position: absolute; inset: 34%; border-radius: 50%; background: var(--slv); } .sl:hover .rec { transform: translateX(52%) rotate(40deg); } .sl.on .rec { transform: translateX(110%) rotate(180deg); opacity: 0; }
  /* Plattenspieler */
  .deck { position: relative; width: min(100%, 52vh); aspect-ratio: 1; justify-self: center; }
  .plinth { position: absolute; inset: 0; border-radius: 22px; background: linear-gradient(145deg, #2b2240, #130d22 70%); box-shadow: 0 40px 70px -30px #000, inset 0 0 0 1px rgba(255,255,255,.12), inset 0 2px 0 rgba(255,255,255,.14); }
  .platter { position: absolute; left: 7%; top: 12%; width: 74%; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle, #1a1328 0 30%, #0a0612 31%); box-shadow: 0 0 0 6px #241a38, 0 0 0 7px rgba(255,255,255,.15), 0 12px 30px #000; display: grid; place-items: center; } .platter.spin { animation: spinr 1.8s linear infinite; } @keyframes spinr { to { transform: rotate(360deg); } }
  .mat { width: 86%; aspect-ratio: 1; border-radius: 50%; background: #120b20; display: grid; place-items: center; box-shadow: inset 0 0 0 1px rgba(255,255,255,.08); } .mat em { font: 400 clamp(1rem, 1.3vw, 1.6rem) var(--font-hand, 'Mansalva', cursive); font-style: normal; color: #8b7aa8; transform: rotate(-6deg); }
  .vin { width: 94%; aspect-ratio: 1; border-radius: 50%; background: repeating-radial-gradient(circle, #05030a 0 3px, #2a1f45 3px 4px), #05030a; display: grid; place-items: center; animation: land .9s cubic-bezier(.3,.8,.3,1); box-shadow: inset 0 0 40px #000; } .vin::after { content: ''; position: absolute; width: 94%; aspect-ratio: 1; border-radius: 50%; background: conic-gradient(from 30deg, rgba(255,255,255,.2), transparent 16%, transparent 50%, rgba(255,255,255,.2) 66%, transparent 80%); pointer-events: none; }
  @keyframes land { from { transform: translateX(-70%) scale(.9); opacity: 0; } }
  .lab { width: 34%; aspect-ratio: 1; border-radius: 50%; background: var(--slv); display: grid; place-items: center; box-shadow: 0 0 0 4px #05030a; } .lab b { font: 800 clamp(1.2rem, 2vw, 2.4rem) var(--font-family, 'Syne', sans-serif); color: #fff; }
  .arm { position: absolute; right: -2%; top: 0; width: 62%; height: 62%; overflow: visible; pointer-events: none; } .armg { transform: rotate(-38deg); transition: transform 1.4s cubic-bezier(.3,.7,.2,1); filter: drop-shadow(0 6px 6px rgba(0,0,0,.6)); } .armg.down { transform: rotate(0deg); }
  .pw { position: absolute; right: 7%; bottom: 7%; width: .9rem; aspect-ratio: 1; border-radius: 50%; background: #3a2f4f; transition: background .3s, box-shadow .3s; } .pw.on { background: #FF945A; box-shadow: 0 0 14px #FF945A; }
  /* Liner Notes */
  .notes { align-self: stretch; display: grid; align-content: center; padding: clamp(1rem, 1.6vw, 2.2rem); border-radius: 18px; background: linear-gradient(160deg, rgba(255,255,255,.07), rgba(255,255,255,.02)); border: 1px solid rgba(255,255,255,.14); min-height: 0; overflow: hidden; }
  .tag { margin: 0 0 .5rem; font: 700 clamp(.7rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; color: #FF945A; } .idle { margin: 0; font: 400 clamp(1.4rem, 2vw, 2.4rem)/1.2 var(--font-editorial, 'Instrument Serif', serif); font-style: italic; color: #E8D6F0; }
  .rl h4 { margin: 0 0 .6rem; font: 700 clamp(1.3rem, 1.9vw, 2.3rem)/1.05 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .rl { display: grid; gap: .3rem; animation: nin .5s ease; } @keyframes nin { from { opacity: 0; transform: translateY(10px); } }
  .gauge { display: grid; justify-items: center; gap: .3rem; } .gauge svg { width: min(100%, 10.5rem); } .gn { transition: transform 1.2s cubic-bezier(.3,1.4,.4,1); }
  .res { display: grid; gap: .6rem; transition: opacity .6s; opacity: 0; } .rl.shown .res { opacity: 1; }
  .obs { margin: 0; font: 400 clamp(.9rem, 1.05vw, 1.25rem)/1.35 var(--font-body, 'DM Sans', sans-serif); color: #E8D6F0; }
  .oc { justify-self: center; padding: .3rem 1rem; border-radius: 999px; font: 700 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-transform: uppercase; background: #FF945A; color: #1b1030; } .oc-not_supported { background: #8b5bc9; color: #fff; } .oc-mixed { background: #FFD0A8; }
  .mv { display: grid; gap: .45rem; } .mv.two { grid-template-columns: 1fr 1fr; gap: .8rem; } .mv.two > span { display: grid; gap: .1rem; font: 600 clamp(.8rem, .95vw, 1.1rem)/1.25 var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; padding: .7rem; border-radius: 14px; background: rgba(255,255,255,.06); } .mv.two b { font: 700 clamp(2rem, 3vw, 3.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #fff; }
  .bar { position: relative; display: grid; grid-template-columns: 1fr auto; padding: .3rem .6rem; font: 600 clamp(.9rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); } .bar i { position: absolute; inset: 0 auto 0 0; width: var(--w); background: linear-gradient(90deg, rgba(255,148,90,.5), rgba(246,96,185,.25)); border-radius: 6px; } .bar b, .bar em { position: relative; font-style: normal; font-weight: 600; }
  .lim { font: 400 clamp(.75rem, .85vw, 1rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; }
  .close { margin: 0; text-align: center; font: italic 400 clamp(1.8rem, 3.6vw, 4.4rem)/1.05 var(--font-editorial, 'Instrument Serif', serif); background: linear-gradient(90deg, #FF945A, #F660B9); -webkit-background-clip: text; background-clip: text; color: transparent; }
  @media (max-width: 1000px) { .xs { grid-template-columns: 1fr; } .deck { width: min(100%, 24rem); } }
  @media (prefers-reduced-motion: reduce) { .platter.spin, .vin, .rl { animation: none; } .armg, .gn, .sl, .rec { transition: none; } }
</style>
