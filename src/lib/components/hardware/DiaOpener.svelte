<script>
  // Kapitel-Eröffner im Stil eines Diaprojektors: die Frage an die Daten wird als Dia an die Wand geworfen („klack“, kurzes Aufblitzen),
  // daneben liegt der handschriftliche Zettel mit meiner Vermutung. Danach beginnt die Messung.
  import { onMount } from 'svelte';
  let { no = '', q = '', guess = '', line = '' } = $props();
  let on = $state(false), host;
  onMount(() => {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { on = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { on = true; io.disconnect(); } }, { threshold: 0.4 }); io.observe(host); return () => io.disconnect();
  });
</script>

<section class="dia" class:on bind:this={host} aria-label="Question to the data">
  <i class="beam" aria-hidden="true"></i>
  <div class="mount">
    <div class="pic">
      <p class="eye">{#if no}World {no} · {/if}A question to the data</p>
      <h2>{q}</h2>
      <i class="flash" aria-hidden="true"></i>
    </div>
    <span class="notch" aria-hidden="true"></span>
  </div>
  <div class="zet"><small>My memory</small><p>{guess}</p></div>
  {#if line}<p class="line">{line}</p>{/if}
</section>

<style>
  .dia { position: relative; display: grid; place-items: center; gap: 2rem; padding: clamp(5rem, 14vh, 9rem) clamp(1.2rem, 6vw, 6rem) clamp(4rem, 10vh, 7rem); background: #0b0a09; color: #f2eadb; overflow: hidden; min-height: 80svh; }
  .beam { position: absolute; left: 50%; top: -10%; width: 90%; height: 120%; transform: translateX(-50%); background: conic-gradient(from 180deg at 50% -6%, transparent 156deg, rgba(246,236,210,.07) 168deg, rgba(246,236,210,.11) 180deg, rgba(246,236,210,.07) 192deg, transparent 204deg); opacity: 0; transition: opacity 1.4s .2s; pointer-events: none; }
  .mount, .pic { box-sizing: border-box; }
  .mount { position: relative; width: min(64rem, 92%); aspect-ratio: 3 / 2; max-height: 60svh; padding: 2.2%; background: linear-gradient(145deg, #efe6d1, #d9cfb6); border-radius: 6px; box-shadow: 0 30px 80px rgba(0,0,0,.7), 0 0 0 1px rgba(255,255,255,.06); transform: translateY(16px) scale(.97); opacity: 0; transition: opacity .15s, transform 1s cubic-bezier(.2,.7,.2,1); justify-self: center; }
  .pic { position: relative; width: 100%; height: 100%; background: radial-gradient(ellipse at 50% 40%, #1b1813, #0b0a09 75%); display: grid; align-content: center; justify-items: center; text-align: center; padding: 6%; overflow: hidden; }
  .notch { position: absolute; right: 3%; top: 3%; width: 1.1rem; height: 1.1rem; border-radius: 50%; background: #0b0a09; opacity: .55; }
  .eye { margin: 0 0 1.2rem; font: 500 .66rem var(--font-body, sans-serif); letter-spacing: .26em; text-transform: uppercase; color: #8f8670; }
  .dia h2 { margin: 0; font: 400 clamp(2rem, 5vw, 4.4rem)/1.06 var(--font-editorial, Georgia, serif) !important; font-size: clamp(2rem, 5vw, 4.4rem) !important; max-width: 20ch; letter-spacing: -.01em; }
  .flash { position: absolute; inset: 0; background: #f6ecd2; opacity: 0; pointer-events: none; }
  .zet { position: relative; justify-self: center; background: #efe6d1; color: #2b2418; padding: 1rem 1.5rem 1.1rem; max-width: 20rem; transform: rotate(-1.6deg) translateY(10px); box-shadow: 0 16px 36px rgba(0,0,0,.55); opacity: 0; transition: opacity 1s 1.2s, transform 1.2s 1.2s; margin-top: -2.2rem; margin-left: min(34rem, 40vw); }
  .zet small { display: block; font: 600 .56rem var(--font-body, sans-serif); letter-spacing: .22em; text-transform: uppercase; color: #8a7a5a; margin-bottom: .3rem; }
  .zet p { margin: 0; font: 400 1.3rem/1.3 var(--font-hand, 'Mansalva', cursive); }
  .line { margin: 1.4rem 0 0; font: italic 400 clamp(1.1rem, 2vw, 1.6rem)/1.3 var(--font-editorial, Georgia, serif); color: #b3a78f; text-align: center; max-width: 34ch; opacity: 0; transition: opacity 1.2s 2.4s; }
  .on .beam { opacity: 1; } .on .mount { opacity: 1; transform: none; } .on .flash { animation: klack .7s .05s ease-out; } .on .zet { opacity: 1; transform: rotate(-1.6deg); } .on .line { opacity: 1; }
  @keyframes klack { 0% { opacity: .95; } 18% { opacity: .1; } 28% { opacity: .55; } 100% { opacity: 0; } }
  @media (max-width: 760px) { .zet { margin-left: 0; margin-top: 0; } }
  @media (prefers-reduced-motion: reduce) { .mount, .zet, .beam, .line { transition: none; } .on .flash { animation: none; } }
</style>
