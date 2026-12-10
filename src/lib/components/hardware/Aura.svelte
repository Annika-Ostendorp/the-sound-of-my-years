<script>
  // Aura-Hintergrund: weiche, konzentrische Metallbögen, die im Takt der Daten atmen (Wrapped-Prinzip, eigene Farben: Messing/Silber mit feinem Spektralsaum).
  // pulse = 0..1 (z. B. Hörintensität des Kapitels), bpm = Atemtempo, tone = 'liquid' | 'silver' | 'ember'.
  // shape = 'rings' | 'ribbon' | 'blobs' | 'bands' | 'sun' | 'waves' | 'rays' | 'pills' (Formenvielfalt wie bei Wrapped, je Seite eine andere).
  import { onMount } from 'svelte';
  let { pulse = .6, bpm = 40, tone = 'liquid', shape = 'rings', fixed = false, colors = null, bg = '#0b0716' } = $props();
  let cv, raf;
  const TONES = { liquid: ['#c39bff', '#f660b9', '#ff945a'], dusk: ['#9ad0ff', '#8b5bc9', '#f660b9'], raye: ['#ffd9a0', '#e0263f', '#8a1d2b'], brass: ['#e0be7e', '#c9a45c', '#8c7440'], silver: ['#e6e9ec', '#a9b0b8', '#6b737c'], ember: ['#e8b07a', '#b8764a', '#6e3f26'] };
  const lin = (ctx, x0, y0, x1, y1, a, b, c) => { const g = ctx.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, a); g.addColorStop(.5, b); g.addColorStop(1, c); return g; };
  const EXTRA = {
    // große, weiche Farbflecken, die langsam wandern
    blobs(ctx, w, h, t, beat, sm, P) {
      const m = Math.min(w, h);
      for (let i = 0; i < 4; i++) {
        const x = w * (.5 + Math.sin(t * .11 + i * 1.9) * .34), y = h * (.5 + Math.cos(t * .09 + i * 2.3) * .34), r = m * (.55 + i * .08 + beat * .03 * sm);
        const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, P[i % 3]); g.addColorStop(1, 'transparent');
        ctx.globalAlpha = .34 + .26 * sm; ctx.fillStyle = g; ctx.fillRect(0, 0, w, h);
      }
    },
    // schräge, breite Farbstreifen
    bands(ctx, w, h, t, beat, sm, P) {
      ctx.save(); ctx.translate(w / 2, h / 2); ctx.rotate(-.5); const D = Math.hypot(w, h), bw = D / 5;
      for (let i = -3; i < 4; i++) {
        const x = i * bw * .9 + Math.sin(t * .12 + i) * bw * .25 + beat * bw * .04 * sm;
        ctx.globalAlpha = (.2 + .26 * sm) * (1 - Math.abs(i) * .12); ctx.fillStyle = lin(ctx, x, -D / 2, x + bw, D / 2, P[(i + 6) % 3], P[(i + 7) % 3], 'transparent'); ctx.fillRect(x, -D / 2, bw * .8, D);
      }
      ctx.restore();
    },
    // volle Kreise um eine Ecke, wie eine aufgehende Sonne
    sun(ctx, w, h, t, beat, sm, P) {
      const cx = w * (.86 + Math.sin(t * .07) * .04), cy = h * (.14 + Math.cos(t * .06) * .04), D = Math.hypot(w, h);
      for (let i = 0; i < 7; i++) {
        const r = D * (.1 + i * .13 + beat * .012 * sm), g = ctx.createRadialGradient(cx, cy, r * .55, cx, cy, r);
        g.addColorStop(0, 'transparent'); g.addColorStop(.7, P[i % 3]); g.addColorStop(1, 'transparent');
        ctx.globalAlpha = (.3 + .3 * sm) * (1 - i * .09); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(cx, cy, r, 0, 7); ctx.fill();
      }
    },
    // fließende Wellenbänder
    waves(ctx, w, h, t, beat, sm, P) {
      for (let i = 0; i < 4; i++) {
        const base = h * (.28 + i * .2), amp = h * (.06 + .02 * i) * (1 + beat * .25 * sm), f = 2 + i * .7;
        ctx.beginPath(); ctx.moveTo(0, h);
        for (let x = 0; x <= w; x += w / 40) ctx.lineTo(x, base + Math.sin(x / w * f * Math.PI + t * (.3 + i * .08) + i) * amp);
        ctx.lineTo(w, h); ctx.closePath();
        ctx.globalAlpha = (.2 + .22 * sm) * (1 - i * .12); ctx.fillStyle = lin(ctx, 0, base - amp, w, base + amp, P[i % 3], P[(i + 1) % 3], P[(i + 2) % 3]); ctx.fill();
      }
    },
    // Strahlenkranz (Sunburst)
    rays(ctx, w, h, t, beat, sm, P) {
      const cx = w * .5, cy = h * .56, D = Math.hypot(w, h), n = 9, rot = t * .035;
      for (let i = 0; i < n; i++) {
        const a = rot + i / n * Math.PI * 2, wd = Math.PI / n * (.55 + beat * .12 * sm);
        ctx.globalAlpha = .26 + .26 * sm; ctx.fillStyle = lin(ctx, cx, cy, cx + Math.cos(a) * D * .7, cy + Math.sin(a) * D * .7, P[i % 3], P[(i + 1) % 3], 'transparent');
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, D, a - wd / 2, a + wd / 2); ctx.closePath(); ctx.fill();
      }
    },
    // gestapelte, abgerundete Balken, die gegeneinander gleiten
    pills(ctx, w, h, t, beat, sm, P) {
      const n = 6, ph = h / (n + 1);
      for (let i = 0; i < n; i++) {
        const len = w * (.55 + .3 * Math.sin(i * 1.7 + 1)), x = ((Math.sin(t * .1 + i * 1.3) * .5 + .5) * (w - len)) + beat * w * .01 * sm, y = ph * (i + .7), hh = ph * .78;
        ctx.globalAlpha = (.28 + .26 * sm) * (1 - i * .06); ctx.fillStyle = lin(ctx, x, y, x + len, y, P[i % 3], P[(i + 1) % 3], P[(i + 2) % 3]);
        ctx.beginPath(); ctx.roundRect(x, y, len, hh, hh / 2); ctx.fill();
      }
    }
  };
  onMount(() => {
    const ctx = cv.getContext('2d'), still = matchMedia('(prefers-reduced-motion: reduce)').matches; let w, h, t0 = performance.now(), lastT = t0, ph = 0, smooth = pulse, shown = true;
    const fit = () => { const r = cv.getBoundingClientRect(); w = cv.width = Math.max(2, r.width / 2); h = cv.height = Math.max(2, r.height / 2); }; fit();
    const ro = new ResizeObserver(fit); ro.observe(cv);
    const draw = (now) => {
      if (!shown) { raf = 0; return; }
      const t = still ? 0 : (now - t0) / 1000, dt = Math.min(.1, (now - lastT) / 1000); lastT = now; ph += dt * bpm / 60; smooth += (pulse - smooth) * .04; const beat = Math.sin(ph * Math.PI * 2) * .5 + .5, P = colors || TONES[tone] || TONES.brass;
      ctx.clearRect(0, 0, w, h); ctx.globalCompositeOperation = 'lighter';
      if (EXTRA[shape]) { EXTRA[shape](ctx, w, h, t, beat, smooth, P); if (!still) raf = requestAnimationFrame(draw); return; }
      const rings = shape === 'ribbon' ? 4 : 7;
      for (let i = 0; i < rings; i++) {
        const k = i / rings, cx = w * (.5 + Math.sin(t * .13 + i) * .06), cy = h * (shape === 'ribbon' ? .5 + Math.sin(t * .2 + i * .7) * .14 : 1.02);
        const rx = w * (.18 + k * .62 + beat * .02 * smooth), ry = h * (.12 + k * .5 + beat * .03 * smooth);
        const lw = Math.max(2, h * (.035 + (1 - k) * .03));
        const g = ctx.createLinearGradient(cx - rx, cy, cx + rx, cy); g.addColorStop(0, P[2]); g.addColorStop(.35, P[0]); g.addColorStop(.65, P[1]); g.addColorStop(1, P[2]);
        ctx.globalAlpha = (.26 + .34 * smooth) * (1 - k * .55); ctx.strokeStyle = g; ctx.lineWidth = lw;
        ctx.beginPath(); ctx.ellipse(cx, cy, rx, ry, shape === 'ribbon' ? Math.sin(t * .1 + i) * .3 : 0, Math.PI * 1.06, Math.PI * 1.94); ctx.stroke();
        // feiner Spektralsaum nur am Metallrand
        ctx.globalAlpha = .16 * smooth; ctx.strokeStyle = i % 2 ? '#9ad0ff' : '#ffc25c'; ctx.lineWidth = lw * .22;
        ctx.beginPath(); ctx.ellipse(cx, cy, rx + lw * .7, ry + lw * .7, 0, Math.PI * 1.08, Math.PI * 1.92); ctx.stroke();
      }
      if (!still) raf = requestAnimationFrame(draw);
    };
    raf = requestAnimationFrame(draw);
    // Außerhalb des Bildes ruht die Animation (viele Kapitel haben eine eigene Aura)
    const io = new IntersectionObserver(([e]) => { shown = e.isIntersecting; if (shown && !raf && !still) { lastT = performance.now(); raf = requestAnimationFrame(draw); } }, { rootMargin: '120px' }); io.observe(cv);
    return () => { cancelAnimationFrame(raf); ro.disconnect(); io.disconnect(); };
  });
</script>

<div class="aura" class:fixed style="background:{bg}" aria-hidden="true"><canvas bind:this={cv}></canvas><i class="grain"></i></div>

<style>
  .aura { position: absolute; inset: 0; overflow: hidden; pointer-events: none; background: #0b0716; } .aura.fixed { position: fixed; z-index: -1; }
  canvas { position: absolute; inset: 0; width: 100%; height: 100%; filter: blur(9px) saturate(1.1); transform: scale(1.08); }
  .grain { position: absolute; inset: 0; opacity: .22; mix-blend-mode: overlay; background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }
</style>
