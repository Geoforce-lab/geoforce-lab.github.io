// Load local photos. Missing files retain the existing placeholder.
document.querySelectorAll('[data-photo]').forEach(img => {
  const show = () => {
    img.hidden = false;
    const slot = img.closest('.portrait, .gallery-photo');
    if (slot) {
      const placeholder = slot.querySelector('.photo-placeholder');
      if (placeholder) placeholder.hidden = true;
      const link = img.closest('.full-photo');
      if (link) {
        link.href = img.dataset.photo;
        link.hidden = false;
      }
    }
  };
  img.removeAttribute('loading'); // Hidden image elements must be requested before they can be revealed.
  img.addEventListener('load', show, {once: true});
  img.src = img.dataset.photo;
  if (img.complete && img.naturalWidth) show();
});

// Keep the navigation visible and highlight the current section.
const header = document.querySelector('.site-header');
const links = [...document.querySelectorAll('nav a[href^="#"]')];
const sections = links.map(a => document.querySelector(a.getAttribute('href')));
function updateHeader() {
  document.documentElement.style.setProperty('--header-height', `${header.offsetHeight}px`);
}
function updateSection() {
  const threshold = header.getBoundingClientRect().bottom + 65;
  let active = 0;
  sections.forEach((section, i) => {
    if (section.getBoundingClientRect().top <= threshold) active = i;
  });
  if (window.scrollY > 0 && window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 3) active = links.length - 1;
  links.forEach((a, i) => {
    if (i === active) a.setAttribute('aria-current', 'location');
    else a.removeAttribute('aria-current');
  });
}
let scheduled = false;
function refresh() {
  if (scheduled) return;
  scheduled = true;
  requestAnimationFrame(() => { updateSection(); scheduled = false; });
}
updateHeader();
if ('ResizeObserver' in window) new ResizeObserver(() => { updateHeader(); refresh(); }).observe(header);
window.addEventListener('resize', () => {updateHeader(); refresh();}, {passive: true});
window.addEventListener('scroll', refresh, {passive: true});
window.addEventListener('load', refresh, {once: true});
window.addEventListener('hashchange', refresh);
refresh();
