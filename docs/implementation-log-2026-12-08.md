# Implementation-Log 8. Dezember 2026

- Archiv am Seitenende umgebaut: statt 20 Karten an Stangen jetzt **7 Kassetten** (je Welt eine), klein im Regal (wie Tapes mit Papier-Label, Rollen drehen beim Hover). Klick holt die Kassette als große Karte in die Mitte (Einflug aus der Position der Kassette), der Rest der Seite wird unscharf und abgedunkelt (`backdrop-filter`). Die große Karte zeigt alle Kapitel der Welt mit Zahl und Datenblatt (`data/collection.js`, unverändert). Bedienung: Klick außerhalb, ×, Esc schließen; Pfeiltasten/Pfeilknöpfe wechseln die Kassette; Fokus geht zurück auf die Kassette. Reduzierte Bewegung: keine Animation.
- `world01/ChapterCard.svelte` entfernt (ersetzt). Ungenutzt bleiben die sieben alten Weltkarten-Dateien in `world01/` (Cleanup).
- Balken-Welle bei Gravity Kapitel 3 wieder verworfen (Stand wie zuvor).

## Startseite (Prüfung nach Checkliste)
- Navbar: im Ruhezustand nur Logo + Titel (kleine Pille); beim Hovern/Fokus klappt sie mit den Welt-Punkten und Explore auf. Tooltips der Punkte zeigen Nummer, Kurztitel und einen Satz (`blurb` je Welt in `navigation/chapters.js`). Touch-Geräte (ohne Hover) behalten die volle Pille. Nach dem Runterscrollen bleibt die kleine Pille mit der aktuellen Welt.
- Hero: „Ready to listen back?“ entfernt; neue Unterzeile „Eight years of my own Spotify history, turned into a journey.“ unter dem Titel. Leitfrage rechts unverändert.
- Startseite/Navbar: Ruhezustand der Pille = nur Wellen-Logo + aktuelle Position („03 Artist Universe“), ohne Punkte und ohne Explore, auf jeder Scrollposition. Beim Drüberfahren oder per Tastatur klappt sie auf (Titel „The Sound of My Years“, die acht Welt-Punkte mit Tooltip aus Nummer, Titel und einer Zeile, Explore). Touch-Geräte ohne Hover behalten die volle Pille. Hero: Zeile „Eight years of my own Spotify history, turned into a journey.“ unter dem Titel.
- Startseite: kursive Leitfrage ~25 % größer, weiß mit hellem Pfirsich für „more than I do?“ und stärkerem Schatten; neuer Skip-Button „Skip to the worlds ↓“ (Pillen-Button unten rechts, springt zu Welt 02, Tastatur-Fokus sichtbar); Explore durch ein immer sichtbares Hamburger-Menü (runder Knopf rechts neben der Pille, öffnet dieselbe Welten-Leiste, aria-label „Open the journey menu“).
- Navbar: Beim Hover/Fokus auf einen Punkt erscheint der Titel („03 · Artist Universe“) an der Stelle des Punktes statt in einer Extra-Box. Die Seitenleiste zeigt unter jeder Welt eine Zeile Erklärung. Hamburger-Knopf (rechts oben, immer sichtbar) statt „Explore“. Hero: kursive Zeile weiß und größer, „more than I do?“ in hellem Pfirsich; Button „Skip to the worlds ↓“ unten rechts.
- Altes „SKIP TO THE CARDS ↓“ aus PortalJourney entfernt (doppelt zum neuen Button „Skip to the worlds“ im Hero). Portal im Ruhezustand bewegt sich stärker (PORTAL_IDLE strength .20 → .30, speed .90 → 1.10).

## Startseite: Leitfrage unter dem Portal
- `HeroContent.svelte`: "What if my music remembers more than I do?" steht jetzt einzeilig, mittig unter dem Portal (größer: clamp 1.6rem–3.6rem), weiß mit abgesetztem "more than I do?"; Skip-Button bleibt unten rechts.
- Mobil (≤900px): Frage und Skip-Button stapeln sich untereinander, Frage über dem Button.
- Fix: "Skip to the worlds" war nicht klickbar (`.hero-copy` hat `pointer-events:none`) → `.skip{pointer-events:auto}`.
- Scroll-Hinweis "Scroll to enter the portal" ist keine Pill mehr (nur Maus-Icon + Text), damit sich die Pill-Form nicht mit dem Skip-Button wiederholt.
- Inhaltsverzeichnis-Mini-Infos: `blurb` je Kapitel in `chapters.js` + `PillNavbar.svelte` (Drawer) – beide Dateien im Zip.
- Drawer: "EXPLORE" hinter den Kapiteln entfernt (nur "COMING SOON" bleibt bei geplanten Kapiteln).
- Skip-Button aus `HeroContent` nach `PortalJourney` verlegt (eigene Ebene z-index 8, wie der frühere Skip-Link; blendet mit dem Hero aus, wird dann deaktiviert). Ziel: `#pack` (Auswahl der Worlds). Leitfrage etwas tiefer, damit sie nicht auf dem unteren Portalrand liegt.
- Hero: Titel kleiner und weiter links (kein Kontakt mehr mit dem Portal), Leitfrage tiefer (unterhalb des Portalrands).
- Startseite Texte: Untertitel "Eight years of sound, decoded." + "My own Spotify data, 2018–2026, and the stories hidden in it." (das doppelte "Scroll to…" entfällt, weil der Hinweis unten schon steht). Titel größer (3,45vw) und `padding-right` am gradient-Span, damit das letzte S nicht abgeschnitten wird. Leitfrage etwas höher (unter Portalrand, über Scroll-Hinweis).
- Inhaltsverzeichnis: Kapiteltitel jetzt als Fragen, neue kurze Beschreibungen, kürzere Navi-Namen; Drawer-Überschrift "Eight chapters. Start anywhere."; Kopfzeile "CONTENTS" statt "ARCHIVE".
- Skip-Button: Text "Skip to the worlds" -> bleibt im Code bis Namensentscheidung "Skip the portal".

## Portal: Fragen als Erinnerungsfetzen
- Schwebende Polaroid-Karten entfernt (`cardData = []`, Static-Karten-Liste entfernt).
- Die vier Fragen sind keine Glaskarten mehr: nur Eyebrow (jetzt Kapitelverweis: → 02 MY DAY / → 05 COMEBACKS / → 06 RAYE / → 04 ERAS · DÉJÀ VU), große Frage und ein dunkler weicher Schleier für Lesbarkeit. Waveform, "Keep scrolling", Hypothesis-Tag, Fortschrittsbalken entfernt.
- `QuoteArt.svelte`: pro Frage genau ein Motiv (Stundenring / ein Cover / RAYE-Porträt / zwei Kurven), ohne Bildunterschriften; weich maskiert, verschwommen (schärft sich beim Einrasten leicht), schwebt langsam.
- Ankunft: Untertitel "Seven worlds. Start wherever you like."; "Scroll to explore the data" entfernt.
- Portal-Fragen überarbeitet: Eyebrows entfernt; Text UND Motiv schärfen sich gemeinsam (Blur 16px→0, leichtes Herangleiten/Skalieren, wie eine auftauchende Erinnerung). Motive eigenständig kaum noch verschwommen, größer (13rem), deckender.
- Neue Fragen: "I thought I knew when I really listen." / "Did some songs ever really leave?" / "I assumed RAYE was always there. Was she?" / "Did two days of mine sound exactly the same?"
- Portal abgeschlossen: vier Fragen als Text für Screenreader; Skip-Button nach dem Ausblenden `visibility:hidden` (nicht mehr per Tab erreichbar); Scroll-Hinweis ~14px, Skip ~15px, Ankunfts-Overline größer; Begriffe vereinheitlicht ("Worlds", Overline "01 · THE PORTAL", Titel "Eight years. Seven worlds."); eine Akzentfarbe (Pfirsich #FFD9BF) für hervorgehobene Wörter; Ankunfts-Untertitel in Instrument Serif (Designsystem).
- Portal-Fragen: Text blendet von links nach rechts ein (Maske `--wipe`, zusätzlich Blur/Herangleiten); Frage 1: animierte Uhr (Stundenring + Zeiger); Frage 2: drei Cover der längsten Pausen, leicht gedreht; Frage 4: zwei Tagesprofile (SAT/SUN) mit Fläche, die sich beim Einrasten übereinanderschieben. `--lock` jetzt weich über die ganze Einblendung.
- Portal Frage 1: aufgeräumtes Zifferblatt (12 Striche, laufende Zeiger) mit orangem Sektor bei meiner lautesten Stunde statt Balkenring; Frage 2: Cover 2 und 3 voll deckend, weniger Überlappung.

## Kartenauswahl (WorldPack)
- Texte: Titel/Fragen neu (My day · Which hour is really mine? / Artists · Whose music pulls me in the most? / Eras · Did my taste change, or only my playlists? / Comebacks · Which songs found their way back? / RAYE · Who stayed when everything else moved on? / Rabbit hole · Where does one song lead me? / Expectations · Did I guess myself right?); Eyebrow "Eight years · seven worlds".
- Ablenkende Ringe + kreisender Punkt und die pulsierende Zahl entfernt; Zahl bleibt statisch, Titel/Frage größer.
- Hörprobe: Start um 180 ms entprellt (vorbeistreifen startet nichts), Stopp auch beim Verlassen der ganzen Kartenreihe; `spStop()` prüft 3,5 s lang nach und pausiert erneut, falls der Spotify-Embed verspätet startet.
- Kartenauswahl: Farben reduziert – Karten im Ruhezustand neutral (dunkles Glas), eigene Weltfarbe nur bei Hover/Fokus (`glow` in TradingCard); Buttons als Outline in Pfirsich statt Pink; "you" in Pfirsich; Aura gedämpft.
- Kartenauswahl: Sound-Button aktiv in Pfirsich (statt Pink), Überschrift "Where do you wanna start?", Hintergrund-Aura wieder farbig wie zuvor.
