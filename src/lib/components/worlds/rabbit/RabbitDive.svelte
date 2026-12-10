<script>
  // WORLD 07 · Kapitel 1: Der Sturz. Eine echte Session, Song für Song. Der aktuelle Song steht groß in der Mitte,
  // frühere Cover fliegen nach außen vorbei, die Speedlines werden mit jedem Schritt dichter ("es geht immer tiefer").
  import { onDestroy, onMount } from 'svelte';
  import { setSound, playSample, preload, stop as stopSound, subscribe, subscribeEnabled } from '../../hardware/soundFx.js';
  import { findPreview } from '../../../audio/preview.js';
  import Ti from '../../hardware/Ti.svelte';
  import Cover from '../../portal/Cover.svelte';
  import { sessions, sessionsByYear, gravity, nameOf, coverOf, fmt, monthLabel, colorOf } from '../../shared/data.js';
  const paths = sessionsByYear.byYear['2026'];
    let st = $state(0), at = $state(0), playing = $state(false), began = $state(false), timer;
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
  const replayTop = $derived.by(() => { const c = {}; nodes.forEach((n) => { c[n.ti] = (c[n.ti] || 0) + 1; }); return Object.entries(c).filter(([, v]) => v > 1).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([ti, v]) => [P.tracks[ti].t, v]); });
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
  // Die Hörprobe jedes Songs wird vorab gesucht. "Fall in" startet den ersten Song direkt im Klick (Browser erlauben Ton nur dann),
  // jeder weitere startet beim Weiterschalten. "Pause" hält Song und Ablauf an. Jeder Song bleibt mit Ton HOLD ms, ohne Hörprobe 2,5 s.
  let snd = $state(false), nowSrc = $state(null), left = $state(0), stageEl = $state(null);
  $effect(() => subscribeEnabled((v) => (snd = !!v)));
  $effect(() => subscribe((v) => (nowSrc = v)));
  const HOLD = 12000, LEN = 16;
  const keyOf = (n) => `${st}-${n.i}`;
  const urls = new Map(), asked = new Map();   // Song -> Hörprobe (undefined = noch offen, null = keine gefunden)
  const tk = (n) => `${n.t.a}|${n.t.t}`;
  const loadPv = (n) => { const k = tk(n); if (!asked.has(k)) asked.set(k, findPreview(n.t.t, nameOf(n.t.a)).then((r) => { urls.set(k, r?.url ?? null); return urls.get(k); }).catch(() => { urls.set(k, null); return null; })); return asked.get(k); };
  $effect(() => { loadPv(now); const nx = nodes[now.i + 1]; if (nx) loadPv(nx); });
  onMount(() => { try { preload('spotify:warm'); } catch (e) { /* Spotify-Player wird erst beim Abspielen geladen */ } });
  // Wer wegscrollt, hört nichts mehr: Ablauf und Ton halten an.
  $effect(() => { if (!stageEl) return; const io = new IntersectionObserver(([e]) => { if (!e.isIntersecting && playing) stop(); }, { threshold: 0 }); io.observe(stageEl); return () => io.disconnect(); });
  function playCur() {
    const n = now, k = keyOf(n), go1 = (u) => { if (u) { try { playSample('sp', u, 0, LEN, false, null, true); } catch (e) { /* ohne Ton weiter */ } } };
    if (urls.has(tk(n))) go1(urls.get(tk(n))); else loadPv(n).then((u) => { if (playing && keyOf(now) === k) go1(u); });
  }
  function stop() { playing = false; clearTimeout(timer); left = 0; try { stopSound(); } catch (e) { /* nichts zu stoppen */ } }
  function step() {
    const t0 = Date.now(), n = now;
    const check = () => {
      const el = Date.now() - t0, known = urls.has(tk(n)), hear = snd && !!urls.get(tk(n)) && !!nowSrc;
      const wait = hear ? HOLD : (known ? 2500 : 6000);
      left = Math.max(1, Math.ceil((wait - el) / 1000));
      if (el < wait) { timer = setTimeout(check, 400); return; }
      if (at < N - 1) { at += 1; playCur(); step(); } else stop();
    };
    timer = setTimeout(check, 400);
  }
  function fall() {
    if (playing) return stop();
    if (done) at = 0;
    began = true;
    try { setSound(true); } catch (e) { /* Ton nicht möglich: es geht trotzdem weiter */ }
    playing = true; playCur(); step();
  }
  const go = (d) => { stop(); began = true; at = Math.max(0, Math.min(N - 1, at + d)); };
  const pick = (i) => { stop(); st = i; at = 0; began = false; };
  const key = (e) => { if (e.key === 'ArrowRight' || e.key === 'ArrowDown') { e.preventDefault(); go(1); } if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); go(-1); } };
  onDestroy(stop);
</script>

<div class="dv">
  <div class="pills" role="group" aria-label="Choose a session">
    {#each paths as p, i}<button class:on={i === st} aria-pressed={i === st} onclick={() => pick(i)}>{p.label}</button>{/each}
  </div>

  <div class="stage" class:fin={done} class:pre={!began && !done} bind:this={stageEl} style="--d:{depth}" tabindex="0" role="group" aria-label="Session, step {at + 1} of {N}. Use arrow keys." onkeydown={key}>
    <div class="aura top" aria-hidden="true"></div><div class="aura bot" aria-hidden="true"></div>
    <div class="wvs" class:calm={done} aria-hidden="true">{#each [0,1,2,3,4,5] as w}<i class="wv" style="--i:{w}"></i>{/each}</div>
    <div class="cms" aria-hidden="true">
      {#each COMETS as c, i}
        <i class="cm" class:on={i < 5 + Math.round(depth * 9)} style="--a:{c.a}deg;--dur:{c.dur}s;--del:{c.del}s;--len:{c.len}rem;--w:{c.w}rem;--h:{c.hue}"><b></b></i>
      {/each}
    </div>
    <div class="grain" aria-hidden="true"></div>
    {#if done}
    <div class="whole" aria-live="polite">
      <dl class="sum">
        <div><dt>Songs</dt><dd>{N}{P.truncated ? '+' : ''}</dd><small>in one sitting</small></div>
        <div><dt>Artists</dt><dd>{sumArtists}</dd><small>different ones</small></div>
        <div><dt>Minutes</dt><dd>{fmt(P.listeningMinutes)}</dd><small>of listening</small></div>
        <div><dt>Replays</dt><dd>{returns}</dd><small>songs I had already played in this session</small></div>
        <div><dt>Most songs</dt><dd class="nm">{nameOf(artistCount[0][0])}</dd><small>{artistCount[0][1]} of {N} songs</small></div>
      </dl>
      {#if replayTop.length}<p class="rp"><span>On repeat</span>{#each replayTop as [t, v]}<b>{t}<em>&nbsp;×{v}</em></b>{/each}</p>{/if}
    </div>
    {:else if !began}
    <div class="intro"><h4>{P.label}</h4><p>{P.note}</p><div class="fc"><span>{monthLabel(P.month)}</span><span>{P.trackCount} songs</span><span>{P.distinctArtists} {P.distinctArtists === 1 ? 'artist' : 'artists'}</span><span>{fmt(P.listeningMinutes)} min</span></div><button class="go" onclick={fall}><Ti kind="play" /> Explore this session</button></div>
    {:else}
    {#key now.i}
      <figure class="cur" class:back>
        <span class="art"><Cover src={coverOf(now.t.a, now.t.t)} label={now.t.t} round size="100%" /></span>
        {#if back}<b class="bk">Back again{now.n > 1 ? ` · ×${now.n} in a row` : ''}</b>{/if}
        <figcaption><span class="tt">{now.t.t}</span><span class="ar">{nameOf(now.t.a)}</span><span class="rel" aria-live="polite">{rel}</span></figcaption>
      </figure>
    {/key}
    {/if}
    {#if !done && began}<div class="num" aria-hidden="true"><b>{String(at + 1).padStart(2, '0')}</b><small>/ {N}</small></div>{/if}
    {#if !done && began}
    <div class="trail" role="group" aria-label="The songs before this one, oldest on the left">
      {#each trail as n, k (n.i)}
        <button class="tc" style="--o:{.45 + (k + 1) / trail.length * .55};--c:{colorOf(n.t.a)}" onclick={() => { stop(); began = true; at = n.i; }} aria-label="Go to song {n.i + 1}: {n.t.t}, {nameOf(n.t.a)}"><span class="cv"><Cover src={coverOf(n.t.a, n.t.t)} label={n.t.t} round size="100%" /></span><b>{n.i + 1}</b></button>
      {/each}
      <span class="tc now" aria-hidden="true"><b>{at + 1}</b></span>
    </div>
    {/if}
  </div>

  <div class="dock">
  {#if !done && began}
  <div class="ticks" role="group" aria-label="Jump to a song in this session">{#each nodes as n}<button class:cu={n.i === at} class:pa={n.i < at} class:rt={first[n.ti] !== n.i} style="--c:{colorOf(n.t.a)}" onclick={() => { stop(); began = true; at = n.i; }} aria-label="Song {n.i + 1}: {n.t.t}"></button>{/each}</div>
  <div class="key" aria-label="How to read the bar">
      <span>One stroke is one song, in the order they were played.</span>
      {#each artistCount.slice(0, 3) as [a, c]}<span class="kv"><i style="--c:{colorOf(a)}"></i>{nameOf(a)} · {c}</span>{/each}
      {#if artistCount.length > 3}<span class="kv more">+ {artistCount.length - 3} more</span>{/if}
      <span class="kv"><i class="ret"></i>Song heard earlier</span>
    </div>
  {/if}
  {#if began || done}
  <div class="ctl">
      <button onclick={() => go(-1)} aria-label="One song back" disabled={at === 0}><Ti kind="rew" /></button>
      <button class="fall" onclick={fall} aria-pressed={playing}><Ti kind={playing ? 'pause' : 'play'} /> {playing ? 'Pause' : done ? 'Fall in again' : 'Fall in'}</button>
      <button onclick={() => go(1)} aria-label="One song deeper" disabled={done}><Ti kind="ff" /></button>
    </div>
  <p class="nxt" aria-live="polite">{#if playing}Next song in {left || 1} s{/if}</p>
  {/if}
  </div>

</div>

<style>
  .dv { display: grid; justify-items: center; gap: clamp(.5rem, 1.5svh, 1.2rem); }
  .pills { display: flex; flex-wrap: wrap; justify-content: center; gap: .5rem; } .pills button { all: unset; cursor: pointer; padding: .55rem 1.3rem; border-radius: 999px; background: rgba(160,155,240,.12); font: 700 clamp(.9rem, 1.1vw, 1.2rem) var(--font-family, 'Syne', sans-serif); color: #cfcdfa; } .pills button:hover { background: rgba(160,155,240,.28); } .pills button.on { background: #a29bf0; color: #14122e; } .pills button:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  .intro { position: relative; z-index: 20; display: grid; justify-items: center; gap: clamp(.6rem, 1.8svh, 1.3rem); text-align: center; max-width: 56rem; animation: arrive .7s cubic-bezier(.15,.8,.2,1) both; } .intro h4 { margin: 0; font: 800 clamp(2rem, min(4.6vw, 7svh), 5rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; } .intro p { margin: 0; font: 600 clamp(1.15rem, min(1.9vw, 3.2svh), 2.2rem)/1.25 var(--font-body, 'DM Sans', sans-serif); color: #E4DFFF; } .intro .go { all: unset; cursor: pointer; display: inline-flex; align-items: center; gap: .7rem; margin-top: .6rem; padding: 1rem 2.4rem; border-radius: 999px; background: linear-gradient(135deg, #8fa4ff, #6b6cf5); color: #fff; font: 800 clamp(1.1rem, 1.5vw, 1.6rem) var(--font-family, 'Syne', sans-serif); box-shadow: 0 8px 30px rgba(107,108,245,.5); transition: transform .2s; } .intro .go:hover { transform: translateY(-2px); background: linear-gradient(135deg, #a3b4ff, #7f80ff); } .intro .go:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }
  .intro .go { all: unset; cursor: pointer; display: inline-flex; align-items: center; gap: .7rem; margin-top: clamp(.4rem, 1.5svh, 1rem); padding: .95rem 2.4rem; border-radius: 999px; background: linear-gradient(135deg, #8fa4ff, #6b6cf5); color: #fff; font: 800 clamp(1.1rem, 1.4vw, 1.5rem) var(--font-family, 'Syne', sans-serif); box-shadow: 0 8px 30px rgba(107,108,245,.45); transition: transform .2s; } .intro .go:hover { transform: translateY(-2px); } .intro .go:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }
  .intro .fc { display: flex; flex-wrap: wrap; justify-content: center; gap: .5rem; } .intro .fc span { padding: .35rem 1.1rem; border-radius: 999px; background: rgba(162,155,240,.16); border: 1px solid rgba(162,155,240,.4); font: 700 clamp(.95rem, min(1.3vw, 2.4svh), 1.45rem) var(--font-body, 'DM Sans', sans-serif); color: #E4DFFF; }
  .stage { position: relative; width: 100%; min-height: clamp(14rem, calc(100svh - 40rem), 38rem); border-radius: 28px; overflow: hidden; background: radial-gradient(circle at 50% 46%, rgba(110,90,255,.38) 0, rgba(60,44,170,.2) 24%, transparent 52%), #0f0d20; outline: none; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: clamp(.4rem, 1.2svh, .9rem); padding: clamp(2.4rem, 5svh, 3.4rem) 1.5rem .8rem; isolation: isolate; } .stage.pre { min-height: clamp(22rem, calc(100svh - 27rem), 42rem); } .stage.pre { min-height: clamp(22rem, calc(100svh - 24rem), 40rem); } .stage.fin { min-height: clamp(23rem, calc(100svh - 32rem), 44rem); padding: 2rem clamp(1rem, 3vw, 3rem); } .stage:focus-visible { box-shadow: 0 0 0 2px #8fa4ff; }
  /* Aura wie bei Wrapped: unscharfe Bögen oben und unten */
  .aura { position: absolute; left: -10%; right: -10%; height: 42%; z-index: -3; -webkit-mask: linear-gradient(var(--m), #000 5%, transparent 95%); mask: linear-gradient(var(--m), #000 5%, transparent 95%); filter: blur(14px); opacity: calc(.75 + var(--d) * .25); transition: opacity 1s; background: radial-gradient(ellipse 70% 100% at 50% var(--o), #0f0d20 0 18%, #4a3fe0 24%, #a39cff 31%, #D4CFFF 35%, #5b4df0 41%, #1c1560 52%, transparent 66%); } .aura.top { top: -8%; --o: 0%; --m: to bottom; } .aura.bot { bottom: -8%; --o: 100%; --m: to top; }
  .wvs { position: absolute; inset: 0; z-index: -3; pointer-events: none; }
  .calm .wv, .stage.fin .cm b { animation-play-state: paused; } .stage.fin .wv { animation: none; opacity: .22; transform: translate(-50%, -50%) scale(2.4); } .stage.fin .cm { opacity: 0; }
  .wv { position: absolute; left: 50%; top: 46%; width: 22rem; height: 15rem; border-radius: 50%; border: 3px solid rgba(143,134,255,.55); box-shadow: 0 0 2.4rem rgba(110,90,255,.45), inset 0 0 2.4rem rgba(110,90,255,.3); transform: translate(-50%, -50%) scale(.3); opacity: 0; animation: wave 12s cubic-bezier(.25,.5,.4,1) infinite; animation-delay: calc(var(--i) * -2s); filter: blur(1.5px); }
  .wv:nth-child(3n) { border-color: rgba(190,180,255,.5); box-shadow: 0 0 2.4rem rgba(160,150,255,.4), inset 0 0 2.4rem rgba(160,150,255,.25); } .wv:nth-child(6) { border-color: rgba(212,207,255,.4); box-shadow: 0 0 2rem rgba(212,207,255,.3), inset 0 0 2rem rgba(212,207,255,.2); }
  @keyframes wave { 0% { transform: translate(-50%, -50%) scale(.3); opacity: 0; } 12% { opacity: .9; } 100% { transform: translate(-50%, -50%) scale(5.2); opacity: 0; } }
  .key { display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: .3rem 1.6rem; max-width: 80rem; font: 500 clamp(1rem, 1.3vw, 1.45rem) var(--font-body, 'DM Sans', sans-serif); color: #cfcdfa; } .key .kv { display: inline-flex; align-items: center; gap: .5rem; color: #fff; } .key .kv i { width: 1.2rem; height: 1.2rem; border-radius: 3px; background: var(--c); } .key .kv i.ret { background: repeating-linear-gradient(135deg, rgba(255,255,255,.9) 0 2px, #2a2550 2px 5px); box-shadow: inset 0 0 0 1.5px #fff; } .key .more { color: #a9a7d8; }
  .sum { margin: 0; width: 100%; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: clamp(.6rem, 1.6vw, 1.6rem); } .sum div { display: grid; grid-template-rows: auto auto 1fr; gap: .25rem; justify-items: center; align-content: start; text-align: center; padding: clamp(1.4rem, 4svh, 2.6rem) .9rem; border-radius: 22px; background: rgba(162,155,240,.08); border: 1px solid rgba(162,155,240,.2); } .sum dt { font: 700 clamp(.9rem, 1.15vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #A29BF0; } .sum dd { margin: 0; font: 700 clamp(3rem, 5.6vw, 6.6rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; font-variant-numeric: tabular-nums; } .sum dd.nm { font-size: clamp(1.9rem, 3.2vw, 3.8rem); overflow-wrap: anywhere; line-height: 1.05; } .sum small { font: 500 clamp(1.05rem, 1.35vw, 1.55rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #B8B2E6; }
  .rp { display: flex; flex-wrap: wrap; justify-content: center; gap: .3rem 1.4rem; } .rp span { flex-basis: 100%; text-align: center; font: 700 clamp(.9rem, 1.15vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; text-transform: uppercase; color: #A29BF0; align-self: center; } .rp b { font: 700 clamp(1.3rem, 1.8vw, 2.1rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .rp em { font-style: normal; color: #D4CFFF; }
  @media (max-width: 800px) { .sum { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
  .cms { position: absolute; inset: 0; z-index: -2; } .cm { position: absolute; left: 50%; top: 50%; width: 0; height: 0; transform: rotate(var(--a)); opacity: 0; transition: opacity .8s; } .cm.on { opacity: 1; }
  .cm { -webkit-mask: radial-gradient(circle at 50% 50%, transparent 0 0, #000 0); } .cm b { position: absolute; left: calc(var(--w) / -2); top: 0; width: var(--w); height: var(--len); border-radius: 50% 50% 50% 50% / 14% 14% 86% 86%; background: linear-gradient(0deg, transparent, #5a4cf0 35%, #b9b2ff 80%, #e6e2ff 95%); opacity: .55; filter: blur(.6px) drop-shadow(0 0 .5rem #7b6cff); transform-origin: 50% 0; animation: fly var(--dur) cubic-bezier(.5, 0, .9, .6) var(--del) infinite; }
  @keyframes fly { 0% { transform: translateY(2rem) scaleY(.2); opacity: 0; } 15% { opacity: 1; } 100% { transform: translateY(70vmin) scaleY(2.6); opacity: .0; } }
  .grain { position: absolute; inset: 0; z-index: -1; opacity: .09; mix-blend-mode: screen; pointer-events: none; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .9 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
  .cur { position: relative; z-index: 20; margin: 0; display: grid; justify-items: center; gap: clamp(.3rem, .9svh, .7rem); animation: arrive .7s cubic-bezier(.15,.8,.2,1) both; }
  @keyframes arrive { 0% { opacity: 0; transform: scale(.4); filter: blur(4px); } 60% { opacity: 1; } 100% { opacity: 1; transform: none; filter: none; } }
  .art { display: block; width: clamp(4.2rem, 15svh, 10rem); aspect-ratio: 1; border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 5px #7b6cff, 0 0 0 9px rgba(123,108,255,.28), 0 0 90px 6px rgba(123,108,255,.55); } .cur.back .art { box-shadow: 0 0 0 5px #D4CFFF, 0 0 0 9px rgba(255,208,168,.3), 0 0 90px 6px rgba(255,208,168,.5); }
  .bk { padding: .3rem 1rem; border-radius: 999px; background: #D4CFFF; color: #1c0e24; font: 700 .75rem var(--font-family, 'Syne', sans-serif); letter-spacing: .08em; text-transform: uppercase; }
  figcaption { display: grid; justify-items: center; gap: .2rem; text-align: center; max-width: min(40rem, 88vw); } .tt { font: 800 clamp(1.2rem, min(2.2vw, 3.8svh), 2.4rem)/1.08 var(--font-family, 'Syne', sans-serif); color: #a29bf0; letter-spacing: -.02em; } .ar { font: 500 clamp(1rem, 1.5vw, 1.7rem) var(--font-body, 'DM Sans', sans-serif); color: #cfcdfa; }
  .num { position: absolute; z-index: 25; left: clamp(1rem, 3vw, 2.4rem); top: clamp(.8rem, 2.4vh, 1.6rem); display: flex; align-items: baseline; gap: .4rem; font-family: var(--font-family, 'Syne', sans-serif); } .num b { font-size: clamp(2.6rem, 6vw, 6rem); line-height: .9; font-weight: 800; color: #a29bf0; letter-spacing: -.04em; font-variant-numeric: tabular-nums; } .num small { font: 700 clamp(.9rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #a9a7d8; }
  .rel { margin-top: .2rem; font: 500 clamp(.8rem, .95vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #a9a7d8; max-width: 30rem; }
  .trail { position: relative; z-index: 25; display: flex; margin-top: clamp(.2rem, 1svh, .6rem); justify-content: center; align-items: center; gap: clamp(.5rem, 1.2vw, 1rem); }
  .tc { all: unset; cursor: pointer; position: relative; width: clamp(2.1rem, 3.2vw, 3rem); aspect-ratio: 1; opacity: var(--o); } .tc .cv { display: block; width: 100%; height: 100%; border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 2px rgba(212, 207, 255, .55); } .tc b { position: absolute; right: -.3rem; bottom: -.3rem; min-width: 1.35rem; padding: 0 .25rem; border-radius: 999px; background: #a29bf0; color: #14122e; font: 800 0.75rem/1.35rem var(--font-family, 'Syne', sans-serif); text-align: center; } .tc:hover { opacity: 1; } .tc:focus-visible { outline: 2px solid #fff; outline-offset: 3px; border-radius: 50%; }
  .tc.now { display: grid; place-items: center; border-radius: 50%; border: 2px dashed #a29bf0; opacity: 1; cursor: default; } .tc.now b { position: static; background: none; color: #a29bf0; font-size: 1rem; }
  .dock { width: 100%; display: grid; justify-items: center; gap: clamp(.8rem, 2vh, 1.3rem); }
  .ticks { width: 100%; display: flex; gap: 2px; height: .9rem; } .ticks button { all: unset; cursor: pointer; flex: 1; background: var(--c); opacity: .22; border-radius: 2px; } .ticks .pa { opacity: .7; } .ticks .cu { opacity: 1; height: 160%; align-self: center; box-shadow: 0 0 10px var(--c); } .ticks .rt { background-image: repeating-linear-gradient(135deg, rgba(255,255,255,.9) 0 2px, transparent 2px 5px); box-shadow: inset 0 0 0 1.5px #fff; } .ticks button:hover { opacity: 1; }
  .ctl { display: flex; gap: .8rem; align-items: center; justify-content: center; } .ctl button { all: unset; cursor: pointer; display: grid; place-items: center; width: 3.4rem; height: 3.4rem; border-radius: 50%; background: rgba(40,38,70,.85); color: #fff; backdrop-filter: blur(6px); } .ctl button:hover:not(:disabled) { background: rgba(80,76,140,.95); } .ctl button:disabled { opacity: .35; cursor: default; } .ctl button:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  .ctl .fall { grid-auto-flow: column; gap: .55rem; width: auto; min-width: 11rem; height: 3.4rem; padding: 0 2rem; border-radius: 999px; background: linear-gradient(135deg, #8fa4ff, #6b6cf5); color: #fff; font: 800 clamp(1rem, 1.2vw, 1.3rem) var(--font-family, 'Syne', sans-serif); } .ctl .fall:hover:not(:disabled) { background: linear-gradient(135deg, #a3b4ff, #7f80ff); }
  .nxt { margin: 0; font: 600 clamp(.95rem, 1.15vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #B8B2E6; text-align: center; min-height: 1.3em; }
  .whole { position: relative; z-index: 20; display: grid; gap: clamp(1rem, 2.6svh, 1.8rem); justify-items: center; width: 100%; } .whole p { margin: 0; font: 500 clamp(.9rem, 1.1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #cfcdfa; text-align: center; }
  .strip2 { display: flex; gap: 2px; width: 100%; height: 1.6rem; } .strip2 i { flex: 1; background: var(--c); border-radius: 2px; } .strip2 i.rt { box-shadow: inset 0 0 0 2px #D4CFFF; }
  @media (max-height: 780px) { .rel { display: none; } .stage { padding-top: 1.6rem; } .stage:not(.fin) { min-height: 13rem; } }
  @media (max-height: 690px) { .key { display: none; } }
  @media (prefers-reduced-motion: reduce) { .wv { animation: none; opacity: .2; transform: translate(-50%, -50%) scale(2); } .cm b { animation: none; opacity: .5; } .cur { animation: none; } }
</style>
