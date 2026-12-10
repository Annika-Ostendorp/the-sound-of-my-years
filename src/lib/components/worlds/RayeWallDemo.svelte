<script>
  // Welt-Eingang RAYE: Blick die Treppe hoch zur Tuer; das Licht hinter der Tuer wird in einer Schleife heller (Vorschau auf Kapitel 1).
</script>
<svg class="sd" viewBox="0 0 100 62" aria-hidden="true">
  <defs><radialGradient id="sdg"><stop offset="0" stop-color="#FFFBF0" /><stop offset="1" stop-color="#FFC25C" /></radialGradient></defs>
  <rect width="100" height="62" rx="3" fill="#0b0206" />
  <ellipse class="gl" cx="50" cy="22" rx="30" ry="22" fill="url(#sdg)" />
  <g class="steps">
    {#each [0, 1, 2, 3, 4, 5] as i}
      <polygon points="{50 - (7 + (5 - i) * 6)},{26 + (5 - i) * 6} {50 + (7 + (5 - i) * 6)},{26 + (5 - i) * 6} {50 + (7 + (5 - i) * 6) + 1.4},{30 + (5 - i) * 6} {50 - (7 + (5 - i) * 6) - 1.4},{30 + (5 - i) * 6}" style="--i:{i}" />
    {/each}
  </g>
  <rect class="dr" x="43.5" y="6" width="13" height="21" rx="1" />
  <rect class="lf" x="43.5" y="6" width="6.5" height="21" />
  <rect class="lf" x="50" y="6" width="6.5" height="21" />
</svg>
<style>
  .sd { width: 100%; height: auto; display: block; border-radius: 6px; }
  .gl { opacity: .1; animation: glow 7s ease-in-out infinite; transform-origin: 50px 22px; }
  .dr { fill: #FFF3D6; opacity: .25; animation: door 7s ease-in-out infinite; }
  .lf { fill: #3a0e1c; stroke: #E9B96A; stroke-width: .3; animation: leaf 7s ease-in-out infinite; transform-box: fill-box; }
  .lf:nth-of-type(2) { transform-origin: left; } .lf:nth-of-type(3) { transform-origin: right; }
  .steps polygon { fill: #2c141c; stroke: rgba(255, 194, 92, .35); stroke-width: .3; animation: step 7s ease-in-out infinite; animation-delay: calc(var(--i) * .25s); }
  @keyframes glow { 0%, 12% { opacity: .1; } 60%, 85% { opacity: .85; } 100% { opacity: .1; } }
  @keyframes door { 0%, 12% { opacity: .25; } 60%, 85% { opacity: 1; } 100% { opacity: .25; } }
  @keyframes leaf { 0%, 12% { transform: scaleX(1); } 60%, 85% { transform: scaleX(.15); } 100% { transform: scaleX(1); } }
  @keyframes step { 0%, 12% { fill: #2c141c; } 60%, 85% { fill: #a9784a; } 100% { fill: #2c141c; } }
  @media (prefers-reduced-motion: reduce) { .gl, .dr, .lf, .steps polygon { animation: none; } .gl { opacity: .6; } .dr { opacity: .9; } }
</style>
