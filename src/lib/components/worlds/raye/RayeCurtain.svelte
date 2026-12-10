<script>
  // RAYE · Kapitel 1: Treppe ins Licht (siehe RayeStairs.svelte).
  import RayeStairs from './RayeStairs.svelte';
  let { months, rows, albums, minis = [] } = $props();
</script>

<RayeStairs {months} {rows} {albums} {minis} />
