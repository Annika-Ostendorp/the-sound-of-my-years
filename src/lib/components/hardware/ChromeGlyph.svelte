<script>
  // Chrom-Objekte (eigene Gegenstände je Welt, keine Standard-Icons): Uhr, Umlaufbahn, Schallplatte, Plattenkiste, Funkelstern, Radio, Setlist.
  let { kind = 'clock', uid = 'g' } = $props();
</script>
<svg viewBox="0 0 100 100" aria-hidden="true" class="cg">
  <defs>
    <linearGradient id="{uid}c" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".25" stop-color="#cdbbff"/><stop offset=".45" stop-color="#6f5aa8"/><stop offset=".62" stop-color="#f0e3ff"/><stop offset=".8" stop-color="#9ad0ff"/><stop offset="1" stop-color="#ffc79a"/></linearGradient>
    <radialGradient id="{uid}r" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#fff"/><stop offset=".4" stop-color="#d9c8ff"/><stop offset=".7" stop-color="#7a63b5"/><stop offset="1" stop-color="#2a1a4a"/></radialGradient>
    <filter id="{uid}s"><feDropShadow dx="0" dy="2.5" stdDeviation="2.4" flood-color="#000" flood-opacity=".55"/></filter>
  </defs>
  <g filter="url(#{uid}s)" fill="url(#{uid}c)" stroke="rgba(255,255,255,.7)" stroke-width=".8">
    {#if kind === 'clock'}
      <circle cx="50" cy="50" r="38"/><circle cx="50" cy="50" r="31" fill="#120b24" stroke="none"/>
      <path d="M50 24v28l16 9" fill="none" stroke="url(#{uid}c)" stroke-width="5" stroke-linecap="round"/><circle cx="50" cy="50" r="4.5"/>
    {:else if kind === 'orbit'}
      <circle cx="50" cy="50" r="13" fill="url(#{uid}r)"/>
      <ellipse cx="50" cy="50" rx="40" ry="16" fill="none" stroke="url(#{uid}c)" stroke-width="3.5" transform="rotate(-24 50 50)"/><ellipse cx="50" cy="50" rx="30" ry="40" fill="none" stroke="url(#{uid}c)" stroke-width="2" transform="rotate(30 50 50)" opacity=".7"/>
      <circle cx="87" cy="39" r="6"/><circle cx="24" cy="74" r="4"/>
    {:else if kind === 'vinyl'}
      <circle cx="50" cy="50" r="40" fill="#120b24"/><circle cx="50" cy="50" r="40" fill="none" stroke="url(#{uid}c)" stroke-width="3"/><circle cx="50" cy="50" r="30" fill="none" stroke="url(#{uid}c)" stroke-width="1" opacity=".7"/><circle cx="50" cy="50" r="22" fill="none" stroke="url(#{uid}c)" stroke-width="1" opacity=".5"/><circle cx="50" cy="50" r="12" fill="url(#{uid}r)"/><circle cx="50" cy="50" r="2.4" fill="#120b24"/>
    {:else if kind === 'crate'}
      <rect x="10" y="48" width="80" height="38" rx="4"/><g fill="#120b24" stroke="url(#{uid}c)" stroke-width="2"><rect x="18" y="18" width="30" height="46" rx="2" transform="rotate(-9 33 41)"/><rect x="40" y="12" width="30" height="50" rx="2"/><rect x="62" y="20" width="26" height="44" rx="2" transform="rotate(10 75 42)"/></g><rect x="10" y="56" width="80" height="30" rx="4"/>
    {:else if kind === 'star'}
      <path d="M50 8 C53 34 66 47 92 50 C66 53 53 66 50 92 C47 66 34 53 8 50 C34 47 47 34 50 8Z"/><circle cx="50" cy="50" r="7" fill="#fff" stroke="none"/><path d="M80 14 C81 21 84 24 91 25 C84 26 81 29 80 36 C79 29 76 26 69 25 C76 24 79 21 80 14Z" transform="scale(.7) translate(30 -2)"/>
    {:else if kind === 'radio'}
      <rect x="8" y="26" width="84" height="56" rx="10"/><rect x="14" y="32" width="46" height="44" rx="5" fill="#120b24" stroke="none"/><g stroke="url(#{uid}c)" stroke-width="2" fill="none"><path d="M20 42h34M20 50h34M20 58h34M20 66h34"/></g><circle cx="76" cy="46" r="9" fill="url(#{uid}r)"/><circle cx="76" cy="67" r="6" fill="url(#{uid}r)"/><path d="M30 26 L62 8" stroke="url(#{uid}c)" stroke-width="2.6" fill="none"/>
    {:else}
      <rect x="22" y="10" width="56" height="80" rx="4"/><g stroke="#120b24" stroke-width="3.2" fill="none" stroke-linecap="round"><path d="M32 28h36M32 42h36M32 56h22"/><path d="M58 70 l7 8 l13 -16" stroke="#120b24" stroke-width="4.5"/></g>
    {/if}
  </g>
</svg>
<style>.cg { width: 100%; height: 100%; display: block; overflow: visible; }</style>
