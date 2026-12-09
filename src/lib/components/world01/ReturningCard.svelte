<script>
  // Sammelkarte am Ende von Welt 05. Vorderseite: längste Stille. Rückseite ohne die Beat-Zahlen (158 Rückkehrer, 773 Hörer).
  import TradingCard from '../hardware/TradingCard.svelte';
  import ChromeGlyph from '../hardware/ChromeGlyph.svelte';
  import { returning, nameOf } from '../worlds/data.js';
  const longest = returning.tracks.reduce((b, t) => (t.gapDays > b.gapDays ? t : b));
  const years = (longest.gapDays / 365).toLocaleString('en-US', { maximumFractionDigits: 1 });
  const ST = returning.firstSpark.types;
  const topInv = returning.invisibleFavourites.reduce((b, x) => (x.listens > b.listens ? x : b));
  let { bare = false, width = 'min(18rem, 76vw)' } = $props();
  let flipped = $state(false);
</script>

<section class="rc" class:bare aria-label="Collectible card for world five">
  {#if !bare}<p class="over">World five · collected</p>{/if}
  <TradingCard {width} label="Collectible card: back again" tint={['#9c4a5a', '#3a1428', '#5a2a6c']} serial="04 / 07" bind:flipped>
    {#snippet front()}
      <span class="top"><b>05</b><small>World</small></span>
      <span class="glyph"><ChromeGlyph kind="crate" uid="rc-crate" /></span>
      <span class="ttl">Back again</span>
      <span class="hero"><b>{years} years</b><small>my longest silence</small></span>
      <span class="hint">Tap to flip</span>
    {/snippet}
    {#snippet back()}
      <span class="top"><b>05</b><small>Data sheet</small></span>
      <dl>
        <div><dt>Longest silence</dt><dd class="cap">{longest.track.title}</dd></div>
        <div><dt>Heard in 4+ years</dt><dd>{ST.lasting.count.toLocaleString('en-US')}</dd></div>
        <div><dt>Slow burners</dt><dd>{ST.slow.count}</dd></div>
        <div><dt>Most played unseen</dt><dd class="cap">{topInv.title}</dd></div>
      </dl>
    {/snippet}
  </TradingCard>
</section>

<style>
  .rc.bare { display: block; min-height: 0; padding: 0; background: none; }
  .rc { display: grid; align-content: center; justify-items: center; gap: 1.6rem; min-height: 80svh; padding: clamp(5rem, 14vh, 9rem) 1rem; background: #100B1E; color: #f8eee8; }
  .over { margin: 0; font: 600 .68rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .28em; text-transform: uppercase; color: #FFD0A8; }
  .top { display: flex; justify-content: space-between; align-items: baseline; } .top b { font: 650 1.4rem var(--font-family, 'Syne', sans-serif); color: #ffb98e; } .top small, .k { font: 600 .52rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; }
  .glyph { display: block; width: 46%; aspect-ratio: 1; margin: 6% auto 0; }
  .hero { position: absolute; left: 8%; right: 8%; bottom: 17%; display: grid; border-top: 1px solid rgba(195,155,255,.35); padding-top: .5rem; } .hero b { font: 700 2.4rem/1 var(--font-body, 'DM Sans', sans-serif); color: #ffb98e; letter-spacing: -.02em; } .hero small { font: 500 .6rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #cdb5d2; }
  .ttl { display: block; margin-top: 6%; font: 650 1.4rem/1.05 var(--font-family, 'Syne', sans-serif); color: #f8eee8; }
  dl { margin: 1.4rem 0 0; display: grid; gap: .9rem; } dl div { display: flex; justify-content: space-between; align-items: baseline; gap: .8rem; border-bottom: 1px solid rgba(195,155,255,.25); padding-bottom: .55rem; }
  dt { font: 600 .56rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; text-transform: uppercase; color: #cdb5d2; } dd { margin: 0; font: 700 1.05rem var(--font-body, 'DM Sans', sans-serif); color: #ffb98e; text-align: right; } .cap { text-transform: capitalize; }
  .hint { position: absolute; left: 0; right: 0; bottom: 6%; text-align: center; font: 600 .56rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; color: #cdb5d2; }
  .hand { display: block; margin: .3rem 0 1rem; font: 500 1.5rem/1.2 var(--font-body, 'DM Sans', sans-serif); color: #ffd0a8; } .meas { display: block; margin: .3rem 0 1rem; font: 500 .95rem/1.4 var(--font-body, 'DM Sans', sans-serif); }
  .k { display: block; margin-top: 1.1rem; }
</style>
