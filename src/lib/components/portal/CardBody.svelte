<script>
  // "Fundstück" im Portal: Dinge, die man aus einer Schublade kramt. Form je Karte (card.format): polaroid | cassette | sleeve | ticket.
  // Alle Zahlen, Cover und Stundenwerte stammen aus portal_data.json; nichts ist zufällig.
  import Cover from './Cover.svelte';
  import { shortTitle, fmtNum, fmtDate } from '../../portal/portalContent.js';
  let { card } = $props();
  const fmtKind = $derived(card.format ?? 'polaroid');
  const cb = $derived(card.comeback);
  const bars = $derived(card.habit?.bars ?? []);
  const years = (d) => (d / 365).toFixed(1);
  // Hauptbild und Titelzeilen je Kategorie (einheitlich für alle Formen)
  const pic = $derived(card.category === 'song' ? card.song.cover : card.category === 'artist' ? card.artist.image : cb?.cover ?? null);
  const picLabel = $derived(card.category === 'song' ? card.song.track : card.category === 'artist' ? card.artist.name : cb?.track ?? '');
  const title = $derived(card.category === 'song' ? shortTitle(card.song.track, 28) : card.category === 'artist' ? card.artist.name : card.category === 'comeback' ? shortTitle(cb.track, 28) : `${fmtNum(card.habit.hours)} hours`);
  const sub = $derived(card.category === 'song' ? card.song.artist : card.category === 'artist' ? (card.hours ? `${card.hours} hours in 2026, so far` : `${shortTitle(card.song.track, 22)} · ${card.date}`) : card.category === 'comeback' ? `${cb.artist} · ${fmtNum(cb.gapDays)} days apart` : `≈ ${card.habit.days} days of music · loudest at ${String(card.habit.peakHour).padStart(2, '0')}:00`);
  const stat = $derived(card.category === 'song' ? (card.minutes ? `${fmtNum(card.minutes)} min` : card.date) : card.category === 'artist' ? (card.hours ? `${card.hours} h` : '1st') : card.category === 'comeback' ? `${years(cb.gapDays)} yrs` : `${fmtNum(card.habit.hours)} h`);
</script>

{#if fmtKind === 'polaroid'}
  <div class="pol">
    <i class="tape" aria-hidden="true"></i>
    <div class="ph"><Cover src={pic} label={picLabel} size="100%" />
      {#if card.category === 'comeback'}<span class="then" aria-hidden="true">{cb.from.slice(0, 4)} → {cb.to.slice(0, 4)}</span>{/if}</div>
    <p class="hw">{card.marker}</p>
    <span class="yr">{card.year}</span>
    <span class="cap">{title}<small>{sub}</small></span>
  </div>

{:else if fmtKind === 'cassette'}
  <div class="cas" class:hab={card.category === 'habit'}>
    <div class="lbl">
      <span class="yr2">{card.year}</span>
      <p class="hw2">{card.marker}</p>
      {#if card.category === 'habit'}
        <div class="eq" role="img" aria-label="Listening by hour of the day, loudest at {card.habit.peakHour}:00">{#each bars as v, h (h)}<i class:pk={h === card.habit.peakHour} style="--v:{v}"></i>{/each}</div>
        <small class="ln">{fmtNum(card.habit.hours)} h · ≈ {card.habit.days} days · peak {String(card.habit.peakHour).padStart(2, '0')}:00</small>
      {:else}
        <small class="ln">{title} · {cb.artist}</small>
        <div class="gp" aria-hidden="true"><i></i><span>{fmtNum(cb.gapDays)} days</span><i></i></div>
      {/if}
    </div>
    <div class="win" aria-hidden="true"><span class="sp"></span><span class="tp"></span><span class="sp r"></span></div>
    <i class="foot" aria-hidden="true"></i>
    <b class="side">A</b>
  </div>

{:else if fmtKind === 'sleeve'}
  <div class="slv">
    <span class="disc" aria-hidden="true"></span>
    <div class="cv"><Cover src={pic} label={picLabel} size="100%" />
      <span class="stk">{card.marker}</span></div>
    <div class="sl-t"><b>{title}</b><span>{card.label} · {card.year}</span></div>
    <div class="trio">{#each card.covers ?? [] as c, i (c.uri)}<span style="--i:{i}"><Cover src={c.cover} label={c.track} size="2.3rem" /></span>{/each}</div>
  </div>

{:else}
  <div class="tkt" class:song={card.category === 'song'}>
    <div class="main">
      <span class="lab">{card.label}</span>
      <div class="row"><Cover src={pic} label={picLabel} size="4.4rem" />
        <div class="tx"><b>{title}</b><span>{sub}</span></div></div>
      <p class="hw3">{card.marker}</p>
    </div>
    <div class="stub"><b>{card.year}</b><span>ADMIT ONE</span><em>{stat}</em></div>
  </div>
{/if}

<style>
  /* ---------- Polaroid ---------- */
  .pol { position: relative; width: 100%; padding: .7rem .7rem 0; background: #f7f0e6; border-radius: .25rem; color: #2a1d12; box-shadow: 0 2px 0 #fff8 inset, 0 24px 50px rgba(4,1,12,.55), 0 0 calc(var(--focus, 0) * 50px) rgba(255,148,90,calc(var(--focus, 0) * .4)); transform: rotate(-2.2deg); }
  .ph { position: relative; aspect-ratio: 1; filter: sepia(.18) saturate(.92) contrast(1.03); } .ph :global(.cov) { border-radius: 0; box-shadow: inset 0 0 0 1px rgba(0,0,0,.18); }
  .then { position: absolute; left: .4rem; bottom: .4rem; padding: .15rem .5rem; background: rgba(255,248,236,.9); font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; color: #5c3b22; }
  .tape { position: absolute; z-index: 2; left: 50%; top: -.7rem; width: 5.2rem; height: 1.5rem; transform: translateX(-50%) rotate(2deg); background: rgba(255,214,150,.62); box-shadow: 0 2px 6px #0003; }
  .hw { margin: .55rem 0 .1rem; font: 400 1.55rem/1.05 var(--font-hand, 'Mansalva', cursive); color: #3a2414; transform: rotate(-1deg); min-height: 2.1em; }
  .yr { position: absolute; right: .9rem; top: .95rem; padding: .1rem .5rem; background: rgba(255,248,236,.92); font: 800 1.2rem var(--font-family, 'Syne', sans-serif); color: #c4471f; letter-spacing: -.03em; }
  .cap { display: block; padding: .15rem 0 .8rem; font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .02em; color: #5c4634; } .cap small { display: block; font-weight: 500; opacity: .75; }

  /* ---------- Kassette ---------- */
  .cas { position: relative; width: 100%; aspect-ratio: 1.58; border-radius: .7rem; background: linear-gradient(160deg, #e9ddc6, #cdbf9f); box-shadow: inset 0 0 0 2px #0002, inset 0 -10px 18px #0002, 0 24px 50px rgba(4,1,12,.55), 0 0 calc(var(--focus, 0) * 50px) rgba(246,96,185,calc(var(--focus, 0) * .35)); transform: rotate(1.6deg); color: #2a1d12; overflow: hidden; }
  .cas.hab { background: linear-gradient(160deg, #f4b9a0, #d9805f); }
  .lbl { position: absolute; left: 6%; right: 6%; top: 7%; height: 58%; padding: .35rem .6rem; border-radius: .35rem; background: repeating-linear-gradient(180deg, #fbf5e8 0 1.05rem, #e5d9bd 1.05rem 1.12rem); display: grid; grid-template-rows: auto auto 1fr auto; box-shadow: inset 0 0 0 1px #0002; }
  .yr2 { position: absolute; right: .55rem; top: .3rem; font: 800 1.25rem var(--font-family, 'Syne', sans-serif); color: #c4471f; letter-spacing: -.03em; }
  .hw2 { margin: 0; padding-right: 3.2rem; font: 400 1rem/1.05 var(--font-hand, 'Mansalva', cursive); color: #3a2414; }
  .ln { align-self: end; font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .06em; color: #5c4634; }
  .eq { align-self: end; display: flex; align-items: flex-end; gap: 1.5px; height: 1.5rem; } .eq i { flex: 1; height: calc(8% + var(--v) * 92%); background: #3a2414; border-radius: 1px; } .eq i.pk { background: #c4471f; }
  .gp { align-self: center; display: flex; align-items: center; gap: .35rem; } .gp i { flex: 1; border-top: 1.5px dashed #3a2414aa; } .gp span { font: 400 1rem var(--font-hand, 'Mansalva', cursive); color: #3a2414; white-space: nowrap; }
  .win { position: absolute; left: 24%; right: 24%; top: 71%; height: 17%; border-radius: 999px; background: #1a1210; display: flex; align-items: center; justify-content: space-between; padding: 0 .5rem; box-shadow: inset 0 0 0 2px #0006; }
  .sp { width: 1.15rem; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle, #e9ddc6 0 22%, #3a2e28 24% 100%); animation: spin 6s linear infinite; } .sp.r { animation-duration: 4.4s; } .tp { flex: 1; height: 2px; background: #5b4332; margin: 0 .3rem; }
  .foot { position: absolute; left: 14%; right: 14%; bottom: 0; height: 9%; background: #a89878; clip-path: polygon(0 0, 100% 0, 92% 100%, 8% 100%); }
  .side { position: absolute; left: 8%; bottom: 4%; font: 800 0.75rem var(--font-body, 'DM Sans', sans-serif); color: #0006; }
  @keyframes spin { to { transform: rotate(360deg); } }

  /* ---------- Plattenhülle ---------- */
  .slv { position: relative; width: 82%; padding-bottom: 0; transform: rotate(-1.6deg); }
  .disc { position: absolute; z-index: 0; left: 36%; top: 6%; width: 98%; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle, #F660B9 0 9%, #1a0f2c 10% 16%, transparent 17%), repeating-radial-gradient(circle, #241538 0 2px, #170c27 2px 4px); box-shadow: 0 10px 26px #0008; animation: spin 14s linear infinite; }
  .cv { position: relative; z-index: 1; aspect-ratio: 1; padding: .6rem; background: #efe3d1; box-shadow: 0 24px 50px rgba(4,1,12,.55), inset 0 0 0 1px #0002, 0 0 calc(var(--focus, 0) * 50px) rgba(255,148,90,calc(var(--focus, 0) * .4)); } .cv :global(.cov) { border-radius: 0; height: 100%; }
  .stk { position: absolute; left: .2rem; bottom: .9rem; max-width: 80%; padding: .3rem .7rem; background: #FFD0A8; transform: rotate(-3deg); font: 400 1.2rem/1.05 var(--font-hand, 'Mansalva', cursive); color: #3a2414; box-shadow: 0 4px 10px #0004; }
  .sl-t { position: relative; z-index: 1; display: grid; padding: .5rem 6rem .5rem .7rem; background: #efe3d1; color: #2a1d12; font-family: var(--font-body, 'DM Sans', sans-serif); } .sl-t b { font: 800 1.05rem var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; } .sl-t span { font-size: 0.75rem; letter-spacing: .14em; opacity: .65; text-transform: uppercase; }
  .trio { position: absolute; z-index: 2; right: -1.2rem; bottom: .2rem; display: flex; } .trio span { margin-left: -.6rem; } .trio span:first-child { margin-left: 0; }

  /* ---------- Ticket ---------- */
  .tkt { position: relative; width: 100%; display: grid; grid-template-columns: 1fr 4.6rem; border-radius: .5rem; color: #2a1d12; background: #ffb38a; box-shadow: 0 24px 50px rgba(4,1,12,.55), 0 0 calc(var(--focus, 0) * 50px) rgba(255,148,90,calc(var(--focus, 0) * .45)); transform: rotate(-1.4deg);
    -webkit-mask: radial-gradient(circle .55rem at 0 50%, transparent 98%, #000) left / 51% 100% no-repeat, radial-gradient(circle .55rem at 100% 50%, transparent 98%, #000) right / 51% 100% no-repeat; mask: radial-gradient(circle .55rem at 0 50%, transparent 98%, #000) left / 51% 100% no-repeat, radial-gradient(circle .55rem at 100% 50%, transparent 98%, #000) right / 51% 100% no-repeat; }
  .main { padding: .8rem .9rem .8rem 1.1rem; display: grid; gap: .45rem; } .main .lab { font: 800 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; color: #7a2f10; }
  .row { display: flex; gap: .7rem; align-items: center; } .row :global(.cov) { border-radius: .2rem; box-shadow: 0 4px 10px #0004; } .tx { display: grid; min-width: 0; } .tx b { font: 800 1.05rem/1.1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; } .tx span { font: 500 0.75rem/1.3 var(--font-body, 'DM Sans', sans-serif); opacity: .8; }
  .hw3 { margin: 0; font: 400 1.25rem/1.05 var(--font-hand, 'Mansalva', cursive); color: #5a2410; }
  .stub { display: grid; align-content: space-between; justify-items: center; padding: .8rem .4rem; border-left: 2px dashed #7a2f1088; background: #ff9d6b; } .stub b { font: 800 1.35rem var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; } .stub span { writing-mode: vertical-rl; font: 800 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; color: #7a2f10; } .stub em { font: 700 0.75rem 'Courier New', monospace; font-style: normal; }

  @media (prefers-reduced-motion: reduce) { .sp, .disc { animation: none; } }
</style>
