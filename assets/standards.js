(() => {
  const root = document.documentElement;
  try { const saved = localStorage.getItem('hb-foundations-theme'); if (['light', 'dark'].includes(saved)) root.dataset.theme = saved; } catch {}
  document.getElementById('theme')?.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light';
    try { localStorage.setItem('hb-foundations-theme', root.dataset.theme); } catch {}
  });
  const filter = document.getElementById('filter');
  filter?.addEventListener('input', () => {
    const query = filter.value.trim().toLocaleLowerCase(); let count = 0;
    for (const card of document.querySelectorAll('[data-search]')) { card.hidden = !card.dataset.search.toLocaleLowerCase().includes(query); if (!card.hidden) count++; }
    document.getElementById('results').textContent = `${count} document${count === 1 ? '' : 's'}`;
  });
})();
