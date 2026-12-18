/* The Economic Node: keeps readers in their language (founder, Dec 16, 2026). build.py fills in DATA and serves this
   file as /lang.js on every page. Nothing here leaves the reader's browser: the language is kept in localStorage (no
   cookie), and the only counts are GoatCounter events with no visitor identity (the page and the language).
   - On a translated page (/es/, /pt/, /zh/, /ja/, /ko/): remembers that language.
   - On an English page, for a reader with a remembered language: links to pages live in that language go to them.
   - On an English page, a discreet notice in the reader's language (remembered, else the browser's first language,
     when it is one of ours and comes before English): a link to our reviewed translation when the page has one,
     otherwise a one-click machine translation labelled as not reviewed by us. Never an automatic redirect.
   - On a machine-translated copy (Google's translate.goog proxy): a label saying so, with a link to the original. */
(function () {
  'use strict';
  var DATA = __TEN_LANG_DATA__;   // {langs: {html_lang: {dir, gt, has, read, none, mt, mt_note, close, read_en, live: [paths]}}, origin}
  var KEY = 'ten-lang', OFF = 'ten-lang-notice-off';
  var L = DATA.langs;
  function get(k) { try { return window.localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { window.localStorage.setItem(k, v); } catch (e) {} }
  function gc(p) {   // GoatCounter event; count.js loads async, so try again shortly if it is not ready
    var n = 0;
    (function go() {
      try { if (window.goatcounter && window.goatcounter.count) { window.goatcounter.count({ path: p, title: p, event: true }); return; } } catch (e) { return; }
      if (++n < 10) setTimeout(go, 500);
    })();
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function norm(p) { p = p.replace(/index\.html$/, ''); return p.charAt(p.length - 1) === '/' ? p : p + '/'; }
  function byDir(d) { for (var k in L) if (L[k].dir === d) return k; return null; }
  function trPath(p, lang) { return '/' + L[lang].dir + (p === '/' ? '/' : p); }
  var CSS = '.lang-note{font:14px/1.5 var(--sans,system-ui,sans-serif);color:var(--ink2,#444);background:var(--soft,#f6f5f2);'
    + 'border:1px solid var(--line,#e3e1dc);border-radius:8px;padding:8px 40px 8px 12px;margin:0 0 22px;position:relative}'
    + '.lang-note p{margin:0}.lang-note .mt{font-size:13px;color:var(--ink3,#666);margin-top:2px}'
    + '.lang-note a{color:var(--acc,#b35c00);font-weight:600}.lang-note button{position:absolute;right:6px;top:6px;border:0;'
    + 'background:none;color:var(--ink3,#666);font:18px/1 var(--sans,system-ui,sans-serif);width:28px;height:28px;cursor:pointer;border-radius:6px}';
  function show(html, lang, dismissable) {
    var main = document.getElementById('main');
    if (!main) return null;
    var st = document.createElement('style'); st.textContent = CSS; document.head.appendChild(st);
    var box = document.createElement('aside');
    box.className = 'lang-note notranslate'; box.setAttribute('translate', 'no'); box.lang = lang;
    box.setAttribute('aria-label', L[lang].name);
    box.innerHTML = html + (dismissable ? '<button type="button" aria-label="' + esc(L[lang].close) + '">×</button>' : '');
    main.insertBefore(box, main.firstChild);
    if (dismissable) box.querySelector('button').addEventListener('click', function () { set(OFF, lang); box.remove(); });
    return box;
  }

  // 1. A machine-translated copy served by Google's proxy
  if (/\.translate\.goog$/.test(location.hostname)) {
    var tl = (location.search.match(/[?&]_x_tr_tl=([^&]+)/) || [])[1] || '', lang0 = null;
    for (var k in L) if (L[k].gt.toLowerCase() === decodeURIComponent(tl).toLowerCase()) lang0 = k;
    if (!lang0) return;
    var orig = DATA.origin + location.pathname;
    show('<p class="mt">' + esc(L[lang0].mt_note) + ' <a href="' + esc(orig) + '" hreflang="en">' + esc(L[lang0].read_en) + '</a>.</p>', lang0, false);
    return;
  }

  document.addEventListener('click', function (e) {   // the footer language menu: choosing English is remembered, so links stay English
    var a = e.target.closest && e.target.closest('.flang a[hreflang]');
    if (a) set(KEY, a.getAttribute('hreflang').slice(0, 2) === 'en' ? 'en' : (byDir(a.getAttribute('href').split('/')[1]) || 'en'));
  });
  var path = norm(location.pathname), seg = path.split('/')[1], here = byDir(seg);
  // 2. A translated page: remember its language
  if (here && document.documentElement.lang === here) {
    set(KEY, here);
    // the header, footer and body links to English pages open the reader's own language where that page is live in it
    var liveHere = {}; L[here].live.forEach(function (p) { liveHere[p] = 1; });
    var ens = document.querySelectorAll('a[hreflang="en"][href^="/"]');
    for (var q = 0; q < ens.length; q++) {
      if (ens[q].closest('.flang, .tr-label') || ens[q].getAttribute('lang') === 'en') continue;   // the language menu and "read the original" stay English
      var hm = ens[q].getAttribute('href').match(/^(\/[^#?]*)(.*)$/);
      if (hm && liveHere[hm[1]]) { ens[q].setAttribute('href', trPath(hm[1], here) + hm[2]); ens[q].setAttribute('hreflang', here); }
    }
    return;
  }
  if (document.documentElement.lang.slice(0, 2) !== 'en') return;

  // 3. An English page
  var stored = get(KEY), lang = L[stored] ? stored : null;
  if (lang) {   // language-aware links: our pages live in the reader's language open in it
    var live = {}; L[lang].live.forEach(function (p) { live[p] = 1; });
    var as = document.querySelectorAll('a[href^="/"]:not([hreflang])');
    for (var i = 0; i < as.length; i++) {
      var h = as[i].getAttribute('href'), m = h.match(/^(\/[^#?]*)(.*)$/);
      if (m && live[m[1]] && !(m[1] === path && m[2])) as[i].setAttribute('href', trPath(m[1], lang) + m[2]);
    }
  }
  if (stored === 'en') return;
  if (!lang) {   // browser language: only for the notice, and only when it comes before English
    var prefs = navigator.languages || [navigator.language || ''], hant = false;
    for (var j = 0; j < prefs.length && !lang; j++) {
      var t = String(prefs[j]).toLowerCase();
      if (t.slice(0, 2) === 'en') break;
      if (/^zh-(hant|tw|hk|mo)/.test(t)) hant = true;   // Traditional Chinese readers: our Chinese is Simplified
      for (var c in L) {   // any of our languages, matched on its primary subtag (es-MX -> es, pt-PT -> pt-BR)
        var pre = c.split('-')[0].toLowerCase();
        if (t !== pre && t.indexOf(pre + '-') !== 0) continue;
        if (pre === 'zh' && (hant || !(t === 'zh' || /^zh-(hans|cn|sg)/.test(t)))) continue;
        lang = c; break;
      }
    }
  }
  if (!lang || !L[lang] || get(OFF) === lang) return;
  // a reader who just chose "Read the original" on this page's translation is not offered it again
  try { if (document.referrer && new URL(document.referrer).pathname === trPath(path, lang)) return; } catch (e) {}
  // nor one who clicked from a page in that language to an English page (the header and footer links) on purpose,
  // nor offered a machine translation on every page they open on this site: that offer is for the page they arrive on
  var N = L[lang], has = N.live.indexOf(path) >= 0, box;
  try {
    var ref = document.referrer && new URL(document.referrer);
    if (ref && ref.origin === location.origin && (ref.pathname.indexOf('/' + N.dir + '/') === 0 || !has)) return;
  } catch (e) {}
  if (has) {
    box = show('<p>' + esc(N.has) + ' <a href="' + esc(trPath(path, lang)) + '" hreflang="' + esc(lang) + '">' + esc(N.read) + '</a></p>', lang, true);
  } else {
    var host = location.hostname.replace(/-/g, '--').replace(/\./g, '-');
    var mt = 'https://' + host + '.translate.goog' + location.pathname + '?_x_tr_sl=en&_x_tr_tl=' + encodeURIComponent(N.gt)
      + '&_x_tr_hl=' + encodeURIComponent(N.gt) + location.hash;
    box = show('<p>' + esc(N.none) + ' <a href="' + esc(mt) + '" rel="nofollow">' + esc(N.mt) + '</a></p><p class="mt">' + esc(N.mt_note) + '</p>', lang, true);
  }
  if (!box) return;
  var ev = 'lang/' + N.dir + '/' + (has ? 'translated' : 'untranslated') + path;
  gc(ev);
  box.querySelector('a').addEventListener('click', function () { set(KEY, lang); gc(ev + '#' + (has ? 'read' : 'machine')); });
})();
