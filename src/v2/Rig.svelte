<script>
  // Tonbandgerät als Zeitachse: Zählwerk (Jahr), zwei Spulen drehen mit dem Scrollen, Magazin = Sprungmenü.
  import { acts, slides, yearMin, yearMax } from './story.js';
  let { year = 2020, current = 0, progress = 0, onjump = () => {} } = $props();
  let open = $state(false);
  const shown = $derived(Math.floor(year));
  const frac = $derived((year - yearMin) / (yearMax - yearMin));
  const act = $derived(acts.find((a) => a.id === slides[current]?.act));
</script>

<footer class="rig" aria-label="Tonbandgerät · Zeitachse">
  <div class="reel l" style="--p:{progress}"><svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="#1a1713" stroke="#6b5a36"/><g stroke="#c9a45c" stroke-width="2"><path d="M30 8v14M30 38v14M8 30h14M38 30h14"/></g><circle cx="30" cy="30" r="5" fill="#c9a45c"/></svg></div>
  <div class="mid">
    <div class="ctr" aria-label="Jahr {shown}">{#each String(shown).split('') as d}<span>{d}</span>{/each}</div>
    <div class="track"><i style="width:{frac * 100}%"></i></div>
    <p>Akt {act?.no} · {act?.name}</p>
  </div>
  <div class="reel r" style="--p:{progress}"><svg viewBox="0 0 60 60"><circle cx="30" cy="30" r="27" fill="#1a1713" stroke="#6b5a36"/><g stroke="#c9a45c" stroke-width="2"><path d="M30 8v14M30 38v14M8 30h14M38 30h14"/></g><circle cx="30" cy="30" r="5" fill="#c9a45c"/></svg></div>
  <button class="mag" onclick={() => (open = !open)} aria-expanded={open}>Magazin</button>
  {#if open}
    <nav class="menu" aria-label="Dia-Magazin">
      {#each acts as a}
        <div><b>Akt {a.no} · {a.name}</b>
          {#each slides as s, i}{#if s.act === a.id}<button class:cur={i === current} onclick={() => { open = false; onjump(i); }}>{s.q}</button>{/if}{/each}
        </div>
      {/each}
    </nav>
  {/if}
</footer>

<style>
  .rig { position: fixed; left: 50%; bottom: 1rem; transform: translateX(-50%); z-index: 40; display: flex; align-items: center; gap: 1.1rem; padding: .55rem 1.2rem; border-radius: 999px; background: rgba(15,14,12,.82); backdrop-filter: blur(14px); border: 1px solid #2c261c; color: #f2eadb; box-shadow: 0 10px 40px rgba(0,0,0,.5); font-family: var(--font-body); }
  .reel { width: 2.3rem; height: 2.3rem; } .reel svg { width: 100%; height: 100%; transform: rotate(calc(var(--p) * 1800deg)); } .reel.r svg { transform: rotate(calc(var(--p) * -1500deg)); }
  .mid { text-align: center; min-width: 8.5rem; }
  .ctr { display: inline-flex; gap: 2px; } .ctr span { background: #060505; border: 1px solid #2c261c; padding: .05rem .38rem; font: 500 1.1rem 'DM Sans', monospace; color: #e0be7e; font-variant-numeric: tabular-nums; border-radius: 3px; }
  .track { height: 2px; background: #2c261c; margin: .4rem 0 .25rem; } .track i { display: block; height: 100%; background: #c9a45c; }
  .mid p { margin: 0; font-size: .58rem; letter-spacing: .2em; text-transform: uppercase; color: #8f8670; }
  .mag { background: none; border: 1px solid #3a2f1c; color: #b3a78f; padding: .45rem .9rem; border-radius: 999px; font: 500 .62rem var(--font-body); letter-spacing: .18em; text-transform: uppercase; cursor: pointer; }
  .mag:hover { color: #f2eadb; border-color: #c9a45c; }
  .menu { position: absolute; bottom: calc(100% + .8rem); left: 50%; transform: translateX(-50%); width: min(30rem, 92vw); max-height: 60vh; overflow: auto; background: #0f0e0c; border: 1px solid #2c261c; border-radius: 1rem; padding: 1rem 1.2rem; display: grid; gap: 1rem; }
  .menu b { display: block; font: 600 .6rem var(--font-body); letter-spacing: .22em; text-transform: uppercase; color: #c9a45c; margin-bottom: .3rem; }
  .menu button { display: block; width: 100%; text-align: left; background: none; border: 0; color: #b3a78f; font: 400 .95rem var(--font-editorial); padding: .25rem 0; cursor: pointer; } .menu button:hover, .menu button.cur { color: #f2eadb; }
  @media (max-width: 640px) { .reel { display: none; } }
</style>
