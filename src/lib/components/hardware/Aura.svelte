<script>
  // Aura-Hintergrund: weiche, konzentrische Metallbögen, die im Takt der Daten atmen (Wrapped-Prinzip, eigene Farben: Messing/Silber mit feinem Spektralsaum).
  // pulse = 0..1 (z. B. Hörintensität des Kapitels), bpm = Atemtempo, tone = 'liquid' | 'silver' | 'ember', shape = 'rings' | 'ribbon'.
  import { onMount } from 'svelte';
  let { pulse = .6, bpm = 40, tone = 'liquid', shape = 'rings', fixed = false, colors = null, bg = '#0b0716' } = $props();
  let cv, raf;
  const TONES = { liquid: ['#c39bff', '#f660b9', '#ff945a'], dusk: ['#9ad0ff', '#8b5bc9', '#f660b9'], raye: ['#ffd9a0', '#e0263f', '#8a1d2b'], brass: ['#e0be7e', '#c9a45c', '#8c7440'], silver: ['#e6e9ec', '#a9b0b8', '#6b737c'], ember: ['#e8b07a', '#b8764a', '#6e3f26'] };
  onMount(() => {
    const ctx = cv.getContext('2d'), still = matchMedia('(prefers-reduced-motion: reduce)').matches; let w, h, t0 = performance.now();
    const fit = () => { const r = cv.getBoundingClientRect(); w = cv.width = Math.max(2, r.width / 2); h = cv.height = Math.max(2, r.height / 2); }; fit();
    const ro = new ResizeObserver(fit); ro.observe(cv);
    const draw = (now) => {
      const t = still ? 0 : (now - t0) / 1000, beat = Math.sin((t * bpm / 60) * Math.PI * 2) * .5 + .5, P = colors || TONES[tone] || TONES.brass;
      ctx.clearRect(0, 0, w, h); ctx.globalCompositeOperation = 'lighter';
      const rings = shape === 'ribbon' ? 4 : 7;
      for (let i = 0; i < rings; i++) {
        const k = i / rings, cx = w * (.5 + Math.sin(t * .13 + i) * .06), cy = h * (shape === 'ribbon' ? .5 + Math.sin(t * .2 + i * .7) * .14 : 1.02);
        const rx = w * (.18 + k * .62 + beat * .02 * pulse), ry = h * (.12 + k * .5 + beat * .03 * pulse);
        const lw = Math.max(2, h * (.035 + (1 - k) * .03));
        const g = ctx.createLinearGradient(cx - rx, cy, cx + rx, cy); g.addColorStop(0, P[2]); g.addColorStop(.35, P[0]); g.addColorStop(.65, P[1]); g.addColorStop(1, P[2]);
        ctx.globalAlpha = (.26 + .34 * pulse) * (1 - k * .55); ctx.strokeStyle = g; ctx.lineWidth = lw;
        ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, shape === 'ribbon' ? Math.sin(t * .1 + i) * .3 : 0, Math.PI * 1.06, Math.PI * 1.94); ctx.stroke();
        // feiner Spektralsaum nur am Metallrand
        ctx.globalAlpha = .16 * pulse; ctx.strokeStyle = i % 2 ? '#9ad0ff' : '#ffc25c'; ctx.lineWidth = lw * .22;
        ctx.beginPath(); ctx.ellipse(cx, cy, rx + lw * .7, ry + lw * .7, 0, Math.PI * 1.08, Math.PI * 1.92); ctx.stroke();
      }
      if (!still) raf = requestAnimationFrame(draw);
    };
    raf = requestAnimationFrame(draw);
    return () => { cancelAnimationFrame(raf); ro.disconnect(); };
  });
</script>

<div class="aura" class:fixed style="background:{bg}" aria-hidden="true"><canvas bind:this={cv}></canvas><i class="grain"></i></div>

<style>
  .aura { position: absolute; inset: 0; overflow: hidden; pointer-events: none; background: #0b0716; } .aura.fixed { position: fixed; z-index: -1; }
  canvas { position: absolute; inset: 0; width: 100%; height: 100%; filter: blur(9px) saturate(1.1); transform: scale(1.08); }
  .grain { position: absolute; inset: 0; opacity: .22; mix-blend-mode: overlay; background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }
</style>
