<script>
  // Kapitel-Marke: umrandete Pille mit Kapitelnummer (zweistellig wie die Chips im Welt-Einstieg) + Kapitelname.
  // `total` bleibt nur aus Kompatibilitätsgründen als Prop, wird nicht mehr angezeigt.
  let { n = 1, total = 0, title = '', center = false } = $props();
</script>

<div class="mark" class:center>
  <span class="badge">{String(n).padStart(2, '0')}</span>
  <span class="t">{title.toUpperCase()}</span>
</div>

<style>
  .mark { display: flex; align-items: center; gap: 1rem; font: 700 .9rem/1 var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; color: color-mix(in oklab, var(--wa, #FFB98E) 35%, white); }
  .mark.center { justify-content: center; }
  .badge { display: inline-flex; align-items: center; justify-content: center; min-width: 3rem; height: 2.1rem; padding: 0 .8rem; border-radius: 999px; border: 1.5px solid var(--wa, #FFB98E); color: var(--wa, #FFB98E); font: 800 .95rem/1 var(--font-body, 'DM Sans', sans-serif); letter-spacing: .06em; padding-top: 1px; }
</style>
