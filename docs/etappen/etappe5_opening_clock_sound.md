# Etappe 5 – Eröffnung, kompakte Uhr, Sound, Memory Check, Mini-Navbar

Dateien in dein Projekt kopieren (gleiche Pfade, überschreibt Etappe 4). Hast du `PortalJourney.svelte` selbst geändert, bitte nur den Block `.arrival` (Markup + CSS "Eröffnung") und das `dayBars`-Skript übernehmen. Der Tunnel selbst ist unverändert.

**Neu / geändert**
- `PortalJourney.svelte`: Abschlusskarte mit Kapitel-Chip und echtem 24h-Tagesverlauf (Vorschau auf die Uhr), Licht-Horizont, der in World 01 weiterläuft.
- `World01Intro.svelte`: kompakter, Licht blendet weich ein.
- `WaveformClock.svelte`: große Uhr (nur ~8° geneigt), Werkzeugleiste mit Dropdowns (Tag, AM/PM, Play the day, Key figures, Guide), Töne.
- `MemoryCheck.svelte` (ersetzt `DataVsMemory` in `RhythmWorld.svelte`): eine Frage statt Doppel-Chart – Tippe ich "Evening", die Daten sagen "Afternoon 53 %". **Deine echte Vermutung** in `MemoryCheck.svelte` über die Prop `assumed` setzen ('Night' | 'Morning' | 'Afternoon' | 'Evening').
- `AudioEngine.js`: neue Methode `playTone()` (Daten-Sonifikation, kein Spotify-Audio).
- `PillNavbar.svelte`: in den Daten-Welten klappt die Navigation beim Runterscrollen zur Mini-Pille ein (Kapitel-Nummer + Sound + Menü). Hover, Tab-Fokus oder Hochscrollen klappt sie auf. Im Portal bleibt sie voll.

**Sound-Logik**: Tonhöhe = Tageszeit (A-Moll-Pentatonik, nachts tief, tagsüber hoch), Lautstärke = gehörte Minuten dieser Stunde. Hover auf einen Balken spielt den Ton (wenn Sound an ist), "Play the day" spielt 00–23 Uhr als Melodie. Der Button schaltet den Sound selbst ein (Klick-Geste).

**Top-Songs je Stunde (noch nicht in deinen Daten)**: `rhythm_2026_preview.json` enthält keine Titel. Lauf einmal
`python3 scripts/export_hourly_top_tracks.py <Ordner mit Streaming_History_Audio_*.json>`
→ erzeugt `src/lib/data/hourly_top_tracks.json`; die Uhr zeigt dann automatisch "♪ Titel / Künstler" in der Mitte. Ohne Datei bleibt die Zeile weg. Das Skript habe ich nur mit synthetischen Daten getestet, nicht mit deinem echten Export.

**Platzhalter**: `assumed` (MemoryCheck), Intro-Notiz "one day, twelve positions". Geprüft in Headless-Chrome (Fallback-Schriften, ohne GPU, ohne echten Ton).
