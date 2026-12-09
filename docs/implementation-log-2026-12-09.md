# Implementation-Log 2026-12-09

## 2026-12-09 – World 02 Finalisierung
- Welt-Türen (TradingCard door): Hover = Weltfarbe als Glas (Frost-Blur, Glanzkante, Lichtreflex folgt dem Zeiger).
- Kapitelnummern in World 02 zweistellig wie die Chips (01–04); Zahlen in Entry- und Kapitel-Pillen vertikal zentriert.
- Musikstudio-Rahmen (StudioFrame) aus World 02 entfernt.
- Kapitel 1: Frage als eigene Beat-Szene (BeatScreen mit `chapter`-Prop: Pille + große Frage), danach die Auflösung (MemoryCheck startet bei „I would have said …“). Anker #chapter-1 liegt auf der Beat-Szene.
- World-Entry (alle Welten): Hörprobe nicht mehr als Pille, sondern kleiner, leiser Textlink unter den Kapiteln. Einblenden ruhiger gestaffelt (Titel → Satz → Kapitel → Hörprobe → Scroll-Hinweis).
- Mindestschriftgrößen angehoben (≥ ~13,5 px) in Entry, BeatScreen, MemoryCheck, Uhr, Seasons, Skips, world.css.
- Seasons: Balken per Tastatur bedienbar (Fokus + Pfeiltasten zeigen die Minuten pro Stunde); Skips/Seasons: Dashboard und Legende blenden nach der Frage ein.
- BeatScreen: kürzere Mindesthöhe (72vh) gegen leere Abstände.
- Legenden stehen jetzt direkt unter Frage/Erklärzeile (Uhr, Seasons, Skips), vor dem Diagramm. Uhr-Legende um „Round covers = top 3 artists“ ergänzt, Satz neben der Uhr entfällt.
- Uhr-Erklärzeile präzisiert: „Each bar is one hour of an average day: the longer the bar, the more minutes of music I played.“
- Seasons-Frage: „Do the seasons change when I listen?“
- MemoryCheck: Fakten-Pillen (loudest/quietest hour) entfernt (spoilerten die Uhr); Auflösung „… of my listening time“.
- Beats: „plays on Spotify.“; Schluss: „That was the when. / Now comes the who. / Whose music fills those hours?“
- Kapitel-/Beat-Überschriften komplett weiß, eine Schrift (kein Gradient, kein Serif-Kursiv); Entry-Titel behält Akzent.
- PillNavbar (Desktop): Pille sitzt rechts oben neben dem Menü-Knopf statt mittig.
- Seasons: Frage „Do I listen more in some seasons than in others?“; neue Auswertung unter dem Dashboard (aus den Monatsdaten berechnet: lauteste/leiseste Jahreszeit, Differenz in %; bei <10 % „kaum ein Unterschied“).
- Seasons: Auflösung als Kachel-Reveal statt Fließtext (4 Jahreszeiten mit Ø Minuten/Tag, Balken, „loudest/quietest“, eine Zeile mit dem Unterschied in %). Frage: „Do I listen more in some seasons than in others?“
- Uhr-Legende: „Covers“ statt „Round covers“.

### Runde 14:04
- Legenden: Clock-Legende bleibt über dem Dial; Seasons und Skips unter der Visualisierung (oberes Padding verkleinert). „Round covers“ → „Covers“ (Cover sind eckig).
- Seasons: Frage + Reveal in derselben Section (Kacheln pro Jahreszeit, Balken, loudest/quietest).
- MemoryCheck: 25-%-Pill entfernt; „my guess“ als DM-Sans-Label.
- Navbar: Pill auf Desktop ausgeblendet, Navigation nur über das Hamburger-Menü (aktuelles Kapitel im Drawer markiert).
- Fonts: nur Syne + DM Sans (BeatScreen, MemoryCheck, WorldEntrance, Clock-SVG, PeakCallout).
- BeatScreen: keine harten Zeilenumbrüche, em in Peach, Inhalte faden später ein (IO-Schwelle .3/.35).

### Runde 14:13 – Font-Vereinheitlichung projektweit
- Regel: nur Syne (Überschriften, Zahlen, Labels) + DM Sans (Fließtext, Legenden). Keine Serif, keine Handschrift außerhalb von Homepage-Hero und Portal (dort bewusst „Erinnerungs“-Schriften).
- Umgestellt: World-Karten-Section (WorldPack), Welten 01–08, Menü/Drawer, Archiv, Exit, About.
- Kursive `em`-Reste (WorldPack, CardArchive, AboutProject, RabbitHole/Habit `.ttl`, Raye-SVG) auf normal; Akzent-em in WorldPack/CardArchive Peach statt Pink.
- Noch offen: ungenutzte Dateien mit Altfonts (v2/*, fatfish/*, world01/*Card.svelte) – Repo-Cleanup.

### Runde 14:28
- Bugfix Clock: durch ein eingeschlepptes „\\.“ in der CSS waren Ziffern und Mittelwert (≈ 14.5 min) schwarz → behoben.
- Drei Schriften (Regel): Syne = Überschriften/Zahlen, DM Sans = Text/Legenden, Instrument Serif kursiv = persönliche Stimme/Notizen (PeakCallout, „my guess“, „What I would have said“, Entry-Lead). Keine Schreibschrift mehr.
- Clock-Legende unter die ganze Uhr (eine Zeile); Seasons/Skips-Legenden ohne Reveal-Verzögerung, über volle Grid-Breite, Skips in einer Zeile (Doppelung zur Unterzeile entfernt).
- Beat-Zeilen: farbiger Teil (`em`) steht immer in eigener Zeile (Leerzeichen-Bug „endwithin“ behoben).
- Navbar: `.here`-Pill (aktuelle Position) + Hamburger rechts oben.

### Runde 14:42
- World-Door „Enter“: Warp-Kreis startet mit gesetztem clip-path (kein Vollbild-Frame), Karten-Hover/Transitions und Pointer-Events während des Übergangs eingefroren (mögliche Ursache des Flackerns).

### Runde 15:03
- Inhaltsverzeichnis (Drawer): Nummern als Pillen (aktuelle gefüllt), Titel Syne, Blurbs lesbarer, Akzent Peach statt Pink, Texte ≥ .75rem.
- Weltfarbe: Kapitel-Pillen, Beat-Akzent und „mornings.“ nutzen `--wa` (World 02 = Peach); pro Welt zu setzen.
- Beat-Screens: breitere Zeilen (max 62/70rem, balanciert); Animation spielt beim Zurückscrollen erneut.
- Skip Meter: Rot → Rosé (#D9358F) passend zur Farbwelt; „Hear a bit“ als leiser Textlink; Legende nennt Datenumfang (alle Jahre 2018–2026).
- Mindestgrößen: Clock-Toolbar, Kern-Eyebrow, Beat-„Enter world“-Link, World-Karten-Texte auf ≥ 12 px angehoben.
- ACHTUNG Datenordner: `src/lib/data/` nicht aus Zips übernehmen (previews.json im Arbeitsstand war leer → Songs fehlten).

## World 03 (Gravity) finalisiert
- Farbwelt Violett (`--wa:#C39BFF`), Kapitel-Header zentriert mit Untertitel, Kapitel-Pills in Weltfarbe, Entry-Pill folgt `--wa`.
- Entry-Bild: Planeten ersetzt durch Mischpult-Kanäle (Kapitel 1), neue `kind="desk"` in WorldEntrance.
- Kapitel 1: Rang-Zahlen weiß, LCD in Felder (Artist/Minutes/Rank + ▲▼), „so far“ für unvollständigen Monat, Legende statt Info/Notes.
- Kapitel 2: Instrumente/Genre komplett entfernt (artist_instruments-Import raus), eine Kabelfarbe, „After X“ immer sichtbar, Legende.
- Kapitel 3: Titel neu, Y-Achsen-Beschriftung entfernt, Newcomer inline, Legende + Hinweis zum Archivstart.
- World 03, zweite Runde: Beruhigung (Matrix 16 Zeilen, neu = hell, bekannt = dunkles Violett, Hinweissatz entfernt), Amp: Knob/Kabel/Zahl alle = gemeinsame Sessions (relativ zum Maximum), linke Spalte neu geordnet (Amp wählen → Jahre in einer Zeile → Top 3 „After X“).
- Weltfarbe auch in Beats (Zahl, Kicker, Next-Button), `.tw-btn`, ChapterMark-Text, `.vch-sub em` via `--wa` (Fallback Pfirsich); World-03-Glows/Aura nur Violett.
