<script>
  // Platten-Stapel: jede Platte = 100 gespielte Minuten. Jedes Album bekommt einen Stapel, die Platten legen sich beim Erscheinen nacheinander auf.
  // stacks = [{ id, col, n (Anzahl Platten), name, min, cover?, collage? }]; demo = kleine Endlosschleife fuer den Welt-Eingang.
  import { onMount } from 'svelte';
  let { stacks = [], minis = [], demo = false, step = 30 } = $props();
  const max = $derived(Math.max(1, ...stacks.map((s) => s.n)));
  const offs = $derived.by(() => { let c = 0; return stacks.map((s) => { const o = c; c += s.n + 6; return o; }); });
  let shown = $state(false), root = $state(null);
  const fmt = (v) => Math.round(v).toLocaleString('en-US');
  onMount(() => {
    if (demo) {
      let t; const run = () => { shown = false; t = setTimeout(() => { shown = true; }, 500); };
      run(); const id = setInterval(run, 7500); return () => { clearInterval(id); clearTimeout(t); };
    }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { shown = true; io.disconnect(); } }, { threshold: 0.35 });
    io.observe(root); return () => io.disconnect();
  });
</script>

<div class="rs" class:demo class:shown bind:this={root} style="--max:{max}" role="img" aria-label="Stacks of records. Every record stands for 100 minutes of RAYE I played.">
  {#each stacks as s, si}
    <div class="col" style="--c:{s.col}">
      <div class="pile">
        {#each Array(s.n) as _, i}<i class="d" style="--i:{i};--t:{(offs[si] + i) * step}ms"></i>{/each}
      </div>
      {#if !demo}
        <div class="meta" style="--t:{(offs[si] + s.n) * step}ms">
          <span class="cv" class:col={s.collage}>{#if s.cover}<img src={s.cover} alt="Cover of {s.name}" />{:else if s.collage}{#each minis.slice(0, 4) as mm}<span class="mc">{#if mm.cover}<img src={mm.cover} alt="" />{:else}<em>{mm.name}</em>{/if}</span>{/each}{/if}</span>
          <span class="nm">{s.name}</span>
          <span class="n">{fmt(s.min)}<small> min</small></span>
        </div>
      {/if}
    </div>
  {/each}
</div>

<style>
  .rs { --w: clamp(7.5rem, 12.5vw, 14rem); --dh: calc(var(--w) * .34); --H: clamp(14rem, 40vh, 27rem); display: flex; align-items: flex-end; justify-content: center; gap: clamp(1.5rem, 4vw, 5rem); }
  .rs.demo { --w: clamp(4.5rem, 7vw, 9rem); --H: clamp(10rem, 30vh, 20rem); gap: clamp(.8rem, 1.6vw, 2rem); }
  .col { display: grid; justify-items: center; gap: 1rem; width: var(--w); }
  .pile { position: relative; width: var(--w); height: var(--H); }
  .d { position: absolute; left: 0; bottom: calc(var(--i) * ((var(--H) - var(--dh)) / var(--max))); width: var(--w); height: var(--dh); border-radius: 50%;
    background: radial-gradient(ellipse at center, var(--c) 0 16%, #0a0306 17% 30%, #1a0a10 31% 60%, #0a0306 61% 100%);
    box-shadow: 0 0 0 1.5px color-mix(in oklab, var(--c) 65%, #000), 0 2px 0 1.5px #050204;
    opacity: 0; transform: translateY(-1.6rem); transition: opacity .25s ease, transform .4s cubic-bezier(.2,.8,.2,1); transition-delay: 0ms; }
  .shown .d { opacity: 1; transform: none; transition-delay: var(--t); }
  .meta { display: grid; justify-items: center; gap: .3rem; opacity: 0; transition: opacity .6s; transition-delay: 0ms; text-align: center; }
  .shown .meta { opacity: 1; transition-delay: var(--t); }
  .cv { display: block; width: clamp(3rem, 4.4vw, 4.6rem); aspect-ratio: 1; border-radius: 4px; overflow: hidden; background: #2a0c14; box-shadow: 0 0 0 3px var(--c); } .cv img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .cv.col { display: grid; grid-template-columns: 1fr 1fr; gap: 2px; padding: 2px; background: #0d0508; } .mc { display: block; overflow: hidden; border-radius: 2px; background: #2a0c14; } .mc img { width: 100%; height: 100%; object-fit: cover; display: block; } .mc em { display: grid; place-items: center; height: 100%; padding: .1rem; font: 500 .4rem/1.05 var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; }
  .nm { white-space: nowrap; font: 500 clamp(.78rem, .92vw, 1.05rem)/1.1 var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; }
  .n { font: 700 clamp(1.3rem, 2vw, 2.3rem)/1 var(--font-family, 'Syne', sans-serif); color: #FFF0DC; letter-spacing: -.02em; font-variant-numeric: tabular-nums; } .n small { font: 600 .55em var(--font-body, 'DM Sans', sans-serif); opacity: .6; letter-spacing: 0; }
  @media (prefers-reduced-motion: reduce) { .d, .meta { transition: none; opacity: 1; transform: none; } }
</style>
