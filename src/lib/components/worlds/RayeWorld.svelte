<script>
  // SPECIAL CHAPTER · RAYE: The Artist Who Stayed (Szene 06). Atmosphärenwechsel: Burgund, Gold, Bühnenlicht.
  // Aufgebaut als: goldener Faden durch die Jahre · "A note from the timeline" (Daten vs. Erinnerung getrennt) · Solo / Features / First heard.
  import { onMount } from 'svelte';
  import WorldEntrance from './WorldEntrance.svelte';
  import ChapterMark from '../world01/ChapterMark.svelte';
  import { cinematicReveal } from '../../motion/cinematicReveal.js';
  import { raye, nameOf, fmt, pct, monthLabel, dateLabel } from './data.js';

  // PERSÖNLICH: hier den eigenen Erinnerungstext eintragen. Er wird bewusst als Erinnerung gekennzeichnet, nicht als Messwert.
  const MEMORY = { title: 'A concert in Berlin', when: 'January 2026', text: 'Add your own words here: what the evening was like.' };

  const M = raye.monthly, share = raye.monthlyShare;
  let zoom = $state(false);
  const start = $derived(zoom ? M.findIndex((m) => m.month === '2025-10') : 0);
  const view = $derived(M.slice(start));
  const W = 1000, H = 300, PX = 24;
  const maxV = $derived(Math.max(...view.map((m) => m.minutes)));
  const xi = (i) => PX + (i / Math.max(1, view.length - 1)) * (W - 2 * PX);
  const yv = (v) => H - 40 - (v / maxV) * (H - 90);
  const pathD = $derived(view.map((m, i) => `${i ? 'L' : 'M'}${xi(i).toFixed(1)} ${yv(m.minutes).toFixed(1)}`).join(' '));
  const smooth = $derived.by(() => { const p = view.map((m, i) => [xi(i), yv(m.minutes)]); let d = `M${p[0][0]} ${p[0][1]}`; for (let i = 1; i < p.length; i++) { const [x0, y0] = p[i - 1], [x1, y1] = p[i], cx = (x0 + x1) / 2; d += ` C${cx} ${y0} ${cx} ${y1} ${x1} ${y1}`; } return d; });
  const ci = $derived(view.findIndex((m) => m.month === raye.concert.month));
  const pi = $derived(view.findIndex((m) => m.month === raye.peak.month));
  let hov = $state(null);
  let drawn = $state(false), host;
  onMount(() => {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { drawn = true; return; }
    const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { drawn = true; io.disconnect(); } }, { threshold: 0.3 }); io.observe(host); return () => io.disconnect();
  });
  const yrs = raye.yearly;
  const maxY = Math.max(...yrs.map((y) => y.minutes));
  const around = ['2025-12', '2026-01', '2026-02'].map((k) => { const i = M.findIndex((m) => m.month === k); return { ...M[i], share: share[i] }; });
  const wk = raye.weeks, wmax = Math.max(...wk.map((w) => w.minutes));
  const inJan = (w) => { const d = new Date(w + 'T12:00:00'); const e = new Date(d.getTime() + 6 * 864e5); return (d.getFullYear() === 2026 && d.getMonth() === 0) || (e.getFullYear() === 2026 && e.getMonth() === 0 && e.getDate() >= 1 && d.getMonth() === 0); };
  let tab = $state('solo');
</script>

<section id="raye" aria-label="Special chapter · RAYE, the artist who stayed">
  <WorldEntrance
    eyebrow="SPECIAL CHAPTER · THE ARTIST WHO STAYED" numeral="RAYE" title="Some artists become" em="more than a statistic."
    lead="A story told through listening patterns and one personal concert memory."
    chips={[{ id: 'raye-thread', n: '01', label: 'The golden thread' }, { id: 'raye-note', n: '02', label: 'A note from the timeline' }, { id: 'raye-orbit', n: '03', label: 'Solo · features · first heard' }]}
    palette={{ a1: '#E9B96A', a2: '#C2203F', a3: '#8a1634', bg: '#12050c' }} hint="the light changes" />

  <div class="tw-sec" style="--a1:#E9B96A;--a2:#C2203F;--a3:#8a1634;--bg:#12050c">
    <div class="tw-glow"></div>
    <div class="curtain" aria-hidden="true"></div>
    <div class="tw-wrap">
      <div id="raye-thread" bind:this={host}>
        <div use:cinematicReveal><ChapterMark n={1} total={3} title="The golden thread" /></div>
        <h3 class="tw-h" use:cinematicReveal>A musical thread <em>through the years.</em></h3>
        <p class="tw-lead" use:cinematicReveal>First recorded {dateLabel(raye.firstObserved.date)}. Since then {fmt(yrs.reduce((s, y) => s + y.minutes, 0))} minutes — {fmt(yrs[yrs.length - 1].minutes)} of them in {yrs[yrs.length - 1].year}.</p>

        <div class="tw-card th" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-row"><button class="tw-btn" aria-pressed={!zoom} onclick={() => (zoom = false)}>All years</button><button class="tw-btn" aria-pressed={zoom} onclick={() => (zoom = true)}>Zoom in: since October 2025</button></div>
          <svg class="tw-svg" viewBox="0 0 {W} {H}" role="img" aria-label="Minutes of RAYE per month">
            <defs><filter id="glowg"><feGaussianBlur stdDeviation="5" result="b" /><feMerge><feMergeNode in="b" /><feMergeNode in="SourceGraphic" /></feMerge></filter></defs>
            {#each view as m, i}{#if m.month.endsWith('-01') || zoom}<text x={xi(i)} y={H - 10} class="yt" text-anchor="middle">{zoom ? monthLabel(m.month, true) : m.month.slice(0, 4)}</text>{/if}{/each}
            <line x1={PX} x2={W - PX} y1={H - 40} y2={H - 40} stroke="rgba(255,255,255,.2)" />
            {#if ci >= 0}<g class="cm"><line x1={xi(ci)} x2={xi(ci)} y1="14" y2={H - 40} stroke="#E9B96A" stroke-dasharray="4 5" /><text x={xi(ci) + 8} y="26" class="cml">MEMORY · {raye.concert.label}</text></g>{/if}
            <path d={smooth} fill="none" stroke="#E9B96A" stroke-width="3" filter="url(#glowg)" class="thread" class:drawn pathLength="1" />
            {#each view as m, i}<circle cx={xi(i)} cy={yv(m.minutes)} r={hov === i ? 6 : zoom ? 3.4 : 2} fill="#FFE9B8" role="presentation" onmouseenter={() => (hov = i)} onmouseleave={() => (hov = null)} />{/each}
            {#if pi >= 0}<g><circle cx={xi(pi)} cy={yv(view[pi].minutes)} r="9" fill="none" stroke="#C2203F" stroke-width="2" /><text x={xi(pi) - 12} y={yv(view[pi].minutes) - 14} text-anchor="end" class="pk">highest share · {raye.peak.sharePercent}%</text></g>{/if}
          </svg>
          <p class="tw-note rd">{#if hov !== null}<b>{monthLabel(view[hov].month)}</b> · {fmt(view[hov].minutes)} min · {view[hov].plays} plays · {pct(share[start + hov], 1)} of that month's music{:else}Hover a month. The dashed line is a personal memory, not a measurement.{/if}</p>
        </div>

        <div class="yrs" use:cinematicReveal>{#each yrs as y}<div><i style="--h:{Math.max(3, (y.minutes / maxY) * 100)}%"></i><b>{y.year}</b><span>{fmt(y.minutes)} min</span><em>{pct(y.share, 1)}</em></div>{/each}</div>
      </div>

      <div id="raye-note" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={2} total={3} title="A note from the timeline" /></div>
        <h3 class="tw-h" use:cinematicReveal>January 2026: <em>two kinds of evidence.</em></h3>
        <div class="tw-two nt" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-card">
            <p class="tw-over">01 · What the data knows</p>
            <p class="tw-lead sm">Recorded listening activity shows when RAYE appeared in my history and how that activity changed.</p>
            <div class="tri">{#each around as m}<div class:peak={m.month === '2026-01'}><b>{fmt(m.minutes)}</b><span>{monthLabel(m.month, true)} {m.month.slice(0, 4)}</span><em>{pct(m.share, 1)} share</em></div>{/each}</div>
            <svg class="tw-svg" viewBox="0 0 {wk.length * 14} 80" preserveAspectRatio="none" style="height:90px;margin-top:1rem" role="img" aria-label="Weekly minutes since October 2025">
              {#each wk as w, i}<rect x={i * 14 + 1} width="11" y={74 - (w.minutes / wmax) * 70} height={Math.max(1.5, (w.minutes / wmax) * 70)} rx="2" fill={inJan(w.week) ? '#E9B96A' : '#8a3a4c'} />{/each}
            </svg>
            <p class="tw-note">Weekly minutes since October 2025; January weeks in gold.</p>
          </div>
          <div class="tw-card mem">
            <p class="tw-over">02 · What I remember</p>
            <p class="tw-big">{MEMORY.title}</p><p class="tw-note">{MEMORY.when} · Berlin</p>
            <p class="memtxt">{MEMORY.text}</p>
            <p class="tw-flag">Personal memory · not recorded data</p>
          </div>
        </div>
        <p class="tw-note neq">RECORDED DATA ≠ PERSONAL MEMORY. The memory does not establish causation: these are two different kinds of evidence. {raye.concert.note}</p>
      </div>

      <div id="raye-orbit" class="tw-chapter">
        <div use:cinematicReveal><ChapterMark n={3} total={3} title="Solo · features · first heard" /></div>
        <h3 class="tw-h" use:cinematicReveal>The RAYE <em>orbit.</em></h3>
        <div class="tw-card or" use:cinematicReveal={{ y: 40 }}>
          <div class="tw-row">{#each [['solo', 'Solo tracks'], ['feat', 'Features'], ['first', 'First heard']] as [k, l]}<button class="tw-btn" aria-pressed={tab === k} onclick={() => (tab = k)}>{l}</button>{/each}</div>
          {#if tab === 'solo'}
            <ol class="tl">{#each raye.topTracks as t, i}<li><span>{i + 1}</span><b>{t.title}</b><em>{fmt(t.minutes)} min · {t.plays} plays</em></li>{/each}</ol>
            <p class="tw-note">{raye.artistCreditPolicy}</p>
          {:else if tab === 'feat'}
            <p class="tw-lead sm">Features require a verified song-collaboration match.</p>
            {#if raye.featureCandidates.length}<p class="tw-over">Unverified candidates (title mentions RAYE)</p><ol class="tl">{#each raye.featureCandidates.slice(0, 5) as f}<li><span>?</span><b>{f.title}</b><em>{f.artist} · {fmt(f.minutes)} min</em></li>{/each}</ol>{/if}
            <p class="tw-note">Candidates are not counted anywhere until you confirm them.</p>
          {:else}
            <p class="tw-big">{raye.firstObserved.title}</p><p class="tw-lead sm">First observed play on {dateLabel(raye.firstObserved.date)}.</p>
            <p class="tw-note">First observed ≠ first ever heard in real life: the archive may start later than the music did.</p>
          {/if}
        </div>
        <div class="tw-card nbh" use:cinematicReveal>
          <p class="tw-over">Who she travels with</p>
          <p class="tw-note">Artists that appear in the same listening session as RAYE, all years{raye.neighboursCurrent.length ? ' · and in 2026' : ''}:</p>
          <div class="tw-row">{#each raye.neighboursAll.slice(0, 5) as [id, sh, , lift]}<span class="tw-pick on">{nameOf(id)} <small>{sh} sessions · {lift}×</small></span>{/each}</div>
        </div>
      </div>
    </div>
  </div>
</section>

<style>
  .curtain { position: absolute; inset: 0; pointer-events: none; background: repeating-linear-gradient(90deg, rgba(194,32,63,.07) 0 3px, transparent 3px 46px); mask: linear-gradient(#000, transparent 55%); -webkit-mask: linear-gradient(#000, transparent 55%); }
  .th { margin-top: 2.2rem; padding: 1rem; }
  .thread { stroke-dasharray: 1; stroke-dashoffset: 1; transition: stroke-dashoffset 3.2s cubic-bezier(.3,.6,.2,1); } .thread.drawn { stroke-dashoffset: 0; }
  .yt { font-size: 11px; fill: #CDB5D2 !important; }
  .cml { font-size: 10px; letter-spacing: .14em; fill: #E9B96A !important; font-weight: 700; } .pk { font-size: 10.5px; fill: #FFB4C0 !important; }
  .rd { margin: .6rem 0 0; min-height: 2.4em; } .rd b { color: #FFE9B8; }
  .yrs { display: grid; grid-template-columns: repeat(6, 1fr); gap: .8rem; margin-top: 1.2rem; align-items: end; }
  .yrs div { display: grid; gap: .15rem; text-align: center; height: 190px; align-content: end; }
  .yrs i { display: block; height: var(--h); max-height: 110px; min-height: 3px; border-radius: 10px 10px 2px 2px; background: linear-gradient(#E9B96A, #8a1634); } .yrs b { font: 700 1rem var(--font-family, 'Syne', sans-serif); } .yrs span { font: 600 .72rem var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; } .yrs em { font-style: normal; font: 700 .72rem var(--font-body, 'DM Sans', sans-serif); color: #E9B96A; }
  .nt { margin-top: 2rem; } .sm { font-size: 1.2rem; margin-top: .6rem; }
  .tri { display: grid; grid-template-columns: repeat(3, 1fr); gap: .6rem; margin-top: 1rem; } .tri div { padding: .7rem; border-radius: 14px; background: rgba(255,255,255,.05); display: grid; gap: .1rem; } .tri .peak { background: rgba(233,185,106,.16); outline: 1px solid rgba(233,185,106,.6); }
  .tri b { font: 700 1.6rem var(--font-family, 'Syne', sans-serif); letter-spacing: -.04em; } .tri span { font: 700 .58rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .14em; text-transform: uppercase; color: #CDB5D2; } .tri em { font: normal 600 .72rem var(--font-body, 'DM Sans', sans-serif); color: #E9B96A; }
  .mem { background: linear-gradient(160deg, rgba(194,32,63,.22), rgba(255,255,255,.03)); border-style: dashed; border-color: rgba(233,185,106,.55); display: grid; gap: .7rem; align-content: start; }
  .memtxt { margin: 0; font: italic 400 1.35rem/1.3 var(--font-editorial, 'Instrument Serif', serif); color: #F7DCC4; }
  .neq { margin-top: 1.2rem; }
  .or { margin-top: 2rem; display: grid; gap: 1rem; } .tl { list-style: none; margin: 0; padding: 0; display: grid; gap: .6rem; }
  .tl li { display: grid; grid-template-columns: 2rem 1fr auto; gap: .8rem; align-items: baseline; padding-bottom: .55rem; border-bottom: 1px solid rgba(255,255,255,.08); } .tl span { font: 700 .8rem var(--font-family, 'Syne', sans-serif); color: #E9B96A; } .tl b { font: 700 1rem var(--font-body, 'DM Sans', sans-serif); } .tl em { font: normal 600 .75rem var(--font-body, 'DM Sans', sans-serif); color: #CDB5D2; }
  .nbh { margin-top: 1rem; display: grid; gap: .6rem; } .nbh small { color: #CDB5D2; font-size: .68rem; margin-left: .4rem; }
  @media (prefers-reduced-motion: reduce) { .thread { transition: none; } }
</style>
