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

## Runde 13 (22:50) – World 05 überarbeitet
- Farbwelt von Mint auf Gold (#FFD66B) gewechselt (Wunsch Annika).
- Entry: neues Visual `comeback` (Balken, lange Stille, Rückkehr) oben rechts statt Karten unten rechts (WorldEntrance.svelte).
- Kapitel 1: rechte Seite entschlackt (Titel, Hör-Button, große Zahl „days of silence“ mit Zeitstrahl, Datum), „Let the data pick“ unter der Kiste zwischen den Pfeilen; Legende angepasst.
- Kapitel 2: erst drei Auswahlfelder (46 % / 3 % / 37 %), nach Klick erscheinen Kurve, Song und „Another song“; ohne Auswahl nur ein Hinweis.
- Kapitel 3: abgenutzte Hüllen entfernt, Cover gerade; Untertitel nennt die Auswahl („12 songs that stayed with me in the most months between 2018 and 2026“).

## Runde 14 (23:05) – World 05: ruhiges Salbeigrün, ruhigerer Hintergrund
- Farbwelt von Gold zurück zu Grün, aber deutlich gedämpft: Akzent `#8DB8A2` (Salbei), Tiefe `#4F7F6A`, Licht `#CFE3D8`; Sleeves/Panels in dunklem Grün statt Braun. Vorher Mint `#7FE0B8` (zu präsent).
- Kapitel 1: großer Balken „BACK AGAIN 1 / 33“ unter dem Album-Carousel entfernt (inkl. CSS).
- Animierte ShapeGlow-Formen (rays/rings) in Kapitel 1–3 ersetzt durch den statischen, weichen `.tw-glow` (Opacity .55), keine Bewegung mehr.

## Runde 15 (23:40) – Hintergründe ruhiger, World 05 Kapitel 1/2
- Kapitel-Hintergründe in allen Worlds: `ShapeGlow` (bewegte Formen) aus den Kapiteln entfernt, stattdessen statischer weicher Verlauf in der World-Farbe mit sehr langsamem Driften (56 s, `world.css`, `prefers-reduced-motion` aus). Die bewegten Formen laufen jetzt nur noch in den Beat-Szenen: neuer Prop `shape` in `BeatScreen.svelte` (W03 blobs, W04 ribbon, W05 rings, W06 pills, W07 rays, W08 sun).
- W05 Kapitel 1: Legende erklärt jetzt auch die kleinen Punkte unter dem Stern (weitere Songs der Künstler:in, hell = gleiche Session); beide Legenden in einer Zeile.
- W05 Kapitel 2 neu: keine Kurven mehr. Drei Karten (46 / 3 / 37 %), nach Klick ein Song als Geschichte: „Peak 4 months later“, „Played 68 times, in 15 different months“, Zeitstrahl mit drei Punkten (erste Wiedergabe, meistgespielter Monat, letzte Wiedergabe), gleiche Punkt-Linien-Sprache wie Kapitel 1. Untertitel neu formuliert.
- Balken-Audit: W01–W05 sind proportional (Balken = Anteil am Maximum bzw. an 100). Nicht proportional und beim Neubau zu korrigieren: W06 `RayeCurtain` (Wurzel-Skalierung), `RayeWorld` Stimmen-Reihen (55 % + 45 % Versatz) und Nachbarn-Balken (60 % + Versatz).

## Runde 16 (23:45) – World 05: Kassette, Auswahl erklärt, End-Beat
- Kapitel 1: Punkte-Visualisierung unter dem Stern entfernt (Text bleibt), Legende wieder nur Punkt-und-Linie. Untertitel erklärt die Auswahl: von 158 Rückkehrern 33 gewählt = die längsten Pausen, die stärksten Rückkehrer und die jüngsten (Logik aus `build_world_data.py`: je Top 14 nach Pause, Top 14 nach Minuten, Top 10 der letzten 12 Monate, ohne Doppelte).
- Kapitel 2 neu als Kassette (Wahl Annika): Karte wählen, Kassette mit Handschrift-Label spielt 7 s; das Band wandert von der linken auf die rechte Spule, rechts liegt der Anteil aller Minuten des Songs bis zum gezeigten Monat (Spulenradius ∝ √Anteil, Flächenanteil). Lesbar als Form der Geschichte: Hit = rechte Spule füllt sich sofort, Slow burner = lange dünn, Long companion = gleichmäßig. „Rewind and play“, „Another song“, Legende zur rechten Spule.
- Kapitel 3: Karte zeigt „64 listens“ und einen Satz („In 38 different months between 2020 and 2026, never once in a top ten“); Felder Months/Years entfernt. Fehler behoben: „7 Jahre“ für 2020–2026 war die Zahl der Kalenderjahre inkl. beider Enden, nicht die Spanne.
- End-Beat jeder World (Beat mit Weiter-Button): volle Bildschirmhöhe statt 72 vh (`BeatScreen.svelte`, Klasse `end`).
- Kapitel 3 Karte: Satz klarer („Played in 38 separate months since 2020. March 2021 and March 2022 count as two.“), weil „38 months“ als Widerspruch zu 12 Monaten pro Jahr gelesen wurde.

## Runde 17 (23:50) – World 05: Kapitel 2 als Ratespiel
- Kassette verworfen (Annika). Parallel hatte eine zweite Sitzung um 23:28 Kapitel 2 zur Rangliste („months until its peak“) umgebaut; ersetzt durch ein Ratespiel, das zum „Meine Vermutung vs. Daten“-Prinzip der Beats passt.
- Kapitel 2: links ein Song (Cover, Titel, „Hear a bit“), rechts „How did my story with this song begin?“ mit drei Antworten (Love at first listen / Slow burners / Long companions). Nach dem Tipp: „Right./Not quite.“ + richtige Art, Anteil („46 % of my songs“) und ein Satz mit den Fakten (erste Wiedergabe, Peak-Monat bzw. Jahre). „Next song“ wechselt die Arten ab. Keine Diagramme, keine Legende.
- Kapitel 1: Legende entfernt (Beschriftung am Zeitstrahl reicht). Kapitel 3: Untertitel ohne „Monate“: „These 12 stayed the longest, each played at least 25 times.“
- Kapitel 3: Untertitel auf „Never in a monthly top ten, yet years in my life. Hover a sleeve to hear it.“ gekürzt.

## Runde 18 (00:05) – World 05: Auswahl vor dem Ratespiel
- Kapitel 2: erst Künstler:in wählen (12 Kreise), dann einen von bis zu 6 Songs, dann erscheint das Ratespiel an derselben Stelle. Nach der Auflösung „Another song by …“ / „Other artist“.
- Neue Datenquelle `src/lib/data/worlds/spark_picker.json` (privat, nicht in Git), erzeugt von `scripts/build_spark_picker.py <Export>`: Künstler:innen mit den meisten Minuten in Songs mit mind. 8 Listens und klarer Art (immediate/slow/lasting), mind. 4 Songs; je Künstler:in bis zu 6 Songs, mind. je Art der beste. Lokal 12 Künstler:innen, 72 Songs aus dem Export.
- Kapitel 3 Legende: „how often I played the song in total“.
- Klassenname `.pk` kollidierte mit altem CSS (Punkt in Kapitel 2) → `.pick`. Altes Dead-CSS weiter für die Aufräumrunde.
- `scripts/fetch_track_covers.py` holt jetzt auch Cover für die Ratespiel-Auswahl (`spark_picker.json`), alle Returning-Songs (Tracks, Invisible Favourites, Beispiele) und `month_top10.json`, soweit vorhanden.

## Runde 19 (23:55) – World 05: Top of the month, Kapitel 4
- Neues Kapitel 3 „Top of the month“ (Monatsauswahl Jan–Nov 2026, links Plätze 1–5, rechts 6–10 mit Cover, Balken, Minuten, Hover-Hörprobe; Balken im Jahresmaßstab, voller Balken = 292 min). Daten: `month_top10.json` aus `scripts/build_month_top10.py` (privat, nicht in Git).
- Invisible Favourites ist jetzt Kapitel 4; die doppelte Karte links entfällt, der gewählte Song steht unter dem Regal (Titel, Künstler, „heard from … until …“). Entry-Chips auf vier Kapitel erweitert.
