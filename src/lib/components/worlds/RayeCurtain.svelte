<script>
  import Ti from '../hardware/Ti.svelte';
  // RAYE · Kapitel 1: Die Monatsleiste: Summen der drei Alben zählen mit, bis zum gewählten Monat.
  // die drei Alben stehen im Dunkeln dahinter und werden vom Scheinwerfer genau so hell, wie ich sie in diesem Monat gehört habe.
  import { onDestroy } from 'svelte';
  import { fmt, monthLabel } from './data.js';
  let { months, rows, albums, minis = [], found, quiet } = $props();
  const n = months.length;
  const maxT = Math.max(...rows.map((r) => r.t));
  const maxA = Object.fromEntries(albums.map((a) => [a.k, Math.max(...rows.map((r) => r[a.k]))]));
  const COL = { blues: '#E4405F', symphony: '#E9B96A', hope: '#F6E7CF', other: '#b9788a' };
  const dom = (r) => ['blues', 'symphony', 'hope', 'other'].reduce((b, k) => (r[k] > r[b] ? k : b), 'other');
  const relIdx = (a) => months.indexOf(a.release.slice(0, 7));
  let cur = $state(n - 1), playing = $state(false), raf = 0;
  const row = $derived(rows[cur]);
  const dry = $derived(row.t < 2);
  const items = [
    ...albums.map((a) => ({ id: a.k, name: a.short === 'Blues' ? 'My 21st Century Blues' : a.short === 'Hope' ? 'This Music May Contain Hope' : 'My 21st Century Symphony', type: a.k === 'symphony' ? 'Live album' : 'Album', cover: a.cover, rel: relIdx(a), col: COL[a.k], date: a.release, out: 'not out yet', mo: (r) => r[a.k] })),
    ...minis.map((m) => ({ id: m.k, name: m.name, type: m.type, cover: m.cover, rel: m.relIdx, col: '#e9b0c0', date: m.date, out: 'not played yet', mo: (r) => r.mini?.[m.k] ?? 0 }))
  ].sort((p, q) => p.date.localeCompare(q.date));
  const mval = (it) => it.mo(row);
  const cumOf = (it) => rows.slice(0, cur + 1).reduce((x, r) => x + it.mo(r), 0);
  const maxm = $derived(Math.max(1, ...items.map(mval)));
  const lead = $derived(dry ? -1 : items.reduce((b, it, i) => (mval(it) > mval(items[b]) ? i : b), 0));
  const released = $derived(albums.find((a) => relIdx(a) === cur));
  function stop() { cancelAnimationFrame(raf); playing = false; }
  function play() {
    stop(); cur = 0; playing = true; let last = performance.now(), acc = 0;
    const step = (t) => { acc += t - last; last = t; while (acc >= 200 && cur < n - 1) { cur++; acc -= 200; } if (cur >= n - 1) { playing = false; return; } raf = requestAnimationFrame(step); };
    raf = requestAnimationFrame(step);
  }
  const pick = (i) => { stop(); cur = i; };
  const key = (e) => { if (e.key === 'ArrowRight') { e.preventDefault(); pick(Math.min(n - 1, cur + 1)); } if (e.key === 'ArrowLeft') { e.preventDefault(); pick(Math.max(0, cur - 1)); } };
  let down = false;
  onDestroy(stop);
</script>

<div class="rc2">
  <div class="stage" aria-label="Releases, the one I played most this month is in the spotlight">
    {#each items as it, i}
      {@const m = mval(it)}
      <figure class="al" class:off={it.rel > cur} class:lead={i === lead} style="--c:{it.col};--w:{it.rel > cur ? 0.5 : 0.7 + 2.3 * (m / maxm)}">
        <span class="cv">{#if it.cover}<img src={it.cover} alt="Cover of {it.name}" />{:else}<em>{it.name}</em>{/if}</span>
        <figcaption><b>{it.type}</b><span class="nm">{it.name}</span><span class="n">{fmt(cumOf(it))}<small> min</small></span><span class="st">{it.rel > cur ? it.out : m >= 1 ? fmt(m) + ' this month' : 'resting'}</span></figcaption>
      </figure>
    {/each}
  </div>

  <div class="read" aria-live="polite">
    <p class="mon">{monthLabel(months[cur])}</p>
    <p class="big">{#if dry}No RAYE this month.{:else}<b>{fmt(row.t)}</b> min of RAYE this month{/if}</p>
    <p class="sub">{#if released}★ {released.name} came out this month.{:else if dry}Nothing of her this month.{:else}Totals count up as the months pass.{/if}</p>
    <button class="play" onclick={play} disabled={playing}>{#if playing}playing…{:else}<Ti kind="play" size=".9em" /> Play from the start{/if}</button>
  </div>

  <div class="scrub" role="group" aria-label="Months from {monthLabel(months[0])} to {monthLabel(months[n - 1])}" tabindex="0" onkeydown={key} onpointerdown={() => (down = true)} onpointerup={() => (down = false)} onpointerleave={() => (down = false)}>
    {#each albums as a}{@const i = relIdx(a)}{#if i >= 0}<span class="pin" style="left:{((i + 0.5) / n) * 100}%;--c:{COL[a.k]}" aria-hidden="true"><b>{a.short}</b></span>{/if}{/each}
    <div class="cols">
      {#each rows as r, i}
        <button class="mo" class:on={i === cur} tabindex="-1" style="--h:{r.t < 2 ? 3 : Math.max(8, Math.sqrt(r.t / maxT) * 100)}%;--c:{COL[dom(r)]}" aria-label="{monthLabel(months[i])}: {fmt(r.t)} minutes" onmouseenter={() => pick(i)} onfocus={() => pick(i)} onclick={() => pick(i)} onpointermove={() => down && pick(i)}><i></i></button>
      {/each}
    </div>
    <div class="yrs" aria-hidden="true">{#each months as m, i}{#if m.endsWith('-01')}<span style="left:{((i + 0.5) / n) * 100}%">{m.slice(0, 4)}</span>{/if}{/each}</div>
    <p class="dryn" style="width:{(found / n) * 100}%" aria-hidden="true">{quiet} months. The albums were out. I was not listening yet.</p>
  </div>
</div>

<style>
  .rc2 { display: grid; gap: clamp(1.2rem, 3vh, 2rem); }
  .stage { display: flex; align-items: flex-end; justify-content: center; gap: clamp(.6rem, 1.4vw, 1.6rem); padding: clamp(.5rem, 2vh, 1.5rem) 0; min-height: clamp(18rem, 42vh, 30rem); }
  .al { margin: 0; display: grid; gap: .45rem; justify-items: center; align-content: end; flex: var(--w) 1 0; min-width: 0; max-width: 19rem; transition: flex-grow .5s cubic-bezier(.3,.8,.3,1), opacity .4s, filter .4s; } .al.off { opacity: .28; filter: grayscale(.8); }
  .cv { display: block; width: 100%; aspect-ratio: 1; border-radius: 4px; overflow: hidden; background: color-mix(in oklab, var(--c) 30%, #1a0608); box-shadow: 0 18px 34px -16px #000; transition: box-shadow .5s, transform .5s; }
  .al.lead .cv { box-shadow: 0 0 0 2px #FFD9A0, 0 0 60px -4px var(--c), 0 26px 50px -16px #000; transform: translateY(-.4rem); }
  .cv img { width: 100%; height: 100%; object-fit: cover; display: block; } .cv em { display: grid; place-items: center; height: 100%; text-align: center; padding: .5rem; font: 400 clamp(.8rem, 1.2vw, 1.3rem)/1.05 var(--font-editorial, 'Instrument Serif', serif); color: #FFF3D8; background: linear-gradient(160deg, #3a0e1c, #12050c); }
  figcaption { display: grid; justify-items: center; gap: .1rem; text-align: center; font: 600 clamp(.6rem, .72vw, .85rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; width: 100%; } figcaption b { letter-spacing: .14em; text-transform: uppercase; color: var(--c); } .nm { font: 400 clamp(.85rem, 1.05vw, 1.2rem)/1.1 var(--font-editorial, 'Instrument Serif', serif); color: #FFF0DC; }
  .n { font: 700 clamp(1.1rem, 1.8vw, 2.2rem)/1 var(--font-family, 'Syne', sans-serif); color: #FFF0DC; letter-spacing: -.02em; font-variant-numeric: tabular-nums; } .n small { font: 600 .55em var(--font-body, 'DM Sans', sans-serif); opacity: .6; letter-spacing: 0; } .al.lead .n { color: #FFD9A0; } .st { font: 400 clamp(.8rem, .95vw, 1.1rem) var(--font-hand, 'Mansalva', cursive); color: #EBD7C2; min-height: 1.2em; }
  .read { display: grid; grid-template-columns: auto 1fr auto; align-items: baseline; gap: .4rem 1.6rem; }
  .read p { margin: 0; } .mon { font: 700 clamp(.9rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; text-transform: uppercase; color: #E9B96A; }
  .big { font: 400 clamp(1.6rem, 2.6vw, 3.2rem)/1.05 var(--font-editorial, 'Instrument Serif', serif); color: #FFF0DC; } .big b { font: 700 1.1em var(--font-family, 'Syne', sans-serif); color: #FFD9A0; letter-spacing: -.02em; }
  .sub { grid-column: 1 / 3; font: 400 clamp(1rem, 1.3vw, 1.5rem) var(--font-hand, 'Mansalva', cursive); color: #EBD7C2; min-height: 1.4em; }
  .play { grid-column: 3; grid-row: 1 / 3; align-self: center; cursor: pointer; padding: .7rem 1.4rem; border-radius: 999px; border: 1.5px solid rgba(233,185,106,.7); background: rgba(10,2,6,.7); color: #F6E7CF; font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .12em; text-transform: uppercase; } .play:hover:not(:disabled) { background: #E9B96A; color: #2a0510; } .play:disabled { opacity: .55; cursor: default; }
  .scrub { position: relative; padding-top: 1.8rem; outline: none; touch-action: none; user-select: none; } .scrub:focus-visible { outline: 2px solid #FFC79A; outline-offset: 6px; border-radius: 10px; }
  .cols { display: flex; align-items: stretch; height: clamp(4.2rem, 9vh, 6.4rem); border-bottom: 1px solid rgba(233,185,106,.35); }
  .mo { all: unset; cursor: pointer; flex: 1 1 0; min-width: 0; display: flex; align-items: flex-end; justify-content: center; } .mo i { display: block; width: 62%; height: var(--h); border-radius: 3px 3px 0 0; background: color-mix(in oklab, var(--c) 78%, #000); opacity: .6; transition: opacity .2s, filter .2s; } .mo:hover i { opacity: .9; } .mo.on i { opacity: 1; background: var(--c); filter: drop-shadow(0 0 8px var(--c)); } .mo.on { background: linear-gradient(180deg, transparent, rgba(255,230,190,.1)); }
  .pin { position: absolute; top: 0; translate: -50% 0; display: grid; justify-items: center; pointer-events: none; font: 700 .62rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: var(--c); } .pin::after { content: ''; width: 0; height: 0; border: .4rem solid transparent; border-top-color: var(--c); }
  .yrs { position: relative; height: 1.6rem; } .yrs span { position: absolute; top: .4rem; translate: -50% 0; font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #F3D9B8; }
  .dryn { margin: .2rem 0 0; box-sizing: border-box; padding-top: .3rem; border-top: 1.5px dashed rgba(235,215,194,.45); text-align: center; font: 400 clamp(.95rem, 1.2vw, 1.4rem)/1.15 var(--font-hand, 'Mansalva', cursive); color: #EBD7C2; }
  @media (max-width: 800px) { .read { grid-template-columns: 1fr; } .sub, .play { grid-column: 1; grid-row: auto; justify-self: start; } .stage { gap: .3rem; } .nm, .st { display: none; } .pin b { display: none; } }
  @media (prefers-reduced-motion: reduce) { .al { transition: none; } }
</style>
