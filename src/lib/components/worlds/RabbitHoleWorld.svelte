<script>
  // WORLD 07 · The Listening Rabbit Hole. Kapitel 1: Spirale (eine Session als Abstieg, mit Wiederholungen und Verzweigungen) · 2: Was Sessions ausmacht (Donuts, LED-Säulen, Starter).
  import { onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { sessions, nameOf, imgOf, fmt, pct, monthLabel, colorOf } from './data.js';

  const paths = sessions.pathways;
  let pid = $state(paths[0].id);
  const P = $derived(paths.find((p) => p.id === pid));
  const steps = $derived(P.steps);
  const N = $derived(steps.length);
  // Spirale: außen = Anfang, innen = tiefer im Kaninchenbau
  const TURNS_PER = 13;
  const nodes = $derived(steps.map(([ti, n], i) => {
    const th = (i / TURNS_PER) * Math.PI * 2 - Math.PI / 2, r = 43 - (i / Math.max(1, N - 1)) * 26;
    return { i, ti, n, t: P.tracks[ti], th, x: 50 + Math.cos(th) * r, y: 50 + Math.sin(th) * r, size: 4.4 + Math.min(4, (n - 1) * 0.9) };
  }));
  const first = $derived.by(() => { const f = {}; nodes.forEach((n) => { if (!(n.ti in f)) f[n.ti] = n.i; }); return f; });
  const returns = $derived(nodes.filter((n) => first[n.ti] !== n.i));
  const line = $derived(nodes.map((n, i) => `${i ? 'L' : 'M'}${n.x.toFixed(2)} ${n.y.toFixed(2)}`).join(' '));
  let at = $state(0), playing = $state(false), timer;
  $effect(() => { pid; at = P.steps.length - 1; stop(); });
  function stop() { playing = false; clearInterval(timer); }
  function walk() { if (playing) return stop(); playing = true; at = 0; timer = setInterval(() => { if (at < N - 1) at += 1; else stop(); }, 520); }
  onDestroy(() => clearInterval(timer));
  const now = $derived(nodes[Math.min(at, N - 1)]);
  const turn = $derived(-((now.th * 180) / Math.PI + 90) * 0.55);
  const KIND = { loop: 'Same song, again and again', wanderer: 'A new artist every few songs', focus: 'One artist, all evening', night: 'Deep into the night', morning: 'A morning ritual', recent: 'My most recent long session' };

  const hist = sessions.distributions.durationBins, hmax = Math.max(...hist.map((b) => b.count));
  const starts = sessions.hourlySessionStarts, smax = Math.max(...starts);
  const nart = sessions.distributions.artistCountBins, amax = Math.max(...nart.map((b) => b.sessions));
  const PL = { loop: 'The loop', wanderer: 'The wanderer', focus: 'One-artist evening', steady: 'Steady', quick: 'Quick visit' };
  const PC = { loop: '#F660B9', wanderer: '#9ad0ff', focus: '#FF945A', steady: '#C39BFF', quick: '#FFD0A8' };
  const binLabel = (b) => (b.maxMinutes >= 1440 ? `${b.minMinutes}+` : `${b.minMinutes}–${b.maxMinutes}`);
  const pats = Object.entries(sessions.patterns).sort((a, b) => b[1].count - a[1].count);
</script>

<section id="rabbit-hole" aria-label="World 07 · The listening rabbit hole">
  <WorldEntrance kind="spiral"
    eyebrow="WORLD SEVEN · SESSION PATHWAYS" numeral="07" title="The listening" em="rabbit hole."
    lead="One song leads to the next, and suddenly it is three hours later."
    chips={[{ id: 'rabbit-follow', n: '01', label: 'Fall into a session' }, { id: 'rabbit-anatomy', n: '02', label: 'What sessions are made of' }]}
    palette={{ a1: '#9ad0ff', a2: '#C39BFF', a3: '#F660B9', bg: '#0c0a1f' }} />

  <div class="tw-sec flat" style="--a1:#9ad0ff;--a2:#C39BFF;--a3:#F660B9;--bg:#0c0a1f">
    <div class="tw-glow"></div>
      <div id="rabbit-follow" class="vch">
        <div class="vch-head">
          <div>
            <div use:cinematicReveal><ChapterMark n={1} total={2} title="Fall into a session" /></div>
            <h3 class="vch-h" use:cinematicReveal>Every session begins somewhere. <em>Where does it lead?</em></h3>
            <p class="vch-q"><b>THE QUESTION</b>How does one song lead to the next, and when do I get lost?</p>
          </div>
          <ol class="how" use:cinematicReveal>
            <li><span>A <b>session</b> is a run of songs with no pause longer than 30 minutes. <b>Pick one</b> on the right.</span></li>
            <li><span>Press <b>Fall in</b> and follow the spiral inward. Big discs are songs I replayed.</span></li>
            <li><span>A <b>dashed line</b> means an earlier song came back.</span></li>
          </ol>
        </div>
        <div class="hole" use:cinematicReveal={{ y: 50 }}>
          <div class="spi">
            <div class="turn" style="transform:rotate({turn}deg)">
              <svg viewBox="0 0 100 100" aria-hidden="true">
                <circle cx="50" cy="50" r="44" fill="none" stroke="rgba(154,208,255,.1)" /><circle cx="50" cy="50" r="30" fill="none" stroke="rgba(195,155,255,.1)" /><circle cx="50" cy="50" r="17" fill="none" stroke="rgba(246,96,185,.12)" />
                <path d={line} fill="none" stroke="rgba(255,255,255,.12)" stroke-width=".5" vector-effect="non-scaling-stroke" />
                {#each nodes.slice(1) as n, k}{#if n.i <= at}<line x1={nodes[k].x} y1={nodes[k].y} x2={n.x} y2={n.y} stroke={colorOf(n.t.a)} stroke-width="3" stroke-linecap="round" vector-effect="non-scaling-stroke" opacity=".85" />{/if}{/each}
                {#each returns as n}{#if n.i <= at}<line x1={nodes[first[n.ti]].x} y1={nodes[first[n.ti]].y} x2={n.x} y2={n.y} stroke="#FFD0A8" stroke-width="2" stroke-dasharray="4 6" vector-effect="non-scaling-stroke" opacity=".9" />{/if}{/each}
              </svg>
              {#each nodes as n (n.i)}
                <button class="nd" class:on={n.i <= at} class:cur={n.i === at} class:rep={n.n > 1} style="left:{n.x}%;top:{n.y}%;--s:{n.size}cqw;--c:{colorOf(n.t.a)};--u:{-turn}deg" onclick={() => { stop(); at = n.i; }} aria-label="Step {n.i + 1}: {n.t.t}, {nameOf(n.t.a)}">
                  <Cover src={imgOf(n.t.a)} label={nameOf(n.t.a)} round size="100%" />
                  {#if n.n > 1}<b>×{n.n}</b>{/if}
                </button>
              {/each}
            </div>
            <div class="eye" aria-hidden="true"></div>
          </div>
          <aside class="side">
            <div class="tw-row sel">{#each paths as p}<button class="tw-pick" class:on={p.id === pid} onclick={() => (pid = p.id)}>{p.label}</button>{/each}</div>
            <p class="tw-over">{KIND[P.id.slice(2)] ?? P.label}</p>
            <p class="tw-note">{monthLabel(P.month)} · started around {String(P.startHour).padStart(2, '0')}:00 · {P.trackCount} songs · {P.distinctArtists} artists · {fmt(P.listeningMinutes)} min{P.truncated ? ` · first ${N} steps shown` : ''}</p>
            <div class="nowp tw-card" aria-live="polite">
              <Cover src={imgOf(now.t.a)} label={nameOf(now.t.a)} round size="clamp(5rem, 7vw, 9rem)" />
              <div><p class="tw-over">Step {now.i + 1} of {N}</p><p class="tw-big">{now.t.t}</p><p class="tw-note">{nameOf(now.t.a)}{now.n > 1 ? ` · played ${now.n} times in a row` : ''}{first[now.ti] !== now.i ? ' · an earlier song returns' : ''}</p></div>
            </div>
            <div class="tw-row"><button class="tw-btn" onclick={walk} aria-pressed={playing}>{playing ? '❚❚ Pause' : '▶ Fall in'}</button><button class="tw-btn" onclick={() => { stop(); at = Math.max(0, at - 1); }}>← Back</button><button class="tw-btn" onclick={() => { stop(); at = Math.min(N - 1, at + 1); }}>Next →</button></div>
          </aside>
        </div>
      </div>

      <div id="rabbit-anatomy" class="vch">
        <div class="vch-head">
          <div>
            <div use:cinematicReveal><ChapterMark n={2} total={2} title="What sessions are made of" /></div>
            <h3 class="vch-h" use:cinematicReveal>{fmt(sessions.sessionCount)} sessions. <em>Five habits.</em></h3>
            <p class="vch-q"><b>THE QUESTION</b>What does a typical session of mine look like?</p>
          </div>
          <ol class="how" use:cinematicReveal>
            <li><span>The <b>five rings</b> sort all sessions into habits. The ring shows the share of sessions.</span></li>
            <li><span>The <b>LED columns</b> count sessions by length, start hour and number of artists. Taller means more.</span></li>
            <li><span>The median session lasts <b>{sessions.medianMinutes} minutes</b>. In {pct(sessions.stayRate, 0)} of song changes I stay with the same artist.</span></li>
          </ol>
        </div>
        <div class="pats" use:cinematicReveal={{ y: 40 }}>
          {#each pats as [k, v]}
            <div class="pt tw-card"><div class="don" style="--p:{v.share * 360}deg;--c:{PC[k]}"><b>{pct(v.share, 0)}</b></div><p class="tw-big">{PL[k]}</p><p class="tw-note">{v.description}</p></div>
          {/each}
        </div>
        <div class="gr" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-card"><p class="tw-over">How long? (minutes)</p><div class="led">{#each hist as b}<div><i style="--h:{(b.count / hmax) * 100}%"></i><span>{binLabel(b)}</span></div>{/each}</div></div>
          <div class="tw-card"><p class="tw-over">When do they start? (hour)</p><div class="led h24">{#each starts as c, h}<div><i style="--h:{(c / smax) * 100}%"></i><span>{h % 3 === 0 ? String(h).padStart(2, '0') : ''}</span></div>{/each}</div></div>
          <div class="tw-card"><p class="tw-over">How many artists?</p><div class="led">{#each nart as b}<div><i style="--h:{(b.sessions / amax) * 100}%"></i><span>{b.artistCount === 10 ? '10+' : b.artistCount}</span></div>{/each}</div></div>
        </div>
        <div class="tw-card stt" use:cinematicReveal>
          <p class="tw-over">Where sessions begin</p>
          <div class="starters">{#each sessions.starters.artists.slice(0, 6) as [id, c]}<span><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(2.6rem, 4vh, 4.4rem)" /><b>{nameOf(id)}</b><small>{c} sessions</small></span>{/each}</div>
          <p class="tw-note">Most frequent opening songs: {sessions.starters.tracks.slice(0, 3).map(([t, a, c]) => `${t} (${nameOf(a)}, ${c}×)`).join(' · ')}.</p>
                  </div>
      </div>
  </div>
</section>

<style>
  .sel { margin-top: 1.6rem; }
  .hole { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: clamp(1.2rem, 3vw, 3.5rem); align-items: center; margin-top: 2rem; } @media (max-width: 1000px) { .hole { grid-template-columns: 1fr; } }
  .spi { position: relative; aspect-ratio: 1; container-type: inline-size; border-radius: 50%; background: radial-gradient(circle, rgba(10,6,24,1) 0, rgba(154,208,255,.08) 70%, transparent 71%); box-shadow: 0 0 0 1px rgba(255,255,255,.08), 0 0 120px -20px rgba(154,208,255,.35); }
  .turn { position: absolute; inset: 0; transition: transform 1s cubic-bezier(.3,.8,.2,1); } .turn svg { position: absolute; inset: 0; width: 100%; height: 100%; }
  .eye { position: absolute; inset: 40%; border-radius: 50%; background: radial-gradient(circle, #000 20%, transparent 70%); pointer-events: none; }
  .nd { all: unset; cursor: pointer; position: absolute; width: var(--s); aspect-ratio: 1; transform: translate(-50%, -50%) rotate(var(--u)); border-radius: 50%; opacity: .16; transition: opacity .5s, transform .5s, width .5s; box-shadow: 0 0 0 2px var(--c); } .nd.on { opacity: 1; } .nd:hover { opacity: 1; z-index: 3; } .nd:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .nd.rep { box-shadow: 0 0 0 3px var(--c), 0 0 0 7px color-mix(in oklab, var(--c) 30%, transparent); } .nd.cur { z-index: 4; width: calc(var(--s) * 1.5); box-shadow: 0 0 0 3px #fff, 0 0 40px 6px var(--c); }
  .nd b { position: absolute; right: -.5cqw; bottom: -.5cqw; font: 800 clamp(.7rem, 1.1cqw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #1b1030; background: #FFD0A8; border-radius: 999px; padding: .1rem .4rem; }
  .side { display: grid; gap: 1.2rem; align-content: center; } .nowp { display: flex; gap: 1.4rem; align-items: center; padding: clamp(1rem, 1.8vw, 2rem); }
  .pats { display: grid; grid-template-columns: repeat(auto-fit, minmax(clamp(11rem, 15vw, 18rem), 1fr)); gap: 1rem; margin-top: 2rem; } .pt { display: grid; gap: .6rem; justify-items: start; padding: clamp(1.1rem, 1.6vw, 1.8rem); }
  .don { width: clamp(5rem, 7vw, 8.5rem); aspect-ratio: 1; border-radius: 50%; background: conic-gradient(var(--c) var(--p), rgba(255,255,255,.1) 0); display: grid; place-items: center; position: relative; } .don::before { content: ''; position: absolute; inset: 14%; border-radius: 50%; background: #14102a; } .don b { position: relative; font: 800 clamp(1.1rem, 1.6vw, 1.9rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; }
  .gr { display: grid; grid-template-columns: repeat(auto-fit, minmax(clamp(16rem, 24vw, 32rem), 1fr)); gap: 1rem; margin-top: 1rem; }
  .led { display: flex; align-items: end; gap: clamp(3px, .5vw, 8px); height: clamp(10rem, 14vw, 18rem); margin-top: 1rem; } .led > div { flex: 1; display: grid; grid-template-rows: 1fr auto; height: 100%; text-align: center; }
  .led i { align-self: end; height: var(--h); min-height: 3px; border-radius: 3px; background: repeating-linear-gradient(to top, var(--a1) 0 .55rem, transparent .55rem .7rem); filter: drop-shadow(0 0 6px color-mix(in oklab, var(--a1) 60%, transparent)); } .led span { font: 600 clamp(.65rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; height: 1.3em; margin-top: .3rem; } .led.h24 { gap: 2px; }
  .stt { margin-top: 1rem; display: grid; gap: 1rem; padding: clamp(1.1rem, 2vw, 2rem); } .starters { display: flex; flex-wrap: wrap; gap: 1rem 2rem; } .starters span { display: grid; gap: .2rem; justify-items: center; text-align: center; } .starters b { font: 700 clamp(.95rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); } .starters small { color: #9ad0ff; font: 600 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); }
  /* viewport-chapter overrides */
  .hole { margin-top: 0; flex: 1; min-height: 0; grid-template-columns: auto minmax(0, 1fr); justify-content: start; }
  .spi { height: max(24rem, calc(100svh - 36rem)); width: auto; aspect-ratio: 1; }
  .side { align-content: start; } .sel { gap: .4rem; }
  .pt .don b { font-size: clamp(.85rem, 1vw, 1.2rem); } .pats { margin-top: 0; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: .7rem; } .pt { grid-template-columns: auto 1fr; gap: .2rem .9rem; padding: .8rem 1rem; align-items: center; } .pt .don { grid-row: span 2; width: clamp(3.6rem, 5vh, 5.6rem); } .pt :global(.tw-note) { grid-column: 2; font-size: clamp(.72rem, .8vw, .95rem); line-height: 1.25; } .pt :global(.tw-big) { font-size: clamp(1.05rem, 1.3vw, 1.5rem); }
  .gr { margin-top: 0; } .led { height: clamp(5.5rem, 12vh, 11rem); margin-top: .6rem; }
  .stt { margin-top: 0; padding: .8rem 1.2rem; gap: .6rem; } .starters { gap: .6rem 1.6rem; } .starters span { grid-template-columns: auto auto; gap: .1rem .7rem; text-align: left; justify-items: start; } .starters span :global(.cov) { grid-row: span 2; }
  @media (max-width: 1000px) { .hole { grid-template-columns: 1fr; } .spi { width: 100%; height: auto; } .pats { grid-template-columns: 1fr 1fr; } }
  @media (prefers-reduced-motion: reduce) { .turn, .nd { transition: none; } }
</style>
