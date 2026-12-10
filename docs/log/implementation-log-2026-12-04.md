# Implementation-Log · 4. Dezember 2026

## Vierunddreißigste Etappe — Startseite justiert, Welt 02 im Wrapped-Tempo
- **Kapsel höher:** `portal/shaders.js` verschiebt die Kapsel am Anfang um 8,5 % der Höhe nach oben (verschwindet beim Eintauchen, `1-ee`), damit sie nicht in den Scroll-Hinweis ragt.
- **Hero:** Titel zweizeilig („THE SOUND / OF MY YEARS"), Frage zweizeilig ohne weitere Umbrüche, schmalere Mittelspalte, mehr Luft unten.
- **Neu: `world01/BeatScreen.svelte`** — ein Screen = ein Gedanke: Aura, Zählzahl, ein Satz, optional Handschrift-Vermutung und Weiter-Button.
- **Welt 02 Ablauf:** Entrance → Beat „262.817 Plays" → Leitmotif → Uhr + Memory Check → Seasons → Beat „58 % enden nach 30 s" → Skips → Beat „Twenty-four hours. Now: who fills them?" mit Button zu Welt 03.
- Zahlen: 262.817 = `validation.includedMusicRecordsPreviewAllYears` (Datensätze inkl. Teil-Plays, bis 17.11.2026); 58 % = `rhythm_extras.skips.overall` (0,581, VollJahre 2020–2025).
- **Offen:** Vermutungstexte in den Beats („evenings, after dinner", „I let songs finish") sind Platzhalter, bitte durch eigene Vermutung ersetzen.

## Fünfunddreißigste Etappe — Kapitel von Welt 02
- Navigation/Inhaltsverzeichnis: Welt 01 heißt jetzt „Eight Years. Eight Doors." / „The Portal"; Welt 02 „A Day Measured in Music" (`navigation/chapters.js`, `journeySections.js`).
- BeatScreen: Vermutung steht jetzt **über** der Zahl („What I would have said", durchgestrichen in Handschrift), dann die Messung. Beat 1 hat keine Vermutung mehr (passte nicht zur Zahl).
- Neu `world01/ResultCard.svelte`: Ergebniskarte zu Kapitel 1+2 (Vorderseite: lauteste Stunde, Rückseite: Erinnerung gegen Messung). `assumed` ist noch Platzhalter „Evening".
- Neu `world01/Receipt.svelte`: Kassenbon im Skip-Kapitel für das gewählte Skip-Paradox-Lied (Plays, Early Exits, Rate aus `rhythm_extras.skipParadox`).
- Kapitel von Welt 02 jetzt 1–4 (Seasons = 3, Skips = 4), `ChapterMark` total = 4.

## Sechsunddreißigste Etappe — Sammelkarte pro Welt + Sammlung am Ende
- **Konzept:** Jede Welt endet mit ihrer Sammelkarte (Welt 02 fertig); ganz am Ende der Seite zeigt `WorldPack collection` alle acht Karten als Übersicht („Acht Welten, ein Archiv", Anker `#collection`). Die späteren Welten bekommen ihre Karte beim Redesign.
- **Keine Wiederholung:** ResultCard (Welt 02) zeigt kein Erinnerung-gegen-Messung mehr (steht in Kapitel 2), sondern ein Datenblatt (lauteste Stunde / Jahreszeit / Monat, Plays unter 30 s). Chip „What I remember vs. What the data knows" aus Kapitel 2 entfernt (stand schon im Kapiteltitel).
- **Karten-Bug:** Rückseite zeigte die gespiegelte Vorderseite durch; `TradingCard` blendet jetzt zusätzlich per `visibility` die abgewandte Seite aus.
- **Seasons:** Jahreszeiten-Beschriftungen kleiner und weiter innen (kein Anstoßen am Rahmen), Monats-Pads mit kleineren Zahlen.
- Regel für alle weiteren Welten: nichts doppelt erzählen (Titel, Chips, Karten, Beats sagen je etwas anderes).

## Siebenunddreißigste Etappe — Aura-Takt der Uhr
- `WaveformClock`: Aura hinter der Uhr, Tempo und Stärke folgen der Stunde im Fokus (Wert der Stunde / Tagesmaximum → 5–22 bpm).
- `Aura`: Phase wird jetzt aufsummiert und die Stärke geglättet, damit Tempowechsel nicht ruckeln.

## Achtunddreißigste Etappe: Aura hinter der Uhr raus, Welt 03 neu getaktet

- `WaveformClock.svelte`: Aura und `clock-aura`-CSS entfernt, damit die Uhr allein im Fokus steht (Aura bleibt in den Beats und im Einstieg).
- `GravityWorld.svelte`: neuer Ablauf Einstieg → Beat „7 of 11 months had the same name on top. Who got in the way?“ → Kapitel 1 Mischpult (Titel jetzt „Who broke the streak?“, damit der Beat die Frage stellt und das Kapitel sie beantwortet) → Kapitel 2 Nachbarn → Beat „5 % of my 2026 minutes went to new voices. In 2019 it was 34 %.“ → Kapitel 3 Discovery vs. comfort → `GravityCard` → Brücke zu Welt 04. Alle Zahlen werden aus `gravity.json` berechnet (wins, newNow, newThen), nichts hart kodiert.
- `world01/GravityCard.svelte` (neu): Sammelkarte 03/08, Vorderseite 3.9× (RAYE über Platz 2) mit Orbit-Chrom, Rückseite Datenblatt (verschiedene Monats-Nr.-1, engstes Paar, gemeinsame Sessions, Monat mit den meisten neuen Stimmen). Wiederholt weder die Streak- noch die Neugier-Zahl.
- Entscheidung: Countdown 5-4-3-2-1 gestrichen. Das Mischpult mit „Play the year“ ist bereits das Rennen, ein Countdown wäre Wrapped-Kopie. Die Streak-Zahl ist unser eigener Gedanke.
- Hinweis: 7 statt 8 Monate (Jan, Mär, Apr, Mai, Aug, Sep, Okt), per Skript gegen die Daten geprüft.

## Neununddreißigste Etappe: „What I would have said“ in Welt 03, größere Sammelkarten

- `GravityWorld.svelte`: beide Beats haben jetzt eine durchgestrichene Vermutung (Streak: „Maybe four or five different ones.“, Neugier: „About a third.“). Platzhalter, bis Annika ihre echten Tipps nennt.
- `ResultCard.svelte`, `GravityCard.svelte`: Karte per `zoom: 1.6` (mobil 1.12) vergrößert, Seite `min-height: 100svh`, Inhalt zentriert, größere Zeile „World … · collected“.

## Vierzigste Etappe: alle Karten auf Englisch

- Die Website ist englisch, daher `WorldPack.svelte` komplett übersetzt (Pack und Sammlung am Ende): Überschriften („Where do you start?“, „Eight worlds, one archive.“), Buttons (Enter, Sound on/off), Kartenrückseite (Question for the data, My memory, Measured), Einheiten und alle Fragen, Vermutungen und Messtexte, Zahlen im englischen Format (3.9×, 7,386).
- Portal-Karten (`portal_cards.json`, `portalContent.js`) waren bereits englisch; dort stand nur noch Deutsch in Code-Kommentaren.
- Die Vermutungen auf den Rückseiten sind weiterhin Platzhalter, bis Annika ihre echten Tipps nennt.

## Einundvierzigste Etappe: Sammelkarten wieder kleiner, Inspiration für Welt 04

- `ResultCard.svelte`, `GravityCard.svelte`: `zoom` entfernt, Karte wieder in Originalgröße, Weißraum wie vorher (Seite min-height 80svh, großzügiges Padding). Die große Variante hat den Weißraum zerstört.
- Welt 04: Auswahl aus den 30 Wrapped-Bildern: Nr. 29 (Zeit-Chips), Nr. 22 (Album-Haufen), Nr. 28 (Tunnel), Nr. 11 (Frage-Beat), Nr. 9 (Datum als Beat). Nr. 12/13 (Genres) entfallen, `eras.json` enthält keine Genre-Daten.

## Zweiundvierzigste Etappe: Welt 04 (Eras)

- `ErasWorld.svelte`: Ablauf Einstieg → Beat „6 different names have been on top. Did I ever really change?“ (Vermutung „Hardly.“, Platzhalter) → Kapitel 1 Platte → Kapitel 2 Decks → Beat „87 % of days in 2026 with a clear twin echo 2024 or 2025. Which year do I sound like?“ → Kapitel 3 Déjà vu → `ErasCard` → Brücke zu Welt 05. Alle Zahlen kommen aus `eras.json` (leaders, recent).
- Déjà vu bleibt als Kapitel erhalten, bekommt Jahres-Chips (Wrapped Nr. 29): Chip = Jahr, aus dem das Echo stammt (2019 bis 2025, mit Anzahl der Tage). Klick wählt den stärksten Zwilling dieses Jahres und blendet die übrigen Tage im Kalender aus, erneuter Klick hebt auf. Hilfetext angepasst.
- Farben: Ähnlichkeits-Messer (`.trk`) von Rot-Orange-Grün auf Violett-Pink-Pfirsich; Epochen-/Pad-Farben ohne Grün und Rot (`#6fe3b4`→`#9c89dc`, `#ff7a8a`→`#e08ad0`).
- `world01/ErasCard.svelte` (neu): Karte 04/08, vorne längste Epoche (20 Monate), Rückseite: Anzahl Epochen, Spitzenreiter erste und aktuelle Epoche, Spitzenreiter, die zurückkehrten. Wiederholt weder Beats noch Déjà-vu-Werte.

## Dreiundvierzigste Etappe: Welt 05 (Back again), Plattenkiste statt Jukebox

- `ReturningWorld.svelte`: Jukebox-Gehäuse (`.cab5`, Auswahlschiene, Wahltasten-Arm) ersetzt durch eine Plattenkiste (`.dig`, Wrapped Nr. 19/20): 33 Rückkehrer als Cover-Stapel in 3D, die gewählte Platte hebt sich aus der Kiste, Staub auf dem Cover wächst mit der Stille. Bedienung: Wischen/Ziehen, Pfeiltasten, Pfeil-Buttons, Klick auf ein Cover, „Let the data pick“ bleibt. Detailspalte (Fakten, Story, Monatsbalken) unverändert.
- Kapitel 1 heißt jetzt „The record crate“ (Chip, Kapitelmarke, Einstiegs-Kachel `sleeves`). Hilfetext ohne die 2.248 (die stehen im Beat).
- Beat 1: „Out of 2,248 songs that went quiet for a year, 158 came back and stayed. Which ones?“ (Vermutung „A handful.“, Platzhalter). Beat 2 vor Kapitel 3: „773 listens went to songs that never charted. Who were they?“ (Vermutung „Not many.“, Platzhalter). Beide Zahlen aus `returning.json`.
- `world01/ReturningCard.svelte` (neu): Karte 05/08, vorne längste Stille (7.4 years), Rückseite Datenblatt: längste Stille (Titel), in 4+ Jahren gehört (1,397), Slow Burners (124), meistgespielter unsichtbarer Song. Rückseite im Test geprüft.
- Brücke: „Songs come back. One artist never left.“ → Welt 06.
- Alter Jukebox-CSS/JS (rail, spoke, code) bleibt vorerst als toter Code und wird im Aufräum-Pass entfernt.

## Vierundvierzigste Etappe: RAYE-Bühne (Welt 06, Kapitel 1) beruhigt

- Problem laut Annika: Cover lagen über den Regenlinien, die dünnen Tropfen waren kaum zu treffen, „komische Linien“ (Bodenstreifen und goldene Linie hinter den Covern).
- `RayeWorld.svelte` (Ruhe-Pass am Ende des Style-Blocks): Regen endet jetzt über der Cover-Zone (Tropfen max. ~34 % der Bühnenhöhe, Start 14 %); Cover stehen unten (`bottom: 9%`, etwas kleiner), Regen und Cover überlappen nicht mehr. Hover-Ziel pro Monat ist jetzt die ganze Monatsspalte (`--slot` = Monatsbreite, mindestens 12 px) mit sichtbarem Schimmer beim Hovern; vorher 14 px Breite. Bodenstreifen und goldene Linie entfernt (weicher Verlauf), Scheinwerferkegel schwächer (.18), Bühne höher (min 27 rem). Im Test mit Hover in „All years“ und „Zoom in“ geprüft.

## Fünfundvierzigste Etappe: RAYE Kapitel 2 (Rewind) in zwei Schritten

- `RayeWorld.svelte`: Kapitel 2 startet nur mit den drei Tickets in einer Reihe (Schritt 1, „Pick a ticket“), viel Weißraum darunter. Nichts ist vorgewählt (das automatische Einlegen von „Berlin“ beim Scrollen entfällt). Erst nach Klick klappt darunter Schritt 2 auf (weicher Höhen-Übergang): links der Videorekorder, rechts das Diagramm mit neuem Erklärsatz („One bar is one day of my listening to RAYE: 14 days before the show, the show day itself, 14 days after.“). Hilfetext angepasst, Tickets bekommen je eine Container-Spalte, damit die Schrift mitskaliert. Mobil untereinander.
- Im Browser-Test geprüft (geschlossen und mit gewähltem Berlin-Ticket).

## Sechsundvierzigste Etappe: RAYE-Auftritt und Kapitel 1 "The curtain"

- Neuer Auftritt `RayeReveal.svelte`: erst nur der leuchtende RAYE-Schriftzug (Vorhang, Scheinwerfer), danach der World Entry (`WorldEntrance kind="curtain"`).
- Kapitel 1 komplett neu: `RayeCurtain.svelte`. Die Öffnung des Vorhangs entspricht den Hörminuten des Monats, die drei Alben stehen dahinter und werden so hell beleuchtet, wie ich sie gehört habe. Monatsleiste mit großen Trefferflächen (Hover, Ziehen, Pfeiltasten), Play-Button, Albumstart-Marker, Hinweis auf die 16 trockenen Monate.
- Kapitel umbenannt zu "The curtain", Titel "Sixteen dry months. Then the curtain rose.", Anleitung angepasst. Superbloom/Berlin bleiben Kapitel 2.

## Siebenundvierzigste Etappe: Welt 06 komplett (Kapitel 1 klarer, Beats, Karte, Brücke)

- Kapitel 1 ohne Vorhang-Prinzip (war verwirrend): `RayeCurtain.svelte` zeigt jetzt die drei Cover, darunter laufende Summen bis zum gewählten Monat, darunter die Monatsbalken (Hover, Ziehen, Pfeiltasten, Play). Titel "Sixteen dry months. Then RAYE took over.", Kapitel "Month by month".
- Zwei Zahlen-Beats: 16 % (2026) vs. 3 % (2025) vor Kapitel 2; 45 % im Spitzenmonat vor Kapitel 3.
- Kapitel 4: Regalbeschriftungen entzerrt ("174 sessions / 7× chance").
- `world01/RayeCard.svelte`: Karte 06/08, eigene Zählung 7.386 min (2026); Rückseite: 10.471 min seit 2021, meistgespielter Song, nächster Künstler im Regal, Konzertdatum, Hinweis zur Zählweise (Wrapped 7.805 wird bewusst nicht groß gezeigt).
- Brücke "Enter world 07" (`rabbit-hole`).

## Achtundvierzigste Etappe: RAYE-Features mit Ranking

- Features-Tab in Kapitel 4: Ranking 1 bis 8 nach Minuten, Länge der Kassette = Minuten, Label "FEATURE TAPE" statt "UNSURE", Minuten und Plays pro Song.
- `raye.json` (`featureCandidates`): ergänzt um Prada (cassö, 201 min), Secrets (Regard, 90), Suzanne (Mark Ronson, 75), I Don't Want You (Riton, 66) aus der Rohhistorie; Plays für alle ergänzt, "Prayer In C" (kein Feature) entfernt, alle als bestätigt markiert.
- Hinweis: `scripts/build_world_data.py` erzeugt `raye.json` neu und würde diese Liste überschreiben, falls es erneut läuft.

## Neunundvierzigste Etappe: Kapitel 1 zum Erkunden, Höranzahl prominent

- Kapitel 1 läuft nicht mehr automatisch ab: Start im Endzustand (alle Summen sichtbar), Erkunden per Hover/Ziehen/Pfeiltasten, optional "Play from the start".
- EPs/Mini-Album/Live-Album (Second, Side Tape, Euphoric Sad Songs, Montreux) als Kacheln unter den Covern, ihre Minuten zählen mit (`raye.releases`). Genesis (Multi-Part-Single) bewusst nicht gelistet.
- Kassetten (Solo und Features): große Höranzahl im roten Label statt "VIDEO CASSETTE"; Minuten bleiben unter dem Titel.
- Regal: Session-Zahl groß unter jedem Buchrücken.

## Fünfzigste Etappe: Kapitel 1 mit Spotlight auf das meistgehörte Release

- Kapitel 1: alle sieben Releases (Second, Side Tape, Euphoric Sad Songs, Blues, Symphony, Montreux, Hope) chronologisch in einer Reihe. Pro Monat wird das meistgehörte größer (flex-grow) und bekommt Spotlight-Rahmen; die übrigen schrumpfen proportional zu ihren Minuten. Noch nicht gehörte/erschienene sind ausgegraut.
- Cover aus Spotify-Daten: `releases[].coverTrack` (Shhh, Crew, Regardless, Genesis live) in `raye.json`; `scripts/fetch_world_images.py` holt sie jetzt mit (danach `track_covers.json` neu). Bis dahin zeigt die Kachel den Titel als Platzhalter.

## Einundfünfzigste Etappe: Einheitliche Transport-Icons

- Neu: `hardware/Ti.svelte` (SVG: play, pause, rew, ff, prev, next, eject, rec; gefüllt, `currentColor`).
- Ersetzt: Emoji/Zeichen ⏪ ⏏ ▶ ◀◀ ▶▶ ❚❚ ⏩ in RayeWorld (Videorekorder, OSD, Akku-Anzeige als CSS), RayeCurtain, RabbitHoleWorld, GravityWorld, ErasWorld, ReturningWorld, Fingerprints, SkipsMeter.

## Zweiundfünfzigste Etappe: Welt 07 Kapitel 1 "The fall" (Rabbit-Hole-Sturz)

- Referenz: Wrapped-Screen mit Speedlines und rundem Bild in der Mitte (IMG_1339).
- Neu: `worlds/RabbitDive.svelte`. Eine echte Session, Song für Song: aktueller Song groß mit Cover, Titel, Künstler in der Mitte, frühere Cover fliegen nach außen vorbei, Speedlines werden mit jedem Schritt dichter, große Schrittzahl unten links, Rückkehr-Songs mit Ring und Tag "Back again". Sechs Sessions als Pills, Start nur per Button oder Pfeiltasten (kein Autoplay).
- `RabbitHoleWorld.svelte`: Radio-Kapitel ersetzt, Kapitel "The fall", Titel "One session, song by song.". Altes Radio-CSS/JS ist noch als toter Code drin (Aufräumen später).

## Dreiundfünfzigste Etappe: Welt 07 komplett

- Kapitel 2 "Five habits": `worlds/HabitScreens.svelte`. Je Gewohnheit ein Screen mit großer Prozentzahl, Name, Beschreibung und genau einer Grafik (Wanderer: Länge, Quick visit: Startstunde, Steady: Zahl der Künstler, Loop: Opener-Songs, One-artist: Künstler mit Bildern). Altes Session-Desk (Regler, Tabs, LED) ersetzt; Median und Stay-Rate stehen nur noch in den Beats.
- Beats: "24 min" (Median, Tipp "About an hour.") vor Kapitel 2, "22 %" (gleicher Künstler, Tipp "About half.") nach Kapitel 2.
- `world01/RabbitCard.svelte`: Karte 07/08, vorne 8.309 Sessions, hinten längste Session, häufigste Gewohnheit, meistgenutzte Startstunde, wer am häufigsten eröffnet.
- Brücke "Enter world 08" (`expectation`).
- `scripts/fetch_world_images.py`: Session-Pfade holen jetzt die Cover der Songs (`pathways[].tracks`, vorher wurden sie wegen falschem Feldzugriff übersprungen).
- Toter Code: altes Radio-CSS/JS in `RabbitHoleWorld.svelte` noch vorhanden.

## Vierundfünfzigste Etappe: Welt 07 "The fall" näher an Wrapped (mehr Rabbit Hole)

- `RabbitDive.svelte` neu gestaltet nach den Wrapped-Referenzen (Aura-Bögen, Komet-Streaks, rundes Bild mit lila Ring, Lavendel-Schrift in Syne): Komet-Streaks fliegen dauerhaft von der Mitte nach außen und werden mit der Tiefe mehr, der neue Song zoomt aus der Ferne heran, frühere runde Cover fliegen groß und unscharf nach außen vorbei, Aura an Ober- und Unterkante wird mit der Tiefe stärker, leichtes Korn.
- "Fall in" ist jetzt blau (Verlauf #8fa4ff zu #6b6cf5), Steuerung und Schrittzahl innerhalb der Bühne.

## Fünfundfünfzigste Etappe – Ruhigerer Dive, Reihenfolge, Regler-Diagramme, Beat-Reihenfolge
- RabbitDive: 14 statt 30 Kometen, langsamer und gedämpft; verschwommene Geister-Cover entfernt; Cover kleiner. Neu: Verlaufsleiste mit den letzten 6 Songs als nummerierte runde Cover (ältester links, anklickbar) plus Fortschrittsleiste mit einem Strich pro Song (Rückkehrer orange markiert, klickbar).
- HabitScreens: wieder Hardware-Look – Drehregler mit Prozentwert, ON-AIR-Panel, LED-Balkensäulen, LED-Liste für Loop, Chrome-Ringe für Fokus-Artists.
- BeatScreen: neue Reihenfolge Frage → eigener Tipp → (nach ca. 2,6 s) Fakt mit Zählanimation, Tipp durchgestrichen. Alle 11 Guess-Beats auf `ask=` umgestellt (Tipp-Texte sind Platzhalter).

## Sechsundfünfzigste Etappe – Dive-Bühne, Pfad weg, Stempeltisch (Welt 08), Flip-Archiv
- RabbitDive: Aura nur noch in Violett/Blau (keine Grün-/Gelbtöne); Verlaufsleiste + „Fall in“ unter der Bühne; Jahresfilter mit Loop-Session je Jahr.
- Eintritts-Karten (WorldPack, Variante „door“) als Torbogen ohne Symbole, damit sie sich von den Sammelkarten unterscheiden.
- TimelinePath (mitlaufender Pfad) aus App.svelte entfernt; Datei bleibt liegen.
- Welt 08: Flip-Kalender ersetzt durch Stempeltisch (Karteikarten, „Stamp it“, Stempel + Messung, Zähler, „Stamp the rest“). Neue Sammelkarte 08/08 (`ExpectationCard`), erscheint nach dem letzten Stempel.
- Neues Archiv (`CardArchive`): sieben Sammelkarten hängen an Messingschienen und klappen beim Antippen um (Rückseite: Erinnerung vs. Messung). Ersetzt die zweite WorldPack-Instanz am Ende.

## Siebenundfünfzigste Etappe – Nur 2026, Wrapped-Aura, geführte Welt 08, schwingendes Archiv
- RabbitDive: Jahresfilter entfernt, nur Sessions aus 2026. Hintergrund nach Wrapped: dunkles Violett mit weichen Bögen oben/unten (Violett, Hellblau, ein dünner Grünstreifen).
- CardArchive: Karten schwingen leicht an den Ringen (pausiert beim Hover); Flip jetzt horizontal (rotateY).
- Welt 08: Stempeltisch ersetzt durch geführten Ablauf: eine Karte pro Bildschirm, „Check the data“, Messung mit Skala (Not supported / Mixed / Supported), „Next guess“, Fortschrittspunkte, danach Sammelkarte 08/08.

## Achtundfünfzigste Etappe – Eingangs-Türen, echtes Archiv, Zeitreise-Wellen, Session-Legende
- WorldPack: Eintritts-Karten ohne Rückseite (`TradingCard flippable={false}`), pulsierende Ringe, kreisender Lichtpunkt, atmende Nummer; Enter-Button kompakt statt volle Breite. Hörprobe: `public/samples/<id>.mp3` (Fallback: synthetisches Motiv), Anleitung in `public/samples/README.txt`.
- CardArchive zeigt jetzt die echten Sammelkarten (Prop `bare`/`width` an allen Card-Komponenten); `ExpectationCard` und `expectationData.js` teilen sich die Daten mit Welt 08.
- RabbitDive: Zeitreise-Wellen (ausdehnende Ringe) statt Streifen, Farblegende unter dem Balken (Künstler-Farben, Anzahl, orange Rahmen = bereits gehört), Session-Summary (Songs, Artists, Minuten, Rückkehrer, meistgehörter Artist).
- Hörproben: `scripts/fetch_previews.py` holt pro Welt eine 30-s-Probe über die öffentliche iTunes Search API (Spotify liefert keine preview_url mehr) und schreibt `src/lib/data/worlds/previews.json`; WorldPack spielt sie bei „Sound on“ beim Hover und zeigt Titel und Artist an. Ohne Eintrag gilt weiter `public/samples/<id>.mp3`, dann das synthetische Motiv.

## Neunundfünfzigste Etappe – Songauswahl, Archiv-Layout, Dust raus
- `fetch_previews.py`: feste Auswahl `PICKS` (Billie Jean / Michael Jackson, I Just Don't Know You Yet / Absolutely, It's Goin' Down / Dove Cameron, Something Just Like This / The Chainsmokers, Winter Woman. / RAYE, What Am I Doing It For? / Amma, Don't Wake Me Now / Felicia Lu), kein Datenordner mehr nötig.
- CardArchive: Reihe 1 mit vier, Reihe 2 mit drei gleich breiten Spalten (Karten rutschen bei schmaleren Fenstern nicht mehr nach unten).
- Returning: Staub-Effekt (Overlay auf den Hüllen, Hinweistext, Zusatz-CSS) entfernt.

## Sechzigste Etappe – Hörproben sofort + Eintritts-Songs

- **Hover-Probe startet direkt:** `soundFx.js` hat jetzt `preload(src)` (Audio-Elemente werden vorab geladen und wiederverwendet), `playSample` wartet nur auf Metadaten, wenn nötig, und blendet in ~0,2 s ein (vorher Download erst beim Hovern). Ein Klick aufs Pack schaltet den Ton an (Nutzergeste) und lädt alle Türkarten-Proben vor; „Sound off“ bleibt als Schalter.
- **Eintritts-Hörprobe je Welt:** `WorldEntrance.svelte` zeigt „Hear a bit“ (Equalizer-Kreis, Titel · Artist). Songs sind andere als bei den Türkarten (`PICKS_ENTRY` in `scripts/fetch_previews.py`, Schlüssel `<welt>:entry` in `previews.json`). Probe stoppt, wenn der Einstieg aus dem Bild scrollt.
- Entry-Songs: 02 RAYE „Click Clack Symphony.“, 03 Agnes „Here Comes The Night“, 04 Taylor Swift „The Fate of Ophelia“, 05 benny blanco „Eastside“, 06 RAYE „I Will Overcome.“, 07 Absolutely „No Audience“, 08 Agnes „Fingers Crossed“.
- Ohne `previews.json`-Einträge erscheint der Button nicht (kein toter Button).
- Songauswahl angepasst (Annikas Wünsche): Türkarte Rhythm = Amber Mark „Mixer“; Einstieg Returning = Maggie Rogers „Overdrive“, Rabbit = BLACKPINK „GO“, Expectation = BTS „Merry Go Round“. „When I Rip“ ist in der History nicht auffindbar (Artist unklar), daher nicht eingebaut.
- „When I R.I.P.“ ist von Labrinth (2022 gehört, 2026 zurück) → Einstieg Returning; Maggie Rogers „Overdrive“ wandert in den Einstieg Eras (erstmals Jan 2024).
- fetch_previews.py: Titelabgleich robuster (Punkte/Apostrophe egal, mehrere Suchbegriffe), kein Ersatzsong mehr bei Nichtfund. Anlass: Labrinth „When I R.I.P.“ wurde durch „Never Felt So Alone“ ersetzt.
- fetch_previews.py: zusätzliche Artist-Suche (bis 200 Titel) und Kandidatenausgabe bei Nichtfund (Labrinth, Dove Cameron wurden nicht gefunden).
- Apple (DE) hat für Dove Camerons „It's Goin' Down“ keine Probe und „When I R.I.P.“ von Labrinth nicht → Eras-Tür: „Too Much“, Returning-Einstieg: benny blanco „Eastside“.

## Einundsechzigste Etappe – Hörproben überall (live gesucht)

- **Neu:** `src/lib/audio/preview.js` (`findPreview(title, artist)`: iTunes Search API direkt im Browser, Treffer werden im localStorage gemerkt; ohne Titel = bekannter Song des Artists) und `hardware/SongPreview.svelte` (kleiner Play-Button mit Equalizer; sucht beim Sichtbarwerden vor, damit der Klick sofort startet; ohne Treffer erscheint nichts). `soundFx.js` hat `subscribe()`, damit Buttons wissen, welcher Song läuft.
- **Eingebaut:** Rabbit-Dive (aktueller Song der Session), Skips (gewählter Song), Record Crate und Invisible favourites (World 05), Decks A/B und Déjà vu (World 04, Hörprobe = bekannter Song des Top-Artists), RAYE-Tapes (Solo, Features, First heard).
- **Welt-Einstieg:** Button erscheint jetzt auch ohne `previews.json` (Fallback `data/entryPicks.js`, live gesucht).
- **Record-Crate-Rahmen:** Cover in den Sleeves hatten abgerundete Ecken und Schatten (`.cov`), die Selektor-Klasse war falsch (`.cover`); jetzt `border-radius: 0; box-shadow: none`.

## Zweiundsechzigste Etappe – Songs starten von selbst
- Welt-Einstieg: Song startet automatisch, sobald der Einstieg zu >50 % im Bild ist (einmal pro Besuch, 30 s); Klick auf den Button pausiert/startet. Beim Verlassen stoppt er.
- `SongPreview` hat `auto`: startet, wenn der Song sichtbar und die Probe geladen ist (Skips, Record Crate); pausierbar. Rabbit-Dive, Invisible favourites, Decks, Déjà vu, Tapes bleiben bewusst manuell (zu viele Wechsel/gleichzeitige Buttons).
- `soundFx.js`: erste Nutzergeste irgendwo schaltet den Ton an (außer Nutzerin hat ihn selbst aus), `subscribeEnabled`; Autoplay-Ablehnung des Browsers spielt kein Ersatz-Motiv mehr. `WorldPack` synchronisiert „Sound on/off“ damit.

## Dreiundsechzigste Etappe – Nahtlose Übergänge
- Ursache der Kanten: Abschnitte hatten unterschiedliche Grundfarben und harte Ränder (Pack-Aura endete unten abrupt auf #0b0716, flache Kapitel `.tw-sec.flat` hatten keinen Auslauf, RAYE-Kapitel rot auf dunkel, Welt-Einstieg endete in seiner eigenen Farbe).
- Fix: gemeinsame Grundfarbe #100B1E. `WorldPack` löst sich unten (30vh) in #100B1E auf; `.tw-sec.flat` und `.tw-glow` laufen oben/unten aus (world.css); RAYE-Kapitel (`.rye`) mit Auslauf-Layer; `WorldEntrance` mit Innenschatten unten; `RayeReveal` mit Auslauf unten.
- Gemessen (Playwright, Farbdifferenz an jeder Nahtstelle): vorher bis 24, RAYE bis 18, übrige bis 9; jetzt alles ≤ 4.

## Vierundsechzigste Etappe – Einstiege, RAYE-Auftritt, passende Songs
- **Sofort sichtbar:** `WorldEntrance` und `BeatScreen` blenden Inhalte zeitgesteuert ein, sobald die Seite im Bild ist (vorher scrollgebunden, man musste ein Stück weiterscrollen).
- **Eigene Hintergründe:** 02 Uhr (24 Stundenbalken, Zeiger), 03 Orbit (Kern, kreisende Punkte), 08 Skala (Erwartung gestrichelt vs. Messung); 04 Vinyl, 05 Sleeves (jetzt unten rechts, ohne Textüberlappung, „BACK AGAIN“), 06 Vorhang, 07 Sog.
- **Autoplay:** Start wird erst als erledigt gewertet, wenn der Ton wirklich läuft; wird er vom Browser geblockt, startet er mit der ersten Geste. Proben laufen bis zum Ende (Apple liefert maximal 30 s), nicht in Schleife.
- **Decks:** Song = meistgehörter Song des Top-Artists im gewählten Zeitraum (`data/worlds/deck_tracks.json`, aus der History berechnet; Julien Bam: „Zahnfee“).
- **Déjà vu:** ein Button „Hear the link“ im Similarity-Panel = der Song, den beide Tage gemeinsam haben (`deja_tracks.json`, 211 Paare), mit Erklärtext.
- **RAYE-Auftritt (RayeReveal):** Frage im Dunkeln → Scheinwerfer → R-A-Y-E leuchten nacheinander auf → „My most played artist“ mit Zähler. Schriftzug zentriert (`min(21vw, 40vh)`), kein abgeschnittenes E mehr.

## Fünfundsechzigste Etappe – Hintergrundzahl lesbar, Autoplay in Schleife
- `WorldEntrance.svelte`: Die große Welt-Nummer sitzt jetzt oben rechts, frei von der Überschrift, mit kräftigerer Kontur (70 %) und leichter Füllung, damit man sie sofort erkennt.
- Entry-Songs laufen in Schleife (`loop`), solange man im Einstieg bleibt; Pause jederzeit möglich. Kapitel-Vorschauen (`SongPreview`) liefen bereits in Schleife.
- Kopfhörer-Symbol: Konzept besprochen (Startbildschirm, Sound-Schalter, Play-Symbol), noch nicht gebaut.

## Sechsundsechzigste Etappe – alle Songs zuverlässig, Hover, Stopp beim Weiterscrollen, Layout-Fixes
- `audio/preview.js` neu: erst `previews_all.json` (vorab geholt), dann Browser-Cache, dann gedrosselte Live-Suche (eine Anfrage nach der anderen, Wiederholung bei Fehlern, bereinigter Titel ohne „(feat. …)“, Original vor Acoustic/Live/Sped-up). Ursache der fehlenden Songs: viele Anfragen gleichzeitig und Titel mit Klammern („Wild Ones (feat. Sia)“).
- `scripts/fetch_all_previews.py` (neu): holt Hörproben für alle Songs der Website nach `src/lib/data/worlds/previews_all.json`, fortsetzbar.
- `hardware/hoverPlay.js` (neu): Hover startet die Probe (RAYE-Kassetten inkl. Features, Invisible Favourites); Rabbit Hole: jeder neue Song der Session startet automatisch (`auto`).
- `SongPreview`: stoppt, sobald die Stelle aus dem Bild gescrollt ist.
- `WorldEntrance`: Rabbit-Hole-Einstieg mit „Champion“ (BLACKPINK); gespeicherte Probe wird nur genutzt, wenn sie zum gewünschten Song passt (Eastside nicht mehr als Acoustic).
- Layout: Fader beginnen auf gleicher Höhe (Namenszeile reserviert), Amp-Tuch passt (Cover/Logo kleiner, Zeile mit Sessions umbrochen), Déjà-vu-Song als eigene Kapsel unter dem Regler, ruhige Scheibe hinter den Covern (kein Drehen), Beat-Seiten zeigen den Fakt nach 0,9 s statt 2,6 s.

## Siebenundsechzigste Etappe – Kuratierung (keine Nicht-Musik), neue Türkarten-Songs
- `scripts/curate_non_music.py` (neu, wiederholbar): entfernt Comedy (Hirschhausen, Barth, Tall, Panzer, Mittermeier, Krebs, Astor), Hörspiele/Kinderaudio, Naturgeräusche, Schlaf-/Meditations- und Stock-Musik (Fruits Music u. a.) aus Gravity, Eras (Decks, Déjà-vu-Tage), Sessions, Rabbit-Hole-Sessions (Songliste und Schritte neu indiziert, überwiegend betroffene Sessions entfallen). Gesamtsummen bleiben bis zum nächsten Export unverändert.
- Türkarten-Songs: RAYE „WHERE IS MY HUSBAND!“, Rabbit Hole „Blame Game“ (Amma), Expectation „TRIGGER“ (Agnes); `WorldPack` holt abweichende Proben automatisch (previews_all.json bzw. live).
- `fetch_all_previews.py`: nutzt die Zertifikatslogik von `export_hourly_top_tracks.py` (SSL-Fehler auf dem Mac).

## Achtundsechzigste Etappe – Treffer-Auswertung der Hörproben
- Auswertung von `previews_all.json`: 1084 von 1382 Songs mit Probe, 298 ohne (viele Remixe/Live-Fassungen, einzelne RAYE-Songs wie Black Mascara., Five Star Hotels, Environmental Anxiety, Body Dysmorphia). Sechs Fehltreffer entfernt (z. B. „Genesis, pt. iii“ für „pt. ii“, „Ego Vincere“ für „Ego“, „Heaven Wins Again“ für „Heaven“).
- `fetch_all_previews.py` und `audio/preview.js`: nur noch exakter Titel (Zusätze wie „(feat. …)“ oder „- Live“ erlaubt, aber Original bevorzugt); zusätzlich letzte Suche über alle Songs des Artists (einmal pro Artist). `--retry` versucht alle bisherigen Nicht-Treffer erneut.

## Neunundsechzigste Etappe – Schleife, Beat-Puls, Formen-Gradients, zweite Hörproben-Quelle
- `soundFx.playSample`: Schleife jetzt nativ (`audio.loop`) plus Watchdog und Lautstärke-Wiederherstellung nach dem Ausblenden; getestet mit 3-s-Probe, die nach 8 s weiter läuft und pulsiert.
- Beat-Puls: `soundFx.pulse` (Svelte-Action) setzt `--pulse` (0..1) am Element der laufenden Probe. Die Schläge kommen aus einer Bass-Analyse der Probe (Tiefpass 150 Hz, Peaks); erlaubt der Server das Auslesen nicht, schlägt der Puls mit einem festen Tempo aus dem Songtitel (zeigt „es läuft“, nicht den echten Beat). Eingesetzt bei `SongPreview` (Play-Scheibe wächst, Ring) und den Türkarten in `WorldPack` (Ringe, Ziffer-Kontur); nicht in den World Entries.
- `hardware/ShapeGlow.svelte` (neu): liest `--a1..--a3` des Kapitels und zeichnet über `Aura` je Kapitel eine andere Form (blobs, bands, sun, waves, rays, pills, ribbon, rings); ersetzt die 15 leeren `tw-glow`-Flächen. `Aura` rechnet nur noch, solange sie im Bild ist.
- `fetch_all_previews.py`: Deezer als zweite Quelle, wenn Apple nichts hat; `--retry --deezer-only` holt nur die bisherigen Nicht-Treffer nach.
- Fehlende Hörproben: Deezer-Lauf hat 1189 von 1381 Songs gefüllt. Von den 145 Rest-Zeilen sind die meisten Hörbücher (Hanni und Nanni, Die drei !!!, Ponyhof, Elena …), die nur in der Uhr-Welt stehen und dort bewusst bleiben, und Fassungen (Remix, Live, Sped Up, Radio Edit). Für Fassungen nutzt `fetch_all_previews.py` und `audio/preview.js` jetzt die Probe des Originals (`original: true`).
- `scripts/analyse_beats.py` (neu): berechnet je Hörprobe die Schlag-Zeitpunkte (afconvert/ffmpeg + Bass-Peaks) nach `beats.json`; `soundFx` pulsiert damit im echten Beat, ohne dass der Browser die Datei auslesen muss (Test: Kick alle 0,5 s → 0,5/1,0/1,5 …). Fallback: Live-Analyse, dann festes Tempo.
- Nach dem Deezer-Lauf: 1385 Hörproben, 32 ohne Treffer (12 Songs, Rest Hörspiele). `audio/preview.js` liefert für Hörspiel-/Fokus-Artists bewusst keine Probe (der Original-Fallback hätte sonst eine andere Folge der Reihe gespielt).
- Beat-Analyse: bei ~110 der Deezer-Proben antwortete der Server mit 403 (Deezer-Links sind signiert und laufen ab / werden begrenzt). `analyse_beats.py` holt bei 403 über Titel + Artist eine frische Adresse. `audio/preview.js` löst Deezer-Einträge zur Laufzeit frisch auf (JSONP, gedrosselt, pro Sitzung gemerkt; `soundFx.aliasBeat` ordnet die Schläge der alten Adresse zu), Apple-Links bleiben unberührt.

## Siebzigste Etappe – sichere Hörproben, neue Wanderer-Session
- `scripts/localize_previews.py` (neu): sichert die Hörproben der Deezer-Songs als `public/previews/<id>.mp3`, trägt den lokalen Pfad in `previews_all.json` ein und berechnet die Beats gleich aus der Datei. Damit spielen diese Songs unabhängig von ablaufenden Deezer-Links. `audio/preview.js` löst lokale Pfade mit `BASE_URL` auf (GitHub Pages) und ordnet die Beats zu; getestet mit einer lokalen Testdatei (Anfrage an `previews/test.mp3`, Puls läuft).
- `scripts/audit_previews.py` (neu): zeigt zu Suchbegriffen die gespeicherte Probe (Titel, Anbieter, Link erreichbar) und listet Songs mit abweichendem Titel bzw. ohne Probe.
- Rabbit Hole „The wanderer“: statt der Session von Dez. 2021 (lauter unbekannte Songs) die Session vom 5. Mai 2022 (45 Songs, 45 Künstler, 140 Minuten; u. a. As It Was, We Found Love, The Nights, Cool for the Summer, Can’t Hold Us). Auswahl aus den Rohdaten: Wanderer-Muster, jeder Song mindestens 12-mal gehört. `sessions.json` und `sessions_by_year.json` (2022) angepasst; die neuen Songs brauchen noch Hörproben (`fetch_all_previews.py`).
- Fehler behoben: Der Hörbuch-Filter in `audio/preview.js` (und `localize_previews.py`) erkannte „elena“ auch in „Selena“ und sperrte alle Selena-Gomez-Songs (Rise, Me & My Girls, Who Says). Jetzt als ganzes Wort (`\belena\b`); im Browser-Test mit allen zehn „Back again“-Songs nachgestellt und geprüft.

## Einundachtzigste Etappe – Regler fahren beim Scrollen, Wanderer aus 2026
- `HabitScreens`: Die fünf Regler laufen, sobald sie im Bild sind, mit leichtem Nachschwingen von 0 auf ihren Wert (Bogen und Nadel), die Prozentzahl zählt mit; beim Verlassen springen sie zurück und laufen beim nächsten Mal wieder (`prefers-reduced-motion`: sofort der Endwert). Browser-Test: 0 % → Endwert, Bogen 0° → Endwinkel.
- „The wanderer“ (Session-Pfad, Kapitel 1) jetzt aus 2026: 26. Mai 2026, 62 Songs, 52 Künstler, 183 Minuten, jeder Song mindestens 8-mal gehört (u. a. 360, Story of My Life, Human Nature, Smooth Criminal, Taylor Swift, Stromae, Avicii). Im Jahresvergleich bleibt 2022 mit der Session vom 5. Mai 2022; 2026 hat dieselbe wie der Hauptpfad. Neue Songs brauchen Hörproben: `fetch_all_previews.py`.
- Rückfall „On Spotify“: `spotify_ids.json` (neu, 66 KB) ordnet allen 1251 Songs der Seite die Spotify-Kennung aus der eigenen Hörhistorie zu. Hat ein Song weder bei Apple noch bei Deezer eine Hörprobe, zeigt `SongPreview` statt des Play-Buttons einen „On Spotify“-Button, der den Spotify-Player direkt auf der Seite öffnet (30 s, mit Spotify-Login ganzer Song; Start per Klick, kein Autoplay/Hover/Schleife/Puls). Browser-Test: Rise ohne Probe → Button → Player mit der richtigen Kennung.

## Spotify-Player-Modus (alle Songs über den Spotify-Player)
- `src/lib/audio/spotifyPlayer.js`: ein einziger sichtbarer Spotify-Embed (unten rechts), gesteuert über die iFrame-API (loadUri/play/pause/seek); Loop per seek(0) kurz vor Ende.
- `soundFx.playSample` kennt `spotify:`-URIs; startet Spotify nicht innerhalb ~4 s, springt automatisch die gespeicherte Apple-/Deezer-Probe als Alternative ein (`registerAlt`/`altOf`).
- `preview.js`: `SPOTIFY_MODE = 'all' | 'fallback' | 'off'` (aktuell 'all'). IDs aus `spotify_ids.json` (1251 Titel).
- Puls: im Spotify-Modus fester Takt (keine echten Beats, Spotify liefert keine Audio-Daten); Positionsbezug über `spPos()`.
- Getestet mit gemockter Spotify-API (t83 Start/Stopp/Wechsel/Puls, t84 Fehlstart → Apple-Rückfall). Echter Dienst nicht testbar.
- Spotify-Player: eingeklappt als 58-px-Kapsel unten links, kleiner „+“/„–“-Knopf klappt ihn auf (300×80) und wieder zu.
- Rabbit Hole: Pille „The wanderer“ fehlte (Label in sessions_by_year.json für 2022/2026 ergänzt). Cover: neues Skript `scripts/fetch_track_covers.py` holt fehlende Song-Cover (Spotify oEmbed über Song-ID, sonst iTunes) und ergänzt `track_covers.json`; ohne Cover zeigt der Kreis weiter das Künstlerbild.
- Beat-Puls komplett entfernt (soundFx-Beat-Engine, `use:pulse` in WorldPack/SongPreview, `aliasBeat` in preview.js). Behalten: Loop, Aura-Atmen. `beats.json` und `scripts/analyse_beats.py`/`check_beats.py` sind jetzt ungenutzt (Repo-Cleanup).
- Ende der Seite: CardArchive als „Ausgang“ – drei Portalringe ziehen sich beim Einblenden zurück, Schienen fahren auf, die sieben Karten gleiten nacheinander von der Seite auf ihre Schiene (Reihe 1 von links, Reihe 2 von rechts), danach pendeln sie wie zuvor. Seriennummern der Karten auf „01–07 / 07“ korrigiert (Awards-Karte entfällt).
- `scripts/fetch_track_covers.py` holt 79 fehlende Song-Cover (curl statt urllib); track_covers.json auf 1147 Einträge.
- Ausgang überarbeitet: neue `PortalExit.svelte` nutzt denselben Tunnel-Shader und dieselben Texturen wie der Einstieg (`portal/capsule.jpg`, `tunnel.jpg`), nur rückwärts (p 0,93 → 0) über 320 vh Scroll; am Ende steht die Glaskapsel mit „Back outside.“, dann Überblendung ins Kartenarchiv (Linienringe aus CardArchive entfernt). Nur Tunnelpass, keine Partikel/Post-Pass; bei „Bewegung reduzieren“ oder ohne WebGL entfällt die Strecke. Reihenfolge in App.svelte: ExpectationWorld → PortalExit → CardArchive.
- Karten-Flip: Sichtbarkeitswechsel von Vorder-/Rückseite von .2 s auf .095 s gesetzt (= 90°-Durchgang der Flip-Kurve), vorher schien die Vorderseite ~0,1 s durch bzw. die Rückseite fehlte; `will-change: transform` am Flipper.
- Archiv: Karten gleiten langsamer ein (2,2 s je Karte, 0,7 s Versatz).
- Sammlung neu gedacht: statt einer Sammelkarte je Welt jetzt **eine Karte je Kapitel (20)**, am Ende der Seite im Archiv nach Welt auf Schienen sortiert (02: 4, 03: 3, 04: 3, 05: 3, 06: 4, 07: 2, 08: 1). Die Welt-Endkarten (Result-/Gravity-/Eras-/Returning-/Raye-/Rabbit-/ExpectationCard) sind aus den Welten entfernt; die Auflösung kommt erst im Archiv.
- Neu: `src/lib/data/collection.js` (alle Kartenwerte aus denselben Daten wie die Kapitel), `world01/ChapterCard.svelte` (Vorderseite eine Zahl, Rückseite Datenblatt), `CardArchive.svelte` neu (je Welt eine Schiene, jede fährt beim Einblenden auf, Karten gleiten nacheinander ein, 2,4 s je Karte). Die alten 7 Weltkarten-Dateien sind ungenutzt (Repo-Cleanup).
- Seriennummern „01–20 / 20“; Kartenkopf zeigt „Chapter x of y“.
