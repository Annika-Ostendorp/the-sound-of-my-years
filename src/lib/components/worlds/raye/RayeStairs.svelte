<script>
  // RAYE · Kapitel 1: Treppe ins Licht (2.5D: CSS-3D-Perspektive, Blick die Treppe hoch zur Tuer), gepinnte Scroll-Reise (GSAP ScrollTrigger, scrub).
  // 1) Vier Stufen = vier Zeitraeume meines Hoerens (Minuten pro Monat). Pro Stufe: welche Alben/EPs ich gehoert habe, ein Song dazu, es wird heller.
  // 2) Die Tuer oeffnet sich (warmes Gold, kein Weiss), der Titel erscheint.
  // 3) Das Album und seine Wirkung auf meine Minuten seit der Veroeffentlichung, Monat fuer Monat, mit Hover/Klick und Songs.
  // Unten laeuft eine Zeit-Legende mit (alle 66 Monate als Verlauf, Zeitraum markiert, anklickbar = springt dorthin).
  import { onMount, onDestroy } from 'svelte';
  import { fly, fade } from 'svelte/transition';
  import { gsap } from 'gsap';
  import { ScrollTrigger } from 'gsap/ScrollTrigger';
  import { raye, fmt, monthLabel } from '../../shared/data.js';
  import previews from '../../../data/worlds/previews_all.json';
  import { playSample, stop as stopSound, setSound, subscribe as onSrc, subscribeEnabled } from '../../hardware/soundFx.js';
  let { months, rows, albums, minis = [] } = $props();
  gsap.registerPlugin(ScrollTrigger);

  // ---------- Daten ---------------------------------------------------------------------------------------------------
  const ALL = raye.monthly.map((x) => x.month), LMAX = Math.max(...raye.monthly.map((x) => x.minutes));
  const cov = (k) => albums.find((a) => a.k === k)?.cover ?? minis.find((a) => a.k === k)?.cover ?? null;
  const FOUND = raye.monthly.find((x) => x.minutes >= 100)?.month ?? '2024-06';
  const RELEASE = albums.find((a) => a.k === 'hope')?.release.slice(0, 7) ?? '2026-03';
  const ALBM = Object.fromEntries(raye.albums.map((a) => [a.key, a.monthly]));
  const minOf = (mo, ms) => ms.reduce((s, m) => s + (mo?.[m] ?? 0), 0);
  const prevMonth = (ym) => { const [y, m] = ym.split('-').map(Number); const d = new Date(y, m - 2, 1); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}`; };
  const EVENTS = [{ m: FOUND, t: 'The month I found her' }, { m: raye.moments[0].date.slice(0, 7), t: raye.moments[0].label }, { m: raye.concert.month, t: raye.concert.label }];
  // Alben/EPs mit Erscheinungs- und Erst-Hoer-Datum: zeigt, dass vieles schon draussen war, bevor ich es gehoert habe
  const REL = [...raye.albums.filter((a) => a.key === 'blues' || a.key === 'symphony'), ...raye.releases].map((r) => ({ k: r.key, name: r.name, release: r.release, first: r.firstListen, mo: r.monthly }));
  const mon = (iso) => monthLabel(iso.slice(0, 7));
  function period(tag, a, b, short, song, early = false) {
    const ms = ALL.filter((m) => m >= a && m <= b), sum = ms.reduce((s, m) => s + (raye.monthly.find((x) => x.month === m)?.minutes ?? 0), 0);
    const items = []; let eps = 0;
    for (const r of REL) {
      const v = minOf(r.mo, ms); if (r.k !== 'blues' && r.k !== 'symphony') eps += v;
      const out = r.release.slice(0, 7) <= b, fi = r.first && r.first.slice(0, 7) >= a && r.first.slice(0, 7) <= b, unplayed = out && (!r.first || r.first.slice(0, 7) > b);
      if (v >= 3) items.push({ k: r.k, name: r.name, v, sub: `out ${mon(r.release)}` + (fi ? ` · first played ${mon(r.first)}` : '') });
      else if (early && unplayed && ['blues', 'symphony', 'esl'].includes(r.k)) items.push({ k: r.k, name: r.name, v: 0, sub: `out ${mon(r.release)} · not played yet` });
    }
    const rest = minOf(ALBM.other, ms) - eps; if (rest >= 3) items.push({ k: 'other', name: 'Singles & features', v: rest, sub: null });
    items.sort((x, y) => y.v - x.v);
    return { tag, short, from: ALL.indexOf(ms[0]), to: ALL.indexOf(ms[ms.length - 1]), range: `${monthLabel(ms[0])} – ${monthLabel(ms[ms.length - 1])}`, sum, n: ms.length, avg: sum / ms.length, items: items.slice(0, 3), ev: EVENTS.filter((e) => ms.includes(e.m)).map((e) => e.t).slice(0, 2), song };
  }
  const PER = [
    period('Before I found her', ALL[0], prevMonth(FOUND), 'Before', null, true),
    period('I found her', FOUND, '2024-12', 'Found her', 'Oscar Winning Tears.'),
    period('A whole year of her', '2025-01', '2025-12', 'Full year', 'Escapism.'),
    period('Before the album that changed everything', '2026-01', prevMonth(RELEASE), 'Before it', 'Shhh')
  ];
  const NS = PER.length, AMAX = Math.max(...PER.map((x) => x.avg));
  const R0 = months.indexOf(RELEASE), RI = ALL.indexOf(RELEASE);
  const SINCE = months.slice(R0).map((m, i) => { const r = rows[R0 + i]; const hope = r.hope || 0, rest = (r.blues || 0) + (r.symphony || 0) + (r.other || 0); return { m, hope, rest, tot: hope + rest, per: Math.round((r.s || 0) * 100), blues: r.blues || 0, symphony: r.symphony || 0, other: r.other || 0 }; });
  const SMAX = Math.max(...SINCE.map((x) => x.tot)), PK = SINCE.reduce((b, x, i, a) => (x.per > a[b].per ? i : b), 0);
  // Treppe = vier Zeitraeume (je 3 Stufen), Scrollen wechselt den Zeitraum; einzelne Monate erkundet man in der Legende unten (Hover/Klick).
  const SM = ALL.slice(0, RI);
  const pForEra = (i) => T0 + ((i + .5) / NS) * (T1 - T0);
  const AVG25 = PER[2].avg;
  const key = (t) => t.toLowerCase().replace(/\(.*\)/, '').replace(/[^a-z0-9 ]/g, '').replace(/\s+/g, ' ').trim() + '|raye';
  const pv = (t) => { const e = previews[key(t)]; return e && !/sped|slowed|live|remix|version|acoustic|orchestral/i.test(e.title) ? e.url : null; }; // nur die Originalversion, nie Sped Up/Live
  // Songs je Phase (30-s-Vorschauen, nur Originalversionen; Titel ohne Vorschau fallen automatisch raus). Redaktionelle Auswahl, siehe Log.
  const LISTS = [["Natalie Don't"], ['Escapism.', 'Oscar Winning Tears.', 'The Thrill Is Gone'], ['WHERE IS MY HUSBAND!', 'Hard Out Here', 'Call On Me', 'Skin And Bones'], ['Shhh', 'Regardless'], ['I Will Overcome.', 'Winter Woman.', 'Joy.', 'Click Clack Symphony.', 'The WhatsApp Shakespeare.']].map((l) => l.filter((t) => pv(t)));
  const T0 = .09, T1 = .6, DOOR = [.6, .68], M0 = .8, M1 = .94;

  const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const sm = (x) => x * x * (3 - 2 * x);
  const seg = (p, a, b) => clamp((p - a) / (b - a));
  const bump = (p, a, b, f = .02) => sm(seg(p, a, a + f)) * (1 - sm(seg(p, b - f, b)));
  // Geometrie der Treppe in vh: D Tiefe einer Stufe, HS Stufenhoehe, NST Anzahl, Z0 Abstand der ersten Stufe, Y0 Hoehe der ersten Trittflaeche unter Augenhoehe, HD Tuerhoehe
  const D = 11, HS = 5.5, NST = 12, Z0 = 22, Y0 = 24, HD = 30;
  const yS = (i) => Y0 - i * HS, zS = (i) => -(Z0 + i * D);
  let p = $state(0), wrap = $state(null), sel = $state(null), songIdx = $state(0), on = $state(false), nowSrc = $state(null);
  let tween = null, offE = null, offS = null;
  const lit = $derived(sm(seg(p, 0, T1)));
  const c = $derived(NST * seg(p, T0, T1) + .7 * sm(seg(p, T1, DOOR[1])));
  const zoom = $derived(1 + 3.2 * sm(seg(p, .58, .73)));
  const glow = $derived(.5 * bump(p, .62, .78, .07));
  const titleO = $derived(bump(p, .67, .79, .035));
  const hv = $derived(sm(seg(p, .72, .8)));
  const doorOpen = $derived(sm(seg(p, DOOR[0], DOOR[1])));
  const ang = $derived(5 + 9 * lit + 82 * doorOpen);
  const intro = $derived(1 - seg(p, .055, .085));
  const topFade = $derived(1 - seg(p, 0, .05));
  const botFade = $derived(seg(p, .96, 1));
  const si = $derived(clamp(Math.floor(seg(p, T0 - .005, T1) * NS), 0, NS - 1));
  const panO = $derived(seg(p, .075, .1) * (1 - seg(p, .6, .64)));
  const worldO = $derived(sm(seg(p, .8, .84)));
  const stepOn = (i) => c >= i - .6;
  const mAmt = (i) => sm(seg(p, M0 + (i / SINCE.length) * (M1 - M0), M0 + ((i + .8) / SINCE.length) * (M1 - M0)));
  const shown = $derived(SINCE.map((_, i) => mAmt(i)));
  const cumHope = $derived(SINCE.reduce((s, x, i) => s + x.hope * shown[i], 0));
  const lastIdx = $derived(Math.max(0, shown.findLastIndex((v) => v > .05)));
  const cur = $derived(sel ?? lastIdx);
  const am = $derived(sel !== null && shown[sel] > .05 ? SINCE[sel] : null);
  const cumTot = $derived(SINCE.reduce((t, x, i) => t + x.tot * shown[i], 0));
  // Zeitraum, der in der Legende markiert ist
  const band = $derived(p < .8 ? [PER[si].from, PER[si].to] : [RI, RI + lastIdx]);
  const ph = $derived(!active || p < .01 || (p > .6 && p < .8) || p > .985 ? -1 : p >= .8 ? NS : si);
  const list = $derived(ph < 0 ? [] : LISTS[ph]);
  const legO = $derived(1 - seg(p, .985, 1));

  // ---------- Musik: je Stufe ein Song (30-s-Vorschau, nur wenn Sound an), (Albumteil bleibt still) -------------
  $effect(() => { ph; songIdx = 0; });
  let curKey = null, active = $state(false);
  $effect(() => {
    if (!on || !list.length) { if (curKey !== null) { stopSound(); curKey = null; } return; }
    const t = list[songIdx % list.length], k = ph + ':' + (songIdx % list.length);
    if (k !== curKey) { curKey = k; playSample(t, pv(t), 0, 12, true, null, list.length === 1); }
    const id = setTimeout(() => { songIdx = (songIdx + 1) % list.length; }, 12500);
    return () => clearTimeout(id);
  });
  function jump(pp) {
    const top = wrap.getBoundingClientRect().top + scrollY, len = wrap.offsetHeight - innerHeight;
    window.scrollTo({ top: top + pp * len, behavior: 'smooth' });
  }
  onMount(() => {
    offE = subscribeEnabled((v) => (on = !!v)); offS = onSrc((s) => (nowSrc = s));
    tween = gsap.to({ v: 0 }, { v: 1, ease: 'none', scrollTrigger: { trigger: wrap, start: 'top top', end: 'bottom bottom', scrub: 1, onToggle: (self) => { active = self.isActive; }, onLeave: () => { stopSound(); curKey = null; }, onLeaveBack: () => { stopSound(); curKey = null; } }, onUpdate() { p = this.targets()[0].v; } });
  });
  onDestroy(() => { tween?.scrollTrigger?.kill(); tween?.kill(); offE?.(); offS?.(); stopSound(); });
</script>

<div class="jr" bind:this={wrap}>
  <div class="stage" style="--lit:{lit}">
    <div class="dark" style="opacity:{1 - hv};--mt:{topFade}">
      <div class="glow" aria-hidden="true"></div>
      <div class="room" style="transform:scale({zoom})" role="img" aria-label="A staircase leads up to a door. With every step you climb, more light comes through the gap.">
        <div class="cam" style="transform:translate3d(0,{c * HS}vh,{c * D}vh)">
          {#each Array(NST + 1) as _, i}
            <div class="st" class:on={stepOn(i)} style="--f:{i / NST};transform:translate3d(0,{yS(i)}vh,{zS(i)}vh)"><i class="tr" style="height:{i === NST ? 16 : D}vh"></i></div>
          {/each}
          <div class="door" style="transform:translate3d(0,{yS(NST) - HD}vh,{zS(NST) - 12}vh)">
            <i class="beyond" style="opacity:{.18 + .82 * lit}"></i>
            <i class="frm"></i>
            <i class="lf" style="transform:rotateY({ang}deg)"><b></b></i><i class="rt" style="transform:rotateY({-ang}deg)"><b></b></i>
          </div>
        </div>
      </div>
      <div class="shaft" style="opacity:{lit}" aria-hidden="true"></div>

      <!-- Info zur aktuellen Stufe: 2D-Ebene, nicht in der Treppe -->
      <div class="pan {si % 2 ? 'r' : 'l'}" style="opacity:{panO}">
        {#key si}
          <div class="pc" in:fly={{ x: si % 2 ? 28 : -28, duration: 520 }} out:fade={{ duration: 180 }}>
            <p class="tg">{PER[si].tag}</p>
            <p class="du">{PER[si].range} · {PER[si].n} months</p>
            <p class="bg">{fmt(PER[si].avg)}<small> min per month, on average</small></p>
            <i class="bar"><b style="width:{Math.max(1.5, (PER[si].avg / AMAX) * 100)}%"></b></i>
            <ul class="ent">
              {#each PER[si].items as it}
                <li class:np={it.v === 0}><span class="cv">{#if cov(it.k)}<img src={cov(it.k)} alt="" />{:else}<i class="dot"></i>{/if}</span><span class="tx"><b>{it.name}</b><em>{it.v ? fmt(it.v) + ' min in total' : 'not played'}</em>{#if it.sub}<small>{it.sub}</small>{/if}</span></li>
              {/each}
            </ul>
            {#each PER[si].ev as e}<p class="ev">{e}</p>{/each}
          </div>
        {/key}
      </div>
    </div>

    <div class="heav" style="opacity:{hv};--mb:{botFade}">
      <div class="aura" aria-hidden="true"></div>
      <div class="wd" style="opacity:{worldO}">
        <div class="al">
          <img class="hc" src={albums.find((a) => a.k === 'hope')?.cover} alt="Cover of THIS MUSIC MAY CONTAIN HOPE" />
          <div class="stat">
            <span class="chip">{am ? monthLabel(am.m) : `Since ${monthLabel(RELEASE)}`}</span>
            <p class="nn">{fmt(am ? am.hope : cumHope)}<small> min</small></p>
            <p class="lb">of this album</p>
          </div>
          <div class="stat">
            <span class="chip alt">Share of all her music</span>
            <p class="cmp"><b>{fmt(am ? am.hope : cumHope)}</b> of {fmt(am ? am.tot : cumTot)} min</p>
            <i class="bar2"><b style="width:{((am ? am.hope : cumHope) / Math.max(1, am ? am.tot : cumTot)) * 100}%"></b></i>
          </div>
        </div>
        <div class="ch" role="group" aria-label="Minutes of RAYE I played per month since the album came out">
          <p class="cq">My RAYE minutes per month<span class="pill" class:gone={sel !== null}>Hover a bar</span></p>
          <div class="plot">
            <i class="avg" style="bottom:{(AVG25 / SMAX) * 86}%"><span>2025 average</span></i>
            {#each SINCE as x, i}
              <button class="col" class:sel={sel === i} disabled={shown[i] < .05} onmouseenter={() => (sel = i)} onmouseleave={() => (sel = null)} onfocus={() => (sel = i)} onblur={() => (sel = null)} onclick={() => (sel = sel === i ? null : i)} aria-label="{monthLabel(x.m)}: {fmt(x.tot)} minutes">
                <span class="stk" style="height:{(x.tot / SMAX) * 86 * shown[i]}%"><i class="r" style="flex:{x.rest}"></i><i class="g" style="flex:{x.hope}"></i></span>
                <span class="mn">{monthLabel(x.m, true)}</span>
              </button>
            {/each}
          </div>
          <p class="lg" aria-hidden="true"><span><i class="g"></i>this album</span><span><i class="r"></i>her other music</span></p>
        </div>
      </div>
    </div>

    {#if list.length}
      <div class="snd" style="opacity:{panO + hv > 0 ? 1 : 0}">
        <button class="sm" onclick={() => (on ? setSound(false) : setSound(true))} aria-pressed={on}><span class="eq" class:live={on && nowSrc}><i></i><i></i><i></i></span>{#if on}<span>{list[songIdx % list.length].replace(/\.$/, '')}</span>{:else}<span>Sound on for songs from this time</span>{/if}</button>
        {#if on && list.length > 1}<button class="nx" onclick={() => (songIdx = (songIdx + 1) % list.length)} aria-label="Next song">›</button>{/if}
      </div>
    {/if}

    <div class="warm" style="opacity:{glow}"></div>
    <div class="tscrim" style="opacity:{titleO}"></div>
    <div class="ttl" style="opacity:{titleO};transform:scale({.94 + .06 * titleO})" aria-hidden={titleO < .1}>
      <p class="d">27 March 2026</p><h4>THIS MUSIC MAY CONTAIN HOPE</h4>
    </div>

    <!-- Zeit-Legende: laeuft die ganze Reise mit, Verlauf aller Monate, aktueller Zeitraum markiert, Klick springt dorthin -->
    <nav class="leg" style="opacity:{legO}" aria-label="Timeline of my RAYE listening">
      <div class="spark" role="img" aria-label="Minutes of RAYE per month, June 2021 to November 2026">
        <i class="band" style="left:{(band[0] / ALL.length) * 100}%;width:max(8px, {((band[1] - band[0] + 1) / ALL.length) * 100}%)"></i>
        {#each raye.monthly as x, i}<i class="sb" class:in={i >= band[0] && i <= band[1]} style="height:{Math.max(3, (x.minutes / LMAX) * 100)}%"></i>{/each}
      </div>
      <div class="yrs" aria-hidden="true">{#each ['2021', '2022', '2023', '2024', '2025', '2026'] as y, k}<span style="left:{(ALL.indexOf(ALL.find((m) => m.startsWith(y))) / ALL.length) * 100}%">{y}</span>{/each}</div>
      <div class="jmp">
        {#each PER as q, i}<button class:on={p < .8 && si === i} onclick={() => jump(pForEra(i))}>{q.short}</button>{/each}
        <button class:on={p >= .8} onclick={() => jump(.97)}>Album</button>
      </div>
    </nav>
    <div class="intro" style="opacity:{intro};pointer-events:{intro > .5 ? 'auto' : 'none'}" aria-hidden={intro < .1} inert={intro < .1}>
      <p class="it">How to explore this chapter</p>
      <ul>
        <li><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v14m0 0l-5-5m5 5l5-5" /></svg></span><b>Scroll to climb</b><small>One flight of stairs = one period.</small></li>
        <li><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 19V11m5 8V6m5 13v-9m5 9V13" /></svg></span><b>Follow the timeline</b><small>It shows where you are.</small></li>
        <li><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18V6l10-2v12M9 18a2.5 2.5 0 11-5 0 2.5 2.5 0 015 0zm10-2a2.5 2.5 0 11-5 0 2.5 2.5 0 015 0z" /></svg></span><b>Sound on</b><small>My picks of her singles, not measured.</small></li>
      </ul>
      <button class="go" onclick={() => { setSound(true); jump(pForEra(0)); }}>Sound on and climb</button>
    </div>
    <p class="hint" style="opacity:{intro}">Scroll to climb</p>
</div>
</div>

<style>
  :global(.tw-sec:has(.jr)) { overflow: clip !important; }
  .jr { position: relative; height: 900svh; margin: 0 calc(50% - 50vw); width: 100vw; }
  .stage { position: sticky; top: 0; height: 100svh; overflow: hidden; }
  .dark, .heav { position: absolute; inset: 0; }
  .dark { -webkit-mask-image: linear-gradient(transparent, #000 calc(var(--mt) * 30svh)); mask-image: linear-gradient(transparent, #000 calc(var(--mt) * 30svh)); }
  .glow { position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 36%, rgba(255, 194, 92, calc(.04 + .4 * var(--lit))), transparent 55%), linear-gradient(#12050c, color-mix(in oklab, #3a0e1c calc(100% * var(--lit)), #12050c)); }
  .shaft { position: absolute; inset: 0; pointer-events: none; mix-blend-mode: screen; background: radial-gradient(ellipse 16% 40% at 50% 36%, rgba(255, 226, 168, .4), transparent 70%), radial-gradient(ellipse 60% 60% at 50% 30%, rgba(255, 194, 92, .16), transparent 70%); }
  .room { position: absolute; inset: 0; perspective: 85svh; perspective-origin: 50% 46%; transform-origin: 50% 54%; will-change: transform; }
  .cam { position: absolute; inset: 0; transform-style: preserve-3d; will-change: transform; }
  .cam > * { position: absolute; left: 50%; top: 50%; }
    .st { margin-left: -36svh; width: 72svh; height: 50svh; transform-style: preserve-3d; background: color-mix(in oklab, #E9A860 calc(var(--lit) * var(--f) * 38%), #1a0b11); }
  .st .tr { position: absolute; left: 0; top: 0; width: 100%; display: block; transform-origin: 50% 0; transform: rotateX(-90deg); background: color-mix(in oklab, #F6D08A calc(var(--lit) * var(--f) * 75%), #2c141c); box-shadow: inset 0 .5svh 0 rgba(255, 194, 92, .12); transition: box-shadow .6s; }
  .st.on .tr { box-shadow: inset 0 .6svh 0 #FFC25C, 0 -2svh 4svh -1svh rgba(255, 194, 92, .45); }
  .door { margin-left: -7.5svh; width: 15svh; height: 30svh; transform-style: preserve-3d; }
  .door i { position: absolute; display: block; }
  .beyond { inset: 0; transform: translateZ(-.6svh); background: radial-gradient(ellipse at center, #FFD58A, #E9A44A 70%, #B8642E); box-shadow: 0 0 6svh 1svh rgba(255, 190, 100, .5); }
  .frm { inset: -1.1svh; border: 1.1svh solid #E9B96A; border-radius: .6svh .6svh 0 0; box-shadow: 0 0 3svh rgba(255, 194, 92, .45); }
  .lf, .rt { top: 0; width: 50%; height: 100%; background: linear-gradient(90deg, #3a0e1c, #5c1a2c); box-shadow: inset 0 0 0 .35svh #E9B96A; backface-visibility: visible; }
  .lf { left: 0; transform-origin: 0 50%; } .rt { right: 0; transform-origin: 100% 50%; }
  .lf b, .rt b { position: absolute; top: 52%; width: 1.4svh; height: 1.4svh; border-radius: 50%; background: #FFC25C; } .lf b { right: 1.2svh; } .rt b { left: 1.2svh; }


  /* Info zur Stufe */
  .pan { position: absolute; top: 6svh; width: min(25vw, 50svh); height: 40svh; pointer-events: none; } .pan.l { left: clamp(1.5rem, 5vw, 6rem); } .pan.r { right: clamp(1.5rem, 5vw, 6rem); }
  .pc { position: absolute; inset: 0 auto auto 0; width: 100%; display: grid; gap: 1.5svh; align-content: start; padding: 0; box-sizing: border-box; isolation: isolate; color: #FFF0DC; text-shadow: 0 0 1.4svh rgba(8, 3, 6, .9), 0 0 .4svh rgba(8, 3, 6, .8); }
  .pc::before { content: ''; position: absolute; inset: -5svh -6svh; z-index: -1; background: radial-gradient(closest-side, rgba(10, 4, 8, .8) 55%, rgba(10, 4, 8, 0)); }
  .pc p { margin: 0; } .tg { font: 700 1.8svh var(--font-body, 'DM Sans', sans-serif); letter-spacing: .18em; text-transform: uppercase; color: #FFC25C; }
  .bg { font: 700 clamp(2.4rem, 6.2svh, 4.2rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; font-variant-numeric: tabular-nums; } .bg small { font: 600 .75em var(--font-body, 'DM Sans', sans-serif); opacity: .7; letter-spacing: 0; }
  .bar { display: block; height: 1.2svh; border-radius: 1svh; background: rgba(255, 240, 220, .14); overflow: hidden; } .bar b { display: block; height: 100%; border-radius: 1svh; background: linear-gradient(90deg, #D9902E, #FFC25C); box-shadow: 0 0 2svh rgba(255, 194, 92, .6); }
  .hero { display: flex !important; gap: 1.4svh; align-items: center; margin-top: .6svh !important; } .hero img, .hero .dot { flex: none; width: 8svh; height: 8svh; border-radius: 4px; object-fit: cover; box-shadow: 0 0 0 2px rgba(255, 194, 92, .6); } .hero .dot { background: #FFC25C; box-shadow: none; border-radius: 50%; transform: scale(.4); }
  .hero span { display: grid; gap: .2svh; font: 700 2svh/1.2 var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; } .hero small { font: 700 1.4svh var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #FFC25C; } .hero em { font-style: normal; font-weight: 500; color: #EBD7C2; }
  .ev { font: 600 1.7svh var(--font-body, 'DM Sans', sans-serif); color: #FFD9A0; } .ev::before { content: '● '; color: #FFC25C; font-size: .8em; }
  .eq { display: inline-flex; align-items: end; gap: 2px; height: 1.8svh; } .eq i { width: 3px; height: 35%; background: #FFC25C; border-radius: 2px; } .eq.live i { animation: eq 0.9s ease-in-out infinite; } .eq.live i:nth-child(2) { animation-delay: .25s; } .eq.live i:nth-child(3) { animation-delay: .5s; }
  @keyframes eq { 50% { height: 100%; } }
  .snd { all: unset; box-sizing: border-box; cursor: pointer; position: absolute; left: clamp(1.5rem, 4vw, 5rem); bottom: 25svh; display: flex; align-items: center; gap: 1.2svh; padding: 1.3svh 2.2svh; border-radius: 999px; background: rgba(12, 6, 10, .8); border: .2svh solid rgba(255, 194, 92, .5); color: #FFF0DC; font: 600 2svh var(--font-body, 'DM Sans', sans-serif); } .snd:hover { border-color: #FFC25C; } .snd:focus-visible { outline: 3px solid #FFC25C; outline-offset: 3px; }
  .eq { display: inline-flex; align-items: end; gap: 2px; height: 1.8svh; } .eq i { width: 3px; height: 35%; background: #FFC25C; border-radius: 2px; } .eq.live i { animation: eq 0.9s ease-in-out infinite; } .eq.live i:nth-child(2) { animation-delay: .25s; } .eq.live i:nth-child(3) { animation-delay: .5s; }
  @keyframes eq { 50% { height: 100%; } }
  /* Welt des Albums: ruhig, in den Farben der Seite (Burgund und Gold) */
  .heav { background: radial-gradient(ellipse at 30% 40%, #4a1424, #2a0a15 55%, #12050c); overflow: hidden; -webkit-mask-image: linear-gradient(#000 calc(100% - var(--mb) * 24svh), transparent); mask-image: linear-gradient(#000 calc(100% - var(--mb) * 24svh), transparent); }
  .aura { position: absolute; left: 20%; top: 40%; width: min(90svh, 60vw); aspect-ratio: 1; translate: -50% -50%; background: radial-gradient(circle, rgba(255, 194, 92, .2), transparent 62%); }
  .wd { position: absolute; inset: 0; display: grid; grid-template-columns: minmax(0, .8fr) minmax(0, 1.5fr); gap: clamp(1.5rem, 4vw, 5rem); align-items: start; padding: 9svh clamp(1.5rem, 5vw, 6rem) 22svh; }
  .al { display: grid; justify-items: start; gap: .9svh; }
  .hc { width: min(24svh, 18vw); aspect-ratio: 1; object-fit: cover; border-radius: 4px; box-shadow: 0 0 0 3px #FFC25C, 0 0 50px 4px rgba(255, 194, 92, .3), 0 24px 40px -20px #000; margin-bottom: .6svh; }
  .al p { margin: 0; } .kk { font: 700 clamp(.8rem, .95vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; color: #FFC25C; white-space: nowrap; }
  .nn { font: 700 clamp(2.6rem, 5vw, 6rem)/1 var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; color: #FFF0DC; font-variant-numeric: tabular-nums; } .nn small { font: 600 .75em var(--font-body, 'DM Sans', sans-serif); opacity: .65; letter-spacing: 0; }
  .ss { font: 500 clamp(.95rem, 1.15vw, 1.3rem)/1.35 var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; }
  .tl2 { list-style: none; margin: 1.4svh 0 0; padding: 0; display: grid; gap: .8svh; width: 100%; }
  .tl2 button { all: unset; box-sizing: border-box; width: 100%; cursor: pointer; display: flex; gap: 1rem; align-items: center; padding: 1svh 1.4svh; border-radius: 1.4svh; background: rgba(255, 240, 220, .06); border: 1px solid rgba(255, 240, 220, .14); color: #FFF0DC; font: 600 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); transition: border-color .2s, background .2s; }
  .tl2 button:hover, .tl2 button.pl { border-color: #FFC25C; background: rgba(255, 194, 92, .12); } .tl2 button:focus-visible { outline: 3px solid #FFC25C; outline-offset: 2px; } .tl2 b { color: #FFC25C; font-variant-numeric: tabular-nums; } .tl2 b small { opacity: .7; }
  .ch { display: grid; gap: 1.2svh; min-width: 0; } .cq { margin: 0; font: 700 clamp(.8rem, .95vw, 1.1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #FFC25C; }
  .dt { margin: 0; min-height: 3.4svh; font: 500 clamp(.9rem, 1.1vw, 1.3rem)/1.4 var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; } .dt b { color: #FFF0DC; font-weight: 700; }
  .plot { position: relative; height: min(50svh, 34vw); display: flex; align-items: flex-end; gap: clamp(.4rem, 1vw, 1.2rem); border-bottom: 1px solid rgba(255, 240, 220, .35); }
  .col { all: unset; box-sizing: border-box; cursor: pointer; position: relative; flex: 1; height: 100%; display: flex; flex-direction: column; justify-content: flex-end; align-items: center; transition: opacity .25s, filter .25s; } .col:disabled { cursor: default; }
  .plot:has(.col.sel) .col:not(.sel) { opacity: .45; } .col.sel .stk { box-shadow: 0 0 0 2px #FFF0DC, 0 0 24px rgba(255, 194, 92, .5); } .col:focus-visible { outline: 3px solid #FFC25C; outline-offset: 4px; border-radius: 6px; }
  .stk { display: flex; flex-direction: column; width: 100%; border-radius: 4px 4px 0 0; overflow: hidden; } .stk i { display: block; min-height: 0; } .stk .r { background: rgba(242, 92, 110, .5); } .stk .g { background: #FFC25C; } .gd { color: #FFC25C; }
  .tv { position: absolute; font: 700 clamp(.8rem, 1vw, 1.2rem) var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; font-variant-numeric: tabular-nums; }
  .mn { position: absolute; top: calc(100% + .6rem); font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .1em; text-transform: uppercase; color: #EBD7C2; }
  .pc2 { position: absolute; top: calc(100% + 1.9rem); font: 600 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); color: #FFC25C; }
  .avg { position: absolute; left: 0; right: 0; height: 0; border-top: 2px dashed rgba(255, 240, 220, .65); z-index: 2; pointer-events: none; } .avg span { position: absolute; right: 0; top: -2.1em; font: 600 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; background: rgba(18, 5, 12, .85); padding: .1rem .5rem; border-radius: 4px; }
  .warm { position: absolute; inset: 0; pointer-events: none; background: radial-gradient(ellipse at 50% 45%, rgba(255, 190, 110, .6), rgba(242, 92, 110, .25) 50%, rgba(18, 5, 12, 0) 80%); mix-blend-mode: screen; }
  .tscrim { position: absolute; inset: 0; pointer-events: none; background: radial-gradient(ellipse 70% 38% at 50% 50%, rgba(18, 5, 12, .92), rgba(18, 5, 12, .6) 60%, transparent 100%); }
  .ttl { position: absolute; inset: 0; display: grid; place-content: center; text-align: center; gap: .8rem; pointer-events: none; padding: 0 6vw; }
  .ttl h4 { margin: 0; text-wrap: balance; font: 800 clamp(2.4rem, 6.2vw, 7.6rem)/1.02 var(--font-family, 'Syne', sans-serif); letter-spacing: -.03em; color: #FFF6E6; text-shadow: 0 2px 30px rgba(18, 5, 12, .9), 0 0 4px rgba(18, 5, 12, .6); }
  .ttl .d { margin: 0; font: 700 clamp(.85rem, 1.1vw, 1.3rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; text-transform: uppercase; color: #FFD9A0; }
  /* Zeit-Legende */
  .leg { position: absolute; left: 50%; bottom: 2.6svh; translate: -50% 0; width: min(56vw, 70svh * 1.9); display: grid; gap: .6svh; z-index: 8; }
  .spark { position: relative; height: 7svh; display: flex; align-items: flex-end; gap: 1px; } .sb { flex: 1; background: rgba(255, 240, 220, .28); border-radius: 1px 1px 0 0; transition: background .4s; } .sb.in { background: #FFC25C; }
  .band { position: absolute; top: -.6svh; bottom: -.4svh; background: rgba(255, 194, 92, .14); border: 1px solid rgba(255, 194, 92, .55); border-radius: 4px; transition: left .6s cubic-bezier(.3, .8, .2, 1), width .6s cubic-bezier(.3, .8, .2, 1); pointer-events: none; }
  .yrs { position: relative; height: 2svh; } .yrs span { position: absolute; font: 600 1.5svh var(--font-body, 'DM Sans', sans-serif); letter-spacing: .08em; color: #C9AF9B; }
  .jmp { display: flex; gap: .8svh; justify-content: space-between; } .jmp button { all: unset; cursor: pointer; flex: 1; text-align: center; padding: .8svh 1svh; border-radius: 999px; border: 1px solid rgba(255, 240, 220, .22); font: 600 1.7svh var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; white-space: nowrap; transition: border-color .2s, background .2s, color .2s; }
  .jmp button:hover { border-color: #FFC25C; } .jmp button.on { background: rgba(255, 194, 92, .18); border-color: #FFC25C; color: #FFF0DC; } .jmp button:focus-visible { outline: 3px solid #FFC25C; outline-offset: 2px; }
  .hint { position: absolute; bottom: 14svh; left: 0; right: 0; text-align: center; margin: 0; font: 700 clamp(.75rem, .9vw, 1.05rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .3em; text-transform: uppercase; color: #FFE2B0; pointer-events: none; animation: bob 2s ease-in-out infinite; z-index: 7; }
  @keyframes bob { 50% { transform: translateY(6px); } }
  @media (prefers-reduced-motion: reduce) { .hint, .eq.live i { animation: none; } }
  .lg { margin: 2.6rem 0 0; display: flex; flex-wrap: wrap; gap: .5rem 1.8rem; font: 500 clamp(.85rem, 1vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; } .lg span { display: inline-flex; align-items: center; gap: .6rem; } .lg i { width: 1.1rem; height: 1.1rem; border-radius: 3px; display: inline-block; } .lg .g { background: #FFC25C; } .lg .r { background: rgba(242, 92, 110, .45); }
  .hero.none { font: 500 1.9svh var(--font-body, 'DM Sans', sans-serif); color: #C9AF9B; }
  .hl { font: 700 1.45svh var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #FFC25C; margin-top: .8svh !important; }
  .hl + .hero { margin-top: 0 !important; }
  .avg span { right: auto; left: calc(100% + .6rem); top: -1.15em; width: 4.4rem; padding: 0; background: none; line-height: 1.15; }
  .wd { padding-right: clamp(5.5rem, 7vw, 8rem); }
  .leg { padding: 1.2svh 1.6svh .9svh; border-radius: 2svh; background: rgba(12, 6, 10, .55); backdrop-filter: blur(6px); }
  /* Feinschliff 14:20 */
  
  .pan { height: 46svh; }
  .hh { font: 500 1.5svh var(--font-body, 'DM Sans', sans-serif); color: #C9AF9B; margin-top: .6svh !important; }
  .snd { all: unset; position: absolute; left: clamp(1.5rem, 4vw, 5rem); bottom: 25svh; display: flex; align-items: center; gap: .8svh; z-index: 9; }
  .snd .sm, .snd .nx { all: unset; box-sizing: border-box; cursor: pointer; display: flex; align-items: center; gap: 1.2svh; padding: 1.3svh 2.2svh; border-radius: 999px; background: rgba(14, 7, 11, .92); border: .2svh solid rgba(255, 194, 92, .6); color: #FFF0DC; font: 600 2svh var(--font-body, 'DM Sans', sans-serif); } .snd .nx { padding: 1.2svh 2svh; font-size: 2.6svh; line-height: 1; }
  .snd .sm:hover, .snd .nx:hover { border-color: #FFC25C; } .snd button:focus-visible { outline: 3px solid #FFC25C; outline-offset: 3px; }
  .spark { height: 9svh; } .sbw { all: unset; flex: 1; height: 100%; display: flex; align-items: flex-end; cursor: pointer; } .sbw .sb { width: 100%; } .sbw:hover .sb, .sbw:focus-visible .sb { background: #FFF0DC; } .sbw:focus-visible { outline: 2px solid #FFC25C; }
  .band { pointer-events: none; }
  .kk2 { font: 700 clamp(.8rem, .95vw, 1.15rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .16em; text-transform: uppercase; color: #FFC25C; }
  .ss { max-width: 30ch; }
  /* Album-Infos als Kennzahlen statt Fliesstext */
  .stat { display: grid; gap: .6svh; justify-items: start; margin-top: 1.4svh; }
  .chip { font: 700 clamp(0.75rem, .85vw, 1rem) var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #12050c; background: #FFC25C; padding: .45svh 1.3svh; border-radius: 999px; } .chip.alt { background: rgba(255, 240, 220, .14); color: #FFE2B0; }
  .stat .nn { margin: 0; } .lb { margin: 0; font: 600 clamp(.9rem, 1.05vw, 1.25rem) var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; } .lb b { color: #FFC25C; font-size: 1.25em; }
  .dots { margin: .4svh 0 0; display: grid; grid-template-columns: repeat(20, 1fr); gap: .5svh; width: min(100%, 36svh); } .dots i { aspect-ratio: 1; border-radius: 50%; background: rgba(255, 240, 220, .14); transition: background .3s; } .dots i.on { background: #FFC25C; box-shadow: 0 0 .8svh rgba(255, 194, 92, .6); }
  .pill { margin-left: 1.2rem; padding: .3svh 1.2svh; border-radius: 999px; border: 1px solid rgba(255, 240, 220, .35); font-size: .85em; letter-spacing: .08em; color: #EBD7C2; transition: opacity .3s; } .pill.gone { opacity: 0; }
  /* Einfuehrung vor dem Aufstieg */
  .intro { position: absolute; left: 50%; top: 9svh; translate: -50% 0; width: min(86vw, 120svh); display: grid; gap: 2.2svh; justify-items: center; padding: 3svh 3.4svh; box-sizing: border-box; border-radius: 3svh; background: rgba(14, 7, 11, .94); border: .2svh solid rgba(255, 194, 92, .7); box-shadow: 0 2svh 6svh rgba(0, 0, 0, .6); z-index: 9; }
  .it { margin: 0; font: 700 2svh var(--font-body, 'DM Sans', sans-serif); letter-spacing: .22em; text-transform: uppercase; color: #FFC25C; }
  .intro ul { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 3svh; }
  .intro li { display: grid; gap: 1svh; justify-items: start; align-content: start; } .intro li b { font: 700 2.6svh var(--font-family, 'Syne', sans-serif); color: #FFF0DC; letter-spacing: -.01em; } .intro li small { font: 500 2svh/1.4 var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; }
  .ic { width: 6svh; height: 6svh; border-radius: 50%; display: grid; place-items: center; background: rgba(255, 194, 92, .16); border: .2svh solid rgba(255, 194, 92, .6); } .ic svg { width: 3.2svh; height: 3.2svh; fill: none; stroke: #FFC25C; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
  .go { all: unset; cursor: pointer; box-sizing: border-box; padding: 1.5svh 3.2svh; border-radius: 999px; background: #FFC25C; color: #12050c; font: 700 2.1svh var(--font-body, 'DM Sans', sans-serif); } .go:hover { background: #FFD58A; } .go:focus-visible { outline: 3px solid #FFF0DC; outline-offset: 3px; }
  .du { font: 600 1.9svh var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; margin-top: -.4svh !important; }
  .ent { list-style: none; margin: 1svh 0 0; padding: 2.6svh 0 0; border-top: 1px solid rgba(255, 240, 220, .22); display: grid; gap: 2.6svh; }
  .ent li { display: grid; grid-template-columns: 5.6svh minmax(0, 1fr); gap: 2svh; align-items: center; } .ent .cv { width: 5.6svh; height: 5.6svh; border-radius: 4px; overflow: hidden; background: rgba(255, 240, 220, .08); display: grid; place-items: center; } .ent .cv img { width: 100%; height: 100%; object-fit: cover; } .ent .cv .dot { width: 38%; height: 38%; border-radius: 50%; background: #FFC25C; }
  .ent .tx { display: grid; gap: .5svh; } .ent .tx b { font: 700 1.85svh/1.2 var(--font-body, 'DM Sans', sans-serif); color: #FFF0DC; } .ent .tx em { font: 700 2.1svh var(--font-body, 'DM Sans', sans-serif); font-style: normal; color: #FFC25C; font-variant-numeric: tabular-nums; } .ent .tx small { font: 500 1.5svh var(--font-body, 'DM Sans', sans-serif); color: #C9AF9B; }
  .ent li.np { opacity: .75; } .ent li.np .cv img { filter: grayscale(1) brightness(.7); } .ent li.np em { color: #C9AF9B; }
  .pan { height: 62svh; top: 17svh; }
  .cmp { margin: 0; font: 600 clamp(.95rem, 1.2vw, 1.4rem) var(--font-body, 'DM Sans', sans-serif); color: #EBD7C2; } .cmp b { color: #FFC25C; font: 700 clamp(1.4rem, 2vw, 2.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: -.02em; }
  .bar2 { display: block; width: min(100%, 34svh); height: 1.6svh; border-radius: 1svh; background: rgba(242, 92, 110, .45); overflow: hidden; } .bar2 b { display: block; height: 100%; background: #FFC25C; border-radius: 1svh 0 0 1svh; transition: width .3s; }
  /* Songpille: unten, damit sie die Albenliste nie überdeckt; schmaler als die Legende in der Mitte */
  .snd { bottom: 3svh; max-width: 27vw; } .snd .sm { min-width: 0; max-width: 100%; } .snd .sm > span:last-child { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; min-width: 0; }
  .leg { width: min(44vw, 70svh * 1.9); }
</style>
