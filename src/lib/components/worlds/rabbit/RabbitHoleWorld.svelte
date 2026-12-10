<script>
  // WORLD 07 · The Listening Rabbit Hole (Sessions). Kapitel 1: Der Sturz (RabbitDive), Kapitel 2: alle Sessions 2026 als Punktfeld (SessionField).
  import WorldEntrance from '../../shared/WorldEntrance.svelte';
  import ChapterMark from '../../shared/ChapterMark.svelte';
  import RabbitDive from './RabbitDive.svelte';
  import SessionField from './SessionField.svelte';
  import BeatScreen from '../../shared/BeatScreen.svelte';
  import { cinematicReveal } from '../../../motion/cinematicReveal.js';
  import { sessions, fmt } from '../../shared/data.js';
</script>

<section id="rabbit-hole" style="--wa:#8F86FF" aria-label="World 07 · The listening rabbit hole">
  <WorldEntrance kind="spiral"
    eyebrow="WORLD SEVEN · SESSION PATHWAYS" numeral="07" title="The listening" em="rabbit hole."
    lead="One song leads to the next, and suddenly it is three hours later."
    chips={[{ id: 'rabbit-follow', n: '01', label: 'The fall' }, { id: 'rabbit-anatomy', n: '02', label: 'All sessions' }]}
    palette={{ a1: '#A29BF0', a2: '#D4CFFF', a3: '#6B5FD6', bg: '#0c0a1f' }} />

  <div class="tw-sec flat" style="--a1:#A29BF0;--a2:#D4CFFF;--a3:#6B5FD6;--bg:#0c0a1f">
    <div class="tw-glow" aria-hidden="true"></div>

    <!-- 01 RADIO -->
    <div id="rabbit-follow" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={1} total={2} title="The fall" center /></div>
        <h3 class="vch-h" use:cinematicReveal>One session, <em>song by song.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Six real sessions from my 2026. Pick one to explore.</p>
      </div>
      <div use:cinematicReveal={{ y: 40 }}><RabbitDive /></div>
    </div>

  </div>

  <BeatScreen shape="bands" ask="How long did my typical listening session last?" value={Math.round(sessions.medianMinutes)} suffix=" min" guess="About an hour." line="was my median session." em="What do all of them look like?" colors={['#A29BF0', '#6B5FD6', '#D4CFFF']} bpm={8} />

  <div class="tw-sec flat" style="overflow:clip;--a1:#A29BF0;--a2:#D4CFFF;--a3:#6B5FD6;--bg:#0c0a1f">
    <div class="tw-glow" aria-hidden="true"></div>

    <!-- 02 SENDEPULT -->
    <div id="rabbit-anatomy" class="vch">
      <div class="vch-head center">
        <div use:cinematicReveal><ChapterMark n={2} total={2} title="All sessions" center /></div>
        <h3 class="vch-h" use:cinematicReveal>Every session, <em>one dot.</em></h3>
        <p class="vch-sub" use:cinematicReveal>Every dot is one of my {fmt(sessions.sessionCount)} listening sessions in 2026. Scroll to sort them four ways.</p>
      </div>
      <SessionField />
    </div>
  </div>

  <BeatScreen shape="bands" ask="After a song ended, how often did the next one come from the same artist?" value={Math.round(sessions.stayRate * 100)} suffix=" %" guess="Every second song." line="of the time it was the same artist." em="Most of the time I moved on." colors={['#A29BF0', '#6B5FD6', '#D4CFFF']} bpm={7} />
  <BeatScreen shape="bands" kicker="Seven worlds explored" line="Four guesses at the start, three more along the way." em="Time to check them." next={{ to: 'expectation', label: 'Enter world 08' }} colors={['#A29BF0', '#6B5FD6', '#D4CFFF']} bpm={8} />
</section>
