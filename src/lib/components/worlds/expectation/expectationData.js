// Die sieben Vermutungen von Welt 08 (vier aus dem Portal, drei aus reveal.json), geprüft mit denselben Daten wie in den Welten 02, 05 und 06.
import { reveal, fmt, returning, raye } from '../../shared/data.js';
import rhythmData from '../../../data/rhythm_2026_preview.json';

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

// Je Vermutung eine Balkenansicht: Zeilen mit Wert, "guess" = Zeile, auf die meine Vermutung zeigt, "hit" = Zeile, die die Daten vorn sehen.
// Alle Werte kommen aus denselben Daten wie die Welten davor (keine eigenen Zahlen).
const bars = (rows, unit, fmtv) => { const mx = Math.max(...rows.map((r) => r.v)); const top = rows.findIndex((r) => r.v === mx); return rows.map((r, i) => ({ ...r, w: r.v / mx, text: fmtv(r.v), hit: i === top })); };
const P1 = (v) => (v * 100 < 1 ? (v * 100).toFixed(2) : (v * 100).toFixed(v * 100 < 10 ? 1 : 0)) + ' %';
const rm = (id) => reveal.hypotheses.find((h) => h.id === id).metrics;
const pairs = []; for (let i = 0; i < 7; i++) for (let j = i + 1; j < 7; j++) pairs.push({ a: DAYS[i], b: DAYS[j], r: corr(prof(DAYS[i]), prof(DAYS[j])) });
pairs.sort((x, y) => y.r - x.r);
const wk = pairs.find((p) => p.a === 'SAT' && p.b === 'SUN');
const tp = pairs.slice(0, 2); if (!tp.includes(wk)) tp.push(wk);
const nm = (x) => FULLD[x.a].slice(0, 3) + ' + ' + FULLD[x.b].slice(0, 3);
const PN = ['Night', 'Morning', 'Afternoon', 'Evening'];
export const VIZ = {
  'p-habits': { head: `Afternoon ${Math.round(sh[2][1] * 100)} %, evening ${Math.round(sh[3][1] * 100)} %`, title: 'Share of my listening time', rows: bars(sh.map(([, v], i) => ({ label: PN[i], v, guess: i === 3 })), '', P1) },
  'p-returning': { head: `${fmt(returning.returnsFound)} came back. ${fmt(returning.strongReturns)} stayed.`, title: 'Songs that returned after a year or more', rows: bars([{ label: 'Came back', v: returning.returnsFound, guess: true }, { label: 'Stayed', v: returning.strongReturns }], '', (v) => fmt(v)) },
  'p-raye': { head: '2021: 0.06 %. 2026: 16 %.', title: 'RAYE’s share of my minutes, per year', rows: bars(raye.yearly.filter((y) => [2021, 2024, 2026].includes(y.year)).map((y) => ({ label: String(y.year), v: y.share, guess: y.year === 2021 })), '', P1) },
  'p-twins': { head: `${nm(wk)}: ${Math.round(wk.r * 100)} % alike`, title: 'How alike two days sound (hour by hour)', rows: bars(tp.map((p) => ({ label: nm(p), v: p.r, guess: p === wk })), '', (v) => Math.round(v * 100) + ' %') },
  'raye-top-three': { head: `#1 · ${fmt(Math.round(rm('raye-top-three').top[0][1]))} min`, title: 'My most played artists in 2026, minutes', rows: bars(rm('raye-top-three').top.slice(0, 3).map(([n, v], i) => ({ label: n, v, guess: i === 0 })), '', (v) => fmt(Math.round(v))) },
  'more-music-in-daylight': { head: `${fmt(Math.round(rm('more-music-in-daylight').morningPerHour))} vs ${fmt(Math.round(rm('more-music-in-daylight').eveningPerHour))} min per hour`, title: 'Minutes per clock hour', rows: bars([{ label: 'Daylight', v: rm('more-music-in-daylight').morningPerHour, guess: true }, { label: 'Evening', v: rm('more-music-in-daylight').eveningPerHour }], '', (v) => fmt(Math.round(v))) },
  'raye-share-grew': { head: `${P1(rm('raye-share-grew').prev.share)} → ${P1(rm('raye-share-grew').now.share)}`, title: 'RAYE’s share, 1 Jan to 16 Nov', rows: bars([{ label: '2025', v: rm('raye-share-grew').prev.share }, { label: '2026', v: rm('raye-share-grew').now.share, guess: true }], '', P1) }
};

export { H };
export const count = (o) => H.filter((h) => h.outcome === o).length;
