<script>
  // Farbfläche für ein Kapitel: liest die Kapitelfarben (--a1..--a3) vom Elternelement und zeichnet eine eigene Form
  // (blobs, bands, sun, waves, rays, pills, ribbon, rings), damit nicht jede Seite denselben Verlauf trägt.
  import { onMount } from 'svelte';
  import Aura from './Aura.svelte';
  let { shape = 'blobs', pulse = .3, bpm = 8 } = $props();
  let host, colors = $state(null);
  onMount(() => { const cs = getComputedStyle(host); const c = ['--a1', '--a2', '--a3'].map((k) => cs.getPropertyValue(k).trim()); if (c.every(Boolean)) colors = c; });
</script>

<div class="tw-glow sg" bind:this={host} aria-hidden="true">
  {#if colors}<Aura bg="transparent" {shape} {pulse} {bpm} {colors} />{/if}
</div>

<style>
  .sg { opacity: .9; }
  .sg :global(.aura) { opacity: .62; }
  .sg :global(.grain) { display: none; }
</style>
