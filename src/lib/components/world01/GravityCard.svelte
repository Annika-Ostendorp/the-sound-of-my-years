<script>
  // Sammelkarte am Ende von Welt 03. Vorderseite: das Verhältnis zwischen Platz 1 und 2 (wie ungleich die Anziehung ist).
  // Rückseite: Datenblatt, das weder den Siegesstreak (Beat 1) noch die Neugier-Zahl (Beat 2) wiederholt.
  import TradingCard from '../hardware/TradingCard.svelte';
  import ChromeGlyph from '../hardware/ChromeGlyph.svelte';
  import { gravity, nameOf, monthLabel } from '../worlds/data.js';
  const [a1, a2] = gravity.artists;
  const ratio = (a1.minutes / a2.minutes).toLocaleString('en-US', { maximumFractionDigits: 1 });
  const leaders = new Set(gravity.orbitMonths.map((m) => m.artists[0].artistId)).size;
  const pair = gravity.connections.reduce((b, c) => (c.sharedSessions > b.sharedSessions ? c : b));
  const dc = gravity.discoveryComfort;
  const peak = dc.filter((r) => r.totalMinutes > 600).reduce((b, r) => (r.newShare > b.newShare ? r : b));
  let { bare = false, width = 'min(18rem, 76vw)' } = $props();
  let flipped = $state(false);
</script>

<section class="rc" class:bare aria-label="Collectible card for world three">
  {#if !bare}<p class="over">World three · collected</p>{/if}
  <TradingCard {width} label="Collectible card: artist gravity" tint={['#5a2a78', '#1d1240', '#6a2a54']} serial="02 / 07" bind:flipped>
    {#snippet front()}
      <span class="top"><b>03</b><small>World</small></span>
      <span class="glyph"><ChromeGlyph kind="orbit" uid="rc-orbit" /></span>
      <span class="ttl">Artist gravity</span>
      <span class="hero"><b>{ratio}×</b><small>{nameOf(a1.id)} over #2</small></span>
      <span class="hint">Tap to flip</span>
    {/snippet}
    {#snippet back()}
      <span class="top"><b>03</b><small>Data sheet</small></span>
      <dl>
        <div><dt>Different monthly #1s</dt><dd>{leaders}</dd></div>
        <div><dt>Closest pair</dt><dd class="cap">{nameOf(pair.sourceArtistId)} + {nameOf(pair.targetArtistId)}</dd></div>
        <div><dt>Shared sessions</dt><dd>{pair.sharedSessions}</dd></div>
        <div><dt>Most new voices</dt><dd>{monthLabel(peak.month)}</dd></div>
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
