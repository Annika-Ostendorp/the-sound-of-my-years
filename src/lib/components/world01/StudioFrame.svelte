<script>
  // Tonstudio-Rahmen um Kapitel 1 und 2: Holz-Akustikwand an beiden Rändern, Mikrofon mit Poppschutz, Studiomonitore,
  // ON-AIR-Leuchte und eine Wanduhr mit echter Uhrzeit. Reine Dekoration (aria-hidden), liegt neben dem Inhalt und verändert dessen Höhe nicht.
  import { onMount, onDestroy } from 'svelte';
  let { children } = $props();
  let now = $state(new Date()), t;
  onMount(() => { t = setInterval(() => (now = new Date()), 1000); });
  onDestroy(() => clearInterval(t));
  const sec = $derived(now.getSeconds() * 6), min = $derived(now.getMinutes() * 6 + now.getSeconds() * 0.1), hr = $derived((now.getHours() % 12) * 30 + now.getMinutes() * 0.5);
</script>

<div class="studio">
  <div class="side l" aria-hidden="true">
    <div class="slats"></div><i class="sconce a"></i><i class="sconce b"></i>
    <div class="stick">
      <svg class="spk" viewBox="0 0 100 150"><rect x="2" y="2" width="96" height="146" rx="9" fill="#121214" stroke="#2a2a2e" stroke-width="2"/><rect x="5" y="4" width="90" height="4" rx="2" fill="#fff" opacity=".08"/>
        <circle cx="50" cy="32" r="12" fill="#09090a" stroke="#2c2c30" stroke-width="2"/><circle cx="50" cy="32" r="6" fill="#26262a"/>
        <circle cx="50" cy="93" r="38" fill="#09090a" stroke="#2c2c30" stroke-width="2"/><circle cx="50" cy="93" r="30" fill="#c99532"/><circle cx="50" cy="93" r="30" fill="none" stroke="#7a5513" stroke-width="3"/><circle cx="50" cy="93" r="21" fill="none" stroke="#8a6215" stroke-width="1"/><circle cx="50" cy="93" r="9" fill="#2a1a05"/><path d="M28 80 A 26 26 0 0 1 56 68" stroke="#fff" stroke-opacity=".3" stroke-width="3" fill="none"/>
        <circle cx="86" cy="139" r="2.5" fill="#e0412f"/></svg>
      <svg class="mic" viewBox="0 0 140 250">
        <defs>
          <pattern id="mesh" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="4" fill="#9a9aa0"/><circle cx="2" cy="2" r="1.1" fill="#e8e8ee"/></pattern>
          <pattern id="fab" width="3" height="3" patternUnits="userSpaceOnUse"><rect width="3" height="3" fill="#1a1a1c"/><path d="M0 0L3 3M3 0L0 3" stroke="#2c2c30" stroke-width=".6"/></pattern>
          <linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="#0a0a0a"/><stop offset=".4" stop-color="#3a3a3e"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
        </defs>
        <path d="M45 120 V232" stroke="#151517" stroke-width="7" stroke-linecap="round"/><path d="M20 244 H70 M45 232 L22 244 M45 232 L68 244" stroke="#151517" stroke-width="5" stroke-linecap="round"/>
        <path d="M45 190 C 60 190 62 210 56 222" stroke="#111" stroke-width="2.4" fill="none"/>
        <ellipse cx="45" cy="100" rx="25" ry="42" fill="none" stroke="#222" stroke-width="1.8"/><path d="M20 100 H70 M45 58 V142 M26 80 L64 120 M64 80 L26 120" stroke="#2e2e32" stroke-width="1"/>
        <rect x="33" y="38" width="24" height="42" rx="12" fill="url(#mesh)"/><rect x="33" y="38" width="24" height="42" rx="12" fill="none" stroke="#555" stroke-width="1"/>
        <rect x="33" y="76" width="24" height="52" rx="3" fill="url(#bd)"/><rect x="39" y="128" width="12" height="12" fill="#1c1c1f"/>
        <path d="M70 135 L88 118" stroke="#222" stroke-width="4" stroke-linecap="round"/>
        <circle cx="94" cy="84" r="34" fill="url(#fab)" stroke="#b9b9bf" stroke-width="3.5"/><circle cx="94" cy="84" r="34" fill="none" stroke="#000" stroke-opacity=".4" stroke-width="1"/>
        <path d="M94 118 V132" stroke="#222" stroke-width="5"/>
      </svg>
    </div>
  </div>

  <div class="side r" aria-hidden="true">
    <div class="slats"></div><i class="sconce a"></i><i class="sconce c"></i>
    <div class="stick">
      <div class="air"><i class="w w1"></i><i class="w w2"></i><b>ON AIR</b></div>
      <svg class="clk" viewBox="0 0 120 120">
        <circle cx="60" cy="60" r="57" fill="#c07d46"/><circle cx="60" cy="60" r="51" fill="#17120f"/><circle cx="60" cy="60" r="49" fill="none" stroke="#fff" stroke-opacity=".1"/>
        {#each Array(12) as _, i}<line x1="60" y1="14" x2="60" y2={i % 3 ? 19 : 23} stroke="#f2e2c9" stroke-width={i % 3 ? 1.6 : 3} transform="rotate({i * 30} 60 60)" />{/each}
        <line x1="60" y1="60" x2="60" y2="34" stroke="#f2e2c9" stroke-width="4" stroke-linecap="round" transform="rotate({hr} 60 60)"/>
        <line x1="60" y1="60" x2="60" y2="20" stroke="#f2e2c9" stroke-width="2.6" stroke-linecap="round" transform="rotate({min} 60 60)"/>
        <line x1="60" y1="68" x2="60" y2="16" stroke="#FF945A" stroke-width="1.3" transform="rotate({sec} 60 60)"/><circle cx="60" cy="60" r="3.4" fill="#FF945A"/>
      </svg>
      <svg class="spk" viewBox="0 0 100 150"><rect x="2" y="2" width="96" height="146" rx="9" fill="#121214" stroke="#2a2a2e" stroke-width="2"/><rect x="5" y="4" width="90" height="4" rx="2" fill="#fff" opacity=".08"/>
        <circle cx="50" cy="32" r="12" fill="#09090a" stroke="#2c2c30" stroke-width="2"/><circle cx="50" cy="32" r="6" fill="#26262a"/>
        <circle cx="50" cy="93" r="38" fill="#09090a" stroke="#2c2c30" stroke-width="2"/><circle cx="50" cy="93" r="30" fill="#c99532"/><circle cx="50" cy="93" r="30" fill="none" stroke="#7a5513" stroke-width="3"/><circle cx="50" cy="93" r="21" fill="none" stroke="#8a6215" stroke-width="1"/><circle cx="50" cy="93" r="9" fill="#2a1a05"/><path d="M28 80 A 26 26 0 0 1 56 68" stroke="#fff" stroke-opacity=".3" stroke-width="3" fill="none"/>
        <circle cx="14" cy="139" r="2.5" fill="#e0412f"/></svg>
    </div>
  </div>
  {@render children()}
</div>

<style>
  .studio { position: relative; }
  .side { position: absolute; top: 0; bottom: 0; width: clamp(5.5rem, 10.5vw, 15rem); pointer-events: none; z-index: 3; container-type: inline-size; }
  .side.l { left: 0; } .side.r { right: 0; }
  .slats { position: absolute; inset: 0; opacity: .72; background: repeating-linear-gradient(90deg, #7a4c27 0 4cqw, #3a2312 4cqw 5.2cqw, #8a5a2d 5.2cqw 9cqw, #1a0f08 9cqw 10.2cqw); -webkit-mask-image: linear-gradient(var(--dir, 90deg), #000 55%, transparent); mask-image: linear-gradient(var(--dir, 90deg), #000 55%, transparent); }
  .side.r .slats { --dir: 270deg; }
  .sconce { position: absolute; width: 60cqw; aspect-ratio: 1; border-radius: 50%; background: radial-gradient(circle, rgba(255,200,130,.55), rgba(255,160,80,.15) 45%, transparent 70%); filter: blur(2px); animation: warm 6s ease-in-out infinite; }
  .l .sconce.a { left: 10%; top: 12%; } .l .sconce.b { left: 25%; top: 62%; animation-delay: -2s; } .r .sconce.a { right: 10%; top: 30%; } .r .sconce.c { right: 25%; top: 78%; animation-delay: -3s; }
  .stick { position: sticky; top: 0; height: 100svh; display: flex; flex-direction: column; justify-content: space-between; align-items: center; padding: 6svh 0 5svh; }
  .mic { width: 92cqw; height: auto; filter: drop-shadow(0 14px 14px rgba(0,0,0,.6)); } .spk { width: 70cqw; height: auto; filter: drop-shadow(0 14px 16px rgba(0,0,0,.7)); }
  .air { position: relative; margin-top: 1svh; padding: 3cqw 9cqw; border-radius: 1.4cqw; background: linear-gradient(180deg, #ff4a3a, #b4120a); box-shadow: 0 0 0 .8cqw #1b0a08, 0 0 6cqw rgba(255,60,40,.7); animation: onair 2.4s ease-in-out infinite; } .air b { font: 800 clamp(1rem, 14cqw, 2.4rem) var(--font-family, 'Syne', sans-serif); letter-spacing: .12em; color: #fff4ef; text-shadow: 0 0 10px #fff8; white-space: nowrap; }
  .w { position: absolute; top: -8svh; width: 1px; height: 8svh; background: #888; } .w1 { left: 18%; } .w2 { right: 18%; }
  .clk { width: 70cqw; height: auto; filter: drop-shadow(0 10px 12px rgba(0,0,0,.6)); }
  @keyframes warm { 50% { opacity: .65; } } @keyframes onair { 50% { filter: brightness(.82); box-shadow: 0 0 0 .8cqw #1b0a08, 0 0 3cqw rgba(255,60,40,.4); } }
  @media (max-width: 1500px) { .side { display: none; } }
  @media (prefers-reduced-motion: reduce) { .sconce, .air { animation: none; } }
</style>
