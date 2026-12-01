<script>
  // WORLD 07 · The Listening Rabbit Hole (Ort: Radiosender).
  // Kapitel 1: Radio. Sechs Sender = sechs Sessions; Regler drehen = Sender einstellen, der Lautsprecher zeigt den Weg von Song zu Song als Spirale.
  // Kapitel 2: Sendepult. Fünf Gewohnheiten als Drehregler: Klick filtert Länge, Startzeit, Künstleranzahl und Opening-Songs (byPattern aus sessions.json).
  import { onDestroy } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { sessions, gravity, nameOf, imgOf, fmt, pct, monthLabel, colorOf } from './data.js';

  // ---------- Kapitel 1 ----------
  const paths = sessions.pathways;
  let st = $state(0); // eingestellter Sender
  const P = $derived(paths[st]);
  const steps = $derived(P.steps);
  const N = $derived(steps.length);
  const TURNS_PER = 13;
  const nodes = $derived(steps.map(([ti, n], i) => {
    const th = (i / TURNS_PER) * Math.PI * 2 - Math.PI / 2, r = 43 - (i / Math.max(1, N - 1)) * 26;
    return { i, ti, n, t: P.tracks[ti], th, x: 50 + Math.cos(th) * r, y: 50 + Math.sin(th) * r, size: 6.2 + Math.min(4, (n - 1) * 1) };
  }));
  const first = $derived.by(() => { const f = {}; nodes.forEach((n) => { if (!(n.ti in f)) f[n.ti] = n.i; }); return f; });
  const returns = $derived(nodes.filter((n) => first[n.ti] !== n.i));
  
  let at = $state(0), playing = $state(false), tuning = $state(false), timer, tuneT;
  const calm = () => typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  $effect(() => { st; at = 0; stop(); clearTimeout(tuneT); tuning = !calm(); tuneT = setTimeout(() => (tuning = false), 750); });
  function stop() { playing = false; clearInterval(timer); }
  function walk() { if (playing) return stop(); playing = true; at = 0; timer = setInterval(() => { if (at < N - 1) at += 1; else stop(); }, 520); }
  onDestroy(() => { clearInterval(timer); clearTimeout(tuneT); });
  const now = $derived(nodes[Math.min(at, N - 1)]);
  const prev = $derived(at > 0 ? nodes[at - 1] : null);
  const done = $derived(N > 1 && at >= N - 1);
  // Ähnlichkeit zum vorigen Schritt: nur aus den echten Daten (Künstler gleich / früher gehört / gemeinsame Sessions laut Gravity-Netz)
  const links = new Map(gravity.connections.map((c) => [[c.sourceArtistId, c.targetArtistId].sort().join('|'), c.sharedSessions]));
  const rel = $derived.by(() => {
    if (!prev) return { k: 'start', t: 'The session starts here.' };
    if (prev.t.a === now.t.a && prev.ti === now.ti) return { k: 'same', t: 'The very same song again.' };
    if (prev.t.a === now.t.a) return { k: 'same', t: `Same artist as the song before: ${nameOf(now.t.a)}.` };
    const seenBefore = first[now.ti] !== now.i;
    const sh = links.get([prev.t.a, now.t.a].sort().join('|'));
    const bits = [seenBefore ? 'An earlier song comes back.' : `A new artist: ${nameOf(prev.t.a)} → ${nameOf(now.t.a)}.`];
    if (sh) bits.push(`These two share ${fmt(sh)} sessions overall.`);
    return { k: seenBefore ? 'back' : 'new', t: bits.join(' ') };
  });
  const sumArtists = $derived(new Set(nodes.map((n) => n.t.a)).size);
  const turn = $derived(-((now.th * 180) / Math.PI + 90) * 0.55);
  const KIND = { loop: 'Same song, again and again', wanderer: 'A new artist every few songs', focus: 'One artist, all evening', night: 'Deep into the night', morning: 'A morning ritual', recent: 'My most recent long session' };
  const SHORT = ['Loop', 'Wanderer', 'One artist', 'Midnight', 'Morning', 'Latest'];
  const FREQ = ['88.1', '91.3', '94.7', '98.2', '101.9', '105.5']; // nur Dekoration der Skala
  const KC = ['#F660B9', '#9ad0ff', '#FF945A', '#C39BFF', '#FFD0A8', '#7be0b8'];

  // ---------- Kapitel 2 ----------
  const hist = sessions.distributions.durationBins, nart = sessions.distributions.artistCountBins;
  const ALL = { durationBins: hist.map((b) => b.count), artistCountBins: nart.map((b) => b.sessions), hourlySessionStarts: sessions.hourlySessionStarts, startersArtists: sessions.starters.artists.slice(0, 6), startersTracks: sessions.starters.tracks.slice(0, 3), medianMinutes: sessions.medianMinutes };
  const PL = { loop: 'The loop', wanderer: 'The wanderer', focus: 'One-artist evening', steady: 'Steady', quick: 'Quick visit' };
  const PC = { loop: '#F660B9', wanderer: '#9ad0ff', focus: '#FF945A', steady: '#C39BFF', quick: '#FFD0A8' };
  const binLabel = (b) => (b.maxMinutes >= 1440 ? `${b.minMinutes}+` : `${b.minMinutes}–${b.maxMinutes}`);
  const pats = Object.entries(sessions.patterns).sort((a, b) => b[1].count - a[1].count);
  let tab = $state(0), hab = $state(null), hv = $state({ c: -1, i: -1 });
  const DS = $derived(hab ? sessions.byPattern[hab] : ALL);
  const nSess = $derived(hab ? sessions.patterns[hab].count : sessions.sessionCount);
  const mx = (a) => Math.max(1, ...a);
  const dm = $derived(mx(DS.durationBins)), sm = $derived(mx(DS.hourlySessionStarts)), am = $derived(mx(DS.artistCountBins));
  const readout = $derived(hv.c === 0 ? `${binLabel(hist[hv.i])} min: ${fmt(DS.durationBins[hv.i])} sessions` : hv.c === 1 ? `${String(hv.i).padStart(2, '0')}:00: ${fmt(DS.hourlySessionStarts[hv.i])} sessions start` : hv.c === 2 ? `${nart[hv.i].artistCount === 10 ? '10+' : nart[hv.i].artistCount} artists: ${fmt(DS.artistCountBins[hv.i])} sessions` : 'Hover a column for its number.');
</script>

<section id="rabbit-hole" aria-label="World 07 · The listening rabbit hole">
  <WorldEntrance kind="spiral"
    eyebrow="WORLD SEVEN · SESSION PATHWAYS" numeral="07" title="The listening" em="rabbit hole."
    lead="One song leads to the next, and suddenly it is three hours later."
    chips={[{ id: 'rabbit-follow', n: '01', label: 'Tune in to a session' }, { id: 'rabbit-anatomy', n: '02', label: 'The session desk' }]}
    palette={{ a1: '#9ad0ff', a2: '#C39BFF', a3: '#F660B9', bg: '#0c0a1f' }} />

  <div class="tw-sec flat" style="--a1:#9ad0ff;--a2:#C39BFF;--a3:#F660B9;--bg:#0c0a1f">
    <div class="tw-glow"></div>

    <!-- 01 RADIO -->
    <div id="rabbit-follow" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={1} total={2} title="Tune in to a session" /></div>
          <h3 class="vch-h" use:cinematicReveal>Every session begins somewhere. <em>Where does it lead?</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>How does one song lead to the next, and when do I get lost?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span>Each <b>station</b> is one real session of mine. <b>Turn the dial</b> or press a station key to tune in.</span></li>
          <li><span>Press <b>Fall in</b> or step with <b>▶▶</b>. The path reveals one song at a time, with how it relates to the song before.</span></li>
          <li><span>A <b>dashed line</b> means an earlier song came back. At the last step the whole session shows up.</span></li>
        </ol></details>
      </div>
      <div class="hole" use:cinematicReveal={{ y: 50 }}>
        <div class="radw">
          <i class="hnd" aria-hidden="true"></i><i class="ant" aria-hidden="true"></i>
          <div class="rad">
            <div class="gold">
              <div class="grille">
                <div class="spk">
                  <div class="spi">
            <div class="mesh" aria-hidden="true"></div>
            <div class="turn" style="transform:rotate({turn}deg)">
              <svg viewBox="0 0 100 100" aria-hidden="true">
                <circle cx="50" cy="50" r="44" fill="none" stroke="rgba(154,208,255,.14)" /><circle cx="50" cy="50" r="30" fill="none" stroke="rgba(195,155,255,.14)" /><circle cx="50" cy="50" r="17" fill="none" stroke="rgba(246,96,185,.16)" />
                {#each nodes.slice(1) as n, k}{#if n.i <= at}<line x1={nodes[k].x} y1={nodes[k].y} x2={n.x} y2={n.y} stroke={colorOf(n.t.a)} stroke-width="3" stroke-linecap="round" vector-effect="non-scaling-stroke" opacity=".9" />{/if}{/each}
                {#each returns as n}{#if n.i <= at}<line x1={nodes[first[n.ti]].x} y1={nodes[first[n.ti]].y} x2={n.x} y2={n.y} stroke="#FFD0A8" stroke-width="2" stroke-dasharray="4 6" vector-effect="non-scaling-stroke" opacity=".95" />{/if}{/each}
              </svg>
              {#each nodes as n (n.i)}
                <button class="nd" class:on={n.i <= at} class:cur={n.i === at} class:rep={n.n > 1} style="left:{n.x}%;top:{n.y}%;--s:{n.size}cqw;--c:{colorOf(n.t.a)};--u:{-turn}deg" onclick={() => { stop(); at = n.i; }} aria-label="Step {n.i + 1}: {n.t.t}, {nameOf(n.t.a)}">
                  <Cover src={imgOf(n.t.a)} label={nameOf(n.t.a)} round size="100%" />
                  {#if n.n > 1}<b>×{n.n}</b>{/if}
                </button>
              {/each}
            </div>
            <div class="eye" aria-hidden="true"></div>
            <div class="stat" class:on={tuning} aria-hidden="true"></div>
            {#if tuning}<span class="tun" aria-hidden="true">TUNING…</span>{/if}
          </div>
                </div>
              </div>
              <div class="strip">
                <div class="kn kl" aria-hidden="true"><i></i></div><span class="kt kl" aria-hidden="true">VOLUME</span>
                <div class="dialw">
                  <span class="pl pa">FM</span><span class="pl pb">AM</span><span class="pl pc">SW</span>
                  <span class="un ua">MHz</span><span class="un ub">KHz</span><span class="un uc">MHz</span>
                  <div class="nums" aria-hidden="true">
                    <div class="rw r1">{#each FREQ as f, k}<span style="left:{k * 16.8}%" class:on={k === st}>{f}</span>{/each}</div>
                    <div class="rw r2 flex"><span>522</span><span>670</span><span>880</span><span>1080</span><span>1360</span><span>1620</span></div>
                    <div class="rw r3 flex"><span>5.9</span><span>7.1</span><span>9.3</span><span>11.5</span><span>13.8</span><span>16.1</span></div>
                    <i class="ndl" style="left:{st * 16.8 + 1.8}%"></i>
                  </div>
                  <input class="tuner" type="range" min="0" max={paths.length - 1} step="1" bind:value={st} aria-label="Tuning dial: {P.label}" aria-valuetext="Station {st + 1}: {P.label}" />
                </div>
                <div class="kn kr" style="--rot:{st * 58 - 40}deg" aria-hidden="true"><i></i></div><span class="kt kr" aria-hidden="true">TUNING</span>
                <div class="keys" role="group" aria-label="Station keys">{#each paths as p, k}<button class="key" class:on={k === st} aria-pressed={k === st} onclick={() => (st = k)} aria-label="Station {k + 1}: {p.label}"><b>{k + 1}</b><em></em><span>{SHORT[k] ?? p.label}</span></button>{/each}</div>
              </div>
            </div>
          </div>
        </div>

        <aside class="info">
          <p class="tw-over">{KIND[P.id.slice(2)] ?? P.label}</p>
          <p class="tw-note">{monthLabel(P.month)} · started around {String(P.startHour).padStart(2, '0')}:00 · {P.trackCount} songs · {P.distinctArtists} artists · {fmt(P.listeningMinutes)} min{P.truncated ? ` · first ${N} steps shown` : ''}</p>
          <div class="nowp tw-card" aria-live="polite">
            <Cover src={imgOf(now.t.a)} label={nameOf(now.t.a)} round size="clamp(5rem, 7vw, 9rem)" />
            <div><p class="tw-over">Step {now.i + 1} of {N}</p><p class="tw-big">{now.t.t}</p><p class="tw-note">{nameOf(now.t.a)}{now.n > 1 ? ` · played ${now.n} times in a row` : ''}</p><p class="rel {rel.k}">{rel.t}</p></div>
          </div>
          {#if done}
            <div class="whole tw-card" aria-live="polite">
              <p class="tw-over">The whole session</p>
              <div class="strip2" role="img" aria-label="All {N} steps of the session, coloured by artist">{#each nodes as n}<i style="--c:{colorOf(n.t.a)}" class:rt={first[n.ti] !== n.i}></i>{/each}</div>
              <p class="tw-note">{N}{P.truncated ? '+' : ''} steps · {sumArtists} artists · {returns.length} songs came back · {fmt(P.listeningMinutes)} min. Lit ticks with a ring are returns.</p>
            </div>
          {/if}
          <div class="deck2">
            <div class="cnt" aria-hidden="true"><span>STEP</span><b>{String(now.i + 1).padStart(3, '0')}</b><small>/ {String(N).padStart(3, '0')}</small><div class="vu">{#each Array(14) as _, k}<i class:on={k < Math.round(((now.i + 1) / N) * 14)}></i>{/each}</div></div>
            <div class="tb"><button class="tk2" onclick={() => { stop(); at = Math.max(0, at - 1); }} aria-label="Back">◀◀</button><button class="tk2 pl2" onclick={walk} aria-pressed={playing}>{playing ? '❚❚' : '▶'} <small>{playing ? 'Pause' : 'Fall in'}</small></button><button class="tk2" onclick={() => { stop(); at = Math.min(N - 1, at + 1); }} aria-label="Next">▶▶</button></div>
          </div>
        </aside>
      </div>
    </div>

    <!-- 02 SENDEPULT -->
    <div id="rabbit-anatomy" class="vch">
      <div class="vch-head">
        <div>
          <div use:cinematicReveal><ChapterMark n={2} total={2} title="The session desk" /></div>
          <h3 class="vch-h" use:cinematicReveal>{fmt(sessions.sessionCount)} sessions. <em>Five habits.</em></h3>
          <p class="vch-q"><b>THE QUESTION</b>What does a typical session of mine look like?</p>
        </div>
        <details class="dsc howd"><summary>How to read this</summary><ol class="how">
          <li><span><b>Press a knob</b>. The desk goes on air for that habit and all charts below change to it.</span></li>
          <li><span>The <b>LED columns</b> count sessions by length, start hour and number of artists. <b>Hover</b> a column for its number.</span></li>
          <li><span>The median session lasts <b>{sessions.medianMinutes} minutes</b>. In {pct(sessions.stayRate, 0)} of song changes I stay with the same artist.</span></li>
        </ol></details>
      </div>
      <div class="desk" use:cinematicReveal={{ y: 40 }}>
        <div class="onair">
          <span class="lamp" class:on={!!hab} aria-hidden="true"></span>
          <b>{hab ? 'ON AIR' : 'STANDBY'}</b>
          <span class="ttl">{hab ? PL[hab] : 'All sessions'}</span>
          <i>{fmt(nSess)} sessions · median {DS.medianMinutes} min{hab ? ' · bars scaled to this habit' : ''}</i>
          <button class="all" class:off={!hab} onclick={() => (hab = null)} disabled={!hab}>All sessions</button>
        </div>
        <div class="pats" role="group" aria-label="Five habits, press one to filter">
          {#each pats as [k, v]}
            <button class="pt" class:on={hab === k} class:dim={hab && hab !== k} aria-pressed={hab === k} onclick={() => (hab = hab === k ? null : k)} style="--c:{PC[k]}">
              <span class="don" style="--p:{Math.max(v.share, .02) * 270}deg"><i></i><b>{pct(v.share, 0)}</b></span>
              <span class="nm">{PL[k]}</span><small>{v.description}</small>
            </button>
          {/each}
        </div>
        <div class="gtabs" role="tablist" aria-label="Chart"><button role="tab" class:on={tab === 0} aria-selected={tab === 0} onclick={() => (tab = 0)}>How long</button><button role="tab" class:on={tab === 1} aria-selected={tab === 1} onclick={() => (tab = 1)}>When they start</button><button role="tab" class:on={tab === 2} aria-selected={tab === 2} onclick={() => (tab = 2)}>How many artists</button></div>
        <div class="gr">
          {#if tab === 0}<div class="ch"><p class="tw-over">How long? (minutes)</p><div class="led" role="group" aria-label="Sessions by length">{#each hist as b, i}<div role="presentation" onmouseenter={() => (hv = { c: 0, i })} onmouseleave={() => (hv = { c: -1, i: -1 })}><i style="--h:{(DS.durationBins[i] / dm) * 100}%"></i><span>{binLabel(b)}</span></div>{/each}</div></div>{/if}
          {#if tab === 1}<div class="ch"><p class="tw-over">When do they start? (hour)</p><div class="led h24" role="group" aria-label="Sessions by start hour">{#each DS.hourlySessionStarts as c, h}<div role="presentation" onmouseenter={() => (hv = { c: 1, i: h })} onmouseleave={() => (hv = { c: -1, i: -1 })}><i style="--h:{(c / sm) * 100}%"></i><span>{h % 3 === 0 ? String(h).padStart(2, '0') : ''}</span></div>{/each}</div></div>{/if}
          {#if tab === 2}<div class="ch"><p class="tw-over">How many artists?</p><div class="led" role="group" aria-label="Sessions by number of artists">{#each nart as b, i}<div role="presentation" onmouseenter={() => (hv = { c: 2, i })} onmouseleave={() => (hv = { c: -1, i: -1 })}><i style="--h:{(DS.artistCountBins[i] / am) * 100}%"></i><span>{b.artistCount === 10 ? '10+' : b.artistCount}</span></div>{/each}</div></div>{/if}
        </div>
        <p class="ro" aria-live="polite">{readout}</p>
        <details class="dsc noted stt"><summary>Where sessions begin</summary>
          <div class="starters">{#each DS.startersArtists.slice(0, 5) as [id, c]}<span><Cover src={imgOf(id)} label={nameOf(id)} round size="clamp(2.6rem, 4vh, 4.4rem)" /><b>{nameOf(id)}</b><small>{c} sessions</small></span>{/each}</div>
          <details class="dsc noted"><summary>Note</summary><p class="tw-note">Most frequent opening songs: {DS.startersTracks.map(([t, a, c]) => `${t} (${nameOf(a)}, ${c}×)`).join(' · ')}.</p></details>
        </details>
      </div>
    </div>
  </div>
</section>

<style>
  /* ---------- Kapitel 1: Radio ---------- */
  .hole { display: grid; grid-template-columns: minmax(0, 1.95fr) minmax(0, 1fr); gap: clamp(1.2rem, 3vw, 3.5rem); align-items: center; flex: 1; min-height: 0; }
  .radw { position: relative; container-type: inline-size; padding-top: 4.2cqw; }
  .hnd { position: absolute; top: 0; left: 8%; right: 8%; height: 7cqw; border: 1.2cqw solid #14110f; border-bottom: 0; border-radius: 5cqw 5cqw 0 0; box-shadow: inset 0 .4cqw 0 rgba(255,255,255,.18); }
  .ant { position: absolute; left: 40%; top: -6.8cqw; z-index: 2; width: .7cqw; height: 17.5cqw; border-radius: 1cqw; background: linear-gradient(90deg, #777, #f4f4f4 45%, #888); transform-origin: 50% 100%; transform: rotate(-52deg); box-shadow: 0 .3cqw .6cqw rgba(0,0,0,.5); }
  .rad { position: relative; padding: 2.6cqw; border-radius: 3.4cqw; background: repeating-linear-gradient(94deg, rgba(0,0,0,.1) 0 .25cqw, transparent .25cqw .8cqw), linear-gradient(135deg, #a34d22, #6b2d12 55%, #8d3f1a); box-shadow: 0 4cqw 6cqw -3cqw #000, inset 0 .3cqw 0 rgba(255,255,255,.25), inset 0 -.5cqw 1cqw rgba(0,0,0,.4); }
  .gold { padding: 2cqw; border-radius: 2.4cqw; background: linear-gradient(180deg, #ecd7a4, #c9a566 55%, #d8bb82); box-shadow: inset 0 .25cqw 0 rgba(255,255,255,.6), inset 0 -.3cqw .5cqw rgba(0,0,0,.25); display: grid; gap: 1.2cqw; }
  .grille { position: relative; height: 38.6cqw; border-radius: 1.2cqw; display: grid; place-items: center; overflow: hidden; background: repeating-linear-gradient(90deg, #b9a074 0 .55cqw, #6f5a34 .55cqw .7cqw, #e6d3a3 .7cqw 1.5cqw, #8b7648 1.5cqw 1.65cqw); box-shadow: inset 0 .5cqw 1.2cqw rgba(0,0,0,.45); }
  .spk { padding: .8cqw; border-radius: 50%; background: conic-gradient(from 20deg, #f6e3b0, #a97a30 18%, #f1d48f 34%, #8a5f1f 52%, #f6e3b0 70%, #9a6d28 86%, #f6e3b0); box-shadow: 0 1.6cqw 3cqw -.6cqw rgba(0,0,0,.75), inset 0 0 0 .15cqw rgba(0,0,0,.4); }
  .spi { position: relative; width: 38cqw; height: 38cqw; container-type: inline-size; border-radius: 50%; overflow: hidden; background: radial-gradient(circle at 50% 40%, #1d1636, #0a0716 70%); box-shadow: inset 0 0 60px #000, inset 0 0 0 3px #000; }
  .mesh { position: absolute; inset: 0; background: radial-gradient(circle, rgba(0,0,0,.75) 1.1px, transparent 1.6px) 0 0 / 7px 7px, radial-gradient(circle, rgba(154,208,255,.12) 1px, transparent 1.5px) 3.5px 3.5px / 7px 7px; pointer-events: none; }
  .turn { position: absolute; inset: 0; transition: transform 1s cubic-bezier(.3,.8,.2,1); } .turn svg { position: absolute; inset: 0; width: 100%; height: 100%; }
  .eye { position: absolute; inset: 40%; border-radius: 50%; background: radial-gradient(circle, #000 20%, transparent 70%); pointer-events: none; }
  .nd { all: unset; cursor: pointer; position: absolute; width: var(--s); aspect-ratio: 1; transform: translate(-50%, -50%) rotate(var(--u)); border-radius: 50%; opacity: 0; pointer-events: none; transition: opacity .5s, transform .5s, width .5s; box-shadow: 0 0 0 2px var(--c); } .nd.on { opacity: 1; pointer-events: auto; } .nd.on:hover { z-index: 3; } .nd:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .nd.rep { box-shadow: 0 0 0 3px var(--c), 0 0 0 7px color-mix(in oklab, var(--c) 30%, transparent); } .nd.cur { z-index: 4; width: calc(var(--s) * 1.5); box-shadow: 0 0 0 3px #fff, 0 0 40px 6px var(--c); }
  .nd b { position: absolute; right: -.5cqw; bottom: -.5cqw; font: 800 clamp(.7rem, 1.1cqw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #1b1030; background: #FFD0A8; border-radius: 999px; padding: .1rem .4rem; }
  .stat { position: absolute; inset: 0; z-index: 6; opacity: 0; pointer-events: none; transition: opacity .35s; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.4 -.35'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); animation: noise .3s steps(4) infinite; } .stat.on { opacity: .75; } @keyframes noise { 25% { background-position: -40px 20px; } 50% { background-position: 30px -50px; } 75% { background-position: -20px -30px; } }
  .tun { position: absolute; left: 50%; top: 50%; z-index: 7; transform: translate(-50%, -50%); font: 800 clamp(1rem, 2.2cqw, 2.4rem) 'Courier New', monospace; letter-spacing: .2em; color: #0a0716; background: #9ad0ff; padding: .2em .7em; border-radius: 6px; }

  /* Dial-Streifen wie beim Vorbild: schwarz mit Goldlinien, Chrom-Knöpfe, Tasten */
  .strip { position: relative; display: grid; grid-template-columns: 11.5cqw minmax(0, 1fr) 11.5cqw; grid-template-rows: auto auto; gap: .6cqw 1.4cqw; padding: 1.4cqw 1.6cqw 2.4cqw; border-radius: 1cqw; background: repeating-linear-gradient(0deg, #15100b 0 .55cqw, #8a6b34 .55cqw .7cqw), #15100b; box-shadow: inset 0 .4cqw 1cqw rgba(0,0,0,.7); }
  .kn { grid-row: 1 / span 2; align-self: center; justify-self: center; position: relative; width: 9.4cqw; aspect-ratio: 1; border-radius: 50%; background: conic-gradient(from 0deg, #f4f4f4, #8e8e8e, #fafafa, #747474, #ededed, #9a9a9a, #f4f4f4); box-shadow: 0 .8cqw 1.2cqw rgba(0,0,0,.7), 0 0 0 .5cqw #2a2118, 0 0 0 .75cqw rgba(236,215,164,.5), inset 0 0 0 .3cqw rgba(255,255,255,.6); }
  .kn::before { content: ''; position: absolute; inset: 22%; border-radius: 50%; background: conic-gradient(from 30deg, #fff, #aaa, #eee, #888, #fff); box-shadow: inset 0 0 0 .25cqw rgba(0,0,0,.3), 0 .3cqw .5cqw rgba(0,0,0,.4); }
  .kn i { position: absolute; left: 50%; top: 5%; width: .5cqw; height: 1.8cqw; margin-left: -.25cqw; border-radius: 1cqw; background: #7a1f10; transform-origin: 50% 2.7cqw; }
  .kn.kr { transform: rotate(var(--rot)); transition: transform .8s cubic-bezier(.3,1.3,.4,1); } .kn.kl { transform: rotate(-20deg); }
  .kt { grid-row: 2; align-self: end; justify-self: center; font: 800 max(.75rem, 1.3cqw) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; color: #c9604a; margin-bottom: -.2cqw; } .kt.kl { grid-column: 1; } .kt.kr { grid-column: 3; }
  .kl { grid-column: 1; } .kr { grid-column: 3; } .dialw { grid-column: 2; grid-row: 1; position: relative; height: 11cqw; }
  .nums { position: absolute; left: 16%; right: 16%; top: 0; bottom: 0; }
  .rw { position: absolute; left: 0; right: 0; font: 800 max(.8rem, 1.7cqw) var(--font-body, 'DM Sans', sans-serif); color: #fff6dc; } .r1 { top: 6%; } .r2 { top: 37%; } .r3 { top: 68%; opacity: .85; } .r2 { opacity: .85; }
  .rw span { position: absolute; transform: translateX(-12%); } .rw.flex { display: flex; justify-content: space-between; } .rw.flex span { position: static; transform: none; }
  .rw.r1 span.on { color: #ff6a4a; text-shadow: 0 0 .9cqw #ff3b2a; }
  .r1::after { content: ''; position: absolute; left: -2%; right: 1%; top: 108%; height: .2cqw; background: repeating-linear-gradient(90deg, #8a6b34 0 .15cqw, transparent .15cqw .9cqw); }
  .pl { position: absolute; left: 0; width: 7cqw; text-align: center; font: 800 max(.6rem, 1cqw) var(--font-family, 'Syne', sans-serif); color: #fff; background: #d6442b; border-radius: 999px; padding: .25cqw 0; } .pa { top: 4%; } .pb { top: 35%; } .pc { top: 66%; }
  .un { position: absolute; right: 0; width: 7cqw; text-align: center; font: 800 max(.6rem, 1cqw) var(--font-family, 'Syne', sans-serif); color: #fff; background: #d6442b; border-radius: 999px; padding: .25cqw 0; } .ua { top: 4%; } .ub { top: 35%; } .uc { top: 66%; }
  .ndl { position: absolute; top: -4%; bottom: -4%; width: .5cqw; margin-left: -.25cqw; background: linear-gradient(180deg, #fff, #e0263f 25%, #e0263f); opacity: .85; box-shadow: 0 0 .9cqw #e0263f; transition: left .7s cubic-bezier(.3,1.3,.4,1); }
  .tuner { position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: ew-resize; } .dialw:focus-within { outline: .3cqw solid #fff; outline-offset: .4cqw; border-radius: 1cqw; }
  .keys { grid-column: 2; grid-row: 2; display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 1cqw; align-items: start; }
  .key { all: unset; cursor: pointer; box-sizing: border-box; display: grid; justify-items: center; gap: .3cqw; padding-top: .2cqw; text-align: center; font: 800 max(.78rem, 1.45cqw) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .06em; color: #f1dca0; line-height: 1.1; }
  .key b { display: block; width: 100%; padding: 1cqw 0; border-radius: .6cqw; background: linear-gradient(180deg, #ffffff, #d9d9d9 45%, #9a9a9a); color: #2a2118; font: 800 max(.9rem, 1.7cqw) var(--font-family, 'Syne', sans-serif); box-shadow: 0 .6cqw 0 #4a4036, 0 .9cqw .8cqw rgba(0,0,0,.6), inset 0 .15cqw 0 #fff; transition: transform .12s, box-shadow .12s; }
  .key em { width: 1cqw; aspect-ratio: 1; border-radius: 50%; background: #3a1a14; } .key.on em { background: #ff4a2a; box-shadow: 0 0 .9cqw #ff4a2a; }
  .key:hover b { transform: translateY(-.15cqw); } .key.on b { transform: translateY(.5cqw); box-shadow: 0 .1cqw 0 #4a4036, inset 0 .15cqw 0 #fff; background: linear-gradient(180deg, #e8e8e8, #b8b8b8 60%, #8a8a8a); } .key:focus-visible b { outline: .3cqw solid #fff; outline-offset: .3cqw; }
  .info { display: grid; gap: clamp(.7rem, 1.2vh, 1.2rem); align-content: center; }
  .nowp { display: flex; gap: 1.4rem; align-items: center; padding: clamp(.8rem, 1.4vw, 1.6rem); }
  .rel { margin: .35rem 0 0; font: 600 clamp(.8rem, .95vw, 1.05rem)/1.35 var(--font-body, 'DM Sans', sans-serif); color: #9ad0ff; } .rel.back { color: #FFD0A8; } .rel.same { color: #F660B9; }
  .whole { display: grid; gap: .5rem; padding: clamp(.7rem, 1.1vw, 1.2rem); } .strip2 { display: flex; gap: 2px; height: clamp(1.1rem, 2vh, 1.8rem); } .strip2 i { flex: 1; min-width: 1px; border-radius: 2px; background: var(--c); } .strip2 i.rt { box-shadow: inset 0 0 0 1.5px #fff; }
  @media (max-height: 1000px) { .whole .tw-note { font-size: .78rem; } .whole { padding: .5rem .8rem; gap: .3rem; } .nowp { padding: .5rem .9rem; } .info { gap: .5rem; } .rel { margin-top: .15rem; } }
  .deck2 { display: grid; grid-template-columns: auto 1fr; gap: 1rem; align-items: center; padding: .7rem 1rem; border-radius: 14px; background: #0a0716; border: 1px solid rgba(154,208,255,.3); box-shadow: inset 0 0 30px rgba(154,208,255,.08); }
  .cnt { display: grid; grid-template-columns: auto auto auto; gap: 0 .5rem; align-items: baseline; } .cnt span { font: 700 .72rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; color: #9ad0ff; grid-column: 1 / -1; } .cnt b { font: 800 clamp(1.8rem, 3.4vh, 3rem) 'Courier New', monospace; color: #9ad0ff; text-shadow: 0 0 14px rgba(154,208,255,.8); } .cnt small { font: 600 .9rem var(--font-body, 'DM Sans', sans-serif); color: #7a8fb0; }
  .vu { grid-column: 1 / -1; display: flex; gap: 3px; margin-top: .4rem; } .vu i { width: 100%; height: .5rem; border-radius: 2px; background: #1b1633; } .vu i.on { background: #9ad0ff; box-shadow: 0 0 8px #9ad0ff; }
  .tb { display: flex; gap: .5rem; justify-content: flex-end; } .tk2 { cursor: pointer; font: 800 clamp(.95rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #e6d0e4; padding: .6rem 1.1rem; border-radius: 10px; border: 1px solid rgba(255,255,255,.2); background: linear-gradient(180deg, #3b3160, #231a3d); box-shadow: 0 5px 0 #0b0716; transition: transform .1s, box-shadow .1s; } .tk2:active { transform: translateY(4px); box-shadow: 0 1px 0 #0b0716; } .tk2 small { font-size: .7em; letter-spacing: .12em; text-transform: uppercase; } .pl2 { background: linear-gradient(180deg, #F660B9, #b73a86); color: #1b1030; } .tk2:focus-visible { outline: 3px solid #fff; outline-offset: 2px; }

  /* ---------- Kapitel 2: Sendepult ---------- */
  .desk { flex: 1; min-height: 0; display: grid; grid-template-rows: auto auto auto minmax(0, 1fr) auto auto; gap: clamp(.6rem, 1.2vh, 1.1rem); padding: clamp(.9rem, 1.5vw, 1.8rem); border-radius: 22px; background: linear-gradient(180deg, #17122c, #0d0a1c); border: 1px solid rgba(154,208,255,.25); box-shadow: 0 40px 70px -30px #000, inset 0 1px 0 rgba(255,255,255,.12); }
  .onair { display: flex; align-items: center; gap: .9rem; padding: .5rem 1rem; border-radius: 12px; background: #06040f; box-shadow: inset 0 0 0 1px rgba(255,255,255,.1); flex-wrap: wrap; }
  .lamp { width: 1.1rem; aspect-ratio: 1; border-radius: 50%; background: #3a1018; box-shadow: inset 0 0 0 2px #000; transition: background .3s, box-shadow .3s; } .lamp.on { background: #ff3b52; box-shadow: 0 0 16px 4px #ff3b52, inset 0 0 0 2px #000; }
  .onair b { font: 800 clamp(.85rem, 1vw, 1.2rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .24em; color: #ff6b7d; } .ttl { font: 400 clamp(1.4rem, 2vw, 2.4rem) var(--font-editorial, 'Instrument Serif', serif); font-style: italic; color: #fff; } .onair i { font: 500 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #9ad0ff; margin-right: auto; }
  .all { cursor: pointer; font: 700 clamp(.72rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-transform: uppercase; color: #fff; background: transparent; border: 1.5px solid rgba(255,255,255,.4); border-radius: 999px; padding: .35rem 1rem; } .all:disabled { opacity: .35; cursor: default; } .all:focus-visible { outline: 3px solid #fff; outline-offset: 2px; }
  .pats { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: .7rem; }
  .pt { all: unset; cursor: pointer; box-sizing: border-box; display: grid; grid-template-columns: auto 1fr; gap: .15rem .9rem; align-items: center; padding: .7rem 1rem; border-radius: 14px; background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.1); transition: transform .2s, opacity .3s, border-color .2s, background .2s; } .pt:hover { transform: translateY(-2px); background: rgba(255,255,255,.08); } .pt.on { border-color: var(--c); background: color-mix(in oklab, var(--c) 14%, #0d0a1c); box-shadow: 0 0 24px -6px var(--c); } .pt.dim { opacity: .5; } .pt:focus-visible { outline: 3px solid #fff; outline-offset: 2px; }
  .nm { font: 700 clamp(1.05rem, 1.3vw, 1.5rem) var(--font-family, 'Syne', sans-serif); color: #fff; letter-spacing: -.02em; } .pt small { grid-column: 2; font: 500 clamp(.72rem, .85vw, 1rem)/1.25 var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; }
  .don { grid-row: span 2; width: clamp(3.6rem, 6.5vh, 6rem); aspect-ratio: 1; border-radius: 50%; background: conic-gradient(from -135deg, var(--c) var(--p), rgba(255,255,255,.12) 0 270deg, transparent 0); display: grid; place-items: center; position: relative; }
  .don::before { content: ''; position: absolute; inset: 12%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #5a5266, #1a1620 62%, #050407); box-shadow: 0 4px 10px #000a, inset 0 1px 0 rgba(255,255,255,.3); }
  .don i { position: absolute; left: 50%; top: 12%; width: 3px; height: 26%; margin-left: -1.5px; background: #fff; border-radius: 2px; transform-origin: 50% 146%; transform: rotate(calc(var(--p) - 135deg)); box-shadow: 0 0 6px var(--c); z-index: 1; transition: transform .5s cubic-bezier(.3,1.4,.4,1); }
  .don b { position: relative; z-index: 2; margin-top: 34%; font: 800 clamp(.7rem, .9vw, 1.05rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; }
  details.stt > summary { width: max-content; }
  .gtabs { display: flex; gap: .5rem; flex-wrap: wrap; } .gtabs button { all: unset; cursor: pointer; padding: .4rem 1rem; border-radius: 99px; border: 1px solid rgba(255,255,255,.2); color: rgba(255,255,255,.75); font: 600 .78rem 'DM Sans', sans-serif; letter-spacing: .08em; text-transform: uppercase; } .gtabs button.on { background: #9fd3ff; color: #0b1830; border-color: transparent; } .gtabs button:focus-visible { outline: 2px solid #fff; outline-offset: 2px; }
  .gr { display: grid; grid-template-columns: minmax(0, 1fr); gap: .8rem; min-height: 0; }
  .ch { display: flex; flex-direction: column; min-height: 0; padding: .7rem 1rem; border-radius: 12px; background: #07050b; border: 1px solid rgba(255,255,255,.1); }
  .led { flex: 1; display: flex; align-items: end; gap: clamp(3px, .5vw, 8px); min-height: 5rem; margin-top: .6rem; } .led > div { flex: 1; display: grid; grid-template-rows: 1fr auto; height: 100%; text-align: center; cursor: crosshair; }
  .led i { align-self: end; height: var(--h); min-height: 3px; border-radius: 3px; background: repeating-linear-gradient(to top, var(--a1) 0 .55rem, transparent .55rem .7rem); filter: drop-shadow(0 0 6px color-mix(in oklab, var(--a1) 60%, transparent)); transition: height .6s cubic-bezier(.3,.8,.3,1); } .led > div:hover i { filter: brightness(1.5) drop-shadow(0 0 10px var(--a1)); } .led span { font: 600 clamp(.65rem, .8vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #B8A2C6; height: 1.3em; margin-top: .3rem; } .led.h24 { gap: 2px; }
  .ro { margin: 0; text-align: center; font: 600 clamp(.85rem, 1vw, 1.15rem) 'Courier New', monospace; color: #9ad0ff; min-height: 1.4em; }
  .stt { display: grid; gap: .5rem; padding: .7rem 1rem; border-radius: 12px; background: rgba(255,255,255,.04); } .starters { display: flex; flex-wrap: wrap; gap: .6rem 1.6rem; } .starters span { display: grid; grid-template-columns: auto auto; gap: .1rem .7rem; align-items: center; justify-items: start; } .starters span :global(.cov) { grid-row: span 2; } .starters b { font: 700 clamp(.95rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); } .starters small { color: #9ad0ff; font: 600 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); }

  @media (max-width: 1000px) { .hole { grid-template-columns: 1fr; } .pats { grid-template-columns: 1fr 1fr; } .gr { grid-template-columns: 1fr; } }
  @media (prefers-reduced-motion: reduce) { .turn, .nd, .ndl, .kn.kr, .don i, .led i { transition: none; } .stat { animation: none; } }
</style>
