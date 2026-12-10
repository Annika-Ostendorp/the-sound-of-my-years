// Ein einziger, sichtbarer Spotify-Player (iFrame-API) für die ganze Seite. Er wird nur geladen, wenn ein Song über Spotify laufen soll,
// und von soundFx.playSample gesteuert (Start, Stopp, Schleife). Cover und Oberfläche gehören Spotify und lassen sich nicht ändern; der Player
// erscheint unten links, eingeklappt als kleine Kapsel (Klick auf + klappt ihn auf), solange etwas läuft. Ohne Spotify-Login spielt er 30 Sekunden, mit Login den ganzen Song.
let ctrl = null, loading = null, host = null, hideT = 0, want = null;
const st = { paused: true, pos: 0, dur: 0, t: 0, started: false };

function build() {
  if (loading) return loading;
  loading = new Promise((resolve, reject) => {
    // host = fester Rahmen unten links; box = beschnittenes Fenster auf den Player (eingeklappt nur Cover-Ausschnitt mit Play-Taste)
    host = document.createElement('div');
    host.setAttribute('aria-label', 'Spotify player');
    host.style.cssText = 'position:fixed;left:14px;bottom:14px;z-index:60;opacity:0;pointer-events:none;transition:opacity .35s';
    const box = document.createElement('div');
    const dim = (open) => { box.style.width = open ? 'min(300px,86vw)' : '80px'; box.style.height = '80px'; };
    box.style.cssText = 'overflow:hidden;border-radius:14px;box-shadow:0 10px 28px #0009;transition:width .28s ease,height .28s ease';
    dim(false);
    const mount = document.createElement('div'); mount.style.cssText = 'width:300px;max-width:86vw'; box.appendChild(mount); host.appendChild(box);
    const tg = document.createElement('button'); let open = false;
    tg.type = 'button'; tg.textContent = '+'; tg.title = 'Show player'; tg.setAttribute('aria-label', 'Show or hide the player');
    tg.style.cssText = 'position:absolute;top:-9px;right:-9px;width:24px;height:24px;border-radius:50%;border:0;background:#fff;color:#111;font:700 15px/24px system-ui;cursor:pointer;padding:0;box-shadow:0 2px 8px #0008';
    tg.onclick = () => { open = !open; dim(open); tg.textContent = open ? '–' : '+'; tg.title = open ? 'Minimise player' : 'Show player'; };
    host.appendChild(tg); document.body.appendChild(host);
    const to = setTimeout(() => reject(new Error('spotify api timeout')), 9000);
    window.onSpotifyIframeApiReady = (API) => {
      API.createController(mount, { width: '100%', height: 80, uri: want?.uri || 'spotify:track:4cOdK2wGLETKBW3PvgPWqT' }, (c) => {
        ctrl = c; clearTimeout(to);
        c.addListener('playback_update', (e) => {
          const d = e.data || {}; if (!want && !d.isPaused) { try { c.pause(); } catch {} return; }   // verspäteter Start nach Abbruch
           st.paused = !!d.isPaused; st.pos = (d.position || 0) / 1000; st.dur = (d.duration || 0) / 1000; st.t = performance.now();
          if (!d.isPaused && !d.isBuffering && st.pos > 0) st.started = true;
          // Schleife: kurz vor dem Ende zurück an den Anfang
          if (want?.loop && st.dur > 1 && st.pos >= st.dur - .45 && !st.rewinding) { st.rewinding = true; c.seek(0); c.resume?.(); setTimeout(() => (st.rewinding = false), 1500); }
        });
        resolve(c);
      });
    };
    const s = document.createElement('script'); s.src = 'https://open.spotify.com/embed/iframe-api/v1'; s.async = true; s.onerror = () => reject(new Error('spotify api blocked')); document.body.appendChild(s);
  });
  return loading;
}
const show = (on) => { if (!host) return; clearTimeout(hideT); host.style.opacity = on ? '1' : '0'; host.style.pointerEvents = on ? 'auto' : 'none'; };

// Spielt die Spotify-URI; true, sobald Wiedergabe läuft, sonst false (Browser blockiert Autoplay, kein Netz, Spotify nicht erreichbar).
export async function spPlay(uri, loop) {
  want = { uri, loop }; st.started = false; st.pos = 0; st.paused = true;
  try {
    const c = await build(); if (want?.uri !== uri) return true;
    show(true); c.loadUri(uri); c.play();
    for (let i = 0; i < 20; i++) { if (want?.uri !== uri) return true; if (st.started) return true; if (i === 10) c.play(); await new Promise((r) => setTimeout(r, 200)); }
    // Browser hat den Start ohne Klick gesperrt: beim nächsten Klick irgendwo auf der Seite startet derselbe Song, solange er noch gewollt ist.
    window.addEventListener('pointerdown', () => { if (want?.uri === uri && !st.started) { try { show(true); ctrl?.play(); } catch {} } }, { once: true, capture: true });
    return false;
  } catch { return false; }
}
let guard = 0;
export function spStop() { want = null; try { ctrl?.pause(); } catch {}
  // Der Embed startet manchmal verspätet nach einem Abbruch: ein paar Sekunden lang nachprüfen und erneut pausieren.
  clearInterval(guard); let n = 0; guard = setInterval(() => { if (want || ++n > 14) return clearInterval(guard); if (!st.paused) { try { ctrl?.pause(); } catch {} } }, 250);
  clearTimeout(hideT); hideT = setTimeout(() => show(false), 600); }
export const spPos = () => (st.paused ? st.pos : st.pos + (performance.now() - st.t) / 1000);
// Läuft der Spotify-Player wirklich (nicht nur angefragt)?
export const spPlaying = () => !!want && st.started && !st.paused;
export const spWarm = () => { build().catch(() => {}); };
