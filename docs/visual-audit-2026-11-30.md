# Visual-Audit: Passt die Darstellung zur Datenform? (Stand 30.11.2026)

Gelesen wurden Portal, alle 8 Welten und deren Datenquellen. Pro Kapitel steht: Frage, Datenform, aktuelle Darstellung, Urteil und, wo nötig, Alternativen mit Musik-Bezug.

**Urteil:** ● stark (Form trägt die Aussage) · ◐ gut, mit Feinschliff · ○ überarbeiten (Motiv ist größer als die Aussage oder Lesbarkeit leidet).

## 0 · Querschnitt (gilt für mehrere Welten)

1. **Der rote Faden bricht am Ende.** Das Portal stellt vier Annahmen: Hörgewohnheiten, Rückkehrer, RAYE als Konstante, Tage die gleich klingen. Welt 08 prüft aber drei andere Vermutungen (RAYE Top 3, mehr Musik bei Tageslicht, RAYE-Anteil gewachsen). Die Auflösung sollte die vier Portal-Annahmen stempeln, das schließt die Geschichte.
2. **Dekorative Pseudo-Daten im Portal.** Die kleinen Wellenbalken auf den Fragment-Karten kommen aus `waveBars(seed)`, sie sind Zufall und keine Messwerte. Bei einem Datenprojekt sollte jede Form echte Daten tragen oder klar Dekor sein.
3. **Zu viel Kulisse auf Kosten der Lesbarkeit.** Das gilt vor allem für Welt 04 (DJ-Pult, Pads, Phasenmeter) und Welt 07 (Radio). Lesbarkeit sollte mit einer Person getestet werden, die die Seite noch nie gesehen hat (5-Sekunden-Test: "Was zeigt dieses Kapitel?").
4. **Interaktion uneinheitlich:** mal Hover, mal Klick, mal Ziehen. Einheitliche Regel: Hover = Vorschau, Klick = festhalten, Tastatur immer möglich.
5. **Technik offen:** echter `vite build`, Mobil-Layout, kleine Fenster (bei 1440×900 sind einige Kapitel zu hoch), Schrift Mansalva im Build, Bildrechte (RAYE-Fotos/Video).

## 1 · Portal: Fragmente meiner Erinnerung

| Teil | Daten | Darstellung heute | Urteil |
|---|---|---|---|
| 4 Annahmen (Texte) | keine Daten, nur Hypothesen | große Serifen-Zitate, Skizzen (Strahlenkranz mit ?, RAYE-Platte mit Nachbarn, Rückkehrer-Kacheln, Zwillingstage) | ● |
| 7 Fragment-Karten 2018–2026 | erster Stream, Gewohnheit 2020, RAYE erste Wiedergabe 2021, Song des Jahres 2022, 2 Comebacks, Berlin-Konzert 2026 | Glaskarten mit Cover, Jahr, Label, Wellenbalken | ○ |

**Problem:** Die Fragmente sind schön, aber (a) die Jahreszahl ist nur Text, es gibt keine spürbare Zeitachse, (b) die Wellenbalken sind Zufall, (c) die Karten verweisen nicht auf die Welt, in der sie später aufgelöst werden.

**Alternativen:**
- **A · Fotostreifen und Fundstücke:** Jedes Fragment ist ein Gegenstand aus einer Schublade (Polaroid mit Cover, Konzertticket, Kassettenlabel, Setlist-Zettel, Plattenhülle). Die Jahreszahl steht handgeschrieben darauf. Passt zur Setlist in Welt 08 und zum Ticket-Look in Welt 06.
- **B · Zeitachse als Spulband:** Ein Tonband läuft durch den Tunnel, 2018 bis 2026, die Fragmente hängen daran wie Notizzettel. Die Bandlänge zwischen den Zetteln entspricht der echten Zeit (Lücken sichtbar, z. B. die drei Jahre Pause eines Comebacks).
- Für beide: Wellenbalken durch echte Daten ersetzen (z. B. Minuten des jeweiligen Jahres) oder entfernen.

## 2 · Welt 02 · Rhythm of My Day

| Kapitel | Frage | Datenform | Darstellung heute | Urteil |
|---|---|---|---|---|
| 1 Listening clock | Wann am Tag höre ich? | Zyklus (24 h) | Radiale Waveform-Uhr, AM/PM getrennt, im Studio-Rahmen | ◐ |
| 2 My guess vs. the data | Was erinnere ich vs. was sagen die Daten? | Anteile je Tagesabschnitt | Skizzierte Blöcke, Schätzung dann Daten | ● |
| 3 Fingerprint | Welche Wochentage klingen gleich? | 7 × 24 Profile, Korrelation | Sieben Arenen, Tourbus, Setlist-Zettel | ◐ |
| 4 Seasons | Klingt mein Tag im Winter anders? | 4 Jahreszeiten × 24 h, 12 Monate | Drehknopf, 24 Balken, 12 Pads | ◐ |
| 5 Skips | Wann bin ich ungeduldig, was überspringe ich und höre trotzdem? | Anteil je Stunde, 8 Songs | Zerkratzte Platte plus Balken, Cover-Flow | ◐ |

**Feinschliff:** Kapitel 1 trennt AM/PM, dabei ist der Zyklus das Interessante: ein 24-Stunden-Ring (mit Tag/Nacht-Verlauf) würde den Übergang 23→0 zeigen. Kapitel 3: gestrichelte "Geister"-Umrisse wirken unruhig, besser nur beim Hover. Kapitel 5: Balken unter der Platte doppeln die Sektoren, einen der beiden Wege streichen oder die Balken zur Beschriftung der Sektoren machen. Kapitel 4 hat zwei Metaphern (Knopf und Pads), hier wäre ein klarerer Link zwischen Knopf-Stellung und Monats-Pads gut.

## 3 · Welt 03 · Gravity of Music

| Kapitel | Frage | Datenform | Darstellung heute | Urteil |
|---|---|---|---|---|
| 1 Mixing desk | Wer war diesen Monat am lautesten? | Rangfolge über 11 Monate | Mischpult, 8 Kanäle, Fader, Jog-Rad | ● |
| 2 Musical neighbours | Welche Künstler reisen zusammen? | Netzwerk, Stärke = gemeinsame Sessions | Amp mit 5 Buchsen, Kabel, Pedale | ○ |
| 3 Discovery vs. comfort | Neu oder vertraut? | Anteil neu/bekannt pro Monat | Spektrumanalyzer | ● |

**Kapitel 2:** Der Amp ist stimmig, zeigt aber nur 5 Nachbarn und eine Ebene. Die Daten haben mehr: `connections` (35 Kanten) und Nachbarn von Nachbarn. Alternativen: **A** ein Patchfeld/Patchbay mit 10 Buchsen, Kabel zwischen beliebigen Buchsen, Stärke als Kabeldicke, Klick auf ein Kabel zeigt die Sessions. **B** Bühnenplan: Künstler als Instrumente/Verstärker auf einer Bühne, Kabel verbinden sie zu einem echten Netzwerk.

## 4 · Welt 04 · Eras

| Kapitel | Frage | Datenform | Darstellung heute | Urteil |
|---|---|---|---|---|
| 1 Record of my years | Wandelt sich mein Geschmack langsam oder in Phasen? | Zeitverlauf, 8 Phasen | Vinyl mit 8 Kapiteln | ◐ |
| 2 Two decks | Wen ließ ich zurück, wer zog ein? | Vergleich zweier Phasen (Mengen A/B) | DJ-Pult mit zwei Decks, Crossfader, Mixer | ○ |
| 3 Musical déjà vu | Gab es einen Tag, der klang wie heute? | Ähnlichkeit Tag zu Tag, 24-Stunden-Raster | 24 Pads je Tag, Phasenmeter | ○ |

**Hauptsorge:** Kapitel 2 und 3 sind visuell dicht. Die Aussage ("Wer ist neu, wer ist weg, wer bleibt?") ginge auch mit einer ruhigen Form. Alternativen für Kapitel 2: **A** zwei Plattentaschen nebeneinander, Künstler wandern wie DJ-Samples zwischen den Seiten. **B** Setlist-Wechsel: zwei Setlists, gestrichene, neue und gleichgebliebene Künstler farbig markiert. Kapitel 3: **A** zwei Spektrogramme (Tag damals, Tag heute) direkt übereinander, Ähnlichkeit als Linie dazwischen. **B** Tonband-Collage: der ähnlichste Tag als Kassettenlabel mit Datum.

## 5 · Welt 05 · Returning

| Kapitel | Frage | Datenform | Darstellung heute | Urteil |
|---|---|---|---|---|
| 1 Jukebox | Welche Songs verschwanden und kamen zurück? | Lücken in Jahren, 12 Rückkehrer | Jukebox mit Auswahlstreifen, Mechanik | ● |
| 2 First spark | Hit sofort oder Wachstum? | Verlauf der ersten Wochen | Hitparaden-Blatt mit Verläufen | ◐ |
| 3 Invisible favourites | Welche Songs blieben jahrelang ohne Hit? | Wiedergaben je Jahr | Plattenhüllen mit Breite = Anzahl | ◐ |

Hier trägt die Form die Daten gut. Prüfen: ob die Hit-Lücke in Kapitel 1 ohne Erklärung lesbar ist.

## 6 · Welt 06 · RAYE

| Kapitel | Frage | Datenform | Darstellung heute | Urteil |
|---|---|---|---|---|
| 1 Rain under the cloud | Wann wurde RAYE meine Künstlerin? | Monatsminuten über 66 Monate, Alben | Regenwolke, Tropfen = Monate, Bühne mit Alben | ● |
| 2 Rewind | Was tut mein Hören rund um das Konzert? | 29 Tage, Ticket-Daten | Tickets, Videorecorder, Balken | ● |
| 3 Viewfinder | Was zeigen die Daten und was kann nur ich erzählen? | Wochen Dez–Feb, Erinnerungstext | Kamera, Filmstreifen | ◐ |
| 4 The tapes | Welche Songs am meisten, wer läuft daneben? | Rangfolge, Sessions-Nachbarn | Kassettenliste, Regal | ◐ |

**Offen:** Kapitel 3 zeigt noch den Platzhalter "Add your own words here". Bildrechte für Foto/Video klären. Sonst der stärkste Teil.

## 7 · Welt 07 · Rabbit Hole

| Kapitel | Frage | Datenform | Darstellung heute | Urteil |
|---|---|---|---|---|
| 1 Tune in to a session | Wie führt ein Song zum nächsten? | Pfade/Netzwerk (Übergänge) | Retro-Radio, Skala, Spirale als Rabbit Hole | ◐ |
| 2 The session desk | Wie sieht eine typische Session aus? | 5 Muster × Verteilungen | On-Air-Pult, LED-Charts | ◐ |

Die Kernaussage ist ein Pfad. Ein echter Pfad (Song → Song → Song, mit Abzweigungen) würde das Rabbit-Hole stärker zeigen als das Radio-Skalen-Bild. Alternative: **A** Plattenkoffer-Stapel, der nach unten wächst, jede Platte ein Schritt. **B** Kassetten-Mixtape-Kette mit Abzweigungen.

## 8 · Welt 08 · Expectation vs. Reality

| Kapitel | Frage | Datenform | Darstellung heute | Urteil |
|---|---|---|---|---|
| 1 Guess, then look | Hatte ich recht? | 3 Hypothesen mit Ergebnis | Handschriftliche Setlist am Bühnenboden, Stempel | ◐ |

**Zu dünn und nicht verbunden** (siehe Querschnitt 1). Vorschlag: 7 bis 11 Zeilen, nämlich die vier Annahmen aus dem Portal plus die drei bisherigen, jede mit Stempel und Zahl, am Ende ein Gesamtstand ("5 von 7 bestätigt"). Die Setlist-Idee passt dazu gut.

## Empfohlene Reihenfolge

1. **Portal-Fragmente** (Einstieg, prägt den ersten Eindruck, plus echte Daten statt Zufall)
2. **Welt 08** (Auflösung der Portal-Annahmen, schließt die Geschichte)
3. **Welt 04 Kapitel 2 und 3** (Lesbarkeit)
4. **Welt 03 Kapitel 2** (reichere Netzwerk-Darstellung)
5. **Welt 07 Kapitel 1** (echter Pfad)
6. **Feinschliff Welt 02**, Welt 05, Welt 06 Kapitel 3
7. **Technik-Runde:** Build, Mobil, Fenstergrößen, Rechte

Vor jedem größeren Umbau frage ich dich nach Referenzfotos, wenn ich sie brauche.
