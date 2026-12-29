// Without JavaScript the navigation stays in the normal reading order.
const toggle = document.querySelector('button[aria-controls="navmenu"]');
const navigation = document.getElementById('navmenu');
const narrow = window.matchMedia('(max-width: 720px)');

function setMenu(open) {
  toggle.setAttribute('aria-expanded', String(open));
  navigation.hidden = narrow.matches && !open;
}

function syncWidth() {
  toggle.hidden = !narrow.matches;
  setMenu(false);
}

toggle.addEventListener('click', () => setMenu(navigation.hidden));
navigation.addEventListener('click', event => {
  if (event.target.closest('a')) setMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') {
    setMenu(false);
    toggle.focus();
  }
});
narrow.addEventListener('change', syncWidth);
syncWidth();
