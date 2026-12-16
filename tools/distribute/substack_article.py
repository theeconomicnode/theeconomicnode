#!/usr/bin/env python3
"""
substack_article.py: the full article (layer 1 of a study page) as Markdown for Substack (founder, December 16, 2026:
"do it", on posting the whole main article with its charts instead of a teaser).

  python3 tools/distribute/substack_article.py <study slug>     print the Markdown

What goes in, word for word from the published page studies/<slug>/index.html: everything in the article layer
(<div id="article"> up to the "Methods and full results" layer): the one-sentence finding, "In 30 seconds", every
section, the questions. Each chart becomes its title, its PNG chart card (Substack cannot show the page's inline
charts), its subtitle and "How to read this" line; a chart with no card becomes a link to its chart page. Buttons,
data tables and the page's own navigation are left out. Links point to the site. It closes with one line to the
evidence, data and method on the site. Nothing is reworded.
"""
import html, json, os, re, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = 'https://theeconomicnode.com'
SKIP_CLASSES = {'layers', 'acts', 'tbl', 'plot', 'bars', 'gap', 'gkey', 'gax', 'cbtn', 'vh', 'skip'}
SKIP_TAGS = {'script', 'style', 'button', 'svg', 'nav', 'canvas', 'template'}
VOID = {'br', 'img', 'hr', 'input', 'meta', 'link', 'source', 'wbr'}


def closing(slug):
    url = f'{SITE}/research/{slug}/'
    return (f'---\n\n*Evidence, data and method are on the site: [the full study]({url}), with its methods and full '
            f'results, data and code. Text and charts CC BY 4.0, data CC0. From [The Economic Node]({SITE}/), '
            'independent research into Bitcoin as an economic system.*\n')


class _MD(HTMLParser):
    def __init__(self, slug, charts):
        super().__init__(convert_charrefs=True)
        self.slug, self.charts = slug, charts
        self.out, self.buf = [], []
        self.skip = 0                      # depth inside a skipped element
        self.link = []                     # open <a> hrefs

    def _flush(self, prefix=''):
        text = re.sub(r'\s+', ' ', ''.join(self.buf)).strip()
        text = re.sub(r'\*\*\s*\*\*', '', text).replace('** ,', '**,').replace('** .', '**.')
        self.buf = []
        if text:
            self.out.append(prefix + text)

    def _abs(self, href):
        if href.startswith('#'):
            return f'{SITE}/research/{self.slug}/{href}'
        if href.startswith('/'):
            return SITE + href
        return href

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            if not self.skip and tag == 'br':
                self.buf.append(' ')
            return
        if self.skip:
            self.skip += 1
            return
        a = dict(attrs)
        if tag in SKIP_TAGS or set((a.get('class') or '').split()) & SKIP_CLASSES:
            self.skip = 1
            return
        if tag in ('h2', 'h3', 'p', 'li', 'div', 'section', 'ul', 'ol', 'figure'):
            self._flush()
        if tag in ('b', 'strong'):
            self.buf.append(' **')
        elif tag in ('i', 'em'):
            self.buf.append(' *')
        elif tag == 'a':
            self.link.append(self._abs(a.get('href') or ''))
            self.buf.append(' [')

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.skip:
            self.skip -= 1
            return
        if tag == 'h2':
            self._flush('## ')
        elif tag == 'h3':
            self._flush('### ')
        elif tag == 'li':
            self._flush('- ')
        elif tag in ('b', 'strong'):
            self.buf.append('** ')
        elif tag in ('i', 'em'):
            self.buf.append('* ')
        elif tag == 'a':
            href = self.link.pop() if self.link else ''
            self.buf.append(f']({href}) ' if href else '] ')
        elif tag in ('p', 'div', 'section', 'ul', 'ol', 'figure'):
            self._flush()

    def handle_data(self, data):
        if not self.skip:
            self.buf.append(data)

    def handle_comment(self, data):
        pass


def _chart_block(slug, stem, title_line):
    card = os.path.join(ROOT, 'studies', slug, 'cards', stem + '.png')
    if os.path.isfile(card):
        return f'![{title_line}]({SITE}/research/{slug}/cards/{stem}.png)'
    return f'[See this chart on the site]({SITE}/charts/{slug}-{stem}/)'


def article_markdown(slug, root=ROOT):
    page = open(os.path.join(root, 'studies', slug, 'index.html'), encoding='utf-8').read()
    sj = json.load(open(os.path.join(root, 'studies', slug, 'study.json'), encoding='utf-8'))
    start = page.index('<div id="article">')
    ends = [i for i in (page.find('<details class="layer"', start), page.find('<!-- where-next -->', start)) if i > 0]
    body = page[start:min(ends)] if ends else page[start:]
    charts = {c.get('figure'): os.path.splitext(c['file'])[0] for c in sj.get('charts') or [] if c.get('figure')}
    # Put a marker where each chart's picture goes: right after its subtitle (or its title when it has none).
    def mark(m):
        fid = m.group(1); inner = m.group(2)
        stem = charts.get(fid)
        if not stem:
            return m.group(0)
        title = re.search(r'<p class="ctitle">(.*?)</p>', inner, re.S)
        alt = html.unescape(re.sub(r'<[^>]+>', '', title.group(1))).strip() if title else 'Chart'
        pic = f'<p>@@CHART {stem} {html.escape(alt)}@@</p>'
        if '<p class="csub">' in inner:
            inner = re.sub(r'(<p class="csub">.*?</p>)', lambda x: x.group(1) + pic, inner, count=1, flags=re.S)
        elif title:
            inner = inner.replace(title.group(0), title.group(0) + pic, 1)
        else:
            inner = pic + inner
        return f'<figure class="fig" id="{fid}">{inner}</figure>'
    body = re.sub(r'<figure class="fig" id="([^"]+)">(.*?)</figure>', mark, body, flags=re.S)
    body = body.replace('<p class="ctitle">', '<p class="ctitle"><b>').replace('</p>\n<p class="csub">', '</p>\n<p class="csub">')
    body = re.sub(r'(<p class="ctitle"><b>.*?)</p>', r'\1</b></p>', body, flags=re.S)
    body = re.sub(r'<p class="csub">(.*?)</p>', r'<p class="csub"><i>\1</i></p>', body, flags=re.S)
    p = _MD(slug, charts)
    p.feed(body)
    p._flush()
    lines = []
    for ln in p.out:
        m = re.fullmatch(r'@@CHART (\S+) (.*)@@', ln)
        lines.append(_chart_block(slug, m.group(1), m.group(2)) if m else ln)
    md = '\n\n'.join(lines)
    md = re.sub(r' +([,.;:)])', r'\1', md)
    md = re.sub(r'\( +', '(', md)
    md = re.sub(r' {2,}', ' ', md)
    md = re.sub(r'\*\*\s+\*\*', ' ', md)
    return md.strip() + '\n\n' + closing(slug)


if __name__ == '__main__':
    print(article_markdown(sys.argv[1]))
