<script>
  // Welt-Eingang W06: Treppe, die in der Schleife aus dem Dunkeln ins Licht fuehrt (Tuer wird heller, Stufen leuchten nacheinander auf).
  import { onMount } from 'svelte';
  let lit = $state(0);
  onMount(() => { const id = setInterval(() => { lit = (lit + 1) % 8; }, 900); return () => clearInterval(id); });
</script>
<div class="dd" aria-hidden="true" style="--l:{Math.min(lit, 6) / 6}">
  <div class="door"><i></i></div>
  {#each [0, 1, 2, 3, 4, 5] as j}<i class="st" class:on={lit > j} style="--j:{j}"></i>{/each}
</div>
<style>
  .dd { position: relative; width: 100%; aspect-ratio: 4 / 3; }
  .door { position: absolute; left: 50%; top: 4%; width: 22%; height: 40%; translate: -50% 0; border-radius: 3px 3px 0 0; background: #FFF3D6; box-shadow: 0 0 calc(30px + 90px * var(--l)) calc(4px + 26px * var(--l)) rgba(255, 210, 120, calc(.15 + .7 * var(--l))); opacity: calc(.25 + .75 * var(--l)); transition: all .9s ease; }
  .door i { position: absolute; inset: 0 auto 0 0; width: 26%; background: #4a3418; transform-origin: left; transform: skewY(-3deg); opacity: calc(1 - var(--l)); transition: opacity .9s; }
  .st { position: absolute; left: 50%; translate: -50% 0; bottom: calc(5% + var(--j) * 7%); height: 6%; width: calc(88% - var(--j) * 11%); background: #2a2630; border-radius: 2px; border-top: 2px solid rgba(255, 194, 92, .08); transition: border-color .8s, background .8s, box-shadow .8s; }
  .st.on { border-top-color: #FFC25C; background: #3a3340; box-shadow: 0 -4px 16px rgba(255, 194, 92, .45); }
</style>
