// Die Sammlung am Ende der Seite: eine Karte pro Kapitel, gruppiert nach Welt. Alle Zahlen kommen aus denselben Daten wie die Kapitel
// (keine eigenen Werte). Vorderseite: eine Zahl, Rückseite: kleines Datenblatt. Reihenfolge = Reihenfolge der Welten.
import { gravity, eras, returning, raye, sessions, extras, nameOf, fmt, monthLabel, dateLabel } from '../components/worlds/data.js';
import { H, count } from '../components/worlds/expectationData.js';
import rhythmData from './rhythm_2026_preview.json';

const MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const hh = (h) => String(h).padStart(2, '0') + ':00';
const pc = (x) => Math.round(x * 100);
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);

// --- Welt 02 · Rhythm
const hours = rhythmData.profiles.find((p) => p.id === 'ALL').hours, tot = hours.reduce((a, b) => a + b, 0);
const peakH = hours.indexOf(Math.max(...hours)), quietH = hours.indexOf(Math.min(...hours));
const PARTS = [['Night', 0, 6], ['Morning', 6, 12], ['Afternoon', 12, 18], ['Evening', 18, 24]].map(([id, a, b]) => ({ id, share: hours.slice(a, b).reduce((x, y) => x + y, 0) / tot }));
const topPart = PARTS.reduce((a, b) => (b.share > a.share ? b : a));
const seasons = Object.entries(extras.seasonHours).map(([k, v]) => [k, v.reduce((a, b) => a + b, 0)]), sTot = seasons.reduce((a, b) => a + b[1], 0);
const sTop = seasons.reduce((a, b) => (b[1] > a[1] ? b : a)), sLow = seasons.reduce((a, b) => (b[1] < a[1] ? b : a));
const mTop = Object.entries(extras.monthPulse).reduce((a, b) => (b[1] > a[1] ? b : a))[0];
const sk = extras.skips.byHour, skHi = sk.indexOf(Math.max(...sk)), skLo = sk.indexOf(Math.min(...sk));
const para = extras.skipParadox.songs[0], para2 = extras.skipParadox.songs[1];

// --- Welt 03 · Gravity
const [a1, a2] = gravity.artists;
const wins = gravity.orbitMonths.filter((m) => m.artists[0].artistId === a1.id).length;
const pairs = gravity.connections.slice(0, 3);
const dc = gravity.discoveryComfort, dc26 = dc.filter((r) => r.month.startsWith('2026'));
const newNow = pc(dc26.reduce((s, r) => s + r.newShare * r.totalMinutes, 0) / dc26.reduce((s, r) => s + r.totalMinutes, 0));
const dPeak = dc.filter((r) => r.totalMinutes > 600).reduce((b, r) => (r.newShare > b.newShare ? r : b));

// --- Welt 04 · Eras
const list = eras.eras, longest = list.reduce((b, e) => (e.months > b.months ? e : b));
const lead = {}; list.forEach((e) => { lead[e.top[0][0]] = (lead[e.top[0][0]] ?? 0) + 1; });
const returned = Object.values(lead).filter((n) => n > 1).length;
const echo = eras.dejaVu.reduce((b, p) => (p.cosineSimilarity > b.cosineSimilarity ? p : b));
const echoRecent = pc(eras.dejaVu.filter((p) => /^(2024|2025)/.test(p.dateB)).length / eras.dejaVu.length);

// --- Welt 05 · Returning
const lng = returning.tracks.reduce((b, t) => (t.gapDays > b.gapDays ? t : b));
const ST = returning.firstSpark.types, inv = returning.invisibleFavourites, invTop = inv.reduce((b, x) => (x.listens > b.listens ? x : b));
const invTotal = inv.reduce((n, x) => n + x.listens, 0);

// --- Welt 06 · RAYE
const y = (n) => raye.yearly.find((r) => r.year === n), tops = raye.topTracks, mp = raye.matchedPeriod;
const jan = raye.monthly.find((m) => m.month === raye.concert.month);

// --- Welt 07 · Rabbit hole
const pat = sessions.patterns;

// --- Welt 08 · Expectation
const right = count('supported'), mixed = count('mixed'), wrong = count('not_supported');

const R = (label, value, c = false) => ({ label, value, cap: c });
export const worlds = [
  { n: '02', name: 'A day measured in music', glyph: 'clock', tint: ['#4a3a8c', '#1d1240', '#3a1f5c'], cards: [
    { title: 'The listening clock', hero: hh(peakH), cap: 'my loudest hour', rows: [R('Quietest hour', hh(quietH)), R('Share in that hour', pc(hours[peakH] / tot) + ' %')] },
    { title: 'My guess vs. the data', hero: pc(topPart.share) + ' %', cap: `of my listening: ${topPart.id.toLowerCase()}`, rows: PARTS.map((p) => R(p.id, pc(p.share) + ' %')) },
    { title: 'Seasons', hero: cap(sTop[0]), cap: 'my loudest season', rows: [R('Share of the year', pc(sTop[1] / sTot) + ' %'), R('Quietest season', cap(sLow[0])), R('Loudest month', MN[+mTop - 1])] },
    { title: 'Skips', hero: pc(para.earlyRate) + ' %', cap: `of ${para.title} plays end early. Still a favourite`, rows: [R('All plays ended early', pc(extras.skips.overall) + ' %'), R('Most skipping at', hh(skHi)), R('Least skipping at', hh(skLo)), R('Also skipped, still loved', para2.title, true)] }
  ] },
  { n: '03', name: 'Artist gravity', glyph: 'orbit', tint: ['#5a2a78', '#1d1240', '#6a2a54'], cards: [
    { title: 'The mixing desk', hero: (a1.minutes / a2.minutes).toLocaleString('en-US', { maximumFractionDigits: 1 }) + '×', cap: `${nameOf(a1.id)} over #2`, rows: [R(nameOf(a1.id), fmt(a1.minutes) + ' min'), R(nameOf(a2.id), fmt(a2.minutes) + ' min'), R(`Months as #1 in 2026`, `${wins} of ${gravity.orbitMonths.length}`)] },
    { title: 'Musical neighbours', hero: fmt(pairs[0].sharedSessions), cap: `shared sessions: ${nameOf(pairs[0].sourceArtistId)} + ${nameOf(pairs[0].targetArtistId)}`, rows: pairs.slice(1).map((p) => R(`${nameOf(p.sourceArtistId)} + ${nameOf(p.targetArtistId)}`, fmt(p.sharedSessions), true)) },
    { title: 'Discovery vs. comfort', hero: newNow + ' %', cap: 'of my 2026 minutes went to artists I met that month', rows: [R('Most new voices', monthLabel(dPeak.month)), R('New artists that month', fmt(dPeak.newArtists)), R('Top newcomer', nameOf(dPeak.newTop[0][0]), true)] }
  ] },
  { n: '04', name: 'The eras', glyph: 'vinyl', tint: ['#2a3a8c', '#14204a', '#4a2a6c'], cards: [
    { title: 'The record of my years', hero: list.length + ' eras', cap: 'pressed onto one record', rows: [R('First era led by', nameOf(list[0].top[0][0]), true), R('Current era led by', nameOf(list.at(-1).top[0][0]), true)] },
    { title: 'Two decks', hero: String(returned), cap: 'era leaders who came back for a second era', rows: [R('Different era leaders', Object.keys(lead).length), R('Longest era', longest.months + ' months'), R('Led by', nameOf(longest.top[0][0]), true)] },
    { title: 'Musical déjà vu', hero: echoRecent + ' %', cap: 'of my days echo 2024 or 2025', rows: [R('Strongest echo', dateLabel(echo.dateA)), R('Sounds like', dateLabel(echo.dateB)), R('Shared artist', nameOf(echo.sharedArtistId), true)] }
  ] },
  { n: '05', name: 'Back again', glyph: 'crate', tint: ['#9c4a5a', '#3a1428', '#5a2a6c'], cards: [
    { title: 'The record crate', hero: (lng.gapDays / 365).toLocaleString('en-US', { maximumFractionDigits: 1 }) + ' years', cap: 'my longest silence', rows: [R('Song', lng.track.title, true), R('Songs that came back', fmt(returning.returnsFound)), R('Came back and stayed', fmt(returning.strongReturns))] },
    { title: 'The first spark', hero: pc(ST.immediate.share) + ' %', cap: 'of my songs caught me in the first week', rows: [R('Songs looked at', fmt(returning.firstSpark.total)), R('Heard in 4+ years', fmt(ST.lasting.count)), R('Slow burners', fmt(ST.slow.count))] },
    { title: 'Invisible favourites', hero: fmt(invTotal), cap: 'listens went to songs that never charted', rows: [R('Most played unseen', invTop.title, true), R('Listens', fmt(invTop.listens)), R('Years', invTop.years)] }
  ] },
  { n: '06', name: 'The one who stayed', glyph: 'star', tint: ['#a8283e', '#3a0a16', '#7a1d2b'], cards: [
    { title: 'Month by month', hero: fmt(y(2026).minutes), cap: 'minutes of RAYE in 2026', rows: [R('2025', fmt(y(2025).minutes) + ' min'), R('2024', fmt(y(2024).minutes) + ' min'), R('First heard', `${raye.firstObserved.title} · ${dateLabel(raye.firstObserved.date)}`, true)] },
    { title: 'Rewind', hero: (mp['2026'].raye / mp['2025'].raye).toLocaleString('en-US', { maximumFractionDigits: 1 }) + '×', cap: '1 Jan to 16 Nov, 2026 vs. 2025', rows: [R('2025', fmt(mp['2025'].raye) + ' min'), R('2026', fmt(mp['2026'].raye) + ' min')] },
    { title: 'The viewfinder', hero: dateLabel(raye.concert.date), cap: 'Berlin concert', rows: [R('RAYE that month', fmt(jan.minutes) + ' min'), R('Peak month', monthLabel(raye.peak.month))] },
    { title: 'The tapes', hero: fmt(tops[0].minutes), cap: `minutes on ${tops[0].title}`, rows: [R('Next', tops[1].title, true), R('Then', tops[2].title, true), R('Closest on the shelf', nameOf(raye.neighboursAll[0][0]), true)] }
  ] },
  { n: '07', name: 'The rabbit hole', glyph: 'radio', tint: ['#3a6a9c', '#14123a', '#6a2a8c'], cards: [
    { title: 'The fall', hero: (sessions.longestMinutes / 60).toLocaleString('en-US', { maximumFractionDigits: 1 }) + ' h', cap: 'my longest session', rows: [R('Sessions', fmt(sessions.sessionCount)), R('Typical length', Math.round(sessions.medianMinutes) + ' min')] },
    { title: 'Five habits', hero: pc(pat.wanderer.share) + ' %', cap: 'of my sessions are wanderers', rows: [R('Quick visits', pc(pat.quick.share) + ' %'), R('Steady', pc(pat.steady.share) + ' %'), R('The loop', pc(pat.loop.share) + ' %'), R('One artist', pc(pat.focus.share) + ' %')] }
  ] },
  { n: '08', name: 'What I expected', glyph: 'check', tint: ['#7a5a9c', '#2a1a4a', '#a8486c'], cards: [
    { title: 'Guess, then look', hero: `${right} of ${H.length}`, cap: 'guesses were right', rows: [R('Mixed', mixed), R('Not supported', wrong), R('Guesses written first', H.length)] }
  ] }
];
export const total = worlds.reduce((n, w) => n + w.cards.length, 0);
