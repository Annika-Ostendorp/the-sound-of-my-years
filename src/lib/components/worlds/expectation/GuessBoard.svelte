<script>
  // WORLD 08 · Eine Vermutung pro Bildschirm, bewusst ruhig: große Frage, meine Vermutung, ein paar Balken. Vor der Prüfung sind die Balken nur Umrisse;
  // meine Vermutung ist die gestrichelt umrandete Zeile. "Check the data" füllt die Balken, dann folgt das Urteil.
  import { H, VIZ } from './expectationData.js';

  let cur = $state(0), seen = $state([]);
  const shown = $derived(seen.includes(cur));
  const h = $derived(H[cur]);
  const v = $derived(VIZ[h.id]);
  const OUT = { supported: 'Supported', not_supported: 'Not supported', mixed: 'Mixed' };
  const MARK = { supported: '✓', not_supported: '✗', mixed: '~' };
  const check = () => { if (!seen.includes(cur)) seen = [...seen, cur]; };
  const go = (i) => { if (i >= 0 && i < H.length) cur = i; };
  const head = (x, vz) => { if (vz.head) return vz.head; const r = vz.rows.find((q) => q.hit); return `${r.label} leads: ${r.text}`; };
  const guessText = (x) => x.expected.replace(/^My guess: /, '');
  const key = (e) => { if (e.key === 'ArrowRight') go(cur + 1); else if (e.key === 'ArrowLeft') go(cur - 1); };
</script>

<svelte:window onkeydown={key} />

<div class="gb">
  <div class="pips" role="group" aria-label="Guess {cur + 1} of {H.length}">
    {#each H as x, i}
      <button type="button" class="pip" class:on={i === cur} data-o={seen.includes(i) ? x.outcome : ''} onclick={() => go(i)} aria-label="Guess {i + 1}{seen.includes(i) ? ': ' + OUT[x.outcome] : ''}">{seen.includes(i) ? MARK[x.outcome] : i + 1}</button>
    {/each}
  </div>

  {#key cur}
    <div class="stage" data-o={shown ? h.outcome : ''}>
      <div class="left">
        <h4 class="q">{h.question}</h4>
        <p class="g"><i class="sw" aria-hidden="true"></i>{guessText(h)}</p>
        <div class="act">
          {#if !shown}
            <button class="btn" onclick={check}>Check the data</button>
          {:else if cur < H.length - 1}
            <button class="btn" onclick={() => go(cur + 1)}>Next guess <i>→</i></button>
          {/if}
        </div>
      </div>

      <div class="panel" aria-live="polite">
        <ul class="rows">
          {#each v.rows as r, i}
            <li class:gu={r.guess} class:hit={shown && r.hit} class:dm={shown && !r.hit} style="--i:{i};--w:{shown ? Math.max(r.w, 0.014) : 0}">
              <span class="lb">{r.label}</span>
              <span class="tr"><i class="fl"></i></span>
              <b class="vl">{shown ? r.text : '?'}</b>
            </li>
          {/each}
        </ul>
        {#if shown}
          <div class="vd">
            <span class="st" aria-hidden="true">{MARK[h.outcome] ?? '?'}</span>
            <div><b class="vw">{OUT[h.outcome] ?? h.outcome}</b><p class="ob">{head(h, v)}</p></div>
          </div>
        {/if}
      </div>
    </div>
  {/key}
</div>

<style>
  .gb { --wc: #FF7AC6; --wc2: #FFD6EC; --ok: #7FE3B0; --no: #FF7A5C; --mx: #FFE08A; display: grid; gap: clamp(1.2rem, 4svh, 2.4rem); max-width: 76rem; margin: 0 auto; padding: clamp(.4rem, 2svh, 1.4rem) 0 0; font-family: var(--font-body, 'DM Sans', sans-serif); color: #fff3fa; }
  .pips { display: flex; justify-content: center; gap: clamp(.6rem, 1.4vw, 1rem); }
  .pip { all: unset; cursor: pointer; width: 2.8rem; height: 2.8rem; display: grid; place-items: center; border-radius: 50%; border: 2px solid color-mix(in oklab, var(--wc) 50%, transparent); font: 700 1.1rem var(--font-body, 'DM Sans', sans-serif); color: var(--wc2); transition: background .35s, border-color .35s, transform .35s, color .35s; }
  .pip.on { transform: scale(1.15); border-color: var(--wc); color: #fff; box-shadow: 0 0 0 5px color-mix(in oklab, var(--wc) 24%, transparent); }
  .pip[data-o='supported'] { background: var(--ok); border-color: var(--ok); color: #0b2316; }
  .pip[data-o='not_supported'] { background: var(--no); border-color: var(--no); color: #2c0e06; }
  .pip[data-o='mixed'] { background: var(--mx); border-color: var(--mx); color: #2c2206; }
  .pip:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }

  .stage { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); gap: clamp(1.6rem, 4.5vw, 5rem); align-items: center; animation: in .6s cubic-bezier(.16, 1, .3, 1) both; }
  @keyframes in { from { opacity: 0; transform: translateY(1.2rem); } }
  .left { display: flex; flex-direction: column; gap: clamp(1rem, 2.6svh, 1.8rem); }
  .q { margin: 0; font: 650 clamp(2.2rem, 3.6vw + 1svh, 4.4rem)/1.03 var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #fff; }
  .g { margin: 0; display: flex; align-items: flex-start; gap: .9rem; font: 500 clamp(1.3rem, 1.2vw + 1.2svh, 2rem)/1.28 var(--font-body, 'DM Sans', sans-serif); color: var(--wc2); }
  .sw { flex: none; width: 1.6rem; height: 1.6rem; margin-top: .25em; border-radius: 6px; border: 2px dashed var(--wc); }
  .btn { all: unset; cursor: pointer; align-self: flex-start; padding: .9rem 2rem; border-radius: 999px; background: var(--wc); color: #2a0a1c; font: 800 clamp(1.1rem, .6vw + 1.2svh, 1.4rem) var(--font-family, 'Syne', sans-serif); transition: transform .25s, box-shadow .25s; }
  .btn:hover { transform: translateY(-2px); box-shadow: 0 .7rem 1.8rem -.4rem color-mix(in oklab, var(--wc) 70%, transparent); } .btn:focus-visible { outline: 2px solid #fff; outline-offset: 3px; } .btn i { font-style: normal; margin-left: .3rem; }

  .panel { display: flex; flex-direction: column; gap: clamp(1rem, 3svh, 1.8rem); padding: clamp(1.3rem, 2.8vw, 2.4rem); border-radius: 26px; background: color-mix(in oklab, var(--wc) 8%, #1a0d1c); box-shadow: inset 0 0 0 1px color-mix(in oklab, var(--wc) 28%, transparent); }
  .rows { list-style: none; margin: 0; padding: 0; display: grid; gap: clamp(.8rem, 2.4svh, 1.4rem); }
  .rows li { display: grid; grid-template-columns: clamp(6.5rem, 10vw, 9.5rem) minmax(0, 1fr) clamp(4.2rem, 6vw, 5.6rem); align-items: center; gap: 1rem; }
  .lb { font: 600 clamp(1.1rem, .6vw + 1.2svh, 1.5rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; }
  .vl { text-align: right; font: 700 clamp(1.15rem, .6vw + 1.3svh, 1.6rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; font-variant-numeric: tabular-nums; }
  .tr { position: relative; height: clamp(2rem, 5svh, 2.8rem); border-radius: 10px; background: rgba(255, 255, 255, .06); }
  li.gu .tr { outline: 2px dashed var(--wc); outline-offset: 4px; }
  .fl { position: absolute; left: 0; top: 0; bottom: 0; width: calc(var(--w) * 100%); border-radius: 10px; background: color-mix(in oklab, var(--wc) 55%, #3a1530); transition: width 1.1s cubic-bezier(.16, 1, .3, 1) calc(var(--i) * .1s); }
  li.hit .fl { background: var(--wc); box-shadow: 0 0 1.6rem color-mix(in oklab, var(--wc) 60%, transparent); }
  li.dm .fl { opacity: .7; }
  .vd { display: flex; align-items: center; gap: 1.2rem; padding-top: clamp(1rem, 2.6svh, 1.6rem); border-top: 1px solid rgba(255, 255, 255, .16); animation: in .6s .5s cubic-bezier(.16, 1, .3, 1) both; }
  .st { flex: none; width: clamp(3.6rem, 5vw, 4.8rem); aspect-ratio: 1; display: grid; place-items: center; border-radius: 50%; font: 800 clamp(1.9rem, 2.6vw, 2.6rem) var(--font-family, 'Syne', sans-serif); color: #1a0a14; background: var(--mx); animation: stamp .55s .55s cubic-bezier(.3, 1.6, .5, 1) both; }
  @keyframes stamp { from { transform: scale(2.4) rotate(-18deg); opacity: 0; } }
  [data-o='supported'] .st { background: var(--ok); } [data-o='not_supported'] .st { background: var(--no); } [data-o='mixed'] .st { background: var(--mx); }
  .vw { font: 700 clamp(1.1rem, .8vw + 1svh, 1.4rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #fff; }
  .ob { margin: .3rem 0 0; font: 700 clamp(1.5rem, 1.5vw + 1.4svh, 2.3rem)/1.15 var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; color: var(--wc2); }
  @media (max-width: 900px) { .stage { grid-template-columns: 1fr; } }
  @media (prefers-reduced-motion: reduce) { .stage, .vd, .st { animation: none; } .fl { transition: none; } }
</style>
