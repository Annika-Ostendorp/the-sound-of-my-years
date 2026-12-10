# Implementation Log – 10.12.2026

## Runde 20 (00:09–00:30) – World 05: Feinschliff nach Feedback
- Audio: `hoverPlay` stoppt beim Betreten einer neuen Zeile immer zuerst die laufende Vorschau (kein Weiterspielen mehr beim Wechsel).
- Kapitel 3 (Top of the month): Balken relativ zur Nummer 1 des Monats, Legende erklärt das; Zeilen blenden gestaffelt ein; Tags (new / back after N months / up from N …) und Comeback-Insights (Rückkehr nach Pause, Aufstieg auf Platz 1).
- Kapitel 4 (Invisible favourites): pro Song Plays je Jahr (`invisible_years.json`), "Most played in …"-Erkenntnis.
- Beat vor Kapitel 4 gekürzt (zwei Zeilen Frage, kurze Pointe).
- Neu: `scripts/build_invisible_years.py`, `scripts/build_invisible_detail.py`.

## Runde 21 (00:35) – Feedback Symbole / Card / Ratespiel
- Kapitel 3: Einleitung auf eine Zeile gekürzt ("10 of 86 songs … came back"); Texte wie "back after 6 months" durch Symbole ersetzt (Stern = neu, Pfeil-Kreis = zurück nach Pause mit Monatszahl, Dreieck hoch/runter mit Platzzahl, Strich = gleich); Symbole und Minuten größer; Legende mit allen Symbolen.
- Kapitel 4: Jahres-Diagramm (und der "Scheinwerfer", der Peak-Balken) entfernt, Card links mit Cover, Titel, Vorschau, Listens und Zeitraum wieder da.
- Kapitel 2 (Ratespiel): Cover links deutlich größer.

## Runde 22 (00:32)
- Kapitel 2: Untertitel erklärt die Auswahl (die 12 meistgehörten Artists, danach ein Song).
- Kapitel 3 (parallel): Erklärsatz vor der Monatswahl entfernt, Pills größer; Symbole nur noch für neu und zurück nach Pause; Legende erst nach Monatswahl.
- Kapitel 4: Untertitel nennt die Auswahlregel (25+ Listens, 16+ Monate, 3+ Jahre, nie in einer Monats-Top-Ten; die zwölf mit den meisten Monaten).

## Runde 23 (09:00)
- Kapitel 2: Julien Bam aus der Artist-Auswahl genommen (Komponente filtert; `build_spark_picker.py --exclude`, Standard "Julien Bam", füllt auf zwölf auf). Untertitel präzisiert ("since 2018", "music artists").
- Kapitel 4: Untertitel nennt nur noch die Jahre (25+ Listens, mindestens drei Jahre, nie in einer Monats-Top-Ten).

## Runde 23 (09:10)
- Kapitel 2: Julien Bam aus der Artist-Auswahl (UI-Filter + `--exclude` im Skript, danach 12 Artists), Untertitel "since 2018 … music artists", Artist-Cover größer, "fit none" entfernt, "peak" durch "busiest month" ersetzt.
- Kapitel 4: Untertitel nur noch mit Jahren (3+ Jahre), eine Zeile.
- Entry World 05: Plattenkisten-Grafik höher, überdeckt die Headline nicht mehr. Kapitel 1: Zeilenumbruch vor "Dig through".

## Runde 24 (09:25)
- Kapitel 3: Symbole, Symbol-Legende und Zähler im Monatskopf entfernt. Stattdessen eine Zeile unter der Liste: "Back this month: Titel (away N months)" – nur bei Monaten mit Comebacks.
- Kapitel 2: "busiest month" erklärt als Monat mit den meisten gehörten Minuten ("the month I listened to it most").
- Kapitel 2: Texte vereinfacht ('I played it most …'); Kapitel 4: 'stayed the longest'.

## Runde 25 (09:40)
- Kapitel 3: "Back this month" als Karten (Cover, Titel, Artist, "away N months") statt Textzeile.
- Beat vor Kapitel 4: "But how often …".
- Audio: `SongPreview` stoppt die laufende Probe, sobald sich der Song im Button ändert (Ratespiel/Crate) – vorher lief der alte Song weiter.
- Spotify-Player (eingeklappt): 80×80 statt 58×58, damit das Cover vollständig und mittig zu sehen ist.
- Kapitel 3: November vorausgewählt (keine leere Fläche), Abstände verkleinert – Liste, Karten und Legende passen in ein Fenster (956 px Höhe).
