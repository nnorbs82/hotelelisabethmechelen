/* Optional navigation highlight. All guide content and links work without JS. */
(() => {
  const links = [...document.querySelectorAll('.discover-jump a')];
  const sections = [...document.querySelectorAll('.discover-section, .discover-itinerary, .discover-faq')];
  if (!('IntersectionObserver' in window)) return;
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      for (const link of links) {
        if (link.hash === `#${entry.target.id}`) link.setAttribute('aria-current', 'true');
        else link.removeAttribute('aria-current');
      }
    }
  }, {rootMargin:'-15% 0px -65% 0px'});
  sections.forEach(section => observer.observe(section));
})();
