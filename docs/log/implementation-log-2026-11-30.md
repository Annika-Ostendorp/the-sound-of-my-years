# Implementation log · 30 Nov 2026 · Welten 03–08 + World 01 Kapitel 4

## Neu
- `scripts/music_only_rulebook.json`, `scripts/tsmy_analysis.py`: gemeinsame Regeln und Analyse (Music-only, Listen ≥30 s, Session-Lücke 30 min).
- `scripts/build_world_data.py`: erzeugt `src/lib/data/worlds/*.json` (Aggregate, `privacyReview: "pending"`).
- `scripts/build_overview_excel.py`: privates Übersichts-Excel (nicht committen).
- Schemas additiv erweitert (`schemas/*.schema.json`).
- Komponenten: `src/lib/components/worlds/` (Gravity, Eras, Returning, Raye, RabbitHole, Expectation, WorldEntrance, data.js, world.css) und `world01/SeasonsSkips.svelte`.
- `chapters.js`: Welten 03–08 auf `preview`; `App.svelte` bindet sie nach RhythmWorld ein.

## Entscheidungen
- Neue Welten nutzen die Music-only-Regeln (Hörspiele/Spoken Word raus); die World-01-Uhr bleibt unverändert.
- Abweichung zur Figma-Zahl (RAYE-Anteil 3,03 % / 16,05 % vs. 3,06 % / 16,23 %) ungeklärt.
- Abgeleitete Daten bleiben `pending`, bis Privacy-Review erfolgt ist.

## Offen
- Vite-Build und Browser-Check lokal ausführen (hier nur Svelte-Compile geprüft).
- `RayeWorld.svelte`: MEMORY-Text selbst eintragen.
- Künstlerbilder holen (nur 65 vorhanden, sonst Initialen).

## Überarbeitung nach erstem Review (gleicher Tag)
- Jede Welt hat ein eigenes Musik-Objekt: 03 Mischpult (Jog-Wheel, Fader, LEDs), 04 Plattenspieler (Epochen als Farbbänder, Tonarm), 05 Jukebox (Plattenschiene, Teller, Wahltasten, Plattenregal), 06 Bühne mit Vorhang, 07 Spirale, 08 Plattenhüllen zum Umdrehen.
- Künstlerbilder in Planeten, Kanälen, Platten und Listen (`Cover`, Initialen als Fallback).
- `WorldEntrance` mit `kind` (rings, vinyl, jukebox, curtain, spiral, sleeves) und weichen Übergängen.
- Schriftgrößen skalieren bis 2560 px Breite (`clamp` mit vw); `.tw-wrap` bis 1900 px.
- Platzhalter-Sektion `ZMemoryStack` nicht mehr in `App.svelte` eingebunden (Datei bleibt, kann gelöscht werden).

## Überarbeitung nach zweitem Review (30 Nov, 15:31)
- Nummerierung: World 01 = Portal, 02 = Rhythm of my day, 03 Gravity, 04 Eras, 05 Returning, 06 RAYE, 07 Rabbit Hole, 08 Expectation (Labels, Kommentare, Aria).
- Zeitstrahl-Punkt landet am Seitenende am Ende der Linie (`TimelinePath.svelte`, Überblendung über den letzten Viewport). `App.svelte` ruft nach Layout-Änderungen `ScrollTrigger.refresh()` auf (Pin der Scribble-Animation in World 02).
- Viewport-Kapitel-System (`world.css`: `.vch`, `.vch-head`, `.how`, `.vch-q`, `.vch-split`): jedes Kapitel passt auf 2560×1664 ohne internes Scrollen; jedes Kapitel hat THE QUESTION und eine nummerierte Anleitung.
- World 02: Scribble-Frage ergänzt; Kapitel 3 als DAW-Spuren (`Fingerprints.svelte`); Kapitel 4 als Verstärker mit Jahreszeiten-Regler (`SeasonsAmp.svelte`); Kapitel 5 als VU-Meter plus Coverflow der Skip-Paradox-Songs (`SkipsMeter.svelte`). `SeasonsSkips.svelte` entfällt.
- World 03: Mischpult langsamer, Konstellation mit lesbaren Labels, Discovery mit Liste der neu entdeckten Künstler (`newTop` in `gravity.json`, aus `tsmy_analysis.py` / `build_world_data.py`).
- World 04: einfarbig violette Platte, nur die aktive Epoche leuchtet; Jahresskala auf dem Nadelweg; Kapitel 2 als Plattenregal (zwei Epochen oder Jahre wählen, Slope-Graph); Déjà-vu kompakt.
- World 05: Jukebox mit Albumcovern; First Spark mit Kurven, Peak-Punkt und Regeltext je Typ; Invisible Favourites als Hüllen mit Album-Covern (`coverOf`).
- World 06 (RAYE): Bühnenstil nach Moodboard (Samtvorhang, Glühbirnen, Gewitterwolke mit Regen = Minuten pro Monat, Scheinwerfer auf dem Konzert-Monat, Notizbuchseite für die Erinnerung, Tracklist-Notizen). `MEMORY` weiter selbst eintragen.
- World 07/08: `.vch`-Layout, Frage und Anleitung.
- Bilder: `scripts/fetch_world_images.py` (öffentliche Spotify-Seiten oder API per Umgebungsvariablen) schreibt nur URLs in `artist_images.json` und `track_covers.json`. Ohne Bild zeigt `Cover.svelte` eine kleine Schallplatte mit Initialen. Im Sandbox-Lauf gab es kein Netzwerk: lokal ausführen.

## Offen
- Echter Vite-Build, Mobilansicht und Chrome-Check lokal (hier nur die Harness mit Svelte-Compile).
- Bei 1440×900 scrollt ein Teil der Kapitel leicht (Ziel war 2560×1664).
- „Neue Künstler“ enthält einzelne Hörspiele (z. B. Die Grundschul-Superhelden, Mentalreisen): Rulebook ergänzen oder `tsmy_analysis.py` um Include-Option erweitern.
- Abweichung der Anteile 3,03 % / 16,05 % vs. Figma 3,06 % / 16,23 % ungeklärt.

## Dritte Überarbeitung (30.11., 17:05-Feedback)
- Hörspiele/Hörbücher: 104 weitere Künstler im Regelwerk (`music_only_rulebook.json`, Erkennung über Titelmuster "Kapitel/Teil/Folge/Band" bei mind. 50 % der Plays) plus Trudi Gerster. Daten neu gebaut (gravity, eras, returning, raye, sessions, reveal). World 01 (Uhr) bleibt unverändert.
- Pills: WorldEntrance zeigt jetzt Nummer-Pill + "WORLD X" + Linie + Titel wie World 01. Portal-Ankunftskarte heißt "02 WORLD TWO", Startseite teasert das Portal als "01 WORLD ONE · THE PORTAL". RAYE ist "WORLD SIX".
- Gravity: Button in die LCD-Zeile verlegt (kein Overlap), Kapitel 2 mit Sternenfeld, Nebel, Orbitringen, Sternschnuppe und kollisionsfreier Label-Platzierung (4 Seiten, Überlappungsprüfung).
- Eras: schwarze Glanz-Schallplatte mit Rillen, Track-Lücken zwischen Epochen, Zarge, Jahresskala links neben dem Nadelweg, Platte deutlich größer. Returning: größerer Plattenteller mit großem Cover-Label.
- Rabbit Hole: größere Spirale, Kassetten zur Session-Wahl, Tape-Deck-Steuerung mit LED-Zähler, Kapitel 2 als Marshall-Verstärker (Goldplatte, Potis, LED-Charts).
- Expectation: LP-Hüllen mit herausgleitender Platte, handschriftliche Erwartung, Verdikt-Zeiger-Anzeige auf der Rückseite.
- RAYE: neues Kapitel "Albums and discoveries" (Monatsminuten je Album, Release-Linien 3 Feb 2023, 16 Okt 2023, 27 Mär 2026, eigene Erstplays, Stage-Looks). Daten: `raye.albums` aus `build_world_data.py`. Optionale Fotos: `public/raye/` (Schalter `PHOTOS`).

## Vierte Überarbeitung (RAYE live)
- Neues Kapitel "Live" in der RAYE-Welt: eigenes Konzertvideo (Berlin, 720p) und sechs Fotos plus Superbloom-Foto als Medienwand. Daneben je Live-Moment die Tagesminuten 14 Tage vor und nach dem Termin (`raye.moments`, aus `build_world_data.py`).
- Berlin-Datum aus den Foto-Metadaten: 24.01.2026. Superbloom: 30.08.2025 (Tag 1 laut öffentlichen Listen, Quellen widersprechen sich teils mit 31.08.; bitte mit eigenem Ticket prüfen, Konstante `RAYE_MOMENTS` im Build-Skript).
- Befund: An beiden Live-Tagen 0 aufgezeichnete RAYE-Minuten. Berlin: 223 min in den 14 Tagen davor, 77 danach. Superbloom: 77 davor, 4 danach.
- Album-Kapitel nutzt jetzt die Fotos als Stage-Look-Hintergrund. Raye.jpg (Pressefoto) bewusst nicht eingebaut.

## Fünfte Überarbeitung (RAYE "Her story in light")
- Kapitel 1 und 2 (Regen-Wolke, Album-Balken) ersetzt durch eine LED-Wand: eine Spalte pro Monat (ab Jan 2023), ein Block = 40 min, Farbe = Album. Sechs nummerierte Pins: Blues-Release, Live-Album-Release, Juni 2024 (Start), Superbloom, Berlin, Hope-Release. Ein Klick öffnet rechts eine Karte mit Zahlen und deinem Foto (nie beschnitten, `object-fit: contain`).
- RAYE-Welt hat jetzt 4 Kapitel: Her story in light, Live, Data and memory, The tracklist.
- Daten unverändert (`raye.albums`, `raye.moments`). Texte der Pins stehen in `MS` in `RayeWorld.svelte`.

## Sechste Überarbeitung (RAYE: Wolke, Cover, Live-Layout)
- LED-Wand wieder entfernt. Kapitel 1 ist wieder "Rain under the cloud": Gewitterwolke mit Blitz, Vorhänge, Bühnenboden, ein Tropfen pro Monat (Farbe = dominantes Album), zwei Konzert-Tickets (Superbloom, Berlin).
- Die drei Album-Cover stehen auf der Bühne beim Release-Monat. Quelle: `albumCover('raye', album.coverTrack)` aus `track_covers.json`. Fehlt der Eintrag, erscheint eine Platzhalter-Hülle mit Albumtitel.
- Live-Kapitel: Bildfläche hat jetzt feste Höhe (46vh), Bild und Video liegen absolut mit `object-fit: contain`. Hochformat-Fotos verziehen das Layout nicht mehr, Vorschaubilder sind nicht beschnitten.

## Siebte Überarbeitung (RAYE-Welt im Stil ihrer Shows)
- Referenzen (Bühnenbilder, Poster, Albumcover) nur als Inspiration genutzt, nicht eingebettet: roter Satin-Vorhang, Art-deco-Lichtkästen, Glühbirnen-Schriftzug, rote Bühnenstufen, Cloud mit Regen, Cremepapier-Poster, Jazz-Club-Tür, Messing.
- `WorldEntrance.svelte`: neuer kind `marquee` (Vorhang, Lichtkästen, RAYE-Schriftzug aus Glühbirnen, Stufen, Scheinwerfer).
- RayeWorld: schwarze Bühne mit rotem Licht; Live-Kapitel mit Gold-Rahmen und Ticket-Karten (Superbloom-Logo eingebunden); "Data and memory" als Cremepapier-Poster; Tracklist als Tür mit Messingschild "The Setlist".
- Neue Dateien in `public/raye/`: `cover-blues.jpg`, `cover-symphony.jpg`, `cover-hope.jpg` (deine Cover), `superbloom-logo.png` (dein Logo; Rechte vor Veröffentlichung prüfen).

## Achte Überarbeitung (RAYE: Videorekorder, Sucher, Kassetten)
- Intro: Layout überschneidet sich nicht mehr (Text max. 46vw, Schriftzug richtet sich nach Höhe).
- Kapitel 1 ruhiger: nur noch 2 Hinweise, Tickets nur im Zoom. Neuer Zoom "since Aug 2025" (Superbloom, Berlin, Hope-Release gut lesbar).
- Kapitel 2 "Rewind": Röhrenfernseher mit Tracking-Linien, Rauschen, Scanlines und OSD (PLAY, Datum), Videorekorder mit Kassette im Schacht, Tasten (Rewind, Play, Eject). Die beiden Tickets (Superbloom 2025 im Branding-Stil, Berlin Uber Arena im Tour-Ticket-Stil) legen die Kassette ein. Tagesbalken, 14 Tage davor/danach, darunter.
- Kapitel 3 "The viewfinder": 8-mm-Kamera (SVG), Sucher mit REC, Datum, Erinnerungstext; Filmstreifen mit Dez/Jan/Feb und Wochenbalken.
- Kapitel 4 "The tapes": Top-Songs als Videokassetten (Länge = Minuten), Tabs wie Rekordertasten, Begleit-Künstler als Kassettenrücken im Regal.
- Dein Superbloom-Ticket-Screenshot (mit Name, Mail, Code) ist NICHT eingebaut; Tickets sind nachgebaut ohne persönliche Daten.

## Neunte Überarbeitung (RAYE: drei Kassetten, neue Videos)
- Rewind-Kapitel hat jetzt drei Tapes: Superbloom 25 (Video "Escapism." + Foto), Symphony (My 21st Century Symphony, Royal Albert Hall: Black Mascara., Oscar Winning Tears., The Thrill Is Gone) und Berlin 26 (Konzertvideo, Tour-Nightclub-Ausschnitt, fünf Fotos).
- Drittes Ticket "My 21st Century Symphony" (Bordeaux/Creme, Cover, Heritage Orchestra). Die Plakat-Vorlage wurde nur als Stimmung genutzt, nicht nachgebaut.
- Symphony-Tape zeigt statt der 29 Tage die Albumzahlen (erstes Hören 23 Jun 2024, 1.050 min) und den Hinweis, dass sie nicht in der Halle war.
- Alle neuen Videos sind 100-Sekunden-Ausschnitte in 640 px (je 3,5-5,6 MB; Gesamtordner public/raye ca. 40 MB). berlin-concert.mp4 wurde von 20 MB auf 5 MB neu kodiert (Originale bleiben bei Annika).
- Überschrift: "Three tapes, two nights." Alle RAYE-Kapitel messen 1664 px bei 2560x1664.
- Rechte: Konzertausschnitte (RAH, Superbloom, Tour) vor Veröffentlichung prüfen; Ausschnitte aus Fremdvideos sind nicht ihr eigenes Material.

## Zehnte Überarbeitung (Tickets, Clips, RAYE Kapitel 1, Welt 08)
- Tickets responsiv: Größen hängen an der Ticketbreite (Container Query Units, cqw) statt an vh/vw. Kein Überlaufen mehr bei kleinen Fenstern.
- Clips auf 100 s verlängert (Superbloom, Tour/Nightclub, drei Royal-Albert-Hall-Songs). Volle Länge wäre je 8-10 MB; dafür wäre Hosting außerhalb des Repos sinnvoll.
- RAYE Kapitel 1: dunkle Gewitterwolke mit warmem Rand, Blitz (SVG, synchron zum Flash), Scheinwerferkegel auf jedem Album-Cover, dichterer Regenvorhang mit fallenden Streifen, Publikums-Silhouetten. Datenlogik unverändert (Tropfenlänge = Minuten).
- Welt 08 (Expectation vs. Reality) neu: drei Plattenhüllen = drei Hypothesen. Hülle wählen, Platte legt sich auf den Plattenspieler, Tonarm setzt auf, Nadel im Messgerät zeigt supported / mixed / not supported, Liner Notes zeigen die Zahlen. Inhalte und Daten aus reveal.json unverändert.
- Bekannt: bei 1440x900 sind einige Kapitel (auch ältere) 20-130 px höher als das Fenster; Zielgröße der Messung ist 2560x1664.

## Vor dem Commit (Bereinigung)
- PortalJourney.svelte: Texturen laden wieder über import.meta.env.BASE_URL (Fix 39e63a2 für GitHub Pages war im Arbeitsstand überschrieben). Beibehalten: "02 WORLD TWO" im Arrival-Label.
- RayeWorld.svelte: alle Asset-Pfade (/raye/...) laufen jetzt über BASE_URL, damit Bilder und Videos auch unter /<repo>/ laden.
- scripts/build_world_data.py: enthält coverTrack (sonst fehlen die Albumcover-Zuordnungen nach einem Neulauf).
- Datenbasis: excludedArtists im Rulebook von 111 auf 216 Einträge erweitert, alle sechs Daten-JSONs neu generiert (rulebookSHA256 geändert).

## Elfte Überarbeitung: Welt 07 als Radiosender
- Kapitel 1: Lautsprecher (Messingrahmen, Lochgitter) mit der Spirale; rechts Radio-Frontplatte mit Frequenzskala, rotem Zeiger, 6 Senderstasten. Dial per Maus/Tastatur (unsichtbarer Range-Input). Sendersuchlauf mit Rauschen und "TUNING…" (aus bei reduced motion).
- Kapitel 2: Sendepult mit ON AIR Lampe. Fünf Gewohnheiten sind klickbar und filtern Länge, Startstunde, Künstleranzahl und Opening-Songs. Hover zeigt Zahlen.
- Daten: `sessions.json` enthält neu `byPattern` je Gewohnheit. `scripts/build_world_data.py` erzeugt das; beides muss zusammen eingecheckt werden.
- Gemessen: beide Kapitel 1664 px bei 2560×1664.

## Zwölfte Überarbeitung: Welt 07 mehr Radio-Anmutung
- Nach Referenzfoto (Retro-Holzradio): Holzgehäuse, Goldrahmen, Lamellengitter mit der Spirale als Lautsprecher, schwarze Skalenplatte mit FM/AM/SW-Zeilen und rotem Zeiger, zwei Chrome-Drehknöpfe (VOLUME, TUNING), sechs chromfarbene Stationstasten, Henkel und Teleskopantenne.
- Bedienung unverändert: Dial per Maus/Tastatur, Tasten, Fall in. Kapitel messen 1664 px bei 2560×1664.
- Absprache: Für neue Welten frage ich vorher nach Referenzfotos.
- Nachbesserung: Rabbit-Hole-Spirale größer (Radio breiter, größere Scheiben), Skalenzahlen und Tastenbeschriftung größer und heller.

## Dreizehnte Überarbeitung: Welt 05 (Jukebox, Chart, abgenutzte Hüllen)
- Referenzen: Wurlitzer-Jukebox (Chrombogen, türkises Gitter, Plattenfächer, Schwanenhals-Tonarm, Auswahlstreifen) und Marshall-Jukebox. Nur als Inspiration nachgebaut, ohne Markennamen und ohne Fotos.
- Kapitel 1: Jukebox mit Plattenfächer, Tonarm, Auswahlstreifen (33 Songs, Codes A1…K3). Staub und Spinnweben auf der Platte wachsen mit der Stille (396 bis 2.707 Tage). Beim Wechsel fällt der Tonarm und ein Scheinwerfer blitzt auf.
- Kapitel 2: "How does a song begin?" als Chart-Blatt (Papier, Rang 1–3, Tags NEW ENTRY / SLEEPER HIT / EVERGREEN / RE-ENTRY, Kurve mit Peak-Punkt).
- Kapitel 3: Plattenhüllen aus Pappe, Ringabnutzung und Kratzer wachsen mit den Listens (relativ zur Spanne 47–83).
- Alle drei Kapitel messen 1664 px bei 2560×1664. Daten unverändert.

## Vierzehnte Überarbeitung: Welt 04 (DJ-Pult)
- Referenzen: Pioneer DDJ-FLX4, Denon Prime, DDJ-XP2 (Pads). Nur als Inspiration nachgebaut, ohne Markennamen.
- Kapitel 1: Jede Epoche hat eine eigene Farbe (Ring, Label, Titelzeile), im Label liegt das Bild des Top-Künstlers. Jahresskala entrümpelt: nur jedes zweite Jahr beschriftet.
- Kapitel 2 "Two decks": zwei Decks (A/B) mit je einer Platte und Pads (8 Epochen oder 9 Jahre). In der Mitte der Mixer mit den Top-Künstlern, die sich per Crossfader von A nach B überblenden und neu sortieren (Zahlen A → B). Mix-Knopf fährt den Fader automatisch (4 s). Slope-Graph entfällt.
- Kapitel 3: Tagesprofil als 24 Pads (eine Pad pro Stunde, Helligkeit = Hörminuten), Tonspuren-Echo flackert beim Suchen. Cosine-Gauge ersetzt durch Phasenmeter (-1 bis +1, Nadel = Ähnlichkeit).
- Alle drei Kapitel messen 1664 px bei 2560×1664. Daten unverändert.

## Fünfzehnte Überarbeitung – Welt 03 Gravity + Fix Welt 04

- **Welt 04 Fix:** Die Plattenteller im Kapitel „A/B-Test“ schrumpften auf niedrigen Fenstern zu kleinen Quadraten (`100svh - 47rem` wurde zu klein). Jetzt `max(13rem, …)` für `.plat5` und `.ring5`.
- **Welt 03 Kapitel 2 „Musical neighbours“:** Verstärker-Frontpanel (schwarzes Tolex, weiße Einfassung, goldenes Panel mit Knöpfen, runde Klinkenbuchsen, eigene Schrift statt Markenlogo). Die gewählte Künstlerin ist der Amp, Nachbarn = Buchsen. Stecker per Klick oder Ziehen ein-/ausstecken (Tastatur: Enter), Kabeldicke = gemeinsame Sessions, „↻ amp“ wechselt den Amp, Jahresfilter und „After X comes most often“ bleiben.
- **Kapitel 3:** LED-Matrix → Spektrumanalyzer (Höhe = Hörminuten des Monats, pink = neu, violett = bekannt), Hover und Sprungbuttons bleiben.
- **Kapitel 1:** Hover-Reaktion an Fadern/Knöpfen.
- Alle Kapitel 1664 px bei 2560×1664.

## Sechzehnte Überarbeitung – Welt 02 Rhythm of My Day (Tonstudio)

- **Neu `world01/StudioFrame.svelte`:** Tonstudio-Rahmen um Kapitel 1 (Listening clock) und 2 (My guess vs. the data). Holz-Akustikwand an beiden Rändern, Studiomonitor, Mikrofon mit Poppschutz, ON-AIR-Leuchte, Wanduhr mit echter Uhrzeit. Reine Dekoration (aria-hidden, sticky in den Rändern), verändert die Kapitelhöhen nicht, ab 1500 px Breite abwärts ausgeblendet. In `RhythmWorld.svelte` um `WaveformClock` + `MemoryCheck` gelegt.
- **Kapitel 3 `Fingerprints.svelte`:** Wochentage = sieben Arenen an einer Straße. Die 24 Lichter an der Fassade sind die Stunden, Wappen und Farbe zeigen die Ähnlichkeit zum Referenztag (★ Referenz, ♥ engster Zwilling), je Arena ein Setlist-Zettel (Peak-Stunde, % ähnlich). Klick auf eine Arena → der Tourbus fährt hin (Räder drehen, Fahrbahn läuft). Playhead/Play-Funktion und Texte links bleiben.
- **Kapitel 5 `SkipsMeter.svelte`:** VU-Meter → zerkratzte Schallplatte: 24 Stundensektoren, mehr frühe Abbrüche = mehr Kratzer, Nadelpunkt wandert zum gewählten Sektor, Balken unten und Play bleiben. Skip-Paradox-Scheiben bekommen Kratzer proportional zu den frühen Abbrüchen.
- Kapitel 4 (Seasons) unverändert. Alle Kapitel ≤ 1664 px bei 2560×1664.

## Siebzehnte Überarbeitung – Welt 08 Expectation (Setlist)

- `ExpectationWorld.svelte`: Plattenspieler/Hüllen-Prinzip ersetzt durch eine handgeschriebene Setlist, mit Gaffa-Tape auf einen Bühnenboden geklebt (Holzdielen, Kabel, Pedal-Ecke). Jede der drei Vermutungen ist ein Songtitel in `--font-hand`. Zeile wählen → Stift kreist sie ein, danach fällt der Stempel (✓ Supported / ~ Mixed / ✗ Not supported) und daneben steht die Kernzahl (z. B. `#1 = 7,386 min`, `x vs y min/h`, `a% → b%`). Bereits geprüfte Zeilen bleiben gestempelt („n of 3 checked“). Rechts bleiben Liner Notes mit Gauge, Zahlen und Einschränkung.
- Daten und Texte (`reveal.hypotheses`) unverändert. Kapitel 1664 px bei 2560×1664, 900 px bei 1440×900.
- Die Schrift Mansalva war in meiner Test-Umgebung nicht geladen (Ersatzschrift breiter), die echte Schrift wird eher schmaler wirken.

## Dreiundzwanzigste Etappe – Feinschliff Teil 1: weniger Info auf einen Blick

- Alle „So liest du das"-Anleitungen (`.how`, 19 Stück) sind jetzt hinter einem kleinen „How to read this"-Knopf (`<details class="disc howd">`) – geschlossen beim Ankommen, ein Klick klappt sie auf.
- Alle Methoden-Fußnoten (`.tw-note.foot`, 6 Stück) liegen hinter „Method & notes" (`.disc.noted`).
- Styles in `worlds/world.css` (`.disc`). Kapitelhöhen unverändert (alle = Viewport), der gewonnene Platz bleibt als Weißraum.

## Vierundzwanzigste Etappe – Feinschliff Teil 2: Nebentexte einklappbar

- W08: Einleitung nennt jetzt „Seven guesses"; Aria-Label und Kommentar angepasst; die Einschränkung („Caveat" + „Partially testable") pro Vermutung liegt hinter einem Knopf.
- Erklärende Nebentexte hinter `.disc.noted`: W06 (Fußnoten, Datumsnotiz, Symphony-Hinweis, 3× „fine"), W03 (Nachbar-Definition, „New"-Definition), W05 (Staub-Hinweis, Regeltext), W04 (Check-Zeile Déjà-vu), W07 (häufigste Startsongs), W02 (Captions Amp, Skips-Definition, Fingerprints-Detailtext).
- Kurze Bildschirme (≤1000 px Höhe): globale Verdichtung in `world.css`, W05 Kapitel 2 mit kleineren Kurven. Alle Kapitel passen bei 2560×1664 und 1440×900.

## Fünfundzwanzigste Etappe – Feinschliff Teil 3: Inhalte statt nur Nebentexte

- W07 Kapitel 2: statt drei LED-Diagrammen gleichzeitig ein Umschalter (How long / When they start / How many artists); „Where sessions begin" ist eingeklappt.
- W03 Kapitel 3: „Top newcomers" eingeklappt. W04 Kapitel 1: „New at the top" eingeklappt.
- Nicht angefasst: W02 Kapitel 2/3 (MemoryCheck, Tourbus) und die Portal-Karten.

## Sechsundzwanzigste Etappe – Feinschliff Teil 4

- Klassenkonflikt behoben: Aufklapp-Elemente heißen jetzt `.dsc` (vorher `.disc`, kollidierte mit der Schallplatte in W02 Kapitel 5 und W05).
- W02 Kapitel 3 (Fingerprints): Setlist-Zettel und Wappen nur beim aktiven/gehoverten Tag sichtbar.
- W03 Kapitel 2: „After X comes most often" eingeklappt.

## Siebenundzwanzigste Etappe – Fassung 2 (Tonband + Diaprojektor), erster Wurf
- Neu in `src/v2/`: `story.js` (6 Akte, 17 Folien = Frage an die Daten, Jahr-Marker an Datenjahren 2018–2026 ausgerichtet), `Prologue.svelte` (Dachboden, Kamerafahrt, Kiste öffnen, Tonband/Magazin per Drag in die Geräte, „Überspringen“), `QuestionSlide.svelte` (Frage → handschriftliche Vermutung → „Und die Daten?“), `Rig.svelte` (Zählwerk mit interpoliertem Jahr, Spulen drehen mit Scroll, Magazin-Sprungmenü), `V2App.svelte`.
- `src/main.js`: `?v=2` startet Fassung 2, sonst unverändert v1. `?v=2&skip` überspringt den Prolog.
- Übergangs-Dias: die bestehenden Kapitel werden je Folie lazy gemountet, die übrigen Kapitel der Welt per CSS ausgeblendet (noch kein `only`-Prop). Alte Kapitel-Optik (Lila in W02) bleibt, bis sie nativ ersetzt werden.
- Getestet im Harness (1440×900): Prolog-Ablauf bis Start, Fragen-Folien, Zählwerk. Nicht getestet: echter Build, Mobile, Ton.

## Achtundzwanzigste Etappe – Metall-Farbsystem + echte Regler (auf Basis von `_8.zip`)
- Farbsystem global umgestellt (Skript `remap`): alle gesättigten Farben in Komponenten/CSS/JS auf Messing, Kupfer, Silber, Stahl, Oliv-Messing abgebildet (Helligkeit bleibt). `RayeWorld.svelte` unverändert (eigene Welt); `WorldEntrance.svelte` behält Rot/Gold-Töne für die RAYE-Marquee.
- LED-Pegel (Gravity W03, 2 Dateien) von Violett-Rosa auf Bernstein→Warmweiß; Glas-Uhr-Shader (`createGlassClock.js`) von Lila/Pfirsich/Eisblau auf Silber/Messing/Stahl.
- Neu: `hardware/Knob.svelte` – drehbarer Knopf (geriffelter Messingkörper, Skala 0–10, Ziehen/Pfeiltasten/Mausrad, optional Raster-Stufen, ARIA-Slider). Eingesetzt im Radio (W07): TUNING stellt echte Sender ein, VOLUME ist Deko.
- Vorgängerstand: Feinschliff-5 (Marke/Farbe) ist in dieser Etappe enthalten.
- Neu: `hardware/DiaOpener.svelte` – Diaprojektor-Motiv aus Fassung 2 in der bestehenden Version: jedes der sieben Welten-Intros hat ein Kapitel-Eröffner-Dia (Frage an die Daten im Dia-Rahmen, Aufblitzen „klack“, Zettel „My memory“, Übergangssatz). Eingebaut in `RhythmWorld` und alle sechs Worlds-Dateien direkt nach dem Welt-Eingang.

## Neunundzwanzigste Etappe – Fundament nach Wrapped-Analyse
- Analyse der 30 Wrapped-2026-Screens: Prinzipien (ein Satz/eine Zahl/ein Bild, Aura als Datenhintergrund, Ergebnis als Sammelobjekt, Receipts, Label, Zeitreise) vs. Alleinstellung (acht Jahre, Erinnerung gegen Messung).
- Neu: `hardware/Aura.svelte` (Canvas-Metallbögen, atmen im Takt, Töne brass/silver/ember, dezenter Spektralsaum, Grain), `hardware/TradingCard.svelte` (Kippen, Glanz, Folie, Umdrehen; Slots front/back), `hardware/CardDemo.svelte` (Test: `?c=hardware/CardDemo`, Demo-Karte RAYE mit Wrapped-Werten).
- Befund: RAYE-Minuten Wrapped 7.805 vs. 7.386 in der Excel-Auswertung – Zählweise/Zeitraum klären, Methodenhinweis auf die Seite.
- Fingerprints zeigen dieselben 24 Stunden wie die Uhr (RhythmWorld rendert sie noch trotz Kommentar „entfällt“) – zum Entfernen vorgemerkt.

## Dreißigste Etappe – Kartenpack-Portal (auf Basis von `_9.zip`, deine Farben bleiben)
- Neu: `WorldPack.svelte` zwischen Portal-Flug und Welten (in `App.svelte` eingebunden): holografisches Pack („Womit fängst du an?“), öffnet per Klick oder nach 7 s im Blickfeld; acht Weltkarten als Fächer, Hover = Karte kippt + Klangprobe, Karte anklicken = umdrehen (Frage · Meine Erinnerung · Gemessen), „Hineingehen“ = Sog (Kreis-Wipe in Kartenfarbe) und Sprung zur Welt.
- Zahlen auf den Karten aus `src/lib/data`: 17:00 (Uhr-Vorschau), 3,9× (RAYE 7.385,6 min vs. Platz 2 1.890,9), 8 Epochen, 158 starke Rückkehrer, 16 % (raye.yearly 2026 = 16,3 %), 8.309 Sessions (Median 23,6 min), 7 Vermutungen.
- Neu: `hardware/soundFx.js` (Ton nur nach Klick auf „Ton an“, Web-Audio-Motiv je Welt; RAYE spielt 6 s aus `/raye/berlin-concert.mp4` ab 0:40; echte Hörproben später als `sample`-Eintrag pro Karte), `hardware/ChromeGlyph.svelte` (Chrom-Objekte), `TradingCard.svelte` umgebaut (div statt button, Tönung, Hover-Callbacks). RAYE-Karte zeigt ihr Profilbild aus `portal_data.json`.
- Nicht getan: Der alte Portal-Flug (Fundstücke/Fragenkarten) ist unverändert; Pack ist die Auswahl danach.

## Einunddreißigste Etappe — Karten beruhigt, Welt-02-Einstieg zusammengelegt, Startseite
- TradingCard: Glanz/Folie folgen dem Zeiger mit Trägheit, Kippwinkel kleiner, Lichtkegel 45 % → 24 %, Folie dezenter. Aura hinter dem Pack langsamer (bpm 11, pulse .32).
- WorldPack komplett englisch.
- Portal-Ende ("A day measured in music") zeigt nun die Überleitung "Eight years. Pick a door."; Titel + 24 Stundenbalken wandern in den einzigen Welt-02-Einstieg (World01Intro). Chips: 2 Kapitel. Fingerprints-Abschnitt entfernt.
- Hero: "Ready to listen back?" → Titel → Frage → Zeitraum, gestaffelt.

## Zweiunddreißigste Etappe — Startseite neu, Welt-02-Einstieg wie die anderen, Portal-Karten
- WorldPack wieder deutsch (Titel, Fragen, Messwerte).
- Welt 02 nutzt jetzt WorldEntrance (kind="day") mit vier Kapitel-Chips (Uhr, Vermutung vs. Daten, Seasons, Skips) und den 24 Stundenbalken; World01Intro ist nicht mehr eingebunden.
- WorldEntrance: pulsierende Kreise (rings) durch ruhige Aura ersetzt (Aura bekommt `colors`, `bg`).
- HeroContent komplett neu: Titel links (drei Zeilen), Frage rechts, Kapsel mittig; mobil Titel oben, Frage unten.
- Portal: Hypothesen-Karten im Sammelkarten-Look (Chromrand, Foil, Eckenform).

## Dreiunddreißigste Etappe — Portal beruhigt
- Portal-Flug: statt 7 wechselnder Fundstücke nur noch 3 (2018, 2022, 2026), immer Polaroid, je eines gegenüber der Hypothese.
- Startseite: Zeitraum-Info rechts entfernt, Frage kürzer; Scroll-Hinweis nur noch Pill am unteren Rand (Rad-Punkt läuft von unten nach oben), ohne Schrift/Pfeil über der Kapsel.
- Welt 02: Mini-Diagramm entfernt (überlappte die Chips). Kartentitel wieder englisch wie die Welten.
