<script>
  // Kategorie-Visual je Hypothesen-Karte. Ragt seitlich über die Glaskarte hinaus (wie die schwebenden Bilder in World 01).
  import Cover from './Cover.svelte';
  import { habitArt, rayeArt, returningArt, twinsArt, shortTitle } from '../../portal/portalContent.js';
  let { id, side = 'left' } = $props();

  const ring = habitArt.bars.map((v, i) => {
    const a = (i / 24) * Math.PI * 2 - Math.PI / 2, r0 = 46, r1 = r0 + 8 + v * 40;
    return { x1: 100 + Math.cos(a) * r0, y1: 100 + Math.sin(a) * r0, x2: 100 + Math.cos(a) * r1, y2: 100 + Math.sin(a) * r1, peak: v === 1 };
  });
  // Lauteste Stunde -> Sektor auf dem 12-h-Zifferblatt
  const peakH = habitArt.bars.indexOf(Math.max(...habitArt.bars));
  const pt = (deg, r) => { const a = (deg - 90) * Math.PI / 180; return [100 + Math.cos(a) * r, 100 + Math.sin(a) * r]; };
  const sector = (() => { const c = (peakH % 12) * 30 + 15, a0 = c - 22, a1 = c + 22, [x0, y0] = pt(a0, 80), [x1, y1] = pt(a1, 80), [x2, y2] = pt(a1, 60), [x3, y3] = pt(a0, 60);
    return `M${x0} ${y0} A80 80 0 0 1 ${x1} ${y1} L${x2} ${y2} A60 60 0 0 0 ${x3} ${y3} Z`; })();
  const ticks = Array.from({ length: 12 }, (_, i) => { const [x1, y1] = pt(i * 30, 84), [x2, y2] = pt(i * 30, i % 3 === 0 ? 74 : 78); return { x1, y1, x2, y2, big: i % 3 === 0 }; });
  const curve = (arr, w = 220, h = 90) => {
    const pts = arr.map((v, i) => [(i / 23) * w, h - 6 - v * (h - 16)]);
    return pts.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join(' ');
  };
</script>

<div class="art {side} {id}" aria-hidden="true">
  {#if id === 'listening-habits'}
    <svg class="ring" viewBox="0 0 200 200">
      <circle cx="100" cy="100" r="92" class="face" />
      <path d={sector} class="peak" />
      {#each ticks as t, i (i)}<line x1={t.x1} y1={t.y1} x2={t.x2} y2={t.y2} class="tk" class:big={t.big} />{/each}
      <g class="hands">
        <line class="hh" x1="100" y1="100" x2="100" y2="58" />
        <line class="mh" x1="100" y1="100" x2="100" y2="40" />
      </g>
      <circle cx="100" cy="100" r="4" class="pin" />
    </svg>

  {:else if id === 'returning-songs'}
    <div class="stack">
      {#each returningArt.tiles as t, i (t.uri)}
        <span class="sl" style="--i:{i}"><Cover src={t.cover} label={t.track} size="{i === 0 ? '11rem' : '8.6rem'}" /></span>
      {/each}
    </div>

  {:else if id === 'raye'}
    <Cover src={rayeArt.image} label="RAYE" round size="13rem" />

  {:else if id === 'time-twins'}
    <svg class="twins" viewBox="0 0 240 120">
      <defs>
        <linearGradient id="twA" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#FF945A" stop-opacity=".45" /><stop offset="1" stop-color="#FF945A" stop-opacity="0" /></linearGradient>
      </defs>
      <path d={curve(twinsArt.pa, 220, 100) + ' L220 100 L0 100 Z'} fill="url(#twA)" class="fill" transform="translate(10 8)" />
      <g transform="translate(10 8)">
        <path d={curve(twinsArt.pa, 220, 100)} pathLength="1" class="a" />
        <path d={curve(twinsArt.pb, 220, 100)} pathLength="1" class="b" />
      </g>
      <text x="10" y="116" class="tag a">{twinsArt.a}</text>
      <text x="230" y="116" text-anchor="end" class="tag b">{twinsArt.b}</text>
    </svg>
  {/if}
</div>

<style>
  .art { position: absolute; z-index: 2; top: 50%; pointer-events: none; display: flex; flex-direction: column; align-items: center; gap: .55rem;
    opacity: calc(.5 + var(--lock, 0) * .45);
    padding: 1.6rem; animation: drift 9s ease-in-out infinite alternate; }
  @keyframes drift { to { translate: 0 -.9rem; } }
  .art.left { left: calc(100% + .6rem); transform: translateY(-50%); }
  .art.right { right: calc(100% + .6rem); transform: translateY(-50%); }
  .cap { font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; color: #ffd8bd; text-transform: uppercase; white-space: nowrap;
    padding: .38rem .8rem; border-radius: 999px; background: rgba(20,10,40,.55); border: 1px solid rgba(255,230,242,.25); display: inline-flex; align-items: center; gap: .5rem; }
  .cap em { font: italic 400 1.05rem var(--font-editorial, 'Instrument Serif', serif); letter-spacing: 0; color: #ffd2e6; }
  .cap i { width: .5rem; height: .5rem; border-radius: 50%; display: inline-block; }
  .cap .da { background: #FF945A; } .cap .db { background: #F660B9; }

  /* Gewohnheiten: Stundenring wächst beim Einrasten */
  .ring { width: 14rem; height: 14rem; overflow: visible; filter: drop-shadow(0 12px 30px rgba(0,0,0,.45)); }
  .ring .face { fill: rgba(18,10,36,.72); stroke: rgba(255,230,242,.45); stroke-width: 1.6; }
  .ring .peak { fill: rgba(255,148,90,.55); filter: drop-shadow(0 0 8px rgba(255,148,90,.7)); }
  .ring .tk { stroke: #ffd8bd; stroke-width: 1.6; stroke-linecap: round; opacity: .7; }
  .ring .tk.big { stroke-width: 3; opacity: 1; }
  .ring .hands line { stroke: #fff0fa; stroke-linecap: round; transform-origin: 100px 100px; }
  .ring .hh { stroke-width: 5; animation: tick 90s linear infinite; }
  .ring .mh { stroke-width: 3; animation: tick 8s linear infinite; }
  .ring .pin { fill: #FF945A; }
  @keyframes tick { to { transform: rotate(360deg); } }

  /* Songs, die zurückkamen: drei Cover der längsten Pausen, leicht gedreht und überlappend */
  .stack { position: relative; width: 19rem; height: 15rem; }
  .sl { position: absolute; display: block; }
  .sl:nth-child(1) { left: 4.6rem; top: 0; z-index: 2; transform: rotate(-4deg); }
  .sl:nth-child(2) { left: -1.2rem; top: 5.4rem; z-index: 1; transform: rotate(-11deg); }
  .sl:nth-child(3) { right: -1.4rem; top: 6.2rem; z-index: 1; transform: rotate(10deg); }

  /* RAYE: Porträt mit kreisenden Song-Covern */
  .orbit-wrap { position: relative; width: 15.5rem; height: 15.5rem; }
  .portrait { position: absolute; inset: 0; display: grid; place-items: center; }
  .portrait :global(.cov) { box-shadow: 0 0 0 3px rgba(255,148,90,.85), 0 0 50px rgba(246,96,185,.5), 0 18px 40px rgba(0,0,0,.5); }
  .orbit { position: absolute; inset: 0; animation: spin 60s linear infinite; }
  .sat { position: absolute; left: 50%; top: 50%; width: 0; height: 0; transform: rotate(var(--a)) translateX(6.5rem); }
  .un { display: block; width: 0; height: 0; rotate: calc(-1 * var(--a)); animation: spin 60s linear infinite reverse; }
  .ctr { display: block; transform: translate(-50%, -50%); }
  @keyframes spin { to { transform: rotate(360deg); } }

  /* Zeitzwillinge: zwei Tagesprofile, die sich beim Einrasten übereinanderschieben */
  .twins { width: 18rem; overflow: visible; filter: drop-shadow(0 10px 26px rgba(0,0,0,.5)); }
  .twins path.a, .twins path.b { fill: none; stroke-width: 3; stroke-linecap: round; stroke-linejoin: round; }
  .twins .a { stroke: #FF945A; } .twins .b { stroke: #F660B9; transform: translateY(calc((1 - var(--lock, 0)) * -22px)); }
  .twins .fill { opacity: calc(var(--lock, 0)); }
  .twins .tag { font: 700 0.75rem var(--font-body, 'DM Sans', sans-serif); letter-spacing: .2em; }
  .twins .tag.a { fill: #FF945A; } .twins .tag.b { fill: #F660B9; }

  @media (max-width: 800px) {
    .art, .art.left, .art.right { position: relative; left: auto; right: auto; top: auto; transform: none; margin: 1.2rem auto 0; opacity: 1; }
    .orbit-wrap { transform: scale(.85); margin: -.8rem 0; }
  }
  @media (prefers-reduced-motion: reduce) { .art, .ring .hands line { animation: none; } }
</style>
