# Redesign-Plan nach Wrapped 2026 (Stand 3.12.2026, Abgabe 11.12.)

## Was Wrapped 2026 stark macht (aus 30 Screenshots)
1. **Eine Aussage pro Bild, ein Satz als Auftakt** („Du bist stark gealtert.“ → riesige Zahl 64 → ein Erklärsatz). Kein Dashboard, nie zwei Datenfragen gleichzeitig.
2. **Aura-Hintergründe**: weich verlaufende, pulsierende Ringe/Wellen in Neon auf Schwarz; sie sind Stimmung, nie Information.
3. **Behälter statt Diagramme**: Top-Artists als Sammelkarten, Alben als Stapel zum Wischen, Playlists als Collage, Rang 1–5 als Liste mit Pointe.
4. **Persönlichkeit durch Sprache**: Sound-Status („Verheiratet“), „Mach dich bereit, Annika“, „Zwischen dir und … hat es sofort Klick gemacht“.
5. **Zeitreisen-Momente**: erster Song des Jahres mit Uhrzeit, Countdown ab 1. Januar, Jahres-Zeitleiste mit Künstlerin.
6. **Zahl mit Einordnung**: 56.744 Minuten → „unter den Top 3 %“.

## Was davon übernommen wird – in unserem Stil
- Dunkel (Graphit) + **irisierende Metallfolie** als Signatur statt Neon-Regenbogen; Farbe erscheint als Licht auf Metall.
- Pro Kapitel: **Auftakt-Satz → eine große Zahl → Einordnung → (optional) Detail**.
- **Sammelkarten** (`hardware/TradingCard.svelte`): 3D-Neigung, Folienglanz, Rückseite = „Die Rechnung dahinter“.
- **Gegenüberstellung Erinnerung vs. Messung** bleibt das, was Wrapped nicht macht (Wrapped zeigt nur Messung).
- Eigene Zeitachse 2018–2026 statt nur einem Jahr.

## Inhaltliche Überschneidungen (Befund)
- W01 hat 5 „Wann“-Kapitel (Uhr, Wochentage/Fingerabdruck, Jahreszeiten, Skips, Check): Uhr und Fingerabdruck zeigen beide Tageszeitmuster → zusammenlegen oder klar trennen.
- Die Frage „Spiele ich meist bekannte Künstler oder finde ich Neues?“ steht in zwei Kapiteln (Gravity-Dateien) → ein Kapitel entfernen.
- „Was war meine Vermutung?“ (Check/Expectation) kommt mehrfach → in den Dia-Eröffner/Zettel verlagern.
