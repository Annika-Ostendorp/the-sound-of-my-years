<script>
  import ShapeGlow from '../../hardware/ShapeGlow.svelte';
  // WORLD 02 · Kapitel 3: Seasons — ein Röhrenverstärker mit Season-Knopf. Die 24 Balken sind die Stunden des Tages (Ø Minuten pro Stunde in dieser Jahreszeit),
  // die zwölf Pads darunter die Monate. Datenbasis: rhythm_extras.json (music-only, volle Jahre 2020–2025).
  import { onMount } from 'svelte';
  import '../../shared/world.css';
  import ChapterMark from '../../shared/ChapterMark.svelte';
  import { cinematicReveal } from '../../../motion/cinematicReveal.js';
  import { extras } from '../../shared/data.js';

  const SEASONS = [
    { id: 'winter', label: 'Winter', months: [12, 1, 2], c: '#9ad0ff', ang: -135 },
    { id: 'spring', label: 'Spring', months: [3, 4, 5], c: '#F660B9', ang: -45 },
    { id: 'summer', label: 'Summer', months: [6, 7, 8], c: '#FFD0A8', ang: 45 },
    { id: 'autumn', label: 'Autumn', months: [9, 10, 11], c: '#FF945A', ang: 135 }
  ];
  let si = $state(2);
  const cur = $derived(SEASONS[si]);
  const hrs = $derived(extras.seasonHours[cur.id]);
  const vmax = Math.max(...SEASONS.flatMap((s) => extras.seasonHours[s.id]));
  const total = (id) => extras.seasonHours[id].reduce((a, b) => a + b, 0);
  const peak = $derived(hrs.indexOf(Math.max(...hrs)));
  const late = (id) => extras.seasonHours[id].slice(22).reduce((a, b) => a + b, 0) + extras.seasonHours[id].slice(0, 3).reduce((a, b) => a + b, 0);
  const mp = extras.monthPulse, mmax = Math.max(...Object.values(mp));
  // Auswertung: Ø Minuten pro Tag je Jahreszeit (Mittel der drei Monate)
  const savg = SEASONS.map((x) => ({ ...x, avg: x.months.reduce((a, m) => a + mp[m], 0) / x.months.length }));
  const hiS = savg.reduce((a, b) => (b.avg > a.avg ? b : a)), loS = savg.reduce((a, b) => (b.avg < a.avg ? b : a));
  const gap = Math.round(((hiS.avg - loS.avg) / loS.avg) * 100);
  const MN = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const hh = (h) => String(h).padStart(2, '0') + ':00';
  const SEG = 16;
  let hv = $state(null);
  let armed = $state(false), host, knob, drag = false;
  let rot = $state(SEASONS[2].ang);
  $effect(() => { if (!drag) rot = cur.ang; });
  const angleOf = (e) => { const r = knob.getBoundingClientRect(); return (Math.atan2(e.clientY - (r.top + r.height / 2), e.clientX - (r.left + r.width / 2)) * 180) / Math.PI + 90; };
  function setFromAngle(a) {
    let best = 0, bd = 999;
    SEASONS.forEach((s, i) => { const d = Math.abs((((a - s.ang) % 360) + 540) % 360 - 180); if (d < bd) { bd = d; best = i; } });
    si = best;
  }
  const down = (e) => { drag = true; knob.setPointerCapture(e.pointerId); rot = angleOf(e); setFromAngle(rot); };
  const move = (e) => { if (!drag) return; rot = angleOf(e); setFromAngle(rot); };
  const up = () => { drag = false; rot = cur.ang; };
  const key = (e) => { if (e.key === 'ArrowRight' || e.key === 'ArrowUp') si = (si + 1) % 4; if (e.key === 'ArrowLeft' || e.key === 'ArrowDown') si = (si + 3) % 4; };
  onMount(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { armed = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { setTimeout(() => (armed = true), 300); io.disconnect(); } }, { threshold: 0.3 });
    io.observe(host); return () => io.disconnect();
  });
</script>

<section id="rhythm-seasons" class="sx tw-sec flat" style="--a1:#FFD0A8;--a2:#F660B9;--a3:#9ad0ff" bind:this={host}>
  <ShapeGlow shape="blobs" />
  <div class="vch">
    <div class="vch-head center">
      <div use:cinematicReveal><ChapterMark n={3} title="Seasons of listening" center /></div>
      <h3 class="vch-h" use:cinematicReveal>Do I listen more in some seasons <em>than in others?</em></h3>
      <p class="vch-sub" use:cinematicReveal>The year has a volume knob. <em>Turn it</em> to change the season, hover a bar to read its minutes.</p>
    </div>

    <div class="vch-split amp">
      <div class="plate" use:cinematicReveal={{ y: 40 }}>
        <p class="est">EST. 2018 · SEASON</p>
        <div class="kwrap">
          <div class="ticks" aria-hidden="true">{#each SEASONS as s, i}<span class="tk" class:on={i === si} style="--r:{s.ang}deg;--c:{s.c}"></span>{/each}</div>
          {#each SEASONS as s, i}<button type="button" class="sl" class:on={i === si} style="--r:{s.ang}deg;--c:{s.c}" onclick={() => (si = i)}>{s.label}</button>{/each}
          <div class="knob" bind:this={knob} role="slider" tabindex="0" aria-label="Season" aria-valuemin="0" aria-valuemax="3" aria-valuenow={si} aria-valuetext={cur.label}
            onpointerdown={down} onpointermove={move} onpointerup={up} onpointercancel={up} onkeydown={key} style="transform:rotate({rot}deg)"><i></i></div>
        </div>
      </div>

      <div class="eq" use:cinematicReveal={{ y: 40 }}>
        <div class="bars" style="--c:{cur.c}" role="group" tabindex="0" aria-label="Minutes per hour of the day. Use the left and right arrow keys to move between hours." onfocus={() => { if (hv === null) hv = peak; }} onblur={() => (hv = null)} onkeydown={(e) => { if (e.key === 'ArrowRight') { hv = Math.min(23, (hv ?? peak) + 1); e.preventDefault(); } else if (e.key === 'ArrowLeft') { hv = Math.max(0, (hv ?? peak) - 1); e.preventDefault(); } }}>
          {#each hrs as v, h}
            {@const lv = armed ? Math.round((v / vmax) * SEG) : 0}
            <div class="bc" class:pk={h === peak} class:hv={hv === h} role="img" aria-label="{hh(h)}: about {v.toFixed(1)} minutes" onpointerenter={() => (hv = h)} onpointerleave={() => (hv = null)}>
              {#if hv === h}<span class="tt">{hh(h)} · {v.toFixed(1)} min</span>{/if}
              <div class="stack">{#each Array(SEG) as _, k}<i class:on={k < lv} style="--k:{k};--d:{(k * 45) + h * 12}ms"></i>{/each}</div>
              <span class="hl" class:show={h % 3 === 0 || hv === h}>{String(h).padStart(2, '0')}</span>
            </div>
          {/each}
        </div>
        <div class="pads" role="group" aria-label="Months">
          {#each MN as m, i}
            {@const mm = i + 1}{@const inS = cur.months.includes(mm)}
            <div class="mpad" class:in={inS} style="--v:{(mp[mm] / mmax).toFixed(3)};--c:{cur.c}" title="{Math.round(mp[mm])} min per day"><b>{Math.round(mp[mm])}</b><span>{m}</span><u style="width:{(mp[mm]/mmax*100).toFixed(0)}%"></u></div>
          {/each}
        </div>
      </div>
    </div>
    <div class="lkey" style="--c:{cur.c};grid-column:1/-1;margin-top:1.2rem" aria-label="How to read the chart">
      <span class="lk"><span class="ic" aria-hidden="true">{#each [0,1,2,3] as n}<i style="height:{10 + n * 8}px;background:{cur.c}"></i>{/each}</span><span><b>Each bar is one hour</b> of the day,<br />taller = more music</span></span>
      <span class="lk"><span class="bx" aria-hidden="true"></span><span><b>Each box is one month</b> (minutes per day).<br />The coloured frame marks this season.</span></span>
    </div>
    <div class="rev" use:cinematicReveal={{ y: 30 }}>
      <p class="rev-h">{gap >= 10 ? `${hiS.label} is my loudest season.` : 'The seasons barely change how much I listen.'}</p>
      <div class="rev-grid" role="list" aria-label="Average minutes of music per day by season">
        {#each savg as x}
          <div class="rev-t" role="listitem" class:hi={x.id === hiS.id} style="--c:{x.c}">
            <span class="rev-l">{x.label}</span>
            <span class="rev-n">{Math.round(x.avg)}<small>min a day</small></span>
            <i class="rev-b"><u style="width:{((x.avg / hiS.avg) * 100).toFixed(0)}%"></u></i>
            <em class="rev-tag">{x.id === hiS.id ? 'loudest' : x.id === loS.id ? 'quietest' : ''}</em>
          </div>
        {/each}
      </div>
      <p class="rev-gap">{gap >= 10 ? `${gap} % more music a day in ${hiS.label} than in ${loS.label}` : `Only ${gap} % between ${loS.label} and ${hiS.label}`}</p>
    </div>
  </div>
</section>

<style>
  .amp { grid-template-columns: minmax(20rem, 34%) minmax(0, 1fr); }
  .plate { position: relative; display: grid; align-content: center; justify-items: center; gap: clamp(.8rem, 2vh, 1.6rem); padding: clamp(1rem, 2vw, 2.4rem); border-radius: 30px; background: linear-gradient(145deg, #1a1618, #0d0b0c); border: 1px solid rgba(255,255,255,.12); box-shadow: 0 50px 90px -40px #000, inset 0 1px 0 rgba(255,255,255,.14); }
  .plate::before { content: ''; position: absolute; inset: 1rem; border-radius: 22px; background: linear-gradient(135deg, #e7cf9a, #b8924d 45%, #d9b86f 70%, #9a7637); opacity: .95; }
  .plate > * { position: relative; }
  .est { margin: 0; font: 700 clamp(.85rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; color: #4b3a1a; }
  .kwrap { position: relative; width: clamp(15rem, min(26vw, 46vh), 30rem); aspect-ratio: 1; }
  .knob { position: absolute; inset: 24%; border-radius: 50%; cursor: grab; touch-action: none; background: conic-gradient(from 0deg, #2b2418, #4a3d24, #1b160d, #4a3d24, #2b2418); box-shadow: 0 14px 30px -6px #000a, inset 0 0 0 5px #2a2214, inset 0 0 0 7px rgba(255,255,255,.14); transition: transform .9s cubic-bezier(.3,1.3,.4,1); }
  .knob:active { cursor: grabbing; transition: none; } .knob:focus-visible { outline: 3px solid #fff; outline-offset: 6px; }
  .knob::after { content: ''; position: absolute; inset: 16%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #efd9a4, #a9843f 70%); box-shadow: inset 0 -6px 12px rgba(0,0,0,.3); }
  .knob i { position: absolute; left: 50%; top: 5%; width: 6%; height: 20%; margin-left: -3%; border-radius: 99px; background: #ff3b30; box-shadow: 0 0 10px #ff3b30; z-index: 2; }
  .tk { position: absolute; inset: 0; transform: rotate(var(--r)); }
  .tk::before { content: ''; position: absolute; left: 50%; top: 15%; width: 5px; height: 6%; margin-left: -2.5px; border-radius: 3px; background: rgba(60,40,10,.55); transition: background .3s, box-shadow .3s; }
  .tk.on::before { background: #ff3b30; box-shadow: 0 0 12px #ff3b30; }
  .ticks { position: absolute; inset: 0; }
  .sl { all: unset; cursor: pointer; position: absolute; left: 50%; top: 50%; transform: rotate(var(--r)) translateY(-760%) rotate(calc(var(--r) * -1)) translate(-50%, -50%); font: 800 clamp(.85rem, .9vw, .95rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .06em; text-transform: uppercase; color: #4b3a1a; padding: .2rem .5rem; border-radius: 8px; transition: color .3s, transform .3s; white-space: nowrap; }
  .sl.on { color: #1b1005; text-shadow: 0 0 .5px #000; } .sl:hover { color: #1b1005; } .sl:focus-visible { outline: 2px solid #000; }
  .read { display: grid; gap: .25rem; text-align: center; font: 600 clamp(.95rem, 1.1vw, 1.3rem)/1.35 var(--font-body, 'DM Sans', sans-serif); color: #2b200c; } .read b { font: 800 clamp(1.6rem, min(2.4vw, 4vh), 3rem) var(--font-family, 'Syne', sans-serif); -webkit-text-stroke: 1px #2b200c; paint-order: stroke fill; } .read em { font-style: normal; font-weight: 800; color: #1b1005; }
  .eq { display: grid; grid-template-rows: 1fr auto auto auto; gap: clamp(.5rem, 1.2vh, 1rem); padding: clamp(1rem, 1.8vw, 2.2rem); border-radius: 30px; background: #0b0713; border: 1px solid rgba(255,255,255,.1); min-height: 0; }
  .bars { display: grid; grid-template-columns: repeat(24, minmax(0, 1fr)); gap: clamp(3px, .5vw, 10px); min-height: 14rem; }
  .bc { position: relative; display: grid; grid-template-rows: 1fr auto; gap: .4rem; min-height: 0; } .stack { display: flex; flex-direction: column-reverse; gap: 3px; }
  .stack i { flex: 1; border-radius: 4px; background: #1c1530; transition: background .7s, box-shadow .7s; transition-delay: var(--d); }
  .stack i.on { background: color-mix(in oklab, var(--c) calc(55% + var(--k) * 3%), #ffffff 0%); box-shadow: 0 0 12px color-mix(in oklab, var(--c) 70%, transparent); }
  .bars:focus-visible { outline: 2px solid #FFC79A; outline-offset: 6px; border-radius: 8px; }
  .bc.pk .stack i.on:last-of-type { background: #fff; }
  .hl { text-align: center; font: 700 clamp(.8rem, .9vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: transparent; letter-spacing: .06em; } .hl.show { color: #CDB5D2; }
  .cap { margin: 0; font: 500 clamp(.85rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; }
  .pads { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); gap: clamp(.3rem, .6vw, .8rem); }
    .mpad { position: relative; display: grid; place-items: center; gap: .1rem; padding: clamp(.5rem, 1.2vh, 1rem) .2rem clamp(.7rem, 1.6vh, 1.2rem); border-radius: 14px; background: #08060d; border: 2px solid rgba(255,255,255,.1); transition: border-color .3s, box-shadow .3s; }
  .mpad u { position: absolute; left: 10%; bottom: 6px; height: 3px; border-radius: 3px; background: rgba(205,181,210,.55); max-width: 80%; }
  .mpad { min-width: 0; overflow: hidden; } .mpad b { font: 800 clamp(.8rem, min(1.05vw, 2.2vh), 1.3rem) var(--font-family, 'Syne', sans-serif); color: #fff; } .mpad span { font: 700 clamp(.85rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-transform: uppercase; color: #F3D9EE; }
  .mpad.in { border-color: var(--c); box-shadow: 0 0 22px -2px var(--c); }
  .cap b { color: #FFE0C8; } .fr { color: #FFE0C8; border-bottom: 2px solid var(--c); }
  @media (max-width: 1000px) { .amp { grid-template-columns: 1fr; } .pads { grid-template-columns: repeat(6, 1fr); } }
  @media (prefers-reduced-motion: reduce) { .knob, .stack i { transition: none; } }
  .tt { position: absolute; bottom: calc(100% + .4rem); left: 50%; transform: translateX(-50%); z-index: 5; white-space: nowrap; padding: .35rem .7rem; border-radius: 10px; background: #08060d; border: 1.5px solid var(--c); color: #fff; font: 700 .9rem var(--font-body, 'DM Sans', sans-serif); pointer-events: none; }
  .bc.hv .stack i.on { filter: brightness(1.25); } .bc { cursor: default; }
  .sx .vch { padding-top: clamp(3.4rem, 6vh, 5rem); padding-bottom: clamp(4rem, 9vh, 7rem); gap: clamp(1.2rem, 2.4vh, 2rem); }
  .rev { margin: clamp(2.5rem, 7vh, 4.5rem) auto 0; width: min(100%, 64rem); display: grid; gap: 1.6rem; justify-items: center; }
  .rev-h { margin: 0; text-align: center; font: 650 clamp(2.2rem, min(4.2vw, 7vh), 4.2rem)/1.04 var(--font-family, 'Syne', sans-serif); letter-spacing: -.05em; color: #FFF3EE; }
  .rev-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: clamp(.7rem, 1.4vw, 1.4rem); width: 100%; }
  .rev-t { display: grid; gap: .5rem; justify-items: start; padding: 1.1rem 1.2rem 1rem; border-radius: 18px; background: #08060d; border: 2px solid color-mix(in oklab, var(--c) 45%, transparent); }
  .rev-t.hi { border-color: var(--c); box-shadow: 0 0 28px -6px var(--c); }
  .rev-l { font: 700 .85rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #E7D2E4; }
  .rev-n { font: 650 clamp(2.2rem, 3.4vw, 3.6rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.05em; color: #FFF3EE; display: inline-flex; align-items: baseline; gap: .5rem; } .rev-n small { font: 500 .9rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: 0; color: #CDB5D2; }
  .rev-b { display: block; width: 100%; height: 6px; border-radius: 6px; background: rgba(255,255,255,.1); overflow: hidden; } .rev-b u { display: block; height: 100%; background: var(--c); border-radius: 6px; }
  .rev-tag { font: 700 .85rem var(--font-body, 'DM Sans', sans-serif); font-style: normal; letter-spacing: .12em; text-transform: uppercase; color: var(--c); min-height: 1.1em; }
  .rev-gap { margin: 0; font: 500 1.05rem var(--font-body, 'DM Sans', sans-serif); color: #D9C3DF; text-align: center; }
</style>
