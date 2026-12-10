<script>
  // Kopfhörer als Messgerät: beide Hörmuscheln füllen sich mit dem Anteil, den RAYE in einem Monat an allem hatte, was ich gehört habe.
  // Eine volle Muschel würde heißen: jede Minute des Monats war RAYE. layers = [{ col, f }] (f = Anteil an allen Minuten, gestapelt von unten).
  import { onMount } from 'svelte';
  let { layers = [], demo = false, uid = 'hp' } = $props();
  const H = 190, Y0 = 215;
  let demoLayers = $state([]);
  onMount(() => {
    if (!demo) return;
    const seq = [[0, 0, 0], [.04, 0, 0], [.1, .03, 0], [.16, .06, .02], [.2, .08, .16], [.2, .08, .26], [.14, .05, .12]];
    const cols = ['#F25C6E', '#FFC25C', '#FFF3E4'];
    let i = 0;
    const set = () => { demoLayers = seq[i % seq.length].map((f, j) => ({ col: cols[j], f })); i++; };
    set(); const id = setInterval(set, 1500); return () => clearInterval(id);
  });
  const use = $derived(demo ? demoLayers : layers);
  const stack = $derived.by(() => { let c = 0; return use.map((l) => ({ col: l.col, cum: Math.min(1, (c += l.f)) })).reverse(); });
  const total = $derived(use.reduce((s, l) => s + l.f, 0));
  const arcs = $derived([.03, .12, .25].map((t) => total >= t));
</script>

<svg class="hp" viewBox="0 0 640 440" role="img" aria-label="Headphones whose cups fill with the share of my listening that was RAYE">
  <defs>
    <clipPath id="{uid}-l"><rect x="52" y={Y0} width="118" height={H} rx="42" /></clipPath>
    <clipPath id="{uid}-r"><rect x="470" y={Y0} width="118" height={H} rx="42" /></clipPath>
  </defs>
  <path class="band" d="M111 235 C111 40 529 40 529 235" />
  <path class="band2" d="M111 235 C111 40 529 40 529 235" />
  {#each ['l', 'r'] as side}
    {@const x = side === 'l' ? 52 : 470}
    <rect class="cup" {x} y={Y0} width="118" height={H} rx="42" />
    <g clip-path="url(#{uid}-{side})">
      {#each stack as s}<rect class="liq" {x} y={Y0} width="118" height={H} style="fill:{s.col};transform:translateY({(1 - s.cum) * H}px)" />{/each}
    </g>
    <rect class="rim" {x} y={Y0} width="118" height={H} rx="42" />
    {#each arcs as on, k}
      {@const r = 22 + k * 20}
      <path class="arc" class:on d={side === 'l' ? `M ${x - 18} ${Y0 + 95 - r} A ${r} ${r} 0 0 0 ${x - 18} ${Y0 + 95 + r}` : `M ${x + 136} ${Y0 + 95 - r} A ${r} ${r} 0 0 1 ${x + 136} ${Y0 + 95 + r}`} style="--k:{k}" />
    {/each}
  {/each}
</svg>

<style>
  .hp { width: 100%; height: auto; display: block; overflow: visible; }
  .band { fill: none; stroke: #2b0f18; stroke-width: 30; stroke-linecap: round; } .band2 { fill: none; stroke: #FFF0DC; stroke-width: 6; stroke-linecap: round; }
  .cup { fill: #12050a; } .rim { fill: none; stroke: #FFF0DC; stroke-width: 6; }
  .liq { transition: transform .45s cubic-bezier(.3,.8,.3,1); opacity: .95; }
  .arc { fill: none; stroke: #FFC25C; stroke-width: 6; stroke-linecap: round; opacity: 0; transition: opacity .4s; } .arc.on { opacity: .9; animation: hpp 1.8s ease-in-out infinite; animation-delay: calc(var(--k) * .25s); }
  @keyframes hpp { 50% { opacity: .35; } }
  @media (prefers-reduced-motion: reduce) { .liq { transition: none; } .arc.on { animation: none; } }
</style>
