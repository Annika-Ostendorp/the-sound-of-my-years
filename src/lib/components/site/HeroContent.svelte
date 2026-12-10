<!-- Startseite: die Kapsel bleibt Bühne in der Mitte; Text steht links (Titel) und rechts (Frage) daneben.
     Auf schmalen Schirmen: Titel oben, Frage unten, Kapsel dazwischen. -->
<div class="hero-content">
  <div class="col l">
    <h1><span>THE SOUND</span><span class="y">OF MY YEARS</span></h1>
    <p class="sub"><strong>Eight years of sound, decoded.</strong>My own Spotify data (2018–2026) and the stories hidden in it.</p>
  </div>
  <div class="gap" aria-hidden="true"></div>
  <div class="col r">
    <p class="q">What if my music remembers <em>more than I do?</em></p>
  </div>
</div>

<style>
  .hero-content { position: relative; width: 100vw; height: 100svh; box-sizing: border-box; padding: clamp(4rem, 8vh, 6rem) clamp(1.2rem, 2.6vw, 3.2rem) clamp(7rem, 18vh, 10rem); display: grid; grid-template-columns: minmax(0, 1fr) 36vw minmax(0, 1fr); align-items: center; text-align: left; }
  .col { display: flex; flex-direction: column; gap: clamp(1rem, 2.6vh, 1.8rem); }
  /* Titel + Untertitel oben mittig, Kapsel bleibt Bühne */
  .l { position: absolute; top: clamp(1.4rem, 3.6vh, 2.8rem); left: 50%; translate: -50% 0; align-items: center; text-align: center; width: max-content; max-width: 94vw; gap: clamp(.5rem, 1.4vh, 1rem); }
  /* Die Leitfrage steht mittig unter dem Portal, bevor man zu scrollen beginnt. */
  .r { position: absolute; left: 50%; translate: -50% 0; bottom: clamp(3.6rem, 10vh, 6rem); align-items: center; text-align: center; width: max-content; max-width: 94vw; }

  .sub { margin: 0; max-width: 46ch; font: 500 clamp(1rem, 1.25vw, 1.4rem)/1.4 'DM Sans', sans-serif; color: #eadff0; text-shadow: 0 2px 18px rgba(0,0,0,.6); animation: rise 1.2s cubic-bezier(.16,1,.3,1) 1.1s both; }

  h1 { margin: 0; display: flex; flex-direction: row; gap: .26em; white-space: nowrap; font: 700 clamp(1.8rem, 2.8vw, 4rem)/.98 'Syne', sans-serif; letter-spacing: -.055em; color: #fff2f7; text-shadow: 0 8px 40px rgba(194,108,180,.2), 0 2px 22px rgba(0,0,0,.4); }
  h1 span { display: block; animation: rise 1.25s cubic-bezier(.16,1,.3,1) both; }
  h1 span:nth-child(1) { animation-delay: .5s; } h1 span:nth-child(2) { animation-delay: .66s; }
  h1 .y { padding-right: .12em; animation-delay: .82s; background: linear-gradient(90deg, #FFB98E, #F660B9 60%, #C39BFF); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; }

  .q { margin: 0; white-space: nowrap; font: italic 400 clamp(1.6rem, 2.7vw, 3.6rem)/1.15 'Instrument Serif', Georgia, serif; color: #fff; text-shadow: 0 2px 4px rgba(0,0,0,.55), 0 4px 28px rgba(0,0,0,.7); animation: rise 1.2s cubic-bezier(.16,1,.3,1) 1.2s both; }
  .sub strong { display: block; margin-bottom: .3rem; font: 600 clamp(1.15rem, 1.5vw, 1.7rem)/1.25 'DM Sans', sans-serif; color: #fff; }
  .q em { color: #FFD9BF; }
  .meta { margin: 0; display: grid; gap: .6rem; justify-items: end; font: 600 clamp(0.75rem, .7vw, 0.75rem)/1.7 'DM Sans', sans-serif; letter-spacing: .24em; text-transform: uppercase; color: #CDB5D2; animation: rise 1.2s cubic-bezier(.16,1,.3,1) 1.8s both; }
  .meta i { display: block; width: clamp(28px, 4vw, 56px); height: 1px; background: #FFB98E; opacity: .7; }
  @keyframes rise { from { opacity: 0; transform: translateY(16px); filter: blur(8px); } to { opacity: 1; transform: none; filter: blur(0); } }

  @media (max-width: 900px) {
    .r { position: static; translate: none; width: auto; }
    .hero-content { grid-template-columns: 1fr; grid-template-rows: auto 1fr auto; padding-top: 6rem; padding-bottom: 11rem; text-align: center; }
    .l, .r { align-items: center; text-align: center; } .meta { justify-items: center; }
    h1 { align-items: center; font-size: clamp(2.4rem, 11vw, 4.2rem); }
    .q { white-space: normal; font-size: clamp(1.3rem, 5.6vw, 1.9rem); }
    h1 span { white-space: nowrap; }
  }
  @media (prefers-reduced-motion: reduce) { .sub, h1 span, .q, .meta { animation: none; } }
</style>
