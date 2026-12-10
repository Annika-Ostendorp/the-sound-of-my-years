# Etappe 2 – Einbau

Zip ins Projektroot entpacken (überschreibt die gelisteten Dateien). Danach: `npm run dev`.

## Wichtig: RhythmWorld.svelte
In meiner Projektkopie (Stand 23.11.) fehlen der "Afternoon peak"-Pfeil und der Bereich
"What the data knows", die du in deinen Screenshots hast. Deine lokale Version ist neuer.
Deshalb habe ich **deine RhythmWorld.svelte nicht überschrieben**. In `reference/` liegt nur eine
angepasste Kopie meines Stands zum Vergleichen. Bau die vier Änderungen bei dir von Hand ein:

1. Imports ergänzen
```js
import PeakCallout from './fatfish/PeakCallout.svelte';
import DataVsMemory from './fatfish/DataVsMemory.svelte';
import { cinematicReveal } from '../motion/cinematicReveal.js';
```
2. Alten Peak-Pfeil/-Label löschen. Direkt nach dem `</svg>` der Uhr (innerhalb von `.dial-wrap`) einfügen:
```svelte
<PeakCallout
  target={lineFor(peakPosition, selectedHours[peakPosition]).outer}
  label={selectedPeriod === 'PM' ? 'Afternoon peak' : 'Morning peak'}
  value={`${formatHour(offset + peakPosition)} · ${selectedHours[peakPosition].toFixed(1)} min avg.`}
  muted={hasSelection}
/>
```
`target` ist der äußere Endpunkt des höchsten Balkens in Uhr-Koordinaten (viewBox 900). Wenn dein
`lineFor` anders heißt oder skaliert (sqrt), übergib einfach dessen `outer`-Punkt.
3. Kinematisches Aufbauen: in `onMount` die `gsap.from(...)`-Schleife über `.rhythm-appear` ersetzen durch
```js
const revealDisposers = [];            // vor dem if (!reduced) anlegen
gsap.utils.toArray('.rhythm-appear').forEach((element) => {
  const h = cinematicReveal(element, { y: 40, blur: 12, start: 'top 94%', end: 'top 62%',
                                       lock: element.classList.contains('chapter-intro') });
  if (h?.destroy) revealDisposers.push(h.destroy);
});
// im Cleanup: revealDisposers.forEach((d) => d());
```
4. Den Footer "WHAT I REMEMBER" (`<footer class="reflection …">`) und den Block "WHAT THE DATA KNOWS" durch `<DataVsMemory />` ersetzen.
Texte lassen sich per Props ändern (`memoryNote` ist ein Platzhalter).

## Schrift
`Mansalva` (Handschrift) ist in `index.html` geladen, als `--font-hand` in `app.css`. Gefällt sie dir nicht,
ändere nur diese eine Zeile; Alternativen: Caveat Brush, Reenie Beanie, Covered By Your Grace.

## Was ich nicht prüfen konnte
Kein Browser, keine GPU: Flüssigkeit, Optik und die Pfeil-Positionen sind ungetestet.
Alle Svelte-Dateien kompilieren mit dem Compiler deines Projekts. Stellschrauben bei Leistung:
`PARTICLES` und `pixelRatio` in `PortalJourney.svelte`.
