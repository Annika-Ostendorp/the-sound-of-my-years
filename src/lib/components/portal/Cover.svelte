<script>
  // Albumcover oder Künstlerbild. Ohne Bild (oder bei Ladefehler) erscheint eine kleine Schallplatte mit farbigem Label und Initialen,
  // damit nie eine leere Kachel entsteht. Bilder liefert scripts/fetch_world_images.py (oder scripts/export_portal_cards.py).
  import { initials } from '../../portal/portalContent.js';
  let { src = null, label = '', round = false, size = '3rem' } = $props();
  const PAL = [['#F660B9', '#39205C'], ['#FF945A', '#8b5bc9'], ['#9c89dc', '#F660B9'], ['#FF945A', '#F660B9'], ['#39205C', '#FF945A'], ['#8b5bc9', '#ed8fc7']];
  const g = $derived(PAL[[...label].reduce((s, c) => s + c.charCodeAt(0), 0) % PAL.length]);
  let failed = $state(false);
  const showImg = $derived(!!src && !failed);
</script>

<span class="cov" class:round class:rec={!showImg} style="--size:{size};--g1:{g[0]};--g2:{g[1]}" title={label}>
  {#if showImg}<img {src} alt="" loading="lazy" referrerpolicy="no-referrer" draggable="false" onerror={() => (failed = true)} />
  {:else}<i class="lab"><b>{initials(label)}</b></i>{/if}
</span>

<style>
  .cov { display: block; flex: none; width: var(--size); height: var(--size); border-radius: calc(var(--size) * .16); overflow: hidden; position: relative;
    background: linear-gradient(135deg, var(--g1), var(--g2));
    box-shadow: inset 0 0 0 1px rgba(255,255,255,.32), 0 10px 24px rgba(0,0,0,.42); }
  .cov.round { border-radius: 50%; }
  .cov img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
  /* Ersatz: Schallplatte mit Rillen und farbigem Label */
  .cov.rec { background: radial-gradient(circle at 30% 25%, rgba(255,255,255,.14), transparent 40%), repeating-radial-gradient(circle at 50% 50%, #15092a 0 1.5px, #22113d 1.5px 3px); }
  .cov.rec:not(.round) { border-radius: calc(var(--size) * .16); }
  .lab { position: absolute; left: 50%; top: 50%; width: 52%; height: 52%; transform: translate(-50%, -50%); border-radius: 50%; background: linear-gradient(135deg, var(--g1), var(--g2)); display: grid; place-items: center; box-shadow: 0 0 0 calc(var(--size) * .02) rgba(0,0,0,.4); }
  .lab::after { content: ''; position: absolute; width: 10%; height: 10%; border-radius: 50%; background: #100B1E; right: 14%; top: 14%; opacity: 0; }
  .lab b { font: 700 calc(var(--size) * .17)/1 var(--font-family, 'Syne', sans-serif); color: rgba(255,244,250,.95); letter-spacing: -.02em; }
</style>
