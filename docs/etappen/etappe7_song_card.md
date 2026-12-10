# Etappe 7 – Song-Karte am Balken

Ersetzt `src/lib/components/world01/WaveformClock.svelte`.
- Hover über einen Balken: Karte mit Cover, Titel und Künstler aussen an der Uhr; in der Uhrmitte steht kein Songtitel mehr.
- Klick pinnt den Balken und spielt den Song (Spotify-Mini-Player unter der Uhr, × beendet).
- Cover kommt zur Laufzeit von Spotify (oEmbed), ohne Netz erscheint ein Platzhalter.
- Der "Play my top song"-Button ist entfernt. Das blaue Rechteck (Browser-Fokusrahmen) ist weg, der gepinnte Balken glüht orange.
- Uhr etwas kleiner (max. 900 px). Unter 1300 px Breite rutscht die Karte unter die Uhr.
