const rail = document.querySelector('.rail-nav');
const chapterLinks = [...rail.querySelectorAll('a[href^="#"]')];
const chapters = chapterLinks.map(link => document.getElementById(link.hash.slice(1)));
const toggle = document.querySelector('.rail-toggle');
const narrow = matchMedia('(max-width: 820px)');
const search = document.querySelector('#record-search');
const hits = document.querySelector('.search-hits');
const status = document.querySelector('.search-status');

function setMenu(open) {
  toggle.hidden = !narrow.matches;
  toggle.setAttribute('aria-expanded', String(open));
  rail.hidden = narrow.matches && !open;
}

function selectChapter(moveFocus) {
  const active = chapters.find(chapter => '#' + chapter.id === location.hash) || chapters[0];
  chapters.forEach(chapter => { chapter.hidden = chapter !== active; });
  chapterLinks.forEach(link => {
    if (link.hash === '#' + active.id) link.setAttribute('aria-current', 'page');
    else link.removeAttribute('aria-current');
  });
  toggle.textContent = 'Chapters · ' + active.querySelector('h2').textContent;
  setMenu(false);
  if (moveFocus) {
    active.focus({preventScroll: true});
    active.scrollIntoView({block: 'start'});
  }
}

toggle.addEventListener('click', () => setMenu(rail.hidden));
narrow.addEventListener('change', () => setMenu(false));
window.addEventListener('hashchange', () => {
  if (chapters.some(chapter => '#' + chapter.id === location.hash)) selectChapter(true);
  else if (!location.hash) selectChapter(false);
});
rail.addEventListener('click', event => {
  const link = event.target.closest('a');
  if (link && link.hash === location.hash) selectChapter(true);
});
document.querySelector('.book-search').hidden = false;
search.addEventListener('input', () => {
  const query = search.value.trim().toLocaleLowerCase();
  hits.replaceChildren();
  const matches = query ? chapters.filter(chapter =>
    [...chapter.children].filter(el => !el.matches('nav')).some(el => el.textContent.toLocaleLowerCase().includes(query))
  ) : [];
  for (const chapter of matches) {
    const result = document.createElement('li');
    const link = document.createElement('a');
    link.href = '#' + chapter.id;
    link.textContent = chapter.querySelector('h2').textContent;
    link.addEventListener('click', () => {
      search.value = '';
      hits.replaceChildren();
      status.textContent = '';
      if (location.hash === link.hash) selectChapter(true);
    });
    result.append(link);
    hits.append(result);
  }
  status.textContent = query ? matches.length + (matches.length === 1 ? ' chapter found' : ' chapters found') : '';
});
selectChapter(false);
