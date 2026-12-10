# Etappe 8 – Top-3-Künstler pro Stunde

1. Ersetze `src/lib/components/world01/WaveformClock.svelte` und `scripts/export_hourly_top_tracks.py`.
2. Welche Künstler sind Hörspiele? Zuerst `--report` laufen lassen:
   python3 scripts/export_hourly_top_tracks.py "<Ordner>" --report
   Danach ausschliessen (Teilname reicht, Gross/Klein egal), z. B.:
   python3 scripts/export_hourly_top_tracks.py "<Ordner>" --exclude "Die drei ???,TKKG"
3. Das JSON enthält jetzt pro Stunde `artists` (Top 3). Ohne neuen Export zeigt die Karte nichts.

- Kein Abspielen mehr (Spotify-Player entfernt), die Karte zeigt Cover + Top 3 Künstler mit Minuten.
- Uhr kleiner (max. 800 px und an die Fensterhöhe gekoppelt).
