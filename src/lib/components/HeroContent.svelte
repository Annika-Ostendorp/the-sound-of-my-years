<!-- Startseite: die Kapsel bleibt Bühne in der Mitte; Text steht links (Titel) und rechts (Frage) daneben.
     Auf schmalen Schirmen: Titel oben, Frage unten, Kapsel dazwischen. -->
<div class="hero-content">
  <div class="col l">
    <p class="ready"><span>Ready to listen back?</span></p>
    <h1><span>THE SOUND</span><span>OF MY</span><span class="y">YEARS</span></h1>
  </div>
  <div class="gap" aria-hidden="true"></div>
  <div class="col r">
    <p class="q">What if my music remembers <em>more than I do?</em></p>
  </div>
</div>

<style>
  .hero-content { width: 100vw; height: 100svh; box-sizing: border-box; padding: clamp(6.5rem, 14vh, 9rem) clamp(1.4rem, 5vw, 5rem) clamp(6rem, 14vh, 9rem); display: grid; grid-template-columns: minmax(0, 1fr) minmax(24vw, 40vw) minmax(0, 1fr); align-items: center; text-align: left; }
  .col { display: flex; flex-direction: column; gap: clamp(1rem, 2.6vh, 1.8rem); }
  .l { align-items: flex-start; } .r { align-items: flex-end; text-align: right; }

  .ready { margin: 0; font: italic 400 clamp(1.05rem, 1.4vw, 1.5rem)/1 'Instrument Serif', Georgia, serif; color: #FFD0A8; animation: rise 1.4s cubic-bezier(.16,1,.3,1) .1s both; }
  .ready span { display: inline-block; padding: .4em 1.05em; border-radius: 99px; border: 1px solid rgba(255,208,168,.4); background: rgba(255,185,142,.08); backdrop-filter: blur(6px); }

  h1 { margin: 0; display: flex; flex-direction: column; font: 700 clamp(2.2rem, 5.2vw, 6.6rem)/.94 'Syne', sans-serif; letter-spacing: -.055em; color: #fff2f7; text-shadow: 0 8px 40px rgba(194,108,180,.2), 0 2px 22px rgba(0,0,0,.4); }
  h1 span { display: block; animation: rise 1.25s cubic-bezier(.16,1,.3,1) both; }
  h1 span:nth-child(1) { animation-delay: .5s; } h1 span:nth-child(2) { animation-delay: .66s; }
  h1 .y { animation-delay: .82s; background: linear-gradient(90deg, #FFB98E, #F660B9 60%, #C39BFF); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; }

  .q { margin: 0; max-width: 12ch; font: italic 400 clamp(1.5rem, 2.7vw, 3.1rem)/1.12 'Instrument Serif', Georgia, serif; color: #f5d5e9; text-shadow: 0 4px 25px rgba(0,0,0,.55); animation: rise 1.2s cubic-bezier(.16,1,.3,1) 1.2s both; }
  .q em { color: #FFB98E; }
  .meta { margin: 0; display: grid; gap: .6rem; justify-items: end; font: 600 clamp(.58rem, .7vw, .74rem)/1.7 'DM Sans', sans-serif; letter-spacing: .24em; text-transform: uppercase; color: #CDB5D2; animation: rise 1.2s cubic-bezier(.16,1,.3,1) 1.8s both; }
  .meta i { display: block; width: clamp(28px, 4vw, 56px); height: 1px; background: #FFB98E; opacity: .7; }
  @keyframes rise { from { opacity: 0; transform: translateY(16px); filter: blur(8px); } to { opacity: 1; transform: none; filter: blur(0); } }

  @media (max-width: 900px) {
    .hero-content { grid-template-columns: 1fr; grid-template-rows: auto 1fr auto; padding-top: 6rem; padding-bottom: 8rem; text-align: center; }
    .l, .r { align-items: center; text-align: center; } .meta { justify-items: center; }
    h1 { align-items: center; font-size: clamp(2.4rem, 11vw, 4.2rem); }
    .q { max-width: 18ch; font-size: clamp(1.4rem, 6vw, 2rem); }
  }
  @media (prefers-reduced-motion: reduce) { .ready, h1 span, .q, .meta { animation: none; } }
</style>
