<script>
  // Kleiner Play-Button mit Hörprobe (ca. 10 s) für einen Song oder (ohne title) einen bekannten Song des Künstlers.
  // Die Probe wird beim Sichtbarwerden vorab gesucht, damit der Klick sofort startet. Ohne Treffer erscheint nichts.
  import { onMount } from 'svelte';
  import { setSound, playSample, preload, stop, subscribe, subscribeEnabled, altOf } from './soundFx.js';
  import { findPreview, spotifyId } from '../../audio/preview.js';
  let { title = null, artist = '', label = 'Hear a bit', len = 30, size = 'md', tone = '#F660B9', quiet = false, auto = false, hover = null } = $props();
  let pv = $state(null), tried = $state(false), embed = $state(false), host, inView = $state(true), seen = $state(false), vis = $state(false), now = $state(null), snd = $state(false), paused = $state(false), doneFor = '', tick = $state(0);
  const playing = $derived(!!pv && !!now && (now === pv.url || now === altOf(pv.url)));
  // Rückfall: gibt es nirgends eine Hörprobe, öffnet der Button den Spotify-Player (30 s bzw. ganzer Song, wenn bei Spotify angemeldet) direkt auf der Seite.
  const sid = $derived(tried && !pv ? spotifyId(title, artist) : null);
  onMount(() => {
    const io = new IntersectionObserver(([e]) => { seen = e.isIntersecting; }, { rootMargin: '200px' }); io.observe(host);
    const io2 = new IntersectionObserver(([e]) => { vis = e.isIntersecting; if (!vis) { paused = false; doneFor = ''; } }, { threshold: .6 }); io2.observe(host);
    const io3 = new IntersectionObserver(([e]) => { inView = e.isIntersecting; }, { threshold: 0 }); io3.observe(host);
    // hover: Song startet beim Drüberfahren (über dem Element, das der Selektor beschreibt) und stoppt beim Verlassen.
    // Bevorzugt die Hörprobe (mp3): sie startet nach jedem früheren Klick auf der Seite, der Spotify-Player dagegen nur nach einem Klick im Player selbst.
    let hEl = null;
    const hIn = () => { hov = true; startHover(); };
    const hOut = () => { hov = false; if (hStarted) { hStarted = false; stop(); } };
    if (hover) { hEl = host.closest(hover) ?? host; hEl.addEventListener('pointerenter', hIn); hEl.addEventListener('pointerleave', hOut); }
    const un = subscribe((v) => (now = v)), un2 = subscribeEnabled((v) => (snd = v));
    return () => { hEl?.removeEventListener('pointerenter', hIn); hEl?.removeEventListener('pointerleave', hOut); io.disconnect(); io2.disconnect(); io3.disconnect(); un(); un2(); if (playing) stop(); };
  });
  let hov = $state(false), hStarted = false;
  function startHover() { if (!hov || !pv || hStarted || playing) return; hStarted = true; paused = false; setSound(true); playSample('sp', pv.url, 0, len, true, null, true); }
  $effect(() => { if (hov && pv) startHover(); });   // Probe wurde erst nach dem Drüberfahren gefunden
  let last = '';
  $effect(() => {
    const k = (title ?? '') + '|' + artist;
    if (!seen || !artist || k === last) return; if (pv && now && (now === pv.url || now === altOf(pv.url))) stop(); last = k; pv = null; tried = false; embed = false;
    findPreview(title, artist).then((r) => { if (last === k) { pv = r; tried = true; if (r) preload(r.url); } });
  });
  // Automatisch starten (auto): sobald der Song sichtbar und die Probe geladen ist; jederzeit pausierbar. Verlässt der Button das Bild, stoppt sie.
  $effect(() => { tick; if (auto && pv && vis && snd && !paused && !playing && doneFor !== pv.url) { doneFor = pv.url; playSample('sp', pv.url, 0, len, false, retry, true); } });
  $effect(() => { if (auto && !vis && playing) stop(); });
  // Wer weiterscrollt, hört den Song der verlassenen Stelle nicht mehr (gilt auch für Play-Buttons ohne auto).
  $effect(() => { if (!inView && playing) stop(); });
  // Falls der Browser Autoplay ablehnt: beim nächsten Klick irgendwo erneut versuchen.
  const retry = () => { doneFor = ''; window.addEventListener('pointerdown', () => { doneFor = ''; paused = paused; tick++; }, { once: true, capture: true }); };
  function toggle(e) {
    e.stopPropagation();
    if (playing) { paused = true; stop(); return; }
    if (!pv) return; paused = false; setSound(true); playSample('sp', pv.url, 0, len, true, null, true);
  }
</script>

<span bind:this={host} class="spw" style="--t:{tone}">
  {#if pv}
    <button type="button" class="sp {size}" class:on={playing} class:quiet onclick={toggle} aria-pressed={playing} aria-label="{playing ? 'Stop' : 'Play'} a preview of {pv.title} by {pv.artist}" title="{pv.title} · {pv.artist}">
      <span class="eq" aria-hidden="true">{#if playing}<s></s><s></s><s></s><s></s>{:else}<svg viewBox="0 0 10 10"><path d="M2.5 1.2 8.6 5 2.5 8.8z" /></svg>{/if}</span>
      {#if size !== 'sm'}<span class="tx">{playing ? 'Playing' : label}</span>{/if}
    </button>
  {:else if sid}
    <button type="button" class="sp {size}" class:on={embed} class:quiet onclick={(e) => { e.stopPropagation(); stop(); embed = !embed; }} aria-expanded={embed} aria-label="Open the Spotify player for {title} by {artist}">
      <span class="eq" aria-hidden="true"><svg viewBox="0 0 10 10"><path d="M2.5 1.2 8.6 5 2.5 8.8z" /></svg></span>
      {#if size !== 'sm'}<span class="tx">{embed ? 'Close' : 'On Spotify'}</span>{/if}
    </button>
    {#if embed}
      <span class="emb"><iframe title="Spotify: {title} · {artist}" src="https://open.spotify.com/embed/track/{sid}?utm_source=generator&theme=0" width="300" height="80" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" loading="lazy"></iframe></span>
    {/if}
  {/if}
</span>

<style>
  .emb { position: absolute; z-index: 40; left: 0; top: calc(100% + .4rem); width: 300px; max-width: 86vw; border-radius: 12px; overflow: hidden; box-shadow: 0 14px 36px #000a; } .emb iframe { display: block; border: 0; width: 100%; height: 80px; color-scheme: normal; }
  .spw { display: inline-flex; vertical-align: middle; position: relative; }
  .sp { all: unset; box-sizing: border-box; cursor: pointer; display: inline-flex; align-items: center; gap: .55rem; padding: .3rem .85rem .3rem .3rem; border-radius: 999px; border: 1.5px solid color-mix(in oklab, var(--t) 60%, transparent); background: rgba(255,255,255,.06); color: #fff3ee; transition: background .2s, transform .2s; }
  .sp.sm { padding: .2rem; } .sp:hover, .sp.on { background: color-mix(in oklab, var(--t) 26%, transparent); transform: translateY(-1px); }
  .sp:focus-visible { outline: 2px solid #FFC79A; outline-offset: 2px; }
  .eq { display: flex; align-items: flex-end; justify-content: center; gap: 2px; width: 1.9rem; height: 1.9rem; border-radius: 50%; background: var(--t); padding: .5rem .45rem; box-sizing: border-box; flex: none; will-change: transform; }
  
  .sm .eq { width: 1.6rem; height: 1.6rem; padding: .4rem .38rem; }
  .eq svg { width: 100%; height: 100%; fill: #1b0c2c; margin: auto; transform: translateX(8%); } .eq { align-items: center; }
  .eq s { flex: 1 1 0; min-width: 0; height: 30%; background: #1b0c2c; border-radius: 2px; text-decoration: none; display: block; align-self: flex-end; animation: eqb .9s ease-in-out infinite; } .eq s:nth-child(2) { animation-delay: -.3s; } .eq s:nth-child(3) { animation-delay: -.6s; } .eq s:nth-child(4) { animation-delay: -.15s; }
  @keyframes eqb { 0%, 100% { height: 25%; } 50% { height: 100%; } }
  .tx { font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; text-transform: uppercase; }
  .quiet { background: transparent; }
  @media (prefers-reduced-motion: reduce) { .eq s { animation: none; height: 70%; } }
</style>
