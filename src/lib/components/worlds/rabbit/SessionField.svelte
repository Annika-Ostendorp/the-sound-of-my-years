<script>
  // WORLD 07 · Kapitel 2: Alle Sessions 2026 als Punktfeld. Ein Punkt = eine Session (1.039). Beim Scrollen ordnen sich dieselben Punkte
  // viermal neu: Wann? (Kalender) → Wie lange? → Wie viele Künstler? → Welche Gewohnheit? Hover liefert die Zahl zum berührten Punkt/Balken.
  // Alle Daten aus sessions.json → year.rows (nur 2026): [Tag im Jahr, Startminute, Minuten, Künstler, Songs, Gewohnheit].
  import { onMount } from 'svelte';
  import { sessions } from '../../shared/data.js';

  const Y = sessions.year, ROWS = Y.rows, N = ROWS.length, DAYS = Math.max(...ROWS.map((r) => r[0])) + 1;
  const DOY = 0, START = 1, MIN = 2, ART = 3, SNG = 4, HAB = 5;
  const HNAME = {
    wanderer: { name: 'The wanderer', rule: 'Six or more different artists in one session.', pl: 'wanderers' },
    quick: { name: 'Quick visit', rule: 'A session shorter than ten minutes.', pl: 'quick visits' },
    loop: { name: 'The loop', rule: 'One song comes back three times or more.', pl: 'loops' },
    steady: { name: 'Steady', rule: 'A few artists, no song on repeat.', pl: 'steady sessions' },
    focus: { name: 'One artist', rule: 'One artist fills 70 % or more of the session.', pl: 'one-artist sessions' }
  };
  const hcount = Y.habits.map((_, h) => ROWS.filter((r) => r[HAB] === h).length);
  const horder = Y.habits.map((_, h) => h).sort((a, b) => hcount[b] - hcount[a]);
  const hrank = []; horder.forEach((h, i) => (hrank[h] = i));
  const HCOL = ['#E4E0FF', '#A29BF0', '#8F86FF', '#C5BCFF', '#6B5FD6'];

  const QUESTIONS = ['At what time did my sessions start?', 'How long did they last?', 'How many artists in one go?', 'Which habit was each one?'];
  const PILLS = ['Start time', 'How long', 'How many artists', 'Which habit'];
  const DB = [5, 15, 30, 60, 120, 240];
  const DLAB = ['< 5 min', '5–15', '15–30', '30–60', '1–2 h', '2–4 h', '4 h +'];
  const dbin = (m) => { let i = 0; while (i < DB.length && m >= DB[i]) i++; return i; };
  const abin = (a) => Math.min(Math.max(a, 1), 10) - 1;
  const ALAB = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10 +'];
  const hbin = (r) => Math.floor(r[START] / 60) % 24;
  const BINS = [ROWS.map(hbin),
    ROWS.map((r) => dbin(r[MIN])),
    ROWS.map((r) => abin(r[ART])),
    ROWS.map((r) => hrank[r[HAB]])];
  const NB = [24, 7, 10, 5];
  const counts = (v) => { const c = Array(NB[v]).fill(0); BINS[v].forEach((b) => c[b]++); return c; };
  const CNT = [counts(0), counts(1), counts(2), counts(3)];

  const hr12 = (min) => { const h = Math.floor(min / 60) % 24; return `${h % 12 || 12} ${h < 12 ? 'am' : 'pm'}`; };
  const clock = (min) => { const h = Math.floor(min / 60) % 24, m = Math.floor(min % 60); return `${h % 12 || 12}:${String(m).padStart(2, '0')} ${h < 12 ? 'am' : 'pm'}`; };
  const dayOf = (d) => new Date(Date.UTC(2026, 0, 1 + d)).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' });
  const dur = (m) => (m < 60 ? `${Math.round(m)} min` : `${(m / 60).toFixed(1)} h`);
  const plural = (n, a, b) => (n === 1 ? a : b);

  // Erkenntnis pro Ansicht (ohne Hover). Der Median steht schon im Beat davor und wird hier nicht wiederholt.
  const hist = CNT[0], peakH = hist.indexOf(Math.max(...hist));
  const over1 = ROWS.filter((r) => r[MIN] >= 60).length;
  const aCnt = CNT[2], aMode = aCnt.indexOf(Math.max(...aCnt));
  const top2 = horder.slice(0, 2);
  const INS = [
    ['Most sessions began between ', `${hr12(peakH * 60)} and ${hr12(peakH * 60 + 60)}`, '.'],
    ['', `${over1} sessions`, ` ran longer than an hour. The longest took ${(sessions.longestMinutes / 60).toFixed(1)} hours.`],
    ['Most sessions stayed with ', (aMode === 9 ? 'ten or more artists' : `${aMode + 1} ${plural(aMode + 1, 'artist', 'artists')}`), ` (${aCnt[aMode]} of ${N}).`],
    ['', `${Math.round(((hcount[top2[0]] + hcount[top2[1]]) / N) * 100)} %`, ` of my sessions were ${HNAME[Y.habits[top2[0]]].pl} or ${HNAME[Y.habits[top2[1]]].pl}.`]
  ];

  let wrap, cv, box, view = $state(0), ro = $state(INS[0]), W = $state(0), H = $state(0), labels = $state([]), started = $state(false);
  let hv = null; // { v, i } : Treffer im aktuellen View
  let ctx, dpr = 1, geom = [], X, Y2, C, R;
  let curX = new Float32Array(N), curY = new Float32Array(N), curC = new Float32Array(N * 3), curR = 2;
  let fromX = new Float32Array(N), fromY = new Float32Array(N), fromC = new Float32Array(N * 3), fromR = 2;
  let t0 = 0, raf = 0, anim = false, match = null, reduced = false;
  const DUR = 950, STAG = 420;
  const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
  const BASE = hex('#A29BF0');
  const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const delay = ROWS.map((_, i) => ((i * 7919) % N) / N);

  function layout() {
    const w = W, h = H, pl = 64, pr = 20;
    const pw = w - pl - pr;
    geom = []; X = []; Y2 = []; C = []; R = [];
    const col = (v) => { const a = new Float32Array(N * 3); for (let i = 0; i < N; i++) { const c = v === 3 ? hex(HCOL[BINS[3][i]]) : BASE; a[i * 3] = c[0]; a[i * 3 + 1] = c[1]; a[i * 3 + 2] = c[2]; } return a; };
    // View 1–3: gepackte Punktsäulen
    for (let v = 0; v <= 3; v++) {
      const nb = NB[v], pt = 26, pb = v === 3 ? 150 : 44, ph = h - pt - pb, cw = pw / nb, cnt = CNT[v], mx = Math.max(...cnt);
      let d = 15, cols = 1;
      for (; d > 2.4; d -= 0.2) { cols = Math.max(1, Math.floor((cw * 0.78) / d)); if (Math.ceil(mx / cols) * d <= ph - 8) break; }
      cols = Math.max(1, Math.floor((cw * 0.78) / d));
      const k = Array(nb).fill(0), x = new Float32Array(N), y = new Float32Array(N), L = [];
      BINS[v].forEach((b, i) => {
        const n = k[b]++, row = Math.floor(n / cols), c = n % cols, inRow = Math.min(cols, cnt[b] - row * cols);
        x[i] = pl + cw * (b + 0.5) + (c - (inRow - 1) / 2) * d; y[i] = pt + ph - d / 2 - row * d;
      });
      X[v] = x; Y2[v] = y; C[v] = col(v); R[v] = d * 0.4;
      for (let b = 0; b < nb; b++) {
        const cx = pl + cw * (b + 0.5), top = pt + ph - Math.ceil(cnt[b] / cols) * d;
        if (v === 3) {
          const hn = HNAME[Y.habits[horder[b]]];
          L.push({ k: 'hab', x: cx, y: h - pb + 14, w: cw - 14, t: hn.name, s: `${Math.round((cnt[b] / N) * 100)} %`, r: hn.rule });
        } else {
          if (v !== 0 || b % 3 === 0) L.push({ k: 'x', x: cx, y: h - pb + 12, t: v === 0 ? hr12(b * 60) : v === 1 ? DLAB[b] : ALAB[b] });
          L.push({ k: 'n', x: cx, y: top - 20, t: String(cnt[b]) });
        }
      }
      L.push({ k: 'base', x: pl, y: pt + ph + 3, w: pw });
      geom[v] = { pl, pt, pw, ph, cw, nb, L };
    }
  }

  function goTo(v, instant = false) {
    for (let i = 0; i < N; i++) { fromX[i] = curX[i]; fromY[i] = curY[i]; }
    fromC.set(curC); fromR = curR;
    t0 = performance.now(); anim = !(instant || reduced);
    if (!anim) { settle(v); }
    loop();
  }
  function settle(v) { curX.set(X[v]); curY.set(Y2[v]); curC.set(C[v]); curR = R[v]; }
  function loop() { if (raf) return; raf = requestAnimationFrame(frame); }
  function frame(now) {
    raf = 0;
    const v = view, el = now - t0, total = DUR + STAG;
    if (anim) {
      for (let i = 0; i < N; i++) {
        const t = Math.min(1, Math.max(0, (el - delay[i] * STAG) / DUR)), e = ease(t);
        curX[i] = fromX[i] + (X[v][i] - fromX[i]) * e; curY[i] = fromY[i] + (Y2[v][i] - fromY[i]) * e;
        for (let j = 0; j < 3; j++) curC[i * 3 + j] = fromC[i * 3 + j] + (C[v][i * 3 + j] - fromC[i * 3 + j]) * e;
      }
      const e = ease(Math.min(1, el / total)); curR = fromR + (R[v] - fromR) * e;
      if (el >= total) { anim = false; settle(v); }
    }
    draw();
    if (anim) loop();
  }
  function draw() {
    if (!ctx) return;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    const dimAlpha = view === 3 ? 0.9 : 0.72;
    for (let pass = 0; pass < 2; pass++) {
      for (let i = 0; i < N; i++) {
        const on = match ? match[i] === 1 : true;
        if ((pass === 0) === on && match) continue;
        if (!match && pass === 1) continue;
        const a = match ? (on ? 1 : 0.16) : dimAlpha;
        ctx.fillStyle = `rgba(${curC[i * 3] | 0},${curC[i * 3 + 1] | 0},${curC[i * 3 + 2] | 0},${a})`;
        ctx.beginPath(); ctx.arc(curX[i], curY[i], on && match ? curR * 1.25 : curR, 0, 6.2832); ctx.fill();
      }
    }
  }

  function setMatch(m) { match = m; if (!anim) draw(); }
  function hover(e) {
    if (anim || !geom[view]) return;
    const r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top, g = geom[view];
    const b = Math.floor((x - g.pl) / g.cw);
    if (b < 0 || b >= g.nb || y < g.pt || !CNT[view][b]) return leave();
    const m = new Uint8Array(N); BINS[view].forEach((bb, i) => { if (bb === b) m[i] = 1; }); setMatch(m);
    const n = CNT[view][b];
    if (view === 0) ro = ['', `${n} ${plural(n, 'session', 'sessions')}`, ` ${plural(n, 'started', 'started')} between ${hr12(b * 60)} and ${hr12(b * 60 + 60)}.`];
    else if (view === 1) ro = ['', `${n} ${plural(n, 'session', 'sessions')}`, ` ${plural(n, 'ran', 'ran')} ${b === 0 ? 'under 5 minutes' : b === 6 ? 'longer than 4 hours' : b === 4 ? 'between 1 and 2 hours' : b === 5 ? 'between 2 and 4 hours' : `${DB[b - 1]} to ${DB[b]} minutes`}.`];
    else if (view === 2) ro = ['', `${n} ${plural(n, 'session', 'sessions')}`, ` ${plural(n, 'has', 'had')} ${b === 9 ? 'ten or more artists' : `${b + 1} ${plural(b + 1, 'artist', 'artists')}`}.`];
    else { const hn = HNAME[Y.habits[horder[b]]]; ro = ['', hn.name, `: ${n} sessions, ${((n / N) * 100).toFixed(1)} % of all.`]; }
  }
  function leave() { ro = INS[view]; setMatch(null); }

  function size() {
    const r = box.getBoundingClientRect(); W = Math.round(r.width); H = Math.round(r.height);
    dpr = Math.min(2, window.devicePixelRatio || 1); cv.width = W * dpr; cv.height = H * dpr; cv.style.width = W + 'px'; cv.style.height = H + 'px';
    ctx = cv.getContext('2d'); layout(); labels = geom[view].L;
    if (started) { settle(view); anim = false; draw(); }
  }
  function onScroll() {
    if (!wrap) return;
    const r = wrap.getBoundingClientRect(), span = r.height - window.innerHeight;
    const p = span > 0 ? Math.min(1, Math.max(0, -r.top / span)) : 0, v = Math.min(3, Math.floor(p * 4));
    if (v !== view) { view = v; ro = INS[v]; match = null; labels = geom[v].L; if (started) goTo(v); }
  }
  function jump(v) {
    const r = wrap.getBoundingClientRect(), span = r.height - window.innerHeight, top = window.scrollY + r.top;
    window.scrollTo({ top: top + ((v + 0.5) / 4) * span, behavior: reduced ? 'auto' : 'smooth' });
  }

  onMount(() => {
    reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    size();
    // Startzustand: Punkte verstreut, fliegen beim ersten Sichtbarwerden in den Kalender
    for (let i = 0; i < N; i++) { curX[i] = W * (0.5 + Math.sin(i * 12.9898) * 0.5); curY[i] = H * (0.5 + Math.cos(i * 78.233) * 0.5); curC.set(C[0].subarray(i * 3, i * 3 + 3), i * 3); }
    curR = 1.2; draw();
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting && !started) { started = true; goTo(view); } }, { threshold: 0.35 });
    io.observe(box);
    const ro2 = new ResizeObserver(() => size()); ro2.observe(box);
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
    return () => { io.disconnect(); ro2.disconnect(); window.removeEventListener('scroll', onScroll); cancelAnimationFrame(raf); };
  });
</script>

<div class="sf" bind:this={wrap}>
  <div class="pin">
    <h4 class="q">{#key view}<span>{QUESTIONS[view]}</span>{/key}</h4>
    <div class="box" bind:this={box}>
      <canvas bind:this={cv} onmousemove={hover} onmouseleave={leave} aria-label="One dot for each of my {N} listening sessions in 2026"></canvas>
      <div class="lab" aria-hidden="true">
        {#key view}
          {#each labels as l, i (i)}
            {#if l.k === 'hl'}
              <i class="hl" style="top:{l.y}px;left:{l.x}px;width:{l.w}px"></i><b class="yl" style="top:{l.y}px">{l.t}</b>
            {:else if l.k === 'base'}
              <i class="bs" style="top:{l.y}px;left:{l.x}px;width:{l.w}px"></i>
            {:else if l.k === 'hab'}
              <div class="hb" style="left:{l.x}px;top:{l.y}px;width:{l.w}px"><strong>{l.s}</strong><b>{l.t}</b><small>{l.r}</small></div>
            {:else}
              <span class="tk {l.k}" style="left:{l.x}px;top:{l.y}px">{l.t}</span>
            {/if}
          {/each}
        {/key}
      </div>
    </div>
    <p class="ro" aria-live="polite">{ro[0]}<b>{ro[1]}</b>{ro[2]}</p>
    <div class="steps" role="tablist">
      {#each PILLS as p, i}
        <button type="button" class:on={view === i} onclick={() => jump(i)}>{p}</button>
      {/each}
    </div>
  </div>
</div>

<style>
  .sf { height: calc(100svh + 3 * 62svh); position: relative; }
  .pin { position: sticky; top: 0; height: 100svh; display: flex; flex-direction: column; padding: clamp(1rem, 3svh, 2rem) clamp(1.2rem, 5vw, 5rem) clamp(.9rem, 2.4svh, 1.6rem); max-width: 84rem; margin: 0 auto; box-sizing: border-box; }
  .q { margin: 0; font: 650 clamp(1.5rem, 3.4svh + .8vw, 2.5rem) var(--font-family, 'Syne', sans-serif); color: #f5f1ff; letter-spacing: -.01em; white-space: nowrap; text-align: center; line-height: 1.15; min-height: 1.2em; }
  .q span { display: inline-block; animation: qin .7s cubic-bezier(.16, 1, .3, 1) both; }
  @keyframes qin { from { opacity: 0; transform: translateY(.5em); } }
  .box { position: relative; flex: 1; min-height: 0; margin-top: clamp(.6rem, 2svh, 1.4rem); }
  canvas { position: absolute; inset: 0; display: block; cursor: crosshair; }
  .lab { position: absolute; inset: 0; pointer-events: none; font-family: var(--font-body, 'DM Sans', sans-serif); color: #B9B3E6; }
  .lab > * { animation: lin .8s .5s both; }
  @keyframes lin { from { opacity: 0; } }
  .hl, .bs { position: absolute; height: 1px; background: color-mix(in oklab, #A29BF0 22%, transparent); }
  .bs { background: color-mix(in oklab, #A29BF0 45%, transparent); }
  .yl { position: absolute; left: 0; width: 56px; text-align: right; transform: translateY(-50%); font: 500 clamp(.78rem, 1.5svh + .2vw, .95rem) var(--font-body, 'DM Sans', sans-serif); color: #B9B3E6; }
  .tk { position: absolute; transform: translateX(-50%); font: 500 clamp(.8rem, 1.6svh + .2vw, 1rem) var(--font-body, 'DM Sans', sans-serif); white-space: nowrap; }
  .tk.n { color: #f5f1ff; font-weight: 600; transform: translateX(-50%); }
  .hb { position: absolute; transform: translateX(-50%); text-align: center; display: grid; gap: .1rem; }
  .hb b { font: 600 clamp(.95rem, 1.9svh + .2vw, 1.15rem) var(--font-family, 'Syne', sans-serif); color: #f5f1ff; }
  .hb strong { font: 700 clamp(1.9rem, 4.6svh + .4vw, 2.9rem)/1 var(--font-family, 'Syne', sans-serif); color: #fff; letter-spacing: -.02em; }
  .hb small { font: 400 clamp(.78rem, 1.5svh + .2vw, .92rem)/1.3 var(--font-body, 'DM Sans', sans-serif); color: #B9B3E6; }
  .ro { margin: clamp(.4rem, 1.4svh, 1rem) 0 0; min-height: 1.6em; text-align: center; font: 400 clamp(1rem, 2svh + .3vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); color: #d9d4f5; }
  .ro b { font-weight: 600; color: #fff; }
  .steps { display: flex; justify-content: center; gap: .5rem; margin-top: clamp(.5rem, 1.4svh, 1rem); }
  .steps button { font: 500 .88rem var(--font-body, 'DM Sans', sans-serif); color: #B9B3E6; background: transparent; border: 1px solid color-mix(in oklab, #A29BF0 40%, transparent); border-radius: 99px; padding: .35rem .95rem; cursor: pointer; transition: background .3s, color .3s; }
  .steps button.on { background: #A29BF0; color: #0c0a1f; border-color: #A29BF0; }
  .steps button:hover:not(.on) { background: color-mix(in oklab, #A29BF0 20%, transparent); }
  @media (prefers-reduced-motion: reduce) { .q span, .lab > * { animation: none; } }
</style>
