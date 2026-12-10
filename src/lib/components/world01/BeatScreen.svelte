<script>
  // Wrapped-Tempo: ein Screen = ein Gedanke. Aura im Hintergrund, eine Zahl zählt hoch, ein Satz, viel Weißraum.
  // Anders als Wrapped: darunter steht optional "Meine Vermutung" in Handschrift, damit Erinnerung und Messung nebeneinander stehen.
  import { onMount } from 'svelte';
  import Aura from '../hardware/Aura.svelte';
  import ChapterMark from './ChapterMark.svelte';
  let { ask = '', value = null, decimals = 0, suffix = '', prefix = '', kicker = '', line = '', em = '', guess = '', next = null, colors = ['#FFB98E', '#F660B9', '#C39BFF'], bpm = 8, shape = 'rings', id = '', chapter = null } = $props();
  let host, shown = $state(0), on = $state(false), seen = $state(false);
  const DELAY = 900; // erst Frage und Vermutung lesen, dann kommt der Fakt
  const fmt = (v) => prefix + v.toLocaleString('en-US', { minimumFractionDigits: decimals, maximumFractionDigits: decimals }) + suffix;
  const count = () => { const t0 = performance.now(), D = 1900; const step = (now) => { const k = Math.min(1, (now - t0) / D); shown = value * (1 - Math.pow(1 - k, 4)); if (k < 1) requestAnimationFrame(step); else shown = value; }; requestAnimationFrame(step); };
  onMount(() => {
    // Beide Beobachter bleiben aktiv: beim Hochscrollen blendet der Screen wieder aus und spielt beim nächsten Eintritt erneut ein.
    const io0 = new IntersectionObserver(([e]) => { if (e.intersectionRatio >= .3) seen = true; else if (!e.isIntersecting) seen = false; }, { threshold: [0, .3] }); io0.observe(host);
    if (value == null) return () => io0.disconnect();
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (still) { shown = value; on = true; return () => io0.disconnect(); }
    let tm;
    const io = new IntersectionObserver(([e]) => {
      if (e.intersectionRatio >= .35 && !on) {
        clearTimeout(tm);
        if (ask && guess) tm = setTimeout(() => { on = true; count(); }, DELAY); else { on = true; count(); }
      } else if (!e.isIntersecting) { clearTimeout(tm); on = false; shown = 0; }
    }, { threshold: [0, .35] });
    io.observe(host); return () => { io.disconnect(); io0.disconnect(); clearTimeout(tm); };
  });
</script>

<section class="beat" class:end={!!next} class:seq={!!(ask && guess)} class:rev={on} class:seen bind:this={host} {id} aria-label={ask || kicker || line}>
  <Aura bg="#0d0818" pulse={.34} {bpm} {colors} {shape} />
  <div class="in">
    {#if ask && guess}
      <p class="ask" >{ask}</p>
      <p class="guess" class:struck={on} ><small>What I would have said</small><span>“{guess}”</span></p>
      {#if value != null}<p class="num fact" aria-label={fmt(value)}><span aria-hidden="true">{fmt(on ? shown : 0)}</span></p>{/if}
      <p class="line fact">{line}{#if em} <em>{em}</em>{/if}</p>
    {:else}
      {#if chapter}<div class="chap"><ChapterMark n={chapter.n} title={chapter.title} center /></div>{/if}
      {#if kicker}<p class="kick" >{kicker}</p>{/if}
      {#if guess}<p class="guess struck" ><small>What I would have said</small><span>“{guess}”</span></p>{/if}
      {#if value != null}<p class="num" aria-label={fmt(value)} ><span aria-hidden="true">{fmt(on ? shown : 0)}</span></p>{/if}
      <p class="line" class:wide={!!chapter}>{line}{#if em} <em>{em}</em>{/if}</p>
    {/if}
    {#if next}<a class="next" href={`#${next.to}`} >{next.label} <i>→</i></a>{/if}
  </div>
</section>

<style>
  .beat { position: relative; min-height: 72vh; min-height: 72svh; display: grid; place-items: center; overflow: hidden; isolation: isolate; text-align: center; padding: clamp(4rem, 12vh, 8rem) 1.4rem; background: #0d0818; color: #f8eee8; }
  .beat.end { min-height: 100vh; min-height: 100svh; }
  .beat::before, .beat::after { content: ''; position: absolute; left: 0; right: 0; height: 22vh; z-index: 1; pointer-events: none; }
  .beat::before { top: 0; background: linear-gradient(#100B1E, transparent); } .beat::after { bottom: 0; background: linear-gradient(transparent, #100B1E); }
  .in { position: relative; z-index: 2; display: grid; gap: clamp(1rem, 3vh, 2rem); justify-items: center; max-width: 60rem; }
  .kick { margin: 0; font: 600 .85rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .28em; text-transform: uppercase; color: color-mix(in oklab, var(--wa, #FFB98E) 55%, white); }
  .num { margin: 0; font: 700 clamp(4.2rem, 15vw, 13rem)/.9 var(--font-family, 'Syne', sans-serif); letter-spacing: -.06em; font-variant-numeric: tabular-nums; background: linear-gradient(180deg, #FFF3EE 30%, var(--wa, #FFB98E) 100%); -webkit-background-clip: text; background-clip: text; color: transparent; }
  .line { margin: 0; font: 650 clamp(2rem, min(3.5vw, 6.2vh), 3.9rem)/1.06 var(--font-family, 'Syne', sans-serif); letter-spacing: -.045em; color: #FFF3EE; max-width: min(92vw, 27em); text-wrap: balance; text-shadow: 0 4px 30px rgba(0,0,0,.5); }
  .line em { display: block; font: inherit; letter-spacing: inherit; color: var(--wa, #FFB98E); }
  .line.wide { max-width: min(92vw, 27em); }
  .guess { margin: 0; display: grid; gap: .3rem; justify-items: center; } .guess small { font: 600 .85rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .26em; text-transform: uppercase; color: #CDB5D2; }
    .guess span { font: italic 400 clamp(1.7rem, 3vw, 2.8rem)/1.2 var(--font-editorial, 'Instrument Serif', serif); color: color-mix(in oklab, var(--wa, #FFB98E) 40%, white); text-decoration: line-through; text-decoration-color: transparent; text-decoration-thickness: 2px; transition: text-decoration-color .8s .4s; } .guess.struck span { text-decoration-color: color-mix(in oklab, var(--wa, #FFB98E) 85%, transparent); }
  .ask { margin: 0; font: 650 clamp(2.2rem, min(4.2vw, 7vh), 4.2rem)/1.04 var(--font-family, 'Syne', sans-serif); letter-spacing: -.05em; color: #FFF3EE; max-width: 24ch; }
  .seq .guess { margin-top: .4rem; } .seq .guess span { font-size: clamp(1.7rem, 3vw, 2.8rem); }
  .seq .fact { opacity: 0; transform: translateY(24px); filter: blur(10px); transition: opacity .9s, transform .9s, filter .9s; } .seq.rev .fact { opacity: 1; transform: none; filter: none; } .seq.rev .line.fact { transition-delay: .5s; }
  .seq:not(.rev) .num { pointer-events: none; }
  .next { display: inline-flex; gap: .8rem; align-items: center; margin-top: 1rem; padding: .75rem 1.4rem; border-radius: 99px; border: 1.5px solid color-mix(in oklab, var(--wa, #FFB98E) 60%, transparent); color: color-mix(in oklab, var(--wa, #FFB98E) 35%, white); text-decoration: none; font: 700 .85rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; text-transform: uppercase; transition: background .25s, transform .25s; }
  .next:hover { background: rgba(255,185,142,.18); transform: translateY(-2px); }
  /* Inhalte erscheinen von selbst, sobald die Seite im Bild ist (kein weiteres Scrollen nötig) */
  .ask, .seq .guess, .chap, .kick, .line:not(.fact), .num:not(.fact), .guess.struck, .next { opacity: 0; transform: translateY(22px); filter: blur(8px); transition: opacity .9s ease, transform 1s cubic-bezier(.16,1,.3,1), filter .9s ease; }
  .seen .ask, .seen .guess, .seen .chap, .seen .kick, .seen .line, .seen .num, .seen .next { opacity: 1; transform: none; filter: none; }
  .seen .ask { transition-delay: .1s; } .seen .guess { transition-delay: .5s; } .seen .kick { transition-delay: .1s; } .seen .line:not(.fact) { transition-delay: .35s; } .seen .next { transition-delay: .8s; }
  .seq .fact { opacity: 0; } .seq.rev .fact { opacity: 1; }
  @media (prefers-reduced-motion: reduce) { .ask, .guess, .chap, .kick, .line, .num, .next { opacity: 1 !important; transform: none !important; filter: none !important; transition: none !important; } }
</style>
