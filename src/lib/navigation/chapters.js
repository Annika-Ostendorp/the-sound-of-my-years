/**
 * The Sound of My Years – canonical navigation map.
 * Scene numbers follow the NEW 01–08 narrative. Old internal names remain
 * stable: #top (capsule), #rhythm (first data world).
 * Do not mark a chapter as live before its destination exists.
 */
export const CHAPTERS = Object.freeze([
  { id: 'capsule', number: '01', anchor: 'top', title: 'Where does this start?', shortTitle: 'The Portal', status: 'live', period: '2018–2026', blurb: 'Eight years of my listening, folded into one tunnel.' },
  { id: 'rhythm', number: '02', anchor: 'rhythm', title: 'When do I listen the most?', shortTitle: 'My day', status: 'preview', period: '2026', blurb: 'My loudest hour, and what I skip.' },
  { id: 'gravity', number: '03', anchor: 'gravity', title: 'Whom do I keep orbiting?', shortTitle: 'Artists', status: 'preview', period: '2026', blurb: 'The artists that pull, and who shows up together.' },
  { id: 'eras', number: '04', anchor: 'eras', title: 'How did my taste change?', shortTitle: 'Eras', status: 'preview', period: '2018–2026', blurb: 'Eight years, sorted into the eras I never named.' },
  { id: 'returning', number: '05', anchor: 'returning', title: 'What came back?', shortTitle: 'Comebacks', status: 'preview', period: '2018–2026', blurb: 'Songs I dropped for years and found again.' },
  { id: 'raye', number: '06', anchor: 'raye', title: 'Who stayed?', shortTitle: 'RAYE', status: 'preview', period: '2018–2026', blurb: 'The one artist I never stopped playing.' },
  { id: 'rabbit-hole', number: '07', anchor: 'rabbit-hole', title: 'Where did one song take me?', shortTitle: 'Sessions', status: 'preview', period: '2026', blurb: 'The sessions where one song turned into hours.' },
  { id: 'expectation', number: '08', anchor: 'expectation', title: 'Did I guess right?', shortTitle: 'Expectations', status: 'preview', period: '2026', blurb: 'What I assumed about my listening, against the data.' }
]);

export const isChapterAvailable = (chapter) => chapter.status !== 'planned';
export const getChapter = (id) => CHAPTERS.find((chapter) => chapter.id === id) ?? null;

/** Only navigate to an actual, released DOM destination. */
export function navigateToChapter(chapter, reducedMotion = false) {
  if (typeof document === 'undefined' || !chapter || !isChapterAvailable(chapter)) return false;
  const target = document.getElementById(chapter.anchor);
  if (!target) return false;
  target.scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth', block: 'start' });
  return true;
}
