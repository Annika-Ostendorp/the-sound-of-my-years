# Etappe 4 – Clock-Redesign, Leitmotiv-Band, Portal-Lichtübergang

Dateien in dein Projekt kopieren (gleiche Pfade, überschreibt Etappe 3). Neu: `fatfish/LeitmotifBand.svelte`.
`App.svelte`: die alte OutlineMarquee ist entfernt (das Band sitzt jetzt in RhythmWorld zwischen Intro und Uhr).

- Intro: Lichtschein des Portals (Horizont-Glow, rotierende Strahlen, Partikel) fällt in die neue Welt und weicht beim Scrollen zurück.
- Band: eine Zeile, zwei Stimmen – DATA (Syne-Versalien) / Erinnerung (Instrument Serif Kursiv).
- Uhr: 3D-Scheibe (Glasplatte, Glow-Schicht darunter, Callout darüber), richtet sich beim Scrollen auf, Zeiger-Parallaxe; Glas-Karten links/rechts leicht gedreht; Schritte 1-2-3 für neue Nutzer; Farbskala Violett → Pink, Peak orange.
- Pfeil: eine einzige weiche S-Kurve (kubische Bézier); die Notiz sitzt immer in einer freien Ecke der Uhr und kollidiert nicht mehr mit den Reglern.
Platzhalter: Intro-Notiz "one day, twelve positions", `memoryNote` in DataVsMemory.
Geprüft in Headless-Chrome (Fallback-Schriften, ohne GPU). Bitte lokal testen: Performance der Blur-Schicht, Hover im geneigten Zustand.
