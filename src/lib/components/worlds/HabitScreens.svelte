<script>
  // WORLD 07 · Kapitel 2: Fünf Gewohnheiten, je ein Screen. Pro Gewohnheit eine große Zahl und genau eine Grafik.
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { sessions, nameOf, imgOf, fmt, pct } from './data.js';
  const META = {
    wanderer: { name: 'The wanderer', chart: 'dur', over: 'How long do these sessions run?', c: '#9ad0ff' },
    quick: { name: 'Quick visit', chart: 'hour', over: 'When do I drop in for a minute?', c: '#FFD0A8' },
    steady: { name: 'Steady', chart: 'art', over: 'How many artists fit in?', c: '#C39BFF' },
    loop: { name: 'The loop', chart: 'trk', over: 'Which songs open a loop session?', c: '#F660B9' },
    focus: { name: 'One-artist evening', chart: 'who', over: 'Who gets a whole evening?', c: '#FF945A' }
  };
  const order = Object.entries(sessions.patterns).sort((a, b) => b[1].count - a[1].count).map(([k, v]) => ({ k, ...v, ...META[k], d: sessions.byPattern[k] }));
  const binL = (b) => (b.maxMinutes >= 1440 ? `${b.minMinutes}+` : `${b.minMinutes}–${b.maxMinutes}`);
  const durL = sessions.distributions.durationBins.map(binL);
  const artL = sessions.distributions.artistCountBins.map((b, i, a) => (i === a.length - 1 ? `${b.artistCount}+` : String(b.artistCount)));
  const series = (h) => h.chart === 'dur' ? { v: h.d.durationBins, l: durL, u: 'min' } : h.chart === 'hour' ? { v: h.d.hourlySessionStarts, l: h.d.hourlySessionStarts.map((_, i) => (i % 6 === 0 ? String(i).padStart(2, '0') : '')), u: 'h', full: h.d.hourlySessionStarts.map((_, i) => `${String(i).padStart(2, '0')}:00`) } : { v: h.d.artistCountBins, l: artL, u: '' };
  let hv = $state({ k: '', i: -1 });
  // Regler: sobald er im Bild ist, dreht er mit leichtem Nachschwingen von 0 auf seinen Wert, die Prozentzahl zählt mit; beim Verlassen springt er zurück und läuft beim nächsten Mal wieder.
  function sweep(node, share) {
    const b = node.querySelector('b'), final = b.textContent, target = Math.max(share, .02) * 270;
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    let raf = 0;
    const set = (v, done) => { node.style.setProperty('--p', (target * Math.max(0, v)).toFixed(2) + 'deg'); b.textContent = done ? final : Math.round(Math.max(0, Math.min(1.08, v)) * share * 100) + '%'; };
    const run = () => { cancelAnimationFrame(raf); const t0 = performance.now(), D = 3000; const f = (now) => { const t = Math.min(1, (now - t0) / D); set(1 - Math.exp(-2.6 * t) * Math.cos(7.5 * t), t >= 1); if (t < 1) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
    set(0, false);
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) run(); else { cancelAnimationFrame(raf); set(0, false); } }, { threshold: .6 }); io.observe(node);
    return { destroy() { cancelAnimationFrame(raf); io.disconnect(); } };
  }
</script>

<div class="hs">
  {#each order as h, n (h.k)}
    {@const se = h.chart === 'dur' || h.chart === 'hour' || h.chart === 'art' ? series(h) : null}
    {@const mx = se ? Math.max(1, ...se.v) : 1}
    <section class="scr" style="--c:{h.c};--p:{Math.max(h.share, .02) * 270}deg" aria-label={h.name}>
      <div class="lft" use:cinematicReveal>
        <p class="no">Habit {n + 1} of 5</p>
        <div class="knob" role="img" aria-label="{pct(h.share, 0)} of all sessions" use:sweep={h.share}><i></i><b>{pct(h.share, 0)}</b></div>
        <h4>{h.name}</h4>
        <p class="ds">{h.description}</p>
      </div>
      <div class="rgt panel" use:cinematicReveal={{ y: 40 }}>
        <div class="onair"><span class="lamp on" aria-hidden="true"></span><b>ON AIR</b><span class="ttl">{h.name}</span><i>{fmt(h.count)} sessions · median {h.d.medianMinutes} min</i></div>
        <p class="ov">{h.over}</p>
        {#if se}
          <div class="led" role="group" aria-label={h.over}>
            {#each se.v as v, i}
              <div class="bw" class:pk={v === mx} role="presentation" onmouseenter={() => (hv = { k: h.k, i })} onmouseleave={() => (hv = { k: '', i: -1 })}><i style="--h:{Math.max(3, (v / mx) * 100)}%"></i><span>{se.l[i]}</span></div>
            {/each}
          </div>
          <p class="rd" aria-live="polite">{#if hv.k === h.k && hv.i >= 0}{se.full ? se.full[hv.i] : se.l[hv.i] + (se.u ? ' ' + se.u : ' artists')}: {fmt(se.v[hv.i])} sessions{:else}Hover a column for its number.{/if}</p>
        {:else if h.chart === 'trk'}
          {@const tm = Math.max(...h.d.startersTracks.slice(0, 5).map((x) => x[2]))}
          <ol class="hl">{#each h.d.startersTracks.slice(0, 5) as [t, a, c], i}<li><span class="t"><b>{t}</b><small>{nameOf(a)}</small></span><span class="hb" style="--w:{(c / tm) * 100}%"><i></i></span><span class="v">{c}×</span></li>{/each}</ol>
        {:else}
          <div class="who">{#each h.d.startersArtists.slice(0, 5) as [id, c]}<span><span class="ring"><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(4rem, 7vw, 7.5rem)" /></span><b>{nameOf(id)}</b><small>{c} sessions</small></span>{/each}</div>
        {/if}
      </div>
    </section>
  {/each}
</div>

<style>
  .hs { display: grid; }
  .scr { min-height: min(86svh, 52rem); display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 1.3fr); gap: clamp(1.5rem, 5vw, 6rem); align-items: center; padding: clamp(2rem, 6vh, 5rem) 0; border-top: 1px solid rgba(154,208,255,.14); } .scr:first-child { border-top: 0; }
  .lft { display: grid; justify-items: start; gap: .4rem; }
  .no { margin: 0 0 .6rem; font: 700 .72rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; color: #9aa7cf; }
  .knob { position: relative; width: clamp(10rem, 18vw, 17rem); aspect-ratio: 1; border-radius: 50%; display: grid; place-items: center; background: conic-gradient(from -135deg, var(--c) var(--p), rgba(255,255,255,.12) 0 270deg, transparent 0); filter: drop-shadow(0 0 18px color-mix(in oklab, var(--c) 45%, transparent)); }
  .knob::before { content: ''; position: absolute; inset: 11%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #5a5266, #1a1620 62%, #050407); box-shadow: 0 10px 24px #000a, inset 0 2px 0 rgba(255,255,255,.3); }
  .knob i { position: absolute; left: 50%; top: 11%; width: 5px; height: 26%; margin-left: -2.5px; background: #fff; border-radius: 3px; transform-origin: 50% 146%; transform: rotate(calc(var(--p) - 135deg)); box-shadow: 0 0 10px var(--c); z-index: 1; }
  .knob b { position: relative; z-index: 2; margin-top: 30%; font: 800 clamp(2.2rem, 4.6vw, 4.6rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #fff; }
  h4 { margin: 1rem 0 .2rem; font: 400 clamp(1.8rem, 3.2vw, 3.6rem)/1.05 var(--font-editorial, 'Instrument Serif', serif); color: #fff; }
  .ds { margin: 0; max-width: 24rem; font: 500 clamp(.95rem, 1.15vw, 1.3rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #b9c6e8; }
  .panel { padding: clamp(1rem, 2vw, 1.8rem); border-radius: 18px; background: #06040f; box-shadow: inset 0 0 0 1px rgba(255,255,255,.1), 0 30px 60px -30px #000; }
  .onair { display: flex; align-items: center; gap: .9rem; flex-wrap: wrap; padding-bottom: .9rem; border-bottom: 1px solid rgba(255,255,255,.08); }
  .lamp { width: 1.1rem; aspect-ratio: 1; border-radius: 50%; background: #ff3b52; box-shadow: 0 0 16px 4px #ff3b52, inset 0 0 0 2px #000; }
  .onair b { font: 800 clamp(.85rem, 1vw, 1.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .24em; color: #ff6b7d; } .ttl { font: 400 clamp(1.3rem, 1.8vw, 2.2rem) var(--font-editorial, 'Instrument Serif', serif); font-style: italic; color: #fff; } .onair i { margin-left: auto; font: 500 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #9ad0ff; }
  .ov { margin: 1rem 0 .4rem; font: 700 .76rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: var(--c); }
  .led { display: flex; align-items: flex-end; gap: clamp(3px, .6vw, 9px); height: clamp(13rem, 32vh, 22rem); padding-bottom: 1.8rem; }
  .bw { position: relative; flex: 1; height: 100%; display: flex; align-items: flex-end; min-width: 0; cursor: crosshair; }
  .bw i { display: block; width: 100%; height: var(--h); border-radius: 3px; background: repeating-linear-gradient(to top, var(--c) 0 .5rem, transparent .5rem .68rem); filter: drop-shadow(0 0 6px color-mix(in oklab, var(--c) 60%, transparent)); opacity: .62; transition: opacity .2s, filter .2s; } .bw.pk i, .bw:hover i { opacity: 1; filter: drop-shadow(0 0 10px var(--c)) brightness(1.2); }
  .bw span { position: absolute; bottom: -1.7rem; left: 50%; translate: -50% 0; font: 600 clamp(.65rem, .8vw, .9rem) var(--font-body, 'DM Sans', sans-serif); color: #9aa7cf; white-space: nowrap; }
  .rd { margin: .4rem 0 0; min-height: 1.4em; font: 500 clamp(.9rem, 1.1vw, 1.2rem) 'Courier New', ui-monospace, monospace; color: #9ad0ff; }
  .hl { list-style: none; margin: .4rem 0 0; padding: 0; display: grid; gap: .5rem; } .hl li { display: grid; grid-template-columns: minmax(8rem, 1.1fr) 1.4fr auto; align-items: center; gap: 1rem; } .hl .t b { display: block; font: 700 clamp(.95rem, 1.3vw, 1.5rem)/1.1 var(--font-family, 'Syne', sans-serif); color: #fff; } .hl small { font: 500 clamp(.8rem, .95vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #b9c6e8; }
  .hb { display: block; height: 1.3rem; } .hb i { display: block; width: var(--w); height: 100%; border-radius: 3px; background: repeating-linear-gradient(to right, var(--c) 0 .5rem, transparent .5rem .68rem); filter: drop-shadow(0 0 6px color-mix(in oklab, var(--c) 60%, transparent)); } .hl .v { font: 800 clamp(1.1rem, 1.6vw, 1.9rem) var(--font-family, 'Syne', sans-serif); color: #fff; }
  .who { display: flex; flex-wrap: wrap; gap: clamp(1rem, 2vw, 2rem); margin-top: .6rem; } .who > span { display: grid; justify-items: center; gap: .3rem; text-align: center; } .ring { display: block; padding: 4px; border-radius: 50%; background: conic-gradient(from 200deg, #f4f4f4, #8e8e8e, #fafafa, #747474, #ededed, #9a9a9a, #f4f4f4); box-shadow: 0 0 20px -4px var(--c); } .who b { font: 700 clamp(.9rem, 1.1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .who small { font: 600 clamp(.8rem, .95vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: var(--c); }
  @media (max-width: 800px) { .scr { grid-template-columns: 1fr; min-height: auto; } }
</style>
