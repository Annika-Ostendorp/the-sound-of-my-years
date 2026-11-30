<script>
  import SiteHeader from "./lib/components/SiteHeader.svelte";
  import PortalJourney from "./lib/components/PortalJourney.svelte";
  import RhythmWorld from "./lib/components/RhythmWorld.svelte";
  import AboutProject from "./lib/components/AboutProject.svelte";
  import PillNavbar from './lib/components/PillNavbar.svelte';
  import TimelinePath from './lib/components/TimelinePath.svelte';
  import ZMemoryStack from './lib/components/activetheory/ZMemoryStack.svelte';
  import GravityWorld from './lib/components/worlds/GravityWorld.svelte';
  import ErasWorld from './lib/components/worlds/ErasWorld.svelte';
  import ReturningWorld from './lib/components/worlds/ReturningWorld.svelte';
  import RayeWorld from './lib/components/worlds/RayeWorld.svelte';
  import RabbitHoleWorld from './lib/components/worlds/RabbitHoleWorld.svelte';
  import ExpectationWorld from './lib/components/worlds/ExpectationWorld.svelte';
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
<main id="data-journey" class="data-journey">
  <TimelinePath />
  <RhythmWorld />
  <GravityWorld />
  <ErasWorld />
  <ReturningWorld />
  <RayeWorld />
  <RabbitHoleWorld />
  <ExpectationWorld />
  <ZMemoryStack />
  <!-- weitere Welten folgen später, jeweils mit ihrem festen ID-Anchor -->
  <AboutProject />
</main>

<style>.data-journey { position: relative; isolation: isolate; background:#100B1E; }</style>