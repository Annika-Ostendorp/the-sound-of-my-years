# Etappe 9 – Schwebende Künstler-Covers (Echofi-Stil)

Ersetzt `src/lib/components/world01/WaveformClock.svelte`.
- Hover/Klick auf einen Balken: drei überlappende, leicht gedrehte Cover schweben (mit Einblend-Animation und sanftem Auf und Ab) außen an der Uhr, Platz 1 ist am größten und liegt vorn. Kein Text mehr (Name nur als Tooltip/Screenreader-Label).
- Die Cover sind Albumcover des meistgehörten Titels jedes Künstlers (Spotify oEmbed, zur Laufzeit geladen). Echte Künstlerfotos bräuchten einen Spotify-API-Zugang, siehe Chat.
- Unter 1300 px Breite liegen die Covers zentriert unter der Uhr.
