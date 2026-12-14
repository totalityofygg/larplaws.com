// LAWS rules site: mobile menu and search. No libraries.
(function () {
  var body = document.body;
  var btn = document.querySelector('.menu-btn');
  var scrim = document.querySelector('.scrim');
  function setNav(open) {
    body.classList.toggle('nav-open', open);
    if (btn) btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (scrim) scrim.hidden = !open;
  }
  if (btn) btn.addEventListener('click', function () { setNav(!body.classList.contains('nav-open')); });
  if (scrim) scrim.addEventListener('click', function () { setNav(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setNav(false); });

  // Keep the current page visible in the sidebar.
  var cur = document.querySelector('.toc a.current');
  if (cur && cur.scrollIntoView) cur.scrollIntoView({ block: 'center' });

  // Search
  var input = document.getElementById('q');
  var list = document.querySelector('.search-results');
  var index = null, loading = false, waiting = [];
  function load(cb) {
    if (index) return cb();
    waiting.push(cb);
    if (loading) return;
    loading = true;
    fetch('/assets/search.json').then(function (r) { return r.json(); })
      .then(function (d) { index = d; var w = waiting; waiting = []; w.forEach(function (f) { f(); }); })
      .catch(function () { loading = false; });
  }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function snippet(text, terms) {
    var low = text.toLowerCase(), at = -1;
    for (var i = 0; i < terms.length && at < 0; i++) at = low.indexOf(terms[i]);
    if (at < 0) return '';
    var start = Math.max(0, at - 40), s = text.slice(start, at + 90);
    var out = esc((start ? '…' : '') + s + '…');
    terms.forEach(function (t) {
      out = out.replace(new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig'), '<mark>$1</mark>');
    });
    return out;
  }
  function run() {
    var q = input.value.trim().toLowerCase();
    if (q.length < 2) { list.hidden = true; list.innerHTML = ''; return; }
    var terms = q.split(/\s+/);
    var hits = [];
    index.forEach(function (p) {
      var t = p.t.toLowerCase(), x = p.x.toLowerCase(), score = 0;
      for (var i = 0; i < terms.length; i++) {
        var inT = t.indexOf(terms[i]) >= 0, inX = x.indexOf(terms[i]) >= 0;
        if (!inT && !inX) return;
        score += (inT ? 10 : 0) + (inX ? 1 : 0);
      }
      if (t === q) score += 50;
      hits.push({ p: p, score: score });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    list.innerHTML = hits.slice(0, 12).map(function (h) {
      return '<li><a href="' + h.p.u + '">' + esc(h.p.t) + (h.p.s ? '<small>' + esc(h.p.s) + '</small>' : '') +
        '<span class="snip">' + snippet(h.p.x, terms) + '</span></a></li>';
    }).join('') || '<li class="none">No matches</li>';
    list.hidden = false;
  }
  if (input) {
    input.addEventListener('focus', function () { load(function () {}); });
    input.addEventListener('input', function () { load(run); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'Enter') { var a = list.querySelector('a'); if (a) location.href = a.getAttribute('href'); }
    });
  }
})();
