<script>
  // Das Pack: acht Jahre, acht Karten. Ersetzt die Auswahl über Tickets/Fragenkarten: jede Welt ist eine Sammelkarte.
  // Hover/Fokus = kurze Klangprobe (Ton an), Klick = Sog in die Welt. Die Karten sind Eingänge und haben keine Rückseite.
  import { onMount } from 'svelte';
  import Aura from '../hardware/Aura.svelte';
  import TradingCard from '../hardware/TradingCard.svelte';
  import ChromeGlyph from '../hardware/ChromeGlyph.svelte';
  import { setSound, soundOn, playSample, playMotif, stop, preload, subscribeEnabled } from '../hardware/soundFx.js';

  import { worlds } from './worldsIndex.js';
  import storedPv from '../../data/worlds/previews.json';
  import { findPreview } from '../../audio/preview.js';
  // Songs der Türkarten (wenn sie von der gespeicherten Probe abweichen, wird die passende live bzw. aus previews_all.json geholt)
  const DOOR = { raye: ['WHERE IS MY HUSBAND!', 'RAYE'], rabbit: ['Blame Game', 'Amma'], expectation: ['TRIGGER', 'Agnes'] };
  const nz = (x) => (x || '').toLowerCase().replace(/\(.*?\)|\[.*?\]/g, '').replace(/[.'’!]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  const previews = $state(Object.fromEntries(Object.entries(storedPv).filter(([k, v]) => !DOOR[k] || nz(v.title).startsWith(nz(DOOR[k][0])))));
  let { collection = false } = $props();
  let host, fan, opened = $state(collection), sound = $state(false), warp = $state(null), wEl, near = $state(false);
  let timer;
  onMount(() => {
    Object.entries(DOOR).forEach(([k, [t, a]]) => { if (!previews[k]) findPreview(t, a).then((r) => { if (r) { previews[k] = r; preload(r.url); } }); });
    const unE = subscribeEnabled((v) => (sound = v));
    const io = new IntersectionObserver(([e]) => { near = e.isIntersecting; if (e.isIntersecting && !opened && !collection) timer = setTimeout(() => (opened = true), 7000); }, { threshold: .55 });
    io.observe(host); return () => { io.disconnect(); clearTimeout(timer); clearTimeout(ht); stop(); unE(); };
  });
  // Klick aufs Pack ist eine Nutzergeste: Ton geht gleich an (per Schalter wieder aus), Hörproben werden vorgeladen.
  const open = (e) => { opened = true; clearTimeout(timer); if (e?.isTrusted && !sound) sound = setSound(true); if (sound) { playMotif('portal'); warm(); } };
  const warm = () => Object.entries(previews).forEach(([k, v]) => !k.includes(':') && preload(v.url));
  const toggleSound = () => { sound = setSound(!sound); if (sound) { playMotif('portal'); warm(); } };
  // Hörprobe: previews.json (scripts/fetch_previews.py), sonst public/samples/<id>.mp3. Fehlt die Datei, spielt automatisch das synthetische Motiv.
  const NEUTRAL = ['#2c2448', '#17112c', '#241b3c'];
  let ht;
  const leaveCard = () => { clearTimeout(ht); stop(); };
  const hover = (w) => { clearTimeout(ht); if (!sound) return; ht = setTimeout(() => startHover(w), 180); };
  const BASE = import.meta.env?.BASE_URL ?? '/', asset = (p) => BASE + p.replace(/^\//, '');
  const startHover = (w) => { const pv = previews[w.id]; pv ? playSample(w.id, pv.url, 0, 30, true, null, true) : playSample(w.id, asset(w.sample?.src ?? `/samples/${w.id}.mp3`), w.sample?.from ?? 30, 6); };
  function enter(w, e) {
    e.stopPropagation(); stop();
    const r = e.currentTarget.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    warp = { color: w.tint[0], x, y };
    queueMicrotask(() => {
      const a = wEl.animate([{ clipPath: `circle(0px at ${x}px ${y}px)` }, { clipPath: `circle(160vmax at ${x}px ${y}px)` }], { duration: matchMedia('(prefers-reduced-motion: reduce)').matches ? 1 : 760, easing: 'cubic-bezier(.6,0,.2,1)', fill: 'forwards' });
      a.onfinish = () => {
        document.getElementById(w.to)?.scrollIntoView({ behavior: 'auto' });
        wEl.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 700, delay: 120, fill: 'forwards' }).onfinish = () => (warp = null);
      };
    });
  }
  const scrollBy = (d) => fan.scrollBy({ left: d * Math.min(520, innerWidth * .6), behavior: 'smooth' });
</script>

<section class="pack" id={collection ? 'collection' : 'pack'} bind:this={host} aria-label="Choose a world">
  <Aura pulse={opened ? .32 : .28} bpm={opened ? 11 : 9} />
  <header>
    <p class="eyebrow">{collection ? 'Your collection' : 'Eight years · seven worlds'}</p>
    <h2>{#if collection}Seven worlds, <em>one</em> archive.{:else}Where do <em>you</em> wanna start?{/if}</h2>
    <button class="snd" onclick={toggleSound} aria-pressed={sound}>{sound ? 'Sound on' : 'Sound off'}</button>
  </header>

  {#if !opened && !collection}
    <button class="foilpack" onclick={open} aria-label="Open the pack">
      <i class="sheen"></i><span class="k">Collector pack</span><span class="t">The Sound<br/>of My Years</span><span class="n">Seven worlds</span><span class="h">Tap to open</span>
    </button>
  {/if}

  <div class="fan" class:on={opened} class:frozen={!!warp} bind:this={fan} role="list" onpointerleave={leaveCard}>
    {#each worlds as w, i}
      <div class="slot" role="listitem" style="--i:{i};--wc:{w.tint[2]}">
        <TradingCard variant="door" flippable={false} width="min(17.5rem, 70vw)" label={w.title} tint={[`color-mix(in oklab, ${w.tint[0]} 42%, #17112c)`, w.tint[1], `color-mix(in oklab, ${w.tint[0]} 30%, #241b3c)`]} glow={w.tint[0]} onhover={() => hover(w)} onleave={leaveCard}>
          {#snippet front()}
            <span class="dn" aria-hidden="true">{w.no}</span>
            <span class="ttl">{w.title}</span>
            <span class="dq">{w.q}</span>
            {#if previews[w.id]}<span class="np" aria-hidden="true">♪ {previews[w.id].title} · {previews[w.id].artist}</span>{/if}
            <button class="go" onclick={(e) => enter(w, e)} onkeydown={(e) => e.stopPropagation()}>Enter <i>→</i></button>
          {/snippet}
        </TradingCard>
      </div>
    {/each}
  </div>

  {#if opened}<div class="nav"><button onclick={() => scrollBy(-1)} aria-label="Back">←</button><span>Choose a world</span><button onclick={() => scrollBy(1)} aria-label="Next">→</button></div>{/if}
  {#if warp}<div class="warp" bind:this={wEl} style="--c:{warp.color};clip-path:circle(0px at {warp.x}px {warp.y}px)" aria-hidden="true"></div>{/if}
</section>

<style>
  .pack { position: relative; min-height: 100svh; display: grid; align-content: center; justify-items: center; gap: clamp(1.4rem, 4vh, 3rem); padding: clamp(4rem, 10vh, 7rem) 0 clamp(5rem, 12vh, 8rem); overflow: hidden; background: #0b0716; color: #f8eee8; font-family: var(--font-body, 'DM Sans', sans-serif); isolation: isolate; }
  .pack > :global(:not(.aura)) { position: relative; z-index: 1; }
  /* Nahtloser Übergang: unten löst sich die Aura in die Grundfarbe der Welten auf (#100B1E), oben in die Farbe davor */
  .pack::after { content: ''; position: absolute; left: 0; right: 0; bottom: 0; height: 30vh; z-index: 0; pointer-events: none; background: linear-gradient(transparent, #100B1E 88%); }
  .pack:not(#collection)::before { content: ''; position: absolute; left: 0; right: 0; top: 0; height: 14vh; z-index: 0; pointer-events: none; background: linear-gradient(#0b0716, transparent); }
  header { text-align: center; padding: 0 1.2rem; }
  .eyebrow { margin: 0 0 .9rem; font: 500 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .28em; text-transform: uppercase; color: #cdb5d2; }
  h2 { margin: 0; font: 650 clamp(2.4rem, 6.4vw, 5.6rem)/1.02 var(--font-family, 'Syne', sans-serif) !important; font-size: clamp(2.4rem, 6.4vw, 5.6rem) !important; letter-spacing: -.01em; } h2 em { color: #FFB98E; font-style: normal; }
  .snd { margin-top: 1.4rem; background: rgba(255,255,255,.06); border: 1px solid rgba(195,155,255,.45); color: #e6d0e4; border-radius: 99px; padding: .5rem 1.1rem; font: 600 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; text-transform: uppercase; cursor: pointer; } .snd[aria-pressed='true'] { background: rgba(255,217,191,.14); border-color: rgba(255,217,191,.7); color: #FFD9BF; }
  .foilpack { position: absolute !important; z-index: 3 !important; top: 50%; left: 50%; width: min(17rem, 62vw); aspect-ratio: 5 / 7.4; transform: translate(-50%, -38%); border: 0; border-radius: 1rem; cursor: pointer; overflow: hidden; display: grid; align-content: space-between; justify-items: start; padding: 1.4rem; text-align: left; color: #14091f;
    background: linear-gradient(125deg, #f6e9ff, #b8d6ff 25%, #ffe0f0 45%, #c9ffe6 62%, #ffe6b8 80%, #e9d1ff); box-shadow: 0 2rem 4rem rgba(0,0,0,.6), 0 0 6rem rgba(246,96,185,.35); animation: bob 3.2s ease-in-out infinite; }
  .foilpack .sheen { position: absolute; inset: -40%; background: linear-gradient(100deg, transparent 40%, rgba(255,255,255,.75) 50%, transparent 60%); animation: sheen 3.4s linear infinite; }
  .foilpack .t { position: relative; font: 650 2.4rem/.98 var(--font-family, 'Syne', sans-serif); } .foilpack .k, .foilpack .n, .foilpack .h { position: relative; font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; }
  @keyframes bob { 50% { transform: translate(-50%, -42%) rotate(-1.2deg); } } @keyframes sheen { to { transform: translateX(60%); } }
  .fan { display: flex; width: 100%; overflow-x: auto; scroll-snap-type: x proximity; padding: 3.5rem max(4vw, 1.4rem) 4rem; scrollbar-width: none; opacity: 0; pointer-events: none; }
  .fan::-webkit-scrollbar { display: none; } .fan.on { opacity: 1; pointer-events: auto; }
  .slot { flex: 0 0 auto; scroll-snap-align: center; margin-left: -.5rem; opacity: 0; transform: translateY(40px) rotate(calc((var(--i) - 3.5) * 2.2deg)) scale(.8); transition: opacity .7s, transform 1s cubic-bezier(.2,.9,.2,1), margin .4s; transition-delay: calc(var(--i) * 90ms); }
  .slot:first-child { margin-left: 0; } .fan.on .slot { opacity: 1; transform: none; }
  .fan.on .slot:hover, .fan.on .slot:focus-within { z-index: 5; transform: translateY(-1.4rem) scale(1.05); transition-delay: 0s; }
  .top { display: flex; justify-content: space-between; align-items: baseline; } .top b { font: 650 1.4rem var(--font-family, 'Syne', sans-serif); color: #ffb98e; } .top small, .k { font: 600 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; }
  .dn { position: absolute; left: 0; right: 0; top: 11%; text-align: center; font: 700 4.6rem/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.06em; color: transparent; -webkit-text-stroke: 1.5px color-mix(in oklab, var(--wc, #ffd9bf) 80%, #fff); }
  .np { position: absolute; left: 8%; right: 8%; bottom: 17%; font: 600 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .08em; color: #cdb5d2; opacity: 0; transform: translateY(.3rem); transition: opacity .3s, transform .3s; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .slot:hover .np, .slot:focus-within .np { opacity: 1; transform: none; }
  .dq { display: block; margin-top: .6rem; font: 500 1.2rem/1.25 var(--font-body, 'DM Sans', sans-serif); color: #e6d0e4; }
  .glyph { display: block; width: 56%; aspect-ratio: 1; margin: 6% auto 0; }
  .glyph.photo { border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 .22rem #120c24, 0 0 0 .3rem rgba(255,226,180,.85), 0 .8rem 1.6rem rgba(0,0,0,.55); } .glyph img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .ttl { display: block; margin-top: 62%; font: 650 1.95rem/1.05 var(--font-family, 'Syne', sans-serif); color: #f8eee8; }
  .hero { position: absolute; left: 8%; right: 8%; bottom: 18%; display: grid; border-top: 1px solid rgba(195,155,255,.35); padding-top: .5rem; } .hero b { font: 700 1.9rem/1 var(--font-body, 'DM Sans', sans-serif); color: #ffb98e; letter-spacing: -.02em; } .hero small { font: 500 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #cdb5d2; margin-top: .25rem; }
  .q { display: block; margin: 1.2rem 0 1rem; font: 650 1.35rem/1.12 var(--font-family, 'Syne', sans-serif); } .hand { display: block; margin: .3rem 0 .9rem; font: 500 1.15rem/1.25 var(--font-body, 'DM Sans', sans-serif); color: #ffd0a8; } .meas { display: block; margin-top: .3rem; font: 500 .86rem/1.4 var(--font-body, 'DM Sans', sans-serif); color: #f8eee8; }
  .go { position: absolute; left: 8%; right: auto; bottom: 5%; width: fit-content; gap: .8rem; border: 1px solid color-mix(in oklab, var(--wc, #FFD9BF) 70%, transparent); border-radius: 99px; padding: .6rem 1rem; background: transparent; color: var(--wc, #FFD9BF); font: 700 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; text-transform: uppercase; cursor: pointer; display: flex; justify-content: space-between; align-items: center; z-index: 6; transition: background .2s, color .2s; } .go:hover, .go:focus-visible { background: var(--wc, #FFD9BF); color: #1b0c2c; } .go i { font-style: normal; }
  .nav { display: flex; align-items: center; gap: 1.2rem; font: 500 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; } .nav button { width: 2.6rem; height: 2.6rem; border-radius: 50%; border: 1px solid rgba(195,155,255,.45); background: rgba(255,255,255,.05); color: #f8eee8; cursor: pointer; font-size: 1rem; } .nav button:hover { background: #f660b9; color: #1b0c2c; }
  .fan.frozen, .fan.frozen :global(*) { pointer-events: none !important; transition: none !important; }
  .warp { will-change: clip-path, opacity; position: fixed !important; inset: 0; z-index: 200 !important; background: radial-gradient(circle at 50% 50%, #fff3ee, var(--c) 35%, #0b0716 100%); }
  @media (prefers-reduced-motion: reduce) { .foilpack, .foilpack .sheen { animation: none; } .slot { transition: none; } }
</style>
