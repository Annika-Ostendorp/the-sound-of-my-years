# Etappe 6 – Sound raus, Top-Song des Tages rein

Dateien (an gleicher Stelle ersetzen):
- `src/lib/components/PillNavbar.svelte` – ON/OFF-Sound-Button komplett entfernt
- `src/lib/components/world01/WaveformClock.svelte` – "Play the day" und alle generierten Töne entfernt; neu: "Play my top song" + Player unter der Uhr; Uhr grösser (bis 1000 px)
- `scripts/export_hourly_top_tracks.py` – neu: Schlüssel `_day` (Top-Song je Tag-Profil)

WICHTIG: Skript nochmal laufen lassen, damit `_day` im JSON steht:
`python3 scripts/export_hourly_top_tracks.py "<Ordner>"` (Ordner in Anführungszeichen, Leerzeichen nach dem Skriptnamen).

`src/lib/audio/AudioEngine.js` wird nicht mehr benutzt, kann liegen bleiben oder gelöscht werden.
Rohdaten von Spotify nicht in ein öffentliches Repo committen.
