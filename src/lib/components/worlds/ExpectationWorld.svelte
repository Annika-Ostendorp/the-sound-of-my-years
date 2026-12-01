<script>
  // WORLD 08 · Expectation vs. Reality (Szene 08): sieben vorab formulierte Hypothesen, aufgedeckt per Flip-Karte.
  import { onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { reveal, fmt, pct, returning, raye } from './data.js';
  import rhythmData from '../../data/rhythm_2026_preview.json';

  // Die vier Annahmen aus dem Portal, geprüft mit denselben Daten wie in den Welten 02, 05 und 06.
  const hoursAll = rhythmData.profiles.find((p) => p.id === 'ALL').hours;
  const PARTS = [['night', 0, 6], ['morning', 6, 12], ['afternoon', 12, 18], ['evening', 18, 24]];
  const tot = hoursAll.reduce((a, b) => a + b, 0);
  const sh = PARTS.map(([n, a, b]) => [n, hoursAll.slice(a, b).reduce((x, y) => x + y, 0) / tot]);
  const topPart = sh.reduce((x, y) => (y[1] > x[1] ? y : x));
  const prof = (id) => rhythmData.profiles.find((p) => p.id === id).hours;
  const corr = (a, b) => { const n = a.length, ma = a.reduce((x, y) => x + y, 0) / n, mb = b.reduce((x, y) => x + y, 0) / n; let nu = 0, da = 0, db = 0; for (let i = 0; i < n; i++) { nu += (a[i] - ma) * (b[i] - mb); da += (a[i] - ma) ** 2; db += (b[i] - mb) ** 2; } return nu / Math.sqrt(da * db || 1); };
  const DAYS = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'], FULLD = { MON: 'Monday', TUE: 'Tuesday', WED: 'Wednesday', THU: 'Thursday', FRI: 'Friday', SAT: 'Saturday', SUN: 'Sunday' };
  let twin = { r: -2 };
  for (let i = 0; i < 7; i++) for (let j = i + 1; j < 7; j++) { const c = corr(prof(DAYS[i]), prof(DAYS[j])); if (c > twin.r) twin = { r: c, a: DAYS[i], b: DAYS[j] }; }
  const y21 = raye.yearly.find((y) => y.year === 2021);
  const PORTAL = [
    { id: 'p-habits', custom: true, question: 'I thought I knew my listening habits.', expected: 'My guess: evenings are my loudest part of the day.', outcome: topPart[0] === 'evening' ? 'supported' : 'not_supported', num: `top: ${topPart[0]} ${Math.round(topPart[1] * 100)}%`, stats: [[Math.round(sh[3][1] * 100) + '%', 'evening share'], [Math.round(topPart[1] * 100) + '%', topPart[0] + ' share (top)']], observed: `My loudest part of the day is the ${topPart[0]} (${Math.round(topPart[1] * 100)}% of minutes), the evening has ${Math.round(sh[3][1] * 100)}%.`, limitations: ['Average day, all days of the recorded period.'] },
    { id: 'p-returning', custom: true, question: 'Did those songs ever really leave?', expected: 'My guess: songs I love never really go away.', outcome: 'mixed', num: `${returning.strongReturns} strong returns`, stats: [[fmt(returning.strongReturns), 'strong returns'], [returning.minimumGapDays + '+', 'days of silence first']], observed: `They did leave: at least ${returning.minimumGapDays} days of silence. But ${fmt(returning.strongReturns)} songs came back and stayed.`, limitations: [returning.strongDefinition] },
    { id: 'p-raye', custom: true, question: 'RAYE was always there. Wasn’t she?', expected: 'My guess: RAYE has been in my listening from the start.', outcome: 'not_supported', num: `2021: ${(y21.share * 100).toFixed(2)}%`, stats: [[(y21.share * 100).toFixed(2) + '%', 'share in 2021'], [fmt(y21.minutes), 'minutes in 2021']], observed: `RAYE is my top artist now, but in 2021 she was ${(y21.share * 100).toFixed(2)}% of my minutes. She arrived late.`, limitations: ['Recorded plays only; shares use music-only minutes of the year.'] },
    { id: 'p-twins', custom: true, question: 'Which days would sound the same?', expected: 'My guess: the weekend days sound alike.', outcome: twin.a === 'SAT' && twin.b === 'SUN' ? 'supported' : 'not_supported', num: `${FULLD[twin.a].slice(0, 3)} + ${FULLD[twin.b].slice(0, 3)} ${Math.round(twin.r * 100)}%`, stats: [[Math.round(twin.r * 100) + '%', `${FULLD[twin.a]} and ${FULLD[twin.b]}`], [Math.round(corr(prof('MON'), prof('TUE')) * 100) + '%', 'Monday and Tuesday']], observed: `The closest pair of days is ${FULLD[twin.a]} and ${FULLD[twin.b]} (${Math.round(twin.r * 100)}% alike).`, limitations: ['Similarity = correlation of the 24 hourly values.'] }
  ];
  const H = [...PORTAL, ...reveal.hypotheses];
  // Setlist-Prinzip: jede Vermutung ist ein Songtitel auf einem handgeschriebenen Zettel am Bühnenboden. Zeile wählen: Stift kreist sie ein, dann fällt der Stempel (✓ / ~ / ✗) und die Zahl wird daneben notiert.
  let sel = $state(null), shown = $state(false), done = $state([]), timers = [];
  const pick = (i) => {
    timers.forEach(clearTimeout); timers = [];
    if (sel === i && shown) return;
    const quick = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    sel = i; shown = done.includes(i);
    if (!shown) timers.push(setTimeout(() => { shown = true; done = [...done, i]; }, quick ? 0 : 1100));
  };
  const cur = $derived(sel === null ? null : H[sel]);
  const OUT = { supported: 'Supported', not_supported: 'Not supported', mixed: 'Mixed' };
  const MARK = { supported: '✓', not_supported: '✗', mixed: '~' };
  const num = (h) => (h.num ? h.num : h.id === 'raye-top-three' ? `#1 = ${fmt(h.metrics.top[0][1])} min` : h.id === 'more-music-in-daylight' ? `${fmt(h.metrics.morningPerHour)} vs ${fmt(h.metrics.eveningPerHour)} min/h` : `${pct(h.metrics.prev.share, 1)} → ${pct(h.metrics.now.share, 1)}`);
  const ANG = { supported: 62, mixed: 0, not_supported: -62 };
  const isDone = (i) => done.includes(i);
  onDestroy(() => timers.forEach(clearTimeout));
  const topMax = Math.max(...reveal.hypotheses[0].metrics.top.map((t) => t[1]));
</script>

<section id="expectation" aria-label="World 08 · Expectation versus reality">
  <WorldEntrance kind="sleeves"
    eyebrow="WORLD EIGHT · THE REVEAL" numeral="08" title="Expectation" em="vs. reality."
    lead="Seven guesses written down before looking at the data."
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
          <details class="dsc howd"><summary>How to read this</summary><ol class="how">
            <li><span>Seven guesses I wrote down <b>before</b> looking at the data: the four from the tunnel and three more. Each one is a song title on my setlist.</span></li>
            <li><span><b>Tap a line</b>. The pen circles it, then the stamp comes down.</span></li>
            <li><span>The stamp says <b>✓ supported, ~ mixed or ✗ not supported</b>, the number is written next to it.</span></li>
          </ol></details>
        </div>

        <div class="xs" use:cinematicReveal={{ y: 40 }}>
          <div class="floor">
            <svg class="cab" viewBox="0 0 400 300" preserveAspectRatio="none" aria-hidden="true"><path d="M-10 250 C 90 210, 150 300, 260 260 S 380 200, 420 230" fill="none" stroke="#0b0a0c" stroke-width="9" stroke-linecap="round"/><path d="M-10 250 C 90 210, 150 300, 260 260 S 380 200, 420 230" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="2" transform="translate(0,-3)"/></svg>
            <i class="ped" aria-hidden="true"><b></b><b></b><s></s></i>
            <div class="sheet8" role="group" aria-label="Setlist with seven guesses">
              <i class="tape t1" aria-hidden="true"></i><i class="tape t2" aria-hidden="true"></i>
              <p class="sh-t">SETLIST <span>· what I guessed</span></p>
              {#each H as h, i}
                <button class="sg" class:on={sel === i} class:dn={isDone(i)} aria-pressed={sel === i} aria-label="Guess {i + 1}: {h.question}" onclick={() => pick(i)}>
                  <span class="no">{i + 1}.</span>
                  <span class="tt"><b>{h.question}</b>{#if isDone(i)}<em class="fig">{num(h)}</em>{/if}</span>
                  <svg class="circ" viewBox="0 0 400 90" preserveAspectRatio="none" aria-hidden="true">{#key sel === i}<path pathLength="1" d="M14 46 C 8 12, 130 4, 260 7 S 394 14, 392 46 S 300 86, 160 84 S 16 80, 14 48" />{/key}</svg>
                  <span class="st" class:in={isDone(i)} class:fresh={sel === i && shown} data-o={h.outcome} aria-hidden="true"><b>{MARK[h.outcome] ?? '?'}</b><small>{OUT[h.outcome] ?? h.outcome}</small></span>
                  {#if !isDone(i)}<span class="qq" aria-hidden="true">{sel === i ? '…' : '?'}</span>{/if}
                </button>
              {/each}
              <p class="sh-f">{#if done.length === H.length}{H.filter((h) => h.outcome === 'supported').length} supported · {H.filter((h) => h.outcome === 'mixed').length} mixed · {H.filter((h) => h.outcome === 'not_supported').length} not supported{:else}{done.length} of {H.length} checked{/if}</p>
            </div>
          </div>

          <div class="notes" aria-live="polite">
            {#if !cur}
              <p class="tag">LINER NOTES</p><p class="idle">Tap a line on the setlist. The pen circles it, the stamp falls, and the data answers.</p>
            {:else}
              {#key sel}
              <div class="rl" class:shown>
                <p class="tag">REALITY 0{sel + 1}</p>
                <h4>{cur.question}</h4>
                <p class="gs">{cur.expected}</p>
                <div class="gauge">
                  <svg viewBox="0 0 200 110" aria-hidden="true"><path d="M20 100 A80 80 0 0 1 180 100" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="14" stroke-linecap="round" /><path d="M20 100 A80 80 0 0 1 66 31" fill="none" stroke="#8b5bc9" stroke-width="14" stroke-linecap="round" /><path d="M72 28 A80 80 0 0 1 128 28" fill="none" stroke="#FFD0A8" stroke-width="14" /><path d="M134 31 A80 80 0 0 1 180 100" fill="none" stroke="#FF945A" stroke-width="14" stroke-linecap="round" /><g class="gn" style="transform: rotate({shown ? (ANG[cur.outcome] ?? 0) : -90}deg); transform-origin: 100px 100px"><line x1="100" y1="100" x2="100" y2="34" stroke="#fff" stroke-width="4" stroke-linecap="round" /></g><circle cx="100" cy="100" r="9" fill="#fff" /></svg>
                  <span class="oc oc-{cur.outcome}">{shown ? (OUT[cur.outcome] ?? cur.outcome) : 'Listening…'}</span>
                </div>
                <div class="res">
                  {#if cur.custom}
                    <span class="mv two">{#each cur.stats as [v, l]}<span><b>{v}</b>{l}</span>{/each}</span>
                  {:else if cur.id === 'raye-top-three'}
                    <span class="mv">{#each cur.metrics.top as [n, v]}<span class="bar"><i style="--w:{(v / topMax) * 100}%"></i><b>{n}</b><em>{fmt(v)}</em></span>{/each}</span>
                  {:else if cur.id === 'more-music-in-daylight'}
                    <span class="mv two"><span><b>{fmt(cur.metrics.morningPerHour)}</b>min / hour<br />07–16</span><span><b>{fmt(cur.metrics.eveningPerHour)}</b>min / hour<br />17–22</span></span>
                  {:else}
                    <span class="mv two"><span><b>{pct(cur.metrics.prev.share, 1)}</b>2025</span><span><b>{pct(cur.metrics.now.share, 1)}</b>2026</span></span>
                  {/if}
                  <p class="obs">{cur.observed}</p>
                  <details class="dsc noted"><summary>Caveat</summary>{#if cur.testability === 'partial'}<span class="tw-flag">Partially testable</span>{/if}<small class="lim">{cur.limitations[0]}</small></details>
                </div>
              </div>
              {/key}
            {/if}
          </div>
        </div>
        <p class="close" use:cinematicReveal>{reveal.closingQuestion}</p>
        <details class="dsc noted"><summary>Method &amp; notes</summary><p class="tw-note foot">{reveal.provenance.limitations[0]}</p></details>
      </div>
  </div>
</section>

<style>
  .xs { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr); gap: clamp(1.2rem, 2.4vw, 3.4rem); flex: 1; min-height: 0; align-items: stretch; }
  /* Bühnenboden mit Setlist (Referenz: handgeschriebene Setlists, mit Gaffa-Tape am Boden) */
  .floor { position: relative; align-self: stretch; min-height: 0; border-radius: 18px; overflow: hidden; display: grid; place-items: center; padding: clamp(.8rem, 1.6vw, 2rem); background: radial-gradient(70% 60% at 70% 20%, rgba(190,70,60,.35), transparent 70%), repeating-linear-gradient(98deg, rgba(255,255,255,.035) 0 2px, transparent 2px 9px), repeating-linear-gradient(0deg, #2b2019 0 7.5vh, #1d150f 7.5vh calc(7.5vh + 3px)), #251b14; box-shadow: inset 0 0 0 1px rgba(255,255,255,.12), inset 0 0 80px rgba(0,0,0,.65), 0 40px 70px -40px #000; }
  .cab { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
  .ped { position: absolute; left: -3%; bottom: 5%; width: 24%; aspect-ratio: 1.15; border-radius: 10px; background: #101012; transform: rotate(-8deg); box-shadow: 0 14px 24px #000; } .ped b { position: absolute; top: 14%; width: 30%; aspect-ratio: 1; border-radius: 10px 10px 4px 4px; background: linear-gradient(180deg, #f4f1e8, #c9c5b6); } .ped b:nth-child(1) { left: 12%; } .ped b:nth-child(2) { left: 52%; } .ped s { position: absolute; left: 14%; right: 14%; bottom: 14%; height: 6%; background: #1f6fb8; border-radius: 4px; }
  .sheet8 { position: relative; width: min(88%, 46rem); padding: clamp(1rem, 1.8vw, 2rem) clamp(1.2rem, 2.2vw, 2.6rem) clamp(.8rem, 1.2vw, 1.4rem); transform: rotate(-1.6deg); background: radial-gradient(circle at 20% 15%, rgba(255,255,255,.9), transparent 60%), #f4f0e6; color: #14121c; box-shadow: 0 30px 50px -18px #000, 0 6px 10px rgba(0,0,0,.5); border-radius: 2px; display: grid; gap: clamp(.15rem, .6vh, .7rem); } .sheet8::before { content: ''; position: absolute; left: 0; right: 0; top: 48%; height: 1px; background: rgba(0,0,0,.12); box-shadow: 0 1px 0 rgba(255,255,255,.7); }
  .tape { position: absolute; width: 22%; height: 2.6rem; background: linear-gradient(180deg, rgba(210,212,218,.92), rgba(160,163,172,.92)); box-shadow: 0 3px 6px rgba(0,0,0,.4); z-index: 3; opacity: .95; } .t1 { left: -5%; top: -1.2rem; transform: rotate(-32deg); } .t2 { right: -5%; bottom: 1rem; transform: rotate(-30deg); }
  .sh-t { margin: 0; font: 400 clamp(1.3rem, 2vw, 2.3rem)/1 var(--font-hand, 'Mansalva', cursive); letter-spacing: .04em; text-transform: uppercase; border-bottom: 2px solid #14121c; padding-bottom: .3rem; } .sh-t span { text-transform: none; font-size: .6em; color: #6a5f7a; letter-spacing: 0; }
  .sg { all: unset; cursor: pointer; position: relative; display: grid; grid-template-columns: auto 1fr; align-items: center; gap: .3rem clamp(.6rem, 1vw, 1.2rem); padding: clamp(.25rem, .5vh, .5rem) clamp(5.4rem, 8.4vw, 10rem) clamp(.25rem, .5vh, .5rem) clamp(.8rem, 1.2vw, 1.4rem); } .sg:focus-visible { outline: 2px dashed #F660B9; outline-offset: 2px; } .sg:hover .tt b { text-decoration: underline wavy rgba(246,96,185,.6); text-underline-offset: 5px; }
  .no { font: 400 clamp(1.1rem, min(1.6vw, 2.8vh), 2rem) var(--font-hand, 'Mansalva', cursive); color: #6a5f7a; } .tt { display: flex; align-items: baseline; flex-wrap: wrap; gap: 0 1rem; min-width: 0; } .tt b { font: 400 clamp(1.05rem, min(1.5vw, 2.6vh), 1.9rem)/1.05 var(--font-hand, 'Mansalva', cursive); letter-spacing: .01em; } .tt em.fig { color: #1f6fb8; transform: rotate(-1deg); } .gs { margin: 0 0 .3rem; font: 400 clamp(1.1rem, 1.5vw, 1.8rem)/1.2 var(--font-hand, 'Mansalva', cursive); color: #FFB98E; } .tt em { font: 400 clamp(.8rem, min(.95vw, 1.7vh), 1.1rem)/1.15 var(--font-hand, 'Mansalva', cursive); font-style: normal; color: #4f4a6e; display: block; white-space: nowrap; -webkit-line-clamp: 1; line-clamp: 1; -webkit-box-orient: vertical; overflow: hidden; }
  .circ { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; } .circ path { fill: none; stroke: #e0368f; stroke-width: 3.2; stroke-linecap: round; vector-effect: non-scaling-stroke; stroke-dasharray: 1; stroke-dashoffset: 1; opacity: 0; } .sg.on .circ path { opacity: .85; animation: pen 1s ease-out forwards; } @keyframes pen { to { stroke-dashoffset: 0; } }
  .st { position: absolute; right: clamp(.4rem, 1.2vw, 1.6rem); top: 50%; translate: 0 -50%; display: grid; justify-items: center; min-width: clamp(4rem, 5.4vw, 6.6rem); padding: 0 .4rem; border: 3px solid currentColor; border-radius: 6px; transform: rotate(-9deg) scale(2.6); opacity: 0; mix-blend-mode: multiply; color: #c4551a; } .st b { font: 800 clamp(1.3rem, min(2.1vw, 3.6vh), 2.6rem)/1 var(--font-family, 'Syne', sans-serif); } .st small { font: 800 clamp(.6rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; }
  .st[data-o='not_supported'] { color: #5b2fa8; } .st[data-o='mixed'] { color: #a8742a; } .st.in { opacity: .88; transform: rotate(-9deg); transition: transform .35s cubic-bezier(.2,1.6,.4,1), opacity .2s; } .st.fresh { animation: slam .45s cubic-bezier(.2,1.5,.4,1); } @keyframes slam { from { transform: rotate(-9deg) scale(2.6); opacity: 0; } }
  .nm { position: absolute; right: clamp(6rem, 8.6vw, 11rem); bottom: .1rem; font: 400 clamp(.9rem, 1.2vw, 1.5rem) var(--font-hand, 'Mansalva', cursive); color: #1f6fb8; opacity: 0; transform: rotate(-3deg); transition: opacity .6s .3s; white-space: nowrap; } .nm.in { opacity: 1; }
  .qq { position: absolute; right: clamp(1.6rem, 2.6vw, 3.2rem); top: 50%; transform: translateY(-50%); font: 400 clamp(1.6rem, 2.6vw, 3rem) var(--font-hand, 'Mansalva', cursive); color: #b9b2c8; }
  .sh-f { margin: .2rem 0 0; text-align: right; font: 400 clamp(.9rem, 1.1vw, 1.3rem) var(--font-hand, 'Mansalva', cursive); color: #6a5f7a; }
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
  @media (max-width: 1000px) { .xs { grid-template-columns: 1fr; } .floor { min-height: 26rem; } }
  @media (prefers-reduced-motion: reduce) { .rl, .st.fresh, .sg.on .circ path { animation: none; } .sg.on .circ path { stroke-dashoffset: 0; } .gn, .st { transition: none; } }
</style>
