<script>
  // Das Pack: acht Jahre, acht Karten. Ersetzt die Auswahl über Tickets/Fragenkarten: jede Welt ist eine Sammelkarte.
  // Hover/Fokus = kurze Klangprobe (Ton an), Klick = Sog in die Welt. Karte drehen (Ecke/Taste) zeigt Frage, Vermutung und Messung.
  import { onMount } from 'svelte';
  import Aura from './hardware/Aura.svelte';
  import TradingCard from './hardware/TradingCard.svelte';
  import ChromeGlyph from './hardware/ChromeGlyph.svelte';
  import portal from '../data/portal_data.json';
  import { setSound, soundOn, playSample, playMotif, stop } from './hardware/soundFx.js';

  // Alle Zahlen stammen aus src/lib/data (raye.yearly, gravity.artists, returning, sessions); Quelle je Karte in "src".
  const worlds = [
    { id: 'rhythm', to: 'rhythm', no: '02', title: 'A day measured in music', glyph: 'clock', tint: ['#4a3a8c', '#1d1240', '#3a1f5c'], hero: '17:00', unit: 'lauteste Stunde',
      q: 'Wann ist eigentlich mein Tag?', guess: 'Abends, nach dem Essen.', measured: 'Der Gipfel liegt um 17:00, am späten Nachmittag.', src: 'rhythm_2026_preview.json' },
    { id: 'gravity', to: 'gravity', no: '03', title: 'Artist gravity', glyph: 'orbit', tint: ['#7a2f7e', '#2a1040', '#5a1f4e'], hero: '3,9×', unit: 'RAYE gegen Platz 2',
      q: 'Wer zieht mich am stärksten an?', guess: 'Mehrere, ziemlich gleichmäßig.', measured: 'RAYE: 7.386 Minuten, Platz 2 hat 1.891.', src: 'gravity.json' },
    { id: 'eras', to: 'eras', no: '04', title: 'The eras', glyph: 'vinyl', tint: ['#3a4a9c', '#14204a', '#2a2a6c'], hero: '8', unit: 'Epochen',
      q: 'Habe ich mich je wirklich verändert?', guess: 'Kaum.', measured: 'Acht Epochen mit wechselnden Spitzenreitern.', src: 'eras.json' },
    { id: 'returning', to: 'returning', no: '05', title: 'Back again', glyph: 'crate', tint: ['#9c4a5a', '#3a1428', '#6c3a3a'], hero: '158', unit: 'starke Rückkehrer',
      q: 'Welche Lieder kommen zurück?', guess: 'Nur die großen Hits.', measured: '158 Lieder kamen nach mindestens 365 Tagen Pause zurück.', src: 'returning.json' },
    { id: 'raye', to: 'raye', no: '06', title: 'The one who stayed', glyph: 'star', tint: ['#a8283e', '#4a0f1c', '#7a1d2b'], hero: '16 %', unit: 'meiner Minuten 2026',
      q: 'Wer blieb, als alles weiterzog?', guess: 'RAYE. Das weiß ich schon.', measured: '2024: 2,7 %. 2026: 16,3 %.', src: 'raye.json', sample: { src: '/raye/berlin-concert.mp4', from: 40 }, photo: portal.raye.image },
    { id: 'rabbit', to: 'rabbit-hole', no: '07', title: 'The rabbit hole', glyph: 'radio', tint: ['#3a6a9c', '#142a4a', '#2a4a6c'], hero: '8.309', unit: 'Sessions',
      q: 'Wohin führt ein Lied, wenn ich ihm folge?', guess: 'Immer weiter weg vom Anfang.', measured: 'Eine typische Session dauert 23,6 Minuten.', src: 'sessions.json' },
    { id: 'expectation', to: 'expectation', no: '08', title: 'What I expected', glyph: 'check', tint: ['#7a5a9c', '#2a1a4a', '#5a3a6c'], hero: '7', unit: 'Vermutungen',
      q: 'Hatte ich recht mit mir selbst?', guess: 'Meistens.', measured: 'Die Auflösung kommt im letzten Kapitel.', src: 'reveal.json' },
  ];

  let host, fan, opened = $state(false), sound = $state(false), warp = $state(null), wEl, near = $state(false);
  let timer;
  onMount(() => {
    const io = new IntersectionObserver(([e]) => { near = e.isIntersecting; if (e.isIntersecting && !opened) timer = setTimeout(() => (opened = true), 7000); }, { threshold: .55 });
    io.observe(host); return () => { io.disconnect(); clearTimeout(timer); stop(); };
  });
  const open = () => { opened = true; clearTimeout(timer); if (sound) playMotif('portal'); };
  const toggleSound = () => { sound = setSound(!sound); if (sound) playMotif('portal'); };
  const hover = (w) => { if (!sound) return; w.sample ? playSample(w.id, w.sample.src, w.sample.from, 6) : playMotif(w.id); };
  function enter(w, e) {
    e.stopPropagation(); stop();
    const r = e.currentTarget.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height / 2;
    warp = { color: w.tint[0] };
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

<section class="pack" id="pack" bind:this={host} aria-label="Wähle eine Karte">
  <Aura pulse={opened ? .32 : .28} bpm={opened ? 11 : 9} />
  <header>
    <p class="eyebrow">Acht Jahre · acht Karten</p>
    <h2>Womit fängst <em>du</em> an?</h2>
    <button class="snd" onclick={toggleSound} aria-pressed={sound}>{sound ? 'Ton an' : 'Ton aus'}</button>
  </header>

  {#if !opened}
    <button class="foilpack" onclick={open} aria-label="Pack öffnen">
      <i class="sheen"></i><span class="k">Sammelkartenpack</span><span class="t">The Sound<br/>of My Years</span><span class="n">Nr. 1–8</span><span class="h">Zum Öffnen tippen</span>
    </button>
  {/if}

  <div class="fan" class:on={opened} bind:this={fan} role="list">
    {#each worlds as w, i}
      <div class="slot" role="listitem" style="--i:{i}">
        <TradingCard width="min(17.5rem, 70vw)" label={w.title} tint={w.tint} onhover={() => hover(w)} onleave={stop}>
          {#snippet front()}
            <span class="top"><b>{w.no}</b><small>Welt</small></span>
            <span class="glyph" class:photo={w.photo}>{#if w.photo}<img src={w.photo} alt="RAYE" loading="lazy" />{:else}<ChromeGlyph kind={w.glyph} uid={'g' + w.id} />{/if}</span>
            <span class="ttl">{w.title}</span>
            <span class="hero"><b>{w.hero}</b><small>{w.unit}</small></span>
            <button class="go" onclick={(e) => enter(w, e)} onkeydown={(e) => e.stopPropagation()}>Hineingehen <i>→</i></button>
          {/snippet}
          {#snippet back()}
            <span class="top"><b>{w.no}</b><small>Frage an die Daten</small></span>
            <span class="q">{w.q}</span>
            <small class="k">Meine Erinnerung</small><span class="hand">{w.guess}</span>
            <small class="k">Gemessen</small><span class="meas">{w.measured}</span>
            <button class="go" onclick={(e) => enter(w, e)} onkeydown={(e) => e.stopPropagation()}>Hineingehen <i>→</i></button>
          {/snippet}
        </TradingCard>
      </div>
    {/each}
  </div>

  {#if opened}<div class="nav"><button onclick={() => scrollBy(-1)} aria-label="Zurück">←</button><span>Karte antippen, um sie umzudrehen</span><button onclick={() => scrollBy(1)} aria-label="Weiter">→</button></div>{/if}
  {#if warp}<div class="warp" bind:this={wEl} style="--c:{warp.color}" aria-hidden="true"></div>{/if}
</section>

<style>
  .pack { position: relative; min-height: 100svh; display: grid; align-content: center; justify-items: center; gap: clamp(1.4rem, 4vh, 3rem); padding: clamp(4rem, 10vh, 7rem) 0 clamp(5rem, 12vh, 8rem); overflow: hidden; background: #0b0716; color: #f8eee8; font-family: var(--font-body, 'DM Sans', sans-serif); isolation: isolate; }
  .pack > :global(:not(.aura)) { position: relative; z-index: 1; }
  header { text-align: center; padding: 0 1.2rem; }
  .eyebrow { margin: 0 0 .9rem; font: 500 .68rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .28em; text-transform: uppercase; color: #cdb5d2; }
  h2 { margin: 0; font: 400 clamp(2.4rem, 6.4vw, 5.6rem)/1.02 var(--font-editorial, Georgia, serif) !important; font-size: clamp(2.4rem, 6.4vw, 5.6rem) !important; letter-spacing: -.01em; } h2 em { color: #f660b9; }
  .snd { margin-top: 1.4rem; background: rgba(255,255,255,.06); border: 1px solid rgba(195,155,255,.45); color: #e6d0e4; border-radius: 99px; padding: .5rem 1.1rem; font: 600 .64rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; cursor: pointer; } .snd[aria-pressed='true'] { background: #f660b9; border-color: #f660b9; color: #1b0c2c; }
  .foilpack { position: absolute !important; z-index: 3 !important; top: 50%; left: 50%; width: min(17rem, 62vw); aspect-ratio: 5 / 7.4; transform: translate(-50%, -38%); border: 0; border-radius: 1rem; cursor: pointer; overflow: hidden; display: grid; align-content: space-between; justify-items: start; padding: 1.4rem; text-align: left; color: #14091f;
    background: linear-gradient(125deg, #f6e9ff, #b8d6ff 25%, #ffe0f0 45%, #c9ffe6 62%, #ffe6b8 80%, #e9d1ff); box-shadow: 0 2rem 4rem rgba(0,0,0,.6), 0 0 6rem rgba(246,96,185,.35); animation: bob 3.2s ease-in-out infinite; }
  .foilpack .sheen { position: absolute; inset: -40%; background: linear-gradient(100deg, transparent 40%, rgba(255,255,255,.75) 50%, transparent 60%); animation: sheen 3.4s linear infinite; }
  .foilpack .t { position: relative; font: 400 2.4rem/.98 var(--font-editorial, Georgia, serif); } .foilpack .k, .foilpack .n, .foilpack .h { position: relative; font: 700 .6rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; }
  @keyframes bob { 50% { transform: translate(-50%, -42%) rotate(-1.2deg); } } @keyframes sheen { to { transform: translateX(60%); } }
  .fan { display: flex; width: 100%; overflow-x: auto; scroll-snap-type: x proximity; padding: 3.5rem max(4vw, 1.4rem) 4rem; scrollbar-width: none; opacity: 0; pointer-events: none; }
  .fan::-webkit-scrollbar { display: none; } .fan.on { opacity: 1; pointer-events: auto; }
  .slot { flex: 0 0 auto; scroll-snap-align: center; margin-left: -.5rem; opacity: 0; transform: translateY(40px) rotate(calc((var(--i) - 3.5) * 2.2deg)) scale(.8); transition: opacity .7s, transform 1s cubic-bezier(.2,.9,.2,1), margin .4s; transition-delay: calc(var(--i) * 90ms); }
  .slot:first-child { margin-left: 0; } .fan.on .slot { opacity: 1; transform: none; }
  .fan.on .slot:hover, .fan.on .slot:focus-within { z-index: 5; transform: translateY(-1.4rem) scale(1.05); transition-delay: 0s; }
  .top { display: flex; justify-content: space-between; align-items: baseline; } .top b { font: 400 1.4rem var(--font-editorial, Georgia, serif); color: #ffb98e; } .top small, .k { font: 600 .52rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; }
  .glyph { display: block; width: 56%; aspect-ratio: 1; margin: 6% auto 0; }
  .glyph.photo { border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 .22rem #120c24, 0 0 0 .3rem rgba(255,226,180,.85), 0 .8rem 1.6rem rgba(0,0,0,.55); } .glyph img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .ttl { display: block; margin-top: 6%; font: 400 1.5rem/1.05 var(--font-editorial, Georgia, serif); color: #f8eee8; }
  .hero { position: absolute; left: 8%; right: 8%; bottom: 18%; display: grid; border-top: 1px solid rgba(195,155,255,.35); padding-top: .5rem; } .hero b { font: 700 1.9rem/1 var(--font-body, 'DM Sans', sans-serif); color: #ffb98e; letter-spacing: -.02em; } .hero small { font: 500 .6rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #cdb5d2; margin-top: .25rem; }
  .q { display: block; margin: 1.2rem 0 1rem; font: 400 1.35rem/1.12 var(--font-editorial, Georgia, serif); } .hand { display: block; margin: .3rem 0 .9rem; font: 400 1.15rem/1.25 var(--font-hand, 'Mansalva', cursive); color: #ffd0a8; } .meas { display: block; margin-top: .3rem; font: 500 .86rem/1.4 var(--font-body, 'DM Sans', sans-serif); color: #f8eee8; }
  .go { position: absolute; left: 8%; right: 8%; bottom: 5%; border: 0; border-radius: 99px; padding: .55rem .9rem; background: #f660b9; color: #1b0c2c; font: 700 .62rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; cursor: pointer; display: flex; justify-content: space-between; align-items: center; z-index: 6; } .go:hover { background: #ff945a; } .go i { font-style: normal; }
  .nav { display: flex; align-items: center; gap: 1.2rem; font: 500 .62rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #cdb5d2; } .nav button { width: 2.6rem; height: 2.6rem; border-radius: 50%; border: 1px solid rgba(195,155,255,.45); background: rgba(255,255,255,.05); color: #f8eee8; cursor: pointer; font-size: 1rem; } .nav button:hover { background: #f660b9; color: #1b0c2c; }
  .warp { position: fixed !important; inset: 0; z-index: 200 !important; background: radial-gradient(circle at 50% 50%, #fff3ee, var(--c) 35%, #0b0716 100%); }
  @media (prefers-reduced-motion: reduce) { .foilpack, .foilpack .sheen { animation: none; } .slot { transition: none; } }
</style>
