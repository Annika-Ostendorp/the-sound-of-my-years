<script>
  import Aura from './Aura.svelte';
  import TradingCard from './TradingCard.svelte';
  let flipped = $state(false);
</script>
<section class="demo">
  <Aura pulse={.8} bpm={44} />
  <p class="eye">Demo · Metall-Sammelkarte + Aura</p>
  <TradingCard width="min(23rem, 78vw)" label="RAYE" serial="Nr. 1 / 5 · 2026" bind:flipped>
    {#snippet front()}
      <span class="top"><b>#1</b><small>Top-Artist</small></span>
      <span class="disc"><b>R</b></span>
      <span class="name">RAYE</span>
      <span class="stats"><span><small>Top-Fan</small><b>0,01 %</b></span><span><small>Fan-Nr.</small><b>8.568</b></span><span><small>Minuten</small><b>7.805</b></span></span>
    {/snippet}
    {#snippet back()}
      <small class="k">Meine Erinnerung</small><p class="hand">„Sie ist doch immer dabei.“</p>
      <small class="k">Gemessen</small><p class="num">909 <i>/ 1000</i></p><p class="sm">Listening Power · 213 Tage gehört · erster Stream 1. Jan.</p>
    {/snippet}
  </TradingCard>
  <p class="hint">Bewegen und klicken</p>
</section>
<style>
  .demo { position: relative; min-height: 100vh; display: grid; place-content: center; justify-items: center; gap: 1.6rem; background: #0b0716; color: #f2eadb; font-family: var(--font-body, sans-serif); overflow: hidden; }
  .demo > :global(:not(.aura)) { position: relative; z-index: 1; }
  .eye, .hint { margin: 0; font-size: .62rem; letter-spacing: .26em; text-transform: uppercase; color: #8f8670; }
  .top { display: flex; justify-content: space-between; align-items: baseline; } .top b { font: 650 1.5rem var(--font-family, 'Syne', sans-serif); color: #ffb98e; } .top small, .k, .stats small { font-size: .55rem; letter-spacing: .2em; text-transform: uppercase; color: #8f8670; }
  .disc { display: grid; place-items: center; width: 62%; aspect-ratio: 1; margin: 6% auto 0; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #ffe6f4, #f660b9 48%, #5a1f6e); box-shadow: 0 0 0 .3rem rgba(15,14,12,.8), 0 0 0 .38rem #c39bff; } .disc b { font: 650 5rem var(--font-family, 'Syne', sans-serif); color: #2a0f3a; }
  .name { display: block; margin-top: 7%; font: 650 2.6rem/1 var(--font-family, 'Syne', sans-serif); color: #f2eadb; }
  .stats { position: absolute; left: 8%; right: 8%; bottom: 9%; display: grid; grid-template-columns: repeat(3, 1fr); gap: .4rem; border-top: 1px solid #3a2f1c; padding-top: .7rem; } .stats span { display: grid; gap: .15rem; } .stats b { font: 600 1.05rem var(--font-body, sans-serif); color: #ffb98e; }
  .hand { margin: .4rem 0 1.4rem; font: 500 1.5rem/1.25 var(--font-body, 'DM Sans', sans-serif); color: #e8dcc0; } .num { margin: .2rem 0; font: 650 4rem var(--font-family, 'Syne', sans-serif); color: #ffb98e; } .num i { font-size: 1.1rem; color: #8f8670; } .sm { margin: 0; color: #b3a78f; font-size: .8rem; line-height: 1.5; }
</style>
