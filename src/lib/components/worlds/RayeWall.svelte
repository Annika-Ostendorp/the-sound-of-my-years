<script>
  // RAYE · Kapitel 1: zwei Kachelwaende (Treemap). Jede Wand ist ein ganzer Monat meines Hoerens, die Flaeche einer Kachel = Anteil der Minuten.
  // Links der Monat vor RAYE, rechts ihr groesster Monat. In ihrer Kachel liegen ihre Alben. Hover/Fokus/Klick auf eine Kachel hebt denselben Kuenstler in beiden Waenden hervor.
  import { onMount } from 'svelte';
  import { eras, nameOf, imgOf, fmt } from './data.js';
  let { months, rows, albums, minis = [] } = $props();
  const W = 100, H = 62;
  const MOMENTS = [{ m: '2024-05', label: 'May 2024', note: 'before I found her' }, { m: '2026-03', label: 'March 2026', note: 'her biggest month' }];
  const ALBCOL = { blues: '#F25C6E', symphony: '#FFC25C', hope: '#FFF3E4', other: '#8FA6E8' };
  const ALBNAME = { blues: 'My 21st Century Blues', symphony: 'My 21st Century Symphony', hope: 'THIS MUSIC MAY CONTAIN HOPE', other: 'Everything else' };

  function squarify(items, x, y, w, h) {
    const out = []; const total = items.reduce((s, i) => s + i.v, 0); if (!total) return out;
    let rest = items.map((i) => ({ ...i, a: (i.v / total) * w * h }));
    while (rest.length) {
      const side = Math.min(w, h); let row = [rest[0]], sum = rest[0].a;
      const worst = (r, s) => { const mx = Math.max(...r.map((i) => i.a)), mn = Math.min(...r.map((i) => i.a)); return Math.max((side * side * mx) / (s * s), (s * s) / (side * side * mn)); };
      let i = 1;
      while (i < rest.length) { const nr = [...row, rest[i]], ns = sum + rest[i].a; if (worst(nr, ns) <= worst(row, sum)) { row = nr; sum = ns; i++; } else break; }
      const thick = sum / side; let off = 0;
      if (w >= h) { for (const it of row) { const hh = it.a / thick; out.push({ ...it, x, y: y + off, w: thick, h: hh }); off += hh; } x += thick; w -= thick; }
      else { for (const it of row) { const ww = it.a / thick; out.push({ ...it, x: x + off, y, w: ww, h: thick }); off += ww; } y += thick; h -= thick; }
      rest = rest.slice(row.length);
    }
    return out;
  }

  const walls = MOMENTS.map((mo) => {
    const E = eras.months.find((x) => x.month === mo.m), total = E.totalMinutes;
    const items = E.artistMinutes.map((a) => ({ id: a.artistId, v: a.minutes }));
    const rest = total - items.reduce((s, i) => s + i.v, 0);
    if (rest > 0) items.push({ id: 'rest', v: rest });
    items.sort((p, q) => q.v - p.v);
    const tiles = squarify(items, 0, 0, W, H);
    const raye = items.find((i) => i.id === 'raye')?.v ?? 0;
    const row = rows[months.indexOf(mo.m)] ?? {};
    const rt = tiles.find((t) => t.id === 'raye');
    const subs = rt ? squarify(['blues', 'symphony', 'hope', 'other'].map((k) => ({ id: k, v: row[k] || 0 })).filter((s) => s.v > 0).sort((p, q) => q.v - p.v), 0, 0, rt.w, rt.h).map((s) => ({ ...s, px: (s.x / rt.w) * 100, py: (s.y / rt.h) * 100, pw: (s.w / rt.w) * 100, ph: (s.h / rt.h) * 100 })) : [];
    return { ...mo, total, tiles, raye, subs, byId: Object.fromEntries(tiles.map((t) => [t.id, t])) };
  });
  const albOf = (k) => albums.find((a) => a.k === k);
  const label = (id) => (id === 'rest' ? 'Everyone else' : nameOf(id));
  let hid = $state('raye'), hsub = $state(null), shown = $state(false), root = $state(null);
  const pickT = (id) => { hid = id; hsub = null; };
  const info = $derived(walls.map((w) => { const t = w.byId[hid]; return t ? { min: t.v, per: Math.round((t.v / w.total) * 100) } : null; }));
  const subInfo = $derived(hsub ? walls.map((w) => { const s = w.subs.find((x) => x.id === hsub.id); return s ? Math.round(s.v) : 0; }) : null);
  onMount(() => { const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { shown = true; io.disconnect(); } }, { threshold: 0.3 }); io.observe(root); return () => io.disconnect(); });
</script>

<div class="rw" bind:this={root} class:shown>
  <div class="walls">
    {#each walls as w, wi}
      <figure class="wall">
        <figcaption><b>{w.label}</b><span>{w.note}</span></figcaption>
        <div class="grid" style="aspect-ratio:{W} / {H}">
          {#each w.tiles as t, ti}
            {@const big = t.w >= 12 && t.h >= 9}
            <button class="t" class:raye={t.id === 'raye'} class:rest={t.id === 'rest'} class:hl={hid === t.id} class:dim={hid !== t.id && hid != null}
              style="left:{(t.x / W) * 100}%;top:{(t.y / H) * 100}%;width:{(t.w / W) * 100}%;height:{(t.h / H) * 100}%;--d:{(wi * 14 + ti) * 55}ms{imgOf(t.id) && t.id !== 'raye' ? `;--img:url(${imgOf(t.id)})` : ''}"
              onpointerenter={() => pickT(t.id)} onfocus={() => pickT(t.id)} onclick={() => pickT(t.id)} aria-label="{label(t.id)}: {Math.round((t.v / w.total) * 100)} of every 100 minutes in {w.label}">
              {#if t.id === 'raye'}
                <span class="subs">{#each w.subs as s}{@const a = albOf(s.id)}<span class="sb" class:sel={hsub?.id === s.id} style="left:{s.px}%;top:{s.py}%;width:{s.pw}%;height:{s.ph}%;--c:{ALBCOL[s.id]}" role="presentation"
                  onpointerenter={(e) => { e.stopPropagation(); hid = 'raye'; hsub = s; }} onclick={(e) => { e.stopPropagation(); hid = 'raye'; hsub = s; }}>
                  {#if s.id === 'other'}<span class="mc">{#each minis.slice(0, 4) as mm}<i>{#if mm.cover}<img src={mm.cover} alt="" />{:else}<em class="mn">{mm.name}</em>{/if}</i>{/each}</span>{:else}<em class="sn">{a?.short ?? ALBNAME[s.id]}</em>{#if a?.cover}<img src={a.cover} alt="Cover of {ALBNAME[s.id]}" />{/if}{/if}
                </span>{/each}</span>
                <span class="nm rn">RAYE</span>
              {:else if big}<span class="nm">{label(t.id)}</span>{/if}
            </button>
          {/each}
          {#if w.raye === 0}<span class="ghost">RAYE: not yet</span>{/if}
        </div>
      </figure>
    {/each}
  </div>

  <div class="info" aria-live="polite">
    {#if hsub}
      <p class="who"><b>{ALBNAME[hsub.id]}</b></p>
      <p class="vals"><span><b>{subInfo[0]}</b> min in {walls[0].label}</span><i>→</i><span><b>{subInfo[1]}</b> min in {walls[1].label}</span></p>
    {:else}
      <p class="who"><b>{label(hid)}</b></p>
      <p class="vals">
        {#each walls as w, wi}{#if wi}<i>→</i>{/if}<span>{#if info[wi]}<b>{info[wi].per < 1 ? '<1' : info[wi].per}</b> of every 100 minutes, <small>{fmt(info[wi].min)} min</small>{:else if hid === 'raye'}<b>0</b> of every 100 minutes{:else}<small>outside my top 15</small>{/if}</span>{/each}
      </p>
    {/if}
    <p class="hint">Hover or tap a tile to follow one artist across both months. Inside RAYE, every cover is one of her albums.</p>
  </div>
</div>

<style>
  .rw { display: grid; gap: clamp(1rem, 2.4vh, 1.8rem); justify-items: center; }
  .walls { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: clamp(1.5rem, 3vw, 4rem); width: min(100%, 130vh, 96rem); }
  .wall { margin: 0; display: grid; gap: .6rem; }
  figcaption { display: flex; align-items: baseline; gap: .8rem; flex-wrap: wrap; } figcaption b { font: 700 clamp(.95rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #FFC25C; } figcaption span { font: 500 clamp(.9rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; }
  .grid { position: relative; width: 100%; border-radius: 6px; overflow: hidden; background: #0b0206; }
  .t { all: unset; box-sizing: border-box; position: absolute; cursor: pointer; overflow: hidden; display: grid; place-items: center; padding: .25rem; text-align: center;
    background-color: #5c2438; background-image: linear-gradient(rgba(14,5,10,.35), rgba(14,5,10,.35)), var(--img, linear-gradient(#0000, #0000)); background-size: cover; background-position: center; box-shadow: inset 0 0 0 2px #1a0710;
    opacity: 0; transform: scale(.94); transition: opacity .5s ease, transform .5s ease, filter .25s, box-shadow .2s; transition-delay: 0ms; }
  .shown .t { opacity: 1; transform: none; transition-delay: var(--d), var(--d), 0ms, 0ms; }
  .t.rest { background-color: #3a1522; background-image: none; } .t.dim { filter: brightness(.72); } .t.hl { box-shadow: inset 0 0 0 3px #FFF0DC; filter: none; z-index: 2; } .t:focus-visible { outline: 3px solid #FFF0DC; outline-offset: -3px; z-index: 3; }
  .t.raye { background: #F25C6E; padding: 0; } .nm { position: relative; z-index: 1; font: 600 clamp(.62rem, .8vw, .95rem)/1.1 var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; text-shadow: 0 1px 6px #000c; overflow: hidden; max-width: 100%; text-overflow: ellipsis; }
  .rn { position: absolute; left: .5rem; top: .4rem; font: 800 clamp(.8rem, 1.1vw, 1.3rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .08em; color: #fff; padding: .1rem .5rem; background: rgba(10,2,6,.78); border-radius: 999px; text-shadow: none; }
  .subs { position: absolute; inset: 0; } .sb { position: absolute; box-sizing: border-box; overflow: hidden; background: color-mix(in oklab, var(--c) 28%, #2a0c14); box-shadow: inset 0 0 0 2px var(--c); transition: filter .2s; } .sn { position: absolute; inset: 0; display: grid; place-items: center; padding: .2rem; text-align: center; font: 600 clamp(.55rem, .7vw, .85rem)/1.05 var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #FFF0DC; } .sb img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; } .sb.sel { z-index: 2; box-shadow: inset 0 0 0 4px var(--c); } .subs:hover .sb:not(:hover):not(.sel) { filter: brightness(.7); }
  .mc { display: grid; grid-template-columns: 1fr 1fr; width: 100%; height: 100%; gap: 1px; background: #0d0508; } .mc i { background: #2a0c14; overflow: hidden; display: grid; place-items: center; } .mn { font: 500 clamp(.5rem, .6vw, .75rem)/1.05 var(--font-body, 'DM Sans', sans-serif); font-style: normal; text-align: center; color: #FFF0DC; padding: .1rem; } .mc img { width: 100%; height: 100%; object-fit: cover; }
  .ghost { position: absolute; right: .8rem; bottom: .8rem; padding: .35rem .8rem; border-radius: 6px; border: 1.5px dashed rgba(255,240,220,.6); font: 600 clamp(.75rem, .9vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; background: rgba(10,2,6,.7); }
  .info { display: grid; gap: .4rem; justify-items: center; text-align: center; min-height: 7.5rem; } .info p { margin: 0; }
  .who b { font: 700 clamp(1.4rem, 2.2vw, 2.6rem)/1.1 var(--font-family, 'Syne', sans-serif); color: #FFF0DC; }
  .vals { display: flex; flex-wrap: wrap; justify-content: center; align-items: baseline; gap: .4rem 1.2rem; font: 500 clamp(1rem, 1.3vw, 1.5rem) var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; } .vals b { font: 700 1.5em var(--font-family, 'Syne', sans-serif); color: #FF8A98; } .vals i { font-style: normal; color: #FFC25C; } .vals small { font-size: .85em; opacity: .75; }
  .hint { font: 500 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #C9AF9B; }
  @media (max-width: 800px) { .walls { grid-template-columns: 1fr; } }
  @media (prefers-reduced-motion: reduce) { .t { transition: none; opacity: 1; transform: none; } }
</style>
