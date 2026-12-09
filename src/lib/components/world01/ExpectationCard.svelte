<script>
  // Sammelkarte am Ende von Welt 08. Vorderseite: wie viele Vermutungen gestimmt haben. Rückseite: die Aufteilung.
  import TradingCard from '../hardware/TradingCard.svelte';
  import ChromeGlyph from '../hardware/ChromeGlyph.svelte';
  import { H, count } from '../worlds/expectationData.js';
  const right = count('supported'), mixed = count('mixed'), wrong = count('not_supported'), total = H.length;
  let { bare = false, width = 'min(18rem, 76vw)' } = $props();
  let flipped = $state(false);
</script>

<section class="rc" class:bare aria-label="Collectible card for world eight">
  {#if !bare}<p class="over">World eight · collected</p>{/if}
  <TradingCard {width} label="Collectible card: what I expected" tint={['#7a5a9c', '#2a1a4a', '#a8486c']} serial="07 / 07" bind:flipped>
    {#snippet front()}
      <span class="top"><b>08</b><small>World</small></span>
      <span class="glyph"><ChromeGlyph kind="check" uid="rc-check" /></span>
      <span class="ttl">What I expected</span>
      <span class="hero"><b>{right} of {total}</b><small>guesses were right</small></span>
      <span class="hint">Tap to flip</span>
    {/snippet}
    {#snippet back()}
      <span class="top"><b>08</b><small>Data sheet</small></span>
      <dl>
        <div><dt>Supported</dt><dd>{right}</dd></div>
        <div><dt>Mixed</dt><dd>{mixed}</dd></div>
        <div><dt>Not supported</dt><dd>{wrong}</dd></div>
        <div><dt>Guesses written first</dt><dd>{total}</dd></div>
      </dl>
    {/snippet}
  </TradingCard>
</section>

<style>
  .rc.bare { display: block; min-height: 0; padding: 0; background: none; }
  .rc { display: grid; align-content: center; justify-items: center; gap: 1.6rem; min-height: 80svh; padding: clamp(5rem, 14vh, 9rem) 1rem; background: #100B1E; color: #f8eee8; }
  .over { margin: 0; font: 600 .68rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .28em; text-transform: uppercase; color: #FFD0A8; }
  .top { display: flex; justify-content: space-between; align-items: baseline; } .top b { font: 650 1.4rem var(--font-family, 'Syne', sans-serif); color: #ffb98e; } .top small { font: 600 .52rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; }
  .glyph { display: block; width: 46%; aspect-ratio: 1; margin: 6% auto 0; }
  .hero { position: absolute; left: 8%; right: 8%; bottom: 17%; display: grid; border-top: 1px solid rgba(195,155,255,.35); padding-top: .5rem; } .hero b { font: 700 2.4rem/1 var(--font-body, 'DM Sans', sans-serif); color: #ffb98e; letter-spacing: -.02em; } .hero small { font: 500 .6rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #cdb5d2; margin-top: .25rem; }
  .ttl { display: block; margin-top: 6%; font: 650 1.4rem/1.05 var(--font-family, 'Syne', sans-serif); color: #f8eee8; }
  dl { margin: 1.4rem 0 0; display: grid; gap: .9rem; } dl div { display: flex; justify-content: space-between; align-items: baseline; gap: .8rem; border-bottom: 1px solid rgba(195,155,255,.25); padding-bottom: .55rem; }
  dt { font: 600 .56rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; text-transform: uppercase; color: #cdb5d2; } dd { margin: 0; font: 700 1.05rem var(--font-body, 'DM Sans', sans-serif); color: #ffb98e; text-align: right; }
  .hint { position: absolute; left: 0; right: 0; bottom: 6%; text-align: center; font: 600 .56rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; color: #cdb5d2; }
</style>
