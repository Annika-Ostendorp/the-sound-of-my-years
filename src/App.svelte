<script>
  import { onMount } from 'svelte';
  import { ScrollTrigger } from 'gsap/ScrollTrigger';
  import SiteHeader from "./lib/components/site/SiteHeader.svelte";
  import PortalJourney from "./lib/components/portal/PortalJourney.svelte";
  import RhythmWorld from "./lib/components/worlds/rhythm/RhythmWorld.svelte";
  import AboutProject from "./lib/components/site/AboutProject.svelte";
  import PillNavbar from './lib/components/site/PillNavbar.svelte';
  import WorldPack from './lib/components/portal/WorldPack.svelte';
  import CardArchive from './lib/components/archive/CardArchive.svelte';
  import PortalExit from './lib/components/portal/PortalExit.svelte';
  import GravityWorld from './lib/components/worlds/gravity/GravityWorld.svelte';
  import ErasWorld from './lib/components/worlds/eras/ErasWorld.svelte';
  import ReturningWorld from './lib/components/worlds/returning/ReturningWorld.svelte';
  import RayeWorld from './lib/components/worlds/raye/RayeWorld.svelte';
  import RabbitHoleWorld from './lib/components/worlds/rabbit/RabbitHoleWorld.svelte';
  import ExpectationWorld from './lib/components/worlds/expectation/ExpectationWorld.svelte';

  // Gepinnte Abschnitte (Uhr, My guess vs. the data, Portal) berechnen ihre Scroll-Positionen beim Aufbau.
  // Ändert sich die Höhe darüber (Schriften, Bilder, später gemountete Welten), werden die Positionen neu gemessen.
  onMount(() => {
    let t = 0, last = 0;
    const refresh = () => { clearTimeout(t); t = setTimeout(() => ScrollTrigger.refresh(), 200); };
    const ro = new ResizeObserver(() => { const h = document.documentElement.scrollHeight; if (Math.abs(h - last) > 4) { last = h; refresh(); } });
    ro.observe(document.body);
    window.addEventListener('load', refresh);
    document.fonts?.ready.then(refresh);
    refresh();
    return () => { ro.disconnect(); window.removeEventListener('load', refresh); clearTimeout(t); };
  });
</script>

<svelte:head>
  <title>The Sound of My Years · An Immersive Music Time Capsule</title>
  <meta
    name="description"
    content="An independent student project exploring personal Spotify listening history through memory, data and cinematic interaction."
  />
</svelte:head>

<PillNavbar />
<PortalJourney />
<WorldPack />
<main id="data-journey" class="data-journey">
  <RhythmWorld />
  <GravityWorld />
  <ErasWorld />
  <ReturningWorld />
  <RayeWorld />
  <RabbitHoleWorld />
  <ExpectationWorld />
  <PortalExit />
  <CardArchive />
  <AboutProject />
</main>

<style>.data-journey { position: relative; isolation: isolate; background:#100B1E; }</style>