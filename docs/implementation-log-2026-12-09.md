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
- BeatScreen: „What I would have said“ (Farbe + Durchstreichung) folgt `--wa`.

## World 04 (Eras) finalisiert
- Weltfarbe Hellblau (`--wa:#8FCBFF`), Deck B / Echo-Tag in Sand (#FFE3C2) als einzige zweite Farbe; Ringe, Balken, Pads, Kalender, Similarity-Leiste einfarbig bzw. Blau→Sand.
- Header zentriert mit Untertitel (vch-q/howd/noted entfernt), Legenden unter Platte, DJ-Pult und Déjà-vu-Vergleich; „New at the top“ direkt sichtbar; Check-/Methodentext entfernt (Hinweis „Artists, nicht Songs“ in der Legende).
- World 04: kleine Layout-Fixes (Stundenbeschriftung unter die Spalten, „1 day“, kurze Tags new/gone, Mixer-Kopfzeile ohne Umbruch).
- World 04: Mixer-Zeilen (Tag „new/gone“ nicht mehr abgeschnitten); rangeTop fasst IDs mit gleichem Anzeigenamen zusammen (Schutz gegen doppelte Artists).
- World 04 Kapitel 2: Mixer zeigt nicht mehr ein Ranking (Duplikat zu World 03), sondern „Moved in“ / „Left behind“ (Top 4 je Richtung, A% → B%, Differenz in Prozentpunkten); canon (gleicher Name = ein Artist) jetzt modulweit für beide Decks.
- World 04 Déjà vu: Kalenderpunkte größer, Farbe an Min/Max der Ähnlichkeit normalisiert (vorher kaum unterscheidbar), gewählter Tag in Sand mit Glow.
- World 04 Kapitel 2: nur noch Jahre als Decks (keine Eras-Umschaltung, kein doppelter Namens-Chip unter dem Cover), Prozentzahlen mit mehr Platz; Pad-Symbol in der Legende als Punkt.

## World 04 – Neufassung Kapitel 2 und 3 (Runde 4)
- Kapitel 2 „Then and now“ ersetzt Mixing Desk: ein Jahr wählen, Vergleich mit 2026 (Hantelzeilen: blau = damals, sand = jetzt, Anteil am Hören in %). Kleine Anteile mit einer Nachkommastelle.
- Kapitel 3 Déjà vu als Venn: nur A / beide / nur B, verbindender Song unter „On both days“; keine Jahres-Chips, keine grauen Zahlen.
- Legenden ohne Box (world.css, gilt für alle Welten), Punkte statt Pills.
- Entry-Text und Beat-Texte neu formuliert.
- Fix: alte Regel `.tn i` überschrieb die Legendenpunkte.
- Offen: Nadelbedienung in Kapitel 1.

## Korrekturen nach Feedback (19:39)
- World 04 Kapitel 1: Tonkopf deutlich größer (Ring r=46, Kopf r=30), Nadel rastet monatsweise ein (Klick und Drag), Pfeiltasten springen monatsweise, Monatsanzeige immer sichtbar. Balken in der Top-Liste wiederhergestellt (waren durch CSS-Aufräumen verschwunden).
- World 03 Kapitel 3: Mai 2019 hatte nur 7,8 Minuten Gesamtzeit; Neulinge unter 0,5 min werden nicht mehr gelistet, kleine Werte als "<1 min" bzw. mit einer Nachkommastelle.

## Runde 5 (19:40)
- W04 Kap. 1: Nadel rastet jetzt auf Eras ein, Kopf deutlich größer (r 78/50), Texte angepasst.
- W04 Kap. 2: Fader mit Rastpunkten (2018–2025) statt Chips; Punkte gleiten per Transition.
- W04 Kap. 3: Legende unter dem Déjà-vu ergänzt.
- W03 Kap. 3: Monate mit < 30 Minuten (z. B. Mai 2019 = 8 min) zeigen „xx min listened“ statt „100 % new“; Newcomer unter 1 min werden nicht gelistet.

## Runde 6 (19:50)
- W04 Kap. 1: Nadelkopf kleiner (r 56/36), Untertitel und Ring-Legende ohne Wiederholung.
- W04 Kap. 3: Jahresleiste „wie viele meiner 2026-Tage haben ihren Zwilling in Jahr X“ jetzt prominent über dem Kalender (klickbar, filtert die Punkte), Kalender kompakter (4 Spalten, 7 Tage pro Reihe) – Kapitel passt in einen Viewport; Legende erklärt Punkt und Balken.
- W04 Kap. 2: von der parallelen Session (Mixing Desk mit Zeit-Fader und Kanal-Fadern) unverändert übernommen.

## Runde 6 (19:50)
- W04 Kap. 2 als Mischpult mit Kanalfadern (parallele Session), Kap. 3 mit Jahresbalken (Zwillingstage pro Jahr) und Legende; Nadelkopf kleiner; Untertitel/Legende Kap. 1 nicht mehr doppelt.
- Legenden-Icon „Bar“ in Kap. 3 auf Balken-Symbol korrigiert.

## Runde 7 (20:00)
- world.css: Abstand zwischen Kapitel-Pill und Titel (`.vch-head.center .vch-h`) größer, gilt für alle Welten.
- W04 Kap. 1: Era-Pills als Zeitleiste unter der Platte; „New at the top“ als Textzeile statt Pills; Karte luftiger.
- W04 Kap. 3: Darstellungsfehler beim Tag-Klick behoben (Opacity-Überblendung der ganzen Venn-Fläche + springende Höhen → feste Mindesthöhe, nur Inhalte dimmen).

## Runde 7 (20:00)
- W04 Kap. 2: Kanalfader ersetzt durch zwei Decks (A = früheres Jahr per ‹ ›, B = 2026) und stufenlosen Crossfader; Balken und Prozentwerte blenden zwischen A und B über. Bewusst kein Fader-Ranking wie in World 03.
- W04 Kap. 3: Jahresbalken in die linke Spalte (weniger Schichten untereinander), Legende mit drei Einträgen (blauer Punkt, Sandpunkt, Balken).

## Runde 8 (20:15)
- W04 Kap. 1: Platte größer als die Info-Karte (Spalten 1.25 : 0.85, Karte kompakter); zwei Eras in 2020 heißen jetzt „2020 early / late“ statt „2020²“.
- W04 Kap. 2: Rangliste = Top 4 von Deck A plus Top 4 von Deck B, live nach aktuellem Anteil sortiert (Zeilen tauschen Plätze, FLIP-Animation).
- W04 Kap. 3: Verbindender Song zeigt das Albumcover (coverOf) statt eines Künstlerkreises.

## Runde 8 (20:15)
- W04 Kap. 3: Zeile „N artists played on both days“ entfernt (die Spalten „Only on …“ zeigen, wer nur an welchem Tag lief); Balken-Legende präzisiert (Jahr anklicken blendet Tage ohne Zwilling aus diesem Jahr aus). Albumcover beim Song (parallele Session).
- W04 Kap. 2: Rangliste nach aktuellem Wert sortiert, Zeilen tauschen Plätze (flip), Legende erklärt die Auswahl (parallele Session).
- W04 Kap. 1: Vinyl größer als Karte, „2020 early/late“ statt „2020²“ (parallele Session).

## Runde 8 (20:15)
- W04 Kap. 3: gemeinsame Künstler stehen als eigene Reihe unter „On both days“, die Song-Karte („The song that connects them“) enthält nur noch Albumcover, Play und Titel.
- (parallele Session) Albumcover, early/late unter den Era-Jahren, größere Platte, präzisere Balken-Legende, Kap. 2 Rangliste nach aktuellem Wert sortiert.

## Runde 9 (20:30)
- W04 Kap. 2: Rangliste = die sechs größten Künstler an der Position des Crossfaders (Mischwert aus Jahr A und 2026), nicht mehr feste Top-4-Listen; Farb-Erklärung aus der Legende entfernt.
- W04 Kap. 3: „Only on …“-Spalten entfernt, Fokus auf gemeinsame Künstler plus Song-Karte; Legende einzeilig.
- W04 Kap. 1: Legende „dickerer Ring = längere Era“; Karte: „Share of the N minutes I listened in this era“.

## Runde 10 (20:35)
- W04 Kap. 2: Fader-Logik sichtbar (Anzeige „70 % 2022 · 30 % 2026“ unter dem Regler), Untertitel erklärt Mischung.
- W04 Kap. 3: Doppelung „both days“ entfernt (Song-Karte: „by RAYE“).

## Runde 10 (20:35)
- W04 Kap. 3: Balken-Legende „Number and bar: how many of my 2026 days have their twin in that year“ (einzeilig), Überschrift der Balken „Which year the twin days are from“; Song-Karte ohne „on both days“-Wiederholung.
- W04 Kap. 2: Fader-Logik im Untertitel und mit Live-Mischanzeige erklärt (parallele Session).

## Runde 11 (22:30) – Abschluss World 04
- Déjà vu: „match between these two days“ statt „same artists in a similar mix“; Entry-Lead von World 04 gekürzt (keine Wiederholung von „never named/planned“).
- Analyse World 05 gestartet (siehe nächste Runde).

## Runde 12 (23:00) – World 05 im neuen Stil
- Farbwelt Mint (`--wa:#7FE0B8`), Entry-Palette, Beat-Farben, SongPreview-Tonfarbe, Rezept-Farben im CSS umgestellt.
- Kapitel 1 „The record crate“: zentrierter Kopf, ohne „THE QUESTION“, ohne Info-/Notes-Buttons; Legende (Balken, „First observed“ = Beginn der Daten Feb 2018); Untertitel „33 of the 158 …“ klärt den Unterschied zwischen 158 und 33.
- Kapitel 2 neu: „Three kinds of songs“ (Love at first listen 46 %, Slow burners 3 %, Long companions 37 %) als drei Karten mit je einer Kurve, Song und Previewbutton; „Show other songs“ wechselt die Beispiele; keine cremefarbene Tabelle mehr; Returners/Everything else entfallen (Doppelung mit Kapitel 1/3).
- Kapitel 3: zentrierter Kopf mit Definition im Untertitel, Legende statt Notes.
- Entry-Lead neu: „Songs fall silent for years and then return. Others never reach the top and still never leave.“
