// LAWS rules site: mobile menu, search and sortable tables. No libraries.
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

// Sortable tables: click a column heading for A-Z, again for Z-A, again for the original order.
(function () {
  // Words with an order of their own sort by rank, not alphabetically.
  var RANK = { mundane: 1, uncommon: 2, scarce: 3, fabled: 4, novice: 1, adept: 2, expert: 3, legend: 4 };

  function tokens(cell) {
    var s = cell.textContent.trim().toLowerCase()
      .replace(/[¹²³'’]/g, '')
      .replace(/(\d),(?=\d{3})/g, '$1')
      .replace(/^[−-](?=\d)/, 'neg');
    var neg = s.indexOf('neg') === 0 && /\d/.test(s.charAt(3));
    if (neg) s = s.slice(3);
    var t = (s.match(/\d+(?:\.\d+)?|[a-zà-ÿ]+/g) || []).map(function (w) { return /^\d/.test(w) ? parseFloat(w) : w; });
    if (neg) t[0] = -t[0];
    return t; // empty for a blank or a dash
  }
  function compare(a, b) {
    for (var i = 0; i < Math.min(a.length, b.length); i++) {
      var x = a[i], y = b[i];
      if (x === y) continue;
      var xn = typeof x === 'number', yn = typeof y === 'number';
      if (xn && yn) return x - y;
      if (xn !== yn) return xn ? -1 : 1;
      if (RANK[x] && RANK[y]) return RANK[x] - RANK[y];
      return x < y ? -1 : 1;
    }
    return a.length - b.length;
  }

  document.querySelectorAll('article table').forEach(function (table) {
    var tbody = table.tBodies[0];
    var heads = table.tHead ? Array.prototype.slice.call(table.tHead.rows[0].cells) : [];
    if (!tbody || tbody.rows.length < 2) return;
    if (!heads.some(function (th) { return th.textContent.trim(); })) return; // layout table, no headings
    var original = Array.prototype.slice.call(tbody.rows);

    heads.forEach(function (th, col) {
      if (th.querySelector('a')) return;
      var button = document.createElement('button');
      button.type = 'button';
      button.className = 'sort-btn';
      button.title = 'Sort by this column';
      while (th.firstChild) button.appendChild(th.firstChild);
      if (!button.textContent.trim()) button.setAttribute('aria-label', 'Sort by row name');
      th.appendChild(button);
      th.setAttribute('aria-sort', 'none');

      button.addEventListener('click', function () {
        var now = th.getAttribute('aria-sort');
        var next = now === 'none' ? 'ascending' : now === 'ascending' ? 'descending' : 'none';
        heads.forEach(function (h) { if (h.hasAttribute('aria-sort')) h.setAttribute('aria-sort', 'none'); });
        th.setAttribute('aria-sort', next);
        var rows = original;
        if (next !== 'none') {
          var dir = next === 'ascending' ? 1 : -1;
          rows = original.map(function (row, i) { return { row: row, i: i, key: row.cells[col] ? tokens(row.cells[col]) : [] }; })
            .sort(function (a, b) {
              if (!a.key.length || !b.key.length) return (b.key.length ? 1 : 0) - (a.key.length ? 1 : 0) || a.i - b.i; // blanks last
              return dir * compare(a.key, b.key) || a.i - b.i;
            }).map(function (o) { return o.row; });
        }
        rows.forEach(function (row) { tbody.appendChild(row); });
      });
    });
  });
})();
