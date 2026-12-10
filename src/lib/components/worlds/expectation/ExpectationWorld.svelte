<script>
  // WORLD 08 · Expectation vs. Reality (Szene 08): sieben vorab formulierte Vermutungen, je eine pro Bildschirm (GuessBoard), danach das Ergebnis.
  // Weltfarbe: Magenta-Rosa (#FF7AC6). Texte, die schon in den Welten davor stehen, werden hier nicht wiederholt.
  import WorldEntrance from '../../shared/WorldEntrance.svelte';
  import ChapterMark from '../../shared/ChapterMark.svelte';
  import GuessBoard from './GuessBoard.svelte';
  import { cinematicReveal } from '../../../motion/cinematicReveal.js';

</script>

<section id="expectation" style="--wa:#FF7AC6" aria-label="World 08 · Expectation versus reality">
  <WorldEntrance kind="scale"
    eyebrow="WORLD EIGHT · THE REVEAL" numeral="08" title="Expectation" em="vs. reality."
    lead="Seven guesses written down before looking at the data."
    chips={[{ id: 'expectation-cards', n: '01', label: 'Guess, then look' }]}
    palette={{ a1: '#FF7AC6', a2: '#FFD6EC', a3: '#B8327F', bg: '#16091a' }} />

  <div class="tw-sec flat" style="--a1:#FF7AC6;--a2:#FFD6EC;--a3:#B8327F;--bg:#16091a">
    <div class="tw-glow" aria-hidden="true"></div>
    <div id="expectation-cards" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={1} total={1} title="Guess, then look" center /></div>
        <h3 class="vch-h" use:cinematicReveal>What I expected. <em>What the data says.</em></h3>
        <p class="vch-sub" use:cinematicReveal>One guess per screen. Press check, then the bars fill in.</p>
      </div>
      <div use:cinematicReveal={{ y: 40 }}><GuessBoard /></div>
    </div>
  </div>

</section>
