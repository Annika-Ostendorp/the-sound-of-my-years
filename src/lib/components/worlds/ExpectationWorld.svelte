<script>
  // WORLD 08 · Expectation vs. Reality (Szene 08): drei vorab formulierte Hypothesen, aufgedeckt per Flip-Karte.
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { reveal, fmt, pct } from './data.js';

  const H = reveal.hypotheses;
  let open = $state({});
  const toggle = (id) => (open[id] = !open[id]);
  const OUT = { supported: 'Supported', not_supported: 'Not supported', mixed: 'Mixed' };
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
            <li><span>Three guesses I wrote down <b>before</b> looking at the data.</span></li>
            <li><span><b>Click a card</b> to turn it over and see what the data says.</span></li>
            <li><span>The label shows whether the guess was <b>supported, mixed or not supported</b>.</span></li>
          </ol>
        </div>
        <div class="cards">
          {#each H as h, i}
            <div class="fc" use:cinematicReveal={{ y: 40, delay: i * 0.08 }}>
              <button class="flip" class:open={open[h.id]} aria-pressed={!!open[h.id]} onclick={() => toggle(h.id)}>
                <span class="face front" data-n="0{i + 1}"><small class="tw-over">Expectation 0{i + 1}</small><b>{h.question}</b><em>{h.expected}</em><u>Reveal →</u></span>
                <span class="face back">
                  <small class="tw-over">Reality 0{i + 1}</small>
                  <span class="oc oc-{h.outcome}">{OUT[h.outcome] ?? h.outcome}</span>
                  {#if h.id === 'raye-top-three'}
                    <span class="mv">{#each h.metrics.top as [n, v]}<span class="bar"><i style="--w:{(v / topMax) * 100}%"></i><b>{n}</b><em>{fmt(v)}</em></span>{/each}</span>
                  {:else if h.id === 'more-music-in-daylight'}
                    <span class="mv two"><span><b>{fmt(h.metrics.morningPerHour)}</b>min / hour<br />07–16</span><span><b>{fmt(h.metrics.eveningPerHour)}</b>min / hour<br />17–22</span></span>
                  {:else}
                    <span class="mv two"><span><b>{pct(h.metrics.prev.share, 1)}</b>2025</span><span><b>{pct(h.metrics.now.share, 1)}</b>2026</span></span>
                  {/if}
                  <em>{h.observed}</em>
                  {#if h.testability === 'partial'}<span class="tw-flag">Partially testable</span>{/if}
                  <small class="lim">{h.limitations[0]}</small>
                </span>
              </button>
            </div>
          {/each}
        </div>
        <p class="close" use:cinematicReveal>{reveal.closingQuestion}</p>
        <p class="tw-note foot">{reveal.provenance.limitations[0]}</p>
      </div>
  </div>
</section>

<style>
  .cards { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(1rem, 2vw, 2.4rem); margin-top: 0; flex: 1; }
  .fc { perspective: 1400px; min-height: 22rem; }
  .flip { all: unset; display: block; position: relative; width: 100%; height: 100%; min-height: 22rem; cursor: pointer; transform-style: preserve-3d; transition: transform .9s cubic-bezier(.3,.7,.2,1); border-radius: 22px; }
  .flip:focus-visible { outline: 2px solid #FF945A; outline-offset: 4px; } .flip.open { transform: rotateY(180deg); }
  .face { position: absolute; inset: 0; display: grid; align-content: start; gap: .8rem; padding: 1.5rem; border-radius: 22px; backface-visibility: hidden; -webkit-backface-visibility: hidden; border: 1px solid rgba(255,255,255,.16); box-sizing: border-box; }
  .front { background: linear-gradient(160deg, rgba(255,148,90,.16), rgba(255,255,255,.03)); } .back { transform: rotateY(180deg); background: linear-gradient(160deg, rgba(246,96,185,.2), rgba(195,155,255,.08)); overflow: auto; }
  .front b { font: 700 clamp(2.1rem, 3vw, 3.6rem)/1.05 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; } .front em, .back > em { font-style: normal; font: 400 clamp(1.05rem, 1.3vw, 1.5rem)/1.45 var(--font-body, 'DM Sans', sans-serif); color: #E8D6F0; } .front u { text-decoration: none; margin-top: auto; font: 700 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; text-transform: uppercase; color: #FF945A; }
  .oc { justify-self: start; padding: .3rem 1rem; border-radius: 999px; font: 700 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-transform: uppercase; background: #FF945A; color: #1b1030; } .oc-not_supported { background: #8b5bc9; color: #fff; } .oc-mixed { background: #FFD0A8; }
  .mv { display: grid; gap: .45rem; } .mv.two { grid-template-columns: 1fr 1fr; gap: .8rem; } .mv.two > span { display: grid; gap: .1rem; font: 600 clamp(.8rem, .95vw, 1.1rem)/1.25 var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; padding: .7rem; border-radius: 14px; background: rgba(255,255,255,.06); } .mv.two b { font: 700 clamp(2rem, 3vw, 3.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #fff; }
  .bar { position: relative; display: grid; grid-template-columns: 1fr auto; padding: .3rem .6rem; font: 600 clamp(.9rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); } .bar i { position: absolute; inset: 0 auto 0 0; width: var(--w); background: linear-gradient(90deg, rgba(255,148,90,.5), rgba(246,96,185,.25)); border-radius: 6px; } .bar b, .bar em { position: relative; font-style: normal; font-weight: 600; }
  .lim { font: 400 clamp(.8rem, .9vw, 1rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; }
  .close { margin: 0; text-align: center; font: italic 400 clamp(1.8rem, 3.6vw, 4.4rem)/1.05 var(--font-editorial, 'Instrument Serif', serif); background: linear-gradient(90deg, #FF945A, #F660B9); -webkit-background-clip: text; background-clip: text; color: transparent; }
  @media (max-width: 1000px) { .cards { grid-template-columns: 1fr; } }
  .front { align-content: space-between; } .front::before { content: attr(data-n); position: absolute; right: 1.2rem; top: .4rem; font: 800 clamp(6rem, 10vw, 12rem)/1 var(--font-family, 'Syne', sans-serif); color: transparent; -webkit-text-stroke: 1.5px rgba(255,148,90,.35); pointer-events: none; }
  @media (prefers-reduced-motion: reduce) { .flip { transition: none; } }
</style>
