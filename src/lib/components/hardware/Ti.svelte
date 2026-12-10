<script>
  // Transport-Icon im einheitlichen Stil (gefüllte Formen in currentColor, kein Emoji). kind: play | pause | rew | ff | prev | next | eject | rec
  let { kind = 'play', size = '1em' } = $props();
</script>
<svg class="ti" width={size} height={size} viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false">
  {#if kind === 'play'}<path d="M7 4.5v15l12.5-7.5z" />
  {:else if kind === 'pause'}<rect x="6" y="4.5" width="4.2" height="15" rx="1" /><rect x="13.8" y="4.5" width="4.2" height="15" rx="1" />
  {:else if kind === 'rew'}<path d="M11.5 12 21 5.5v13zM2.5 12 12 5.5v13z" />
  {:else if kind === 'ff'}<path d="M12.5 12 3 5.5v13zM21.5 12 12 5.5v13z" />
  {:else if kind === 'prev'}<rect x="4" y="5" width="2.6" height="14" rx="1" /><path d="M20 5.5v13L8.5 12z" />
  {:else if kind === 'next'}<rect x="17.4" y="5" width="2.6" height="14" rx="1" /><path d="M4 5.5v13L15.5 12z" />
  {:else if kind === 'eject'}<path d="M12 4.5 20.5 14h-17z" /><rect x="4" y="16.5" width="16" height="3" rx="1" />
  {:else if kind === 'rec'}<circle cx="12" cy="12" r="6" />{/if}
</svg>
<style>.ti { display: inline-block; vertical-align: -.14em; flex: none; }</style>
