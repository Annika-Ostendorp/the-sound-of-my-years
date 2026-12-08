<script>
  // Der Ausgang: dasselbe Portal wie am Anfang (gleicher Shader, gleiche Texturen), nur rückwärts.
  // Beim Weiterscrollen fliegt man den Tunnel zurück bis zur Glaskapsel und tritt aus dem Portal heraus;
  // danach folgt als Belohnung das Kartenarchiv. Rendert nur den Tunnel (ohne Partikel/Post), damit es leicht bleibt.
  import { onMount } from 'svelte';
  import { vertexShader, fragmentShader } from '../portal/shaders.js';
  import { PORTAL_IDLE, rangeProgress } from '../portal/portalTimeline.js';

  let wrapper, canvas, out, fallback = $state(false);

  onMount(() => {
    let disposed = false, cleanup = () => {};
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { fallback = true; return () => {}; }
    (async () => {
      let renderer, material, geometry, t1, t2, raf, io, active = true;
      try {
        const THREE = await import('three');
        if (disposed) return;
        const loader = new THREE.TextureLoader(), base = import.meta.env?.BASE_URL || '/';
        [t1, t2] = await Promise.all([loader.loadAsync(`${base}portal/capsule.jpg`), loader.loadAsync(`${base}portal/tunnel.jpg`)]);
        if (disposed) { t1.dispose(); t2.dispose(); return; }
        for (const t of [t1, t2]) { t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 8; }
        renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' });
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.25));
        const scene = new THREE.Scene(), camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
        const uniforms = { t1: { value: t1 }, t2: { value: t2 }, asp: { value: 1 }, p: { value: 0.93 }, time: { value: 0 },
          idleStrength: { value: PORTAL_IDLE.strength }, idleSpeed: { value: PORTAL_IDLE.speed }, a1: { value: 1.1432926829268293 }, a2: { value: 1.6082004555808656 } };
        material = new THREE.ShaderMaterial({ uniforms, vertexShader, fragmentShader });
        geometry = new THREE.PlaneGeometry(2, 2); scene.add(new THREE.Mesh(geometry, material));
        const resize = () => { const w = window.innerWidth, h = window.innerHeight; renderer.setSize(w, h, false); uniforms.asp.value = w / h; };
        window.addEventListener('resize', resize, { passive: true }); resize();
        io = new IntersectionObserver((e) => { active = e[0]?.isIntersecting ?? true; }, { threshold: 0 }); io.observe(wrapper);
        const clock = new THREE.Clock(); let cur = 0;
        const START = 0.93;   // Tiefe, in der der Rückflug beginnt (Ende des Hinflugs)
        const tick = () => {
          if (disposed) return; raf = requestAnimationFrame(tick);
          if (!active) return;
          const dt = Math.min(clock.getDelta(), 0.05), r = wrapper.getBoundingClientRect();
          const target = Math.min(1, Math.max(0, -r.top / (r.height - window.innerHeight)));
          cur += (target - cur) * (1 - Math.exp(-dt * 7));
          const fly = Math.min(1, cur / 0.82);                       // 0..1: Rückflug, danach kurz draußen
          const e = 1 - (1 - fly) * (1 - fly);                       // sanft abbremsen an der Kapsel
          uniforms.p.value = START * (1 - e);
          uniforms.time.value = clock.elapsedTime;
          const fadeIn = rangeProgress(cur, 0, 0.08), fadeOut = rangeProgress(cur, 0.9, 1);
          canvas.style.opacity = String(fadeIn * (1 - fadeOut));
          if (out) { const o = rangeProgress(cur, 0.7, 0.88) * (1 - fadeOut); out.style.opacity = String(o); out.style.transform = `translate(-50%, calc(-50% + ${Math.round((1 - o) * 18)}px))`; }
          renderer.render(scene, camera);
        };
        tick();
        cleanup = () => { cancelAnimationFrame(raf); window.removeEventListener('resize', resize); io?.disconnect(); renderer?.dispose(); material?.dispose(); geometry?.dispose(); t1?.dispose(); t2?.dispose(); };
      } catch { fallback = true; }
    })();
    return () => { disposed = true; cleanup(); };
  });
</script>

{#if !fallback}
  <section class="px" bind:this={wrapper} aria-label="Leaving the portal">
    <div class="stage">
      <canvas bind:this={canvas} aria-hidden="true"></canvas>
      <p class="out" bind:this={out}>Back outside.</p>
    </div>
  </section>
{/if}

<style>
  .px { position: relative; height: 320vh; background: #100B1E; }
  .stage { position: sticky; top: 0; height: 100vh; overflow: hidden; }
  canvas { position: absolute; inset: 0; width: 100%; height: 100%; display: block; opacity: 0; }
  .out { position: absolute; left: 50%; top: 84%; margin: 0; opacity: 0; font: italic 400 clamp(2rem, 5.4vw, 4.6rem)/1.05 var(--font-editorial, Georgia, serif); color: #fff3ee; text-shadow: 0 2px 30px #000a; white-space: nowrap; pointer-events: none; }
</style>
