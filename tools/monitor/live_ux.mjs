// Live UI/UX validation of theeconomicnode.com (site UI/UX audit, founder decision Dec 13, 2026: "one live check after
// deploy"). Run by .github/workflows/monitor-live-ux.yml on demand. Read-only: it never submits the signup form and never
// pays; it only loads pages and links. Writes a markdown report and screenshots; exits 1 on a blocking finding.
//   node tools/monitor/live_ux.mjs <base url> <report.md> <screenshot dir>
import { chromium, firefox, webkit } from 'playwright';
import AxeBuilder from '@axe-core/playwright';
import fs from 'node:fs';
import path from 'node:path';

const [base = 'https://theeconomicnode.com', out = 'live-ux.md', shots = 'live-ux-shots'] = process.argv.slice(2);
fs.mkdirSync(shots, { recursive: true });
const PAGES = ['/', '/research/', '/research/?topic=monetary-structure', '/research/does-anyone-price-in-bitcoin/',
  '/research/small-bitcoin-coins-are-spent-more-often/', '/methods/', '/methods/notes/how-to-cite-our-research/', '/about/',
  '/contact/', '/subscribe/', '/support/', '/verify/',
  // Added in the Dec 16, 2026 audit: pages new that day, plus the newest study and the corrections page.
  '/data/', '/charts/', '/releases/', '/research-index/', '/corrections/', '/research/when-bitcoin-blocks-come-slower-fees-rise/',
  // Added in the Dec 17, 2026 audit: pages new that day, a chart page, the media kit and two pages with wide content.
  '/reading-paths/', '/glossary/', '/ai/', '/media-kit/', '/charts/does-anyone-price-in-bitcoin-trend/',
  '/methods/notes/when-a-transaction-is-not-a-payment/', '/privacy/'];
const SIZES = [['phone', { width: 390, height: 844 }], ['desktop', { width: 1280, height: 900 }]];
const IGNORE_CONSOLE = /goatcounter|gc\.zgo\.at/i;
const lines = [`# Live UI/UX check: ${base}`, '', `Run ${new Date().toISOString()}.`, ''];
let blocking = 0;
const fail = (msg) => { blocking++; lines.push(`- **FAIL** ${msg}`); };
const ok = (msg) => lines.push(`- ok ${msg}`);
const slug = (u) => (u.replace(/[^a-z0-9]+/gi, '-').replace(/^-|-$/g, '') || 'home');

// 1. Rendering in three engines, phone and desktop, light and dark: loads, no script errors, no sideways scroll.
lines.push('## Rendering (Chromium, Firefox, WebKit; 390px and 1280px; light and dark)', '');
const ENGINES = (process.env.LIVE_UX_ENGINES || 'chromium,firefox,webkit').split(',');
for (const [name, engine] of [['chromium', chromium], ['firefox', firefox], ['webkit', webkit]].filter(([n]) => ENGINES.includes(n))) {
  const browser = await engine.launch();
  for (const [sname, viewport] of SIZES) for (const scheme of ['light', 'dark']) {
    const ctx = await browser.newContext({ viewport, colorScheme: scheme });
    for (const u of PAGES) {
      const page = await ctx.newPage(); const errs = [];
      page.on('pageerror', (e) => errs.push(String(e)));
      page.on('console', (m) => { if (m.type() === 'error' && !IGNORE_CONSOLE.test(m.text()) && !/^Failed to load resource/.test(m.text())) errs.push(m.text()); });
      page.on('requestfailed', (r) => { if (r.url().startsWith(base)) errs.push('failed to load ' + r.url()); });
      const res = await page.goto(base + u, { waitUntil: 'load' }).catch((e) => ({ status: () => String(e) }));
      const st = res && res.status();
      const wide = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1).catch(() => null);
      const nav = await page.$$eval('header nav a', (a) => a.map((x) => x.textContent.trim())).catch(() => []);
      const where = `${name} ${sname} ${scheme} ${u}`;
      if (st !== 200) fail(`${where}: HTTP ${st}`);
      else if (wide) fail(`${where}: page scrolls sideways`);
      else if (!nav.includes('Subscribe')) fail(`${where}: header has no Subscribe link (${nav.join(', ')})`);
      else if (errs.length) fail(`${where}: script error: ${errs[0].slice(0, 160)}`);
      if (sname === 'phone' && scheme === 'light' && ['/', '/research/small-bitcoin-coins-are-spent-more-often/'].includes(u))
        await page.screenshot({ path: path.join(shots, `${name}-${slug(u)}.png`), fullPage: false });
      await page.close();
    }
    await ctx.close();
  }
  await browser.close();
  ok(`${name}: ${PAGES.length} pages × 2 sizes × 2 themes checked`);
}

// 2. Accessibility: axe-core with the WCAG 2.0/2.1/2.2 A and AA rules, phone size, light and dark (Chromium).
lines.push('', '## Accessibility (axe-core, WCAG 2.2 A/AA rules; automated rules only, not a full conformance audit)', '');
{
  const browser = await chromium.launch();
  for (const scheme of ['light', 'dark']) {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, colorScheme: scheme });
    for (const u of PAGES) {
      const page = await ctx.newPage();
      await page.goto(base + u, { waitUntil: 'load' });
      await page.evaluate(() => document.querySelectorAll('details').forEach((d) => { d.open = true; }));
      // The wordmark's orange "Node" is a logotype, which WCAG 1.4.3 exempts from the contrast minimum.
      const r = await new AxeBuilder({ page }).exclude('.brand > span').withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze();
      for (const v of r.violations) {
        const msg = `${scheme} ${u}: ${v.id} (${v.impact}, ${v.nodes.length} element(s)): ${v.help}. e.g. \`${(v.nodes[0]?.target || []).join(' ').slice(0, 100)}\``;
        if (['serious', 'critical'].includes(v.impact)) fail(msg); else lines.push(`- note ${msg}`);
      }
      if (!r.violations.length) ok(`${scheme} ${u}: no automated violations`);
      await page.close();
    }
    await ctx.close();
  }
  // 3. Keyboard: Tab through each page; every stop must be visible on screen with a visible focus indicator.
  lines.push('', '## Keyboard (Tab order and visible focus, Chromium desktop)', '');
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  for (const u of PAGES) {
    const page = await ctx.newPage();
    await page.goto(base + u, { waitUntil: 'load' });
    let stops = 0, first = '', firstId = '', bad = [];
    for (let i = 0; i < 200; i++) {
      await page.keyboard.press('Tab');
      const f = await page.evaluate(() => {
        const el = document.activeElement; if (!el || el === document.body) return null;
        const s = getComputedStyle(el), r = el.getBoundingClientRect();
        const ring = (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || (s.boxShadow && s.boxShadow !== 'none');
        return { d: (el.tagName + ' ' + (el.textContent || el.getAttribute('aria-label') || '').trim()).slice(0, 50), ring,
                 vis: r.width > 0 && r.height > 0, id: el.tagName + (el.getAttribute('href') || el.id || '') + r.top };
      });
      if (!f) break;
      if (i === 0) { first = f.d; firstId = f.id; }
      else if (f.id === firstId) break;
      stops++;
      if (!f.vis || !f.ring) bad.push(`${f.d}${f.vis ? '' : ' (not visible)'}${f.ring ? '' : ' (no focus ring)'}`);
    }
    if (!/skip to content/i.test(first)) fail(`${u}: first Tab stop is not "Skip to content" (${first})`);
    if (bad.length) fail(`${u}: ${bad.length} Tab stop(s) without a visible focus: ${bad.slice(0, 3).join('; ')}`);
    else ok(`${u}: ${stops} Tab stops, all with a visible focus ring; skip link first`);
    await page.close();
  }
  // 4. Signup form and payment links: reachable, never submitted or paid.
  lines.push('', '## Signup and payment links (loaded only; nothing submitted or paid)', '');
  const page = await ctx.newPage();
  for (const u of ['/', '/subscribe/', '/research/small-bitcoin-coins-are-spent-more-often/']) {
    await page.goto(base + u, { waitUntil: 'load' });
    const forms = await page.$$eval('form.subscribe', (fs) => fs.map((f) => ({ a: f.action, m: f.method,
      email: !!f.querySelector('input[type=email][name=email][required]'), btn: !!f.querySelector('button[type=submit]') })));
    if (!forms.length) fail(`${u}: no signup form`);
    for (const f of forms) {
      if (!/buttondown\.com\/api\/emails\/embed-subscribe\//.test(f.a) || f.m !== 'post' || !f.email || !f.btn) fail(`${u}: signup form incomplete (${JSON.stringify(f)})`);
      else ok(`${u}: signup form posts to Buttondown with a required email field`);
    }
  }
  await page.goto(base + '/support/', { waitUntil: 'load' });
  const pay = await page.$$eval('a[href*="buy.stripe.com"]', (a) => [...new Set(a.map((x) => x.href))]);
  for (const href of pay) {
    const r = await ctx.request.get(href).catch((e) => ({ status: () => String(e).split('\n')[0] }));
    if (r.status() !== 200) fail(`payment link ${href}: HTTP ${r.status()}`); else ok(`payment link opens a checkout page (${new URL(href).pathname})`);
  }
  // 5. Response headers (information: GitHub Pages does not let a site set its own headers).
  lines.push('', '## Response headers of the homepage (information only)', '');
  const h = (await ctx.request.get(base + '/')).headers();
  for (const k of ['strict-transport-security', 'content-security-policy', 'x-content-type-options', 'referrer-policy', 'permissions-policy', 'cache-control'])
    lines.push(`- ${k}: ${h[k] ? '`' + h[k].slice(0, 100) + '`' : 'not set'}`);
  await browser.close();
}

lines.push('', blocking ? `**${blocking} blocking finding(s).**` : '**No blocking findings.**');
fs.writeFileSync(out, lines.join('\n') + '\n');
console.log(lines.join('\n'));
process.exit(blocking ? 1 : 0);
