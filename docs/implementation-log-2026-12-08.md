# Implementation-Log 8. Dezember 2026

- Archiv am Seitenende umgebaut: statt 20 Karten an Stangen jetzt **7 Kassetten** (je Welt eine), klein im Regal (wie Tapes mit Papier-Label, Rollen drehen beim Hover). Klick holt die Kassette als große Karte in die Mitte (Einflug aus der Position der Kassette), der Rest der Seite wird unscharf und abgedunkelt (`backdrop-filter`). Die große Karte zeigt alle Kapitel der Welt mit Zahl und Datenblatt (`data/collection.js`, unverändert). Bedienung: Klick außerhalb, ×, Esc schließen; Pfeiltasten/Pfeilknöpfe wechseln die Kassette; Fokus geht zurück auf die Kassette. Reduzierte Bewegung: keine Animation.
- `world01/ChapterCard.svelte` entfernt (ersetzt). Ungenutzt bleiben die sieben alten Weltkarten-Dateien in `world01/` (Cleanup).
- Balken-Welle bei Gravity Kapitel 3 wieder verworfen (Stand wie zuvor).
