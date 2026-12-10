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

## Runde 26 (10:30) – World 06 (RAYE) umgebaut
- Analyse zuerst (Wiederholungen, Widersprüche), dann Umbau.
- Intro (`RayeReveal`): Gesamtdauer ca. 6,5 s → ca. 3,4 s (Buchstaben 0,22 s Abstand).
- World Entry: neue Grafik – ihre Monatsminuten seit 2023 als Balken über einer Glühbirnenreihe (linear skaliert); Titel kürzer ("More than a statistic.").
- Kapitelköpfe auf den Stil von World 05 (zentriert, Untertitel, kein "THE QUESTION"/"How to read this").
- Kapitel 1: Hinweiszeilen unter den Balken entfernt, Sub-Zeile nur noch bei Release / nur Singles; Hope-Release zeigt "instant favourite" mit den Minuten des Monats; Lücke vor den Alben als "Only a few singles" erklärt.
- Kapitel 2: Tickets groß und untereinander, nach der Auswahl klein oben in einer Reihe; Step-Zeile entfernt; Beat davor: Minuten vor/nach Berlin (223 vs. 77).
- Kapitel 3: nur noch Erinnerung + zwei Filmbilder (Jan 2026: 7 %, Mär 2026: 45 %), Wochenbalken entfernt.
- Kapitel 4: Rangfolge nach Minuten (große Zahl), Plays klein; Balkenbreite proportional; "First heard" als Satz; Regal: Spinenhöhe proportional zu den Sessions, "chance"-Angabe nur als Tooltip.

## Runde 27 (10:10) – World 06, Rückmeldung zu Kapitel 1–4
- Kapitel 1: Beschriftung unter den Covern auf Name + Minuten gekürzt; neue Legende (Blues / Symphony / Hope / Singles) mit Hinweis "Bar colour = the release I played most that month"; Monatslabel steht immer in einer Zeile (`nowrap`).
- Kapitel 2: Ticket "RAYE" ohne "my own memory", größeres Porträt (`berlin-portrait.jpg`, Ausschnitt aus dem eigenen Konzertfoto) im Kreis; Clip-Längen ("100 s") entfernt; Videountertitel korrigiert (Superbloom: Escapism., Tour: erst "Where Is My Husband!", dann Nightclub-Section); alle Note-Buttons in der RAYE-World entfernt; Balkenvergleich ersetzt durch zwei proportionale Balken "14 days before / 14 days after" mit Minuten; Beat-Text "So when did it really begin?" ersetzt.
- Kapitel 3: Filmstreifen und Zusatztext entfernt, Fokus auf den eigenen Text zum Konzert (größere Schrift); Untertitel kürzer.
- Kapitel 4: Regalbeschriftung unter den Buchrücken (nicht mehr abgeschnitten), Reiter "First heard" wieder da; Untertitel erklärt nur noch "nach Minuten, nicht Plays".
- Fix: zwei Svelte-Syntaxfehler aus dem Umbau (`{@const}` mit mehreren Variablen, überzähliges `</div>`).

## Runde 28 (10:45) – World 06, Gesamtprüfung
- Kapitel 1: Balken jetzt pro Monat nach Release gestapelt (Blues, Symphony, Hope, EPs & Mini-Alben, Singles & Features); Cover-Beschriftung mit Farbpunkt; Pins an der Zeitachse mit vollen Albumnamen; Legende nur noch "Bar colours match the covers above" (Untertitel erklärt den Rest).
- Kapitel 2: Erkenntniszeile unter den Vorher/Nachher-Balken (Anteil vor der Show; Symphony: Monate zwischen Release und erstem Hören); doppelte Schrittzeile "2 Watch the tape …" entfernt (stand schon im Untertitel).
- Beat vor Kapitel 3: statt der schon gezeigten 223/77 min jetzt "Minuten am Konzerttag selbst" (0 min) – führt zu "A night the data cannot see".
- Kapitel 4: Reiter "Features" mit Minuten als große Zahl, "(feat. …)" im Titel entfernt; "First heard" mit Satz "4 years and 9 months before …".
- Titelschreibweise: "WHERE IS MY HUSBAND!" wie in den Daten.
- Kapitelpillen: eigene Weltfarbe (`--wa:#F25C6E`), vorher Standard-Pfirsich wie World 02.

## Runde 29 (11:50) – World 06, Rückmeldung 11:36
- Tickets: Untertitel unter dem Player nur noch bei Videos, nicht bei Fotos.
- Kapitel 1: ruhiger – nur die drei Alben plus Kachel "Everything else" (EPs, singles & features) in der Cover-Reihe; Balken in vier Farben passend zu den Kacheln; Legende entfällt; Pin "Hooked by My 21st Century Blues" (Juni 2024) und Hope-Release.
- Player: Vorschaubilder `cover`, OSD-Anzeige oben rechts, Kassettenfenster zeigt das Etikett vollständig.
- Kapitel 2/Berlin: Konzert "This Tour May Contain New Music" kündigte "This Music May Contain Hope" an → 1.069 min im Release-Monat (März).
- Kapitel 4: Regal-Buchrücken farbig mit Künstlernamen darauf, Sessions darunter; "First heard" mit Zeitleiste (erster Song Jun 2021, erster großer Monat, Takeover Mär 2026).
- World Entry: Pille/Eyebrow in Weltfarbe (Rot), Hörprobe "Winter Woman."
- Fix: `hopeMar` wurde vor `ax` benutzt (Initialisierungsfehler) – nach `ax` verschoben.

## Runde 30 (12:10) – World 06, Rückmeldung 11:51
- Kapitel 1: Balkenleiste ersetzt durch Monatsraster (Jahre × Monate): wählbar per Klick/Hover/Pfeiltasten, Helligkeit = Minuten, ★ Release-Monat, ◆ Monat des Einstiegs; eine Farbe statt Release-Farben, Legende nur eine Zeile. Cover-Reihe kleiner (max 14 rem), "Everything else" als 2×2-Kachel mit den kleinen Covern (Second, Side Tape, Euphoric Sad Songs, Live at Montreux). Sub-Zeile einzeilig; fehlendes Leerzeichen behoben. Untertitel angepasst ("Each square …").
- Kapitel 2: Videountertitel nur noch Titel (ohne Ort/Tour); Berlin-Karte kürzer (14-Tage-Vergleich als "3×", ein Satz zum neuen Album mit 1.069 min); Symphony-Karte mit Monat+Jahr in einer Zeile und Gesamtminuten (1.050).
- Kapitel 4: Regal wieder schwarz mit Namen auf den Rücken (voll lesbar); "First heard" ohne Diagramm (war redundant zu Kapitel 1), nur Satz zur Zeitspanne.

## Runde 31 – World 06 (RAYE) Feinschliff + World 05 Ratespiel

- W06 Kapitel 1: Die Monatsraster-Version wurde durch einen Flächen-Chart der Monatsminuten mit Scrubber ersetzt (Cover als Release-Marker, Label "I fell for her", Play-Button). Das Hope-Cover hatte ein goldenes Leuchten und goldene Minuten – entfernt, alle Minutenzahlen sind jetzt gleich gestaltet. Der Titel "THIS MUSIC MAY CONTAIN HOPE" bricht nicht mehr um (nowrap, etwas kleinere Schrift) und steht überall in Großbuchstaben.
- W06 Berlin-Karte: Folge der Albumankündigung ergänzt (1.069 min im März, 1.027 min im April).
- W06 Regal (Kapitel 4): Namen auf einer Höhe am Fuß der Rücken, mehr Abstand.
- W06 Schlussbeat führt zu World 07 ("But how does one song turn into hours?").
- W05 Ratespiel "Three kinds of songs": Regeltexte der drei Optionen vereinfacht (z. B. "Played 3+ times in the week I found it, and most in the first two months.") und Hinweis ergänzt: "One label per song: anything played in four or more years counts as a long companion, even if it started with a bang."

## Runde 32 – World 06 Kapitel 1 neu: Kopfhörer als Messgerät
- Kapitel 1 zeigt keine Balken/Flächen mehr: Zwei Hörmuscheln füllen sich mit dem RAYE-Anteil am Monat (nach Alben gefärbt). Zeitregler/Play wandern durch die Monate, die Legende mit Covern zählt die bis dahin gespielten Minuten. Startmonat ist März 2026 (Höhepunkt).
- Welt-Eingang zeigt dasselbe Motiv (Kopfhörer, Füllung animiert).
- Ratespiel W05: Zusatzzeile "One label per song…" entfernt.
- Symphony-Karte: Studio- und Live-Album zusammen (gleiche Musik), Minuten pro Jahr seit der Entdeckung.

## Runde 33 – W06 Kapitel 1 "The piles", Symphony-Karte ruhiger, W05 Titel
- W06 Kapitel 1 (neu, kein Regler): Plattenstapel (`RayeStacks.svelte`). Jede Platte = 100 Minuten RAYE, ein Stapel pro Album plus "Everything else". Die Stapel bauen sich beim Scrollen von links nach rechts auf (Reihenfolge nach Erscheinungsdatum); Cover, Name und Minuten erscheinen unter dem Stapel. Kapitel-Titel/Chip: "The piles". Der Kopfhörer (`RayeHeadphones.svelte`) und der Kreis-Chart sind verworfen; die Datei ist nicht mehr eingebunden und kann beim Cleanup gelöscht werden.
- Welt-Eingang W06: dieselben Stapel als kleine Endlosschleife (`RayeStacks demo`).
- Blues+Symphony-Karte: Balken und "30 of 30 months" entfernt; ein ruhiger Satz mit den Minuten (erste sieben Monate ab Juni 2024, 2025, 2026 bisher) plus "3,112 min since I found them".
- W05 Kapitel 2: Titel/Untertitel passen jetzt zu drei Optionen (Love at first listen / Grew on me / Late bloomer, nur nach Zeit bis zum Gipfelmonat, damit sich die Optionen nicht überschneiden). Ein Klick auf einen Song startet die Hörprobe sofort.

## Runde 34 – W06 Kapitel 1 "The walls" (Treemap), Symphony-Karte mit Covern
- Kapitel 1: zwei Kachelwände (`RayeWall.svelte`, Treemap): Mai 2024 ("before I found her") gegen März 2026 ("her biggest month"). Fläche = Anteil an allen Minuten des Monats (Top-15-Künstler aus eras.json + "Everyone else"). In RAYEs Kachel liegen ihre Alben als Unterkacheln (Fläche = Minuten im Monat). Interaktion: Hover/Fokus/Tippen auf eine Kachel markiert denselben Künstler in beiden Wänden, darunter steht "x of every 100 minutes → y of every 100"; Hover auf ein Album zeigt dessen Minuten in beiden Monaten. Kein Regler. Kapitel-Titel/Chip: "The walls".
- Welt-Eingang: `RayeWallDemo.svelte` (RAYEs Kachel wächst in der Schleife von fast nichts auf fast die Hälfte).
- Blues+Symphony-Karte: beide Cover mit Minuten (Studio + Live) und ein Satz zur Entwicklung seit Juni 2024.
- Verworfen und nicht mehr eingebunden: `RayeStacks.svelte`, `RayeHeadphones.svelte` (können beim Cleanup gelöscht werden).

## Runde 35 – W06 Kapitel 1 "The stairs" (Treppe aus dem Dunkeln ins Licht)
- Kachelwand verworfen (unübersichtlich, die Welt handelt nur von RAYE). Neu: Treppe (`RayeStairs.svelte` = Szene, `RayeCurtain.svelte` = Karten und Navigation). Fünf Stufen, die man per Klick ("Climb the first step" / "Next step"), Zurück-Pfeil, Stufenpunkten oder Pfeiltasten besteigt. Es ist anfangs dunkel; mit jeder Stufe wird es heller, die Tür oben öffnet sich auf der letzten Stufe.
- Stufen: Until May 2024 (74 min in drei Jahren) → June 2024 (451 min, davon 315 My 21st Century Blues) → Live (1.050 min Symphony) → Everything else (2.939 min) → March 2026 / THIS MUSIC MAY CONTAIN HOPE (4.175 min; im März 45 von 100 Minuten RAYE). Daten stehen als Karten seitlich der Stufen (immer nur die aktuelle und die vorherige), erreichte Stufen zeigen Monat und Cover.
- Letzte Stufe: Tür offen, Hope-Cover groß, dazu die Besetzung des Albums: Big band, London Symphony Orchestra, Gospel singers (laut Albumkritiken u. a. Ticketmaster UK, BBC, Slant: "gospel singers, a big band and the London Symphony Orchestra").
- Welt-Eingang: dieselbe Treppe als Endlosschleife (`RayeWallDemo.svelte`).
- Blues/Symphony-Karte im Videoplayer: Cover Studio + Live ohne einzelne Minuten, eine Gesamtzahl (3.112 min) und der Satz zu den Jahren, damit die Zahlen nicht mehr verwirren (vorher: Minuten pro Cover = gesamt je Album, Fließtext = beide Alben zusammen pro Jahr).
- Verworfen/ungenutzt (Cleanup): `RayeWall.svelte`, `RayeStacks.svelte`, `RayeHeadphones.svelte`.

## Runde 35 – W06 Kapitel 1 "The stairs" als Three.js-Scrollytelling (`RayeJourney.svelte`)
- Das Kapitel ist jetzt eine gepinnte Scroll-Reise (ca. 10 Bildschirmhöhen, Three.js + GSAP ScrollTrigger, `scrub: 1`), vollständig aus Three.js-Geometrie gebaut; nur das Cover `public/raye/cover-hope.jpg` ist eine lokale Datei.
- Phase 1 Treppe: Kamera steigt Stufe für Stufe zur Tür, Stufenkanten und Lampen leuchten nacheinander auf, Lichtstrahlen aus der Tür nehmen zu. Vier Karten links/rechts (alle Zahlen aus raye.json): Before Jun 2024 (74 min), Jun 2024 (451 min), 2025 (1.812 min, 3 von 100), Dez 2025 bis Feb 2026 (555 min).
- Phase 2: Tür schwingt auf, Kamera fährt hindurch, Whiteout, Titel "THIS MUSIC MAY CONTAIN HOPE" mit Datum 27 March 2026 im Licht.
- Phase 3: heller Raum, Album (Cover + goldene Schallplatte) schwebt, vier Instrumente (Trompete, Geige, Klaviertasten, Kontrabass) kreisen; die Kamera fliegt von Instrument zu Instrument, dazu Karten mit meinen Zahlen: Album 4.175 min, The WhatsApp Shakespeare. (443 min, Big Band), Click Clack Symphony. (460 min, London Symphony Orchestra/Hans Zimmer), I Will Overcome. (599 min, französisches Chanson), Winter Woman. (486 min).
- Quellen für die Instrumenten-Aussagen: Ticketmaster-Review (Gospelchor, Big Band, London Symphony Orchestra), Slant (Hans Zimmer, LSO, "I Will Overcome" als Chanson), Cornell Sun (Big-Band-Wechsel am Ende von "The WhatsApp Shakespeare").
- Punkte rechts springen zur jeweiligen Station. Sticky braucht `overflow: clip` am Elternelement (`.tw-sec:has(.jr)`).
- Eingang W06: `RayeDoorDemo.svelte` (Treppe leuchtet in der Schleife auf, Tür wird heller).
- Verworfen: RayeStacks, RayeHeadphones, RayeWall, RayeWallDemo, RayeStairs (CSS-Variante der Parallelsession) – beim Cleanup löschen.

## Runde 35 – W06 Kapitel 1 "The stairs" als 2.5D-Scrollytelling (`RayeStairs.svelte`)
- Kachelwände verworfen (zu unübersichtlich, die Welt handelt nur von RAYE). Neu: pinnierte Scroll-Reise (GSAP ScrollTrigger, scrub) mit CSS-3D-Perspektive, ohne Three.js.
- Phase 1: Blick frontal eine Treppe hoch zur geschlossenen Tür (Stufen als CSS-3D-Ebenen, Seitenwände); die Kamera steigt Stufe für Stufe. Links/rechts der Stufen erscheinen nacheinander die Karten (Davor 74 min, Jun 2024 451 min, Symphony, Everything else, 2025). Mit jeder Stufe wird es heller (Licht aus dem Türspalt, Stufen und Wände färben sich warm).
- Phase 2: Tür schwingt auf, die Szene zoomt in die Tür, Whiteout, Titel THIS MUSIC MAY CONTAIN HOPE.
- Phase 3: Album im Zentrum, sechs Instrumente (Trompete, Posaune, Geige, Kontrabass, Saxofon, Snare) kreisen in einer Ellipse (hinten kleiner und hinter dem Cover). Darunter pro Scrollabschnitt ein Song (WhatsApp Shakespeare mit Big Band, Click Clack Symphony mit Orchester, I Will Overcome, Winter Woman); die passenden Instrumente leuchten auf. Quelle für Big Band, Gospelchor und London Symphony Orchestra: Rezensionen von Ticketmaster UK, Slant, Rolling Stone UK.
- Welt-Eingang: `RayeWallDemo.svelte` zeigt jetzt eine kleine Treppe mit Tür, deren Licht in der Schleife heller wird.
- Blues+Symphony-Karte: Cover Studio + Live, eine gemeinsame Zahl (3.112 min) statt zweier Einzelzahlen; der Satz mit den Jahren nennt dieselbe Summe aufgeteilt.
- Nicht eingebunden (parallel entstanden, können beim Cleanup gelöscht werden): `RayeClimb.svelte` (2D-Seitenansicht), `RayeJourney.svelte` (Three.js), `RayeWall.svelte`, `RayeStacks.svelte`, `RayeHeadphones.svelte`.

## Runde 36 – Welt 06, Kapitel 1: Treppe finalisiert
- Tuer/Welt-Phase: Weiss-Overlay entfernt, stattdessen warmes Gold-Leuchten; Welt-Hintergrund in Burgund (Designfarben der Welt).
- Instrumente komplett entfernt (Orbit, rAF-Timer, Song-Stops).
- Neu: Album-Wirkung seit Release (27.3.2026): Cover + Balken pro Monat (Album gold, Rest von RAYE rot), Anteil in %, gestrichelte Linie = Durchschnitt 2025 (151 min/Monat), Zaehler mit kumulierten Album-Minuten.
- Harter Schnitt Titel -> Treppe: Stage-Hintergrund = Sektionsfarbe, Top-Fade (0-7 % Scroll) und Bottom-Fade am Ende.
- Treppendaten vereinheitlicht: eine Metrik (Minuten pro Monat), eine grosse Zahl, ein proportionaler Balken, gleiche Skala je Stufe.
- Geprueft: Svelte-Compile, Playwright-Sweep (keine Page-Errors). Nicht geprueft: Safari/Firefox, Trackpad-Gefuehl, echte Spotify-Covers.

## Runde 37 – Welt 06, Kapitel 1: Treppe, Feedback 13:54
- Info zur Stufe ist jetzt eine 2D-Ebene links (nicht mehr in 3D, steckt nicht mehr in den Stufen). Pro Stufe: Minuten pro Monat, Balken, und die Alben/EPs, die ich in dem Zeitraum gehoert habe (Cover + Minuten; EPs aus "other" herausgerechnet, nichts doppelt gezaehlt), dazu Ereignisse (Superbloom, Berlin-Konzert).
- Seitenwaende entfernt, Treppe breiter (72svh), Tuer-Innenseite in Gold statt fast weiss.
- Titel: dunkler Scrim hinter dem Titel, Tuer-Glow reduziert, Textschatten.
- Harter Cut: Stage-Hintergrund transparent, oben per Mask weich ausgeblendet, unten ebenso. Das Kapitel-Glow laeuft dadurch durch.
- Zeit-Legende unten, laeuft die ganze Reise mit: alle 66 Monate als Verlauf, aktueller Zeitraum markiert, Chips springen per Klick zur Stufe bzw. zum Album.
- Musik je Stufe (nur wenn Sound an, 30-s-Vorschau, Loop): Flip A Switch / Escapism / Shhh. ACHTUNG: pro Zeitraum ist die Songwahl redaktionell (keine Track-pro-Monat-Daten im Export), siehe offene Punkte.
- Album-Teil interaktiv: Hover/Klick/Tastatur auf Monat zeigt Aufschluesselung (Album / aeltere Alben / andere Songs), Albumsongs anklickbar (Vorschau).

## Runde 38 – Welt 06, Kapitel 1: ruhiger (Feedback 14:03)
- Stufenkarten klein (ca. 21vw) und je Stufe nur noch: Zeitraum, eine Zahl, Balken, EIN Hero (meistgehoertes Album mit Cover) und ggf. ein Ereignis. Karten wechseln die Seite (links/rechts) pro Stufe. Albumliste entfernt.
- Albumseite aufgeraeumt: keine Zahlen ueber den Balken, keine Prozentzeile, keine Legendenzeile, keine Minuten in der Songliste. Roter Anteil gedimmt, Gold = Album steht in der Ueberschrift. Standardzeile: "Mar 2026: 45 of every 100 minutes I listened were RAYE." Beim Hover/Klick auf einen Monat: Gesamtminuten + davon Album.

## Runde 39 – Welt 06, Kapitel 1: Namen und Songversion (Feedback 14:06)
- Albumnamen jetzt voll ausgeschrieben (My 21st Century Blues / Symphony, This Music May Contain Hope), "Live album" entfernt; Rest heisst "Singles & features".
- Ursache Sped-Up: fuer "Flip A Switch." gibt es in previews_all.json nur die Sped-Up-Vorschau. Vorschau wird jetzt nur genutzt, wenn der Titel keine Sped-Up/Live/Remix-Version ist. Stufe "I found her" spielt stattdessen "Oscar Winning Tears." (Songwahl bleibt redaktionell, keine Track-pro-Monat-Daten).

## Runde 40 – Welt 06 final: Monate, Legende, Kapitel 3 entfernt (Feedback 14:12)
- Treppe laeuft jetzt wirklich Monat fuer Monat (Jun 2021 bis Feb 2026, gleiche Monate wie die Balken der Zeit-Legende unten; die stillen Monate vor dem Entdecken laufen schneller durch). Karte pro Monat: Monatsname, Minuten, Balken (gleiche Skala wie die Legende), "Most played this month" mit Cover/Name/Minuten, ggf. Ereignis (Fund-Monat, Superbloom, Berlin). Karte wechselt die Seite je Phase (Zeitraum), nicht je Monat, damit nichts flackert.
- Legende unten: Cursor markiert genau den aktuellen Monat; Chips (Zeitraeume) springen zum ersten Monat des Zeitraums; im Albumteil sind die gezeigten Monate markiert.
- Albumseite: Songliste entfernt; Legende (this album / everything else of hers) wieder da; "2025 average" ausserhalb des Plots; mehr Platz rechts.
- Kapitel "The viewfinder" (persoenliche Erinnerung, keine Daten) entfernt, "The tapes" ist jetzt Kapitel 03; Chip-Navigation und Archiv-Karte (collection.js) angepasst. Berlin bleibt als Ereignis in der Monatskarte (Jan 2026) und im Rewind-Kapitel.
- Geprueft bei 1280x720, 1470x956, 1920x1080: keine Zeilenumbrueche/Ueberlappungen, keine Page-Errors. Offen: src/v2/story.js verweist noch auf die ID raye-note (nur falls v2 genutzt wird).

## Runde 41 – Welt 06: Zeitraeume scrollen, Monate erkunden, mehr Songs (Feedback 14:20)
- Scrollen wechselt jetzt nur noch den Zeitraum (4 Phasen x 3 Stufen, linear gekoppelt). Einzelne Monate erkundet man ueber die Legende unten: Balken sind Buttons (Hover/Fokus = Vorschau, Klick = festhalten und zum Zeitraum springen). Karte zeigt Zeitraum (Durchschnitt, meistgespieltes Album) oder, bei Hover, den Monat. Hinweiszeile "Hover a month in the timeline".
- Karten deckend und kontrastreicher, bleiben bis die Tuer aufgeht (vorher schon beim Aufblenden halb transparent).
- Songs: je Phase eine Liste (Aufstieg: Escapism., Oscar Winning Tears., The Thrill Is Gone, Natalie Don't | 2025: Where Is My Husband!, Hard Out Here, Call On Me, Skin And Bones | Jan-Feb 26: Shhh, Regardless | Album: I Will Overcome., Winter Woman., Joy., Click Clack Symphony., The WhatsApp Shakespeare.), nur Originalversionen mit Vorschau. Wechsel automatisch alle ca. 12 s, Chip mit Next-Button. Redaktionelle Auswahl (keine Song-pro-Monat-Daten).
- Album: beim Hover auf einen Balken stehen Monat, Albumminuten, RAYE-Minuten und Anteil unter dem Cover (sonst Gesamt seit Release + Peak). Textzeile ueber dem Diagramm entfernt.
- Offen: ungenutzte CSS-Regeln (.tl2, .dt, .gd, .tv, .pc2, .kk) im Cleanup entfernen.

## Runde 42 – Welt 06: Einfuehrung und Album-Kennzahlen (Feedback 14:26)
- Vor dem Aufstieg steht eine Einfuehrung ("How to explore this chapter"): Scroll to climb (jede Stufe = ein Zeitraum), Hover the timeline (einzelne Monate), Turn sound on (Songs sind meine Auswahl, nicht pro Monat gemessen). Button "Sound on and climb" schaltet Sound ein und startet. Blendet beim Losscrollen aus; Zeit-Legende ist von Anfang an sichtbar. Karte erscheint erst danach.
- Album-Infos als Kennzahlen statt Fliesstext: Chip (Monat bzw. "Since Mar 2026"), grosse Zahl Albumminuten, zweiter Block mit 100-Punkte-Raster "x von 100 Minuten waren RAYE" (Peak-Monat bzw. gehoverter Monat) plus RAYE-Minuten gesamt. Pill "Hover a bar" am Diagramm.
- Geprueft bei 1470x956 und 1280x720, keine Page-Errors.

## Runde 43 – Welt 06: Perioden erzaehlen die Geschichte (Feedback 14:37)
- Monats-Hover auf der Treppe entfernt (Zeitleiste unten nur noch Fortschritt + Sprung-Chips). Hover bleibt nur bei den Album-Balken.
- Karte je Periode: Name, Zeitraum + Dauer (z. B. "Jun 2021 – May 2024 · 36 months"), Minuten pro Monat mit Balken (gleiche Skala ueber alle Perioden) und bis zu 3 Alben/EPs mit Minuten sowie "out {Monat} · first played {Monat}" bzw. "not played yet". So sieht man: Blues erschien Feb 2023, ich habe es erst Mai 2024 gehoert; Symphony erschien Okt 2023, nicht gehoert bis Jun 2024. Daten: release/firstListen aus raye.json.
- Chips der Zeitleiste kurz benannt (Before, Found her, Full year, Pre-album, Album), damit sie die Karte nicht doppeln.
- Einfuehrung auf drei Kurzzeilen gekuerzt.
- Album: 100-Punkte-Raster entfernt. Stattdessen Vergleichsblock "x of y min" + Balken (Album gold vs. alles andere von RAYE im selben Monat, ohne Hover seit Release gesamt).

## Runde 44 – Welt 06: Schlusspruefung (Feedback 14:47)
- Chip "Compared with all my RAYE" -> "Everything of hers".
- Erste Treppenetappe spielt jetzt "Natalie Don't" (Liste Etappe 2 ohne Natalie).
- Titel "WHERE IS MY HUSBAND!" ueberall als "Where Is My Husband!" (WorldPack, RayeWorld-Videountertitel, deja_tracks, deck_tracks, sessions, sessions_by_year, previews_all, scripts/fetch_previews.py). Hinweis: Daten sind generiert; beim Re-Import/Skript-Lauf muss die Schreibweise erneut normalisiert werden.
- Schlusspruefung: kompletter Scroll-Durchlauf der RAYE-Welt bei 1470x956 ohne Page-Errors, ohne horizontales Scrollen, ohne kaputte lokale Bilder; Kapitel 01 Stairs, 02 Rewind, 03 Tapes. Nicht pruefbar in der Sandbox: vite build (rollup-Binary fehlt, Netz gesperrt), echte Musik, Safari/Firefox.

## Runde 44 – Welt 06: letzte Textkorrekturen und strenge Prüfung
- Periode 4: Titel „Before the album that changed everything“, Legenden-Chip „Before it“ (vorher „Pre-album“ – unklar, welches Album).
- Albumseite: Vergleichs-Chip „Share of all her music“, Legende „this album / her other music“.
- Erste Periode: Song „Natalie Don't“ (zuvor leer).
- „Where Is My Husband!“: Vorschau-Pill in `WorldEntrance.svelte` normalisiert VERSAL-Titel der Preview-Daten (`nice()`); Berlin-Caption und Tür-Eintrag in korrekter Schreibweise.
- Intro-Overlay erhält `inert`, solange es unsichtbar ist (Fokus/Tab).
- Songs der letzten Periode: Auto-Wechsel nur bei mehreren Songs.
- Prüfung: Playwright bei 1280×720, 1470×956, 1920×1080, je 7 Scrollpositionen: keine Konsolenfehler, kein Element außerhalb des Viewports.

## Runde 45 – Welt 06: Karten entzerrt, Pink raus, Musik stoppt zuverlässig
- Periodenkarte: breiter (31vw), mehr Innenabstand und Abstand zwischen Liste und Einträgen, höher platziert (kein Überlappen mit dem Sound-Chip).
- Farbwelt: Balken-Verlauf, Punkte (Singles & features, Events) von Pink auf Gold umgestellt.
- Audio: Wiedergabe hängt jetzt an `ScrollTrigger.isActive` (`active`), nicht nur an `p`. Vorher konnte der nachlaufende Scrub-Wert `p` nach dem Verlassen des Kapitels die Musik neu starten.

## Runde 46 – Welt 06: Periodeninfos ohne Karte, Überschneidungen beseitigt
- Periodeninfo steht frei im Raum (keine Box mehr), nur ein weicher dunkler Schleier + Textschatten sichern die Lesbarkeit. Kleiner (25vw), größere Abstände zwischen den Alben-Einträgen (2.6svh) und zwischen Titel/Zahl/Liste.
- Song-Chip höher (bottom 25svh), damit er weder die Info noch die Zeitleiste berührt.
- „WHERE IS MY HUSBAND!“ überall in Versalien (offizielle Schreibweise; Berlin-Caption, Tür, Song-Chip, Hörproben-Pille).
- Automatischer Test: Überlappung Info/Song-Chip/Zeitleiste bei 7 Scrollpositionen × 3 Viewports (1280×720, 1470×956, 1920×1080): keine.

## Runde 47 – Welt 07: Designsystem angeglichen
- Analyse: Konzept (Session-Sturz + fünf Gewohnheiten) bleibt. Überschneidungen: Stundenverteilung der Session-Starts gehört zu Welt 01 (nicht verwendet); RAYE nur Randnotiz.
- Kapitel 1 (`RabbitDive`): Zusammenfassung nach der Session ohne zweite Farbstreifen-Leiste (`.strip2` entfernt); die Leiste im Player bleibt.
- Kapitel 2 (`HabitScreens`): Radio-Optik entfernt (Drehregler, „ON AIR“-Lampe, LED-Streifen, Courier, Chrom-Ringe). Stattdessen die Sprache der übrigen Welten: Kicker, Titel, große Zahl mit Anteilsbalken, Diagramm in Weltfarben (Blau→Violett), DM-Sans-Anzeige beim Hover. Fünf Einzelfarben auf eine Akzentfarbe reduziert, Screenhöhe 86→78svh.

## Runde 47 – Welt 07 (Rabbit hole): an das Designsystem angeglichen
- Analyse: Inhalt und Dive bleiben (Wunsch). Abweichungen zu W05/W06: linksbündiger Kapitelkopf mit „THE QUESTION“-Label (brach um) und „How to read this“-Aufklapper; drei Akzentfarben (Blau/Violett/Pink + peachfarbene 07-Pille); Teal-Aura im Dive; kein `--wa` an der Section.
- Kapitelköpfe wie W05: `vch-head center`, ChapterMark `center`, Titel + eine Unterzeile (Anleitung steckt in der Unterzeile, kein Aufklapper).
- Eine Weltfarbe: `--wa:#8F86FF`, Palette Indigo-Violett (`#A29BF0 / #D4CFFF / #6B5FD6`) in Entrance, Sections, Beat-Screens, Habit-Charts; Teal/Peach/Pink-Reste im Dive entfernt (Aura, Wellen, „Back again“-Pille, Trail-Ringe).
- Nach dem Durchlauf einer Session verschwinden Farbbalken und Künstler-Legende (die Zusammenfassung zeigt dieselben Zahlen); während des Falls bleiben sie.
- Entry-Song: GO – BLACKPINK statt Champion (`ENTRY_PICKS` in `WorldEntrance.svelte`; Vorschau `go|blackpink` liegt in `previews_all.json`).
- Aufräumen offen: großer ungenutzter Radio-CSS-Block in `RabbitHoleWorld.svelte` (Klassen .hole, .radw, .rad, .tun, .onair …).

## Runde 48 – Welt 07: Feedback-Runde (Höhe, Fall-Tempo, Zusammenfassung, Sendepult, Beats)
- Kapitel 1 passt jetzt in einen Bildschirm (Kopf + Bühne + Steuerung; gemessen bei 1280×720, 1470×956, 1920×1080). Bühne, Cover, Trail kompakter.
- „Fall in“ schaltet den Ton ein; mit Ton bleibt jeder Song 15 s (Hörprobe `len=16`), ohne Ton 1,8 s pro Song.
- Zusammenfassung sitzt jetzt in der Bühne statt darunter: fünf gleich breite Karten (Songs, Artists, Minutes, Replays, Most songs) plus Zeile „On repeat“ mit den konkret wiederholten Songs und Anzahl. „Came back“ heißt jetzt „Replays: songs I had already played in this session“.
- Wiederholte Songs in der Strichleiste sind jetzt schraffiert (unabhängig von der Künstlerfarbe, auch bei Ein-Künstler-Sessions lesbar); gleiche Markierung in der Legende.
- Kapitel 2: Sendepult zurück als neue Komponente `HabitDesk.svelte` (Drehregler pro Gewohnheit, Lampe + VU-Balken, Tabs Length/Start time/Artists, gestreifte Balken). Ein Banner nennt immer, was betrachtet wird („Looking at one habit: The loop · 1,174 sessions · Sessions in which one song came back three times or more“). `HabitScreens.svelte` entfernt.
- Beat-Sequenzen: neue Form `bands` (vorher `rays`, jetzt gibt es keine Form doppelt in Welt 05–07). Texte neu: „After a song ended, how often did the next one come from the same artist?“ / Tipp „Every second song.“ / 22 % „of the time it was the same artist.“
- Entry-Song: Foreigner – BAYLI (Live-Suche über Apple, kein gespeicherter Preview-Eintrag).
- Aufräumen: toter Radio-/Sendepult-CSS-Block und Skript in `RabbitHoleWorld.svelte` entfernt.

## Runde 49 – Welt 07: Abschneiden behoben, Kapitel 2 wieder ein Screen pro Habit
- Dive-Bühne: feste Höhe → `min-height` (Inhalt wird nicht mehr abgeschnitten, Cover/Trail vollständig). Geprüft bei 1288×643, 1280×720, 1470×956, 1920×1080: nichts geclippt. Bei 643 px Höhe ragt die Steuerung ca. 40 px über den Bildschirm.
- `HabitDesk.svelte`: wieder ein Screen pro Gewohnheit beim Scrollen (Drehregler mit Anteil, Definition in einem Satz, VU-Streifen, Tabs Length/Start time/Artists mit gestreiften Balken, Opener-Songs bzw. -Künstler). Tab-Wahl gilt für alle fünf Screens.

## Runde 50 – Welt 07: „Fall in“ rückmeldend gemacht
- Ursache für „nichts passiert“: der Knopf schaltete um, aber der erste Song blieb 15 s stehen, ohne jede Rückmeldung (bei blockiertem Autoplay auch stumm).
- Jetzt: Zeile unter der Steuerung („Next song in 9 s · sound on“ bzw. Hinweistext vor dem Start), Haltezeit 12 s statt 15 s, mindestens 2,5 s pro Song, Zähler aktualisiert sich pro Song.

## Runde 51 – Welt 07: Fall in robuster, Texte gekürzt, Habit-Screens reduziert
- `fall()` setzt `playing` und startet den Timer **vor** `setSound(true)` (in try/catch): selbst wenn das Einschalten des Tons einen Fehler wirft, läuft der Fall.
- Untertitel Kapitel 1: „Six real sessions of mine. Pick one and fall in with sound on.“ (Streifen-Erklärung steht nur noch in der Legende). Untertitel Kapitel 2 auf einen Satz.
- Ende einer Session: der große Zähler „45 / 45“ wird ausgeblendet (überlappte die erste Karte).
- `HabitDesk.svelte`: pro Habit nur noch das Wichtigste, wie vor dem Redesign: links Drehregler mit Anteil, Name, ein Satz, Sessionanzahl; rechts genau eine Grafik (wanderer → Länge, quick → Startstunde, steady → Künstleranzahl, loop → Opener-Songs, one artist → Künstler-Covers). Reiter, Starter-Block und VU-Streifen entfernt.

## Runde 52 · World 07 (Rabbit hole), Feedback 16:04

- **Session-Beschreibung** (Satz + Chips unter den Reitern) größer und lesbarer; Untertitel ohne "sound on".
- **Fall in / Pause:** Hörproben werden vorab gesucht und zwischengespeichert (aktueller + nächster Song), der Spotify-Player wird beim Laden des Kapitels vorgewärmt. "Fall in" startet den ersten Song direkt im Klick (Browser erlauben Ton nur dort), jeder weitere startet beim Weiterschalten. "Pause" stoppt Ton und Ablauf. Unter dem Knopf steht nur noch "Next song in N s".
- **Session-Ende:** Übersicht deutlich größer (Zahlen, Beschriftungen, "On repeat" auf eigener Zeile), Rahmen füllt die Breite und passt mit Steuerung in den Bildschirm.
- **Kapitel 1** passt wieder komplett in 643/720/956/1080 px Höhe (auf niedrigen Fenstern entfallen die Zeile "rel" und ggf. die Legende).
- **Habits:** große Erkenntnis pro Habit (Median-Dauer + häufigster Wert), Regler mit "of all my sessions", Untertitel erklärt den Regler einmal. Anzahl unter dem Regler entfällt (steht in der Überschrift der Grafik). Loop zeigt jetzt die Sessionlänge statt der Opener-Songs (alle drei Songs hatten 7×, ohne Aussage); One artist behält die Künstler mit Erklärzeile.
- **Überleitung** zu World 08: "At the start I asked four questions and wrote down my guesses. Three more followed on the way. Who was right?"

## Runde 53 · World 07, Feedback 16:18

- Session-Ende: Wellen/Kometen stehen still (nur noch ruhige Ringe).
- Session-Auswahl: sechs Karten (Name, Beschreibung, Monat · Songs · Artists · Minuten) statt Reiter + Satz + Chips darunter; die Info gehört jetzt zur Auswahl.
- Habits einheitlich: jeder Screen hat dieselbe Grafik (Sessionlänge), Erkenntnis "Usually X minutes, median Y", größerer Regler, keine wiederholten Zeilen unter dem Diagramm; Zahl erscheint beim Hover über dem Balken.
- Überleitung: "…Three more followed on the way. Time to check them against the data."

## Runde 54 · World 07, Feedback 16:29

- Session-Auswahl wieder als einfache Reiter; die Session-Infos (Name, Beschreibung, Monat/Songs/Artists/Minuten) stehen groß als erstes im Rabbit hole. Erst "Fall in" (oder Weiter/Strich) zeigt den ersten Song.
- Habits: jeder Screen beginnt mit einer Frage als Titel ("How long does a quick visit last?"), darunter das Diagramm, darunter die Erkenntnis mit Bezug auf die Sessions im Regler.
- Beat zur Überleitung gekürzt: "Four guesses at the start, three more along the way. Time to check them."

## Runde 55 · World 07, Feedback 16:34

- **Daten nur 2026** (Entscheidung vom 4.12.): `sessions.json` neu aus dem Export erzeugt, nur Sessions, die 2026 begonnen haben (1.039 statt 8.309; Median 32 min; Bleibequote 28 %). Skript: `scripts/build_sessions_2026.py` (Aufruf wie die anderen Skripte). Betrifft auch Portal-Karte und Sammelkarte von World 07.
- Session-Auswahl: Reiter oben, darunter hohe Intro-Fläche mit Name, Beschreibung, Fakten und Button "Explore this session" (startet Session und ersten Song). Steuerung, Striche und Legende erscheinen erst danach.
- Legende unter den Strichen deutlich größer.
- Habits: Frage in einer Zeile, "Based on" entfällt, Legende (Dial = Anteil meiner Sessions, Bars = Sessions dieser Habit nach Länge) statt Erklärtext.

## Runde 56 · World 07, Habits neu (16:44)

- Gleiche Längen-Diagramme verworfen. Jede Gewohnheit hat jetzt eine eigene Frage und eine eigene Darstellung aus den 2026-Sessions:
  - Wanderer: Bogendiagramm "Which artists do I hop between?" (RAYE ↔ Absolutely 188 Wechsel, RAYE ↔ Amma 88 …)
  - Quick visit: Waffeldiagramm "How many songs fit into a quick visit?" (80 % genau ein Song, 223 von 280)
  - Steady: Punktsäulen nach Wochentag "On which days do I settle in?" (Donnerstag 29 von 138)
  - Loop: Anzeigetafel "Which song did I loop the most?" (BANG BANG, IVE, 22× in einer Session; die meisten Loops enden bei 3 Wiederholungen: 73 von 141)
  - One artist: Blasen "Who takes a whole session?" (RAYE 36 von 91)
- Neue Daten: `habits` in `sessions.json`, erzeugt von `scripts/build_sessions_2026.py` (Schema um `byPattern` und `habits` ergänzt).
- Legende je Screen: Dial = Anteil meiner 1.039 Sessions + Schlüssel zur jeweiligen Darstellung.

## Runde 57 · World 07, Habits animiert und interaktiv (16:53)

- Legende entfernt; die Darstellungen erklären sich selbst (Quick visit mit direkter Beschriftung "280 quick visits, one square each").
- Animation beim Einblenden jedes Screens: Regler fährt auf den Anteil, Bögen zeichnen sich, Quadrate füllen die Waffel, Punkte steigen auf, Loop-Punkte zählen hoch, Blasen springen auf.
- Hover (bei Waffel auch Fokus/Tastatur): berührtes Element wird hervorgehoben, der Rest gedimmt; die Zeile unter der Grafik zeigt die Zahl dazu (Bogen/Künstler, Song-Gruppe, Wochentag, Loop-Song, Blase).

## Runde 58 · World 07, Kapitel 2 neu: alle Sessions 2026 als Punktfeld
- Anlass: Kapitel 2 sollte sich auf alle Sessions von 2026 beziehen, nicht auf einzelne Gewohnheiten mit Reglern. Die fünf Einzel-Screens (`HabitDesk.svelte`) entfallen.
- Neu: `SessionField.svelte`. Ein Punkt = eine Session (1.039). Beim Scrollen ordnen sich dieselben Punkte viermal um: Wann? (Kalender, Tag × Startzeit) → Wie lange? → Wie viele Künstler? → Welche Gewohnheit? Fragen als Titel in einer Zeile, Achsen direkt an der Grafik, keine Legende.
- Interaktion: Hover auf Punkt (Kalender) oder Säule (übrige Ansichten) hebt die Sessions hervor und nennt die Zahl; ohne Hover steht je Ansicht eine Erkenntnis (Median kommt nicht doppelt, steht schon im Beat davor). Pillen unten springen zur Ansicht.
- Daten: `sessions.json → year.rows` (nur 2026), erzeugt durch `scripts/build_sessions_2026.py`; Schema ergänzt; Kalenderachse endet am letzten Tag der Daten.
- Kapitel-Titel: „All sessions“ / „Every session, one dot.“; Chip im Entrance angepasst.

## Runde 59 · World 07 Kapitel 2: Startzeit statt Kalender, Regel „One artist“
- Der Kalender (1.039 verstreute Punkte) war schwer lesbar. Ansicht 1 ist jetzt eine Punktsäulen-Grafik nach Startstunde („At what time did my sessions start?“), gleiche Logik wie die anderen drei Ansichten; Pille „Start time“.
- Regel der Gewohnheit „One artist“ präzisiert: „One artist fills 70 % or more of the session.“ (vorher „70 % of the time“, unklar).

## Runde 60 · World 07 Kapitel 2: Untertitel, Punkte bleiben rund
- Notenköpfe statt Punkten getestet (nur Köpfe, Köpfe mit Hals); Hälse werden in den Säulen verdeckt, Ovale wirken unruhiger → runde Punkte bleiben.
- Untertitel von Kapitel 2: „Every dot is one of my 1,039 listening sessions in 2026. Scroll to sort them four ways.“ (macht klar, dass jeder Punkt eine echte Session ist, nicht stellvertretend).

## Runde 61 · World 08 neu, Türen, Kassetten, Footer
- Analyse der sieben Vermutungen: Überschneidungen mit den Welten davor (Tageszeit = Welt 02, Rückkehr = Welt 05, RAYE-Anteil = Welt 06). Drei Vermutungen betreffen RAYE (immer da? / Top 3? / Anteil gewachsen?), zwei die Tageszeit (Abend am lautesten? / mehr Tageslicht?). Bewusst beibehalten, weil Portal (4) und Reveal (3) so formuliert waren; Darstellung vermeidet Wiederholung: jede Vermutung bekommt eine andere Balkenansicht (Tagesabschnitte, Rückkehrer, RAYE-Jahre, Tagespaare, Top-Künstler, Tageslicht vs. Abend, Anteil 2025/2026).
- `GuessBoard.svelte` (neu): eine Vermutung pro Bildschirm. Links Frage und „My guess“, rechts Balken-Panel (vor der Prüfung nur Umrisse mit „?“, die Vermutung als gestrichelt markierte Zeile). „Check the data“ füllt die Balken, die höchste Zeile leuchtet, Urteil mit Stempel (✓ / ~ / ✗) und Beobachtung. Obere Leiste aus 7 Marken färbt sich je Ergebnis und ist klickbar (auch Pfeiltasten).
- `ExpectationWorld.svelte`: Weltfarbe Gold (#F2C94C / #FFF0B8 / #B98A14, Hintergrund #120e06). Kein „How to read this“-Aufklapper mehr; Untertitel „One guess per screen. Press check and the bars fill in.“ Danach zwei Beats: „How many of my 7 guesses were right?“ (Zahl aus den Daten, Vermutung „Mostly.“) und die Schlussfrage aus reveal.json.
- `expectationData.js`: neues `VIZ` je Vermutung (nur Daten aus den vorhandenen Welten).
- Weltfarben: Rhythm Orange, Gravity Violett, Eras Blau, Returning Grün, RAYE Rot, Rabbit hole Indigo, Expectation Gold. `worldsIndex.js` (Türen): tint = [satt, dunkel, hell]; Tür-Hintergrund, Nummer und Enter-Button nehmen die Weltfarbe. Rabbit-Tür zeigt jetzt 2026-Zahlen aus sessions.json (1.039 Sessions, Median).
- `collection.js` / `CardArchive.svelte` (Kassetten): gleiche Farbtripel, Akzentstreifen am Etikett, Nummer und Heldenzahl im Panel in der Weltfarbe. W07-Kapitel 2 heißt „All sessions“.
- Footer (`AboutProject.svelte`): Inhalt aktualisiert (Datenbasis 9.2.2018 bis 17.11.2026, Fokus 2026, Datenschutz, Sound-Quellen, Technik).

## Runde 62 · Welt 08 ruhiger, Farbe Rosa, Kassetten-Kontrast, kurzer Footer
- Weltfarbe Welt 08: Magenta-Rosa (#FF7AC6 / #FFD6EC / #B8327F, Hintergrund #16091a) statt Gold; auch Tür und Kassette. Urteilsfarben: Mint (richtig), Orange-Rot (falsch), Gelb (gemischt).
- GuessBoard vereinfacht: keine kleinen Texte mehr (Kicker, Panel-Titel, „my guess“-Tag, „Not measured yet“ entfallen). Große Frage, große Vermutung (Symbol = gestrichelter Rahmen, derselbe Rahmen markiert die Zeile im Diagramm), höchstens vier Balkenzeilen (RAYE-Jahre 2021/2024/2026, Top 3, Tagespaare 2+Wochenende). Verdikt mit großem Stempel.
- Beats „How many of my guesses were right?“ und „The last question“ entfernt (Ergebnis steht in der Markenleiste, Frage ist die Startseiten-Frage).
- Kassetten-Panel: dunkler Grund mit Weltfarbe nur als Verlauf und Oberkante, hellere Schrift, Kapitel-Label in Weltfarbe → deutlich mehr Kontrast.
- Footer: nur noch Logosatz „THE SOUND / OF MY YEARS“, „Eight years of sound, decoded.“, zwei Zeilen Projektbeschreibung und Disclaimer.

## Runde 63 · Welt 08: Urteil visuell statt Fließtext
- Der kleine Beobachtungssatz unter dem Urteil ist ersetzt durch eine große Kernzeile mit Zahlen (z. B. „Afternoon 53 %, evening 19 %“, „2,248 came back. 158 stayed.“, „3.1 % → 16 %“). Das Wort „Supported / Mixed / Not supported“ steht klein darüber als Beschriftung, die Zahlen sind das Große.
