// Shared behaviour for every song page: tap a word for its meaning, tap a line for its translation.
const lines = [...document.querySelectorAll('.line')];
const allButton = document.querySelector('.show-all');

function setOpen(line, open) {
  line.querySelector('.meaning').hidden = !open;
  const toggle = line.querySelector('.toggle');
  toggle.setAttribute('aria-expanded', open);
  toggle.textContent = open ? 'Hide' : 'Translation';
  const allOpen = lines.every(l => !l.querySelector('.meaning').hidden);
  allButton.textContent = allOpen ? 'Hide all translations' : 'Show all translations';
  allButton.dataset.open = allOpen;
}

const isOpen = line => !line.querySelector('.meaning').hidden;

const card = document.createElement('div');
card.className = 'card';
card.id = 'word-card';
card.setAttribute('role', 'status');
card.hidden = true;
document.body.append(card);
let current = null;

function closeCard() {
  if (current) current.setAttribute('aria-expanded', 'false');
  current = null;
  card.hidden = true;
}

function openCard(word) {
  closeCard();
  current = word;
  word.setAttribute('aria-expanded', 'true');
  const head = document.createElement('b');
  head.lang = 'bn';
  head.textContent = word.dataset.head || word.textContent;
  const source = document.createElement('small');
  source.textContent = 'dict' in word.dataset ? 'Samsad dictionary' : 'My gloss';
  card.replaceChildren(head, word.dataset.gloss, source);
  card.hidden = false;
  const at = word.getBoundingClientRect();
  const rightmost = document.documentElement.clientWidth - card.offsetWidth - 16;
  card.style.left = `${Math.max(16, Math.min(at.left, rightmost)) + scrollX}px`;
  card.style.top = `${at.bottom + scrollY + 10}px`;
}

for (const word of document.querySelectorAll('.word')) word.setAttribute('aria-expanded', 'false');

for (const line of lines) {
  setOpen(line, false);
  line.querySelector('.toggle').addEventListener('click', () => { closeCard(); setOpen(line, !isOpen(line)); });
  line.querySelector('.lyric').addEventListener('click', event => {
    if (event.target.closest('.word') || String(getSelection())) return;
    closeCard();
    setOpen(line, !isOpen(line));
  });
}

allButton?.addEventListener('click', () => {
  closeCard();
  const open = allButton.dataset.open !== 'true';
  for (const line of lines) setOpen(line, open);
});

document.addEventListener('click', event => {
  const word = event.target.closest('.word');
  if (word) word === current ? closeCard() : openCard(word);
  else if (!event.target.closest('.card')) closeCard();
});
document.addEventListener('keydown', event => { if (event.key === 'Escape') closeCard(); });
addEventListener('resize', closeCard);

// Light and dark button. Pages start light; the reader's choice is remembered.
const themeButton = document.createElement('button');
themeButton.type = 'button';
themeButton.className = 'theme';

function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  themeButton.textContent = theme === 'dark' ? 'Light mode' : 'Dark mode';
}

setTheme(localStorage.getItem('songbook-theme') === 'dark' ? 'dark' : 'light');
themeButton.addEventListener('click', () => {
  const theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  setTheme(theme);
  localStorage.setItem('songbook-theme', theme);
});
document.body.prepend(themeButton);

// Inside the songbook: a way back to the poet's songs, and source links that open in a new tab.
for (const link of document.querySelectorAll('a[href^="http"]')) { link.target = '_blank'; link.rel = 'noopener'; }
if (window.parent !== window) {
  const back = document.createElement('button');
  back.type = 'button';
  back.className = 'back';
  back.lang = 'bn';
  back.textContent = `← ${document.querySelector('meta[name=song-poet-bn]').content}`;
  back.setAttribute('aria-label', `Back to the songs of ${document.querySelector('meta[name=song-poet]').content}`);
  back.addEventListener('click', () => window.parent.postMessage('songbook-back', '*'));
  document.body.prepend(back);
}
