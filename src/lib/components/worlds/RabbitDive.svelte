<script>
  // WORLD 07 · Kapitel 1: Der Sturz. Eine echte Session, Song für Song. Der aktuelle Song steht groß in der Mitte,
  // frühere Cover fliegen nach außen vorbei, die Speedlines werden mit jedem Schritt dichter ("es geht immer tiefer").
  import { onDestroy } from 'svelte';
  import Ti from '../hardware/Ti.svelte';
  import SongPreview from '../hardware/SongPreview.svelte';
  import Cover from '../portal/Cover.svelte';
  import { sessions, sessionsByYear, gravity, nameOf, coverOf, fmt, monthLabel, colorOf } from './data.js';
  const paths = sessionsByYear.byYear['2026'];
    let st = $state(0), at = $state(0), playing = $state(false), timer;
  const P = $derived(paths[st]);
  const N = $derived(P.steps.length);
  const nodes = $derived(P.steps.map(([ti, n], i) => ({ i, ti, n, t: P.tracks[ti] })));
  const first = $derived.by(() => { const f = {}; nodes.forEach((n) => { if (!(n.ti in f)) f[n.ti] = n.i; }); return f; });
  const now = $derived(nodes[Math.min(at, N - 1)]);
  const prev = $derived(at > 0 ? nodes[at - 1] : null);
  const back = $derived(first[now.ti] !== now.i);
  const returns = $derived(nodes.filter((n) => first[n.ti] !== n.i).length);
  const artistCount = $derived.by(() => { const c = {}; nodes.forEach((n) => { c[n.t.a] = (c[n.t.a] || 0) + 1; }); return Object.entries(c).sort((a, b) => b[1] - a[1]); });
  const sumArtists = $derived(new Set(nodes.map((n) => n.t.a)).size);
  const done = $derived(N > 1 && at >= N - 1);
  const links = new Map(gravity.connections.map((c) => [[c.sourceArtistId, c.targetArtistId].sort().join('|'), c.sharedSessions]));
  const rel = $derived.by(() => {
    if (!prev) return 'The session starts here.';
    if (prev.t.a === now.t.a && prev.ti === now.ti) return 'The very same song again.';
    if (prev.t.a === now.t.a) return 'Same artist as the song before.';
    const sh = links.get([prev.t.a, now.t.a].sort().join('|'));
    return (back ? 'An earlier song comes back. ' : `From ${nameOf(prev.t.a)} to ${nameOf(now.t.a)}. `) + (sh ? `These two share ${fmt(sh)} sessions overall.` : '');
  });
  const trail = $derived(nodes.slice(Math.max(0, at - 6), at));
  const COMETS = Array.from({ length: 14 }, (_, i) => { const r = (n) => { const x = Math.sin(i * 91.7 + n * 13.3) * 43758.5453; return x - Math.floor(x); }; return { a: (i / 14) * 360 + r(1) * 8, dur: 4 + r(2) * 3.5, del: -r(3) * 4, len: 5 + r(4) * 9, w: .5 + r(5) * .9, hue: r(6) }; });
  const depth = $derived(N > 1 ? at / (N - 1) : 0);
  function stop() { playing = false; clearInterval(timer); }
  function fall() { if (playing) return stop(); playing = true; if (done) at = 0; timer = setInterval(() => { if (at < N - 1) at += 1; else stop(); }, 1100); }
  const go = (d) => { stop(); at = Math.max(0, Math.min(N - 1, at + d)); };
  const pick = (i) => { stop(); st = i; at = 0; };
  const key = (e) => { if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); go(-1); } };
  onDestroy(stop);
</script>

<div class="dv">
  <div class="pills" role="group" aria-label="Choose a session">
    {#each paths as p, i}<button class:on={i === st} aria-pressed={i === st} onclick={() => pick(i)}>{p.label}</button>{/each}
  </div>
  <p class="meta">{P.note} {monthLabel(P.month)} · {P.trackCount} songs · {P.distinctArtists} artists · {fmt(P.listeningMinutes)} min</p>

  <div class="stage" style="--d:{depth}" tabindex="0" role="group" aria-label="Session, step {at + 1} of {N}. Use arrow keys." onkeydown={key}>
    <div class="aura top" aria-hidden="true"></div><div class="aura bot" aria-hidden="true"></div>
    <div class="wvs" aria-hidden="true">{#each [0,1,2,3,4,5] as w}<i class="wv" style="--i:{w}"></i>{/each}</div>
    <div class="cms" aria-hidden="true">
      {#each COMETS as c, i}
        <i class="cm" class:on={i < 5 + Math.round(depth * 9)} style="--a:{c.a}deg;--dur:{c.dur}s;--del:{c.del}s;--len:{c.len}rem;--w:{c.w}rem;--h:{c.hue}"><b></b></i>
      {/each}
    </div>
    <div class="grain" aria-hidden="true"></div>
    {#key now.i}
      <figure class="cur" class:back>
        <span class="art"><Cover src={coverOf(now.t.a, now.t.t)} label={now.t.t} round size="100%" /></span>
        {#if back}<b class="bk">Back again{now.n > 1 ? ` · ×${now.n} in a row` : ''}</b>{/if}
        <figcaption><span class="tt">{now.t.t}</span><span class="ar">{nameOf(now.t.a)}</span><span class="rel" aria-live="polite">{rel}</span><SongPreview title={now.t.t} artist={nameOf(now.t.a)} size="sm" tone="#a39cff" auto /></figcaption>
      </figure>
    {/key}
    <div class="num" aria-hidden="true"><b>{String(at + 1).padStart(2, '0')}</b><small>/ {N}</small></div>
    <div class="trail" role="group" aria-label="The songs before this one, oldest on the left">
      {#each trail as n, k (n.i)}
        <button class="tc" style="--o:{.45 + (k + 1) / trail.length * .55};--c:{colorOf(n.t.a)}" onclick={() => { stop(); at = n.i; }} aria-label="Go to song {n.i + 1}: {n.t.t}, {nameOf(n.t.a)}"><span class="cv"><Cover src={coverOf(n.t.a, n.t.t)} label={n.t.t} round size="100%" /></span><b>{n.i + 1}</b></button>
      {/each}
      <span class="tc now" aria-hidden="true"><b>{at + 1}</b></span>
    </div>
  </div>

  <div class="dock">
  <div class="ticks" role="group" aria-label="Jump to a song in this session">{#each nodes as n}<button class:cu={n.i === at} class:pa={n.i < at} class:rt={first[n.ti] !== n.i} style="--c:{colorOf(n.t.a)}" onclick={() => { stop(); at = n.i; }} aria-label="Song {n.i + 1}: {n.t.t}"></button>{/each}</div>
  <div class="key" aria-label="How to read the bar">
      <span>One stroke is one song, in the order they were played.</span>
      {#each artistCount.slice(0, 4) as [a, c]}<span class="kv"><i style="--c:{colorOf(a)}"></i>{nameOf(a)} · {c}</span>{/each}
      {#if artistCount.length > 4}<span class="kv more">+ {artistCount.length - 4} more</span>{/if}
      <span class="kv"><i class="ret"></i>Song heard earlier</span>
    </div>
  <div class="ctl">
      <button onclick={() => go(-1)} aria-label="One song back" disabled={at === 0}><Ti kind="rew" /></button>
      <button class="fall" onclick={fall} aria-pressed={playing}><Ti kind={playing ? 'pause' : 'play'} /> {playing ? 'Pause' : done ? 'Fall in again' : 'Fall in'}</button>
      <button onclick={() => go(1)} aria-label="One song deeper" disabled={done}><Ti kind="ff" /></button>
    </div>
  </div>

  {#if done}
    <div class="whole" aria-live="polite">
      <div class="strip2" role="img" aria-label="All {N} steps, coloured by artist">{#each nodes as n}<i style="--c:{colorOf(n.t.a)}" class:rt={first[n.ti] !== n.i}></i>{/each}</div>
      <dl class="sum">
        <div><dt>Songs</dt><dd>{N}{P.truncated ? '+' : ''}</dd></div>
        <div><dt>Artists</dt><dd>{sumArtists}</dd></div>
        <div><dt>Minutes</dt><dd>{fmt(P.listeningMinutes)}</dd></div>
        <div><dt>Came back</dt><dd>{returns}</dd></div>
        <div><dt>Most songs</dt><dd class="nm">{nameOf(artistCount[0][0])}<small>{artistCount[0][1]} of {N}</small></dd></div>
      </dl>
    </div>
  {/if}
</div>

<style>
  .dv { display: grid; justify-items: center; gap: clamp(.8rem, 2vh, 1.3rem); }
  .pills { display: flex; flex-wrap: wrap; justify-content: center; gap: .5rem; } .pills button { all: unset; cursor: pointer; padding: .5rem 1.1rem; border-radius: 999px; background: rgba(160,155,240,.12); font: 700 clamp(.78rem, .95vw, 1.05rem) var(--font-family, 'Syne', sans-serif); color: #cfcdfa; } .pills button:hover { background: rgba(160,155,240,.28); } .pills button.on { background: #a29bf0; color: #14122e; } .pills button:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  .meta { margin: 0; font: 500 clamp(.85rem, 1vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #a9a7d8; }
  .stage { position: relative; width: 100%; height: clamp(36rem, 80vh, 48rem); border-radius: 28px; overflow: hidden; background: radial-gradient(circle at 50% 46%, rgba(110,90,255,.38) 0, rgba(60,44,170,.2) 24%, transparent 52%), #0f0d20; outline: none; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: clamp(1.4rem, 3.4vh, 2.4rem); padding: clamp(4rem, 9vh, 6rem) 1.5rem clamp(1.4rem, 3vh, 2rem); isolation: isolate; } .stage:focus-visible { box-shadow: 0 0 0 2px #8fa4ff; }
  /* Aura wie bei Wrapped: unscharfe Bögen oben und unten */
  .aura { position: absolute; left: -10%; right: -10%; height: 42%; z-index: -3; -webkit-mask: linear-gradient(var(--m), #000 5%, transparent 95%); mask: linear-gradient(var(--m), #000 5%, transparent 95%); filter: blur(14px); opacity: calc(.75 + var(--d) * .25); transition: opacity 1s; background: radial-gradient(ellipse 70% 100% at 50% var(--o), #0f0d20 0 18%, #4a3fe0 24%, #a39cff 31%, #3fd9b0 35%, #5b4df0 41%, #1c1560 52%, transparent 66%); } .aura.top { top: -8%; --o: 0%; --m: to bottom; } .aura.bot { bottom: -8%; --o: 100%; --m: to top; }
  .wvs { position: absolute; inset: 0; z-index: -3; pointer-events: none; }
  .wv { position: absolute; left: 50%; top: 46%; width: 22rem; height: 15rem; border-radius: 50%; border: 3px solid rgba(143,134,255,.55); box-shadow: 0 0 2.4rem rgba(110,90,255,.45), inset 0 0 2.4rem rgba(110,90,255,.3); transform: translate(-50%, -50%) scale(.3); opacity: 0; animation: wave 12s cubic-bezier(.25,.5,.4,1) infinite; animation-delay: calc(var(--i) * -2s); filter: blur(1.5px); }
  .wv:nth-child(3n) { border-color: rgba(120,200,255,.5); box-shadow: 0 0 2.4rem rgba(80,160,255,.4), inset 0 0 2.4rem rgba(80,160,255,.25); } .wv:nth-child(6) { border-color: rgba(80,230,190,.45); box-shadow: 0 0 2rem rgba(60,220,170,.3), inset 0 0 2rem rgba(60,220,170,.2); }
  @keyframes wave { 0% { transform: translate(-50%, -50%) scale(.3); opacity: 0; } 12% { opacity: .9; } 100% { transform: translate(-50%, -50%) scale(5.2); opacity: 0; } }
  .key { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: .4rem 1.2rem; max-width: 60rem; font: 500 clamp(.74rem, .85vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #a9a7d8; } .key .kv { display: inline-flex; align-items: center; gap: .4rem; color: #d6d4f6; } .key .kv i { width: .9rem; height: .9rem; border-radius: 3px; background: var(--c); } .key .kv i.ret { background: transparent; box-shadow: inset 0 0 0 2px #FFD0A8; } .key .more { color: #a9a7d8; }
  .sum { margin: 0; display: grid; grid-template-columns: repeat(5, auto); gap: clamp(1rem, 3vw, 3rem); justify-content: center; } .sum div { display: grid; gap: .2rem; justify-items: center; text-align: center; } .sum dt { font: 700 .66rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #a9a7d8; } .sum dd { margin: 0; font: 800 clamp(1.8rem, 3.2vw, 3.4rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #cfcdfa; font-variant-numeric: tabular-nums; } .sum dd.nm { font-size: clamp(1.2rem, 1.9vw, 2rem); display: grid; } .sum dd small { font: 500 .8rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: 0; color: #a9a7d8; }
  @media (max-width: 800px) { .sum { grid-template-columns: repeat(2, auto); } }
  .cms { position: absolute; inset: 0; z-index: -2; } .cm { position: absolute; left: 50%; top: 50%; width: 0; height: 0; transform: rotate(var(--a)); opacity: 0; transition: opacity .8s; } .cm.on { opacity: 1; }
  .cm { -webkit-mask: radial-gradient(circle at 50% 50%, transparent 0 0, #000 0); } .cm b { position: absolute; left: calc(var(--w) / -2); top: 0; width: var(--w); height: var(--len); border-radius: 50% 50% 50% 50% / 14% 14% 86% 86%; background: linear-gradient(0deg, transparent, #5a4cf0 35%, #b9b2ff 80%, #e6e2ff 95%); opacity: .55; filter: blur(.6px) drop-shadow(0 0 .5rem #7b6cff); transform-origin: 50% 0; animation: fly var(--dur) cubic-bezier(.5, 0, .9, .6) var(--del) infinite; }
  @keyframes fly { 0% { transform: translateY(2rem) scaleY(.2); opacity: 0; } 15% { opacity: 1; } 100% { transform: translateY(70vmin) scaleY(2.6); opacity: .0; } }
  .grain { position: absolute; inset: 0; z-index: -1; opacity: .09; mix-blend-mode: screen; pointer-events: none; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .9 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
  .cur { position: relative; z-index: 20; margin: 0; display: grid; justify-items: center; gap: clamp(.6rem, 1.6vh, 1.2rem); animation: arrive .7s cubic-bezier(.15,.8,.2,1) both; }
  @keyframes arrive { 0% { opacity: 0; transform: scale(.4); filter: blur(4px); } 60% { opacity: 1; } 100% { opacity: 1; transform: none; filter: none; } }
  .art { display: block; width: clamp(9rem, min(17vw, 28vh), 15rem); aspect-ratio: 1; border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 5px #7b6cff, 0 0 0 9px rgba(123,108,255,.28), 0 0 90px 6px rgba(123,108,255,.55); } .cur.back .art { box-shadow: 0 0 0 5px #FFD0A8, 0 0 0 9px rgba(255,208,168,.3), 0 0 90px 6px rgba(255,208,168,.5); }
  .bk { padding: .3rem 1rem; border-radius: 999px; background: #FFD0A8; color: #1c0e24; font: 700 .75rem var(--font-family, 'Syne', sans-serif); letter-spacing: .08em; text-transform: uppercase; }
  figcaption { display: grid; justify-items: center; gap: .2rem; text-align: center; max-width: min(40rem, 88vw); } .tt { font: 800 clamp(1.5rem, min(2.8vw, 5vh), 3rem)/1.08 var(--font-family, 'Syne', sans-serif); color: #a29bf0; letter-spacing: -.02em; } .ar { font: 500 clamp(1rem, 1.5vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); color: #cfcdfa; }
  .num { position: absolute; z-index: 25; left: clamp(1rem, 3vw, 2.4rem); top: clamp(.8rem, 2.4vh, 1.6rem); display: flex; align-items: baseline; gap: .4rem; font-family: var(--font-family, 'Syne', sans-serif); } .num b { font-size: clamp(2.6rem, 6vw, 6rem); line-height: .9; font-weight: 800; color: #a29bf0; letter-spacing: -.04em; font-variant-numeric: tabular-nums; } .num small { font: 700 clamp(.9rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #a9a7d8; }
  .rel { margin-top: .5rem; font: 500 clamp(.8rem, .95vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #a9a7d8; max-width: 30rem; }
  .trail { position: relative; z-index: 25; display: flex; margin-top: clamp(.4rem, 2vh, 1.4rem); justify-content: center; align-items: center; gap: clamp(.5rem, 1.2vw, 1rem); }
  .tc { all: unset; cursor: pointer; position: relative; width: clamp(2.6rem, 4.4vw, 4rem); aspect-ratio: 1; opacity: var(--o); } .tc .cv { display: block; width: 100%; height: 100%; border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 2px var(--c); } .tc b { position: absolute; right: -.3rem; bottom: -.3rem; min-width: 1.35rem; padding: 0 .25rem; border-radius: 999px; background: #a29bf0; color: #14122e; font: 800 .72rem/1.35rem var(--font-family, 'Syne', sans-serif); text-align: center; } .tc:hover { opacity: 1; } .tc:focus-visible { outline: 2px solid #fff; outline-offset: 3px; border-radius: 50%; }
  .tc.now { display: grid; place-items: center; border-radius: 50%; border: 2px dashed #a29bf0; opacity: 1; cursor: default; } .tc.now b { position: static; background: none; color: #a29bf0; font-size: 1rem; }
  .dock { width: 100%; display: grid; justify-items: center; gap: clamp(.8rem, 2vh, 1.3rem); }
  .ticks { width: 100%; display: flex; gap: 2px; height: .9rem; } .ticks button { all: unset; cursor: pointer; flex: 1; background: var(--c); opacity: .22; border-radius: 2px; } .ticks .pa { opacity: .7; } .ticks .cu { opacity: 1; height: 160%; align-self: center; box-shadow: 0 0 10px var(--c); } .ticks .rt { box-shadow: inset 0 0 0 1.5px #FFD0A8; } .ticks button:hover { opacity: 1; }
  .ctl { display: flex; gap: .8rem; align-items: center; justify-content: center; } .ctl button { all: unset; cursor: pointer; display: grid; place-items: center; width: 3.4rem; height: 3.4rem; border-radius: 50%; background: rgba(40,38,70,.85); color: #fff; backdrop-filter: blur(6px); } .ctl button:hover:not(:disabled) { background: rgba(80,76,140,.95); } .ctl button:disabled { opacity: .35; cursor: default; } .ctl button:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  .ctl .fall { grid-auto-flow: column; gap: .55rem; width: auto; min-width: 11rem; height: 3.4rem; padding: 0 2rem; border-radius: 999px; background: linear-gradient(135deg, #8fa4ff, #6b6cf5); color: #fff; font: 800 clamp(1rem, 1.2vw, 1.3rem) var(--font-family, 'Syne', sans-serif); } .ctl .fall:hover:not(:disabled) { background: linear-gradient(135deg, #a3b4ff, #7f80ff); }
  .whole { display: grid; gap: .5rem; justify-items: center; width: min(46rem, 100%); } .whole p { margin: 0; font: 500 clamp(.9rem, 1.1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #cfcdfa; text-align: center; }
  .strip2 { display: flex; gap: 2px; width: 100%; height: 1.6rem; } .strip2 i { flex: 1; background: var(--c); border-radius: 2px; } .strip2 i.rt { box-shadow: inset 0 0 0 2px #FFD0A8; }
  @media (prefers-reduced-motion: reduce) { .wv { animation: none; opacity: .2; transform: translate(-50%, -50%) scale(2); } .cm b { animation: none; opacity: .5; } .cur { animation: none; } }
</style>
