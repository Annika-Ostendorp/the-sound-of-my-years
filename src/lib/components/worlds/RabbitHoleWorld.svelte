<script>
  // WORLD 05 · The Listening Rabbit Hole (Szene 07). Kapitel: 1 Follow a session (Pfade, Schleifen, Verzweigungen) · 2 What sessions are made of.
  import { onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { sessions, nameOf, fmt, pct, monthLabel, colorOf } from './data.js';

  const paths = sessions.pathways;
  let pid = $state(paths[0].id);
  const P = $derived(paths.find((p) => p.id === pid));
  const W = 1000, H = 400, PX = 44;
  const laneOf = $derived.by(() => { const l = {}; let n = 0; for (const t of P.tracks) if (!(t.a in l)) l[t.a] = n++; return l; });
  const lanes = $derived(Object.keys(laneOf).length);
  const steps = $derived(P.steps);
  const stepX = $derived((W - 2 * PX) / Math.max(1, steps.length - 1));
  const nodes = $derived(steps.map(([ti, n], i) => ({ i, ti, n, t: P.tracks[ti], x: PX + i * stepX, y: 40 + (laneOf[P.tracks[ti].a] / Math.max(1, lanes - 1)) * (H - 100) })));
  const first = $derived.by(() => { const f = {}; nodes.forEach((n) => { if (!(n.ti in f)) f[n.ti] = n.i; }); return f; });
  const loops = $derived(nodes.filter((n) => first[n.ti] !== n.i));
  const curve = (a, b) => { const mx = (a.x + b.x) / 2; return `M${a.x} ${a.y} C${mx} ${a.y} ${mx} ${b.y} ${b.x} ${b.y}`; };
  const loopArc = (a, b) => { const mx = (a.x + b.x) / 2, h = Math.min(120, 30 + (b.x - a.x) / 6); return `M${a.x} ${a.y} Q${mx} ${Math.min(a.y, b.y) - h} ${b.x} ${b.y}`; };
  let at = $state(paths[0].steps.length - 1), playing = $state(false), timer;
  $effect(() => { pid; at = P.steps.length - 1; playing = false; clearInterval(timer); });
  function walk() { if (playing) { clearInterval(timer); playing = false; return; } playing = true; at = 0; timer = setInterval(() => { if (at < steps.length - 1) at += 1; else { clearInterval(timer); playing = false; } }, 260); }
  onDestroy(() => clearInterval(timer));
  const now = $derived(nodes[Math.min(at, nodes.length - 1)]);

  const hist = sessions.distributions.durationBins, hmax = Math.max(...hist.map((b) => b.count));
  const starts = sessions.hourlySessionStarts, smax = Math.max(...starts);
  const nart = sessions.distributions.artistCountBins, amax = Math.max(...nart.map((b) => b.sessions));
  const PL = { loop: 'The loop', wanderer: 'The wanderer', focus: 'The one-artist evening', steady: 'Steady', quick: 'Quick visit' };
  const binLabel = (b) => (b.maxMinutes >= 1440 ? `${b.minMinutes}+` : `${b.minMinutes}–${b.maxMinutes}`);
</script>

<section id="rabbit-hole" aria-label="World 05 · The listening rabbit hole">
  <WorldEntrance
    eyebrow="WORLD FIVE · SESSION PATHWAYS" numeral="05" title="The listening" em="rabbit hole."
    lead="Follow the unexpected routes between songs, repeats and discoveries."
    chips={[{ id: 'rabbit-follow', n: '01', label: 'Follow a session' }, { id: 'rabbit-anatomy', n: '02', label: 'What sessions are made of' }]}
    palette={{ a1: '#9ad0ff', a2: '#C39BFF', a3: '#F660B9', bg: '#0c0a1f' }} />

  <div class="tw-sec" style="--a1:#9ad0ff;--a2:#C39BFF;--a3:#F660B9;--bg:#0c0a1f">
    <div class="tw-glow"></div>
    <div class="tw-wrap">
      <div id="rabbit-follow">
        <div use:cinematicReveal><ChapterMark n={1} total={2} title="Follow a session" /></div>
        <h3 class="tw-h" use:cinematicReveal>Every session begins somewhere. <em>Where does it lead?</em></h3>
        <p class="tw-lead" use:cinematicReveal>A session is a run of songs with no pause longer than 30 minutes. Pick a recorded one and walk through it.</p>
        <div class="tw-row sel" use:cinematicReveal>{#each paths as p}<button class="tw-pick" class:on={p.id === pid} onclick={() => (pid = p.id)}>{p.label}</button>{/each}</div>
        <div class="tw-card pv" use:cinematicReveal={{ y: 40 }}>
          <div class="hd"><div><p class="tw-over">{P.note}</p><p class="tw-note">{monthLabel(P.month)} · started around {String(P.startHour).padStart(2, '0')}:00 · {P.trackCount} songs · {P.distinctArtists} artists · {fmt(P.listeningMinutes)} min{P.truncated ? ' · first ' + steps.length + ' steps shown' : ''}</p></div>
            <button class="tw-btn" onclick={walk} aria-pressed={playing}>{playing ? 'Pause' : 'Walk the path'}</button></div>
          <svg class="tw-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Path through {P.trackCount} songs of one listening session">
            {#each Object.entries(laneOf) as [a, l]}<g><line x1={PX - 20} x2={W - PX + 20} y1={40 + (l / Math.max(1, lanes - 1)) * (H - 100)} y2={40 + (l / Math.max(1, lanes - 1)) * (H - 100)} stroke="rgba(255,255,255,.06)" />{#if lanes <= 8}<text x="4" y={40 + (l / Math.max(1, lanes - 1)) * (H - 100) - 6} class="ln">{nameOf(a)}</text>{/if}</g>{/each}
            {#each nodes.slice(1) as n, k}{#if n.i <= at}<path d={curve(nodes[k], n)} fill="none" stroke={colorOf(n.t.a)} stroke-width="2.2" opacity=".75" class="seg" />{/if}{/each}
            {#each loops as n}{#if n.i <= at}<path d={loopArc(nodes[first[n.ti]], n)} fill="none" stroke="#FFD0A8" stroke-width="1.5" stroke-dasharray="3 5" opacity=".85" />{/if}{/each}
            {#each nodes as n}
              <g class="nd" class:on={n.i <= at} class:cur={n.i === at} transform="translate({n.x} {n.y})">
                <circle r={7 + Math.min(12, (n.n - 1) * 2.4)} fill={colorOf(n.t.a)} fill-opacity=".5" stroke={colorOf(n.t.a)} stroke-width="2" />
                {#if n.n > 1}<text class="rp" text-anchor="middle" dy=".35em">×{n.n}</text>{/if}
                {#if n.i === 0}<text class="st" text-anchor="middle" y="-22">START</text>{/if}
                <title>{n.t.t} · {nameOf(n.t.a)}</title>
              </g>
            {/each}
          </svg>
          <input class="tw-range" type="range" min="0" max={steps.length - 1} bind:value={at} aria-label="Position in the session" />
          <div class="now"><b>{now.t.t}</b><span>{nameOf(now.t.a)} · step {now.i + 1} of {steps.length}{now.n > 1 ? ` · played ${now.n} times in a row` : ''}{first[now.ti] !== now.i ? ' · a song from earlier returns' : ''}</span></div>
          <div class="leg"><span><i style="background:#FFD0A8"></i>replay: the same song again</span><span><i style="background:#C39BFF"></i>branch: a new artist</span></div>
        </div>
      </div>

      <div id="rabbit-anatomy" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={2} total={2} title="What sessions are made of" /></div>
        <h3 class="tw-h" use:cinematicReveal>{fmt(sessions.sessionCount)} sessions. <em>Five habits.</em></h3>
        <p class="tw-lead" use:cinematicReveal>The median session lasts {sessions.medianMinutes} minutes. I stay with the same artist in {pct(sessions.stayRate, 0)} of all song changes.</p>
        <div class="gr" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-card"><p class="tw-over">Session patterns</p>
            <ul class="pat">{#each Object.entries(sessions.patterns).sort((a, b) => b[1].count - a[1].count) as [k, v]}<li><span>{PL[k]}</span><i style="--w:{v.share * 100 * 2}%"></i><em>{pct(v.share, 0)}</em><small>{v.description}</small></li>{/each}</ul></div>
          <div class="tw-card"><p class="tw-over">How long?</p>
            <div class="bars">{#each hist as b}<div><i style="height:{(b.count / hmax) * 100}%"></i><span>{binLabel(b)}</span></div>{/each}</div><p class="tw-note">Minutes from first start to last end.</p></div>
          <div class="tw-card"><p class="tw-over">When do they start?</p>
            <div class="bars h24">{#each starts as c, h}<div><i style="height:{(c / smax) * 100}%"></i><span>{h % 6 === 0 ? String(h).padStart(2, '0') : ''}</span></div>{/each}</div><p class="tw-note">Hour of the first song.</p></div>
          <div class="tw-card"><p class="tw-over">How many artists?</p>
            <div class="bars">{#each nart as b}<div><i style="height:{(b.sessions / amax) * 100}%"></i><span>{b.artistCount === 10 ? '10+' : b.artistCount}</span></div>{/each}</div><p class="tw-note">Different artists per session.</p></div>
        </div>
        <div class="tw-card stt" use:cinematicReveal>
          <p class="tw-over">Where sessions begin</p>
          <div class="tw-row">{#each sessions.starters.artists.slice(0, 6) as [id, c]}<span class="tw-pick on">{nameOf(id)} <small>{c}</small></span>{/each}</div>
          <p class="tw-note">Artists that most often open a session. Most frequent opening songs: {sessions.starters.tracks.slice(0, 3).map(([t, a, c]) => `${t} (${nameOf(a)}, ${c}×)`).join(' · ')}.</p>
          <p class="tw-note">{sessions.method.policy}</p>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  .sel { margin-top: 1.6rem; } .pv { margin-top: 1.4rem; padding: 1rem 1.2rem; display: grid; gap: .8rem; }
  .hd { display: flex; justify-content: space-between; gap: 1rem; flex-wrap: wrap; align-items: start; }
  .ln { font-size: 10.5px; fill: #8c7fae !important; } .seg { stroke-dasharray: 1000; animation: dr .5s ease-out; } @keyframes dr { from { stroke-dashoffset: 400; } to { stroke-dashoffset: 0; } }
  .nd { opacity: .14; transition: opacity .4s; } .nd.on { opacity: 1; } .nd.cur circle { filter: drop-shadow(0 0 10px #fff); stroke: #fff; }
  .rp { font: 700 9px var(--font-body, 'DM Sans', sans-serif); fill: #fff !important; pointer-events: none; } .st { font: 700 9px var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; fill: #9ad0ff !important; }
  .now { display: grid; gap: .1rem; } .now b { font: 700 1.3rem var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; } .now span { font: 600 .8rem var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; }
  .leg { display: flex; gap: 1.4rem; flex-wrap: wrap; font: 600 .72rem var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; } .leg i { display: inline-block; width: 18px; height: 3px; margin-right: .4rem; vertical-align: middle; border-radius: 3px; }
  .gr { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-top: 2rem; }
  .pat { list-style: none; margin: .8rem 0 0; padding: 0; display: grid; gap: .8rem; } .pat li { position: relative; display: grid; grid-template-columns: 1fr auto; gap: 0 .6rem; padding-bottom: .55rem; } .pat span { font: 700 .9rem var(--font-body, 'DM Sans', sans-serif); } .pat em { font: normal 700 .85rem var(--font-body, 'DM Sans', sans-serif); color: #9ad0ff; } .pat small { grid-column: 1 / -1; font: 400 .7rem var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; } .pat i { position: absolute; left: 0; bottom: 0; height: 3px; width: min(100%, var(--w)); background: linear-gradient(90deg, var(--a1), var(--a3)); border-radius: 3px; }
  .bars { display: flex; align-items: end; gap: 5px; height: 130px; margin-top: .8rem; } .bars div { flex: 1; display: grid; grid-template-rows: 1fr auto; height: 100%; text-align: center; } .bars i { align-self: end; background: linear-gradient(var(--a1), var(--a2)); border-radius: 4px 4px 1px 1px; min-height: 2px; } .bars span { font: 600 .56rem var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; height: 1.1em; } .bars.h24 { gap: 2px; }
  .stt { margin-top: 1rem; display: grid; gap: .7rem; } .stt small { color: #CDB5D2; margin-left: .3rem; }
  @media (prefers-reduced-motion: reduce) { .seg { animation: none; } }
</style>
