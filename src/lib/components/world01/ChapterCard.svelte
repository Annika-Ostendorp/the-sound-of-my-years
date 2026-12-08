<script>
  // Eine Sammelkarte pro Kapitel (Inhalt aus data/collection.js). Vorderseite: eine Zahl, Rückseite: kleines Datenblatt.
  import TradingCard from '../hardware/TradingCard.svelte';
  import ChromeGlyph from '../hardware/ChromeGlyph.svelte';
  let { world, card, i = 1, of = 1, chapter = 1, chapters = 1, uid = 'cc', width = '100%' } = $props();
  let flipped = $state(false);
  const serial = $derived(`${String(i).padStart(2, '0')} / ${String(of).padStart(2, '0')}`);
</script>

<TradingCard {width} label={`Collectible card: ${card.title}`} tint={world.tint} {serial} bind:flipped>
  {#snippet front()}
    <span class="top"><b>{world.n}</b><small>{chapters > 1 ? `Chapter ${chapter} of ${chapters}` : 'Chapter 1'}</small></span>
    <span class="glyph"><ChromeGlyph kind={world.glyph} uid={uid} /></span>
    <span class="ttl">{card.title}</span>
    <span class="hero"><b>{card.hero}</b><small>{card.cap}</small></span>
    <span class="hint">Tap to flip</span>
  {/snippet}
  {#snippet back()}
    <span class="top"><b>{world.n}</b><small>Data sheet</small></span>
    <span class="bt">{card.title}</span>
    <dl>{#each card.rows as r}<div><dt>{r.label}</dt><dd class:cap={r.cap}>{r.value}</dd></div>{/each}</dl>
  {/snippet}
</TradingCard>

<style>
  .top { display: flex; justify-content: space-between; align-items: baseline; } .top b { font: 400 1.4rem var(--font-editorial, Georgia, serif); color: #ffb98e; } .top small { font: 600 .52rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; }
  .glyph { display: block; width: 40%; aspect-ratio: 1; margin: 5% auto 0; }
  .ttl { display: block; margin-top: 5%; font: 400 1.35rem/1.05 var(--font-editorial, Georgia, serif); color: #f8eee8; }
  .hero { position: absolute; left: 8%; right: 8%; bottom: 17%; display: grid; border-top: 1px solid rgba(195,155,255,.35); padding-top: .5rem; } .hero b { font: 700 clamp(1.5rem, 2.2vw, 2.1rem)/1.05 var(--font-body, 'DM Sans', sans-serif); color: #ffb98e; letter-spacing: -.02em; overflow-wrap: anywhere; } .hero small { margin-top: .25rem; font: 500 .62rem/1.3 var(--font-body, 'DM Sans', sans-serif); letter-spacing: .06em; color: #e7d9ee; }
  .hint { position: absolute; left: 0; right: 0; bottom: 6%; text-align: center; font: 600 .56rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; color: #cdb5d2; }
  .bt { display: block; margin-top: 1rem; font: 400 1.2rem/1.1 var(--font-editorial, Georgia, serif); color: #f8eee8; }
  dl { margin: 1rem 0 0; display: grid; gap: .8rem; } dl div { display: flex; justify-content: space-between; align-items: baseline; gap: .8rem; border-bottom: 1px solid rgba(195,155,255,.25); padding-bottom: .5rem; }
  dt { font: 600 .54rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #cdb5d2; } dd { margin: 0; font: 700 .95rem/1.15 var(--font-body, 'DM Sans', sans-serif); color: #ffb98e; text-align: right; } .cap { text-transform: capitalize; }
</style>
