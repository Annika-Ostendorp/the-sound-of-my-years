<script>
  // Sammelkarte am Ende von Welt 06. Vorderseite: eigene Zählung 2026 (7.386 min). Rückseite ohne die Beat-Zahlen (16 %, 45 %).
  import TradingCard from '../hardware/TradingCard.svelte';
  import ChromeGlyph from '../hardware/ChromeGlyph.svelte';
  import { raye, nameOf, fmt, dateLabel } from '../worlds/data.js';
  const y26 = raye.yearly.find((y) => y.year === 2026);
  const since = raye.monthly.reduce((a, m) => a + m.minutes, 0);
  const top = raye.topTracks[0];
  const near = raye.neighboursAll[0];
  let { bare = false, width = 'min(18rem, 76vw)' } = $props();
  let flipped = $state(false);
</script>

<section class="rc" class:bare aria-label="Collectible card for world six">
  {#if !bare}<p class="over">World six · collected</p>{/if}
  <TradingCard {width} label="Collectible card: the one who stayed" tint={['#a8283e', '#3a0a16', '#7a1d2b']} serial="05 / 07" bind:flipped>
    {#snippet front()}
      <span class="top"><b>06</b><small>World</small></span>
      <span class="glyph"><ChromeGlyph kind="star" uid="rc-star" /></span>
      <span class="ttl">The one who stayed</span>
      <span class="hero"><b>{fmt(y26.minutes)}</b><small>minutes of RAYE in 2026</small></span>
      <span class="hint">Tap to flip</span>
    {/snippet}
    {#snippet back()}
      <span class="top"><b>06</b><small>Data sheet</small></span>
      <dl>
        <div><dt>Since 2021</dt><dd>{fmt(since)} min</dd></div>
        <div><dt>Most played</dt><dd class="cap">{top.title}</dd></div>
        <div><dt>Closest on the shelf</dt><dd class="cap">{nameOf(near[0])}</dd></div>
        <div><dt>Concert, Berlin</dt><dd>{dateLabel(raye.concert.date)}</dd></div>
      </dl>
      <span class="meas">Own count of music minutes. Spotify Wrapped counts differently.</span>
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
