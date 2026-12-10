<script>
  // Das Archiv am Ende: je Welt eine Kassette (7). Klein im Regal; Klick holt eine Kassette groß in die Mitte,
  // der Rest der Seite wird unscharf. Die große Karte zeigt alle Kapitel der Welt mit Zahl und Datenblatt (Daten: data/collection.js).
  import { tick, onMount } from 'svelte';
  import { worlds } from '../../data/collection.js';
  import SongPreview from '../hardware/SongPreview.svelte';
  import { setSound, playSample, preload, stop, subscribe, altOf } from '../hardware/soundFx.js';
  import { findPreview } from '../../audio/preview.js';
  import { spPlaying } from '../../audio/spotifyPlayer.js';
  // Je Kassette ein Song aus meiner Hörgeschichte, der zur Welt passt (Hörprobe über denselben Player wie sonst).
  const TAPE_SONGS = {
    '02': { title: 'Slave to the Rhythm', artist: 'Michael Jackson', note: 'for a day measured in music' },
    '03': { title: 'Falling Forever', artist: 'Dua Lipa', note: 'for the pull of the same artists' },
    '04': { title: 'End of an Era', artist: 'Dua Lipa', note: 'for the eras I never named' },
    '05': { title: "Comin' Around Again", artist: 'Amber Mark', note: 'for songs that found their way back' },
    '06': { title: 'I Will Overcome.', artist: 'RAYE', note: 'for the one who stayed' },
    '07': { title: 'Follow the White Rabbit', artist: 'Madison Beer', note: 'for the rabbit hole' },
    '08': { title: 'Am I Wrong', artist: 'Nico Vinz', note: 'for everything I guessed' },
  };
  const TS = $derived(W ? TAPE_SONGS[W.n] : null);
  const WORDS = ['No', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine'];
  let open = $state(null), src = null, panel = $state(), closeBtn = $state(), reduce = false;
  const W = $derived(open === null ? null : worlds[open]);
  // Song der Kassette: startet schon beim Drüberfahren im Regal (bevor man klickt) und läuft nach dem Klick weiter.
  // Quelle: Hörprobe (mp3) wenn vorhanden, sonst der Spotify-Player; Lieder ohne mp3 (z. B. nur bei Spotify) laufen also trotzdem.
  const pvs = new Map(); let now = null, hoverI = null;
  const tapeSong = (i) => TAPE_SONGS[worlds[i]?.n] ?? null;
  const done = new Map();
  const getPv = async (i) => { const t = tapeSong(i); if (!t) return null; if (!pvs.has(i)) pvs.set(i, findPreview(t.title, t.artist).catch(() => null).then((r) => (done.set(i, r), r))); return pvs.get(i); };
  const isOn = (pv) => !!pv && !!now && (now === pv.url || now === altOf(pv.url));
  async function playTape(i, gesture = false) {
    const pv = await getPv(i); if (!pv) return;
    if (hoverI !== i && open !== i) return;            // inzwischen weitergezogen
    if (isOn(pv)) return;
    setSound(true);
    // Genau wie hoverPlay.js (läuft bei den Welten bereits): Spotify-URI zuerst; startet Spotify nicht, springt playSample selbst auf die mp3-Probe.
    playSample('hv', pv.url, 0, 30, false, null, true);
  }
  let outT = 0;   // kurze Verzögerung: die Kassette hebt sich beim Hover und kann am Rand kurz flackern
  // Klick = Nutzergeste: Hier startet auch Spotify sicher (beim bloßen Drüberfahren kann der Browser es sperren, besonders bei Songs, die es nur bei Spotify gibt).
  // Läuft der Song schon wirklich, bleibt er; war nur angefragt (Spotify blockiert), wird er jetzt neu gestartet.
  const force = (pv) => {
    if (!pv) return; const live = now === altOf(pv.url) && now !== pv.url || (now === pv.url && spPlaying());
    if (live) return; setSound(true); playSample('hv', pv.url, 0, 30, false, null, true);
  };
  const ensure = (i) => { hoverI = i; if (done.has(i)) force(done.get(i)); else getPv(i).then(force); };
  const tapeIn = (i) => { clearTimeout(outT); hoverI = i; playTape(i); };
  const tapeOut = (i) => { clearTimeout(outT); outT = setTimeout(() => { if (hoverI === i) hoverI = null; if (open === null) stop(); }, 140); };
  onMount(() => {
    reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const un = subscribe((v) => (now = v));
    worlds.forEach((_, i) => getPv(i).then((pv) => pv && preload(pv.url)));   // Proben vorab suchen, damit der Hover sofort startet
    return () => { un(); if (hoverI !== null || open !== null) stop(); };
  });

  function reveal(node) {
    if (typeof IntersectionObserver === 'undefined' || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { node.classList.add('shown'); return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { node.classList.add('shown'); io.disconnect(); } }, { threshold: .25 });
    io.observe(node); return { destroy: () => io.disconnect() };
  }
  async function show(i, el) {
    src = el; open = i; ensure(i); await tick();
    if (!reduce && src && panel) {
      const a = src.getBoundingClientRect(), b = panel.getBoundingClientRect(), s = a.width / b.width;
      panel.animate([{ transform: `translate(${a.left + a.width / 2 - (b.left + b.width / 2)}px, ${a.top + a.height / 2 - (b.top + b.height / 2)}px) scale(${s})`, opacity: .2 }, { transform: 'none', opacity: 1 }], { duration: 520, easing: 'cubic-bezier(.2,.8,.2,1)' });
    }
    closeBtn?.focus({ preventScroll: true });
  }
  function hide() { const el = src; open = null; hoverI = null; stop(); el?.focus({ preventScroll: true }); }
  function step(d) { open = (open + d + worlds.length) % worlds.length; ensure(open); src = document.querySelector(`[data-tape="${open}"]`); }
  function key(e) { if (open === null) return; if (e.key === 'Escape') hide(); else if (e.key === 'ArrowRight') step(1); else if (e.key === 'ArrowLeft') step(-1); }
  $effect(() => { document.documentElement.style.overflow = open === null ? '' : 'hidden'; return () => { document.documentElement.style.overflow = ''; }; });
</script>

<svelte:window onkeydown={key} />

<section class="ar" id="collection" aria-label="Your collection">
  <header>
    <p class="eyebrow">Your collection</p>
    <h2>{WORDS[worlds.length]} tapes, <em>one</em> archive.</h2>
    <p class="sub">Pick one up.</p>
  </header>

  <div class="shelf" class:dim={open !== null} use:reveal>
    {#each worlds as w, i}
      <button class="tape" data-tape={i} class:gone={open === i} style="--c1:{w.tint[0]};--c2:{w.tint[1]};--ac:{w.tint[2]};--i:{i};--rot:{(i % 2 ? 1 : -1) * (.6 + (i % 3) * .5)}deg" aria-label="Open tape {w.n}: {w.name}" onpointerenter={() => tapeIn(i)} onpointerleave={() => tapeOut(i)} onclick={(e) => show(i, e.currentTarget)}>
        <span class="body">
          <span class="label"><b>{w.n}</b><span class="nm">{w.name}</span><small>{w.cards.length} {w.cards.length > 1 ? 'chapters' : 'chapter'}</small></span>
          <span class="win" aria-hidden="true"><i class="reel"></i><i class="reel"></i></span>
          <span class="foot" aria-hidden="true"><i></i><i></i></span>
        </span>
      </button>
    {/each}
  </div>
</section>

{#if W}
  <div class="ov" role="presentation" onclick={hide}>
    <div class="panel" role="dialog" aria-modal="true" aria-label="Tape {W.n}: {W.name}" bind:this={panel} style="--c1:{W.tint[0]};--c2:{W.tint[1]};--ac:{W.tint[2]}" onclick={(e) => e.stopPropagation()}>
      <button class="x" bind:this={closeBtn} onclick={hide} aria-label="Close">×</button>
      <header class="ph">
        <span class="num">{W.n}</span>
        <h3>{W.name}</h3>
        <span class="win big" aria-hidden="true"><i class="reel"></i><i class="reel"></i></span>
      </header>
      {#if TS}
        <p class="tsong">{#key W.n}<SongPreview title={TS.title} artist={TS.artist} label="Tape song" tone={W.tint[2]} />{/key}<span><b>{TS.title}</b> · {TS.artist}<em>{TS.note}</em></span></p>
      {/if}
      <div class="chs" style="--cols:{W.cards.length > 2 ? 2 : W.cards.length}">
        {#each W.cards as c, k (c.title)}
          <article class="ch">
            <p class="k">Chapter {k + 1}</p>
            <h4>{c.title}</h4>
            <p class="hero"><b>{c.hero}</b><span>{c.cap}</span></p>
            <dl>{#each c.rows as r}<div><dt>{r.label}</dt><dd class:cap={r.cap}>{r.value}</dd></div>{/each}</dl>
          </article>
        {/each}
      </div>
      <nav class="nv" aria-label="Other tapes">
        <button onclick={() => step(-1)} aria-label="Previous tape">←</button>
        <span>{open + 1} / {worlds.length}</span>
        <button onclick={() => step(1)} aria-label="Next tape">→</button>
      </nav>
    </div>
  </div>
{/if}

<style>
  .ar { position: relative; overflow: hidden; display: grid; gap: clamp(2.4rem, 7vh, 4rem); padding: clamp(4rem, 10vh, 7rem) clamp(1rem, 5vw, 5rem); background: #100B1E; color: #f8eee8; }
  header { text-align: center; } .eyebrow { margin: 0 0 .9rem; font: 600 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; color: #FFD0A8; }
  h2 { margin: 0; font: 650 clamp(2.4rem, 6vw, 5.2rem)/1.02 var(--font-family, 'Syne', sans-serif); } h2 em { color: #FFB98E; font-style: normal; }
  .sub { margin: 1rem 0 0; font: 500 1.3rem var(--font-body, 'DM Sans', sans-serif); color: #FFD0A8; }

  .shelf { display: flex; flex-wrap: wrap; justify-content: center; gap: clamp(1.6rem, 3.4vw, 2.8rem) clamp(1.2rem, 2.6vw, 2.4rem); max-width: 84rem; margin: 0 auto; transition: filter .45s ease, opacity .45s ease; }
  .shelf.dim { filter: blur(9px) brightness(.5); pointer-events: none; }
  .tape { all: unset; cursor: pointer; width: clamp(15rem, 20vw, 18rem); aspect-ratio: 1.62; transform: rotate(var(--rot)) translateY(2.5rem); opacity: 0; transition: transform .9s cubic-bezier(.2, .8, .25, 1) calc(var(--i) * .12s), opacity .7s ease calc(var(--i) * .12s); }
  .shelf:global(.shown) .tape { transform: rotate(var(--rot)); opacity: 1; }
  .shelf:global(.shown) .tape:hover, .shelf:global(.shown) .tape:focus-visible { transform: rotate(0deg) translateY(-.5rem); transition-delay: 0s; } .tape:focus-visible { outline: 2px solid var(--ac, #FFD0A8); outline-offset: 6px; border-radius: 14px; }
  .tape.gone { visibility: hidden; }
  .body { position: relative; display: block; width: 100%; height: 100%; border-radius: 14px; background: linear-gradient(160deg, var(--c1), var(--c2)); box-shadow: 0 14px 30px rgba(0,0,0,.5), inset 0 0 0 1px rgba(255,255,255,.14); overflow: hidden; }
  .label { position: absolute; left: 7%; right: 7%; top: 9%; height: 50%; display: grid; align-content: center; justify-items: start; gap: .1rem; padding: .4rem .8rem; border-radius: 6px; background: #f1e6d2; color: #2a1a2e; box-shadow: 0 1px 0 rgba(0,0,0,.2); }
  .label b { font: 650 1.6rem/1 var(--font-family, 'Syne', sans-serif); } .label .nm { font: 500 1.35rem/1.05 var(--font-body, 'DM Sans', sans-serif); } .label::before { content: ''; position: absolute; left: 0; top: 0; bottom: 0; width: .35rem; border-radius: 6px 0 0 6px; background: var(--ac); } .label small { font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #6a5560; }
  .win { position: absolute; left: 24%; right: 24%; bottom: 8%; height: 25%; display: flex; justify-content: space-between; align-items: center; padding: 0 6%; border-radius: 999px; background: #120b1c; box-shadow: inset 0 2px 6px #000; }
  .reel { width: 1.7rem; aspect-ratio: 1; border-radius: 50%; border: 3px solid #d8cfe6; background: conic-gradient(from 0deg, #120b1c 0 12%, #d8cfe6 0 18%, #120b1c 0 45%, #d8cfe6 0 51%, #120b1c 0 78%, #d8cfe6 0 84%, #120b1c 0); }
  .tape:hover .reel, .tape:focus-visible .reel, .big .reel { animation: spin 3.2s linear infinite; } @keyframes spin { to { transform: rotate(360deg); } }
  .foot { position: absolute; left: 14%; right: 14%; bottom: 0; height: 9%; display: flex; justify-content: space-between; padding: 0 12%; background: rgba(0,0,0,.28); clip-path: polygon(8% 0, 92% 0, 100% 100%, 0 100%); } .foot i { width: .5rem; height: .5rem; margin-top: .15rem; border-radius: 50%; background: #120b1c; }

  .ov { position: fixed; inset: 0; z-index: 80; display: grid; place-items: center; padding: 1rem; background: rgba(10,6,20,.55); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); animation: fade .35s ease; overflow: auto; } @keyframes fade { from { opacity: 0; } }
  .panel { position: relative; width: min(62rem, 100%); max-height: calc(100svh - 2rem); overflow: auto; display: grid; gap: 1.4rem; padding: clamp(1.2rem, 3vw, 2.2rem); border-radius: 22px; background: linear-gradient(165deg, color-mix(in oklab, var(--c1) 26%, #120b1e), #120b1e 62%); color: #fff; border-top: 6px solid var(--ac); box-shadow: 0 30px 80px rgba(0,0,0,.65), inset 0 0 0 1px rgba(255,255,255,.16); }
  .x { all: unset; position: absolute; top: .8rem; right: 1rem; width: 2.6rem; height: 2.6rem; display: grid; place-items: center; border-radius: 50%; font: 400 1.9rem/1 system-ui; cursor: pointer; background: rgba(255,255,255,.12); } .x:hover { background: rgba(255,255,255,.22); } .x:focus-visible, .nv button:focus-visible { outline: 2px solid #FFD0A8; outline-offset: 3px; }
  .ph { display: flex; align-items: center; gap: 1rem; padding-right: 3.4rem; } .ph .num { font: 650 3rem/1 var(--font-family, 'Syne', sans-serif); color: var(--ac, #ffb98e); } .ph h3 { margin: 0; flex: 1; font: 650 clamp(1.6rem, 3.2vw, 2.6rem)/1.05 var(--font-family, 'Syne', sans-serif); }
  .win.big { position: static; width: 6.4rem; height: 2.6rem; padding: 0 .6rem; } .big .reel { width: 1.6rem; }
  .chs { display: grid; grid-template-columns: repeat(var(--cols), minmax(0, 1fr)); gap: 1rem; }
  .ch { padding: 1.1rem 1.2rem 1.2rem; border-radius: 14px; background: rgba(255,255,255,.06); box-shadow: inset 0 0 0 1px rgba(255,255,255,.14); }
  .k { margin: 0; font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: var(--ac); } h4 { margin: .25rem 0 .6rem; font: 650 1.4rem/1.1 var(--font-family, 'Syne', sans-serif); }
  .hero { margin: 0; display: grid; gap: .1rem; padding-bottom: .7rem; border-bottom: 1px solid rgba(255,255,255,.18); } .hero b { font: 700 clamp(1.8rem, 3vw, 2.6rem)/1.05 var(--font-body, 'DM Sans', sans-serif); color: var(--ac, #ffb98e); letter-spacing: -.02em; overflow-wrap: anywhere; } .hero span { font: 500 .95rem/1.3 var(--font-body, 'DM Sans', sans-serif); color: #eadff0; }
  dl { margin: .8rem 0 0; display: grid; gap: .55rem; } dl div { display: flex; justify-content: space-between; align-items: baseline; gap: 1rem; } dt { font: 500 .95rem/1.25 var(--font-body, 'DM Sans', sans-serif); color: #eadff0; } dd { margin: 0; font: 700 .98rem/1.2 var(--font-body, 'DM Sans', sans-serif); color: #fff3ee; text-align: right; } .cap { text-transform: capitalize; }
  .nv { display: flex; justify-content: center; align-items: center; gap: 1.2rem; font: 600 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; color: #cdb5d2; } .nv button { all: unset; cursor: pointer; width: 2.6rem; height: 2.6rem; display: grid; place-items: center; border-radius: 50%; background: rgba(255,255,255,.12); font-size: 1.2rem; } .nv button:hover { background: rgba(255,255,255,.22); }
  @media (max-width: 700px) { .chs { grid-template-columns: 1fr; } .ph .win { display: none; } }
  @media (prefers-reduced-motion: reduce) { .tape, .shelf, .ov { transition: none; animation: none; } .reel { animation: none !important; } }
.tsong { display: flex; align-items: center; gap: 1rem; margin: .2rem 0 1.1rem; font: 500 .95rem var(--font-body, 'DM Sans', sans-serif); color: #f4e8ee; } .tsong span { display: grid; gap: .1rem; } .tsong b { font-weight: 700; } .tsong em { font-style: normal; opacity: .65; font-size: .85em; }
</style>
