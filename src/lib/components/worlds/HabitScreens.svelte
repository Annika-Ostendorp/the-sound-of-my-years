<script>
  // WORLD 07 · Kapitel 2: Fünf Gewohnheiten, je ein Screen. Pro Gewohnheit eine große Zahl und genau eine Grafik.
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { sessions, nameOf, imgOf, fmt, pct } from './data.js';
  const META = {
    wanderer: { name: 'The wanderer', chart: 'dur', over: 'How long do these sessions run?', c: '#A29BF0' },
    quick: { name: 'Quick visit', chart: 'hour', over: 'When do I drop in for a minute?', c: '#A29BF0' },
    steady: { name: 'Steady', chart: 'art', over: 'How many artists fit in?', c: '#A29BF0' },
    loop: { name: 'The loop', chart: 'trk', over: 'Which songs open a loop session?', c: '#A29BF0' },
    focus: { name: 'One-artist evening', chart: 'who', over: 'Who gets a whole evening?', c: '#A29BF0' }
  };
  const order = Object.entries(sessions.patterns).sort((a, b) => b[1].count - a[1].count).map(([k, v]) => ({ k, ...v, ...META[k], d: sessions.byPattern[k] }));
  const binL = (b) => (b.maxMinutes >= 1440 ? `${b.minMinutes}+` : `${b.minMinutes}–${b.maxMinutes}`);
  const durL = sessions.distributions.durationBins.map(binL);
  const artL = sessions.distributions.artistCountBins.map((b, i, a) => (i === a.length - 1 ? `${b.artistCount}+` : String(b.artistCount)));
  const series = (h) => h.chart === 'dur' ? { v: h.d.durationBins, l: durL, u: 'min' } : h.chart === 'hour' ? { v: h.d.hourlySessionStarts, l: h.d.hourlySessionStarts.map((_, i) => (i % 6 === 0 ? String(i).padStart(2, '0') : '')), u: 'h', full: h.d.hourlySessionStarts.map((_, i) => `${String(i).padStart(2, '0')}:00`) } : { v: h.d.artistCountBins, l: artL, u: '' };
  let hv = $state({ k: '', i: -1 });
</script>

<div class="hs">
  {#each order as h, n (h.k)}
    {@const se = h.chart === 'dur' || h.chart === 'hour' || h.chart === 'art' ? series(h) : null}
    {@const mx = se ? Math.max(1, ...se.v) : 1}
    <section class="scr" aria-label={h.name}>
      <div class="lft" use:cinematicReveal>
        <p class="no">Habit {n + 1} of 5</p>
        <h4>{h.name}</h4>
        <p class="bg">{pct(h.share, 0)}<small> of my sessions</small></p>
        <i class="bar"><b style="width:{Math.max(2, h.share * 100)}%"></b></i>
        <p class="ds">{h.description}</p>
      </div>
      <div class="rgt" use:cinematicReveal={{ y: 40 }}>
        <p class="hd"><span>{h.over}</span><small>{fmt(h.count)} sessions · median {h.d.medianMinutes} min</small></p>
        {#if se}
          <div class="cols" role="group" aria-label={h.over}>
            {#each se.v as v, i}
              <div class="bw" class:pk={v === mx} role="presentation" onmouseenter={() => (hv = { k: h.k, i })} onmouseleave={() => (hv = { k: '', i: -1 })}><i style="--h:{Math.max(3, (v / mx) * 100)}%"></i><span>{se.l[i]}</span></div>
            {/each}
          </div>
          <p class="rd" aria-live="polite">{#if hv.k === h.k && hv.i >= 0}{se.full ? se.full[hv.i] : se.l[hv.i] + (se.u ? ' ' + se.u : ' artists')}: {fmt(se.v[hv.i])} sessions{:else}Hover a column for its number.{/if}</p>
        {:else if h.chart === 'trk'}
          {@const tm = Math.max(...h.d.startersTracks.slice(0, 5).map((x) => x[2]))}
          <ol class="hl">{#each h.d.startersTracks.slice(0, 5) as [t, a, c]}<li><span class="t"><b>{t}</b><small>{nameOf(a)}</small></span><span class="hb" style="--w:{(c / tm) * 100}%"><i></i></span><span class="v">{c}×</span></li>{/each}</ol>
        {:else}
          <div class="who">{#each h.d.startersArtists.slice(0, 5) as [id, c]}<span><span class="ring"><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(4rem, 7vw, 7.5rem)" /></span><b>{nameOf(id)}</b><small>{c} sessions</small></span>{/each}</div>
        {/if}
      </div>
    </section>
  {/each}
</div>

<style>
  .hs { display: grid; }
  .scr { min-height: min(78svh, 46rem); display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 1.3fr); gap: clamp(1.5rem, 5vw, 6rem); align-items: center; padding: clamp(2rem, 6vh, 4.5rem) 0; border-top: 1px solid rgba(154,208,255,.14); } .scr:first-child { border-top: 0; }
  .lft { display: grid; justify-items: start; gap: 1.5svh; }
  .lft p, .lft h4 { margin: 0; }
  .no { font: 700 .78rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; color: #A29BF0; }
  h4 { font: 650 clamp(1.8rem, 3.2vw, 3.6rem)/1.05 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #FFF3EE; }
  .bg { font: 700 clamp(3rem, 7vw, 6.4rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; font-variant-numeric: tabular-nums; color: #FFF3EE; } .bg small { font: 600 .27em var(--font-body, 'DM Sans', sans-serif); opacity: .75; letter-spacing: 0; }
  .bar { display: block; width: min(100%, 24rem); height: .8rem; border-radius: 1rem; background: rgba(255,255,255,.12); overflow: hidden; } .bar b { display: block; height: 100%; border-radius: 1rem; background: linear-gradient(90deg, #A29BF0, #D4CFFF); box-shadow: 0 0 1.4rem rgba(154,208,255,.5); }
  .ds { max-width: 26rem; font: 500 clamp(1rem, 1.2vw, 1.35rem)/1.45 var(--font-body, 'DM Sans', sans-serif); color: #D9D4F2; }
  .rgt { display: grid; gap: 1.2rem; }
  .hd { margin: 0; display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: .4rem 1.5rem; padding-bottom: 1.2rem; border-bottom: 1px solid rgba(255,255,255,.18); }
  .hd span { font: 700 clamp(.8rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #A29BF0; } .hd small { font: 500 clamp(.9rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #D9D4F2; }
  .cols { display: flex; align-items: flex-end; gap: clamp(4px, .8vw, 12px); height: clamp(13rem, 32vh, 22rem); padding-bottom: 2rem; }
  .bw { position: relative; flex: 1; height: 100%; display: flex; align-items: flex-end; min-width: 0; cursor: default; }
  .bw i { display: block; width: 100%; height: var(--h); border-radius: .5rem .5rem .2rem .2rem; background: linear-gradient(180deg, #D4CFFF, #A29BF0); opacity: .5; transition: opacity .2s, filter .2s; } .bw.pk i, .bw:hover i { opacity: 1; filter: drop-shadow(0 0 .8rem rgba(154,208,255,.6)); }
  .bw span { position: absolute; bottom: -1.8rem; left: 50%; translate: -50% 0; font: 600 clamp(.7rem, .85vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #CFCBEA; white-space: nowrap; }
  .rd { margin: 0; min-height: 1.4em; font: 500 clamp(.95rem, 1.1vw, 1.25rem) var(--font-body, 'DM Sans', sans-serif); color: #D9D4F2; }
  .hl { list-style: none; margin: 0; padding: 0; display: grid; gap: 1.6rem; } .hl li { display: grid; grid-template-columns: minmax(8rem, 1.1fr) 1.4fr auto; align-items: center; gap: 1.4rem; } .hl .t { display: grid; gap: .3rem; } .hl .t b { font: 700 clamp(1rem, 1.3vw, 1.5rem)/1.1 var(--font-body, 'DM Sans', sans-serif); color: #fff; } .hl small { font: 500 clamp(.85rem, .95vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #CFCBEA; }
  .hb { display: block; height: 1rem; border-radius: 1rem; background: rgba(255,255,255,.1); overflow: hidden; } .hb i { display: block; width: var(--w); height: 100%; border-radius: 1rem; background: linear-gradient(90deg, #A29BF0, #D4CFFF); } .hl .v { font: 700 clamp(1.1rem, 1.6vw, 1.9rem) var(--font-family, 'Syne', sans-serif); color: #fff; font-variant-numeric: tabular-nums; }
  .who { display: flex; flex-wrap: wrap; gap: clamp(1.4rem, 2.4vw, 2.6rem); } .who > span { display: grid; justify-items: center; gap: .5rem; text-align: center; } .ring { display: block; padding: 3px; border-radius: 50%; background: linear-gradient(135deg, #A29BF0, #D4CFFF); } .who b { font: 700 clamp(.95rem, 1.1vw, 1.25rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .who small { font: 600 clamp(.85rem, .95vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #A29BF0; }
  @media (max-width: 800px) { .scr { grid-template-columns: 1fr; min-height: auto; } }
</style>
