# Etappe 11 · Portal-Karten pro Kategorie + Einsog-Übergang + Scroll-Hinweis

Alle Dateien liegen im Zip schon in der richtigen Ordnerstruktur. Einfach in dein Projekt kopieren (überschreiben).

## Neu / geändert
- `src/lib/components/PortalJourney.svelte` (Karten, neuer Scroll-Hinweis)
- `src/lib/components/portal/Cover.svelte`, `QuoteArt.svelte`, `CardBody.svelte` (neu)
- `src/lib/components/world01/World01Intro.svelte` (Einsog-Sequenz, ersetzt die alte Intro-Datei)
- `src/lib/portal/portalContent.js` (neu)
- `src/lib/data/portal_cards.json` (jetzt: Jahr, Kategorie, Textzeile) und `portal_data.json` (neu, echte Daten)
- `scripts/export_portal_cards.py` (neu)

## Echte Bilder holen (RAYE-Porträt + Cover)
Im Projektordner, im selben Terminal-Fenster wie deine Spotify-Schlüssel (`SPOTIFY_CLIENT_ID`, `SPOTIFY_CLIENT_SECRET`):

    python3 scripts/export_portal_cards.py '/Users/annika/Downloads/Studium HM/Vorlesungen/3. Semester/Information Design/Personal Data Project/Data/Spotify Extended Streaming History-2'

Das schreibt `src/lib/data/portal_data.json` neu (inkl. Bild-URLs). Ohne Bilder zeigt die Seite Farbverlauf-Kacheln mit Initialen.
Hörspiele/Podcasts (Die drei !!!, Hanni und Nanni …) werden nur bei den "Comeback"-Songs ausgeschlossen (`--skip-artists`), damit dort Musik steht.
