/* Site search (tools/site_search.py). Loads /search-index.json once, on the first keystroke or when a query is in the
   address, and searches in the browser: nothing is sent anywhere. Without JavaScript the page lists where to browse. */
(function () {
  var R = document.querySelector('.sr'); if (!R) return;
  var q = R.querySelector('#sr-q'), out = R.querySelector('#sr-list'), count = R.querySelector('#sr-count'),
      more = R.querySelector('#sr-more'), none = R.querySelector('#sr-none'), items = null, loading = false, lim = 20, B = 20;
  R.classList.add('on');
  function load(cb) {
    if (items) return cb();
    if (loading) return; loading = true;
    fetch('/search-index.json').then(function (r) { return r.json(); }).then(function (d) { items = d.items || []; cb(); })
      .catch(function () { count.textContent = 'Search could not load. Try the research register instead.'; loading = false; });
  }
  function stem(w) { return w.length > 4 ? w.replace(/(ing|ed|es|s)$/, '') : w; }
  function words(s) { return s.toLowerCase().split(/[^a-z0-9\u00c0-\u024f]+/).filter(Boolean).map(stem); }
  function score(it, toks) {
    var t = words(it.t).join(' '), d = words(it.d).join(' '), w = words(it.w || '').join(' '), tw = words(it.t), s = 0;
    for (var i = 0; i < toks.length; i++) {
      var k = toks[i], got = 0;
      if (tw.some(function (x) { return x === k; })) got = 12;
      else if (tw.some(function (x) { return x.indexOf(k) === 0; })) got = 9;
      else if (t.indexOf(k) > -1) got = 6;
      else if (w.indexOf(k) > -1 && d.indexOf(k) > -1) got = 5;
      else if (d.indexOf(k) > -1) got = 4;
      else if (w.indexOf(k) > -1) got = 2;
      if (!got) return 0;
      s += got;
    }
    return s + ({Study: 8, Definition: 6, Guide: 3, 'Methods note': 3, Page: 2, Chart: 0}[it.k] || 0);
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  function run() {
    var s = q.value.trim(), toks = words(s);
    var sc = R.querySelector('.sclear'); if (sc) sc.hidden = !q.value;
    out.textContent = ''; none.hidden = true; more.hidden = true;
    if (!toks.length) { count.textContent = ''; return; }
    var hits = items.map(function (it) { return [score(it, toks), it]; }).filter(function (x) { return x[0] > 0; })
      .sort(function (a, b) { return b[0] - a[0] || a[1].t.localeCompare(b[1].t); }).map(function (x) { return x[1]; });
    count.textContent = hits.length + (hits.length === 1 ? ' result' : ' results');
    none.hidden = hits.length > 0;
    hits.slice(0, lim).forEach(function (it) {
      var li = el('li'), a = el('a', 'rt', it.t); a.href = it.u;
      li.appendChild(el('span', 'rk', it.k)); li.appendChild(a); li.appendChild(el('p', 'rd', it.d)); out.appendChild(li);
    });
    if (hits.length > lim) { more.hidden = false; more.textContent = 'Show ' + Math.min(B, hits.length - lim) + ' more of ' + (hits.length - lim); }
  }
  function save() {
    var u = new URLSearchParams(location.search), t = q.value.trim();
    if (t) u.set('q', t); else u.delete('q');
    var s = u.toString(); history.replaceState(null, '', location.pathname + (s ? '?' + s : ''));
  }
  var w = document.createElement('span'); w.className = 'sbox'; q.parentNode.insertBefore(w, q); w.appendChild(q);
  var b = el('button', 'sclear', '\u00d7'); b.type = 'button'; b.setAttribute('aria-label', 'Clear search'); b.hidden = true; w.appendChild(b);
  b.addEventListener('click', function () { q.value = ''; lim = B; run(); save(); q.focus(); });
  q.addEventListener('input', function () { lim = B; load(function () { run(); save(); }); });
  more.addEventListener('click', function () { lim += B; run(); });
  var u = new URLSearchParams(location.search).get('q');
  if (u) { q.value = u; load(run); }
  q.focus();
})();
