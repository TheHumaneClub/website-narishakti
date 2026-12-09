document.querySelectorAll('.coll').forEach(function (g) {
  if (g.dataset.ready) return; g.dataset.ready = '1';
  var cards = [].slice.call(g.querySelectorAll('.coll-card')), per = +g.dataset.per || 16;
  var pages = Math.ceil(cards.length / per), page = 1, nav = g.querySelector('.coll-pages');
  var dlg = g.querySelector('dialog'), body = dlg.querySelector('div');
  function show() {
    cards.forEach(function (c, i) { c.hidden = Math.floor(i / per) + 1 !== page; });
    nav.innerHTML = '<button type="button" data-go="-1"' + (page < 2 ? ' disabled' : '') + ' aria-label="Previous">‹</button> <span>Page ' + page + ' of ' + pages + '</span> <button type="button" data-go="1"' + (page >= pages ? ' disabled' : '') + ' aria-label="Next">›</button>';
  }
  if (pages > 1) { nav.hidden = false; show(); nav.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b && !b.disabled) { page += +b.dataset.go; show(); } }); }
  function open(card, push) {
    body.innerHTML = card.querySelector('template').innerHTML; dlg.showModal();
    if (push) history.pushState(null, '', card.getAttribute('href'));
  }
  function close() { if (dlg.open) dlg.close(); }
  g.addEventListener('click', function (e) { var c = e.target.closest('.coll-card'); if (c) { e.preventDefault(); open(c, true); } });
  dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.closest('.coll-close')) close(); });
  dlg.addEventListener('close', function () { if (location.search) history.replaceState(null, '', location.pathname); });
  var want = new URLSearchParams(location.search).get('title');
  if (want) cards.some(function (c, i) {
    if (c.dataset.title.toLowerCase() === want.toLowerCase()) { page = Math.floor(i / per) + 1; if (pages > 1) show(); open(c, false); return true; }
  });
});
