// Dump a built study page as the text an expert reader works through: every layer, with the two closed layers and
// every closed block marked, links kept as [text](address). For the expert panel (tools/reader_sim/README.md).
//
//   python3 build.py && node tools/reader_sim/page_dump.js <slug> <out.txt> [dist folder]
//
// Charts are drawn graphics: the dump holds their title, note, number table and source line only.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const [slug, outFile, distArg] = process.argv.slice(2);
if (!slug || !outFile) { console.error('usage: node tools/reader_sim/page_dump.js <slug> <out.txt> [dist folder]'); process.exit(2); }
const dist = path.resolve(distArg || path.join(__dirname, '..', '..', 'dist'));
const page = path.join(dist, 'research', slug, 'index.html');
if (!fs.existsSync(page)) { console.error('not built: ' + page + ' (run python3 build.py first)'); process.exit(2); }
(async () => {
  const b = await chromium.launch();
  {
    const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
    await p.goto('file://' + page);
    await p.waitForTimeout(300);
    const txt = await p.evaluate(() => {
      const out = [];
      const skip = new Set(['SCRIPT', 'STYLE', 'NOSCRIPT', 'SVG', 'svg', 'TEMPLATE']);
      const inline = n => {
        let s = '';
        for (const c of n.childNodes) {
          if (c.nodeType === 3) s += c.textContent;
          else if (c.nodeType === 1) {
            if (skip.has(c.tagName)) continue;
            if (c.tagName === 'A') { const h = c.getAttribute('href') || ''; s += '[' + inline(c) + '](' + h + ')'; }
            else if (c.tagName === 'BR') s += '\n';
            else if (c.tagName === 'IMG') s += '[image: ' + (c.alt || '') + ']';
            else s += inline(c);
          }
        }
        return s.replace(/[ \t\n]+/g, ' ');
      };
      const blockTags = new Set(['P', 'LI', 'H1', 'H2', 'H3', 'H4', 'H5', 'SUMMARY', 'FIGCAPTION', 'TR', 'DT', 'DD', 'BLOCKQUOTE', 'PRE', 'CAPTION']);
      const walk = n => {
        if (n.nodeType !== 1 || skip.has(n.tagName)) return;
        const t = n.tagName;
        if (t === 'HEADER' && n.classList.contains('site')) { out.push('[site header: ' + inline(n).trim().slice(0, 300) + ']'); return; }
        if (t === 'FOOTER') { out.push('[site footer omitted]'); return; }
        if (t === 'ASIDE') { out.push('[box: ' + (n.getAttribute('aria-label') || '') + ' (omitted)]'); return; }
        if (t === 'DETAILS') {
          const sum = n.querySelector(':scope > summary');
          const lab = sum ? inline(sum).trim() : '';
          if (n.classList.contains('layer')) {
            out.push('\n==================== ' + (n.id === 'evidence' ? 'LAYER 2' : 'LAYER 3') + ' (collapsed by default; the reader must click "' + lab + '" or follow a link to #' + n.id + ' to open it) ====================');
            for (const c of n.children) if (c !== sum) walk(c);
            out.push('==================== END OF ' + (n.id === 'evidence' ? 'LAYER 2' : 'LAYER 3') + ' ====================\n');
            return;
          }
          if (n.classList.contains('embed-here') || n.classList.contains('listen') || n.classList.contains('ask-ai')) { out.push('[collapsed widget: ' + lab + ']'); return; }
          out.push('[collapsed block, click to open: "' + lab + '"] {');
          for (const c of n.children) if (c !== sum) walk(c);
          out.push('} [end of collapsed block]');
          return;
        }
        if (getComputedStyle(n).display === 'none') return;
        if (t === 'IMG') { out.push('[chart image. alt text: ' + (n.alt || '(none)') + ']'); return; }
        if (t === 'TABLE') { for (const r of n.querySelectorAll('tr')) out.push('| ' + [...r.children].map(c => inline(c).trim()).join(' | ') + ' |'); return; }
        if (blockTags.has(t)) {
          let s = inline(n).trim(); if (!s) return;
          if (/^H\d$/.test(t)) s = '\n' + '#'.repeat(+t[1]) + ' ' + s + (n.id ? '  {#' + n.id + '}' : '');
          else if (t === 'LI') s = '- ' + s;
          out.push(s); return;
        }
        if (t === 'NAV') out.push('[nav: ' + (n.getAttribute('aria-label') || '') + ']');
        for (const c of n.childNodes) {
          if (c.nodeType === 3 && c.textContent.trim()) out.push(c.textContent.trim().replace(/\s+/g, ' '));
          else walk(c);
        }
      };
      // open details for style computing of inner nodes
      document.querySelectorAll('details').forEach(d => d.open = true);
      walk(document.body);
      return out.join('\n');
    });
    fs.writeFileSync(outFile, txt);
    await p.close();
  }
  await b.close();
})();
