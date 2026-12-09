// Zeitgesteuertes Einblenden: sobald das Element ins Bild kommt, blendet es in ~0,9 s auf (kein Scroll-Scrub).
// So ist ein Einstieg oder Zwischenscreen sofort komplett lesbar, sobald er auftaucht. Optionen: y, delay (s), blur.
export function appear(node, { y = 26, delay = 0, blur = 10 } = {}) {
  if (typeof window === 'undefined' || matchMedia('(prefers-reduced-motion: reduce)').matches) return {};
  node.style.opacity = '0'; node.style.transform = `translate3d(0, ${y}px, 0)`; node.style.filter = `blur(${blur}px)`;
  const io = new IntersectionObserver(([e]) => {
    if (!e.isIntersecting) return; io.disconnect();
    node.style.transition = `opacity .9s ease ${delay}s, transform 1s cubic-bezier(.16,1,.3,1) ${delay}s, filter .9s ease ${delay}s`;
    requestAnimationFrame(() => { node.style.opacity = '1'; node.style.transform = 'none'; node.style.filter = 'none'; });
  }, { threshold: 0.01 });
  io.observe(node);
  return { destroy() { io.disconnect(); node.style.opacity = node.style.transform = node.style.filter = node.style.transition = ''; } };
}
