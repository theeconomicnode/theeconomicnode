#!/usr/bin/env python3
"""
study_pdf.py: a PDF of every published study, so Google Scholar indexes it (founder approval, December 10, 2026).

  python3 tools/study_pdf.py dist            after build.py, in the Pages workflow
  python3 tools/study_pdf.py dist --strict   fail when Chrome is missing or a PDF cannot be made

Google Scholar reads the Highwire citation_* tags that build.py already puts on each study page, but it relies on a
PDF of the full text. For each built study page (dist/research/<slug>/index.html with a citation_title tag) this:
  1. serves dist/ on 127.0.0.1 and prints a print-only copy of the page with headless Chrome or Chromium: every
     collapsed layer opened, navigation, footer, audio and video hidden, links shown as text;
  2. checks the result is a real PDF, then saves it as dist/research/<slug>/<slug>.pdf;
  3. only then adds <meta name="citation_pdf_url"> to the page and a "PDF" button next to the BibTeX button.
A page whose PDF fails keeps no PDF tag, so Scholar is never pointed at a missing file.
It also prints each monthly chartbook edition (dist/chartbook/<YYYY-MM>/) and links the PDF from the chartbook pages. The PDF is the page itself:
no text is written for it, so it cannot say anything the published page does not.
Standard library only; Chrome is found as tools/cards/card.py finds it (CHROME=/path overrides).
"""
import argparse, functools, html, http.server, json, os, re, subprocess, sys, tempfile, threading

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'cards'))

PRINT_CSS = ('<style id="print-pdf">@page{size:A4;margin:16mm 15mm}'
             'header nav,nav,footer,audio,video,iframe,.listen,.shared,.skip,.embed-link,.cbtn{display:none!important}'
             'details>summary{list-style:none;font-weight:600}details>summary::-webkit-details-marker{display:none}'
             'body{background:#fff!important;color:#000!important}a{color:inherit!important}'
             'img,svg,figure{max-width:100%!important;break-inside:avoid}h1,h2,h3{break-after:avoid}</style>')
MIN_BYTES = 5000
# Chartbook pages only: a faint site address in the bottom-right corner, repeated on every printed page (fixed elements repeat in print).
WATERMARK = ('<style id="print-watermark">.wm{position:fixed;right:0;bottom:0;font:500 9pt Inter,Arial,sans-serif;'
             'letter-spacing:.04em;color:#000;opacity:.4}</style>')
WATERMARK_DIV = '<div class="wm">theeconomicnode.com</div>'


def studies(dist):
    base = os.path.join(dist, 'research')
    for slug in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        page = os.path.join(base, slug, 'index.html')
        if os.path.isfile(page) and os.path.isfile(os.path.join(base, slug, 'study.json')):
            doc = open(page, encoding='utf-8').read()
            if 'name="citation_title"' in doc:
                yield slug, page, doc


def print_copy(doc, watermark=False):
    """The page as printed: every <details> open, print stylesheet added, scripts left out."""
    doc = re.sub(r'<details(?![^>]*\bopen\b)', '<details open', doc)
    doc = re.sub(r'<script\b.*?</script>', '', doc, flags=re.S)
    doc = doc.replace('</head>', PRINT_CSS + (WATERMARK if watermark else '') + '</head>', 1)
    return doc.replace('</body>', WATERMARK_DIV + '</body>', 1) if watermark else doc


def tag_page(doc, slug, base_url):
    """Adds the citation_pdf_url tag and the PDF button. Idempotent."""
    if 'name="citation_pdf_url"' in doc:
        return doc
    pdf = f'{base_url}/research/{slug}/{slug}.pdf'
    doc = re.sub(r'(<meta name="citation_title"[^>]*>)', lambda m: m.group(1) + f'<meta name="citation_pdf_url" content="{html.escape(pdf)}">',
                 doc, count=1)
    doc = re.sub(r'(cite\.bib" download>BibTeX</a>)', lambda m: m.group(1) + f' <a class="cbtn" href="{slug}.pdf">PDF</a>', doc, count=1)
    return doc


def chartbooks(dist):
    """Each monthly chartbook edition (build.py, tools/chartbook.py): dist/chartbook/<YYYY-MM>/index.html."""
    base = os.path.join(dist, 'chartbook')
    for eid in sorted(os.listdir(base)) if os.path.isdir(base) else []:
        page = os.path.join(base, eid, 'index.html')
        if re.fullmatch(r'\d{4}-\d{2}', eid) and os.path.isfile(page):
            yield eid, page, open(page, encoding='utf-8').read()


def tag_chartbook(dist, eid):
    """Puts the PDF link in place of the edition's <!-- chartbook-pdf:<id> --> marker on every chartbook page."""
    from chartbook import pdf_name
    link = f'<a class="cbtn" href="/chartbook/{eid}/{pdf_name(eid)}" download>Download this edition as a PDF</a> ·'
    for f in [os.path.join(dist, 'charts', 'index.html')] + [p for _, p, _ in chartbooks(dist)]:
        if os.path.isfile(f):
            doc = open(f, encoding='utf-8').read()
            if f'<!-- chartbook-pdf:{eid} -->' in doc:
                open(f, 'w', encoding='utf-8').write(doc.replace(f'<!-- chartbook-pdf:{eid} -->', link))


def is_pdf(path):
    return os.path.isfile(path) and os.path.getsize(path) >= MIN_BYTES and open(path, 'rb').read(5) == b'%PDF-'


def serve(dist):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=dist)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def render(chrome, url, out):
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run([chrome, '--headless', '--no-sandbox', '--disable-gpu', f'--user-data-dir={prof}', '--no-pdf-header-footer',
                        '--virtual-time-budget=5000', '--run-all-compositor-stages-before-draw', f'--print-to-pdf={out}', url],
                       check=True, capture_output=True, timeout=180)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('dist')
    ap.add_argument('--strict', action='store_true')
    a = ap.parse_args(argv)
    site = json.load(open(os.path.join(ROOT, 'site.json'), encoding='utf-8'))
    from card import find_chrome
    chrome = find_chrome()
    if not chrome:
        print('study_pdf: no Chrome or Chromium found; no PDFs made, pages keep no PDF tag')
        return 1 if a.strict else 0
    srv = serve(a.dist)
    made, failed = 0, 0
    try:
        for slug, page, doc in studies(a.dist):
            tmp = os.path.join(os.path.dirname(page), '__print.html')
            out = os.path.join(os.path.dirname(page), f'{slug}.pdf')
            try:
                open(tmp, 'w', encoding='utf-8').write(print_copy(doc))
                render(chrome, f'http://127.0.0.1:{srv.server_port}/research/{slug}/__print.html', out)
                if not is_pdf(out):
                    raise RuntimeError('output is not a PDF or is too small')
                open(page, 'w', encoding='utf-8').write(tag_page(doc, slug, site['base_url']))
                made += 1
                print(f'study_pdf: {slug}.pdf ({os.path.getsize(out) // 1024} KB)')
            except Exception as e:
                failed += 1
                if os.path.exists(out):
                    os.remove(out)
                print(f'study_pdf: {slug} FAILED ({type(e).__name__}: {str(e)[:200]}); page keeps no PDF tag')
            finally:
                if os.path.exists(tmp):
                    os.remove(tmp)
        # The monthly chartbook: one PDF per edition; the page links it only once it exists.
        sys.path.insert(0, os.path.join(ROOT, 'tools'))
        from chartbook import pdf_name
        for eid, page, doc in list(chartbooks(a.dist)):
            tmp = os.path.join(os.path.dirname(page), '__print.html')
            out = os.path.join(os.path.dirname(page), pdf_name(eid))
            try:
                open(tmp, 'w', encoding='utf-8').write(print_copy(doc, watermark=True))
                render(chrome, f'http://127.0.0.1:{srv.server_port}/chartbook/{eid}/__print.html', out)
                if not is_pdf(out):
                    raise RuntimeError('output is not a PDF or is too small')
                tag_chartbook(a.dist, eid)
                made += 1
                print(f'study_pdf: chartbook {eid} ({os.path.getsize(out) // 1024} KB)')
            except Exception as e:
                failed += 1
                if os.path.exists(out):
                    os.remove(out)
                print(f'study_pdf: chartbook {eid} FAILED ({type(e).__name__}: {str(e)[:200]}); page keeps no PDF link')
            finally:
                if os.path.exists(tmp):
                    os.remove(tmp)
    finally:
        srv.shutdown()
    print(f'study_pdf: {made} PDF(s) made, {failed} failed')
    return 1 if (failed and a.strict) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
