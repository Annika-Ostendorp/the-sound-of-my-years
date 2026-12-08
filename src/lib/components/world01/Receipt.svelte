<script>
  // Kassenbon: zeigt die Rechnung hinter einer Zahl (Wrapped zeigt nur das Ergebnis, wir zeigen die Rechnung).
  // rows = [{ k: 'Plays', v: '245' }, ...], total = { k: 'Skip rate', v: '51 %' }
  let { title = 'Receipt', sub = '', rows = [], total = null, foot = '' } = $props();
</script>

<div class="rc" role="group" aria-label={title}>
  <p class="h">{title}</p>{#if sub}<p class="s">{sub}</p>{/if}
  <i class="dash"></i>
  {#each rows as r}<p class="r"><span>{r.k}</span><b>{r.v}</b></p>{/each}
  <i class="dash"></i>
  {#if total}<p class="r t"><span>{total.k}</span><b>{total.v}</b></p>{/if}
  {#if foot}<p class="f">{foot}</p>{/if}
</div>

<style>
  .rc { position: relative; width: min(100%, 17rem); padding: 1.1rem 1.1rem 1.5rem; background: #f4ecdf; color: #2a1d12; font: 500 .8rem/1.5 'DM Mono', ui-monospace, Menlo, monospace; transform: rotate(-1.2deg); filter: drop-shadow(0 18px 24px rgba(0,0,0,.45));
    -webkit-mask: conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) 50% / .9rem 100%; mask: conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) 50% / .9rem 100%; }
  .h { margin: 0; text-align: center; font-weight: 800; letter-spacing: .18em; text-transform: uppercase; } .s { margin: .15rem 0 0; text-align: center; font-size: .72rem; opacity: .7; }
  .dash { display: block; margin: .6rem 0; border-top: 1.5px dashed #2a1d12; opacity: .55; }
  .r { display: flex; justify-content: space-between; gap: .8rem; margin: 0; } .r b { font-weight: 700; font-variant-numeric: tabular-nums; }
  .t { font-size: .95rem; } .f { margin: .7rem 0 0; text-align: center; font-size: .66rem; letter-spacing: .12em; text-transform: uppercase; opacity: .6; }
</style>
