<script>
  // WORLD 02 · Section 1: Portal-Übergang -> Einführung -> Waveform-Uhr -> Daten vs. Erinnerung.
  // Der Fingerprint-Abschnitt entfällt (er zeigte dieselben 24 Stunden in anderer Form);
  // Wochentagsunterschiede bleiben über die Tag-Auswahl der Uhr sichtbar.
  import WorldEntrance from './worlds/WorldEntrance.svelte';
  import WaveformClock from './world01/WaveformClock.svelte';
  import MemoryCheck from './world01/MemoryCheck.svelte';
  import SeasonsAmp from './world01/SeasonsAmp.svelte';
  import SkipsMeter from './world01/SkipsMeter.svelte';
  import BeatScreen from './world01/BeatScreen.svelte';
</script>

<section id="rhythm" class="rhythm-world-root" style="--wa:#FFB98E" aria-label="World two: a day measured in music">
  <WorldEntrance kind="clock"
    eyebrow="WORLD TWO · LISTENING PATTERNS" numeral="02" title="A day measured" em="in music."
    lead="An ordinary clock tells the time. Mine tells me when I listened."
    chips={[{ id: 'chapter-1', n: '01', label: 'My guess vs. the data' }, { id: 'chapter-2', n: '02', label: 'The listening clock' }, { id: 'rhythm-seasons', n: '03', label: 'Seasons of listening' }, { id: 'rhythm-skips', n: '04', label: 'The skip meter' }]}
    palette={{ a1: '#FFB98E', a2: '#F660B9', a3: '#C39BFF' }} />
  <BeatScreen kicker="Since 2018" value={262817} line="plays on Spotify." em="I never counted. Until now." />
  <BeatScreen id="chapter-1" chapter={{ n: 1, title: 'My guess vs. the data' }} line="When do I think I listen the most?" em="Morning, afternoon, evening or night." />
  <MemoryCheck />
  <WaveformClock />
  <SeasonsAmp />
  <BeatScreen ask="How many of my plays ended within 30 seconds?" value={58} suffix=" %" line="of my plays end" em="within 30 seconds." guess="Hardly any. I let songs play to the end." colors={['#F660B9', '#FF945A', '#C39BFF']} bpm={11} />
  <SkipsMeter />
  <BeatScreen kicker="That was the when." line="Now comes the who." em="Whose music fills those hours?" colors={['#C39BFF', '#F660B9', '#FF945A']} next={{ to: 'gravity', label: 'Enter world 03' }} />
</section>

<style>
  .rhythm-world-root { position: relative; isolation: isolate; color: #f5e9f7; background: #100B1E; }
</style>
