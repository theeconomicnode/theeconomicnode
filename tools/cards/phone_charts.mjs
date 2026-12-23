// Phone versions of the chart-page images (mobile audit, December 19, 2026; founder approved the fix that day).
// A chart card is a 1440px picture made for desktop and social posts; shrunk to a phone screen its lettering comes out at
// 5 to 8px. The study page already draws every chart for a phone screen, so this tool photographs that drawing: each
// reusable chart's <figure> on the built English study page (title, subtitle, plot and source line; buttons, tables,
// "How to read this" and embed controls hidden), at a 390px-wide phone layout, 2x pixels, light theme.
// build.py serves the result on the chart pages and /charts/ below 600px wide (<picture>); the full card stays the
// download, the link target and the share image.
//
//   python3 build.py && node tools/cards/phone_charts.mjs [slug ...]
//
// Writes studies/<slug>/cards/phone/<chart stem>.png (cards/ is outside the signed package, tools/sign.py). Run it when a
// study publishes or a chart changes: cards/phone/sources.json records what each picture was drawn from, and build.py
// serves only a current one (--check warns about a missing or out-of-date phone version).
// Needs Node and Playwright (as tools/monitor/live_ux.mjs does); reads only dist/ and the study files, sends nothing.
import { chromium } from 'playwright';
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..', '..');
const DIST = path.join(ROOT, 'dist');
const only = process.argv.slice(2);

// The same chart list as build.py chart_entries(): every reusable chart of every published study (tools/corpus.py).
const list = JSON.parse(execFileSync('python3', ['-c', `
import hashlib, json, os, sys
sys.path.insert(0, os.path.join(${JSON.stringify(ROOT)}, 'tools')); import corpus
root = ${JSON.stringify(ROOT)}; out = []
for st in json.load(open(os.path.join(root, 'studies.json')))['studies']:
    if not st.get('published'): continue
    sj = json.load(open(os.path.join(root, 'studies', st['slug'], 'study.json')))
    for c in corpus.embed_charts(sj):
        o = os.path.join(root, 'studies', st['slug'], 'outputs')
        if not c.get('figure') or not os.path.isfile(os.path.join(o, c['file'])): continue
        h = hashlib.sha256()   # the same value as build.py phone_chart_source_hash()
        for f in (c['file'], os.path.splitext(c['file'])[0] + '.csv'):
            if os.path.isfile(os.path.join(o, f)): h.update(open(os.path.join(o, f), 'rb').read())
        out.append({'slug': st['slug'], 'stem': corpus.chart_stem(c['file']), 'figure': c['figure'], 'source': h.hexdigest()})
print(json.dumps(out))`], { encoding: 'utf8' })).filter((c) => !only.length || only.includes(c.slug));

if (!fs.existsSync(path.join(DIST, 'index.html'))) { console.error('Build the site first: python3 build.py'); process.exit(2); }

// A tiny static server for dist/, so the page loads its fonts and scripts from absolute paths as it does live.
const TYPES = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png',
  '.woff2': 'font/woff2', '.json': 'application/json', '.csv': 'text/csv' };
const server = http.createServer((req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (p.endsWith('/')) p += 'index.html';
  const f = path.join(DIST, path.normalize(p));
  if (!f.startsWith(DIST) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;

const browser = await chromium.launch();
const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, colorScheme: 'light' });
let failed = 0;
for (const slug of [...new Set(list.map((c) => c.slug))]) {
  const page = await ctx.newPage();
  await page.goto(`${base}/research/${slug}/`, { waitUntil: 'networkidle' });
  // Hide everything in a figure that is not the chart itself, and the reader-language notice.
  await page.addStyleTag({ content: 'figure .acts,figure .tbl,figure .read,figure details,figure .embed-here,.lang-note,.ln{display:none!important}' +
    'figure.fig{margin:0!important;border:0!important;box-shadow:none!important}' });
  // Charts inside a folded layer or fold (methods, materials; the closed sections since PR 851) have no size until it is open.
  await page.evaluate(() => document.querySelectorAll('details.layer, details.fold').forEach((d) => { d.open = true; }));
  await page.waitForTimeout(400);
  for (const c of list.filter((x) => x.slug === slug)) {
    const el = await page.$(`figure#${c.figure}`);
    const box = el && await el.boundingBox();
    if (!box || box.height < 60) { console.error(`MISSING ${slug} #${c.figure}`); failed++; continue; }
    const out = path.join(ROOT, 'studies', slug, 'cards', 'phone', `${c.stem}.png`);
    fs.mkdirSync(path.dirname(out), { recursive: true });
    await el.screenshot({ path: out });
    // What the picture was drawn from, so build.py stops serving it once the chart changes (phone_chart_state).
    const rec = path.join(path.dirname(out), 'sources.json');
    const known = fs.existsSync(rec) ? JSON.parse(fs.readFileSync(rec, 'utf8')) : {};
    known[c.stem] = c.source;
    fs.writeFileSync(rec, JSON.stringify(Object.fromEntries(Object.entries(known).sort()), null, 1) + '\n');
    console.log(`${path.relative(ROOT, out)} ${Math.round(box.width)}x${Math.round(box.height)}`);
  }
  await page.close();
}
await browser.close();
server.close();
// Shrink the files about threefold with a 256-colour palette (flat chart colours and text survive it), when Pillow is
// installed; otherwise keep the full-colour PNGs.
const shots = list.map((c) => path.join(ROOT, 'studies', c.slug, 'cards', 'phone', `${c.stem}.png`)).filter((f) => fs.existsSync(f));
try {
  execFileSync('python3', ['-c', `
import sys
from PIL import Image
for f in sys.argv[1:]:
    Image.open(f).convert('RGB').quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(f, optimize=True)`, ...shots]);
} catch { console.error('Pillow not found: phone images kept at full colour'); }
process.exit(failed ? 1 : 0);
