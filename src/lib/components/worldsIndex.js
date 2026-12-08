import portal from '../data/portal_data.json';

  // Alle Zahlen stammen aus src/lib/data (raye.yearly, gravity.artists, returning, sessions); Quelle je Karte in "src".
export const worlds = [
  { id: 'rhythm', to: 'rhythm', no: '02', title: 'A day measured in music', glyph: 'clock', tint: ['#4a3a8c', '#1d1240', '#3a1f5c'], hero: '17:00', unit: 'my loudest hour',
    q: 'When is my day, really?', guess: 'In the evening, after dinner.', measured: 'The peak is at 17:00, in the late afternoon.', src: 'rhythm_2026_preview.json' },
  { id: 'gravity', to: 'gravity', no: '03', title: 'Artist gravity', glyph: 'orbit', tint: ['#7a2f7e', '#2a1040', '#5a1f4e'], hero: '3.9×', unit: 'RAYE over #2',
    q: 'Who pulls me in the most?', guess: 'Several, fairly evenly.', measured: 'RAYE: 7,386 minutes, #2 has 1,891.', src: 'gravity.json' },
  { id: 'eras', to: 'eras', no: '04', title: 'The eras', glyph: 'vinyl', tint: ['#3a4a9c', '#14204a', '#2a2a6c'], hero: '8', unit: 'eras',
    q: 'Did I ever really change?', guess: 'Hardly.', measured: 'Eight eras with changing leaders.', src: 'eras.json' },
  { id: 'returning', to: 'returning', no: '05', title: 'Back again', glyph: 'crate', tint: ['#9c4a5a', '#3a1428', '#6c3a3a'], hero: '158', unit: 'strong comebacks',
    q: 'Which songs come back?', guess: 'Only the big hits.', measured: '158 songs came back after a break of at least 365 days.', src: 'returning.json' },
  { id: 'raye', to: 'raye', no: '06', title: 'The one who stayed', glyph: 'star', tint: ['#a8283e', '#4a0f1c', '#7a1d2b'], hero: '16 %', unit: 'of my minutes in 2026',
    q: 'Who stayed when everything moved on?', guess: 'RAYE. I already know that.', measured: '2024: 2.7 %. 2026: 16.3 %.', src: 'raye.json', sample: { src: '/raye/berlin-concert.mp4', from: 40 }, photo: portal.raye.image },
  { id: 'rabbit', to: 'rabbit-hole', no: '07', title: 'The rabbit hole', glyph: 'radio', tint: ['#3a6a9c', '#142a4a', '#2a4a6c'], hero: '8.309', unit: 'sessions',
    q: 'Where does a song lead if I follow it?', guess: 'Further and further from where I started.', measured: 'A typical session lasts 23.6 minutes.', src: 'sessions.json' },
  { id: 'expectation', to: 'expectation', no: '08', title: 'What I expected', glyph: 'check', tint: ['#7a5a9c', '#2a1a4a', '#5a3a6c'], hero: '7', unit: 'guesses',
    q: 'Was I right about myself?', guess: 'Mostly.', measured: 'The reveal comes in the last chapter.', src: 'reveal.json' },
];

