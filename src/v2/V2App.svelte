<script>
  // Fassung 2 · „The Sound of My Years“ · Tonband + Diaprojektor. Läuft parallel zu v1 (?v=2).
  import { onMount } from 'svelte';
  import Prologue from './Prologue.svelte';
  import QuestionSlide from './QuestionSlide.svelte';
  import Rig from './Rig.svelte';
  import { slides, yearMin } from './story.js';
  import RhythmWorld from '../lib/components/RhythmWorld.svelte';
  import GravityWorld from '../lib/components/worlds/GravityWorld.svelte';
  import ErasWorld from '../lib/components/worlds/ErasWorld.svelte';
  import ReturningWorld from '../lib/components/worlds/ReturningWorld.svelte';
  import RayeWorld from '../lib/components/worlds/RayeWorld.svelte';
  import RabbitHoleWorld from '../lib/components/worlds/RabbitHoleWorld.svelte';
  import ExpectationWorld from '../lib/components/worlds/ExpectationWorld.svelte';
  const comps = { rhythm: RhythmWorld, gravity: GravityWorld, eras: ErasWorld, returning: ReturningWorld, raye: RayeWorld, rabbit: RabbitHoleWorld, expectation: ExpectationWorld };

  const skip = new URLSearchParams(location.search).has('skip');
  let started = $state(skip), current = $state(0), year = $state(slides[0].year), progress = $state(0);
  let mounted = $state({}), els = [];

  function update() {
    const y = innerHeight * .5; let i = 0;
    els.forEach((e, k) => { if (e && e.getBoundingClientRect().top <= y) i = k; });
    current = i;
    const a = els[i], b = els[i + 1];
    const ta = a.getBoundingClientRect(), t = b ? Math.min(1, Math.max(0, (innerHeight * .5 - ta.top) / (b.getBoundingClientRect().top - ta.top))) : 1;
    year = slides[i].year + ((b ? slides[i + 1].year : slides[i].year + .3) - slides[i].year) * t;
    progress = scrollY / Math.max(1, document.documentElement.scrollHeight - innerHeight);
  }
  const jump = (i) => els[i]?.scrollIntoView({ behavior: 'smooth' });
  onMount(() => {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) mounted[e.target.dataset.i] = true; }), { rootMargin: '120% 0px' });
    els.forEach((e) => e && io.observe(e));
    addEventListener('scroll', update, { passive: true }); addEventListener('resize', update); update();
    return () => { io.disconnect(); removeEventListener('scroll', update); removeEventListener('resize', update); };
  });
</script>

{#if !started}<Prologue ondone={() => { started = true; scrollTo(0, 0); }} />{/if}

<main class="v2" class:ready={started}>
  {#each slides as s, i (s.id)}
    {@const C = comps[s.comp]}
    <section class="dia" id={s.id} data-i={i} bind:this={els[i]}>
      <QuestionSlide slide={s} index={i} total={slides.length} />
      <div class="stage">
        {#if mounted[i]}
          {#if s.only}{@html `<style>#${s.id} .stage .vch:not(#${s.only}), #${s.id} .stage .we { display:none !important }</style>`}{/if}
          <C />
        {/if}
      </div>
      {#if s.line}<p class="line">{s.line}</p>{/if}
    </section>
  {/each}
</main>
<Rig {year} {current} {progress} onjump={jump} />

<style>
  .v2 { background: #0b0a09; color: #f2eadb; } .v2:not(.ready) { height: 100vh; overflow: hidden; }
  .stage { min-height: 40vh; }
  .line { margin: 0; padding: clamp(4rem, 12vh, 8rem) clamp(1.6rem, 9vw, 9rem) clamp(7rem, 16vh, 10rem); font: 400 clamp(1.3rem, 2.4vw, 2rem)/1.3 var(--font-editorial); font-style: italic; color: #b3a78f; max-width: 38ch; }
</style>
