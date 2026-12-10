# Etappe 10 – Echte Künstlerbilder

1. Ersetze `src/lib/components/world01/WaveformClock.svelte` und `scripts/export_hourly_top_tracks.py`.
2. Export neu laufen lassen (gleicher Befehl wie vorher, mit deinem --exclude). Das Skript holt jetzt pro Künstler das Bild von der Spotify-Künstlerseite
   und schreibt es als "image" ins JSON. Gemerkt wird alles in scripts/.artist_images_cache.json (nicht committen, kann aber gelöscht werden).
   - Variante A (offiziell): SPOTIFY_CLIENT_ID und SPOTIFY_CLIENT_SECRET als Umgebungsvariablen setzen (developer.spotify.com/dashboard).
   - Variante B: ohne Schlüssel liest das Skript die öffentlichen Spotify-Seiten.
3. Die Seite lädt keine Cover mehr. Ohne "image" erscheint ein Platzhalter mit Anfangsbuchstabe.
4. Hover über die Bilder zeigt Name, Rang und Minuten. Eine Erklärzeile unter der Uhr erklärt die Top 3.
