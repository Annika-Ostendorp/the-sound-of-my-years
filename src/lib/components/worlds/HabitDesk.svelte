<script>
  // WORLD 07 · Kapitel 2: Fünf Gewohnheiten, ein Screen pro Gewohnheit (beim Scrollen). Links Regler (Anteil aller Sessions 2026), Name und Regel;
  // rechts je Gewohnheit eine eigene Frage mit eigener Darstellung: Bögen (Wanderer), Waffel (Kurzbesuch), Punktsäulen (Steady),
  // Anzeigetafel (Loop), Blasen (Ein Künstler). Alle Zahlen aus sessions.json (nur 2026).
  import Cover from '../portal/Cover.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { sessions, nameOf, imgOf, coverOf, fmt } from './data.js';

  const HB = sessions.habits;
  const HAB = {
    wanderer: { name: 'The wanderer', def: 'Six or more different artists in one session.', q: 'Which artists do I hop between?', key: 'Arc thickness: how often I jumped from one artist to the other' },
    quick: { name: 'Quick visit', def: 'A session shorter than ten minutes.', q: 'How many songs fit into a quick visit?', key: 'One square is one quick visit' },
    steady: { name: 'Steady', def: 'A few artists, no song on repeat.', q: 'On which days do I settle in?', key: 'One dot is one steady session' },
    loop: { name: 'The loop', def: 'One song comes back three times or more.', q: 'Which song did I loop the most?', key: 'One dot is one play inside a single session' },
    focus: { name: 'One artist', def: 'One artist takes 70 % of the time.', q: 'Who takes a whole session?', key: 'Circle size: number of sessions' }
  };
  const pats = Object.entries(sessions.patterns).sort((a, b) => b[1].count - a[1].count).map(([k, v]) => ({ k, ...v, ...HAB[k] }));
  // Wanderer: Künstler auf einer Linie, RAYE in der Mitte
  const hops = HB.wanderer.hops, ids = [];
  hops.forEach(([a, b]) => { [a, b].forEach((x) => { if (!ids.includes(x)) ids.push(x); }); });
  const hubs = ids.filter((x) => hops.filter(([a, b]) => a === x || b === x).length > 1).sort((a, b) => hops.filter(([p, q]) => p === b || q === b).length - hops.filter(([p, q]) => p === a || q === a).length);
  const order = []; ids.forEach((x) => { if (!hubs.includes(x)) order.push(x); });
  const mid = Math.floor(order.length / 2); const line = [...order.slice(0, mid), ...hubs.slice().reverse(), ...order.slice(mid)];
  const xs = (i) => 7 + (i * 86) / (line.length - 1);
  const mxh = Math.max(...hops.map((h) => h[2]));
  const arc = ([a, b, n], i) => { const x1 = xs(line.indexOf(a)) * 8, x2 = xs(line.indexOf(b)) * 8, lo = Math.min(x1, x2), hi = Math.max(x1, x2), rx = (hi - lo) / 2; return { i, d: `M ${lo} 250 A ${rx} ${Math.min(200, rx * 0.8)} 0 0 1 ${hi} 250`, w: 3 + (n / mxh) * 20, n, cx: (lo + hi) / 2, cy: 250 - Math.min(200, rx * 0.8) - 8 }; };
  const arcs = hops.map(arc).sort((a, b) => b.w - a.w);
  const WD = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];
  const wdMax = Math.max(...HB.steady.weekdays), wdPk = HB.steady.weekdays.indexOf(wdMax), wdTot = HB.steady.weekdays.reduce((a, b) => a + b, 0);
  const qb = HB.quick.songBins, qTot = qb.reduce((a, b) => a + b, 0);
  const waffle = qb.flatMap((c, i) => Array(c).fill(i));
  const fa = HB.focus.artists, fTot = sessions.patterns.focus.count, fk = 2.1;
  const lp = HB.loop.top, lTot = sessions.patterns.loop.count;
  const INS = {
    wanderer: () => ['', `${nameOf(hops[0][0])} and ${nameOf(hops[0][1])}`, ` are my most common hop: ${hops[0][2]} times.`],
    quick: () => ['', `${Math.round(HB.quick.oneSongShare * 100)} %`, ' of my quick visits are a single song.'],
    loop: () => ['Most loops stop at ', '3 plays', ` (${HB.loop.repeatBins[0]} of ${lTot}). The record is ${lp[0][2]}.`],
    focus: () => ['', nameOf(fa[0][0]), ` took ${fa[0][1]} of my ${fTot} one-artist sessions.`]
  };
  const DAY = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
  INS.steady = () => ['', DAY[wdPk], ` is my steadiest day: ${wdMax} of ${wdTot} sessions.`];
  const WC = ['#D4CFFF', '#A29BF0', '#6B5FD6', '#3d3580'];
  // Animation beim Einblenden und Hover-Auskunft: Die Zeile unter der Grafik zeigt ohne Hover die Erkenntnis, mit Hover die Zahl zum berührten Element.
  let seen = $state({}), hv = $state({ k: '', t: '', i: -1 });
  const inview = (node, k) => { const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { seen[k] = true; io.disconnect(); } }, { threshold: 0.35 }); io.observe(node); return { destroy: () => io.disconnect() }; };
  const on = (k, t, i) => () => (hv = { k, t, i });
  const off = () => (hv = { k: '', t: '', i: -1 });
  const hot = (k, t, i) => hv.k === k && hv.t === t && hv.i === i;
  const dim = (k) => hv.k === k && hv.i >= 0;
  const SONGS = ['one song', 'two songs', 'three songs', 'four or more songs'];
  const nodeHops = (id) => hops.filter(([a, b]) => a === id || b === id).reduce((x, h) => x + h[2], 0);
  const readout = (h, ins) => {
    if (!(hv.k === h.k && hv.i >= 0)) return ins;
    const i = hv.i;
    if (h.k === 'wanderer') return hv.t === 'a' ? ['', `${nameOf(hops[i][0])} and ${nameOf(hops[i][1])}`, `: ${hops[i][2]} hops in one direction or the other.`] : ['', nameOf(line[i]), `: ${nodeHops(line[i])} hops to the artists shown here.`];
    if (h.k === 'quick') return ['', `${qb[i]} of ${qTot}`, ` quick visits had ${SONGS[i]}.`];
    if (h.k === 'steady') return ['', `${HB.steady.weekdays[i]} sessions`, ` started on a ${DAY[i]}.`];
    if (h.k === 'loop') return ['', lp[i][0].replace(/ \([Ff]eat\..*\)/, ''), ` by ${nameOf(lp[i][1])}: ${lp[i][2]} plays in one session.`];
    return ['', nameOf(fa[i][0]), ` filled ${fa[i][1]} of my ${fTot} one-artist sessions.`];
  };
</script>

<div class="hs">
  {#each pats as h, n (h.k)}
    {@const ins = readout(h, INS[h.k]())}
    <section class="scr" class:in={seen[h.k]} aria-label={h.name} use:inview={h.k}>
      <div class="lft" use:cinematicReveal>
        <p class="no">Habit {n + 1} of 5</p>
        <span class="don" style="--p:{seen[h.k] ? h.share * 270 : 0}deg"><i></i><b>{Math.round(h.share * 100)}%</b></span>
        <p class="vm">of all my sessions</p>
        <h4>{h.name}</h4>
        <p class="vd">{h.def}</p>
      </div>
      <div class="rgt" use:cinematicReveal={{ y: 40 }}>
        <h5 class="q">{h.q}</h5>
        <div class="viz" class:dim={dim(h.k)}>
          {#if h.k === 'wanderer'}
            <div class="arcs">
              <svg viewBox="0 0 800 300" preserveAspectRatio="xMidYMax meet">
                {#each arcs as a, i}
                  {@const hit = hv.k === 'wanderer' && (hv.t === 'a' ? hv.i === a.i : hops[a.i].slice(0, 2).includes(line[hv.i]))}
                  <g class="ar" class:hot={hit} style="--d:{i * 140}ms">
                    <path class="ln" d={a.d} pathLength="1" fill="none" stroke="#A29BF0" stroke-width={a.w} stroke-linecap="round" />
                    <path d={a.d} fill="none" stroke="transparent" stroke-width={a.w + 16} role="presentation" onmouseenter={on('wanderer', 'a', a.i)} onmouseleave={off} />
                    <text x={a.cx} y={a.cy} text-anchor="middle" class="at">{a.n}</text>
                  </g>
                {/each}
              </svg>
              {#each line as id, i}<span class="nd" class:hot={hot('wanderer', 'n', i)} role="presentation" style="left:{xs(i)}%" onmouseenter={on('wanderer', 'n', i)} onmouseleave={off}><span class="cv"><Cover src={imgOf(id)} label={nameOf(id)} round size="100%" /></span><b>{nameOf(id)}</b></span>{/each}
            </div>
          {:else if h.k === 'quick'}
            <p class="wh"><b>{qTot}</b> quick visits, one square each. Colour = number of songs.</p>
            <div class="waf" role="img" aria-label="{fmt(qTot)} quick visits by number of songs">{#each waffle as c, i}<i class:hot={hot('quick', 'g', c)} style="background:{WC[c]};--d:{Math.min(i * 4, 1100)}ms"></i>{/each}</div>
            <p class="wl">{#each qb as c, i}<button class:hot={hot('quick', 'g', i)} onmouseenter={on('quick', 'g', i)} onmouseleave={off} onfocus={on('quick', 'g', i)} onblur={off}><i style="background:{WC[i]}"></i><b>{c}</b> with {i === 3 ? '4+ songs' : i === 0 ? '1 song' : i + 1 + ' songs'}</button>{/each}</p>
          {:else if h.k === 'steady'}
            <div class="dots" role="group" aria-label="Steady sessions by weekday">
              {#each HB.steady.weekdays as c, i}
                <div class:pk={i === wdPk} class:hot={hot('steady', 'd', i)} role="presentation" onmouseenter={on('steady', 'd', i)} onmouseleave={off}><span class="st">{#each Array(c) as _, j}<i style="--d:{i * 90 + j * 22}ms"></i>{/each}</span><b>{WD[i]}</b></div>
              {/each}
            </div>
          {:else if h.k === 'loop'}
            <ol class="sb">
              {#each lp as [t, a, c], i}
                <li class:hot={hot('loop', 'r', i)} onmouseenter={on('loop', 'r', i)} onmouseleave={off} style="--d:{i * 150}ms"><span class="cv"><Cover src={coverOf(a, t)} label={t} round size="100%" /></span><span class="tt"><b>{t.replace(/ \([Ff]eat\..*\)/, '')}</b><small>{nameOf(a)}</small></span><span class="pp">{#each Array(c) as _, j}<i style="--d:{i * 150 + j * 45}ms"></i>{/each}</span><span class="nm">×{c}</span></li>
              {/each}
            </ol>
          {:else}
            <div class="bub">
              {#each fa as [id, c], i}
                <span class="bb" class:hot={hot('focus', 'b', i)} role="presentation" style="--d:{i * 120}ms" onmouseenter={on('focus', 'b', i)} onmouseleave={off}><span class="ring" style="width:{Math.sqrt(c) * fk}rem"><Cover src={imgOf(id)} label={nameOf(id)} round size="100%" /></span><b>{nameOf(id)}</b><small>{c}</small></span>
              {/each}
            </div>
          {/if}
        </div>
        <p class="ins" aria-live="polite">{ins[0]}<em>{ins[1]}</em>{ins[2]}</p>
      </div>
    </section>
  {/each}
</div>

<style>
  .hs { display: grid; }
  .scr { min-height: min(80svh, 48rem); display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 1.5fr); gap: clamp(1.5rem, 4vw, 5rem); align-items: center; padding: clamp(1.4rem, 5svh, 4rem) 0; border-top: 1px solid rgba(162,155,240,.16); } .scr:first-child { border-top: 0; }
  .lft { display: grid; justify-items: start; gap: clamp(.5rem, 1.4svh, 1rem); } .lft p, .lft h4 { margin: 0; }
  .no { font: 700 .78rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .24em; text-transform: uppercase; color: #A29BF0; }
  h4 { font: 650 clamp(1.8rem, 3.2vw, 3.6rem)/1.05 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #FFF3EE; }
  @property --p { syntax: '<angle>'; inherits: true; initial-value: 0deg; }
  .don { transition: --p 1.6s cubic-bezier(.2,.8,.2,1); width: clamp(9rem, 27svh, 16rem); aspect-ratio: 1; border-radius: 50%; background: conic-gradient(from -135deg, #A29BF0 var(--p), rgba(255,255,255,.12) 0 270deg, transparent 0); display: grid; place-items: center; position: relative; }
  .don::before { content: ''; position: absolute; inset: 12%; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #5a5280, #1a1630 62%, #050407); box-shadow: 0 4px 10px #000a, inset 0 1px 0 rgba(255,255,255,.3); }
  .don i { position: absolute; left: 50%; top: 12%; width: 4px; height: 26%; margin-left: -2px; background: #fff; border-radius: 2px; transform-origin: 50% 146%; transform: rotate(calc(var(--p) - 135deg)); box-shadow: 0 0 8px #A29BF0; z-index: 1; }
  .don b { position: relative; z-index: 2; margin-top: 34%; font: 800 clamp(1.6rem, 3vw, 3.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #fff; }
  .vd { font: 500 clamp(1rem, 1.3vw, 1.5rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #E4DFFF; max-width: 26rem; } .vm { margin-top: -.3rem !important; font: 600 clamp(.9rem, 1.05vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #B8B2E6; }
  .rgt { display: grid; gap: clamp(.7rem, 1.8svh, 1.3rem); min-width: 0; }
  .q { margin: 0; white-space: nowrap; font: 650 clamp(1.3rem, 2.5vw, 3rem)/1.1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; color: #FFF3EE; }
  .viz { min-height: clamp(12rem, 34svh, 20rem); display: grid; align-items: end; }
  .ins { margin: 0; font: 650 clamp(1.2rem, 1.9vw, 2.2rem)/1.2 var(--font-family, 'Syne', sans-serif); letter-spacing: -.01em; color: #FFF3EE; } .ins em { font-style: normal; color: #D4CFFF; }
  .lgX { margin: 0; display: flex; flex-wrap: wrap; gap: .4rem 1.8rem; font: 600 clamp(.95rem, 1.15vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #D4CFFF; } .lg span { display: inline-flex; align-items: center; gap: .55rem; } .lg i { display: inline-block; width: 1.15rem; height: 1.15rem; flex: none; } .lg .ld { border-radius: 50%; background: conic-gradient(from -135deg, #A29BF0 0 120deg, rgba(255,255,255,.18) 0 270deg, transparent 0); }
  /* Wanderer: Bögen */
  .arcs { position: relative; width: 100%; aspect-ratio: 800 / 330; } .arcs svg { position: absolute; inset: 0 0 auto 0; width: 100%; height: 90.9%; overflow: visible; } .at { font: 700 15px var(--font-body, 'DM Sans', sans-serif); fill: #fff; paint-order: stroke; stroke: #0c0a1f; stroke-width: 4px; }
  .nd { position: absolute; bottom: 0; transform: translateX(-50%); width: 11%; display: grid; justify-items: center; gap: .3rem; } .nd .cv { display: block; width: 78%; aspect-ratio: 1; border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 2px #A29BF0; } .nd b { font: 700 clamp(.75rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; text-align: center; line-height: 1.15; }
  /* Kurzbesuch: Waffel */
  .viz.wf { align-content: end; gap: .8rem; } .waf { display: grid; grid-template-columns: repeat(28, 1fr); gap: clamp(2px, .35vw, 5px); } .waf i { aspect-ratio: 1; border-radius: 3px; }
  .wl { margin: 0; display: flex; flex-wrap: wrap; gap: .3rem 1.4rem; font: 600 clamp(.95rem, 1.15vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #E4DFFF; } .wl span { display: inline-flex; align-items: center; gap: .5rem; } .wl i { width: 1rem; height: 1rem; border-radius: 3px; display: inline-block; }
  /* Steady: Punktsäulen */
  .dots { display: grid; grid-template-columns: repeat(7, 1fr); gap: clamp(.4rem, 1.2vw, 1.4rem); align-items: end; height: 100%; } .dots > div { display: grid; justify-items: center; gap: .5rem; align-content: end; } .st { display: flex; flex-direction: column-reverse; align-items: center; gap: 3px; } .st i { width: clamp(.5rem, .8vw, .85rem); aspect-ratio: 1; border-radius: 50%; background: #8d86e0; } .dots .pk .st i { background: #D4CFFF; box-shadow: 0 0 8px #A29BF0; } .dots b { font: 700 clamp(.85rem, 1.05vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #E4DFFF; }
  /* Loop: Anzeigetafel */
  .sb { margin: 0; padding: 0; list-style: none; display: grid; gap: clamp(.4rem, 1.2svh, .8rem); } .sb li { display: grid; grid-template-columns: clamp(2.6rem, 3.6vw, 4rem) minmax(0, 1.1fr) minmax(0, 1.2fr) auto; gap: clamp(.6rem, 1.2vw, 1.4rem); align-items: center; } .sb .cv { display: block; aspect-ratio: 1; border-radius: 10px; overflow: hidden; } .sb .tt { display: grid; min-width: 0; } .sb .tt b { font: 700 clamp(.95rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; } .sb .tt small { font: 500 clamp(.8rem, .95vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #B8B2E6; }
  .sb .pp { display: flex; flex-wrap: wrap; gap: 3px; } .sb .pp i { width: clamp(.45rem, .65vw, .7rem); aspect-ratio: 1; border-radius: 50%; background: #A29BF0; } .sb .nm { font: 800 clamp(1.4rem, 2.2vw, 2.6rem) var(--font-family, 'Syne', sans-serif); color: #D4CFFF; letter-spacing: -.02em; min-width: 3.4rem; text-align: right; }
  /* Ein Künstler: Blasen */
  .bub { display: flex; flex-wrap: wrap; align-items: end; justify-content: center; gap: .8rem clamp(.8rem, 2vw, 2rem); } .bb { display: grid; justify-items: center; gap: .2rem; } .bb .ring { display: block; aspect-ratio: 1; border-radius: 50%; overflow: hidden; box-shadow: 0 0 0 3px #A29BF0, 0 0 30px rgba(162,155,240,.35); } .bb b { font: 700 clamp(.85rem, 1.05vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #fff; } .bb small { font: 800 clamp(.95rem, 1.2vw, 1.4rem) var(--font-family, 'Syne', sans-serif); color: #D4CFFF; }
  /* Einblenden (beim Scrollen in den Screen) und Hover */
  .viz.dim > :global(*) { transition: opacity .2s; }
  .ar .ln { stroke-opacity: .6; stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset 1.3s cubic-bezier(.3,.7,.2,1) var(--d), stroke-opacity .2s; } .in .ar .ln { stroke-dashoffset: 0; } .ar .at { opacity: 0; transition: opacity .5s calc(var(--d) + 900ms); } .in .ar .at { opacity: 1; }
  .viz.dim .ar:not(.hot) .ln { stroke-opacity: .15; } .viz.dim .ar:not(.hot) .at { opacity: .25; } .ar.hot .ln { stroke-opacity: 1; stroke: #D4CFFF; }
  .nd { transition: opacity .2s, transform .5s; cursor: default; } .viz.dim .nd:not(.hot) { opacity: .45; } .nd.hot .cv { box-shadow: 0 0 0 3px #D4CFFF, 0 0 24px #A29BF0; } .ar path[stroke="transparent"] { cursor: pointer; pointer-events: stroke; }
  .waf i { opacity: 0; transform: scale(.3); transition: opacity .35s var(--d), transform .35s var(--d), filter .2s; } .in .waf i { opacity: 1; transform: none; } .viz.dim .waf i:not(.hot) { opacity: .18; transition-delay: 0s; }
  .wh { margin: 0; font: 600 clamp(.95rem, 1.2vw, 1.35rem) var(--font-body, 'DM Sans', sans-serif); color: #E4DFFF; } .wh b { color: #fff; }
  .wl button { all: unset; cursor: pointer; display: inline-flex; align-items: center; gap: .5rem; padding: .35rem .8rem; border-radius: 999px; border: 1.5px solid rgba(162,155,240,.3); } .wl button.hot, .wl button:hover { background: rgba(162,155,240,.22); border-color: #D4CFFF; } .wl button b { color: #fff; } .wl button:focus-visible { outline: 2px solid #fff; }
  .st i { opacity: 0; transform: translateY(-14px); transition: opacity .3s var(--d), transform .35s var(--d), background .2s; } .in .st i { opacity: 1; transform: none; } .dots > div { transition: opacity .2s; cursor: default; } .viz.dim .dots > div:not(.hot) { opacity: .35; } .dots > div.hot .st i { background: #D4CFFF; box-shadow: 0 0 8px #A29BF0; }
  .sb li { transition: opacity .2s, transform .2s; } .viz.dim .sb li:not(.hot) { opacity: .35; } .sb li.hot { transform: translateX(6px); } .sb .pp i { opacity: 0; transform: scale(.2); transition: opacity .25s var(--d), transform .25s var(--d); } .in .sb .pp i { opacity: 1; transform: none; } .sb .nm, .sb .tt, .sb .cv { transition: opacity .6s var(--d); opacity: 0; } .in .sb .nm, .in .sb .tt, .in .sb .cv { opacity: 1; }
  .bb { opacity: 0; transform: scale(.5); transition: opacity .5s var(--d), transform .6s cubic-bezier(.3,1.4,.4,1) var(--d); } .in .bb { opacity: 1; transform: none; } .viz.dim .bb:not(.hot) { opacity: .4; transition-delay: 0s; } .bb.hot .ring { box-shadow: 0 0 0 4px #D4CFFF, 0 0 40px rgba(162,155,240,.7); }
  .ins { min-height: 2.5em; }
  @media (prefers-reduced-motion: reduce) { .ar .ln, .waf i, .st i, .sb .pp i, .bb { transition: none !important; opacity: 1; transform: none; stroke-dashoffset: 0; } .don { transition: none; } }
  @media (max-width: 1000px) { .scr { grid-template-columns: 1fr; } }
</style>
