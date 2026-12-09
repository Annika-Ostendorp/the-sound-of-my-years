<script>
  import TradingCard from './TradingCard.svelte';
  import { gravity, nameOf, imgOf, fmt } from '../worlds/data.js';
  const top = gravity.artists.slice(0, 5);
  const near = (id) => gravity.neighbours.all?.[id]?.near?.[0];
</script>
<section class="demo">
  <p class="e">Sammelkarten-Probe · aus gravity.json</p>
  <div class="row">
    {#each top as a}
      {@const n = near(a.id)}
      <TradingCard rank={a.rank} name={a.name} img={imgOf(a.id)} stats={[{ k: 'Minuten', v: fmt(a.minutes) }, { k: 'Plays', v: fmt(a.plays) }]}
        back={[{ k: 'Minuten gehört', v: fmt(a.minutes) }, { k: 'Plays', v: fmt(a.plays) }, ...(n ? [{ k: 'Läuft oft mit', v: nameOf(n[0]) }, { k: 'gemeinsame Sessions', v: String(n[1]) }] : [])]}
        note="Hier steht dein Satz." />
    {/each}
  </div>
</section>
<style>
  .demo { background: #0b0a09; min-height: 100vh; padding: 4rem; display: grid; align-content: center; gap: 2rem; }
  .e { margin: 0; color: #8f8670; font: 600 .66rem sans-serif; letter-spacing: .26em; text-transform: uppercase; }
  .row { display: flex; gap: 2rem; flex-wrap: wrap; }
</style>
