// Die sieben Vermutungen von Welt 08 (vier aus dem Portal, drei aus reveal.json), geprüft mit denselben Daten wie in den Welten 02, 05 und 06.
import { reveal, fmt, returning, raye } from './data.js';
import rhythmData from '../../data/rhythm_2026_preview.json';

  // Die vier Annahmen aus dem Portal, geprüft mit denselben Daten wie in den Welten 02, 05 und 06.
const hoursAll = rhythmData.profiles.find((p) => p.id === 'ALL').hours;
const PARTS = [['night', 0, 6], ['morning', 6, 12], ['afternoon', 12, 18], ['evening', 18, 24]];
const tot = hoursAll.reduce((a, b) => a + b, 0);
const sh = PARTS.map(([n, a, b]) => [n, hoursAll.slice(a, b).reduce((x, y) => x + y, 0) / tot]);
const topPart = sh.reduce((x, y) => (y[1] > x[1] ? y : x));
const prof = (id) => rhythmData.profiles.find((p) => p.id === id).hours;
const corr = (a, b) => { const n = a.length, ma = a.reduce((x, y) => x + y, 0) / n, mb = b.reduce((x, y) => x + y, 0) / n; let nu = 0, da = 0, db = 0; for (let i = 0; i < n; i++) { nu += (a[i] - ma) * (b[i] - mb); da += (a[i] - ma) ** 2; db += (b[i] - mb) ** 2; } return nu / Math.sqrt(da * db || 1); };
const DAYS = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'], FULLD = { MON: 'Monday', TUE: 'Tuesday', WED: 'Wednesday', THU: 'Thursday', FRI: 'Friday', SAT: 'Saturday', SUN: 'Sunday' };
let twin = { r: -2 };
for (let i = 0; i < 7; i++) for (let j = i + 1; j < 7; j++) { const c = corr(prof(DAYS[i]), prof(DAYS[j])); if (c > twin.r) twin = { r: c, a: DAYS[i], b: DAYS[j] }; }
const y21 = raye.yearly.find((y) => y.year === 2021);
const PORTAL = [
  { id: 'p-habits', custom: true, question: 'I thought I knew my listening habits.', expected: 'My guess: evenings are my loudest part of the day.', outcome: topPart[0] === 'evening' ? 'supported' : 'not_supported', num: `top: ${topPart[0]} ${Math.round(topPart[1] * 100)}%`, stats: [[Math.round(sh[3][1] * 100) + '%', 'evening share'], [Math.round(topPart[1] * 100) + '%', topPart[0] + ' share (top)']], observed: `My loudest part of the day is the ${topPart[0]} (${Math.round(topPart[1] * 100)}% of minutes), the evening has ${Math.round(sh[3][1] * 100)}%.`, limitations: ['Average day, all days of the recorded period.'] },
  { id: 'p-returning', custom: true, question: 'Did those songs ever really leave?', expected: 'My guess: songs I love never really go away.', outcome: 'mixed', num: `${returning.strongReturns} strong returns`, stats: [[fmt(returning.strongReturns), 'strong returns'], [returning.minimumGapDays + '+', 'days of silence first']], observed: `They did leave: at least ${returning.minimumGapDays} days of silence. But ${fmt(returning.strongReturns)} songs came back and stayed.`, limitations: [returning.strongDefinition] },
  { id: 'p-raye', custom: true, question: 'RAYE was always there. Wasn’t she?', expected: 'My guess: RAYE has been in my listening from the start.', outcome: 'not_supported', num: `2021: ${(y21.share * 100).toFixed(2)}%`, stats: [[(y21.share * 100).toFixed(2) + '%', 'share in 2021'], [fmt(y21.minutes), 'minutes in 2021']], observed: `RAYE is my top artist now, but in 2021 she was ${(y21.share * 100).toFixed(2)}% of my minutes. She arrived late.`, limitations: ['Recorded plays only; shares use music-only minutes of the year.'] },
  { id: 'p-twins', custom: true, question: 'Which days would sound the same?', expected: 'My guess: the weekend days sound alike.', outcome: twin.a === 'SAT' && twin.b === 'SUN' ? 'supported' : 'not_supported', num: `${FULLD[twin.a].slice(0, 3)} + ${FULLD[twin.b].slice(0, 3)} ${Math.round(twin.r * 100)}%`, stats: [[Math.round(twin.r * 100) + '%', `${FULLD[twin.a]} and ${FULLD[twin.b]}`], [Math.round(corr(prof('MON'), prof('TUE')) * 100) + '%', 'Monday and Tuesday']], observed: `The closest pair of days is ${FULLD[twin.a]} and ${FULLD[twin.b]} (${Math.round(twin.r * 100)}% alike).`, limitations: ['Similarity = correlation of the 24 hourly values.'] }
];
const H = [...PORTAL, ...reveal.hypotheses];

export { H };
export const count = (o) => H.filter((h) => h.outcome === o).length;
