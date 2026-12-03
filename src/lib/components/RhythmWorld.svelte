<script>
  // WORLD 02 · Section 1: Portal-Übergang -> Einführung -> Waveform-Uhr -> Daten vs. Erinnerung.
  // Der Fingerprint-Abschnitt entfällt (er zeigte dieselben 24 Stunden in anderer Form);
  // Wochentagsunterschiede bleiben über die Tag-Auswahl der Uhr sichtbar.
  import StudioFrame from './world01/StudioFrame.svelte';
  import WorldEntrance from './worlds/WorldEntrance.svelte';
  import LeitmotifBand from './fatfish/LeitmotifBand.svelte';
  import WaveformClock from './world01/WaveformClock.svelte';
  import MemoryCheck from './world01/MemoryCheck.svelte';
  import SeasonsAmp from './world01/SeasonsAmp.svelte';
  import SkipsMeter from './world01/SkipsMeter.svelte';
</script>

<section id="rhythm" class="rhythm-world-root" aria-label="World two: a day measured in music">
  <WorldEntrance kind="rings"
    eyebrow="WORLD TWO · LISTENING PATTERNS" numeral="02" title="A day measured" em="in music."
    lead="An ordinary clock tells the time. Mine tells me when I listened."
    chips={[{ id: 'chapter-1', n: '01', label: 'The listening clock' }, { id: 'chapter-2', n: '02', label: 'My guess vs. the data' }, { id: 'rhythm-seasons', n: '03', label: 'Seasons of listening' }, { id: 'rhythm-skips', n: '04', label: 'The skip meter' }]}
    palette={{ a1: '#FFB98E', a2: '#F660B9', a3: '#C39BFF' }} />
  <LeitmotifBand />
  <StudioFrame>
    <WaveformClock />
    <MemoryCheck />
  </StudioFrame>
  <SeasonsAmp />
  <SkipsMeter />
</section>

<style>
  .rhythm-world-root { position: relative; isolation: isolate; color: #f5e9f7; background: #100B1E; }
</style>
