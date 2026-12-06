const container = document.getElementById('univer-container');
if (container) {
  const button = document.createElement('button');
  button.type = 'button'; button.className = 'studio-load-button';
  button.textContent = document.documentElement.lang === 'en' ? 'Load interactive spreadsheet' : 'Charger le tableur interactif';
  container.replaceChildren(button);
  let started = false;
  const start = async () => {
    if (started) return;
    started = true; button.disabled = true;
    button.textContent = document.documentElement.lang === 'en' ? 'Loading spreadsheet…' : 'Chargement du tableur…';
    try { await import('./main.js'); }
    catch (error) { console.error('Unable to load Excel Studio', error); button.disabled = false; button.textContent = document.documentElement.lang === 'en' ? 'Loading failed — try again' : 'Échec du chargement — réessayer'; started = false; }
  };
  button.addEventListener('click', start);
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => { if (entries.some(entry => entry.isIntersecting)) { observer.disconnect(); start(); } }, { rootMargin: '250px 0px' });
    observer.observe(container);
  } else window.addEventListener('load', () => setTimeout(start, 0), { once: true });
}
