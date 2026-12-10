# Etappe 3 – World 01, Section 1

Dateien einfach in dein Projekt kopieren (gleiche Pfade). **Sichere vorher deine lokale `RhythmWorld.svelte` (Git/Kopie)** – sie wird durch eine schlanke Komposition ersetzt:
World01Intro → WaveformClock → DataVsMemory.

- Fingerprint-Sektion entfernt (`MusicalFingerprint.svelte` bleibt ungenutzt im Ordner). Wochentags-Vergleich läuft über die Tag-Auswahl der Uhr.
- Uhr = Waveform-Uhr: jede Stunde ein Bündel aus 7 Linien, Mittellinie = echte Daten, Nachbarn dekorativ. Peak (17:00) in Orange.
- Neuer 17-Uhr-Pfeil (`PeakCallout` + `handArrowPath`): ein durchgehender, weit geschwungener Strich mit Schreibschrift-Label.
- Übergang Portal → Intro: Titel „A day measured in music." läuft als Outline-Marquee weiter, danach „The rhythm of my day." mit Handpfeil.
- Weiche Hintergrundübergänge zwischen Uhr und Z-Stack.
- Platzhaltertexte: `memoryNote` in DataVsMemory, Notiz im Intro.

Geprüft: Headless-Chrome mit Fallback-Schriften (Syne/Instrument Serif/Mansalva nicht installiert), keine echte GPU – Performance bitte lokal testen.
