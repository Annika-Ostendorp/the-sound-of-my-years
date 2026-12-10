import portal from '../../data/portal_data.json';
import sessions from '../../data/worlds/sessions.json';

  // Alle Zahlen stammen aus src/lib/data (raye.yearly, gravity.artists, returning, sessions); Quelle je Karte in "src".
export const worlds = [
  { id: 'rhythm', to: 'rhythm', no: '02', title: 'My day', glyph: 'clock', tint: ['#E8803F', '#2a1408', '#FFB98E'], hero: '17:00', unit: 'my loudest hour',
    q: 'When do I listen to music the most?', guess: 'In the evening, after dinner.', measured: 'The peak is at 17:00, in the late afternoon.', src: 'rhythm_2026_preview.json' },
  { id: 'gravity', to: 'gravity', no: '03', title: 'Artists', glyph: 'orbit', tint: ['#9a6be0', '#1d1040', '#C39BFF'], hero: '3.9×', unit: 'RAYE over #2',
    q: 'Whose music pulls me in the most?', guess: 'Several, fairly evenly.', measured: 'RAYE: 7,386 minutes, #2 has 1,891.', src: 'gravity.json' },
  { id: 'eras', to: 'eras', no: '04', title: 'Eras', glyph: 'vinyl', tint: ['#4f8fd0', '#10203f', '#8FCBFF'], hero: '8', unit: 'eras',
    q: 'Did my taste change, or only my playlists?', guess: 'Hardly.', measured: 'Eight eras with changing leaders.', src: 'eras.json' },
  { id: 'returning', to: 'returning', no: '05', title: 'Comebacks', glyph: 'crate', tint: ['#5f9a80', '#10261e', '#8DB8A2'], hero: '158', unit: 'strong comebacks',
    q: 'Which songs found their way back?', guess: 'Only the big hits.', measured: '158 songs came back after a break of at least 365 days.', src: 'returning.json' },
  { id: 'raye', to: 'raye', no: '06', title: 'RAYE', glyph: 'star', tint: ['#c8283e', '#3a0a16', '#F25C6E'], hero: '16 %', unit: 'of my minutes in 2026',
    q: 'Who stayed when everything else moved on?', guess: 'RAYE. I already know that.', measured: '2024: 2.7 %. 2026: 16.3 %.', src: 'raye.json', sample: { src: '/raye/berlin-concert.mp4', from: 40 }, photo: portal.raye.image },
  { id: 'rabbit', to: 'rabbit-hole', no: '07', title: 'Rabbit hole', glyph: 'radio', tint: ['#7a6fe6', '#16123a', '#A29BF0'], hero: sessions.sessionCount.toLocaleString('en-US'), unit: 'sessions in 2026',
    q: 'Where does one song lead me?', guess: 'Further and further from where I started.', measured: `A typical session lasts ${Math.round(sessions.medianMinutes)} minutes.`, src: 'sessions.json' },
  { id: 'expectation', to: 'expectation', no: '08', title: 'Expectations', glyph: 'check', tint: ['#d4488f', '#3a0f2a', '#FF7AC6'], hero: '7', unit: 'guesses',
    q: 'Did I guess myself right?', guess: 'Mostly.', measured: 'The reveal comes in the last chapter.', src: 'reveal.json' },
];

