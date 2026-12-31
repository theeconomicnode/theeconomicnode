"""
translation.py: Translations of published pages (studies, methods notes and some site pages) into Spanish, Brazilian Portuguese,
Simplified Chinese, Japanese, Korean, Turkish, Vietnamese, Hindi, Indonesian and German.

How it works (details in translations/README.md):
  1. The English page is built as usual. Its readable text is split into segments: each run of text between block
     tags inside <main>, each alt/title/aria-label attribute, the page title and the description. Code blocks,
     charts (SVG), scripts and styles are never translated.
  2. A translator (the Claude agent that runs the weekly translation batch, translations/README.md) fills translations/<page>/<lang>.json:
     one {"en", "tr"} pair per segment.
  3. check() compares every pair mechanically: every number in the English must appear, with the same value, in the
     translation (written the way that language writes numbers); links, emphasis and inline code must match; no
     segment may be missing or out of date.
  4. An outside AI reviewer (tools/translate/review.py, run by CI) reads every pair for meaning, hedging and
     terminology. Its result is stored as review-<lang>.json and tied to the exact translation it reviewed.
  5. build.py publishes a translation only if 3 and 4 pass for the current English text. Otherwise the page is
     left out (English only) and the reason is printed. A translation can never go live unchecked or out of date.

The English version is authoritative; every translated page says so at the top and links to it.
"""
import hashlib, html, json, os, re, sys
from decimal import Decimal, InvalidOperation
from html.parser import HTMLParser
from urllib.parse import urljoin

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TDIR = os.path.join(ROOT, 'translations')

# Number style per language. Spanish: decimal point (recommended by the RAE/ASALE Ortografía, 2010, and usual in
# Mexico, Central America and the Caribbean), thousands grouped with a space. Brazilian Portuguese: decimal comma,
# thousands point. Chinese, Japanese and Korean: as in English (decimal point, thousands comma), and dates written with
# the month as a number (2026年12月9日), so the English month name counts as a number when comparing.
# title and desc: allowed lengths in characters (CJK characters are about twice as wide in search results).
LANGS = {
    'es': {
        'dir': 'es', 'html_lang': 'es', 'og_locale': 'es_LA', 'name': 'Español', 'decimal': '.', 'group': ' ',
        'title': (10, 62), 'desc': (50, 160), 'months': False,
        'label': ('<b>Traducción.</b> Este texto fue traducido del inglés con IA, revisado por un segundo modelo de IA '
                  'y comprobado automáticamente para que cada cifra coincida con el original. La versión en inglés es la '
                  'oficial: si difieren, prevalece el inglés. Los gráficos, los datos y el código están en inglés.'),
        'read_en': 'Leer el original en inglés', 'in_en': '(en inglés)', 'kept': 'Esta parte cambia con cada publicación y se muestra en inglés.',
        'peer': [r'revisi[oó]n(?:es)? (?:por|entre|de) pares', r'revisad[oa]s? por pares', r'arbitraje por pares'],
    },
    'pt-BR': {
        'dir': 'pt', 'html_lang': 'pt-BR', 'og_locale': 'pt_BR', 'name': 'Português', 'decimal': ',', 'group': '.',
        'title': (10, 62), 'desc': (50, 160), 'months': False,
        'label': ('<b>Tradução.</b> Este texto foi traduzido do inglês com IA, revisado por um segundo modelo de IA e '
                  'conferido automaticamente para que cada número coincida com o original. A versão em inglês é a '
                  'oficial: em caso de divergência, vale o inglês. Gráficos, dados e código estão em inglês.'),
        'read_en': 'Ler o original em inglês', 'in_en': '(em inglês)', 'kept': 'Esta parte muda a cada publicação e aparece em inglês.',
        'peer': [r'revis[aã]o (?:por|entre|de) pares', r'revisad[oa]s? por pares', r'avalia[cç][aã]o (?:por|entre) pares'],
    },
    'zh-Hans': {
        'dir': 'zh', 'html_lang': 'zh-Hans', 'og_locale': 'zh_CN', 'name': '简体中文', 'decimal': '.', 'group': ',',
        'title': (5, 40), 'desc': (25, 110), 'months': True,
        'label': ('<b>译文。</b>本文由人工智能从英文翻译，经第二个人工智能模型审查，并经自动核对，确保每个数字与原文一致。'
                  '英文版本为正式版本：如有出入，以英文为准。图表、数据和代码为英文。'),
        'read_en': '阅读英文原文', 'in_en': '（英文）', 'kept': '此部分随每次发布而更新，因此以英文显示。',
        'peer': [r'同行评审', r'同行评议', r'同行审查'],
    },
    'ja': {
        'dir': 'ja', 'html_lang': 'ja', 'og_locale': 'ja_JP', 'name': '日本語', 'decimal': '.', 'group': ',',
        'title': (5, 40), 'desc': (25, 110), 'months': True,
        'label': ('<b>翻訳。</b>この文章はAIで英語から翻訳され、別のAIモデルによるレビューと、すべての数値が原文と一致するかの'
                  '自動チェックを経ています。正式な版は英語版です。相違がある場合は英語版が優先されます。図表、データ、コードは英語です。'),
        'read_en': '英語の原文を読む', 'in_en': '（英語）', 'kept': 'この部分は公開のたびに更新されるため、英語で表示しています。',
        'peer': [r'査読', r'ピア・?レビュー', r'同僚評価'],
    },
    'ko': {
        'dir': 'ko', 'html_lang': 'ko', 'og_locale': 'ko_KR', 'name': '한국어', 'decimal': '.', 'group': ',',
        'title': (5, 40), 'desc': (25, 110), 'months': True,
        'label': ('<b>번역문.</b> 이 글은 AI로 영어에서 번역되었으며, 두 번째 AI 모델의 검토와 모든 숫자가 원문과 일치하는지에 대한 '
                  '자동 확인을 거쳤습니다. 공식 버전은 영어판이며, 차이가 있으면 영어판이 우선합니다. 차트, 데이터, 코드는 영어로 되어 있습니다.'),
        'read_en': '영어 원문 읽기', 'in_en': '(영어)', 'kept': '이 부분은 발행할 때마다 바뀌므로 영어로 표시합니다.',
        'peer': [r'동료\s?심사', r'동료\s?평가', r'동료\s?검토', r'피어\s?리뷰'],
    },
    # Founder, Dec 16, 2026: five more languages. Turkish, Vietnamese, Indonesian and German write numbers like Brazilian
    # Portuguese (decimal comma, thousands point); Hindi like English, with international grouping (1,234,567, never
    # lakh/crore grouping) and Latin digits. Vietnamese dates write the month as a number (ngày 9 tháng 12 năm 2026).
    'tr': {
        'dir': 'tr', 'html_lang': 'tr', 'og_locale': 'tr_TR', 'name': 'Türkçe', 'decimal': ',', 'group': '.',
        'title': (10, 62), 'desc': (50, 160), 'months': False,
        'label': ('<b>Çeviri.</b> Bu metin yapay zekâ ile İngilizceden çevrildi, ikinci bir yapay zekâ modeli tarafından '
                  'incelendi ve her sayının orijinalle aynı olduğu otomatik olarak denetlendi. Resmî sürüm İngilizce '
                  'olandır: bir fark varsa İngilizce geçerlidir. Grafikler, veriler ve kod İngilizcedir.'),
        'read_en': 'İngilizce orijinali okuyun', 'in_en': '(İngilizce)', 'kept': 'Bu bölüm her yayında değişir ve İngilizce gösterilir.',
        'peer': [r'hakem değerlendirme', r'hakemli', r'akran değerlendirme', r'akran incelemesi', r'eş değerlendirme'],
    },
    'vi': {
        'dir': 'vi', 'html_lang': 'vi', 'og_locale': 'vi_VN', 'name': 'Tiếng Việt', 'decimal': ',', 'group': '.',
        'title': (10, 62), 'desc': (50, 160), 'months': True,
        'label': ('<b>Bản dịch.</b> Văn bản này được dịch từ tiếng Anh bằng AI, được một mô hình AI thứ hai rà soát và được '
                  'kiểm tra tự động để mọi con số đều khớp với bản gốc. Bản tiếng Anh là bản chính thức: nếu có khác biệt, '
                  'bản tiếng Anh được ưu tiên. Biểu đồ, dữ liệu và mã nguồn bằng tiếng Anh.'),
        'read_en': 'Đọc bản gốc tiếng Anh', 'in_en': '(tiếng Anh)', 'kept': 'Phần này thay đổi theo mỗi lần xuất bản nên được hiển thị bằng tiếng Anh.',
        'peer': [r'bình duyệt', r'phản biện đồng cấp', r'đánh giá đồng cấp', r'thẩm định đồng cấp'],
    },
    'hi': {
        'dir': 'hi', 'html_lang': 'hi', 'og_locale': 'hi_IN', 'name': 'हिन्दी', 'decimal': '.', 'group': ',',
        'title': (10, 62), 'desc': (50, 160), 'months': False,
        'label': ('<b>अनुवाद।</b> यह पाठ AI की मदद से अंग्रेज़ी से अनुवाद किया गया है, एक दूसरे AI मॉडल ने इसकी समीक्षा की है, '
                  'और स्वचालित जाँच से पक्का किया गया है कि हर संख्या मूल पाठ से मेल खाती है। आधिकारिक संस्करण अंग्रेज़ी वाला है: '
                  'कोई अंतर हो तो अंग्रेज़ी संस्करण मान्य होगा। चार्ट, डेटा और कोड अंग्रेज़ी में हैं।'),
        'read_en': 'मूल अंग्रेज़ी पाठ पढ़ें', 'in_en': '(अंग्रेज़ी में)', 'kept': 'यह हिस्सा हर प्रकाशन के साथ बदलता है, इसलिए अंग्रेज़ी में दिखाया गया है।',
        'peer': [r'सहकर्मी\s?समीक्षा', r'समकक्ष\s?समीक्षा', r'पीयर\s?रिव्यू', r'peer[- ]?review'],
    },
    'id': {
        'dir': 'id', 'html_lang': 'id', 'og_locale': 'id_ID', 'name': 'Bahasa Indonesia', 'decimal': ',', 'group': '.',
        'title': (10, 62), 'desc': (50, 160), 'months': False,
        'label': ('<b>Terjemahan.</b> Teks ini diterjemahkan dari bahasa Inggris dengan AI, ditinjau oleh model AI kedua, dan '
                  'diperiksa secara otomatis agar setiap angka sama dengan aslinya. Versi resmi adalah versi bahasa Inggris: '
                  'jika ada perbedaan, yang berlaku adalah versi bahasa Inggris. Grafik, data, dan kode dalam bahasa Inggris.'),
        'read_en': 'Baca versi asli bahasa Inggris', 'in_en': '(bahasa Inggris)', 'kept': 'Bagian ini berubah setiap kali ada publikasi dan ditampilkan dalam bahasa Inggris.',
        'peer': [r'tinjauan sejawat', r'telaah sejawat', r'ditinjau (?:oleh )?(?:rekan )?sejawat', r'mitra bestari', r'peer[- ]?review'],
    },
    'de': {
        'dir': 'de', 'html_lang': 'de', 'og_locale': 'de_DE', 'name': 'Deutsch', 'decimal': ',', 'group': '.',
        'title': (10, 62), 'desc': (50, 160), 'months': False,
        'label': ('<b>Übersetzung.</b> Dieser Text wurde mit KI aus dem Englischen übersetzt, von einem zweiten KI-Modell '
                  'geprüft und automatisch darauf kontrolliert, dass jede Zahl mit dem Original übereinstimmt. Maßgeblich '
                  'ist die englische Fassung: Bei Abweichungen gilt das Englische. Grafiken, Daten und Code sind auf Englisch.'),
        'read_en': 'Das englische Original lesen', 'in_en': '(auf Englisch)', 'kept': 'Dieser Teil ändert sich mit jeder Veröffentlichung und wird auf Englisch angezeigt.',
        'peer': [r'peer[- ]?review', r'begutachtet', r'Begutachtung', r'Fachgutachten'],
    },
}
# The language notice on English pages (build.py writes it into /lang.js; founder, Dec 16, 2026: a reader should never
# feel they have left their language). Shown only to a reader whose language is one of ours: one they read our pages in
# (remembered in their own browser), else their browser's language. A page live in that language: a link to our reviewed
# translation. Any other page: a one-click machine translation, labelled as not reviewed by us, pointing back to the
# English original. Never an automatic redirect, never a language switch in the header. gt: Google Translate's code.
NOTICE = {
    'es': {'gt': 'es', 'has': 'Esta página está disponible en español.', 'read': 'Leer en español',
           'none': 'Esta página todavía no está disponible en español.', 'mt': 'Traducir al español',
           'mt_note': 'Traducción automática de Google, no revisada por The Economic Node. El original en inglés es la versión oficial.',
           'close': 'Cerrar'},
    'pt-BR': {'gt': 'pt', 'has': 'Esta página está disponível em português.', 'read': 'Ler em português',
              'none': 'Esta página ainda não está disponível em português.', 'mt': 'Traduzir para o português',
              'mt_note': 'Tradução automática do Google, não revisada pelo The Economic Node. O original em inglês é a versão oficial.',
              'close': 'Fechar'},
    'zh-Hans': {'gt': 'zh-CN', 'has': '本页有中文版本。', 'read': '阅读中文版',
                'none': '本页尚无中文版本。', 'mt': '机器翻译成中文',
                'mt_note': '由 Google 机器翻译，未经 The Economic Node 审阅。以英文原文为准。', 'close': '关闭'},
    'ja': {'gt': 'ja', 'has': 'このページには日本語版があります。', 'read': '日本語版を読む',
           'none': 'このページはまだ日本語に翻訳されていません。', 'mt': '日本語に機械翻訳する',
           'mt_note': 'Google による機械翻訳で、The Economic Node はレビューしていません。正式な版は英語の原文です。', 'close': '閉じる'},
    'ko': {'gt': 'ko', 'has': '이 페이지는 한국어로도 볼 수 있습니다.', 'read': '한국어로 읽기',
           'none': '이 페이지는 아직 한국어로 번역되지 않았습니다.', 'mt': '한국어로 기계 번역하기',
           'mt_note': 'Google 기계 번역이며 The Economic Node가 검토하지 않았습니다. 공식 버전은 영어 원문입니다.', 'close': '닫기'},
    'tr': {'gt': 'tr', 'has': 'Bu sayfanın Türkçesi var.', 'read': 'Türkçe okuyun',
           'none': 'Bu sayfa henüz Türkçeye çevrilmedi.', 'mt': 'Türkçeye makine çevirisi',
           'mt_note': 'Google makine çevirisidir, The Economic Node tarafından incelenmemiştir. Resmî sürüm İngilizce orijinaldir.',
           'close': 'Kapat'},
    'vi': {'gt': 'vi', 'has': 'Trang này có bản tiếng Việt.', 'read': 'Đọc bằng tiếng Việt',
           'none': 'Trang này chưa có bản tiếng Việt.', 'mt': 'Dịch máy sang tiếng Việt',
           'mt_note': 'Bản dịch máy của Google, chưa được The Economic Node rà soát. Bản gốc tiếng Anh là bản chính thức.',
           'close': 'Đóng'},
    'hi': {'gt': 'hi', 'has': 'यह पेज हिन्दी में भी उपलब्ध है।', 'read': 'हिन्दी में पढ़ें',
           'none': 'यह पेज अभी हिन्दी में उपलब्ध नहीं है।', 'mt': 'हिन्दी में मशीन अनुवाद करें',
           'mt_note': 'Google का मशीन अनुवाद, जिसकी The Economic Node ने समीक्षा नहीं की है। आधिकारिक संस्करण मूल अंग्रेज़ी पाठ है।',
           'close': 'बंद करें'},
    'id': {'gt': 'id', 'has': 'Halaman ini tersedia dalam bahasa Indonesia.', 'read': 'Baca dalam bahasa Indonesia',
           'none': 'Halaman ini belum tersedia dalam bahasa Indonesia.', 'mt': 'Terjemahkan otomatis ke bahasa Indonesia',
           'mt_note': 'Terjemahan mesin oleh Google, tidak ditinjau oleh The Economic Node. Versi resmi adalah naskah asli bahasa Inggris.',
           'close': 'Tutup'},
    'de': {'gt': 'de', 'has': 'Diese Seite gibt es auch auf Deutsch.', 'read': 'Auf Deutsch lesen',
           'none': 'Diese Seite ist noch nicht auf Deutsch verfügbar.', 'mt': 'Maschinell ins Deutsche übersetzen',
           'mt_note': 'Maschinelle Übersetzung von Google, nicht von The Economic Node geprüft. Maßgeblich ist das englische Original.',
           'close': 'Schließen'},
}
MONTHS = {m: i for i, m in enumerate('January February March April May June July August September October November December'.split(), 1)}
EN_PEER = r'peer[- ]review'
BLOCK_SEVERITIES = ('critical', 'major')

BLOCK = set('p li h1 h2 h3 h4 h5 h6 dt dd td th caption figcaption blockquote div section article aside header footer '
            'nav ul ol dl table thead tbody tfoot tr figure main details summary form fieldset legend hr address '
            # inline SVG charts: each <text>, <title> and <desc> is its own segment, so chart labels are translated
            'svg g text title desc defs clippath lineargradient radialgradient marker pattern mask symbol use '
            'rect path line polyline polygon circle ellipse image foreignobject'.split())
OPAQUE = set('pre script style math noscript template textarea'.split())
ATTRS = ('alt', 'title', 'aria-label')
# blocks this tool injects (<!--tr-->), and English-only blocks build.py marks (<!--en-only-->, e.g. the reader-support
# box, whose payment pages are English): removed before extracting and from translated pages
MARK = re.compile(r'<!--(tr|en-only)-->.*?<!--/\1-->\n?', re.S)
# Parts of a page that change with every publication (a count of studies, a list generated from the records) would take
# its translations offline after each release until the next review. build.py marks them <!--tr-keep-->...<!--/tr-keep-->:
# they are left out of the text that is translated and reviewed, and appear on the translated page as they are on the
# English page, marked lang="en". <!--tr-keep:list--> marks a list of our pages (the research register): an item whose page
# is live in the reader's language shows that translation's own reviewed title and description, linked to it; any other
# item stays in English, labelled as such. So a new publication never takes these pages offline, and an edit to their
# fixed text still makes them stale, like any page.
# <!--tr-keep:inline--> marks a short part inside a list or a card (a booked step, a count line): it goes back exactly
# where it was, its first element marked lang="en", with no "kept in English" note, so lists stay valid HTML.
KEEP = re.compile(r'<!--tr-keep(:list|:inline)?-->(.*?)<!--/tr-keep-->', re.S)
KEEP_SLOT = re.compile(r'<div data-tr-keep="(\d+)"></div>')
# Site pages translated besides studies and methods notes (founder, Dec 16, 2026; widened Dec 19, 2026: "add every remaining
# page to the nightly translation queue", so the footer language menu is the same on every page and the Google machine
# translation link it shows for a missing language goes away page by page as each reviewed translation is built).
# Not in the list because their text changes daily or is generated: /releases/, /charts/ and every chart page, /chartbook/,
# /research-index/, /corrections/, /thank-you/. They keep the machine translation link until the founder decides otherwise.
MAP = '/research/explore/'   # the research map: its changing parts are rebuilt per language (tools/explorer.py, source and fill)
SITE_PAGES = ('/research/', MAP, '/about/', '/subscribe/', '/reading-paths/', '/glossary/',
              '/methods/', '/methods/measures/', '/methods/timestamps/', '/data/', '/independence/', '/challenge/',
              '/contact/', '/privacy/', '/terms/', '/licence/', '/media-kit/', '/support/', '/podcast/', '/ai/', '/verify/',
              '/research/extraction/',
              # Work With Us and its three sample reports (founder, Dec 26, 2026: "we want all pages always translated").
              # The footer link to it stays English-only (build.py footer): a new footer item would add a segment to every
              # translated page; translated Contact and Independence link to it, and localize_links follows once it is live.
              '/work-with-us/', '/work-with-us/sample-focused/', '/work-with-us/sample-standard/', '/work-with-us/sample-complex/')

def _question_pages():
    """/questions/ and one answer page per entry of questions.json (founder, Dec 23, 2026: every new page goes into the
    translation queue). The pages exist in dist only once the question layer is live (questions.json pages_live, or the
    TEN_QUESTIONS_PREVIEW preview), so while it is off source_doc finds no English page and `todo` skips them."""
    try:
        with open(os.path.join(ROOT, 'questions.json'), encoding='utf-8') as f: data = json.load(f)
    except (OSError, ValueError): return ()
    ids = sorted(e['id'] for e in data.get('studies', {}).values() if e.get('id'))
    return ('/questions/',) + tuple('/questions/' + (i[2:] if i.startswith('q-') else i) + '/' for i in ids)

SITE_PAGES = SITE_PAGES + _question_pages()

def strip_keep(doc):
    """The page with every kept block replaced by an empty numbered slot (a block element, so it never joins a segment)."""
    n = iter(range(10 ** 6))
    return KEEP.sub(lambda m: f'<div data-tr-keep="{next(n)}"></div>', doc)

def fill_keep(doc, full, lang, live):
    """Puts the kept blocks of the English page (full) back into its translation (doc). live: {english path: (title,
    description)} of the pages live in lang."""
    L = LANGS[lang]; blocks = KEEP.findall(full)
    def item(m):
        attrs, inner = m.group(1), m.group(2)
        a = re.search(r'<a class="pt" href="([^"#?]+)[^"]*">.*?</a>', inner, re.S)
        if not a: return m.group(0)
        if a.group(1) in live:
            t, d = live[a.group(1)]
            thumb = re.search(r'<a class="thumb"[^>]*>.*?</a>', inner, re.S)
            thumb = thumb.group(0).replace('<img ', '<img lang="en" ', 1) if thumb else ''
            return (f'<li{attrs} lang="{L["html_lang"]}">{thumb}<div><a class="pt" href="{tr_path(a.group(1), lang)}">{t}</a>'
                    + (f'<p class="rsum">{d}</p>' if d else '') + '</div></li>')
        return (f'<li{attrs}>' + inner[:a.end()] + f' <span class="muted" lang="{L["html_lang"]}">{L["in_en"]}</span>'
                + inner[a.end():] + '</li>')
    def slot(m):
        i = int(m.group(1))
        if i >= len(blocks): return ''
        kind, body = blocks[i]
        if kind == ':inline': return re.sub(r'^(\s*<[a-zA-Z][a-zA-Z0-9]*)', r'\1 lang="en"', body, count=1)
        if kind: return '<div lang="en">' + re.sub(r'<li\b([^>]*)>(.*?)</li>', item, body, flags=re.S) + '</div>'
        return f'<div class="tr-kept"><p class="muted" lang="{L["html_lang"]}">{L["kept"]}</p><div lang="en">{body}</div></div>'
    return KEEP_SLOT.sub(slot, doc)

def localize_links(doc, lang, live):
    """Links on a translated page to our pages that are live in the same language go to those translations (the logo
    to the language's landing page). Links marked hreflang (the link to the English original) are left alone. Links to
    our pages that are not live in the language are marked hreflang="en"."""
    def tag(m):
        t = m.group(0)
        if 'hreflang=' in t: return t
        h = re.search(r'href="(/[^"#?]*)([^"]*)"', t)
        if not h: return t
        if h.group(1) in live: return t[:h.start()] + f'href="{tr_path(h.group(1), lang)}{h.group(2)}"' + t[h.end():]
        # a page of ours that is not live in this language: say so to the browser (hreflang), and lang.js offers the
        # reader a machine translation there; files (data, feeds) are not pages
        dirs = tuple('/' + L['dir'] + '/' for L in LANGS.values())
        if h.group(1).endswith('/') and not h.group(1).startswith(dirs): return t[:-1] + ' hreflang="en">'
        return t
    return re.sub(r'<a\b[^>]*>', tag, doc)

def sha(s): return hashlib.sha256(s.encode('utf-8')).hexdigest()

# ---------- segments ----------

class _Tags(HTMLParser):
    """Records every tag with its exact offsets in the source."""
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src; self.tags = []
        self.lines = [0]
        for m in re.finditer('\n', src): self.lines.append(m.end())
    def _off(self):
        ln, col = self.getpos(); return self.lines[ln - 1] + col
    def handle_starttag(self, tag, attrs):
        s = self._off(); raw = self.get_starttag_text(); self.tags.append((s, s + len(raw), tag, 'start', raw))
    def handle_startendtag(self, tag, attrs):
        s = self._off(); raw = self.get_starttag_text(); self.tags.append((s, s + len(raw), tag, 'startend', raw))
    def handle_endtag(self, tag):
        s = self._off(); e = self.src.index('>', s) + 1; self.tags.append((s, e, tag, 'end', self.src[s:e]))

def _region(doc, tags):
    starts = [t for t in tags if t[2] == 'main' and t[3] == 'start']
    ends = [t for t in tags if t[2] == 'main' and t[3] == 'end']
    if starts and ends: return starts[0][1], ends[-1][0]
    b = [t for t in tags if t[2] == 'body' and t[3] == 'start']; be = [t for t in tags if t[2] == 'body' and t[3] == 'end']
    return (b[0][1] if b else 0), (be[-1][0] if be else len(doc))

def plain(s): return html.unescape(re.sub(r'<[^>]+>', '', s))

def extract(doc):
    """Segments of an English page: list of dicts {kind: text|attr|title|description, en, start, end} in document
    order. start/end are offsets in doc (None for title and description, which are set in the head)."""
    doc = MARK.sub('', doc)
    p = _Tags(doc); p.feed(doc); p.close()
    lo, hi = _region(doc, p.tags)
    segs = []
    def flush(a, b):
        span = doc[a:b]
        if not re.search(r'[^\W\d_]', plain(span)): return
        a += len(span) - len(span.lstrip()); b -= len(span) - len(span.rstrip())
        segs.append({'kind': 'text', 'en': doc[a:b], 'start': a, 'end': b})
    run, opaque, depth = lo, None, 0
    for s, e, tag, kind, raw in p.tags:
        if s < lo or s >= hi: continue
        if opaque:
            if tag == opaque: depth += {'start': 1, 'end': -1}.get(kind, 0)
            if depth == 0: opaque, run = None, e
            continue
        if tag in OPAQUE and kind == 'start':
            flush(run, s); opaque, depth = tag, 1; continue
        if tag in BLOCK:
            flush(run, s); run = e
        if kind in ('start', 'startend'):
            for a in ATTRS:
                m = re.search(r'\s' + a + r'="([^"]*)"', raw)
                if m and re.search(r'[^\W\d_]', html.unescape(m.group(1))):
                    segs.append({'kind': 'attr', 'en': m.group(1), 'start': s + m.start(1), 'end': s + m.end(1)})
    if not opaque: flush(run, hi)
    segs.sort(key=lambda x: x['start'])
    # A page's search title and search description (build.py seo_title, study.json search_description) are English
    # search metadata: translations keep translating the page's own title and description, carried in these tags.
    t = (re.search(r'<meta name="ten:translate-title" content="([^"]*)"', doc) or re.search(r'<title>(.*?)</title>', doc, re.S))
    d = (re.search(r'<meta name="ten:translate-description" content="([^"]*)"', doc)
         or re.search(r'<meta name="description" content="([^"]*)"', doc))
    head = []
    if t: head.append({'kind': 'title', 'en': re.sub(r'\s*\|\s*The Economic Node$', '', t.group(1).strip()), 'start': None, 'end': None})
    if d: head.append({'kind': 'description', 'en': d.group(1), 'start': None, 'end': None})
    return head + segs

def key_of(path): return path.strip('/')

# ---------- language landing pages ----------
# Founder, Dec 15, 2026: each language gets a landing page (/es/, /pt/, /zh/, /ja/, /ko/) instead of a translation of the
# English homepage, which changes too often to keep reviewed. Its fixed text is translations/_home/source.html (an
# English source like any page: translated, checked and reviewed the same way, under the key '_home'); the list of
# that language's live pages is filled in at build time from their own reviewed titles and descriptions, so it needs
# no review and never goes stale. The English homepage, not this source, is the page the landing pages stand in for.
HOME = '/_home/'
HOME_SRC = os.path.join(TDIR, '_home', 'source.html')
GROUPS = (('research', '/research/'), ('methods', '/methods/'))

def home_doc(dist):
    """The English source of the landing pages: the built homepage's shell (head, header, footer) with its own title,
    description and <main> replaced by translations/_home/source.html. None if the homepage is not built."""
    f = os.path.join(dist, 'index.html')
    if not os.path.isfile(f) or not os.path.isfile(HOME_SRC): return None
    doc, src = open(f, encoding='utf-8').read(), open(HOME_SRC, encoding='utf-8').read()
    meta = json.loads(re.match(r'<!--(.*?)-->', src, re.S).group(1)); body = src[src.index('-->') + 3:].strip()
    doc = MARK.sub('', doc)
    doc = re.sub(r'\n?<meta name="ten:translate-(?:title|description)" content="[^"]*">', '', doc)
    doc = re.sub(r'<title>.*?</title>', lambda m: f'<title>{html.escape(meta["title"], quote=False)}</title>', doc, count=1, flags=re.S)
    doc = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(meta['description']) + m.group(2), doc, count=1)
    return re.sub(r'(<main id="main">).*(</main>)', lambda m: m.group(1) + '\n' + body + '\n' + m.group(2), doc, count=1, flags=re.S)

def source_doc(dist, path):
    """The built English text that a translation of path is made from, or None if it is not published."""
    if path == HOME: return home_doc(dist)
    f = dist_file(dist, path)
    if not os.path.isfile(f): return None
    doc = strip_keep(open(f, encoding='utf-8').read())
    return explorer().source(doc) if path == MAP and '<!--map:script-->' in doc else doc

def explorer():
    if os.path.join(ROOT, 'tools') not in sys.path: sys.path.append(os.path.join(ROOT, 'tools'))
    import explorer as X
    return X

def map_only_words_missing(path, doc, lang):
    """True when the map's translation lacks only strings of its data (a new study or link) and everything it has passes the
    mechanical check: the map then stays live and shows those strings in English until they are translated."""
    if path != MAP: return False
    doc = MARK.sub('', doc); at = doc.find(explorer().WORDS)
    segs = extract(doc); trs, _ = match(segs, load(tfile(path, lang)) or {'segments': []})
    gone = [s for s, tr in zip(segs, trs) if tr is None]
    if at < 0 or not gone or any(s['start'] is None or s['start'] < at for s in gone): return False
    have = [(s, tr) for s, tr in zip(segs, trs) if tr is not None]
    return not check_pairs([s for s, _ in have], [tr for _, tr in have], lang)

def fill_home(doc, lang, live):
    """Puts the list of a language's live pages ({english path: (title, description)}) into its landing page; a group
    with no live page is left out with its heading."""
    for g, prefix in GROUPS:
        items = ''.join(f'<li><a class="pt" href="{tr_path(p, lang)}">{t}</a>' + (f'<br><small>{d}</small>' if d else '') + '</li>'
                        for p, (t, d) in sorted(live.items()) if p.startswith(prefix) and p not in SITE_PAGES)
        pat = re.compile(r'<section class="tr-group" data-group="' + g + r'">.*?</section>\n?', re.S)
        doc = pat.sub((lambda m: m.group(0).replace(f'<!--tr-pages:{g}-->', f'<ul class="pubs">{items}</ul>')) if items else '', doc)
    return doc
def tr_path(path, lang): return '/' + LANGS[lang]['dir'] + '/' + ('' if path in (HOME, '/') else key_of(path) + '/')
def tfile(path, lang): return os.path.join(TDIR, key_of(path), lang + '.json')
def rfile(path, lang): return os.path.join(TDIR, key_of(path), f'review-{lang}.json')

def load(f):
    if not os.path.isfile(f): return None
    with open(f, encoding='utf-8') as fh: return json.load(fh)

def source_sha(t): return sha(json.dumps([s['en'] for s in t['segments']], ensure_ascii=False))
def tr_hash(t): return sha(json.dumps(t['segments'], ensure_ascii=False, sort_keys=True))

# ---------- trivial English edits (founder, Dec 17, 2026, to cut cost) ----------
# An English edit that changes only spelling (British to US forms), a link or image address, or spacing does not change
# what a sentence says, so its translation and that translation's outside review stay valid: the translation is
# carried over (with the new link addresses) instead of being taken offline and reviewed again in every language.
# Anything else, including added or removed formatting, a changed word or a changed number, still makes it stale.
_UK_US = [
    (r'\b(\w{3,}?)is(e|es|ed|ing|ation|ations|er|ers)\b', r'\1iz\2'),          # organise, realised, organisation
    (r'\b(\w{2,}?)ys(e|es|ed|ing)\b', r'\1yz\2'),                             # analyse, paralysed
    (r'\b(behavi|col|fav|lab|neighb|hon|flav|harb|rum|hum|vap|endeav|sav)our', r'\1or'),
    (r'\b(cent|met|lit|fib|theat)re(s|d)?\b', r'\1er\2'),
    (r'\b(travel|model|label|cancel|signal|total|level|fuel|channel|tunnel|marshal|equal|counsel)l(ed|ing|er|ers|or|ors)\b', r'\1\2'),
    (r'\bageing\b', 'aging'), (r'\bgrey', 'gray'), (r'\b(def|off)ence', r'\1ense'), (r'\blicence', 'license'),
    (r'\bprogramme', 'program'), (r'\bcatalogue', 'catalog'), (r'\bjudgement', 'judgment'),
]
_ADDR = re.compile(r'\b(href|src)="([^"]*)"')
# Until Dec 19, 2026 a study's version line ended "· Last revised <date></span>"; that date is now a kept block of its
# own (build.py), so the same line without it is the same segment, and its translation loses its last " · " part.
LASTREV = re.compile(r' · Last revised [A-Z][a-z]+ \d{1,2}, \d{4}(?=</span>$)')

def trivial_key(en):
    """The English text with link and image addresses, spacing and British spellings normalised: two segments with the
    same key say the same thing in the same formatting."""
    s = _ADDR.sub(r'\1=""', html.unescape(LASTREV.sub('', en)))
    s = re.sub(r'\s+', ' ', s).strip()
    for a, b in _UK_US:
        s = re.sub(a, b, s, flags=re.I)
    return s

def english_key(s):
    """Short fingerprint of a segment's English, the same after a trivial edit (trivial_key). A review record keeps these
    for every string the reviewer has read (`read_segments`), so a later English edit can send only the new strings
    (changed.py) even when the reviewed file itself is not in git (a squash merge drops it)."""
    return sha(s.get('kind', 'text') + '\0' + trivial_key(s['en']))[:12]

def carry_tr(old_en, new_en, tr):
    """The translation of old_en, valid for new_en when the English change is trivial (trivial_key): the same text with
    any changed link or image address replaced. None when the change is not trivial or an address cannot be moved."""
    if old_en == new_en: return tr
    if trivial_key(old_en) != trivial_key(new_en): return None
    if LASTREV.search(old_en) or LASTREV.search(new_en):
        # only the move of the date out of the line carries over (a changed date is a real change)
        if LASTREV.search(new_en) or LASTREV.sub('', old_en) != new_en or not tr.endswith('</span>') or ' · ' not in tr: return None
        return tr[:tr.rfind(' · ')] + '</span>'
    for (a1, v1), (a2, v2) in zip(_ADDR.findall(old_en), _ADDR.findall(new_en)):
        if v1 == v2: continue
        was = f'{a1}="{v1}"'
        if was not in tr: return None
        tr = tr.replace(was, f'{a2}="{v2}"', 1)
    return tr

def match(segs, t, carried=None):
    """Pairs each current English segment with a translation by exact English text (in order, so repeated texts
    each get their own); a segment left over is paired with an unused translation whose English differs only
    trivially (carry_tr). Returns (list of translations or None per segment, list of unused translated pairs).
    carried, a list, receives the indexes of segments paired by a trivial edit."""
    pool = {}
    for i, s in enumerate(t['segments'] if t else []): pool.setdefault((s.get('kind', 'text'), s['en']), []).append(i)
    used, out = set(), []
    for s in segs:
        idx = pool.get((s['kind'], s['en']), [])
        idx = [i for i in idx if i not in used]
        if idx and (t['segments'][idx[0]].get('tr') or '').strip():
            used.add(idx[0]); out.append(t['segments'][idx[0]]['tr'])
        else:
            if idx: used.add(idx[0])
            out.append(None)
    if t and None in out:
        loose = {}
        for i, s in enumerate(t['segments']):
            if i not in used and (s.get('tr') or '').strip():
                loose.setdefault((s.get('kind', 'text'), trivial_key(s['en'])), []).append(i)
        for n, s in enumerate(segs):
            if out[n] is not None: continue
            idx = [i for i in loose.get((s['kind'], trivial_key(s['en'])), []) if i not in used]
            for i in idx:
                tr = carry_tr(t['segments'][i]['en'], s['en'], t['segments'][i]['tr'])
                if tr is not None:
                    used.add(i); out[n] = tr
                    if carried is not None: carried.append(n)
                    break
    unused = [t['segments'][i] for i in range(len(t['segments'] if t else [])) if i not in used]
    return out, unused

def kept_segments(doc):
    """The segments (kind, English) of a page's kept blocks (<!--tr-keep-->), as they were cut before being kept."""
    out = []
    for _, body in KEEP.findall(MARK.sub('', doc)):
        out += [(s['kind'], s['en']) for s in extract('<main>' + body + '</main>') if s['kind'] in ('text', 'attr')]
    return out

def moved_to_kept(unused, doc):
    """True when every translated segment that no longer has an English match is, exactly, a segment of a block that
    build.py now keeps in English (the revision-log table; founder, Dec 19, 2026): it left the translation, not the page.
    Each kept segment answers for one removed segment only."""
    pool = kept_segments(doc)
    for s in unused:
        k = (s.get('kind', 'text'), s['en'])
        if k not in pool: return False
        pool.remove(k)
    return True

def prepare(path, doc, lang, full=None):
    """Creates or refreshes translations/<page>/<lang>.json from the English page (doc, as source_doc gives it; full,
    the built page with its kept blocks, if any): keeps every existing translation whose English text is unchanged and
    adds empty entries for new or changed text. Returns (file, todo count)."""
    segs = extract(doc); f = tfile(path, lang); t = load(f)
    carried = []
    trs, unused = match(segs, t, carried)
    if unused and not moved_to_kept(unused, full or doc): carried = None   # text was removed from the page: review again
    new = {'lang': lang, 'source': path, 'segments': [{'kind': s['kind'], 'en': s['en'], 'tr': tr or ''} for s, tr in zip(segs, trs)]}
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, 'w', encoding='utf-8') as fh: fh.write(json.dumps(new, ensure_ascii=False, indent=1) + '\n')
    carry_review(path, lang, t, new, carried, trs, unused)
    return f, sum(1 for x in trs if x is None)

def carry_review(path, lang, old, new, carried, trs, unused):
    """When the only English changes since the reviewed text are trivial (carry_tr), and any translated text that went
    away was moved into a block kept in English (moved_to_kept; prepare passes carried=None otherwise), the outside
    review of the old text is kept for the new one: its hashes move to the new text and the move is recorded under
    carried_over. Any other change leaves the review on the old text, so the page is reviewed again."""
    r = load(rfile(path, lang))
    if carried is None or not (old and r) or not (carried or unused) or None in trs: return
    if r.get('translation_sha256') != tr_hash(old): return
    if len(old['segments']) != len(new['segments']) + len(unused): return
    why = []
    if carried: why.append('English changed only in spelling, link addresses or spacing')
    if unused: why.append(f'{len(unused)} segment(s) now kept in English (revision log, dates)')
    r.setdefault('carried_over', []).append({'from_translation_sha256': r['translation_sha256'],
                                             'date': __import__('datetime').date.today().isoformat(),
                                             'segments': len(carried) + len(unused), **({} if unused else {'numbers_kept': True}),
                                             'reason': '; '.join(why)})
    r['translation_sha256'] = tr_hash(new)
    r['source_sha256'] = sha(json.dumps([s['en'] for s in new['segments']], ensure_ascii=False))
    with open(rfile(path, lang), 'w', encoding='utf-8') as fh: fh.write(json.dumps(r, ensure_ascii=False, indent=1) + '\n')

def close_fixed(path, lang, today=None):
    """Mark the open critical/major findings as `fixed:` after Claude edited the text to answer them. A `fixed:` response
    closes a finding only once the minimal-diff review of the edited segments has come back (status: delta_pending is
    empty); new findings from that review stay open as usual (founder, Dec 20, 2026). Returns the ids marked."""
    r = load(rfile(path, lang)); ids = []
    if not r or not (delta_pending(r)[0] or r.get('delta_reviews')): return ids   # no minimal-diff review pending or done, so nothing can be marked fixed
    pending = bool(delta_pending(r)[0])   # edits answering the findings are waiting for their review
    resp = r.setdefault('responses', {})
    for f in r.get('findings', []):
        if f.get('severity') in BLOCK_SEVERITIES and (pending or not f.get('delta_review')) and not re.match(r'(rejected|limitation|fixed):\s*\S', resp.get(f['id'], '')):   # findings of a minimal-diff review stay open until fixed again
            resp[f['id']] = 'fixed: text edited ' + (today or __import__('datetime').date.today().isoformat()) + '; the edited segments go to the next minimal-diff review'; ids.append(f['id'])
    with open(rfile(path, lang), 'w', encoding='utf-8') as fh: fh.write(json.dumps(r, ensure_ascii=False, indent=1) + '\n')
    return ids

def record_delta(path, lang, segments, reason, today=None):
    """Minimal-diff review (founder, Dec 20, 2026) of translation edits on unchanged English, such as answers to findings.
    Changed English does not need it and must not use it: review.py finds and sends the changed strings by itself and moves
    the record only when their review is back (changed.py). Here the review's hashes move to the current text, and the move is recorded under carried_over with `delta`, the
    1-based numbers of the changed segments. review.py sends just those segments in the next batch and then stamps
    `delta_reviewed`; the rest of the page keeps its existing review. Returns False if there is no review to move."""
    t = load(tfile(path, lang)); r = load(rfile(path, lang))
    if not (t and r) or not segments: return False
    same = r.get('source_sha256') == source_sha(t)   # same English: finding numbers still fit
    r.setdefault('carried_over', []).append({'from_translation_sha256': r['translation_sha256'],
                                             'date': today or __import__('datetime').date.today().isoformat(),
                                             'segments': len(segments), 'delta': sorted(set(segments)), 'reason': reason,
                                             **({'numbers_kept': True} if same else {})})
    r['translation_sha256'] = tr_hash(t)
    r['source_sha256'] = sha(json.dumps([x['en'] for x in t['segments']], ensure_ascii=False))
    with open(rfile(path, lang), 'w', encoding='utf-8') as fh: fh.write(json.dumps(r, ensure_ascii=False, indent=1) + '\n')
    return True

def delta_pending(r):
    """1-based segment numbers waiting for a minimal-diff review, and how many delta reviews this review already had."""
    ent = (r or {}).get('carried_over') or []
    todo = sorted({n for e in ent if e.get('delta') and not e.get('delta_reviewed') for n in e['delta']})
    # the review of changed English is that English version's one round, so reviews of fixes are counted from there
    last = max((i for i, e in enumerate(ent) if e.get('english')), default=-1)
    done = sum(1 for e in ent[last + 1:] if e.get('delta_reviewed'))
    return todo, done

# ---------- mechanical checks ----------

def _numbers(text, lang, en_text='', months=False):
    """Values of every number written in digits, parsed the way the language writes them. Returns (values, errors)."""
    # tags become spaces, so a number right after a closing tag (</a><a>2 ...) is still read as its own number
    text = html.unescape(re.sub(r'<[^>]+>', ' ', text)).replace(' ', ' ').replace(' ', ' ').replace(' ', ' ')
    vals, errs = [], []
    if lang == 'en': dec, grp = '.', ','
    else: dec, grp = LANGS[lang]['decimal'], LANGS[lang]['group']
    g = re.escape(grp)
    pat = re.compile(r'(?<![A-Za-z0-9_.,])\d+(?:[.,]\d+)*' if grp != ' ' else r'(?<![A-Za-z0-9_.,])\d{1,3}(?: \d{3})+(?![\d])(?:[.,]\d+)?|(?<![A-Za-z0-9_.,])\d+(?:[.,]\d+)*')
    for m in pat.finditer(text):
        tok = m.group(0).rstrip('.,')
        body = tok.replace(' ', '') if grp == ' ' else tok
        parts = re.split(r'([.,])', body)
        seps = parts[1::2]; nums = parts[0::2]
        # grouping separators: every group after the first exactly 3 digits
        if grp != ' ' and seps and all(sp == grp for sp in seps) and all(len(n) == 3 for n in nums[1:]) and len(nums[0]) <= 3:
            v = ''.join(nums)
        elif grp != ' ' and len(seps) >= 2 and all(sp == grp for sp in seps[:-1]) and seps[-1] == dec and all(len(n) == 3 for n in nums[1:-1]) and len(nums[0]) <= 3:
            v = ''.join(nums[:-1]) + '.' + nums[-1]
        elif len(seps) == 1 and seps[0] == dec:
            v = nums[0] + '.' + nums[1]
        elif not seps:
            v = nums[0]
        elif len(seps) > 1 and len(set(seps)) == 1:   # version numbers and dotted identifiers (1.2.3): compared literally
            vals.append(tok); continue
        elif tok in plain(en_text) and not re.fullmatch(r'\d{1,3}(?:[.,]\d{3})+', tok):
            # left exactly as in the English and unambiguous for this language's readers (a version such as 4.0)
            vals += _numbers(tok, 'en')[0]; continue
        else:
            errs.append(f'"{tok}" is not written the way {lang} writes numbers'); vals.append(tok); continue
        try: vals.append(str(Decimal(v).normalize()))
        except InvalidOperation: vals.append(tok)
    if lang == 'en' and months:   # month names in dates count as their number (December 9, 2026 -> 12, 9, 2026)
        for m in re.finditer(r'\b(' + '|'.join(MONTHS) + r')\b(?=\s+\d)', text):
            vals.append(str(Decimal(MONTHS[m.group(1)]).normalize()))   # normalized like every other value (October -> 1E+1)
    return sorted(vals), errs

def _inline(s):
    tags = sorted(re.sub(r'\s+', ' ', m.group(0)) for m in re.finditer(r'<(?!/)[a-zA-Z][^>]*>', s))
    code = sorted(re.findall(r'<code>(.*?)</code>', s, re.S))
    return tags, code

# ---------- Dec 20, 2026 translation audit (founder approved the list): rules a program can check ----------
# Hard errors (they were found in a real translation and no reviewer or digit check could see them):
#  - a sat defined in words must be a hundred-millionth. The digit check cannot see number words, so a Hindi page said
#    "one billionth" (सौ-करोड़वाँ) and passed it.
#  - Hindi writes large numbers with the international words, never लाख/करोड़/अरब/खरब (GLOSSARY.md, Numbers).
SAT_DEF = {
    'es': r'cienmillon[eé]sima', 'pt-BR': r'cem milion[eé]simo|centésimo de milionésimo|cem milh|100\s?milh', 'zh-Hans': r'一亿分之一', 'ja': r'一億分の一',
    'ko': r'일억분의 일', 'tr': r'yüz milyonda bir', 'vi': r'một phần trăm triệu|trăm triệu phần', 'hi': r'सौ मिलियन',
    'id': r'seperseratus juta|seratus juta', 'de': r'hundertmillionstel',
}
HI_BANNED_NUMBER_WORDS = r'लाख|करोड़|करोड|अरब|खरब'

def audit_errors(en, tr, lang):
    """Errors for one segment from the Dec 20, 2026 translation audit (GLOSSARY.md "Core terms")."""
    out = []
    if re.search(r'\bsats?\b[^.]{0,40}hundred-millionth', plain(en), re.I) and not re.search(SAT_DEF[lang], plain(tr), re.I):
        out.append(f'a hundred-millionth must be written as the glossary says ({SAT_DEF[lang]}): a sat is one hundred-millionth of a bitcoin')
    if lang == 'hi' and re.search(HI_BANNED_NUMBER_WORDS, plain(tr)):
        out.append('Hindi never uses लाख/करोड़/अरब/खरब (GLOSSARY.md, Numbers): write digits, or मिलियन/बिलियन')
    return out

# Warnings only (printed by `translate.py check` as LINT, never a failure: a live translation must not go offline over a
# word list). Each pattern came from a real finding; see translations/README.md "Audit rules (Dec 20, 2026)".
LINT = {
    'es': [(r'\bagrup\w*', 'agrup-: batching is "lote", consolidation "consolidación"'), (r'\btú\b', 'address the reader as usted everywhere, headings included')],
    'pt-BR': [],
    'zh-Hans': [(r'归集|换手', 'exchange jargon: use 合并到一起 / 易手'), (r'(?<![=\w<])"(?![>\s])', 'use curly quotes “ ” in Chinese text')],
    'ja': [(r'支出|消費', 'spent is 使われる / 使用, never 支出 or 消費 (expenditure)'), (r'小口|高齢化', '小口 reads as retail holders and 高齢化 as an ageing population: use 少額 / 古くなる'),
           (r'盲検', '盲検 is clinical-trial vocabulary'), (r'取引(?!所)', 'transaction is トランザクション, not 取引')],
    'ko': [(r'[가-힣]+(?:연구은|연구을)', 'particle disagrees with the final sound of the word before it'), (r'\?의', 'a study title was dropped into the sentence with no bracket'),
           (r'거래(?!소)', 'transaction is 트랜잭션, not 거래'), (r'모으기|물량', 'retail-trading wording: coins are not collected or "volume"')],
    'tr': [(r"\bcoin(?=[a-zçğıöşü])", "coin takes an apostrophe before a suffix (coin'ler)"), (r'el değiştir', 'el değiştirmek means changes hands (people): use hareket etmek for coins')],
    'vi': [(r'coin[^.]{0,40}nắm giữ', 'nắm giữ is for people; for coins use chiếm'), (r'tiền thối', 'change is tiền thừa')],
    'hi': [(r'(?<!बिट)कॉइन(?!बेस)', 'coin is सिक्का (title and body alike)'), (r'जमा करना', 'जमा करना reads as depositing or saving')],
    'id': [(r'\b(?:hanyalah|benar-benar)\b', 'added intensifier or limiter'), (r'masa kepemilikan', 'holding period is lama dipegang')],
    'de': [(r'\b(?:eine|einer|keine) Coin\b', 'Coin is masculine: ein Coin, einen Coin'), (r'\bAusgaben?\b', 'spent is ausgeben / das Ausgeben, never the noun Ausgabe(n) (expense)'),
           (r'(?<![-\w])Chain\b', 'the chain is die Blockchain on every page')],
}
# A proof word the English does not use: hedges keep their strength (GLOSSARY.md, Hedges).
PROOF = {'es': r'demuestr|prueba que|comprobad', 'pt-BR': r'prova que|comprovad|demonstr', 'zh-Hans': r'证明|证实', 'ja': r'証明|立証', 'ko': r'입증|증명',
         'tr': r'kanıt', 'vi': r'chứng minh', 'hi': r'सिद्ध|प्रमाणित', 'id': r'terbukti|membuktikan|bukti', 'de': r'bewiesen|Beweis|belegt'}
EN_PROOF = r'prov|proof|demonstrat|confirm|verif|evidence'
COIN_WORD = {'es': r'moneda', 'pt-BR': r'moeda', 'zh-Hans': r'币', 'ja': r'コイン', 'ko': r'코인', 'tr': r'coin', 'vi': r'coin', 'hi': r'सिक्क', 'id': r'koin', 'de': r'Coin'}
BITCOIN_WORD = r'bitcoin|ビットコイン|比特币|비트코인|बिटकॉइन'
GLOSS_FIRST_USE = ('coinbase', 'Lightning')

def lint_pairs(segs, trs, lang):
    """Warnings for one translation: (segment number, message). Never blocks publication."""
    out = []
    for i, (s, tr) in enumerate(zip(segs, trs), 1):
        if tr is None: continue
        en, t = plain(s['en']), plain(tr)
        out += [(i, m) for pat, m in LINT.get(lang, []) if re.search(pat, t)]
        if re.search(PROOF[lang], t, re.I) and not re.search(EN_PROOF, en, re.I):
            out.append((i, 'proof wording the English does not have (hedges keep their strength)'))
        if s['kind'] in ('title', 'description') and re.search(r'\bcoins?\b', en, re.I) and re.search(COIN_WORD[lang], t, re.I) and not re.search(BITCOIN_WORD, t, re.I):
            out.append((i, 'a title or description that says coin must also say bitcoin (the word can mean currency or a cryptocurrency)'))
    extra = (load(os.path.join(TDIR, 'lint-extra.json')) or {}).get(lang, [])
    for i, (s, tr) in enumerate(zip(segs, trs), 1):
        if tr is None: continue
        en, t = plain(s['en']), plain(tr)
        for r in extra:
            if r.get('en_trigger') and not re.search(r['en_trigger'], en, re.S): continue
            m = re.search(r['re'], t)
            if m: out.append((i, f'{r["why"]} (found "{m.group(0)[:30]}")'))
    joined = [(i, plain(tr)) for i, tr in enumerate(trs, 1) if tr is not None]
    for w in GLOSS_FIRST_USE:
        for i, t in joined:
            m = re.search(w, t, re.I)
            if m:
                if not re.search(r'[(（\[]', t[m.end():m.end() + 60]): out.append((i, f'gloss {w} at first use on the page, in brackets'))
                break
    return out

def check_pairs(segs, trs, lang):
    """Errors that block publication. Each error names the segment number (as in review bundles)."""
    errs = []
    for i, (s, tr) in enumerate(zip(segs, trs), 1):
        if tr is None: errs.append(f'[{i}] not translated (or the English changed): {plain(s["en"])[:70]}'); continue
        ne, _ = _numbers(s['en'], 'en', months=LANGS[lang]['months']); nt, bad = _numbers(tr, lang, s['en'])
        errs += [f'[{i}] {b}' for b in bad]
        if re.search(r'(?![0-9])\d', tr): errs.append(f'[{i}] write digits as 0-9 (no native or full-width digits), as the English does')
        if s['en'].count('{n}') != tr.count('{n}'): errs.append(f'[{i}] keep {{n}} (a number goes there)')
        if ne != nt: errs.append(f'[{i}] numbers differ: English {ne}, translation {nt}')
        if s['kind'] == 'text':
            te, ce = _inline(s['en']); tt, ct = _inline(tr)
            if te != tt: errs.append(f'[{i}] links or formatting differ from the English')
            if ce != ct: errs.append(f'[{i}] inline code changed (code is never translated)')
        elif re.search(r'[<>"]', tr):
            errs.append(f'[{i}] {s["kind"]} must be plain text without < > or "')
        errs += [f'[{i}] {e}' for e in audit_errors(s['en'], tr, lang)]
        peer = sum(len(re.findall(p, plain(tr), re.I)) for p in LANGS[lang]['peer'])
        if peer > len(re.findall(EN_PEER, plain(s['en']), re.I)):
            errs.append(f'[{i}] says "peer review", which the English does not (AI review is never called peer review)')
        for kind, key in (('description', 'desc'), ('title', 'title')):
            lo, hi = LANGS[lang][key]
            if s['kind'] == kind and not lo <= len(html.unescape(tr)) <= hi:
                errs.append(f'[{i}] {kind} must be {lo} to {hi} characters (now {len(html.unescape(tr))})')
    return errs

def lint_inputs(doc, path, lang):
    """(segments, matched translations, language) for lint_pairs."""
    segs = extract(doc); trs, _ = match(segs, load(tfile(path, lang)) or {'segments': []})
    return segs, trs, lang

def status(path, doc, lang):
    """(state, details). state: missing | incomplete | failing | unreviewed | blocked | ready."""
    t = load(tfile(path, lang))
    if not t: return 'missing', []
    segs = extract(doc); trs, _ = match(segs, t)
    errs = check_pairs(segs, trs, lang)
    if any(x is None for x in trs): return 'incomplete', errs
    if errs: return 'failing', errs
    r = load(rfile(path, lang))
    if not r or r.get('translation_sha256') != tr_hash(t): return 'unreviewed', []
    resp = r.get('responses') or {}
    judged = not delta_pending(r)[0]   # a `fixed:` response counts only once the minimal-diff review of the edited segments is back
    open_f = [f'{f["id"]} ({f["severity"]}): {f.get("problem", "")[:90]}' for f in r.get('findings', [])
              if f.get('severity') in BLOCK_SEVERITIES and not re.match(r'(rejected|limitation' + ('|fixed' if judged else '') + r'):\s*\S', resp.get(f['id'], ''))]
    return ('blocked', open_f) if open_f else ('ready', [])

# ---------- editorial stability (founder, Dec 19, 2026) ----------
# A study or methods note is first translated once its English has settled, not on a fixed wait: it is published, the
# post-release cold read is done, no substantive change to it is pending, and its reusable text passes the writing
# standard. `translate.py settle <path>` records that in translations/settled.json; `todo` lists a new page only after.
# Site pages and the landing pages are not gated, and a page that already has a translation keeps being maintained.
def settled_file(): return os.path.join(TDIR, 'settled.json')

def settled(path):
    return ((load(settled_file()) or {}).get('pages') or {}).get(path)

def needs_settling(path):
    """True for a study or methods note with no translation yet and no settled record."""
    if path in SITE_PAGES or path in (HOME, '/'): return False
    if any(os.path.isfile(tfile(path, l)) for l in LANGS): return False
    return settled(path) is None

def record_settled(path, note, today=None):
    d = load(settled_file()) or {'note': 'Pages whose English has settled (translations/README.md, "When a page is first translated").', 'pages': {}}
    d.setdefault('pages', {})[path] = {'date': today or __import__('datetime').date.today().isoformat(), 'cold_read': note}
    d['pages'] = dict(sorted(d['pages'].items()))
    with open(settled_file(), 'w', encoding='utf-8') as fh: fh.write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')

def pages_with_translations():
    """English paths (e.g. /research/<slug>/) that have a translations folder."""
    out = []
    for d, _, fs in os.walk(TDIR):
        for f in fs:
            if f[:-5] in LANGS and f.endswith('.json'):
                t = load(os.path.join(d, f))
                if t and t.get('source'): out.append(t['source'])
    return sorted(set(out))

# ---------- assembling a translated page ----------

def _title_tag(title, lang, name='The Economic Node'):
    full = f'{title} | {name}'
    return full if len(html.unescape(full)) <= LANGS[lang]['title'][1] else title

def _ld(doc, en_url, url, lang, title, desc):
    skip = {'Organization', 'WebSite', 'Dataset', 'DataDownload', 'ImageObject', 'ContactPoint', 'PropertyValue'}
    def walk(x):
        # An answer page's Question node holds English text (tools/questions.py): a translated page drops it and stays a WebPage.
        if isinstance(x, list): return [walk(v) for v in x if not (isinstance(v, dict) and v.get('@type') == 'Question')]
        if not isinstance(x, dict): return x
        if x.get('@type') in skip: return x
        if x.get('@type') == 'FAQPage':
            x = {k: v for k, v in x.items() if k != 'mainEntity'}; x['@type'] = 'WebPage'
        y = {}
        for k, v in x.items():
            if isinstance(v, str) and v.startswith(en_url) and v[len(en_url):] in ('', '#page', '#article', '#breadcrumb'):
                v = url + v[len(en_url):]
            elif k == 'inLanguage':
                v = lang
            else:
                v = walk(v)
            y[k] = v
        if x.get('@type') in ('ScholarlyArticle', 'TechArticle', 'Article'):
            for k in ('headline', 'name'):
                if k in y: y[k] = html.unescape(title)[:110] if k == 'headline' else html.unescape(title)
            for k in ('description', 'abstract'):
                if k in y: y[k] = html.unescape(desc)
            y['translationOfWork'] = {'@id': en_url + '#article'}
        elif x.get('@type') in ('WebPage', 'AboutPage', 'CollectionPage', 'ContactPage'):
            if 'name' in y: y['name'] = html.unescape(title)
            if 'description' in y: y['description'] = html.unescape(desc)
        if x.get('@type') == 'ListItem' and isinstance(x.get('item'), str) and x['item'] == en_url: y['name'] = html.unescape(title)
        return y
    def sub(m):
        try: data = json.loads(m.group(1))
        except ValueError: return m.group(0)
        return '<script type="application/ld+json">' + json.dumps(walk(data), separators=(',', ':'), ensure_ascii=False) + '</script>'
    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', sub, doc, flags=re.S)

def hreflang_block(base, en_path, langs):
    links = [f'<link rel="alternate" hreflang="en" href="{base}{en_path}">']
    links += [f'<link rel="alternate" hreflang="{LANGS[l]["html_lang"]}" href="{base}{tr_path(en_path, l)}">' for l in langs]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{base}{en_path}">')
    return '<!--tr-->' + ''.join(links) + '<!--/tr-->\n'

def assemble(doc, path, lang, trs, segs, base, langs, interim=False, listed=None, reviewed=False):
    """The translated page: the English page with every segment replaced, then marked as a translation. listed: whether it is
    in the language cluster (default: unless interim). reviewed: an interim page's present text has had its review."""
    L = LANGS[lang]; doc = MARK.sub('', doc)
    en_path = '/' if path == HOME else path   # a landing page stands in for the English homepage
    en_url, url = base + en_path, base + tr_path(path, lang)
    title = desc = None
    body = [(s, tr) for s, tr in zip(segs, trs) if s['start'] is not None]
    for s, tr in zip(segs, trs):
        if s['kind'] == 'title': title = tr
        if s['kind'] == 'description': desc = tr
    for s, tr in sorted(body, key=lambda x: -x[0]['start']):
        doc = doc[:s['start']] + tr + doc[s['end']:]
    title = title or 'The Economic Node'; desc = desc or ''
    doc = re.sub(r'\n?<meta name="ten:translate-(?:title|description)" content="[^"]*">', '', doc)
    # relative links and images point back to the English page's files (data, charts, code)
    def rel(m):
        v = m.group(2)
        if v == '…' or re.match(r'(/|#|[a-z][a-z0-9+.-]*:|//)', v, re.I): return m.group(0)  # '…' = the shortened example snippet in the embed note
        return f'{m.group(1)}="{urljoin(path, v)}"'
    doc = re.sub(r'\b(href|src)="([^"]*)"', rel, doc)
    doc = re.sub(r'<html lang="[^"]*"', f'<html lang="{L["html_lang"]}"', doc, count=1)
    doc = re.sub(r'(<meta name="citation_language" content=")[^"]*(")', lambda m: m.group(1) + L['html_lang'].split('-')[0] + m.group(2), doc, count=1)
    doc = re.sub(r'<title>.*?</title>', f'<title>{_title_tag(title, lang)}</title>', doc, count=1, flags=re.S)
    for attr, val in (('name="description"', desc), ('property="og:title"', title), ('property="og:description"', desc),
                      ('name="twitter:title"', title), ('name="twitter:description"', desc),
                      ('property="og:url"', url), ('property="og:locale"', L['og_locale'])):
        doc = re.sub(r'(<meta ' + re.escape(attr) + r' content=")[^"]*(")', lambda m: m.group(1) + val + m.group(2), doc, count=1)
    if 'property="og:locale"' not in doc:
        doc = doc.replace('</head>', f'<meta property="og:locale" content="{L["og_locale"]}">\n</head>', 1)
    doc = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), doc, count=1)
    doc = _ld(doc, en_url, url, L['html_lang'], title, desc)
    # An interim page is not in the language cluster (the English and live pages do not list it), so it declares no
    # alternates: hreflang must be reciprocal, and a one-way list fails the link audit (Dec 28, 2026).
    if (not interim) if listed is None else listed: doc = doc.replace('</head>', hreflang_block(base, en_path, langs) + '</head>', 1)
    label = (f'<!--tr--><aside class="tr-label" lang="{L["html_lang"]}" aria-label="{L["name"]}"><p>{(INTERIM if reviewed else INTERIM_UNREVIEWED)[lang] if interim else L["label"]}'
             + (f' <a href="{en_path}" hreflang="en" lang="en">{L["read_en"]}</a>.' if path != HOME or interim else '') + '</p></aside><!--/tr-->\n')
    if interim: label = '<!--interim-->' + label
    m = re.search(r'</h1>\n?', doc)
    return doc[:m.end()] + label + doc[m.end():] if m else doc.replace('<main id="main">', '<main id="main">\n' + label, 1)

def mark_english(doc, path, base, langs):
    """Adds hreflang links to the English page. Readers reach their language's page through search engines and AI tools
    (hreflang, sitemap, llms files) and, since Dec 18, 2026, through the footer language menu (build.py add_language_menu)."""
    # remove a language switch left by an earlier pass; the page's own <!--tr-->/<!--en-only--> blocks (byline,
    # listen box, use-this-study bar, per-chart embed links, support box) belong to the English page and must stay
    doc = re.sub(r'<!--tr--><p class="langs">.*?<!--/tr-->\n?', '', doc, flags=re.S)
    return doc.replace('</head>', hreflang_block(base, path, langs) + '</head>', 1)

def dist_file(dist, path):
    return os.path.join(dist, path.strip('/'), 'index.html') if path.endswith('/') else os.path.join(dist, path.strip('/'))

INTERIM = {   # plain notice shown on an interim page, in the reader's language (founder exception Dec 23, 2026; reworded the same day for the one-round rule: the page was reviewed once, the English page is the official version)
    'es': 'Traducción automática, revisada una vez por una IA. La página en inglés se escribió primero y es la versión oficial.',
    'pt-BR': 'Tradução automática, revisada uma vez por uma IA. A página em inglês foi escrita primeiro e é a versão oficial.',
    'zh-Hans': '机器翻译，由AI审校一次。英文页面是原文，也是官方版本。',
    'ja': '機械翻訳で、AIが一度確認しました。英語のページが原文であり、公式版です。',
    'ko': '기계 번역이며 AI가 한 번 검토했습니다. 영어 페이지가 원문이자 공식 버전입니다.',
    'tr': 'Makine çevirisi, bir yapay zekâ tarafından bir kez gözden geçirildi. İngilizce sayfa önce yazıldı ve resmî sürümdür.',
    'vi': 'Bản dịch máy, được một AI rà soát một lần. Trang tiếng Anh được viết trước và là bản chính thức.',
    'hi': 'मशीन अनुवाद, जिसे एक AI ने एक बार जाँचा है। अंग्रेज़ी पेज पहले लिखा गया था और वही आधिकारिक संस्करण है।',
    'id': 'Terjemahan mesin, ditinjau satu kali oleh AI. Halaman bahasa Inggris ditulis lebih dulu dan menjadi versi resmi.',
    'de': 'Maschinelle Übersetzung, einmal von einer KI geprüft. Die englische Seite wurde zuerst geschrieben und ist die maßgebliche Fassung.',
}

# The same notice without the review claim, for a page whose present text has had no review: never reviewed, or some of it
# changed since (outside audit, phase 4; founder, Dec 30, 2026).
INTERIM_UNREVIEWED = {
    'es': 'Traducción automática. La página en inglés se escribió primero y es la versión oficial.',
    'pt-BR': 'Tradução automática. A página em inglês foi escrita primeiro e é a versão oficial.',
    'zh-Hans': '机器翻译。英文页面是原文，也是官方版本。',
    'ja': '機械翻訳です。英語のページが原文であり、公式版です。',
    'ko': '기계 번역입니다. 영어 페이지가 원문이자 공식 버전입니다.',
    'tr': 'Makine çevirisi. İngilizce sayfa önce yazıldı ve resmî sürümdür.',
    'vi': 'Bản dịch máy. Trang tiếng Anh được viết trước và là bản chính thức.',
    'hi': 'मशीन अनुवाद। अंग्रेज़ी पेज पहले लिखा गया था और वही आधिकारिक संस्करण है।',
    'id': 'Terjemahan mesin. Halaman bahasa Inggris ditulis lebih dulu dan menjadi versi resmi.',
    'de': 'Maschinelle Übersetzung. Die englische Seite wurde zuerst geschrieben und ist die maßgebliche Fassung.',
}

def text_reviewed(path, lang, st):
    """True when a review has read every string the page shows now. `delta` moves the review's hash to edited text at once, so
    'blocked' alone is not enough: no edited string may still be waiting."""
    return st == 'blocked' and not delta_pending(load(rfile(path, lang)))[0]

def interim_langs(path):
    """Languages whose page may be published before its review passes: translations/interim.json (founder exception,
    Dec 23, 2026, landing pages only). Such a page must pass every mechanical check; once its review passes it is an
    ordinary page. Its label says it is machine-translated and in review."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'translations', 'interim.json')
    pages = (load(f) or {}).get('pages') or {}
    return set(pages.get(path, [])) | set(pages.get('*', []))   # '*' = every page (founder, Dec 23, 2026: all pages live in their language)

def ever_live():
    """(lang, English path) of every translated page that has been live: translations/ever-live.json. Add a page here when it
    first goes live; a translation file deleted later must not turn its old URL into a 404."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'translations', 'ever-live.json')
    data = load(f) or {}
    return [(l, p) for p, ls in data.items() for l in ls if l in LANGS]

def landing_stub(base, lang, en_path='/'):
    """Placeholder for a translated page that is not live (dropped for review, or not translated yet): forwards to its English
    page (the homepage for a landing page). noindex, not in the sitemap. Any translated URL that was ever live must resolve."""
    L = LANGS[lang]; home = base + en_path
    return ('<!DOCTYPE html>\n<!--landing-stub-->\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>The Economic Node</title>\n'
            f'<meta name="robots" content="noindex,follow">\n<meta http-equiv="refresh" content="0; url={home}">\n<link rel="canonical" href="{home}">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n</head>\n<body>\n'
            f'<p><a href="{home}">The Economic Node: independent research into Bitcoin as an economic system.</a></p>\n'
            f'<p lang="{L["html_lang"]}">{L["name"]}: <a href="{home}">theeconomicnode.com</a></p>\n</body>\n</html>\n')

def build_translations(dist, base, log=print):
    """Called by build.py after the English pages are written. Publishes every translation whose state is 'ready':
    studies and methods notes first, then the site pages (whose lists show the translations now live), then each
    language's landing page (if its text is ready and the language has a live page). Last, links between live
    translations in one language are pointed at each other. Returns {translated url: date} for the sitemap."""
    urls, live, written = {}, {lang: {} for lang in LANGS}, {lang: [] for lang in LANGS}
    map_data, map_words = None, {}   # the map's English data, and {lang: {English: translation}} where it is live
    paths = [p for p in pages_with_translations() if p != HOME]
    for path in [p for p in paths if p not in SITE_PAGES] + [p for p in paths if p in SITE_PAGES]:
        f = dist_file(dist, path)
        if not os.path.isfile(f):
            log(f'Translation skipped: {path} is not a published English page'); continue
        full = open(f, encoding='utf-8').read(); doc = source_doc(dist, path)
        ready, interim, reviewed = [], [], set()
        for lang in LANGS:
            st, details = status(path, doc, lang)
            if text_reviewed(path, lang, st): reviewed.add(lang)
            if st == 'ready': ready.append(lang)
            elif st in ('unreviewed', 'blocked') and lang in interim_langs(path):   # interim: mechanical checks pass, review pending or findings open
                ready.append(lang); interim.append(lang)
                log(f'Translation published as INTERIM (machine-translated, review pending): {tr_path(path, lang)}')
            elif st == 'incomplete' and lang in interim_langs(path) and map_only_words_missing(path, doc, lang):
                ready.append(lang); interim.append(lang)
                log(f'Map published with new strings in English until they are translated: {tr_path(path, lang)}')
            elif st != 'missing': log(f'Translation not published: {tr_path(path, lang)} is {st}' + (f' ({len(details)} issues; run tools/translate/translate.py check)' if details else ''))
        if not ready: continue
        segs = extract(doc)
        # A map that has been reviewed stays in the language cluster while strings of newer studies wait for their review
        # (it changes with every study); its notice still says so.
        out_of = [l for l in interim if not (path == MAP and os.path.isfile(rfile(path, l)) and status(path, doc, l)[0] != 'blocked')]
        listed = [l for l in ready if l not in out_of]
        for lang in ready:
            trs, _ = match(segs, load(tfile(path, lang)))
            if path == MAP and '<!--map:script-->' in full:
                map_data = explorer().page_data(full)
                map_words[lang] = {html.unescape(s['en']): html.unescape(tr) for s, tr in zip(segs, trs) if tr is not None}
                trs = [s['en'] if tr is None else tr for s, tr in zip(segs, trs)]
            out = dist_file(dist, tr_path(path, lang))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            page = fill_keep(assemble(doc, path, lang, trs, segs, base, listed, lang in interim, lang in listed, lang in reviewed), full, lang, live[lang])
            if lang in map_words and path == MAP:
                page = explorer().fill(page, map_data, map_words[lang], live[lang], lambda p, l=lang: tr_path(p, l),
                                       {'stop': '。' if lang in ('zh-Hans', 'ja') else '. ', 'en': LANGS[lang]['in_en']})
            if 'id="cite"' not in page: page = page.replace('href="#cite"', f'href="{path}#cite" hreflang="en"')   # the Use-this-study bar is English-only: its Cite link goes to the English page
            open(out, 'w', encoding='utf-8').write(page)
            written[lang].append(out)
            urls[base + tr_path(path, lang)] = (load(rfile(path, lang)) or {}).get('date')
            head = {s['kind']: tr for s, tr in zip(segs, trs) if s['kind'] in ('title', 'description')}
            live[lang][path] = (head.get('title', path), head.get('description', ''))
        open(f, 'w', encoding='utf-8').write(mark_english(full, path, base, listed))
    doc = home_doc(dist)
    ready, interim, reviewed = [], [], set()
    if doc is not None:
        for lang in LANGS:
            st, details = status(HOME, doc, lang)
            if text_reviewed(HOME, lang, st): reviewed.add(lang)
            if st == 'ready' and live[lang]: ready.append(lang)
            elif st in ('unreviewed', 'blocked') and lang in interim_langs(HOME) and live[lang]:   # blocked = a review came back with findings still open
                ready.append(lang); interim.append(lang)
                log(f'Landing page published as INTERIM (machine-translated, review pending): {tr_path(HOME, lang)}')
            elif st == 'ready': log(f'Landing page not published: {tr_path(HOME, lang)} has no live translated page yet')
            elif st != 'missing': log(f'Landing page not published: {tr_path(HOME, lang)} is {st}' + (f' ({len(details)} issues; run tools/translate/translate.py check)' if details else ''))
        segs = extract(doc)
        for lang in ready:
            trs, _ = match(segs, load(tfile(HOME, lang)))
            out = dist_file(dist, tr_path(HOME, lang))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w', encoding='utf-8').write(fill_home(assemble(doc, HOME, lang, trs, segs, base, [l for l in ready if l not in interim], lang in interim, reviewed=lang in reviewed), lang, live[lang]))
            written[lang].append(out)
            urls[base + tr_path(HOME, lang)] = max((urls.get(base + tr_path(p, lang)) or '' for p in live[lang]), default='') or None
        if [l for l in ready if l not in interim]:
            f = os.path.join(dist, 'index.html')
            english = open(f, encoding='utf-8').read()   # read before opening for writing, which empties the file
            open(f, 'w', encoding='utf-8').write(mark_english(english, '/', base, [l for l in ready if l not in interim]))
    # every translated URL that exists or ever was live must resolve: one that is not published (not reviewed, or its
    # review went stale after an English edit) forwards to the English page instead of returning a 404
    ever = {(l, p) for l, p in ever_live()} | {(l, p) for p in pages_with_translations() for l in LANGS if os.path.exists(tfile(p, l))}
    for lang, path in sorted(ever):
        out = dist_file(dist, tr_path(path, lang))
        en_path = '/' if path == HOME else path
        if os.path.exists(out) or not os.path.isfile(dist_file(dist, en_path)): continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(landing_stub(base, lang, en_path))
        log(f'Forwarding to English: {tr_path(path, lang)} is not live in its language')
    for lang in LANGS:
        targets = set(live[lang]) | ({'/'} if lang in ready else set())
        for out in written[lang]:
            page = open(out, encoding='utf-8').read()
            if map_words.get(lang) and out == dist_file(dist, tr_path(HOME, lang)): page = explorer().localize_home(page, map_data, map_words[lang])
            page = explorer().localize(page, map_data, map_words.get(lang))
            open(out, 'w', encoding='utf-8').write(localize_links(page, lang, targets))
    return urls
