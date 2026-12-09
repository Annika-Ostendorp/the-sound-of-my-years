<script>
  // Sammelkarte am Ende von Welt 04. Vorderseite: längste Epoche. Rückseite: Datenblatt ohne Wiederholung der Beats
  // (Leader-Zahl, 87-%-Echo) und ohne den Déjà-vu-Vergleich aus Kapitel 3.
  import TradingCard from '../hardware/TradingCard.svelte';
  import ChromeGlyph from '../hardware/ChromeGlyph.svelte';
  import { eras, nameOf } from '../worlds/data.js';
  const list = eras.eras;
  const longest = list.reduce((b, e) => (e.months > b.months ? e : b));
  const first = list[0].top[0][0], latest = list.at(-1).top[0][0];
  const lead = {}; list.forEach((e) => { lead[e.top[0][0]] = (lead[e.top[0][0]] ?? 0) + 1; });
  const returned = Object.values(lead).filter((n) => n > 1).length;
  let { bare = false, width = 'min(18rem, 76vw)' } = $props();
  let flipped = $state(false);
</script>

<section class="rc" class:bare aria-label="Collectible card for world four">
  {#if !bare}<p class="over">World four · collected</p>{/if}
  <TradingCard {width} label="Collectible card: the eras" tint={['#2a3a8c', '#14204a', '#4a2a6c']} serial="03 / 07" bind:flipped>
    {#snippet front()}
      <span class="top"><b>04</b><small>World</small></span>
      <span class="glyph"><ChromeGlyph kind="vinyl" uid="rc-vinyl" /></span>
      <span class="ttl">The eras</span>
      <span class="hero"><b>{longest.months} months</b><small>my longest era</small></span>
      <span class="hint">Tap to flip</span>
    {/snippet}
    {#snippet back()}
      <span class="top"><b>04</b><small>Data sheet</small></span>
      <dl>
        <div><dt>Eras</dt><dd>{list.length}</dd></div>
        <div><dt>First era led by</dt><dd class="cap">{nameOf(first)}</dd></div>
        <div><dt>Current era led by</dt><dd class="cap">{nameOf(latest)}</dd></div>
        <div><dt>Leaders who returned</dt><dd>{returned}</dd></div>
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
