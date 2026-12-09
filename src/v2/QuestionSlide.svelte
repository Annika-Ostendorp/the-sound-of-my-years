<script>
  // Eine Frage an die Daten. Ablauf beim Scrollen: Frage erscheint -> handschriftliche Vermutung (Erinnerung) -> Klack + Licht -> Messung.
  import { onMount } from 'svelte';
  import { acts } from './story.js';
  let { slide, index, total } = $props();
  let on = $state(false), host;
  const act = $derived(acts.find((a) => a.id === slide.act));
  onMount(() => {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { on = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { on = true; io.disconnect(); } }, { threshold: 0.45 }); io.observe(host); return () => io.disconnect();
  });
</script>

<div class="qs" class:on bind:this={host}>
  <p class="eyebrow">Akt {act.no} · {act.name} <span>{String(index + 1).padStart(2, '0')} / {total}</span></p>
  <h2>{slide.q}</h2>
  <div class="zettel" aria-label="Meine Erinnerung"><small>Meine Erinnerung</small><p>{slide.guess}</p></div>
  <p class="then">Und die Daten?</p>
  <i class="beam" aria-hidden="true"></i>
</div>

<style>
  .qs { position: relative; min-height: 100svh; display: grid; align-content: center; justify-items: start; gap: clamp(1.4rem, 3.5vh, 2.6rem); padding: clamp(5rem, 12vh, 9rem) clamp(1.6rem, 9vw, 9rem); background: #0b0a09; color: #f2eadb; overflow: hidden; }
  .eyebrow { font: 500 .68rem var(--font-body); letter-spacing: .26em; text-transform: uppercase; color: #8f8670; margin: 0; }
  .eyebrow span { margin-left: 1.2rem; color: #5d5646; }
  .qs h2 { font: 400 clamp(2.2rem, 6.2vw, 5.6rem)/1.04 var(--font-editorial) !important; font-size: clamp(2.2rem, 6.2vw, 5.6rem) !important; letter-spacing: -.01em; max-width: 16ch; margin: 0; opacity: 0; transform: translateY(18px); transition: opacity 1.4s, transform 1.4s cubic-bezier(.2,.7,.2,1); }
  .zettel { position: relative; background: #efe6d1; color: #2b2418; padding: 1.1rem 1.6rem 1.3rem; transform: rotate(-1.6deg) translateY(14px); box-shadow: 0 18px 40px rgba(0,0,0,.55); max-width: 22rem; opacity: 0; transition: opacity 1s 1.1s, transform 1.2s 1.1s; }
  .zettel small { display: block; font: 600 .58rem var(--font-body); letter-spacing: .22em; text-transform: uppercase; color: #8a7a5a; margin-bottom: .4rem; }
  .zettel p { margin: 0; font: 400 1.35rem/1.3 var(--font-hand); }
  .then { margin: 0; font: 400 1.1rem var(--font-editorial); font-style: italic; color: #b3a78f; opacity: 0; transition: opacity 1.2s 2.4s; }
  .beam { position: absolute; right: -10%; top: 50%; width: 55%; height: 140%; transform: translateY(-50%); background: radial-gradient(ellipse at right center, rgba(246,236,210,.14), transparent 65%); opacity: 0; transition: opacity 1.6s 2.6s; pointer-events: none; }
  .on h2 { opacity: 1; transform: none; } .on .zettel { opacity: 1; transform: rotate(-1.6deg); } .on .then, .on .beam { opacity: 1; }
  @media (prefers-reduced-motion: reduce) { h2, .zettel, .then, .beam { transition: none; } }
</style>
