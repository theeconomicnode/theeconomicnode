#!/usr/bin/env python3
"""
build.py: builds The Economic Node website into dist/ (plain HTML, no dependencies, no JavaScript needed to read).

  python3 build.py            build dist/
  python3 build.py --check    build, then verify internal links and required files

Inputs: site.json (settings), content/*.html (page bodies with a JSON header comment), studies.json (public register),
studies/<slug>/ (a study's page and files, copied only when the study is published), static/ (CSS, preview images).
A page header may set image, image_alt, image_width, image_height and og_type to override the site's preview card.
"""
import collections, datetime as dt, glob, hashlib, html, json, os, re, shutil, sys, urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, 'dist')
S = json.load(open(os.path.join(ROOT, 'site.json')))
REG = json.load(open(os.path.join(ROOT, 'studies.json')))
NAV = [('Start here', '/reading-paths/', 'start'), ('Research', '/research/', 'research'), ('Methods', '/methods/', 'methods'), ('About', '/about/', 'about'),
       ('Subscribe', '/subscribe/', 'subscribe')]  # Subscribe in the header: site UI/UX audit, founder decision Dec 13, 2026. Start here replaces Contact (Contact stays in the footer and on About), as Zen Habits and Financial Samurai put a start page first.
# Footer columns: (heading, [(label, href)]). Social accounts and the podcast are appended to Follow from site.json.
FOOTER = [('Research', [('Studies', '/research/'), ('Charts', '/charts/'), ('Research program', '/releases/'), ('Data', '/data/'), ('Methods', '/methods/'), ('Challenge', '/challenge/')]),
          ('About', [('About', '/about/'), ('Independence', '/independence/'), ('Contact', '/contact/'), ('Media kit', '/media-kit/')]),
          ('Follow', [('Subscribe', '/subscribe/'), ('RSS', '/feed.xml')])]
# Shorter footer (founder, Dec 16, 2026): license, privacy, terms and file verification sit on the bottom legal line.
FOOTER_LEGAL = [('License', '/licence/'), ('Privacy', '/privacy/'), ('Terms', '/terms/')]
# Cache-busting: browsers keep /style.css for up to 10 minutes (GitHub Pages), so a new page could be shown with the
# old stylesheet. The query changes whenever the stylesheet does.
CSS_V = hashlib.sha256(open(os.path.join(ROOT, 'static', 'style.css'), 'rb').read()).hexdigest()[:10]
FONTS = ('/fonts/source-serif-4-latin-wght-normal.woff2', '/fonts/inter-latin-wght-normal.woff2')

# The publication labels (research notes were merged into studies, founder decision December 12, 2026). Every page, feed entry, card and post uses these names and badges, so a methods
# explanation is never mistaken for an empirical finding. The research register lists both.
CATS = {
    'study': ('Study', 'Original empirical findings, tested against a protocol fixed before the run.'),
    'methods-note': ('Methods note', 'How the research is done: tools, procedures and their limits. It holds no findings.'),
    # Guides to reusing our research (founder, Dec 18, 2026): a third label. In page headers they stay "kind": "methods-note"
    # with "series": "use" (addresses, markup and checks unchanged); note_kind() turns that into 'guide' for every label.
    'guide': ('Guide', 'How to use what we publish: cite, reuse, embed, reproduce. It holds no findings.'),
}

def note_kind(meta):
    return 'guide' if meta.get('series') == 'use' else 'methods-note'

def badge(kind):
    return f'<span class="badge b-{kind}">{CATS[kind][0]}</span>'

# Podcast episodes and long videos: one narration per published page (tools/media/make_media.py). On the deploy, only
# episodes whose release `make_media.py publish` verified (media/live.json); in local builds, every committed episode.
sys.path.insert(0, os.path.join(ROOT, 'tools', 'media'))
import make_media as MEDIA  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import corpus as CORPUS  # noqa: E402
import repec as REPEC  # noqa: E402
import reuse as REUSE  # noqa: E402
import ai_context as AICTX  # noqa: E402
import sign as SIGN  # noqa: E402
import chartbook as CHARTBOOK  # noqa: E402
import shortlink as SHORT  # noqa: E402
import research_index as RINDEX  # noqa: E402
import reading_paths as RPATHS
import explorer as EXPLORER  # noqa: E402
import questions as QUESTIONS  # noqa: E402
import usdates as USD  # noqa: E402
import glossary as GLOSSARY  # noqa: E402
import corrections_plain as CORR_PLAIN  # noqa: E402
import claim_box as CLAIM_BOX  # noqa: E402
EPISODES = []  # filled by build()

NOTES = []  # methods notes (content pages with "kind": "methods-note"), newest first; filled by build()

def long_date(iso):
    d = dt.date.fromisoformat(iso); return f'{d:%B} {d.day}, {d.year}'

def subs(text):
    if S['contact_email'] and S['repo_url']:
        how = (f'Open an issue on our <a href="{S["repo_url"]}/issues/new/choose">GitHub repository</a> using the "Challenge" template, '
               f'or email <a href="mailto:{S["contact_email"]}">{S["contact_email"]}</a>.')
    elif S['repo_url']:
        how = f'Open an issue on our <a href="{S["repo_url"]}/issues/new/choose">GitHub repository</a> using the "Challenge" template.'
    else:
        how = 'Submission details will be posted here when the first study is published.'
    gc = S.get('goatcounter')
    stats = (f' We count visits with <a href="https://www.goatcounter.com/">GoatCounter</a>, which uses no cookies and stores '
             f'no personal data, to learn which pages and links bring readers.') if gc else ''
    email = S['contact_email']
    contact = (f'<p class="email"><a href="mailto:{email}">{email}</a></p>' if email
               else '<div class="note">Our contact address will be listed here shortly.</div>')
    return (text.replace('{{analytics_note}}', stats)
                .replace('{{contact_email}}', contact)
                .replace('{{methods_notes}}', notes_list())
                .replace('{{latest_publication}}', latest_publication())
                .replace('{{home_signup}}', home_signup())
                .replace('{{studies_published}}', studies_published())
                .replace('{{about_changes}}', about_changes())
                .replace('{{trust_summary}}', trust_summary())
                .replace('{{not_yet_in_place}}', not_yet_in_place())
                .replace('{{territories}}', territories_html() + home_map_card())
                .replace('{{subscribe_form}}', subscribe_form())
                .replace('{{promise}}', html.escape(S.get('promise', '')))
                .replace('{{follow_list}}', follow_list())
                .replace('{{podcast_follow}}', podcast_follow())
                .replace('{{licence_text}}', html.escape(S['licence_text']))
                .replace('{{challenge_how}}', how))

SECTIONS = {'research': ('Research', '/research/'), 'methods': ('Methods', '/methods/'), 'about': ('About', '/about/'),
            'contact': ('Contact', '/contact/')}
PAGE_TYPES = {'/about/': 'AboutPage', '/contact/': 'ContactPage', '/research/': 'CollectionPage', '/research/explore/': 'CollectionPage', '/podcast/': 'CollectionPage'}
LICENCE_URL = 'https://creativecommons.org/licenses/by/4.0/'

def social_urls():
    soc = S.get('social') or {}
    urls = [u.format(soc[k]) for k, _, u in SOCIAL if soc.get(k)]
    return urls + ([S['repo_url']] if S.get('repo_url') else [])

def official_profiles():
    """Every official profile for the Organization JSON-LD sameAs: social accounts, the GitHub repository, then the
    other profiles in site.json "profiles" and the podcast directory listings (founder approval, December 16, 2026)."""
    prof = [u for k, u in (S.get('profiles') or {}).items() if not k.startswith('_') and u]
    pod = [(S.get('podcast') or {}).get(k) for k in ('apple_url', 'spotify_url')]
    out = []
    for u in social_urls() + prof + [u for u in pod if u]:
        if u not in out: out.append(u)
    return out

def org_ld():
    b = S['base_url']
    # Name disambiguation (founder approval, December 16, 2026): "economic node" is also a Bitcoin term, so the
    # organization carries its short name, the identity line and an explicit "not the Bitcoin term" description.
    org = {'@type': 'Organization', '@id': b + '/#org', 'name': S['name'], 'url': b + '/',
           'description': f'{S.get("identity") or S["name"]}: empirical studies of Bitcoin as an economic system.',
           'logo': {'@type': 'ImageObject', 'url': b + '/brand/avatar.png', 'width': 1000, 'height': 1000},
           'sameAs': official_profiles(),
           'knowsAbout': ['Bitcoin economics', 'Monetary economics', 'Blockchain data analysis', 'Transaction fees', 'Empirical economics']}
    if S.get('short_name'):
        org['alternateName'] = [S['short_name'], f'{S["name"]} ({S["short_name"]})']
    if S.get('disambiguation'):
        org['disambiguatingDescription'] = S['disambiguation']
    if S.get('promise'):
        org['slogan'] = S['promise']
    if S.get('contact_email'):
        org['contactPoint'] = {'@type': 'ContactPoint', 'contactType': 'research inquiries', 'email': S['contact_email']}
    return org

def page_ld(meta, url, title):
    """JSON-LD per page type: the organization and website on every page, then the page itself (AboutPage, ContactPage,
    CollectionPage for the register, TechArticle for a methods note, else WebPage) and its breadcrumb trail."""
    b = S['base_url']
    site = {'@type': 'WebSite', '@id': b + '/#website', 'name': S['name'], 'url': b + '/', 'inLanguage': 'en-GB',
            'description': f'{S.get("identity") or S["name"]}: empirical studies of Bitcoin as an economic system.', 'publisher': {'@id': b + '/#org'}}
    if S.get('short_name'): site['alternateName'] = S['short_name']
    graph = [org_ld(), site]
    pg = {'@type': PAGE_TYPES.get(meta['path'], 'WebPage'), '@id': url + '#page', 'url': url, 'name': title,
          'description': meta['description'], 'inLanguage': 'en-GB', 'isPartOf': {'@id': b + '/#website'},
          'publisher': {'@id': b + '/#org'}}
    crumbs = [('Home', b + '/')]
    sec = SECTIONS.get(meta.get('nav'))
    if sec and b + sec[1] != url:
        crumbs.append((sec[0], b + sec[1]))
    if meta['path'] != '/':
        crumbs.append((meta['title'], url))
        graph.append({'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]})
        pg['breadcrumb'] = {'@id': url + '#breadcrumb'}
    if meta['path'] == '/research/':
        items = [(f'{b}/research/{s["slug"]}/', s['title']) for s in REG['studies'] if s.get('published')]
        items += [(b + m['path'], m['title']) for m in NOTES]
        pg['mainEntity'] = {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'url': u, 'name': n} for i, (u, n) in enumerate(items)]}
    if meta.get('kind') == 'methods-note':
        graph.append({'@type': 'TechArticle', '@id': url + '#article', 'headline': meta['title'], 'description': meta['description'],
                      'url': url, 'mainEntityOfPage': {'@id': url + '#page'}, 'datePublished': meta['date'],
                      'dateModified': meta.get('updated', meta['date']), 'inLanguage': 'en-GB', 'genre': 'Methods note',
                      'articleSection': 'Methods notes', 'isAccessibleForFree': True, 'license': LICENCE_URL,
                      'image': b + meta.get('image', S['og_image']), 'author': {'@id': b + '/#org'}, 'publisher': {'@id': b + '/#org'},
                      'isPartOf': {'@id': url + '#page'}})
    graph.insert(2, pg)
    graph += meta.get('ld_list') or []    # e.g. /data/'s list of datasets
    if meta.get('ld_question'):           # an answer page: the question and the finding shown on the page (tools/questions.py)
        q = dict(meta['ld_question'], **{'@id': url + '#question'})
        graph.append(q); pg['@type'] = 'FAQPage'; pg['mainEntity'] = [{'@id': q['@id']}]
    for n in meta.get('ld_extra') or []:  # e.g. a chart page's ImageObject (chart_pages)
        graph.append(n); pg['primaryImageOfPage'] = {'@id': n['@id']}
    return {'@context': 'https://schema.org', '@graph': graph}

def page(meta, body):
    url = S['base_url'] + meta['path'].replace('index.html', '')
    nav = ''.join(f'<a href="{h}"{" class=\"nav-sub\"" if k == "subscribe" else ""}{" aria-current=\"page\"" if meta.get("nav") == k else ""}>{t}</a>' for t, h, k in NAV)
    # Titles: a page's "seo_title" when it has one (written for what searchers look for: SEARCH-METADATA.md), else
    # "Page | The Economic Node", unless that runs past about 60 characters, then the page title alone.
    full = f'{meta["title"]} | {S["name"]}'
    title = meta.get('seo_title') or (meta['title'] if meta['path'] == '/' or len(full) > 62 else full)
    ld = page_ld(meta, url, meta['title'])
    tr_title = (f'\n<meta name="ten:translate-title" content="{html.escape(meta["title"])}">' if meta.get('seo_title') else '')
    # max-image-preview:large lets Google Discover and News show the large preview image, which they require.
    robots = ('<meta name="robots" content="noindex">' if meta.get('noindex')
              else '<meta name="robots" content="max-image-preview:large">')
    img = S['base_url'] + meta.get('image', S['og_image'])
    img_alt = html.escape(meta.get('image_alt', S['og_image_alt']))
    x = (S.get('social') or {}).get('x')
    article = (f'\n<meta property="article:published_time" content="{meta["date"]}">'
               f'\n<meta property="article:modified_time" content="{meta.get("updated", meta["date"])}">'
               f'\n<meta property="article:section" content="Methods notes">') if meta.get('kind') == 'methods-note' else ''
    podcast_alt = (f'\n<link rel="alternate" type="application/rss+xml" title="{S["name"]}: podcast" href="/podcast/feed.xml">'
                   if EPISODES and meta['path'] in ('/podcast/', '/subscribe/') else '')
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>{tr_title}
<meta name="description" content="{html.escape(meta['description'])}">
<link rel="canonical" href="{url}">{robots}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:title" content="{html.escape(meta['title'])}">
<meta property="og:description" content="{html.escape(meta['description'])}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="{S['name']}">
<meta property="og:locale" content="en_GB">
<meta property="og:type" content="{meta.get('og_type', 'website')}">{article}
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="{meta.get('image_width', 1200)}">
<meta property="og:image:height" content="{meta.get('image_height', 630)}">
<meta property="og:image:alt" content="{img_alt}">
<meta name="twitter:card" content="summary_large_image">{f'{chr(10)}<meta name="twitter:site" content="@{x}">' if x else ''}
<meta name="twitter:title" content="{html.escape(meta['title'])}">
<meta name="twitter:description" content="{html.escape(meta['description'])}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{img_alt}">
{''.join(f'<link rel="preload" href="{f}" as="font" type="font/woff2" crossorigin>' for f in FONTS)}
<link rel="stylesheet" href="/style.css?v={CSS_V}">
<link rel="alternate" type="application/atom+xml" title="{S['name']}: new research" href="/feed.xml">
<link rel="alternate" type="application/feed+json" title="{S['name']}: new research (JSON Feed)" href="/feed.json">{podcast_alt}{analytics()}
<script type="application/ld+json">{json.dumps(ld, separators=(',', ':'), ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="in"><a class="brand" href="/">The Economic <span>Node</span></a><nav aria-label="Main">{nav}</nav></div></header>
<main id="main"{' class="wide"' if meta.get('wide') else ''}>
{body}
</main>
{footer()}{support_snippet(meta['path'] != '/support/')}
</body>
</html>
'''

def footer():
    """Quiet footer: identity, three link groups, then a not-advice line and the license on a restrained bottom line."""
    soc = S.get('social') or {}
    social = [f'<a rel="me" href="{html.escape(u.format(soc[k]))}">{t}</a>' for k, t, u in SOCIAL if soc.get(k)]
    cols = []
    for head, links in FOOTER:
        items = ''.join(f'<li><a href="{h}">{t}</a></li>' for t, h in links)
        if head == 'Research':
            # Glossary was reachable from one or two pages only (UX audit, founder decision Dec 19,
            # 2026). English-only so the footer of translated pages, and their reviews, stay as they are.
            items = items.replace('<li><a href="/releases/">', '<!--en-only--><li><a href="/glossary/">Glossary</a></li>'
                                  '<!--/en-only--><li><a href="/releases/">', 1)
        if head == 'About':
            # Research track record (founder, Dec 27, 2026): quiet footer link beside Independence, English-only like Work With Us.
            items = items.replace('<li><a href="/contact/">', '<!--en-only--><li><a href="/track-record/">Research track record</a></li><!--/en-only--><li><a href="/contact/">', 1)
            # Work With Us (founder, Dec 22, 2026; label renamed Dec 23, the address moved to /work-with-us/ on Dec 26): footer link only, English-only so the footers of
            # translated pages, and their reviews, stay as they are.
            items = items.replace('<li><a href="/media-kit/">', '<!--en-only--><li><a href="/work-with-us/">Work With Us</a></li><!--/en-only--><li><a href="/media-kit/">', 1)
        if head == 'Follow' and EPISODES:
            items = items.replace('<li><a href="/feed.xml">', '<li><a href="/podcast/">Podcast</a></li><li><a href="/feed.xml">')
        if head == 'Follow' and social:
            items += ''.join(f'<li class="social">{a}</li>' for a in social)
        cols.append(f'<div><p class="fh">{head}</p><ul>{items}</ul></div>')
    return f'''<footer><div class="in">
<div class="fid"><a class="brand" href="/">The Economic <span>Node</span></a><p>{S['tagline']}.</p>{support_button()}</div>
<nav class="fcols" aria-label="Site">{"".join(cols)}</nav>
<div class="flegal"><p>Research, not financial advice.</p>
<p>© {dt.date.today().year} {S['name']}</p>
<p class="flinks">{" · ".join(f'<a href="{h}">{t}</a>' for t, h in FOOTER_LEGAL)}</p></div>
</div></footer>'''

SOCIAL = [('bluesky', 'Bluesky', 'https://bsky.app/profile/{}'), ('mastodon', 'Mastodon', '{}'),
          ('nostr_npub', 'Nostr', 'https://njump.me/{}'), ('x', 'X', 'https://x.com/{}'),
          ('youtube', 'YouTube', 'https://www.youtube.com/@{}')]

SUB_SOURCE_JS = ("<script>(function(){var f=document.currentScript.previousElementSibling,s=new URLSearchParams(location.search),"
                 "r=s.get('ref')||s.get('utm_source')||'';if(!r&&document.referrer){try{var h=new URL(document.referrer).hostname;"
                 "if(h!==location.hostname)r=h.replace(/^www\\./,'')}catch(e){}}if(r&&f)f.querySelector('[name=utm_source]').value=r.slice(0,60)})()</script>")

EMAIL_PROMISE_DEFAULT = "One short email every Monday with that week's new Bitcoin research."
SIGNUP_LEAD = ('Each new study by email: one question, a one-sentence answer and one chart. Free, and never a price prediction. '
               'Or follow by <a href="/feed.xml">RSS</a> and <a href="/subscribe/">our other channels</a>.')

def email_promise():
    """What a subscriber is promised, in one sentence: site.json newsletter.email_promise (founder approval Dec 20, 2026).
    Every sign-up form, the weekly email's footer (tools/distribute/digest.py) and the welcome email say the same."""
    return (S.get('newsletter') or {}).get('email_promise') or EMAIL_PROMISE_DEFAULT

def subscribe_form(page='/subscribe/', fid='sub-email'):
    """Email signup. Buttondown (free up to 100 subscribers, sends from our domain); plain HTML form. Measurement
    (founder decision, December 10, 2026: judge channels by the readers and subscribers they bring): hidden UTM fields
    tell Buttondown which page the signup came from (utm_campaign) and, when the visitor arrived from outside, the
    channel that sent them (utm_source: our posts' ?ref= tag, else the referring site's host name). No cookies or
    storage; the form works without the script."""
    user = (S.get('newsletter') or {}).get('buttondown_username')
    if not user:
        return ('<div class="note">Email updates open soon. Until then, follow new research with the '
                '<a href="/feed.xml">RSS feed</a>.</div>')
    # Signup stays entirely on our page (founder, Dec 13, 2026: no Buttondown page or window at all): with script on, the
    # form posts into a hidden frame and the page says what happens next; without script it falls back to a normal post.
    # The status line is English-only so adding it does not restart translations.
    frame = f'sub-frame-{html.escape(fid)}'
    return (f'<form class="subscribe" action="https://buttondown.com/api/emails/embed-subscribe/{html.escape(user)}" method="post" '
            f'onsubmit="this.target=\'{frame}\';var f=this,m=f.parentNode.querySelector(\'.sub-done\');'
            'if(m){m.hidden=false}setTimeout(function(){f.reset()},0)">'
            f'<label for="{fid}">Email address</label> '
            f'<input type="email" name="email" id="{fid}" required autocomplete="email"> '
            '<input type="hidden" name="utm_medium" value="site">'
            f'<input type="hidden" name="utm_campaign" value="{html.escape(page)}">'
            '<input type="hidden" name="utm_source" value="">'
            '<button type="submit">Subscribe</button></form>' + SUB_SOURCE_JS +
            f'<iframe name="{frame}" hidden tabindex="-1" aria-hidden="true"></iframe>'
            '<!--en-only--><p class="sub-done" role="status" hidden><b>Almost done:</b> check your inbox for an email '
            'from us and click the link in it to finish signing up.</p><!--/en-only-->' +
            f'<p class="muted">{html.escape(email_promise())} Unsubscribe in one click. We never sell addresses.</p>')

def follow_box(slug):
    """'Get the next finding': the last part of a study page's article layer, after Related research and Where to go
    next (conversion path, founder decision, December 10, 2026: finding -> study -> related research -> subscribe)."""
    if not (S.get('newsletter') or {}).get('buttondown_username'):
        return ''
    return (f'<aside class="follow-box" aria-label="Get the next finding"><h2>Get the next finding</h2>'
            f'<p>{SIGNUP_LEAD}</p>'
            + subscribe_form(f'/research/{slug}/', 'sub-email-study') + '</aside>')

def change_counts():
    """(changes listed, studies with a change log, changes that affected a conclusion) across published studies, counted
    as the Corrections page counts them: a study's first release is not a change."""
    n_all = n_studies = n_aff = 0
    for s in (x for x in REG['studies'] if x.get('published')):
        log = study_json(s['slug']).get('changelog') or []
        if not log: continue
        fr = first_release(log)
        changes = [c for k, c in enumerate(log) if k != fr]
        n_all += len(changes); n_studies += 1
        n_aff += sum(1 for c in changes if c.get('affects_conclusion'))
    return n_all, n_studies, n_aff

def about_changes():
    """About page: opens a folded section when a link points at it (/about/#check). (The old "N changes so far" count line was
    removed on the founder's instruction, Dec 21, 2026: overdisclosure.)"""
    return ('<script>(function(){function o(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var d=document.getElementById(h);'
            'if(d&&d.tagName==="DETAILS"){d.open=true;d.scrollIntoView();}}addEventListener("hashchange",o);o();})();</script>')

def studies_published():
    """About, "Where things stand": the number of published studies, from the register, so the page cannot go stale
    (site UI/UX audit, Dec 13, 2026)."""
    n = sum(1 for x in REG['studies'] if x.get('published') and kind_of(x) == 'study')
    words = {1: 'One study has', 2: 'Two studies have', 3: 'Three studies have', 4: 'Four studies have', 5: 'Five studies have',
             6: 'Six studies have', 7: 'Seven studies have', 8: 'Eight studies have', 9: 'Nine studies have', 10: 'Ten studies have'}
    return words.get(n, f'{n} studies have')

NUMWORDS = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight', 9: 'nine', 10: 'ten'}

def _n(k): return NUMWORDS.get(k, str(k))

def published_studies():
    return sorted((x for x in REG['studies'] if x.get('published') and kind_of(x) == 'study'), key=lambda x: x.get('date') or '')

def freeze_rows():
    import csv
    f = os.path.join(ROOT, 'protocol-ledger', 'freezes.csv')
    return {r['sha256']: r for r in csv.DictReader(open(f, encoding='utf-8'))} if os.path.isfile(f) else {}

def study_trust(x):
    """One study's trust record, read from the files that hold it (generated trust statements, founder decision Dec 13,
    2026): its protocol's row in protocol-ledger/freezes.csv (stamp_vs_run, block), the plan and data of its main test in
    scoreboard.json (the public track record; held_out in studies.json until the study has an entry there), and the
    reviews listed in its study.json. Nothing here is typed by hand, so the public statements cannot drift from the record."""
    sj = study_json(x['slug']); p = sj.get('protocol') or {}; rows = freeze_rows(); board = track_record(x['slug'], rows)
    shas = [p.get('sha256'), (p.get('amendment') or {}).get('sha256'), p.get('manifest_sha256')]
    # An amendment frozen for the same run counts too (a manifest with its own proof in the protocol folder), so one
    # stamped late is never left out of the statement. A separate later run (a sensitivity check) does not count.
    main = next((rows[h] for h in shas if h and h in rows), None)
    pdir = os.path.join(ROOT, 'studies', x['slug'], 'protocol')
    for f in sorted(os.listdir(pdir)) if main and os.path.isdir(pdir) else []:
        if f.endswith('.ots') and os.path.isfile(os.path.join(pdir, f[:-4])):
            h = hashlib.sha256(open(os.path.join(pdir, f[:-4]), 'rb').read()).hexdigest()
            if h in rows and rows[h]['first_run_utc'] and rows[h]['first_run_utc'] == main['first_run_utc']: shas.append(h)
    hits = [rows[h] for h in dict.fromkeys(shas) if h and h in rows]
    def worst(kinds): return next((k for k in ('after', 'during', 'unknown', 'before') if k in kinds), 'unrecorded')
    own = {r['stamp_vs_run'] for r in hits}; status = worst(own | ({board['stamp']} if own and board.get('stamp') else set()))
    revs = sj.get('reviews') or []
    fams = sorted({('Claude' if 'claude' in (r.get('model') or '').lower() else 'GPT' if 'gpt' in (r.get('model') or '').lower()
                    else (r.get('model') or 'unknown')) for r in revs if not r.get('human')})
    return {'title': x['title'], 'slug': x['slug'], 'stamp': status, 'plan_stamp': worst(own), 'pending': any(not r.get('bitcoin_block') for r in hits),
            'held_out': board.get('new_data', x.get('held_out')), 'ai_reviews': sum(1 for r in revs if not r.get('human')),
            'human_reviews': sum(1 for r in revs if r.get('human')), 'families': fams, 'doi': x.get('doi')}

def track_record(slug, rows):
    """A study's main test as the public track record has it (scoreboard.json studies): was its plan stamped before the run,
    and were its data kept out of our exploring (fresh or holdout)? A second or later test of the study is not counted here."""
    s = (json.load(open(os.path.join(ROOT, 'scoreboard.json'), encoding='utf-8')).get('studies') or {}).get(slug)
    if not s: return {}
    row = next((r for h, r in rows.items() if s.get('freeze') and h.startswith(s['freeze'])), {})
    return {'stamp': row.get('stamp_vs_run'), 'new_data': s.get('data') in ('fresh', 'holdout')}

def trust_summary():
    """Homepage, "How we work": how many studies were timestamped on Bitcoin before their run, and whether any test used
    held-out data, counted from the records."""
    t = [study_trust(x) for x in published_studies()]
    if not t: return ''
    n, k = len(t), sum(1 for r in t if r['stamp'] == 'before')
    # each study is counted once, by its main test; later tests of the same study are on the track record
    if k == n: a = 'In every study, the rules of the main test, and every change to them, were also timestamped on Bitcoin before it ran'
    elif k == 0: a = 'In no study yet were the rules of the main test timestamped on Bitcoin before it ran'
    else: a = f'In {_n(k)} of our {_n(n)} studies, the rules of the main test, and every change to them, were timestamped on Bitcoin before it ran'
    h = [r for r in t if r['held_out']]
    if any(r['held_out'] is None for r in t): b = ''
    elif not h: b = '. So far every main test used data we had already explored'
    else: b = f'. In {_n(len(h))}, that test used data we had kept out of our exploring'
    return a + b + ' (<a href="/track-record/">our track record</a>).'

def not_yet_in_place():
    """About, "Where things stand": what is not yet in place, derived from the records where it can be (timestamps,
    held-out data, outside human review, DOIs), plus any items listed by hand in site.json not_yet_in_place."""
    t = [study_trust(x) for x in published_studies()]; n = len(t); items = []
    k = sum(1 for r in t if r['stamp'] == 'before')
    if t and k < n:
        items.append('a Bitcoin timestamp made before the main test of every published study, covering its plan and every change to it (' +
                     (f'we can show one for only {_n(k)} of our {_n(n)} studies' if k else 'none has one yet') +
                     '; from December 13, 2026 a run cannot start without one)')
    if t and not any(r['held_out'] for r in t) and all(r['held_out'] is not None for r in t):
        items.append('a test on held-out data')
    items += S.get('not_yet_in_place') or []
    if t and not any(r['human_reviews'] for r in t): items.append('review of any study by an outside human expert')
    if t and any(not r['doi'] for r in t): items.append('DOIs' if not any(r['doi'] for r in t) else 'DOIs for every study')
    if not items: return ''
    return 'Not yet in place: ' + (', '.join(items[:-1]) + ' and ' + items[-1] if len(items) > 1 else items[0]) + '.'

def home_signup(page='/', fid='sub-email-home', cls=' home'):
    """The study pages' "Get the next finding" box, on the homepage beneath the featured research (site UI/UX audit,
    founder decision Dec 13, 2026: a visible route to subscribe; no pop-ups, sticky prompts or new email automation)."""
    if not (S.get('newsletter') or {}).get('buttondown_username'):
        return ''
    return (f'<aside class="follow-box{cls}" aria-label="Get the next finding"><h2>Get the next finding</h2>'
            f'<p>{SIGNUP_LEAD}</p>' + subscribe_form(page, fid) + '</aside>')

# The five research territories (Charter). Each homepage card links to the register showing that territory's studies,
# once at least one is published; until then it is a plain description, not a card that looks clickable but is not.
TERRITORIES = [('Monetary structure', 'What Bitcoin money is actually made of, and what it can do.'),
               ('Human economic behavior', 'What the ledger\'s coins, amounts and timing can show about saving, spending and pricing.'),
               ('Economic constraints', 'Costs, limits and trade-offs built into the system.'),
               ('Emergence and coordination', 'Order that arises without a central authority.'),
               ('Monetary evolution', 'Transitions, shocks, layers and regimes over time.')]

def territory_id(name):
    # The topic address keeps its first spelling (/research/?topic=human-economic-behaviour) so shared links still work
    # after the US-spelling switch (founder, Dec 16, 2026).
    return re.sub(r'[^a-z0-9]+', '-', name.lower().replace('behavior', 'behaviour')).strip('-')

def territory_name(name):
    """A study's territory as shown on the site, in US spelling (signed study.json files keep their recorded text)."""
    return (name or '').replace('behaviour', 'behavior')

def home_map_card():
    """The map card that closes "What we study" on the home page (EXPLORER.home_card)."""
    n = sum(1 for x in REG['studies'] if x.get('published'))
    return EXPLORER.home_card(ROOT, S, relations_graph(), n) if EXPLORER.live(n) else ''


def territories_html():
    """Homepage "What we study": one card per big reader question (site.json research_themes), the same topics the
    register, Start here, the charts page and open questions use (UX audit, founder decision Dec 19, 2026: one
    reader-facing topic vocabulary; the Charter's research territories stay as specialist metadata on each study).
    Each card names its themes from explorer-themes.json and links to the register showing that topic's studies."""
    e = html.escape
    out = []
    for q in topic_questions():
        studies = [s for s in REG['studies'] if s.get('published') and topic_of(s['slug']) == q]
        themes = [t for t in topic_themes(q) if any(theme_of(s['slug']) == t for s in studies)] or topic_themes(q)
        # reader simulation (December 20, 2026): a plain line where site.json has one, else the theme names
        sub = (S['research_themes'].get('blurb') or {}).get(q) or ' · '.join(themes)
        if studies:
            out.append(f'<a class="card linked" href="/research/?topic={topic_id(q)}#findings"><h3>{e(topic_label(q))}</h3><p>{e(sub)}</p>'
                       f'<p class="go">See the research <span aria-hidden="true">→</span></p></a>')
        else:
            out.append(f'<div class="card quiet"><h3>{e(topic_label(q))}</h3><p>{e(sub)}</p><p class="go muted">Research in preparation</p></div>')
    return '<div class="grid territories topics">' + ''.join(out) + '</div>'

# One reader-facing topic vocabulary (UX audit, founder decision Dec 19, 2026: "use the existing reader-facing themes
# consistently; keep specialist territories as metadata; don't create another taxonomy"). Big questions come from
# site.json research_themes (full wording in headings and cards, the short name on filter buttons) and each study's
# theme from explorer-themes.json. Topic addresses (?topic=money) are made from the short name.
def topic_questions():
    return list((S.get('research_themes') or {}).get('questions') or [])

def topic_short(q):
    return ((S.get('research_themes') or {}).get('short') or {}).get(q, q)

def topic_label(q):
    """A big question as readers see it in headings and cards (site.json research_themes.label, founder Dec 20, 2026:
    topic names read as questions). The recorded name stays the key in signed study.json files and in the registries."""
    return ((S.get('research_themes') or {}).get('label') or {}).get(q, q)

def topic_id(q):
    return re.sub(r'[^a-z0-9]+', '-', topic_short(q).lower()).strip('-')

def _explorer_registry():
    global _EXREG
    try: return _EXREG
    except NameError:
        _EXREG = EXPLORER.registry(ROOT)
        return _EXREG

def theme_of(slug):
    """A study's one public theme (explorer-themes.json), or ''."""
    return _explorer_registry()[1].get(slug, '')

def topic_themes(q):
    return [n for n, qq in _explorer_registry()[0].items() if qq == q]

def topic_of(slug):
    """A study's big question: its explorer theme's question, else study.json themes.question."""
    t = theme_of(slug)
    return _explorer_registry()[0].get(t) or (study_json(slug).get('themes') or {}).get('question') or ''

def suggest_box(slug, title):
    """Not shown on study pages since December 12, 2026 (founder: the page is busy enough); kept for reference.
    'Suggest a research question' (founder, December 11, 2026): a route from readers into research discovery, not
    a reader-support channel, so nothing promises an answer. Submissions (a GitHub issue form, or email) go into the
    idea intake (tools/discovery/collect.py source "reader") and pass the normal research gates. Only the question
    text is kept, never a name or address."""
    repo = S.get('repo_url'); mail = S.get('contact_email')
    if not repo and not mail: return ''
    from urllib.parse import quote
    routes = []
    if repo:
        routes.append(f'<a href="{repo}/issues/new?template=reader-question.yml&amp;study={quote(slug)}&amp;title={quote("Question: ")}">suggest it on GitHub</a>')
    if mail:
        routes.append(f'<a href="mailto:{html.escape(mail)}?subject={quote("Research question: " + title)}">by email</a>')
    return ('<aside class="suggest-box" aria-label="Suggest a research question"><h2>Suggest a research question</h2>'
            '<p>What should we study next? Readers\' questions go into the list our future studies are chosen from, and each one '
            'still has to pass our normal research checks. We keep only the question, never your name or address. '
            f'You can {" or ".join(routes)}.</p></aside>')

# ---- reader support -----------------------------------------------------------------------------------------------
# One persistent "Support the research" button (footer of every page, end of every study's article), never a popup on
# page load (founder design, December 11, 2026). It opens a small dialog with three separate payment rails, each with
# its own hosted checkout: card (Stripe Payment Links, monthly emphasized, one-time kept), bitcoin on-chain (hosted
# BTCPay checkout, a fresh address per payment) and Lightning. An option appears only once its URL is set in
# site.json "support"; with none set there is no button, dialog or /support/ page, so nothing broken ever shows.
# Without JavaScript the button is a plain link to /support/, which shows the same options.

SUPPORT_AMOUNTS = (('5', '$5'), ('10', '$10'), ('25', '$25'), ('custom', 'Other amount'))
BTC_ADDRESS = re.compile(r'^(bc1[02-9ac-hj-np-z]{11,71}|[13][1-9A-HJ-NP-Za-km-z]{25,34})$')
LN_ADDRESS = re.compile(r'^[a-z0-9._-]+@[a-z0-9-]+(\.[a-z0-9-]+)+$', re.I)

def support_cfg():
    c = S.get('support') or {}
    url = lambda u: u if isinstance(u, str) and u.startswith('https://') else None
    amounts = lambda k: [(lab, url((c.get(k) or {}).get(a))) for a, lab in SUPPORT_AMOUNTS if url((c.get(k) or {}).get(a))]
    addr, btc = c.get('lightning_address'), c.get('bitcoin_address')
    return {'btc_addr': btc if isinstance(btc, str) and BTC_ADDRESS.match(btc) else None,'monthly': amounts('card_monthly'), 'once': amounts('card_once'), 'onchain': url(c.get('bitcoin_onchain_url')),
            'ln_url': url(c.get('lightning_url')), 'ln_addr': addr if isinstance(addr, str) and LN_ADDRESS.match(addr) else None}

def support_on():
    return any(support_cfg().values())

SUPPORT_INTRO = ('Help fund independent research into Bitcoin as an economic system. Contributions support the publication '
                 'and do not influence its findings.')
SUPPORT_FOOT = 'Contributions support independent research. No membership or special access is provided.'

def support_options(h='h3'):
    """The three rails, each a clearly separate block. Card amounts link straight to Stripe-hosted checkout pages."""
    c, e, out = support_cfg(), html.escape, []
    links = lambda items, cls, suffix: ''.join(
        f'<a class="samt {cls}" href="{e(u)}" rel="noopener" data-rail="card">{e(lab)}{suffix if lab.startswith("$") else ""}</a>' for lab, u in items)
    if c['monthly'] or c['once']:
        rows = ''
        if c['monthly']: rows += f'<p class="slabel">Monthly</p><div class="samts">{links(c["monthly"], "sprimary", " a month")}</div>'
        if c['once']: rows += f'<p class="slabel">One-time</p><div class="samts">{links(c["once"], "", "")}</div>'
        what = ('Choose a recurring monthly contribution or make a one-time payment.' if c['monthly'] and c['once']
                else 'Choose a recurring monthly contribution.' if c['monthly'] else 'Make a one-time payment.')
        title = 'monthly or one-time' if c['monthly'] and c['once'] else 'monthly' if c['monthly'] else 'one-time'
        stop = ' A monthly contribution can be stopped at any time.' if c['monthly'] else ''
        out.append(f'<section class="sopt"><{h}>Card <span>— {title}</span></{h}><p>{what}</p>{rows}'
                   f'<p class="sfine">Secure checkout hosted by Stripe, which sends your receipt.{stop}</p></section>')
    if c['onchain']:
        out.append(f'<section class="sopt"><{h}>Bitcoin <span>— on-chain</span></{h}><p>Generate a payment address for your chosen amount.</p>'
                   f'<a class="samt sprimary" href="{e(c["onchain"])}" rel="noopener" data-rail="onchain">Pay with bitcoin</a>'
                   '<p class="sfine">Opens a hosted checkout with a fresh address, QR code and payment status. Unpaid checkouts expire.</p></section>')
    if c['btc_addr'] and not c['onchain']:
        # A reusable address (founder's choice, December 11, 2026): simpler than a hosted checkout, at the cost of
        # address privacy; no amount or payment status is shown.
        a = e(c['btc_addr'])
        out.append(f'<section class="sopt"><{h}>Bitcoin <span>— on-chain</span></{h}><p>Send any amount from a Bitcoin wallet.</p>'
                   f'<p class="slabel">Bitcoin address</p><p class="saddr"><code>{a}</code> '
                   f'<button type="button" class="scopy" data-copy="{a}">Copy</button> '
                   f'<a href="bitcoin:{a}" data-rail="onchain">Open in wallet</a></p></section>')
    if c['ln_url'] or c['ln_addr']:
        body = ''
        if c['ln_url']:
            body += f'<a class="samt sprimary" href="{e(c["ln_url"])}" rel="noopener" data-rail="lightning">Pay with Lightning</a>'
        if c['ln_addr']:
            body += (f'<p class="slabel">Lightning address</p><p class="saddr"><code>{e(c["ln_addr"])}</code> '
                     f'<button type="button" class="scopy" data-copy="{e(c["ln_addr"])}">Copy</button> '
                     f'<a href="lightning:{e(c["ln_addr"])}" data-rail="lightning">Open in wallet</a></p>')
        out.append(f'<section class="sopt"><{h}>Bitcoin <span>— Lightning</span></{h}><p>Pay instantly using a Lightning wallet.</p>{body}</section>')
    return ''.join(out)

def support_button(cls='', label='Support research'):
    # Footer label shortened to "Support research" (founder, Dec 23, 2026); the box after a study keeps the long label.
    return f'<a class="support-btn{(" " + cls) if cls else ""}" href="/support/" data-support>{label}</a>' if support_on() else ''

def support_box():
    """End of a study's article layer, after "Get the next finding"."""
    if not support_on(): return ''
    # English-only (tools/translate MARK): translated pages keep the footer button but drop this box.
    return ('<!--en-only--><aside class="support-box" aria-label="Support the research"><p>Our research is independent and free to read. '
            'If it is useful to you, you can help fund the next study.</p>' + support_button(label='Support the research') + '</aside><!--/en-only-->')

SUPPORT_CSS = ('.support-btn{display:inline-block;margin-top:12px;padding:7px 14px;border:1px solid var(--acc);border-radius:8px;color:var(--acc);'
               'font:500 14px/1.3 var(--sans);text-decoration:none;cursor:pointer;background:none}'
               'footer a.support-btn{color:var(--acc)}.support-btn:hover,footer a.support-btn:hover{background:var(--acc);color:var(--bg);text-decoration:none}'
               '.support-box{margin:28px 0 0;padding:16px 20px;border:1px solid var(--line);border-radius:6px;font-family:var(--sans);font-size:var(--t-small)}'
               '.support-box p{margin:0}.support-box .support-btn{margin-top:10px}'
               '.support-dlg{max-width:min(520px,calc(100vw - 32px));max-height:calc(100dvh - 32px);overflow:auto;padding:22px 24px 18px;'
               'border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:15px;line-height:1.5}'
               '.support-dlg::backdrop{background:rgba(0,0,0,.45)}.support-dlg h2{font:600 1.25rem/1.3 var(--serif);margin:0 32px 6px 0}'
               '.support-dlg>p{margin:0 0 6px;color:var(--ink2)}.sx{position:absolute;top:10px;right:10px;margin:0}'
               '.sx button{font:400 24px/1 var(--sans);width:36px;height:36px;border:0;border-radius:8px;background:none;color:var(--ink2);cursor:pointer}'
               '.sx button:hover{background:var(--soft);color:var(--ink)}'
               '.sopt{margin:14px 0 0;padding:14px 16px;border:1px solid var(--line);border-radius:10px;font-family:var(--sans)}'
               '.sopt h2,.sopt h3{font:600 1rem/1.3 var(--sans);margin:0 0 2px}.sopt h2 span,.sopt h3 span{font-weight:400;color:var(--ink2)}'
                              '.sopt p{margin:0 0 8px;font-size:14px;color:var(--ink2)}.sopt .slabel{margin:10px 0 6px;font:600 12px/1.3 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--ink3)}'
               '.samts{display:flex;flex-wrap:wrap;gap:8px}.samt{display:inline-block;padding:8px 14px;border:1px solid var(--line);border-radius:8px;'
               'color:var(--ink);font:500 14px/1.3 var(--sans);text-decoration:none}.samt:hover{border-color:var(--acc);color:var(--acc)}'
               '.samt.sprimary{background:var(--acc);border-color:var(--acc);color:var(--bg)}.samt.sprimary:hover{opacity:.88;color:var(--bg)}'
               '.sopt .sfine{margin:10px 0 0;font-size:12.5px;color:var(--ink3)}.saddr{display:flex;flex-wrap:wrap;align-items:center;gap:8px}'
               '.saddr code{font-size:13px;overflow-wrap:anywhere}.scopy{font:500 13px/1 var(--sans);padding:6px 10px;border:1px solid var(--line);border-radius:6px;'
               'background:var(--soft);color:var(--ink);cursor:pointer}.sfoot{margin:14px 0 0!important;font-size:13px;color:var(--ink3)!important}'
               '.support-page .sopt{max-width:560px}')

SUPPORT_JS = ("<script>(function(){var d=document.getElementById('support');"
              "function gc(p){try{window.goatcounter&&window.goatcounter.count&&window.goatcounter.count({path:p,title:p,event:true})}catch(e){}}"
              "document.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('[data-support],[data-copy],[data-rail]');if(!a)return;"
              "if(a.hasAttribute('data-support')&&d&&d.showModal){ev.preventDefault();d.showModal();gc('support-open')}"
              "else if(a.hasAttribute('data-copy')&&navigator.clipboard){navigator.clipboard.writeText(a.getAttribute('data-copy')).then(function(){a.textContent='Copied'})}"
              "else if(a.hasAttribute('data-rail')){gc('support-'+a.getAttribute('data-rail'))}});"
              "if(d)d.addEventListener('click',function(ev){if(ev.target===d)d.close()})})()</script>")

def support_snippet(dialog=True):
    """Style, dialog and script added before </body> of every page that shows the button (site and study pages)."""
    if not support_on(): return ''
    dlg = (f'<dialog id="support" class="support-dlg" aria-labelledby="support-h"><form method="dialog" class="sx"><button aria-label="Close">×</button></form>'
           f'<h2 id="support-h">Support {html.escape(S["name"])}</h2><p>{SUPPORT_INTRO}</p>{support_options("h3")}<p class="sfoot">{SUPPORT_FOOT}</p></dialog>') if dialog else ''
    return f'<style id="support-css">{SUPPORT_CSS}</style>{dlg}{SUPPORT_JS}'

def support_body():
    return (f'<div class="support-page"><h1>Support the research</h1><p class="lede">{SUPPORT_INTRO}</p>{support_options("h2")}'
            f'<p class="sfoot">{SUPPORT_FOOT} How we keep funding apart from findings: our <a href="/independence/">independence policy</a>.</p></div>')

def thanks_body():
    return ('<h1>Thank you</h1><p class="lede">Your contribution helps fund independent research into Bitcoin as an economic system.</p>'
            '<p>The payment provider sends your receipt by email. Contributions don\'t influence our findings, and no membership or special '
            'access comes with them: the research stays free for everyone.</p>'
            '<p>Explore the <a href="/research/">research register</a>, or <a href="/subscribe/">get new research</a> by email or RSS.</p>')

def add_support(dest):
    """Study pages carry their own footer: add the button to it and the dialog before </body>."""
    f = os.path.join(dest, 'index.html')
    if not support_on() or not os.path.isfile(f): return
    doc = open(f, encoding='utf-8').read()
    doc = re.sub(r'(<div class="fid">.*?</p>)(</div>)', lambda m: m.group(1) + support_button() + m.group(2), doc, count=1, flags=re.S)
    if 'id="support-css"' not in doc and '</body>' in doc:
        doc = doc.replace('</body>', support_snippet() + '\n</body>', 1)
    open(f, 'w', encoding='utf-8').write(doc)

def support_check():
    """With support on, every page with a footer has the button and dialog, and every study ends its article with the box."""
    if not support_on(): return []
    bad = []
    for s in REG['studies']:
        f = os.path.join(DIST, 'research', s['slug'], 'index.html')
        if not s.get('published') or not os.path.isfile(f): continue
        doc = open(f, encoding='utf-8').read()
        if 'class="support-box"' not in doc.split('id="evidence"', 1)[0]: bad.append(f'research/{s["slug"]}: no support box after the article')
        if 'id="support"' not in doc or doc.count('href="/support/" data-support') < 2: bad.append(f'research/{s["slug"]}: support button or dialog missing')
    return bad

def follow_list():
    soc = S.get('social') or {}
    items = [f'<li><a rel="me" href="{html.escape(u.format(soc[k]))}">{t}</a></li>' for k, t, u in SOCIAL if soc.get(k)]
    return f'<ul>{"".join(items)}</ul>' if items else '<p>Our accounts will be listed here once they are live.</p>'

NOTE_SERIES = [('use', 'Guides'), ('process', 'Methods notes')]

def notes_list():
    """Methods notes explain how we work. A separate category: not research, not counted with studies.
    One publication type in two series (founder, Dec 12, 2026): how we work, and guides to using our research.
    A note's header sets "series": "use" for the guides; anything else is a process note."""
    if not NOTES:
        return '<p>None yet.</p>'
    out = []
    for key, label in NOTE_SERIES:
        group = [m for m in NOTES if (m.get('series') == 'use') == (key == 'use')]
        if group:
            out.append(f'<h3 id="notes-{key}">{label}</h3><!--tr-keep:list--><ul class="pubs">' + ''.join(
                pub_item(note_kind(m), m['path'], m['title'], m['date'], m['description']) for m in group) + '</ul><!--/tr-keep-->')
    return ''.join(out)

def pub_item(kind, href, title, date, summary):
    return (f'<li>{badge(kind)} <span class="muted">{long_date(date)}</span><br><a class="pt" href="{href}">{html.escape(title)}</a>'
            f'<br><small>{html.escape(summary)}</small></li>')

NOTE_LABEL = ('<aside class="kind-note" aria-label="Publication type"><p><b>About this page:</b> '
              'it explains how we work. It is not one of our studies and reports no new finding.</p></aside>\n')
# Guides (the "Using our research" series) carry their own label since Dec 18, 2026; same page template and markup as a methods note.
NOTE_LABEL_USE = ('<aside class="kind-note" aria-label="Publication type"><p><b>About this page:</b> '
                  'it shows how to use what we publish. It is not one of our studies and reports no new finding.</p></aside>\n')

def note_type(meta):
    """The one-line type statement for a methods note, by series."""
    return ('Guide to reusing our research, not an empirical finding' if meta.get('series') == 'use'
            else 'Methodological explanation, not an empirical finding')

def note_page(meta, body):
    """The methods-note template: type badge and date above the title, the type label under the lede, and an
    'About this note' block at the end. Every methods note gets the same frame."""
    kicker = (f'<p class="kicker">{badge(note_kind(meta))} <span class="muted">{long_date(meta["date"])}</span></p>\n'
              f'<!--tr--><p class="byline muted">By <a href="/about/">{html.escape(S["name"])}</a></p><!--/tr-->\n')
    m = re.search(r'<p class="lede">.*?</p>\n(?:<p class="eg">.*?</p>\n)?', body, re.S)
    label = NOTE_LABEL_USE if meta.get('series') == 'use' else NOTE_LABEL
    body = body[:m.end()] + label + listen(meta['path']) + body[m.end():] if m else label + listen(meta['path']) + body
    url = S['base_url'] + meta['path']
    year = meta['date'][:4]
    upd = f'<dt>Updated</dt><dd>{long_date(meta["updated"])}</dd>' if meta.get('updated') else ''
    about = (f'<section class="pubmeta" aria-labelledby="about-note"><h2 id="about-note">About this note</h2><dl>'
             f'<dt>Type</dt><dd>{badge(note_kind(meta))} {note_type(meta)}</dd>'
             f'<dt>Published</dt><dd>{long_date(meta["date"])}</dd>{upd}'
             f'<dt>Publisher</dt><dd>{html.escape(S["name"])}</dd>'
             f'<dt>License</dt><dd>Text <a href="{LICENCE_URL}">CC BY 4.0</a>; code in the note MIT. <a href="/licence/">Details</a></dd>'
             f'<dt>Index</dt><dd>Listed in the <a href="/research/#methods-notes">research register</a> with every publication</dd>'
             f'<dt>Cite as</dt><dd>{html.escape(S["name"])} ({year}). {html.escape(meta["title"])}. {CATS[note_kind(meta)][0]}. {url}</dd>'
             f'</dl></section>\n')
    return kicker + body + about

# ---- podcast ------------------------------------------------------------------------------------------------------

# Dec 21, 2026 (founder: everything public in the new voice). Reader test, 12 simulated newcomers: 5 would try an episode with
# this wording, 0 with the earlier one, which led with the voice model and "the audio adds nothing to it".
PODCAST_DESC = ((S['promise'] + ' ') if S.get('promise') else '') + ('Is Bitcoin used as money? What does it cost to use, and who pays? Each episode takes one question like these '
                "and answers it from Bitcoin's public record. We say what we found and what the record can't tell us. "
                'No price predictions. No advice to buy or sell. Each episode is one of our published studies or methods notes, '
                'read aloud in full by an AI-generated voice. The page is the authoritative version.')

def episode_for(path):
    return next((e for e in EPISODES if e['source'] == path), None)

def minutes(sec):
    return f'{max(1, round(sec / 60))} min'

def listen(path, duration=True):
    """The quiet Listen line on a page that has a narration: one muted line, folded until opened, no script.
    Study pages leave the length out (founder, Dec 18, 2026): the "N-minute read" line under the title already says it."""
    ep = episode_for(path)
    if not ep: return ''
    url = MEDIA.asset_url(ep, 'audio.mp3'); e = html.escape
    # Wrapped in the translation tool's marker (tools/translate): the audio is English, so translated pages and their
    # segment lists leave this line out.
    return (f'<!--tr--><details class="listen"><summary>Listen{" · " + minutes(ep["duration_s"]) if duration else ""}</summary>'
            f'<audio controls preload="none" src="{e(url)}"><a href="{e(url)}">Download the audio (MP3)</a></audio>'
            f'<p><a href="/podcast/{ep["id"]}/transcript.txt">Transcript</a> · <a href="/podcast/">Podcast</a></p></details><!--/tr-->\n')

def podcast_links():
    pc = S.get('podcast') or {}
    links = [('Apple Podcasts', pc.get('apple_url')), ('Spotify', pc.get('spotify_url')), ('YouTube', pc.get('youtube_playlist_url'))]
    return [(t, u) for t, u in links if u] + [('RSS feed for any podcast app', '/podcast/feed.xml')]

def podcast_follow():
    if not EPISODES: return ''
    items = ''.join(f'<li><a href="{html.escape(u)}">{t}</a></li>' for t, u in podcast_links())
    return ('<h2>As a podcast</h2><p>Each study, read aloud by an AI-generated voice from its published text. '
            f'<a href="/podcast/">About the podcast</a>.</p><ul>{items}</ul>')

def podcast_body():
    e = html.escape
    subs_ = ''.join(f'<li><a href="{e(u)}">{t}</a></li>' for t, u in podcast_links())
    rows = []
    for ep in EPISODES:
        url = MEDIA.asset_url(ep, 'audio.mp3')
        kind = ep['kind'] if ep['kind'] in CATS else 'study'
        rows.append(f'<li>{badge(kind)} <span class="muted">{long_date(ep["date"])} · {minutes(ep["duration_s"])}</span><br>'
                    f'<a class="pt" href="{ep["source"]}">{e(ep["title"])}</a>'
                    f'<audio controls preload="none" src="{e(url)}"><a href="{e(url)}">Download the audio (MP3)</a></audio>'
                    f'<small><a href="/podcast/{ep["id"]}/transcript.txt">Transcript</a> · <a href="{e(url)}">MP3</a></small></li>')
    return ('<h1>Podcast</h1>\n<p class="lede">Our published research, read aloud. Each episode is the full text of one '
            'study.</p>\n'
            '<aside class="kind-note" aria-label="About the voice"><p><b>Read by an AI-generated voice.</b> The narrator is '
            '<a href="https://huggingface.co/gradium/phonon-31m-en">Phonon</a>, an open-source text-to-speech model, not a person. '
            'Apart from a fixed opening and closing that say so, every word is the published text, which a human editor approved; '
            'tables, code and charts are left out. The written page is the authoritative version, and pronunciation can be imperfect.</p></aside>\n'
            f'<h2>Subscribe</h2><ul>{subs_}</ul>\n'
            f'<h2>Episodes</h2><ul class="pubs episodes">{"".join(rows)}</ul>\n'
            '<p class="muted">Audio files are served from our public GitHub repository\'s releases when you play or download them. '
            'Text and audio: CC BY 4.0. Not financial advice.</p>')

def rfc822(iso):
    d = dt.datetime.combine(dt.date.fromisoformat(iso), dt.time(14, 0), tzinfo=dt.timezone.utc)
    return d.strftime('%a, %d %b %Y %H:%M:%S +0000')

# Not the finding sentence: heard alone it drops the study's scope (the outside review held Shorts built on it, Dec 10).
SOUNDBITE_CHAPTERS = ('The surprising part',)
SOUNDBITE_MIN, SOUNDBITE_MAX = 10.0, 60.0

def soundbites(ep):
    """Podcasting 2.0 soundbites: a ready-to-share clip per episode, which apps such as Fountain offer listeners to
    share. It is one chapter (a study's surprising part; for a methods note, the first chapter after the introduction), cut at the last caption break within 60 seconds.
    Returns [(start, duration, title)]."""
    chs = [(float(t), c) for t, c in ep.get('chapters', [])]
    vtt = os.path.join(MEDIA.MEDIA, ep['id'], 'captions.vtt')
    if len(chs) < 2 or not os.path.isfile(vtt): return []
    secs = lambda x: sum(float(p) * 60 ** i for i, p in enumerate(reversed(x.replace(',', '.').split(':'))))
    ends = [secs(m) for m in re.findall(r'--> (\d[\d:.,]+)', open(vtt, encoding='utf-8').read())]
    # a fixed heading may carry its point after a colon ("The surprising part: the yen is missing"; STUDY-PACKAGE "Article order")
    want = [i for t in SOUNDBITE_CHAPTERS for i, (_, c) in enumerate(chs) if c == t or c.startswith(t + ':')] or [1]
    out = []
    for i in want[:2]:
        start, title = chs[i]
        stop = min(chs[i + 1][0] if i + 1 < len(chs) else start + SOUNDBITE_MAX, start + SOUNDBITE_MAX)
        fit = [x for x in ends if start < x <= stop + 0.05]
        if fit and fit[-1] - start >= SOUNDBITE_MIN:
            out.append((start, fit[-1] - start, title))
    return out

def podcast_feed():
    """RSS 2.0 with the iTunes and Podcasting 2.0 tags that Apple Podcasts and Spotify read. The AI voice is disclosed
    in the show description, in every episode's description and in the audio itself (Apple Podcasts rule 1.11)."""
    import uuid
    e = lambda t: html.escape(str(t), quote=False)
    b = S['base_url']; feed_url = b + '/podcast/feed.xml'
    guid = uuid.uuid5(uuid.UUID('ead4c236-bf58-58c6-a2c6-a6b28d128cb6'), feed_url.split('://', 1)[1])
    pc = S.get('podcast') or {}
    owner = S.get('contact_email') or ''
    items = []
    for ep in EPISODES:
        mp3 = ep['assets']['audio.mp3']; page = b + ep['source']
        label = CATS.get(ep['kind'], CATS['study'])[0]
        desc = (f'{ep.get("description") or ""} {label}, read by an AI-generated voice from the published text. '
                f'The full {label.lower()}, with its sources: {page}').strip()
        if ep.get('feed_description'):   # an episode whose feed text was reworded after the newcomer read keeps that exact text
            desc = ep['feed_description'].replace('{page}', page)
        chap = ''.join(f'\n{MEDIA.clock(t)} {c}' for t, c in ep.get('chapters', [])) if len(ep.get('chapters', [])) >= 3 else ''
        if ep.get('feed_description'): chap = ''   # the chapters stay in chapters.json
        items.append(
            f'<item><title>{e(ep["title"])}</title><link>{page}</link>'
            f'<guid isPermaLink="false">{S["domain"]}:podcast:{ep["id"]}</guid><pubDate>{rfc822(ep["date"])}</pubDate>'
            f'<description>{e(desc + chap)}</description><itunes:summary>{e(desc)}</itunes:summary>'
            f'<enclosure url="{e(MEDIA.asset_url(ep, "audio.mp3"))}" length="{mp3["bytes"]}" type="audio/mpeg"/>'
            f'<itunes:duration>{int(round(ep["duration_s"]))}</itunes:duration><itunes:episodeType>full</itunes:episodeType>'
            f'<itunes:explicit>false</itunes:explicit><itunes:author>{e(S["name"])}</itunes:author>'
            f'<podcast:transcript url="{b}/podcast/{ep["id"]}/transcript.txt" type="text/plain" language="en"/>'
            f'<podcast:transcript url="{b}/podcast/{ep["id"]}/captions.vtt" type="text/vtt" language="en" rel="captions"/>'
            f'<podcast:chapters url="{b}/podcast/{ep["id"]}/chapters.json" type="application/json+chapters"/>'
            + ''.join(f'<podcast:soundbite startTime="{st:.2f}" duration="{du:.2f}">{e(t)}</podcast:soundbite>' for st, du, t in soundbites(ep))
            + '</item>\n')
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:podcast="https://podcastindex.org/namespace/1.0" '
            f'xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/">\n<channel>'
            f'<title>{e(S["name"])}</title><link>{b}/podcast/</link><atom:link href="{feed_url}" rel="self" type="application/rss+xml"/>'
            f'<language>en-gb</language><copyright>{e("CC BY 4.0, " + S["name"])}</copyright>'
            f'<description>{e(PODCAST_DESC)}</description><itunes:summary>{e(PODCAST_DESC)}</itunes:summary>'
            f'<itunes:subtitle>{e(S.get("promise") or S["tagline"])} Read by an AI voice.</itunes:subtitle>'
            f'<itunes:author>{e(S["name"])}</itunes:author><itunes:owner><itunes:name>{e(S["name"])}</itunes:name>'
            f'<itunes:email>{e(owner)}</itunes:email></itunes:owner>'
            f'<itunes:image href="{b}/podcast/cover.jpg"/><image><url>{b}/podcast/cover.jpg</url><title>{e(S["name"])}</title><link>{b}/podcast/</link></image>'
            f'<itunes:category text="Science"><itunes:category text="Social Sciences"/></itunes:category>'
            f'<itunes:category text="Education"/>'
            f'<itunes:explicit>false</itunes:explicit><itunes:type>episodic</itunes:type>'
            f'<podcast:locked owner="{e(owner)}">{"yes" if pc.get("locked", True) else "no"}</podcast:locked><podcast:guid>{guid}</podcast:guid>'
            f'<podcast:medium>podcast</podcast:medium>'
            f'<lastBuildDate>{rfc822(EPISODES[0]["date"]) if EPISODES else rfc822(S["launch_date"])}</lastBuildDate>\n'
            + ''.join(items) + '</channel>\n</rss>\n')

def podcast_check():
    """The feed parses, every enclosure matches its episode.json, every transcript, caption and chapter file exists,
    and the AI voice is disclosed in the show and every episode."""
    import xml.etree.ElementTree as ET
    bad = []
    if not EPISODES: return bad
    try:
        root = ET.parse(os.path.join(DIST, 'podcast', 'feed.xml')).getroot()
    except Exception as ex:
        return [f'podcast/feed.xml does not parse: {ex}']
    ch = root.find('channel')
    if 'AI-generated voice' not in (ch.findtext('description') or ''): bad.append('podcast feed: show description lacks the AI-voice disclosure')
    for need in ('podcast/cover.jpg', 'podcast/index.html'):
        if not os.path.isfile(os.path.join(DIST, need)): bad.append(f'missing {need}')
    items = ch.findall('item')
    if len(items) != len(EPISODES): bad.append(f'podcast feed has {len(items)} items, want {len(EPISODES)}')
    for it, ep in zip(items, EPISODES):
        enc = it.find('enclosure')
        if enc is None or int(enc.get('length', 0)) != ep['assets']['audio.mp3']['bytes']: bad.append(f'podcast {ep["id"]}: enclosure length wrong')
        if 'AI-generated voice' not in (it.findtext('description') or ''): bad.append(f'podcast {ep["id"]}: description lacks the AI-voice disclosure')
        for f in ('transcript.txt', 'captions.vtt', 'chapters.json'):
            if not os.path.isfile(os.path.join(DIST, 'podcast', ep['id'], f)): bad.append(f'podcast {ep["id"]}: missing {f}')
    return bad

def nostr_json():
    """NIP-05: makes _@theeconomicnode.com (shown as theeconomicnode.com) a verified name for our Nostr key."""
    npub = (S.get('social') or {}).get('nostr_npub')
    if not npub: return None
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'distribute'))
    from platforms import bech32_decode
    return json.dumps({'names': {'_': bech32_decode(npub, 'npub').hex()}}) + '\n'

def mark_404_page():
    """GoatCounter names a page by its canonical address, so every missing address was counted as one page, /404.html,
    and the analytics could not say which address people asked for. The 404 page now counts as /not-found/<address asked
    for> (December 22, 2026)."""
    f = os.path.join(DIST, '404.html')
    if not os.path.isfile(f) or not S.get('goatcounter'): return
    d = open(f, encoding='utf-8').read()
    tag = '<script data-goatcounter='
    if tag in d and 'not-found' not in d:
        d = d.replace(tag, "<script>window.goatcounter={path:function(){return '/not-found'+location.pathname}}</script>\n" + tag, 1)
        open(f, 'w', encoding='utf-8').write(d)

def analytics():
    gc = S.get('goatcounter')
    return f'\n<script data-goatcounter="https://{gc}.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>' if gc else ''

def feed():
    """Atom feed of every published study, methods note and correction: for feed readers, a newsletter service and aggregators."""
    e = html.escape
    items = [(s['date'], f'{S["base_url"]}/research/{s["slug"]}/', s['title'], s.get('summary') or '', kind_of(s))
             for s in REG['studies'] if s.get('published') and s.get('date')]
    items += [(m['date'], S['base_url'] + m['path'], m['title'], m['description'], note_kind(m)) for m in NOTES]
    items = [(d, u, u, f'{CATS[k][0]}: {t}', sm, k) for d, u, t, sm, k in items]
    items += [(c['date'], f'{S["base_url"]}/research/', f'tag:{S["domain"]},{c["date"]}:correction-{i}',
               'Correction to a published study', c['text'], 'correction') for i, c in enumerate(REG['corrections']) if c.get('date') and not c.get('page_only')]
    items.sort(reverse=True)
    updated = (items[0][0] if items else S['launch_date']) + 'T00:00:00Z'
    entries = ''.join(f'<entry><title>{e(t)}</title><link href="{u}"/><id>{i}</id><updated>{d}T00:00:00Z</updated>'
                      f'<category term="{k}" label="{e(CATS[k][0]) if k in CATS else "Correction"}"/>'
                      f'<summary>{e(sm)}</summary></entry>\n' for d, u, i, t, sm, k in items)
    return (f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            f'<title>{e(S["name"])}</title><subtitle>{e((S.get("promise", "") + " " + S["tagline"] + ".").strip())}</subtitle>'
            f'<link href="{S["base_url"]}/feed.xml" rel="self"/><link href="{S["base_url"]}/"/>'
            f'<id>{S["base_url"]}/</id><updated>{updated}</updated><author><name>{e(S["name"])}</name></author>'
            f'<rights>{e(S["licence_text"])}</rights>\n{entries}</feed>\n')

def kind_of(s):
    return s.get('kind') or 'study'

def study_json(slug):
    p = os.path.join(ROOT, 'studies', slug, 'study.json')
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}

def latest_publication():
    """Homepage card for the newest published STUDY, from its published fields only, so it changes with each new
    study. Never a methods note (founder rule, December 12, 2026: methods notes are reference pages, not headlines;
    latest_check enforces it). Before any study is published: the status box."""
    e = html.escape
    items = [(s['date'], kind_of(s), f'/research/{s["slug"]}/', s['title'],
              s.get('plain') or study_json(s['slug']).get('finding_sentence') or s.get('summary') or '')
             for s in REG['studies'] if s.get('published') and s.get('date')]
    if not items:
        return ('<aside class="status" aria-label="Status"><p class="label">Pre-publication</p>'
                '<p class="head">Research program underway</p><p>Our first studies are in confirmation testing. Each will be '
                'published with its methods, limitations and supporting materials, once it has passed technical review and '
                'independent challenge. Nothing is published to fill a calendar.</p></aside>')
    items.sort(key=lambda x: x[0], reverse=True)
    date, kind, href, title, text = items[0]
    more = 'Read the study' if kind == 'study' else f'Read the {CATS[kind][0].lower()}'
    # The research is the visual identity (brand rule): the featured study shows its key chart, the frozen published
    # chart that best carries its conclusion (site UI/UX audit, founder decision Dec 13, 2026).
    kc = study_json(href.strip('/').split('/')[-1]).get('key_chart') or {}
    fig = (f'<a class="kc" href="{href}" tabindex="-1"><img src="{href}outputs/{e(kc["file"])}" alt="{e(kc["alt"])}" '
           f'width="600" height="338" loading="lazy"></a>') if kc.get('file') and kc.get('alt') else ''
    card = (f'<aside class="status latest" aria-label="Latest publication"><p class="label">Latest publication · '
            f'{badge(kind)} <span class="muted">{long_date(date)}</span></p>'
            f'<h2 class="head"><a href="{href}">{e(title)}</a></h2>{fig}<p>{e(text)}</p>'
            f'<p><a href="{href}">{more}</a> · <a href="/research/">All publications in the register</a></p></aside>')
    # A compact list of the next most recent studies, only when there are any (no padding to a fixed number).
    rest = items[1:3]
    if rest:
        card += ('<div class="more-research"><p class="label">More research</p><ul>'
                 + ''.join(f'<li><a href="{h}">{e(t)}</a> <span class="muted">{long_date(d)}</span></li>' for d, _, h, t, _ in rest)
                 + '</ul></div>')
    if QUESTIONS.live():  # one small link, only when the question pages exist (founder, December 23, 2026; reader test before launch)
        card += '<p class="muted qlink">Have a question? <a href="/questions/">See short answers from our studies</a>.</p>'
    return card

def register_item(s):
    """One published study in the register: its key chart as a thumbnail (the frozen, published chart
    that best communicates the actual conclusion, never a refreshed or exploratory one), the caption stating the
    principal finding, the title and a link. key_chart in study.json; tools/STUDY-PACKAGE.md."""
    e = html.escape; href = f'/research/{s["slug"]}/'
    kc = study_json(s['slug']).get('key_chart') or {}
    thumb = (f'<a class="thumb" href="{href}" tabindex="-1"><img src="{href}outputs/{e(kc["file"])}" alt="{e(kc["alt"])}" '
             f'width="320" height="180" loading="lazy"></a>') if kc.get('file') and kc.get('alt') else ''
    # One form for every entry (website audit, founder decision Dec 13, 2026): the register's one-sentence summary,
    # the same finding sentence the study page leads with; the key chart's caption stays with the chart.
    # Reader simulation (December 20, 2026): the listing shows the study's plain line (studies.json "plain": the finding
    # with no unit, code or statistical term, never wider than the finding sentence) where there is one; the finding
    # sentence itself leads the study page.
    caption = s.get('plain') or s.get('summary') or kc.get('caption') or ''
    # One label (founder, Dec 13, 2026: the outcome class and version/date stay in study.json, the catalog, facts and llms
    # files and the study's own page). Since Dec 19, 2026 (UX audit, one reader-facing topic vocabulary) that label is the
    # study's public theme from explorer-themes.json, under its big question; the Charter territory and the internal
    # mechanism tags stay in the records and the study's layer 2, not in this listing.
    sj = study_json(s['slug']); q = topic_of(s['slug'])
    meta = e((topic_label(q) if q else '') or theme_of(s['slug']) or territory_name(s.get('territory')))
    rels = '; '.join(f'{e(lab.lower())} <a href="/research/{t["slug"]}/">{e(t["title"])}</a>' for t, _, lab, _ in relations(sj) + inverse_relations(s['slug']))
    extra = f'<p class="rmeta">Related: {rels}</p>' if rels else ''
    # data-territory keeps older /research/?topic=<territory> links (shared before Dec 19, 2026) working
    return (f'<li data-topic="{topic_id(q) if q else ""}" data-topic-name="{e(topic_short(q))}" data-territory="{territory_id(s.get("territory") or "")}" '
            f'data-territory-name="{e(territory_name(s.get("territory")))}">{thumb}<div>{badge(kind_of(s))} <span class="muted">{meta}</span><br><a class="pt" href="{href}">{e(s["title"])}</a>'
            f'<p class="rsum">{e(caption)}</p>{extra}</div></li>')

def data_through_box(dest):
    """A study's dated data line, from data/latest/status.json (written by tools/freshness/check.py --apply in a reviewed
    pull request). It changes only when a reviewed version changes it: the weekly check never edits a page."""
    p = os.path.join(dest, 'data', 'latest', 'status.json')
    if not os.path.isfile(p): return ''
    st = json.load(open(p, encoding='utf-8'))
    return ('<aside class="note data-through" id="data-through"><p><b>Data through ' + long_date(st['data_through']) + '</b> '
            f'(blocks {st["block_start"]:,} to {st["block_end"]:,}). The tested result was fixed once, on data through '
            f'{long_date(st["frozen_end_day"])} (block {st["frozen_end_height"]:,}), under the frozen protocol; the latest-data '
            'figures extend the same frozen code and cannot change it.</p><p>Every week we rerun that code on newer blocks. If a '
            'headline number moves beyond the tolerance the protocol set, the study is reassessed, and any change is published '
            'as a reviewed new version, listed under corrections.</p></aside>')

def md_html(text):
    """A small Markdown renderer for a study's own text files (reviews, protocol, data notes): headings, paragraphs,
    lists, tables, fenced code, bold, italics, inline code and links. Enough for our files; no raw HTML passes through."""
    e = html.escape
    def inline(t):
        t = e(t)
        t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
        t = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', t)
        t = re.sub(r'(?<![*\w])\*([^*\n]+)\*(?![*\w])', r'<i>\1</i>', t)
        t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2">\1</a>', t)
        return t
    out, lines, i, prev = [], text.split('\n'), 0, 1
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('```'):
            j = i + 1
            while j < len(lines) and not lines[j].startswith('```'): j += 1
            out.append('<pre><code>' + e('\n'.join(lines[i + 1:j])) + '</code></pre>'); i = j + 1; continue
        if m := re.match(r'(#{1,6})\s+(.*)', ln):
            lv = min(len(m.group(1)) + 1, 6, prev + 1); prev = lv; out.append(f'<h{lv}>{inline(m.group(2))}</h{lv}>'); i += 1; continue
        if ln.lstrip().startswith('|'):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?', c) for c in cells if c): rows.append(cells)
                i += 1
            if rows:
                out.append('<div class="tblwrap" tabindex="0"><table><thead><tr>' + ''.join(f'<th>{inline(c)}</th>' for c in rows[0]) + '</tr></thead><tbody>'
                           + ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:]) + '</tbody></table></div>')
            continue
        if re.match(r'\s*(?:[-*]|\d+\.)\s+', ln):
            tag = 'ol' if re.match(r'\s*\d+\.', ln) else 'ul'; items = []
            while i < len(lines) and (re.match(r'\s*(?:[-*]|\d+\.)\s+', lines[i]) or (lines[i].startswith('  ') and lines[i].strip() and items)):
                if re.match(r'\s*(?:[-*]|\d+\.)\s+', lines[i]): items.append(re.sub(r'\s*(?:[-*]|\d+\.)\s+', '', lines[i], count=1))
                else: items[-1] += ' ' + lines[i].strip()
                i += 1
            out.append(f'<{tag}>' + ''.join(f'<li>{inline(x)}</li>' for x in items) + f'</{tag}>'); continue
        if not ln.strip() or re.fullmatch(r'\s*-{3,}\s*', ln):
            i += 1; continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r'(#{1,6}\s|```|\s*\||\s*(?:[-*]|\d+\.)\s+)', lines[i]):
            para.append(lines[i].strip()); i += 1
        out.append('<p>' + inline(' '.join(para)) + '</p>')
    return '\n'.join(out)

MATERIAL_GROUPS = [('data', 'Data', 'Aggregate data (CC0 1.0). Column notes are in the data README.'),
                   ('code', 'Code', 'The frozen test scripts and the rebuild script (MIT).'),
                   ('outputs', 'Outputs', 'Every published table and chart, exactly as the rebuild script writes them.'),
                   ('protocol', 'Protocol', 'The confirmation protocol and its amendment, each with its OpenTimestamps proof.'),
                   ('reviews', 'Reviews', 'Every review, unedited, and our response to every finding.'),
                   ('exploratory', 'Exploratory checks', 'Checks run after the result, with their scripts and tables. None can change the research outcome.'),
                   ('', 'Citation and license', 'Citation files, deposit metadata and the license.')]

def rebuild_scope():
    """What each study's rebuild script does (site.json rebuild_scope): recalculate its tests from the published tables, or
    only redraw the saved results (credibility audit, Dec 30, 2026). build.py --check wants a line for every study."""
    r = S.get('rebuild_scope') or {}; kinds = r.get('kinds') or {}
    return {slug: kinds.get(k, k) for slug, k in (r.get('studies') or {}).items()}

def stamp_check(sj):
    """How to check the main plan's Bitcoin timestamp: which file the proof covers. A plan frozen with others is stamped
    through a list of fingerprints, so checking the proof against protocol.md itself fails."""
    p = sj.get('protocol') or {}; e = html.escape
    if not p.get('file'): return ''
    if not p.get('manifest'):
        return ('The plan and its Bitcoin proof. To check: <code>ots verify protocol.md.ots</code>. '
                '<a href="/methods/notes/why-we-timestamp-protocols/">What the proof shows</a>.')
    m = os.path.basename(p['manifest'])
    return (f'The plan and its Bitcoin proof. The timestamp covers <code>{e(m)}</code>, a list of the fingerprints of the files we froze together. '
            f'To check: run <code>ots verify {e(m)}.ots</code>, then <code>sha256sum protocol.md</code>, and look for that fingerprint in the list. '
            'The file <code>protocol.md.ots</code> is a copy of the list\'s proof, so it does not match <code>protocol.md</code> on its own. '
            '<a href="/methods/notes/why-we-timestamp-protocols/">What the proof shows</a>.')

EXTRACTION = os.path.join(ROOT, 'extraction')

def extraction_files():
    """The blockchain extraction programs in extraction/ (published byte-identical to the runs), as {sha256: file name}."""
    if not os.path.isdir(EXTRACTION): return {}
    return {hashlib.sha256(open(os.path.join(EXTRACTION, f), 'rb').read()).hexdigest(): f
            for f in sorted(os.listdir(EXTRACTION)) if f.endswith('.py')}

def study_scan_sha(slug):
    try:
        return ((json.load(open(os.path.join(ROOT, 'studies', slug, 'study.json'), encoding='utf-8')).get('provenance') or {})
                .get('scan_script_sha256'))
    except (OSError, ValueError):
        return None

def extraction_body():
    """/research/extraction/: every extraction program, its fingerprint and the published studies that used it."""
    files = extraction_files()
    used = {}
    for s in REG['studies']:
        h = study_scan_sha(s['slug']) if s.get('published') else None
        if h in files: used.setdefault(h, []).append(s)
    rows = ''.join(f'<li><code>{html.escape(f)}</code> · <a href="/research/extraction/{html.escape(f)}" download>Download</a><br>'
                   f'<span class="muted">SHA-256 <code>{h}</code></span><br>Used by: '
                   + (', '.join(f'<a href="/research/{x["slug"]}/materials/">{html.escape(x["title"])}</a>' for x in used.get(h, [])) or 'no published study yet')
                   + '</li>' for h, f in files.items())
    readme = open(os.path.join(EXTRACTION, 'README.md'), encoding='utf-8').read()
    readme = readme.split('\n', 1)[1] if readme.startswith('# ') else readme
    return ('<p class="kicker"><a href="/research/">Research register</a></p><h1>Extraction code</h1>'
            f'<h2>The programs</h2><ul>{rows}</ul>' + md_html(readme))

LEDGER = os.path.join(ROOT, 'protocol-ledger')

def timestamps_body():
    """/methods/timestamps/: the public protocol timestamp record (protocol-ledger/), every freeze with its internal freeze
    time, first run and Bitcoin block, and whether the Bitcoin timestamp came before or after the run. The files and
    proofs are served beside the page so anyone can check them without a GitHub account."""
    import csv
    e = html.escape
    rows = list(csv.DictReader(open(os.path.join(LEDGER, 'freezes.csv'), encoding='utf-8')))
    label = {'before': 'Before the run', 'after': 'After the run', 'during': 'During data collection', 'not run yet': 'Not run yet',
             'unknown': 'Not established'}
    proofs = set(os.listdir(os.path.join(LEDGER, 'proofs'))) if os.path.isdir(os.path.join(LEDGER, 'proofs')) else set()
    def proof(h):
        return f'<a href="/methods/timestamps/proofs/{h}.ots" download>proof</a>' if f'{h}.ots' in proofs else 'pending'
    def t(v):
        # "Dec 9, 2026 14:27" (U.S. compact form); the CSV downloads keep the ISO time
        if not v: return '–'
        day, _, clock = v.strip().rstrip('Z').replace(' ', 'T', 1).partition('T')
        return e(f'{USD.short(day) or day} {clock}'.strip())
    body = ''.join(f'<tr><td><code title="{e(r["sha256"])}" style="white-space:nowrap">{e(r["sha256"][:8])}…</code></td><td>{t(r["frozen_utc"])}</td>'
                   f'<td>{t(r["first_run_utc"])}</td><td>{e(r["bitcoin_block"]) or "–"}</td><td>{t(r["block_time_utc"])}</td>'
                   f'<td>{e(label.get(r["stamp_vs_run"], r["stamp_vs_run"]))}</td><td>{proof(r["sha256"])}</td><td>{e(r["note"])}</td></tr>' for r in rows)
    counts = {}
    for r in rows: counts[r['stamp_vs_run']] = counts.get(r['stamp_vs_run'], 0) + 1
    tally = ', '.join(f'{label.get(k, k).lower()}: {v}' for k, v in counts.items())
    readme = open(os.path.join(LEDGER, 'README.md'), encoding='utf-8').read()
    rules = readme[readme.find('## Rules'):] if '## Rules' in readme else ''
    return ('<p class="kicker"><a href="/methods/">Methods</a></p><h1>Protocol timestamp record</h1>'
            '<p><b>In short:</b> before we run a test we write the plan down. A timestamp on Bitcoin proves the plan existed by a certain date. When that date is before the test ran, the plan cannot have been written after seeing the results. '
            'It does not prove the plan was a good one or that the result is true. This table shows, for each plan listed, whether its timestamp came before or after the test ran, including the cases where it came after.</p>'
            '<p class="lede">The test plans behind our published studies, and the earlier plans we locked in. Each has three dates: when we locked it, when its first run started, and the date Bitcoin\'s record proves it existed. No date has been changed to look earlier.</p>'
            f'<p>{len(rows)} freezes. {e(tally[0].upper() + tally[1:]) if tally else ""}.</p>'
            '<div class="tblwrap" tabindex="0"><table><thead><tr><th>SHA-256</th><th>Frozen (internal, UTC)</th><th>First run (UTC)</th>'
            '<th>Bitcoin block</th><th>Block time (UTC)</th><th>Bitcoin timestamp</th><th>Proof</th><th>Note</th></tr></thead>'
            f'<tbody>{body}</tbody></table></div>'
            '<p>Download: <a href="/methods/timestamps/freezes.csv" download>freezes.csv</a> (every plan listed here) · '
            '<a href="/methods/timestamps/ledger.csv" download>ledger.csv</a> (attested proofs only). '
            'A study\'s materials page gives its protocol\'s SHA-256, so each row can be matched to the study it belongs to once that study is published. '
            '<a href="/methods/notes/why-we-timestamp-protocols/">Why we timestamp our tests</a>.</p>' + md_html(rules))

def materials_pages(entry):
    """Research materials hosted on the site itself, so no link on a study page needs a GitHub account or a sign-in:
    /research/<slug>/materials/ lists every file in the package, and each Markdown file (reviews, protocol, data notes)
    also gets a readable page beside it. Returns (meta, body) pairs for build()."""
    slug = entry['slug']; src = os.path.join(ROOT, 'studies', slug); base = f'/research/{slug}/'
    files = sorted(os.path.relpath(os.path.join(d, f), src).replace(os.sep, '/') for d, _, fs in os.walk(src) for f in fs)
    files = [f for f in files if f != 'index.html' and not f.startswith(('data/latest/', 'cards/'))]
    try:
        sj_full = json.load(open(os.path.join(src, 'study.json'), encoding='utf-8'))
    except (OSError, ValueError):
        sj_full = {}
    sj_policy = sj_full.get('materials_index') or {}
    # Shorter names for the study, longest first: the headline, then the search title (at most 60 characters). Materials
    # pages name their study in <title> and description so three studies' protocols never share one title (Dec 17 audit).
    names = [entry['title']] + [t for t in [(sj_full.get('search_title') or '').strip()] if t and t != entry['title']]
    pages, groups = [], []
    for key, title, note in MATERIAL_GROUPS:
        sel = [f for f in files if (f.startswith(key + '/') if key else '/' not in f)]
        if not sel: continue
        lis = []
        for f in sel:
            size = os.path.getsize(os.path.join(src, f))
            human = f'{size / 1e6:.1f} MB' if size >= 1e6 else f'{max(1, round(size / 1e3))} KB'
            extra = ''
            if f.endswith('.md'):
                rp = base + f[:-3] + '/'
                label, indexed = material_label(f, sj_policy)
                ft = material_title(MATERIAL_SUFFIX.get(label, label.lower()), names)
                pages.append(({'title': ft, 'noindex': not indexed,
                               'description': material_description(label, f, names),
                               'path': rp, 'nav': 'research'},
                              f'<p class="kicker"><a href="{base}materials/">Research materials</a> · <a href="{base}">{html.escape(entry["title"])}</a></p>'
                              f'<h1>{html.escape(os.path.basename(f)[:-3].replace("-", " ").capitalize())}</h1>'
                              f'<p class="muted"><a href="{base}{f}">Plain text</a></p>' + md_html(open(os.path.join(src, f), encoding='utf-8').read())))
                extra = f' <a href="{rp}">Read</a> ·'
            lis.append(f'<li><code>{html.escape(f)}</code> ·{extra} <a href="{base}{f}" download>Download</a> <span class="muted">({human})</span></li>')
        if key == 'protocol': note = stamp_check(sj_full) or note
        if key == 'code' and slug in rebuild_scope(): note += ' ' + html.escape(rebuild_scope()[slug])
        groups.append(f'<h2 id="{key or "citation"}">{title}</h2><p>{note}</p><ul>' + ''.join(lis) + '</ul>')
    xh = study_scan_sha(slug); xf = extraction_files().get(xh) if xh else None
    if xf:
        groups.insert(2 if len(groups) >= 2 else len(groups),
                      f'<h2 id="extraction">Extraction code</h2><p>The program that read the blockchain from our full node and wrote '
                      f'the aggregates this study starts from, published unchanged (MIT). Its fingerprint matches the one this study '
                      f'recorded in study.json before publication.</p><ul><li><code>{html.escape(xf)}</code> · '
                      f'<a href="/research/extraction/">How to run it</a> · <a href="/research/extraction/{html.escape(xf)}" download>Download</a>'
                      f' <span class="muted">(SHA-256 <code>{xh[:12]}…</code>)</span></li></ul>')
    body = (f'<h1>Research materials</h1><p class="lede">Everything behind <a href="{base}">{html.escape(entry["title"])}</a>: data, code, '
            f'outputs, protocol and reviews, hosted here so they open without any account.</p>'
            + (f'<p>Every file below is listed with its fingerprint in <a href="{base}SHA256SUMS">SHA256SUMS</a>, which is '
               f'<a href="{base}SHA256SUMS.sig">signed</a> by The Economic Node. <a href="/verify/">How to check a file came from us</a>.</p>'
               if SIGN.status(src) == 'signed' else '') + ''.join(groups))
    pages.insert(0, ({'title': material_title('data and code', names), 'nav': 'research', 'path': base + 'materials/',
                      'description': material_index_description(names)}, body))
    return pages

def _match(ref, entry):
    return str(ref) in (str(entry.get('id')), entry.get('slug'))

def relations(sj, published_only=True):
    """A study's typed links to other studies (study.json "related": [{study: id or slug, relation, note}];
    site.json research_relations). Older plain-id entries carry no relation and are left out. Only published
    targets by default, so a page never links a study that is not out yet."""
    labels = S.get('research_relations') or {}
    out = []
    for r in sj.get('related') or []:
        if not isinstance(r, dict) or r.get('relation') not in labels or r.get('relation') == '_note': continue
        t = next((x for x in REG['studies'] if _match(r.get('study'), x)), None)
        if t and (t.get('published') or not published_only):
            out.append((t, r['relation'], labels[r['relation']], r.get('note', '')))
    return out

def relations_graph():
    """/research/relations.json: every relationship between studies as data, for the visual research map (milestone
    research-map, at 20 published). Nodes are published studies. Edges carry source, target, type, status and a one-line
    explanation: 'substantiated' = a declared relation (study.json related) or a later study answering a question
    (addresses), both drawn solid; 'untested' = a connection posed as a question (study.json connections), drawn dashed;
    'pending' = an edge whose other end is not published yet (left out of the drawing until it is)."""
    pub = [x for x in REG['studies'] if x.get('published')]
    ref = lambda r: next((x for x in REG['studies'] if _match(r, x)), None)
    nodes = [{'id': x['slug'], 'title': x['title'], 'kind': x.get('kind'), 'version': x.get('version'), 'territory': x.get('territory'),
              'url': f'/research/{x["slug"]}/', 'does_not_show': study_json(x['slug']).get('does_not_show')} for x in pub]
    edges = []
    def add(src, tgt_ref, typ, status, why, extra=None):
        t = ref(tgt_ref)
        st = status if (t and t.get('published')) else 'pending'
        edges.append({'source': src['slug'], 'target': t['slug'] if t else str(tgt_ref), 'type': typ, 'status': st, 'explanation': why or '', **(extra or {})})
    for x in pub:
        sj = study_json(x['slug'])
        for r in sj.get('related') or []:
            if isinstance(r, dict) and r.get('relation') and not str(r.get('relation')).startswith('_'):
                add(x, r.get('study'), r['relation'], 'substantiated', r.get('note'))
        for c in sj.get('connections') or []:
            add(x, c.get('study'), 'possible_connection', 'untested', c.get('question'), {'id': c.get('id')})
        for a in sj.get('addresses') or []:
            if isinstance(a, dict):
                add(x, a.get('study'), 'answers_question', 'substantiated', a.get('note') or f'Takes up the question {a.get("question")!r}', {'question': a.get('question')})
    for x in pub:
        for kind, did, src, note in depends_on(study_json(x['slug'])):
            if src and src != x['slug']:
                add(x, src, f'uses_{kind}', 'substantiated', note or f'Uses the {kind} {did}', {kind: did})
    ub = used_by_counts()
    for n in nodes:
        n['used_by'] = ub.get(n['id'], [])
        n['outside_use'] = [{'kind': o['kind'], 'evidence': o['evidence'], 'title': o['work']['title'], 'url': o['work']['url']} for o in external_for(n['id'])]
    questions = []
    for x in pub:
        sj = study_json(x['slug'])
        for q in sj.get('open_questions') or []:
            questions.append({'study': x['slug'], 'id': q.get('id'), 'type': 'next_question', 'text': q.get('text'), 'origin': q.get('origin'),
                              'further_studied_in': [y['slug'] for y in addressed_by(x['slug'], q.get('id'))]})
        for c in sj.get('connections') or []:
            questions.append({'study': x['slug'], 'id': c.get('id'), 'type': 'connection', 'text': c.get('question'),
                              'origin': c.get('origin') or {'type': 'several_studies'},
                              'further_studied_in': [y['slug'] for y in addressed_by(x['slug'], c.get('id'))]})
    return {'_note': 'Relationships between published studies, from study.json related, connections, addresses, measures and depends_on. status: substantiated (solid), '
                     'untested (dashed: a question, not a finding), pending (other end not published yet). uses_measure / uses_dataset / uses_finding edges '
                     'form the dependency network; used_by on each node lists the later studies that build on it. questions records where each '
                     'next question and connection came from (origin) and which later study took it up. Not a map of settled knowledge.',
            'nodes': nodes, 'edges': edges, 'questions': questions}

def inverse_relations(slug):
    """Relations other published studies declare to this one that this one does not declare back: shown with the
    inverse label (site.json research_relations_inverse), so no link is one-way on the page."""
    inv = S.get('research_relations_inverse') or {}
    me = next((x for x in REG['studies'] if x['slug'] == slug), {'slug': slug})
    mine = {t['slug'] for t, *_ in relations(study_json(slug), published_only=False)}
    out = []
    for x in REG['studies']:
        if not x.get('published') or x['slug'] == slug or x['slug'] in mine: continue
        for t, rel, _, _ in relations(study_json(x['slug']), published_only=False):
            if t['slug'] == slug and rel in inv:
                out.append((x, rel, inv[rel], '')); break
    return out

def one_way_links():
    """Declared relations between published studies with no relation declared back (build.py --check lists them)."""
    out = []
    for x in REG['studies']:
        if not x.get('published'): continue
        for t, rel, *_ in relations(study_json(x['slug'])):
            back = {u['slug'] for u, *_ in relations(study_json(t['slug']), published_only=False)}
            if x['slug'] not in back: out.append(f'{x["slug"]} {rel} {t["slug"]}, with no relation declared back (the inverse is shown automatically)')
    return out

def related_block(slug):
    """'Related research', the last part of layer 1: each genuine relationship explained in one plain line. Nothing
    is shown when nothing genuinely relates: no keyword matches, no filler."""
    e = html.escape
    items = relations(study_json(slug)) + inverse_relations(slug)
    if not items: return ''
    lis = ''.join(f'<li><b>{e(lab)}:</b> <a href="/research/{t["slug"]}/">{e(t["title"])}</a>.' + (f' {e(note)}' if note else '') + '</li>'
                  for t, _, lab, note in items)
    return f'<nav class="related" aria-label="Related research"><h2>Related research</h2><ul>{lis}</ul></nav>'

def connections_block(slug):
    """'Possible connections (untested)': study.json "connections" [{id, study, question}] names an earlier published
    study this result might link to, as an untested question. An empty list (none) shows nothing. A later study that
    takes one up lists it in "addresses" with question = the connection id, and 'Further studied in' appears under it."""
    e = html.escape; lis = []
    for c in study_json(slug).get('connections') or []:
        t = next((x for x in REG['studies'] if x.get('published') and _match(c.get('study'), x)), None)
        if not t or t['slug'] == slug: continue
        later = addressed_by(slug, c.get('id'))
        further = ('<br><small class="further">Further studied in: ' + ', '.join(f'<a href="/research/{x["slug"]}/">{e(x["title"])}</a>' for x in later)
                   + '</small>') if later else ''
        lis.append(f'<li id="c-{e(c.get("id") or "")}">{e(c.get("question") or "")} <span class="muted">With <a href="/research/{t["slug"]}/">{e(t["title"])}</a>.</span>{further}</li>')
    if not lis: return ''
    return ('<nav class="connections" aria-label="Possible connections"><h2>Possible connections (untested)</h2>'
            '<p class="muted">Links between this result and our earlier studies that no study has tested yet. Each is a question, not a finding; they feed our list of future studies.</p>'
            f'<ul>{"".join(lis)}</ul></nav>')

def addressed_by(slug, qid):
    """Published studies whose study.json "addresses" names this study's open question."""
    me = next((x for x in REG['studies'] if x['slug'] == slug), {'slug': slug})
    return [x for x in REG['studies'] if x.get('published') and x['slug'] != slug
            and any(isinstance(a, dict) and _match(a.get('study'), me) and a.get('question') == qid for a in study_json(x['slug']).get('addresses') or [])]

def open_questions_html(slug):
    e = html.escape
    lis = []
    for q in study_json(slug).get('open_questions') or []:
        later = addressed_by(slug, q['id'])
        further = ('<br><small class="further">Further studied in: ' + ', '.join(f'<a href="/research/{x["slug"]}/">{e(x["title"])}</a>' for x in later)
                   + '</small>') if later else ''
        lis.append(f'<li id="q-{e(q["id"])}">{e(q["text"])}{further}</li>')
    return '<ul>' + ''.join(lis) + '</ul>' if lis else ''

def add_next_questions(dest, slug):
    """Fills the study's <!-- next-questions --> ... <!-- /next-questions --> span from study.json open_questions:
    stable ids (#q-<id>) and, once a later study addresses one, 'Further studied in' under it."""
    f = os.path.join(dest, 'index.html')
    if not os.path.isfile(f): return
    doc = open(f, encoding='utf-8').read()
    body = open_questions_html(slug)
    if body and '<!-- next-questions -->' in doc and '<!-- /next-questions -->' in doc:
        a = doc.index('<!-- next-questions -->'); z = doc.index('<!-- /next-questions -->') + len('<!-- /next-questions -->')
        open(f, 'w', encoding='utf-8').write(doc[:a] + body + doc[z:])

MEASURES = json.load(open(os.path.join(ROOT, 'measures.json'), encoding='utf-8')) if os.path.isfile(os.path.join(ROOT, 'measures.json')) else {'measures': []}

EXTERNAL = json.load(open(os.path.join(ROOT, 'external.json'), encoding='utf-8')) if os.path.isfile(os.path.join(ROOT, 'external.json')) else {'entries': []}
EXTERNAL_LABELS = {'replication': 'Independent replication', 'failed_replication': 'Replication that did not reproduce the result',
                   'data_use': 'Uses our data', 'measure_use': 'Uses our measure', 'extension': 'Extends the result',
                   'challenge': 'Challenge', 'contradiction': 'Contradictory finding', 'correction': 'Led to a correction', 'citation': 'Cites the study'}

def external_for(slug):
    return [x for x in EXTERNAL.get('entries') or [] if x.get('study') == slug and x.get('status') in ('verified', 'answered')]

def external_errors():
    """build.py --check: the register's entries are well formed (no traffic or download entries)."""
    bad, slugs = [], {x['slug'] for x in REG['studies']}
    for n, x in enumerate(EXTERNAL.get('entries') or []):
        w = f'external.json entry {n + 1}'
        if x.get('study') not in slugs: bad.append(f'{w}: unknown study {x.get("study")!r}')
        if x.get('kind') not in EXTERNAL.get('kinds', []): bad.append(f'{w}: kind must be one of {EXTERNAL.get("kinds")}')
        if x.get('evidence') not in EXTERNAL.get('evidence_levels', []): bad.append(f'{w}: evidence must be one of {EXTERNAL.get("evidence_levels")}')
        if x.get('status') not in ('verified', 'answered'): bad.append(f'{w}: status must be verified or answered (add an entry only after reading the work)')
        if not str((x.get('work') or {}).get('url', '')).startswith('https://'): bad.append(f'{w}: work.url (https) is required')
        if not (x.get('work') or {}).get('title'): bad.append(f'{w}: work.title is required')
    return bad

def depends_on(sj):
    """What a study builds on (founder decision, December 11, 2026): study.json "depends_on" [{kind: measure | dataset |
    finding, id, study, note}] plus every shared measure it lists in "measures" (a measure dependency on the study that
    introduced it, measures.json introduced_by). Returns [(kind, id, study slug or None, note)]."""
    out = []
    for mid in sj.get('measures') or []:
        m = next((m for m in MEASURES['measures'] if m['id'] == mid), {})
        out.append(('measure', mid, m.get('introduced_by'), ''))
    for d in sj.get('depends_on') or []:
        if isinstance(d, dict) and d.get('kind') in ('measure', 'dataset', 'finding'):
            if d['kind'] == 'measure' and any(o[1] == d.get('id') for o in out): continue
            t = next((x for x in REG['studies'] if _match(d.get('study'), x)), None)
            out.append((d['kind'], d.get('id'), t['slug'] if t else d.get('study'), d.get('note', '')))
    return out

def used_by_counts():
    """How many other published studies depend on each study's measures, datasets or findings (foundational research)."""
    pub = [x for x in REG['studies'] if x.get('published')]
    c = {}
    for x in pub:
        for kind, did, src, _ in depends_on(study_json(x['slug'])):
            if src and src != x['slug']:
                c.setdefault(src, set()).add(x['slug'])
    return {k: sorted(v) for k, v in c.items()}

def measure_users(mid):
    return [x for x in REG['studies'] if x.get('published') and mid in (study_json(x['slug']).get('measures') or [])]

def measures_body():
    """/methods/measures/: one public list of the measures our studies use, with stable ids and versioned definitions."""
    e = html.escape
    out = ['<h1>Measures</h1><p><b>In short:</b> this page holds the exact, technical definition of each thing our studies count, for people who want to check or reuse a number. '
           'For the same words in plain language, use the <a href="/glossary/">glossary</a>.</p>'
           '<p class="lede">Here is every measure our studies use, with its name and definition. Old definitions stay listed when new ones replace them.</p>'
           '<p>Plain-language versions, with how to cite each one: <a href="/glossary/">Glossary</a>.</p>']
    for m in MEASURES['measures']:
        users = measure_users(m['id'])
        vers = m['versions']; cur = vers[-1]
        out.append(f'<h2 id="{e(m["id"])}">{e(m["name"])}</h2><p class="muted"><code>{e(m["id"])}</code> · version {e(cur["version"])}, {long_date(cur["date"])} · {e(m.get("unit", ""))}</p>'
                   f'<p>{e(cur["definition"])}</p>' + measure_details(m, cur) + (f'<p class="muted">{e(m["note"])}</p>' if m.get('note') else '')
                   + (f'<p class="muted">Why it changed: {e(cur["reason"])} Both series: ' + ', '.join(f'<a href="{e(u)}">{e(u.rsplit("/", 1)[-1] or u)}</a>' for u in cur.get('series') or []) + '</p>' if len(vers) > 1 and cur.get('reason') else '')
                   + ''.join(f'<p class="muted">Earlier version {e(v["version"])} ({long_date(v["date"])}): {e(v["definition"])}</p>' for v in vers[:-1])
                   + ('<p>Used in: ' + ', '.join(f'<a href="/research/{x["slug"]}/">{e(x["title"])}</a>' for x in users) + '</p>' if users else ''))
    return ''.join(out)

def measures_json():
    """/methods/measures/measures.json: the measures that published studies use, as data (for the MCP research server
    and other tools). Measures used only by unpublished studies are left out until a study using them is published."""
    out = []
    for m in MEASURES['measures']:
        users = measure_users(m['id'])
        if not users: continue
        intro = next((x for x in REG['studies'] if x['slug'] == m.get('introduced_by') and x.get('published')), None)
        out.append({'id': m['id'], 'name': m['name'], 'unit': m.get('unit'), 'url': f'{S["base_url"]}/methods/measures/#{m["id"]}',
                    'current': {k: v for k, v in m['versions'][-1].items() if k not in ('sha256', 'spec_sha256')},
                    'earlier': [{k: v for k, v in x.items() if k not in ('sha256', 'spec_sha256')} for x in m['versions'][:-1]],
                    'coverage': m.get('coverage'), 'limitations': m.get('limitations'), 'sensitivities': m.get('sensitivities') or [],
                    'alternatives': m.get('alternatives') or [],
                    'introducedBy': {'title': intro['title'], 'url': f'{S["base_url"]}/research/{intro["slug"]}/'} if intro else None,
                    'usedBy': [{'title': x['title'], 'url': f'{S["base_url"]}/research/{x["slug"]}/'} for x in users]})
    return {'name': f'{S["name"]}: measures', 'url': f'{S["base_url"]}/methods/measures/', 'license': 'https://creativecommons.org/licenses/by/4.0/',
            'note': 'Shared measure definitions used by published studies. A changed definition is a new dated version; earlier versions stay listed.',
            'measures': out}

MEASURE_FIELDS = (('formula', 'Formula'), ('denominator', 'Denominator'), ('coverage', 'Coverage'), ('limitations', 'Limitations'))

def measure_details(m, cur):
    """Registry fields (founder decision, December 11, 2026): formula and denominator belong to a version (a change is a
    new version); coverage, limitations, known sensitivities and alternative definitions belong to the measure and can
    grow as studies learn more about it."""
    e = html.escape
    rows = [(lab, cur.get(k) or m.get(k)) for k, lab in MEASURE_FIELDS]
    out = ''.join(f'<p class="muted"><b>{lab}:</b> {e(USD.rewrite(v))}</p>' for lab, v in rows if v)
    if m.get('sensitivities'): out += '<p class="muted"><b>Known sensitivities:</b></p><ul class="muted">' + ''.join(f'<li>{e(x)}</li>' for x in m['sensitivities']) + '</ul>'
    if m.get('alternatives'): out += '<p class="muted"><b>Alternative definitions:</b></p><ul class="muted">' + ''.join(f'<li>{e(x)}</li>' for x in m['alternatives']) + '</ul>'
    intro = next((x for x in REG['studies'] if x['slug'] == m.get('introduced_by')), None)
    if intro and intro.get('published'): out += f'<p class="muted"><b>Introduced by:</b> <a href="/research/{intro["slug"]}/">{e(intro["title"])}</a></p>'
    return out

def measures_errors():
    import hashlib as _h
    bad, seen = [], set()
    for m in MEASURES['measures']:
        if m['id'] in seen: bad.append(f'measures.json: duplicate id {m["id"]}')
        seen.add(m['id'])
        for n, v in enumerate(m.get('versions') or []):
            if n and not (v.get('reason') and v.get('series')):
                bad.append(f'measures.json: {m["id"]} version {v["version"]} needs "reason" and "series" (links to both the earlier and the new series)')
            if v.get('formula') or v.get('denominator'):
                spec = _h.sha256(json.dumps([v.get('formula'), v.get('denominator')], ensure_ascii=False).encode()).hexdigest()
                if spec != v.get('spec_sha256'):
                    bad.append(f'measures.json: {m["id"]} version {v["version"]} formula/denominator do not match spec_sha256 (add a new version; never edit one)')
            for k in ('coverage', 'limitations'):
                if not (m.get(k)): bad.append(f'measures.json: {m["id"]} has no "{k}"')
            if not m.get('introduced_by'): bad.append(f'measures.json: {m["id"]} has no "introduced_by" (the study that first used it)')
            if _h.sha256(v['definition'].encode()).hexdigest() != v.get('sha256'):
                bad.append(f'measures.json: {m["id"]} version {v["version"]} definition does not match its sha256 (add a new version; never edit one)')
    return bad

def archive_links(entry):
    """Independent copies, saved at publication by tools/archive.py (Internet Archive, Software Heritage)."""
    b = S['base_url']; url = f'{b}/research/{entry["slug"]}/'
    zip_url = REUSE.download_url(S, entry, study_json(entry['slug']))
    repo = 'https://github.com/' + S.get('repo', 'theeconomicnode/theeconomicnode')
    # /web/<url> opens the newest capture directly (the /web/*/ form is a capture calendar, which reads like a search page)
    return [('This page, on the Internet Archive', f'https://web.archive.org/web/{url}'),
            *([('The data download, on the Internet Archive', f'https://web.archive.org/web/{zip_url}')] if REUSE.download_files(ROOT, entry['slug']) else []),
            ('The code and data repository, on Software Heritage', f'https://archive.softwareheritage.org/browse/origin/?origin_url={repo}')]

def literature_block(entry):
    """The literature standard (founder, Dec 13, 2026), drawn from study.json and placed at the end of "What this adds to
    earlier work" in the methods section: each source read and assessed, compared on data, period, method and findings
    (prior_work[].data/.period/.method/.finding/.comparison), how the search was done (literature_search: date, where,
    terms) and relevant work not included because its full text was unavailable (literature_search.not_included: never
    cited or relied on). Shown only once a study records them. English-only, so it adds no translation segments."""
    e = html.escape; sj = study_json(entry['slug'])
    rows = [p for p in sj.get('prior_work') or [] if p.get('comparison')]
    ls = sj.get('literature_search') or {}
    if not rows and not ls: return ''
    out = '<!--en-only--><div class="lit-std">'
    if rows:
        def cite(p):
            c = e(p['citation']); c = f'<a href="{e(p["url"])}">{c}</a>' if p.get('url') else c
            return c + (f'<br><small>Read: {e(p["how"])}</small>' if p.get('how') else '')
        out += ('<p><b>Each source compared.</b> Only the sources below are relied on. Each was read and assessed; under each name we say how '
                'it was read.</p>'
                '<div class="tblwrap" tabindex="0"><table><thead><tr><th>Source</th><th>Data and period</th><th>What it found</th><th>How this study compares</th></tr></thead><tbody>'
                + ''.join(f'<tr><td>{cite(p)}</td><td>{e(p.get("data", ""))}{(" · " + e(p["period"])) if p.get("period") else ""}</td>'
                          f'<td>{e(p.get("finding", ""))}</td><td>{e(p["comparison"])}</td></tr>' for p in rows) + '</tbody></table></div>')
    if ls:
        where = ', '.join(ls.get('where') or []); terms = '; '.join(f'"{t}"' for t in ls.get('terms') or [])
        out += (f'<p><b>How we searched.</b> {e(where)}' + (f', with the terms {e(terms)}' if terms else '')
                + (f', last on {long_date(ls["date"])}' if ls.get('date') else '') + '. A search record shows what we looked for; it is not '
                'proof that nothing comparable exists, and this list is not a complete review of the literature.</p>')
        ni = ls.get('not_included') or []
        if ni:
            out += ('<p><b>Relevant work not included.</b> We found these but could not obtain their full text, so they are not cited '
                    'or relied on here: ' + '; '.join(e(x['citation']) for x in ni) + '.</p>')
    return out + '</div><!--/en-only-->'

def robustness_block(entry):
    """Release check 25 (founder decision, Dec 13, 2026): "What survives the alternatives", a table of every finding against
    the reasonable alternatives tried (study.json robustness), shown in "Methods and full results" just before "What this
    adds to earlier work". English-only, so it adds no translation segments."""
    e = html.escape; sj = study_json(entry['slug']); rb = sj.get('robustness') or []
    if not rb: return ''
    text = {f.get('id'): f.get('text', '') for f in sj.get('findings') or [] if isinstance(f, dict)}
    mark = {'holds': 'Holds', 'weakens': 'Weakens', 'fails': 'Does not hold', 'not tested': 'Not tested'}
    rows = ''.join(f'<tr><td>{e(text.get(r.get("finding"), "") or r.get("finding", ""))}</td>'
                   f'<td>{e(r.get("alternative", ""))}</td><td>{e(mark.get(r.get("result"), r.get("result", "")))}</td><td>{e(plain_codes(r.get("note", "")))}</td></tr>' for r in rb)
    return ('<!--en-only--><h3 id="what-survives">What survives the alternatives</h3><p>Each finding against the other reasonable '
            'choices we could have made, and whether it still holds under them. A finding that weakens or does not hold under '
            'a reasonable alternative is reported here even when that weakens the headline.</p><div class="tblwrap" tabindex="0"><table>'
            '<thead><tr><th>Finding</th><th>Alternative</th><th>Result</th><th>What it showed</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><!--/en-only-->')

def add_robustness_block(entry, dest):
    f = os.path.join(dest, 'index.html')
    if not os.path.isfile(f): return
    block = robustness_block(entry)
    if not block: return
    doc = open(f, encoding='utf-8').read(); h = doc.find('<h3>What this adds to earlier work</h3>')
    if h < 0: return
    open(f, 'w', encoding='utf-8').write(doc[:h] + block + doc[h:])

def add_literature_block(entry, dest):
    f = os.path.join(dest, 'index.html')
    if not os.path.isfile(f): return
    block = literature_block(entry)
    if not block: return
    doc = open(f, encoding='utf-8').read(); h = doc.find('<h3>What this adds to earlier work</h3>')
    if h < 0: h = doc.find('What this adds to earlier work</h3>')
    if h < 0: return
    nxt = [i for i in (doc.find('<h3', h + 10), doc.find('</details>', h)) if i > 0]
    if not nxt: return
    i = min(nxt); open(f, 'w', encoding='utf-8').write(doc[:i] + block + doc[i:])

def layer3_extra(entry):
    e = html.escape; sj = study_json(entry['slug'])
    ms = [m for mid in sj.get('measures') or [] for m in MEASURES['measures'] if m['id'] == mid]
    out = ''
    if ms:
        out += ('<h3 id="measures-used">Measures used</h3><p>Shared definitions, listed with every study that uses them on our '
                '<a href="/methods/measures/">measures page</a>.</p><ul>'
                + ''.join(f'<li><a href="/methods/measures/#{e(m["id"])}">{e(m["name"])}</a> <span class="muted">(version {e(m["versions"][-1]["version"])})</span></li>' for m in ms) + '</ul>')
    ext = external_for(entry['slug'])
    if ext:
        out += ('<h3 id="outside-use">Outside use of this study</h3><p>Independent work that uses, reproduces, extends or challenges this study, '
                'listed once we have read it. Downloads and page views are not counted here.</p><ul>'
                + ''.join(f'<li><b>{e(EXTERNAL_LABELS.get(o["kind"], o["kind"]))}:</b> <a href="{e(o["work"]["url"])}">{e(o["work"]["title"])}</a>'
                          + (f' ({e(str(o["work"]["year"]))})' if o['work'].get('year') else '') + (f'. {e(o["outcome"])}' if o.get('outcome') else '') + '</li>' for o in ext) + '</ul>')
    out += revision_log(entry)
    # Beside the signed files (founder decision, Dec 13, 2026). English-only: no new segments for the translations.
    if os.path.isfile(os.path.join(ROOT, 'studies', entry['slug'], 'SHA256SUMS.sig')):
        out += ('<!--en-only--><h3 id="signed-files">Signed files</h3><p>Every file in this study\'s package is listed with its '
                f'fingerprint in <a href="/research/{entry["slug"]}/SHA256SUMS">SHA256SUMS</a>, signed by The Economic Node. '
                '<a href="/verify/">How to check a file came from us</a>.</p><!--/en-only-->')
    data_dir = os.path.join(ROOT, 'studies', entry['slug'], 'data')
    if os.path.isdir(data_dir) and any(f.endswith('.csv') for f in os.listdir(data_dir)):
        # The Python data package (founder, Dec 15, 2026: subtle, beside the data). English-only: no translation segments.
        out += (f'<!--en-only--><p class="muted" id="python-package">In Python: <code>pip install theeconomicnode</code>, then '
                f'<code>theeconomicnode.load("{e(entry["slug"])}")</code> (<a href="https://pypi.org/project/theeconomicnode/">package</a>).</p><!--/en-only-->')
    out += ('<h3 id="archives">Independent copies</h3><p>At publication, the page, its data and its code are saved to independent public archives, '
            'so they stay available even if this site does not.</p><ul>' + ''.join(f'<li><a href="{u}">{e(t)}</a></li>' for t, u in archive_links(entry)) + '</ul>')
    return out

def plain_codes(t):
    """Internal finding codes (F3, N1) are never shown to readers (founder, Dec 18, 2026)."""
    t = re.sub(r' \((?:[FNI]\d+(?:[,;] ?)?)+\)', '', t)
    return re.sub(r'\b(under|in) [FNI]\d+\b', r'\1 the matching finding', t)

def findings_block(entry):
    """Layer 2: each main conclusion with its stable id (#finding-<id>), its evidence type and its current status."""
    e = html.escape; kinds = S.get('finding_kinds') or {}; sts = S.get('finding_statuses') or {}
    fs = REUSE.finding_statuses(ROOT, REG, entry['slug'])
    if not fs: return ''
    rows = []
    for n, f in enumerate(fs, 1):
        by = (' (' + ', '.join(f'{e(sts.get(x["status"], x["status"]).lower())} by <a href="/research/{x["slug"]}/">{e(x["title"])}</a>' for x in f['by']) + ')') if f['by'] else ''
        rows.append(f'<li id="finding-{e(f["id"])}"><span class="fmeta"><a href="#finding-{e(f["id"])}">Finding {n}</a> · {e(kinds.get(f.get("kind"), ""))} · '
                    f'<b>{e(sts.get(f["status"], f["status"]))}</b>{by}</span><br>{e(f["text"])}</li>')
    return ('<h3 id="findings">Findings and their status</h3><p>Each main conclusion has a permanent id, so it can be cited and tracked. '
            'The type says what kind of claim it is: an observation counts what the chain shows, a classification sorts results by rules '
            'set in advance, an inference reaches beyond the counted data with a statistical check, and an interpretation reads what the '
            'pattern means. The status changes only when later evidence replicates, qualifies or contradicts a finding; this report is never rewritten.</p>'
            '<ul class="findings">' + ''.join(rows) + '</ul>')

def add_findings(entry, dest):
    """Inserts the findings table in layer 2, right after "What the research outcome means"."""
    f = os.path.join(dest, 'index.html')
    if not os.path.isfile(f): return
    doc = open(f, encoding='utf-8').read(); block = findings_block(entry)
    o = doc.find('id="outcome"')
    if not block or o < 0: return
    i = doc.find('<h3', o + 10)
    if i < 0: return
    open(f, 'w', encoding='utf-8').write(doc[:i] + block + doc[i:])

def revision_log(entry):
    e = html.escape; log = study_json(entry['slug']).get('changelog') or []
    if not log: return ''
    rows = ''.join(f'<tr><td>{long_date(c["date"])}</td><td>{e(str(c.get("version", "")))}</td><td>{e(CHANGE_TYPE_LABEL.get(c.get("type") or "revision", (c.get("type") or "revision").capitalize()))}</td>'
                   f'<td>{e(c["text"])}' + (f' <span class="muted">Why: {e(c["why"])}</span>' if c.get('why') else '') + '</td>'
                   f'<td>{"Yes" if c.get("affects_conclusion") else "No"}' + (f'. {e(c["affects"])}' if c.get('affects') else '') + '</td></tr>' for c in log)
    un = updated_note(study_json(entry['slug']), entry.get('date'))
    # latest finding / number / chart / interpretation / literature change, as logged material only (founder, Dec 17, 2026:
    # not a box at the top of the page); kept in English in every language so a new one never takes a translation offline
    latest = (f'<!--tr-keep:inline--><p class="muted"><b>Latest substantive update, {month_year(un[0])}:</b> {e(un[1])}</p><!--/tr-keep-->' if un else '')
    return ('<h3 id="revisions">Revision log</h3><p>Every change to this study after publication, with the reason and whether it affects the conclusion. '
            'All corrections across our research are listed on the <a href="/corrections/">corrections page</a>.</p>' + latest +
            # the table itself is kept in English in every language (founder, Dec 19, 2026: a revision-log row must not
            # take translations offline); the heading and the sentence above it are translated as usual
            '<!--tr-keep--><div class="tblwrap" tabindex="0"><table><thead><tr><th>Date</th><th>Version</th><th>Type</th><th>What changed</th><th>Affects the conclusion?</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><!--/tr-keep-->')

# Accuracy PR (credibility audit M5, Dec 13, 2026): a change made before a study was first published is shown as such,
# never read as a correction to a published finding.
CHANGE_TYPE_LABEL = {'pre-publication': 'Before first publication'}

def change_label(c, first):
    """Type label for one changelog entry; a study's first release reads "First publication", never "Revision"."""
    if first: return 'First publication'
    t = c.get('type') or 'revision'
    return CHANGE_TYPE_LABEL.get(t, t.capitalize())

def first_release(log):
    """Index of the changelog entry that records the study's first publication (its text starts "First published"),
    else None."""
    for k, c in sorted(enumerate(log), key=lambda kc: kc[1].get('date', '')):
        if (c.get('text') or '').lower().startswith('first published'): return k
    return None

def last_revised(sj, published):
    """The latest dated change to a published study after its publication day, from its changelog (the record the
    corrections page shows), or None. Shown on the study page instead of a hand-written date."""
    log = sj.get('changelog') or []; fr = first_release(log)
    dates = [c.get('date', '') for k, c in enumerate(log) if k != fr and (c.get('type') or '') != 'pre-publication']
    d = max(dates, default='')
    return d if d and published and d > published else None

UPDATED_MAX = 140  # characters: the note is one short line

def updated_note(sj, published):
    """(date, text) of the study's "Updated" note, or None. Taken from the latest changelog entry after the first
    publication that carries an `updated` line (founder, Dec 17, 2026): one short plain sentence, written only when a
    finding, number, chart, interpretation or the literature changed (a new version or a correction), never for
    wording, presentation or link edits. No other data source: the changelog is the record the revision log shows."""
    log = sj.get('changelog') or []; fr = first_release(log)
    rows = [c for k, c in enumerate(log) if k != fr and c.get('updated') and c.get('date') and (c.get('type') or '') not in ('pre-publication', 'editorial')
            and published and c['date'] > published]
    if not rows: return None
    c = max(rows, key=lambda c: c['date']); t = c['updated'].strip()
    if len(t) > UPDATED_MAX: raise SystemExit(f'{sj.get("slug")}: changelog "updated" line is {len(t)} characters (limit {UPDATED_MAX}): {t!r}')
    return c['date'], t

def month_year(iso):
    d = dt.date.fromisoformat(iso); return f'{d:%B} {d.year}'

def corrections_body():
    """/corrections/: every correction and revision to published work, grouped by study (newest study first), each
    study's entries newest first; a study's first release is marked "First publication" (website audit, Dec 13, 2026).
    Each study is one collapsed section whose summary line gives the count, the latest date and how many changes
    affected a conclusion (founder, Dec 13, 2026: less wall of text, still obvious; no
    page-level total). A link to /corrections/#<slug> opens that study's section."""
    e = html.escape; parts = []; n_all = n_studies = n_aff = n_corr = n_ffix = 0; glance = []
    for s in sorted((x for x in REG['studies'] if x.get('published')), key=lambda x: x.get('date') or '', reverse=True):
        log = study_json(s['slug']).get('changelog') or []
        if not log: continue
        fr = first_release(log)
        changes = [c for k, c in enumerate(log) if k != fr]
        aff = sum(1 for c in changes if c.get('affects_conclusion'))
        n_all += len(changes); n_aff += aff; n_studies += 1 if changes else 0
        items = []; days = {}
        for k, c in sorted(enumerate(log), key=lambda kc: (kc[1].get('date', ''), kc[0]), reverse=True):
            label = change_label(c, k == fr)
            ptext, paff, matched = CORR_PLAIN.plain_entry(s['slug'], k, c)
            if not matched or CORR_PLAIN.leaks(ptext + ' ' + paff):
                print(f'WARNING: corrections page: {s["slug"]} changelog entry {k} ({c["date"]}) has no plain wording in tools/corrections_plain.py', file=sys.stderr)
            why = CORR_PLAIN.plain_why(c.get('why'))
            if why is None:
                print(f'WARNING: corrections page: {s["slug"]} changelog entry {k} has a "why" no rule in tools/corrections_plain.py recognises: {c.get("why")!r}', file=sys.stderr)
                why = ''
            ffix = (s['slug'], k) in CORR_PLAIN.FINDING_CORRECTED
            n_corr += label == 'Correction'; n_ffix += ffix
            if label == 'Correction': glance.append((c.get('date', ''), s['title'], s['slug'], k, ptext, ffix))
            li = (f'<li id="c-{e(s["slug"])}-{k}"><div class="cmeta"><b>{long_date(c["date"])}</b> · <span class="ctype">{e(label)}</span>'
                         + (' · <b class="caff">Finding sentence clarified</b>' if ffix else '')
                         + ('' if k == fr else ' · <b class="caff">Affects the conclusion</b>' if c.get('affects_conclusion') else ' · does not affect the conclusion') + '</div>'
                         f'<p>{e(ptext)}'
                         + (' No test result or verdict changed.' if label == 'Correction' and not paff and k != fr else f' {e(paff)}' if paff and k != fr and label == 'Correction' else '') + '</p>'
                         + (f'<p class="muted">Why: {e(why)}</p>' if why else '') + '</li>')
            days.setdefault(c.get('date', ''), []).append((label, li))
        for d, v in days.items():   # same-day entries fold into one line; every entry stays listed (founder, Dec 29, 2026)
            for _lab, _li in v: items.append(_li)   # listed one by one, newest first (founder, Dec 29, 2026: no same-day folding)
            continue
            cnt = {}
            for lab, _ in v: cnt[lab] = cnt.get(lab, 0) + 1
            tags = ', '.join(f'{n} {lab}' for lab, n in sorted(cnt.items(), key=lambda kv: ('Correction', 'Revision', 'Editorial').index(kv[0]) if kv[0] in ('Correction', 'Revision', 'Editorial') else 9))
            items.append(f'<li class="cday"><details class="cdetails"' + (' open' if 'Correction' in cnt else '') +
                         f'><summary><b>{long_date(d)}</b> · several changes' + (', including a correction' if 'Correction' in cnt else '') + '</summary><ul class="corrections">' + ''.join(li for _, li in v) + '</ul></details></li>')
        latest = max((c.get('date', '') for c in log), default='')
        summ = f'Latest change {long_date(latest)}' if changes else 'No changes since first publication'
        summ += f' · {aff} affect{"s" if aff == 1 else ""} the conclusion' if aff else ' · none affect the conclusion'
        parts.append(f'<details class="cstudy" id="{e(s["slug"])}"><summary><span class="ctitle">{e(s["title"])}</span>'
                     f'<span class="csum">{summ}</span></summary>'
                     f'<p class="clink"><a href="/research/{e(s["slug"])}/#revisions">Read the study</a></p>'
                     '<ul class="corrections">' + ''.join(items) + '</ul></details>')
    general = [c for c in (REG.get('corrections') or [])]
    if general:
        parts.append(f'<details class="cstudy" id="other"><summary><span class="ctitle">Other corrections</span><span class="csum">{len(general)}</span></summary>'
                     '<ul class="corrections">' + ''.join(
            f'<li><div class="cmeta"><b>{long_date(c["date"]) if c.get("date") else ""}</b> · <span class="ctype">Correction</span></div><p>{e(CORR_PLAIN._no_version(c["text"]))}</p></li>'
            for c in sorted(general, key=lambda c: c.get('date', ''), reverse=True)) + '</ul></details>')
    rest = n_all - n_corr
    if n_aff:
        lede = f'Every change we have made to a published study is listed here. {n_aff} of them altered a finding.'
    else:
        lede = ('Every change to a published study is listed here, newest first, with its date, what changed and why. '
                'Changes include corrections to errors or claims that went beyond what a study measured, as well as revisions and editorial improvements to wording, headlines, charts and presentation. '
                'Corrections are marked. No correction changed a test\'s outcome or reversed a study\'s published conclusion.')
    body = ('<h1>Corrections and revisions</h1>'
            f'<p class="lede">{e(lede)}</p>'
            '<p>Earlier versions stay online at their own addresses, and a correction never silently replaces a published number. '
            'Open a study to see its changes.</p>')
    css = ('<style>details.cstudy{border-top:1px solid var(--line);padding:4px 0}details.cstudy:last-of-type{border-bottom:1px solid var(--line)}'
           'details.cstudy>summary{cursor:pointer;padding:12px 0;list-style-position:outside}details.cstudy>summary .ctitle{display:block;font-weight:600;color:var(--acc)}'
           'details.cstudy>summary .csum{display:block;font-family:var(--sans);font-size:var(--t-small);color:var(--ink2);margin-top:2px}'
           '.clink{font-family:var(--sans);font-size:var(--t-small);margin:0 0 8px}.clink a{display:inline-block;padding:3px 0}ul.corrections{list-style:none;padding:0;margin:0 0 12px}'
           'ul.corrections li{margin:0;padding:10px 0;border-top:1px dashed var(--line)}ul.corrections li p{margin:4px 0 0}'
           '.cmeta{font-family:var(--sans);font-size:var(--t-small);color:var(--ink2)}.ctype{text-transform:none}.caff{color:var(--acc)}'
           '.ctotal{margin:16px 0 8px}li.cday{padding:0}details.cdetails{margin-left:0}details.cdetails>summary{cursor:pointer;padding:10px 0}details.cdetails ul.corrections{margin:0 0 4px 14px}</style>'
           '<script>(function(){function o(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var d=document.getElementById(h);'
           'if(!d)return;for(var a=d.parentElement;a;a=a.parentElement){if(a.tagName==="DETAILS")a.open=true;}if(d.tagName==="DETAILS")d.open=true;d.scrollIntoView();}addEventListener("hashchange",o);'
           'if(document.readyState!=="loading")o();else addEventListener("DOMContentLoaded",o);})();</script>')
    return css + body + (''.join(parts) if parts else '<p>None yet.</p>')

# A soft shadow at whichever edge of a horizontally scrolling table still hides columns (scroll shadows drawn with
# background-attachment: the covers move with the content, the shadows stay with the box). Mobile audit, Dec 19, 2026.
SCROLL_SHADOW_CSS = ('.tblwrap,details.layer table:not(.tblwrap table){background:'
                     'linear-gradient(to right,var(--bg) 30%,transparent),linear-gradient(to left,var(--bg) 30%,transparent) 100% 0,'
                     'radial-gradient(farthest-side at 0 50%,light-dark(rgba(0,0,0,.2),rgba(255,255,255,.22)),transparent),'
                     'radial-gradient(farthest-side at 100% 50%,light-dark(rgba(0,0,0,.2),rgba(255,255,255,.22)),transparent) 100% 0;'
                     'background-repeat:no-repeat;background-size:40px 100%,40px 100%,14px 100%,14px 100%;'
                     'background-attachment:local,local,scroll,scroll}')

BUILD_CSS = ('<style id="build-parts">'
             # Site UI/UX audit (Dec 13, 2026): header Subscribe link, five header links on one row at 390px, usable tap
             # heights for the use bar, per-chart controls and footer links, and long identifiers that wrap.
             '.site nav a.nav-sub{color:var(--acc)}@media (max-width:420px){.site nav{gap:8px;font-size:14.5px}}'
             # Who is talking, under a study headline (voice audit, Dec 20, 2026): quiet, smaller than the opening paragraph.
             '.standfirst{font-family:var(--sans,system-ui,sans-serif);font-size:15px;line-height:1.45;margin:0 0 14px;max-width:38em}'
             # Mobile audit (Dec 19, 2026): header links never break inside ("Start / here" at 360px), the Cite and Ask
             # your AI link-buttons keep their padding, citations wrap, and a table wider than the screen shows a shadow
             # at the edge that still has columns to scroll to.
             '.site nav{flex-wrap:wrap;row-gap:2px}.site nav a{white-space:nowrap}@media (max-width:374px){.site nav{gap:6px;font-size:14px}}'
             '@media (max-width:350px){.site nav{gap:4px;font-size:13px}}@media (max-width:330px){.site nav{gap:3px;font-size:12px}}'
             'details.cite-here pre{white-space:pre-wrap;overflow-wrap:anywhere}' + SCROLL_SHADOW_CSS +
             '.use-bar a:not(.cbtn){display:inline-block;padding:3px 0}details.embed-here>summary,details.cite-here>summary,'
             'details.ask-ai>summary{padding:3px 0}footer li a{display:inline-block;padding:3px 0}'
             'code,kbd,samp{overflow-wrap:anywhere}'
             '.challenge-line{margin:10px 0 0;font-size:var(--t-small);color:var(--ink2)}details.toc{margin:-8px 0 18px;font-size:var(--t-small)}details.toc summary{cursor:pointer;color:var(--acc);padding:3px 0}'
             'details.toc ol{margin:6px 0 0;padding-left:1.4em}details.toc li{margin:0;padding:4px 0;line-height:1.4}'
             '.tblwrap{overflow-x:auto;margin:1em 0}.tblwrap table{margin:0}'
             'code{overflow-wrap:anywhere}details.layer table:not(.tblwrap table){display:block;overflow-x:auto;max-width:100%}.related{margin:48px 0 0;padding-top:16px;border-top:1px solid var(--line);font-family:var(--sans)}'
             '.related h2{font-size:1.1rem;margin:0 0 8px}.related ul{margin:0;padding-left:1.1em}.related li{margin:6px 0;font-size:var(--t-small)}'
             '.related+.where-next,.connections+.where-next,.related+.connections{margin-top:24px}.next-q ul{margin-top:0}.further{color:var(--ink2)}.findings{list-style:none;padding:0}.findings li{margin:12px 0;padding-top:10px;border-top:1px solid var(--line)}.fmeta{font-family:var(--sans);font-size:var(--t-small);color:var(--ink2)}#technical-summary span{font-weight:400;color:var(--ink3);margin-left:6px;font-size:var(--t-small)}</style>')

def add_article_toc(dest):
    """Long studies: the article's section headings, collapsed inside the layers menu line (site UI/UX audit, founder
    decision Dec 13, 2026), so a reader can jump back to "What the blockchain can't tell us" or "Questions" without
    scrolling twenty screens. Gives each layer-1 <h2> an id where it has none. English-only (tools/translate MARK):
    translated pages keep the plain layers menu, so no new segments are created for translation."""
    f = os.path.join(dest, 'index.html')
    if not os.path.isfile(f): return
    doc = open(f, encoding='utf-8').read()
    m = re.search(r'<nav class="layers"[^>]*>.*?</nav>\n?', doc, re.S)
    end = doc.find('<details class="layer"')
    if not m or end < 0 or 'class="toc"' in doc: return
    # Only the article's own sections: stop before the parts build.py adds after it (related research, connections,
    # where next, the subscribe and support boxes).
    stops = [i for i in (doc.find(k, m.end()) for k in ('<nav class="related"', '<nav class="connections"', '<nav class="where-next"',
             '<aside', '<!--en-only-->')) if 0 <= i < end]
    stop = min(stops) if stops else end
    body = doc[m.end():stop]
    seen, items = set(), []
    def tag(h):
        attrs, text = h.group(1), h.group(2)
        plain = html.unescape(re.sub(r'<[^>]+>', '', text)).strip()
        hid = re.search(r'\bid="([^"]+)"', attrs)
        if hid: hid = hid.group(1)
        else:
            base = 's-' + (re.sub(r'[^a-z0-9]+', '-', plain.lower()).strip('-')[:48] or 'section'); hid = base; k = 2
            while hid in seen or f'id="{hid}"' in doc: hid = f'{base}-{k}'; k += 1
            attrs += f' id="{hid}"'
        seen.add(hid); items.append((hid, plain))
        return f'<h2{attrs}>{text}</h2>'
    body = re.sub(r'<h2([^>]*)>(.*?)</h2>', tag, body, flags=re.S)
    if len(items) < 6: return
    toc = ('<!--en-only--><details class="toc"><summary>Sections of the article</summary><ol>'
           + ''.join(f'<li><a href="#{html.escape(i)}">{html.escape(t)}</a></li>' for i, t in items) + '</ol></details><!--/en-only-->\n')
    doc = doc[:m.end()] + toc + body + doc[stop:]
    open(f, 'w', encoding='utf-8').write(doc)

def add_chart_labels(entry, dest):
    """Accessibility (live UI/UX check, Dec 13, 2026). Charts: an inline chart drawn as <svg role="img"> needs a text
    alternative. Where a study page's chart has none, use that chart's published alt text from study.json (the same
    text the PNG/SVG files carry), so screen readers announce what the chart shows."""
    f = os.path.join(dest, 'index.html')
    if not os.path.isfile(f): return
    sj = study_json(entry['slug'])
    alts = {c['figure']: c['alt'] for c in (sj.get('charts') or []) + [sj.get('key_chart') or {}] if c.get('figure') and c.get('alt')}
    doc = open(f, encoding='utf-8').read()
    def fig(m):
        alt = alts.get(m.group(2))
        if not alt: return m.group(0)
        return re.sub(r'<svg\b(?![^>]*\baria-label)([^>]*\brole="img")', lambda x: f'<svg aria-label="{html.escape(alt)}"' + x.group(1), m.group(0))
    new = re.sub(r'(<figure\b[^>]*\bid="([^"]+)"[^>]*>.*?</figure>)', fig, doc, flags=re.S)
    # Wide tables and code blocks scroll sideways on phones; keyboard users reach the scroll region only if it can take focus.
    new = re.sub(r'<(table|pre)\b(?![^>]*\btabindex)', r'<\1 tabindex="0"', new)
    if new != doc: open(f, 'w', encoding='utf-8').write(new)

def add_build_css(dest):
    """Study pages carry their own stylesheet; the parts build.py adds (related research, findings and revision tables,
    next questions) get their small style block here."""
    f = os.path.join(dest, 'index.html')
    if not os.path.isfile(f): return
    doc = open(f, encoding='utf-8').read()
    # Study pages carry their own header: give it the same Subscribe link as every other page (site UI/UX audit,
    # founder decision Dec 13, 2026). The header is outside <main>, so translations are unaffected.
    if 'class="nav-sub"' not in doc:
        # Start here replaces Contact in the header (Contact stays in the footer).
        doc = re.sub(r'<a href="[^"]*/contact/">Contact</a>', '', doc, count=1)
        doc = doc.replace('<nav aria-label="Main">', f'<nav aria-label="Main"><a href="{S["base_url"]}/reading-paths/">Start here</a>', 1)
        doc = re.sub(r'(<nav aria-label="Main">.*?)(</nav>)',
                     lambda m: m.group(1) + f'<a class="nav-sub" href="{S["base_url"]}/subscribe/">Subscribe</a>' + m.group(2),
                     doc, count=1, flags=re.S)
    if 'id="build-parts"' not in doc and '</head>' in doc:
        doc = doc.replace('</head>', BUILD_CSS.replace('</style>', EXPLORER.card_css(ROOT) + '</style>') + '</head>', 1)
    open(f, 'w', encoding='utf-8').write(doc)

def add_layer3_extra(entry, dest):
    """Appends measures used and independent copies at the end of layer 3 (<details class="layer" id="materials">)."""
    f = os.path.join(dest, 'index.html')
    if not os.path.isfile(f): return
    doc = open(f, encoding='utf-8').read()
    start = doc.find('<details class="layer" id="materials"')
    if start < 0: return
    depth, i = 0, start
    for m in re.finditer(r'<details\b|</details>', doc[start:]):
        depth += 1 if m.group(0) != '</details>' else -1
        if depth == 0:
            i = start + m.start(); break
    else:
        return
    open(f, 'w', encoding='utf-8').write(doc[:i] + layer3_extra(entry) + doc[i:])

def where_next(paths, slug):
    """The 'Where to go next' block (site.json where_next): only links to pages this build produces."""
    have = set(paths) | {f'/research/{s["slug"]}/' for s in REG['studies'] if s.get('published')}
    items = [e for e in (S.get('where_next') or {}).get('entries', [])
             if e['href'] in have and e['href'] != f'/research/{slug}/' and not (e.get('until') and e['until'] in have)]
    map_entry = next((e for e in items if e['href'] == EXPLORER.PATH), None)   # shown as a card with the map's picture, under the list
    items = [e for e in items if e is not map_entry]
    if not items:
        return ''
    lis = [('<!--en-only-->' if e.get('en_only') else '') + f'<li><b>{html.escape(e["lead"])}</b> <a href="{e["href"]}">{html.escape(e["text"])}</a></li>'
           + ('<!--/en-only-->' if e.get('en_only') else '') for e in items]
    other = path_neighbour(slug)
    if other:
        # A specific study to read, not only general pages (UX audit, founder decision Dec 19, 2026), after "Explore the
        # research" (order: founder, Dec 10, 2026). English-only: generated per study, so translated pages stay as reviewed.
        st, path = other
        lis.insert(1, f'<!--en-only--><li><b>Another study on this question.</b> <a href="/research/{st["slug"]}/">{html.escape(st["title"])}</a> '
                      f'<span class="muted">(reading path: <a href="/reading-paths/#{html.escape(path["id"])}">{html.escape(path["question"])}</a>)</span></li><!--/en-only-->')
    ans = QUESTIONS.entries(ROOT, REG).get(slug) if QUESTIONS.live() else None
    if ans and f'/questions/{QUESTIONS.slug_of(ans["id"])}/' in have:
        # Each study links to its own answer page, so answer pages are reached from the study and not only from the
        # question list (December 24, 2026: every answer page had one inbound link). One link per study, the question
        # in its approved wording, English-only like the line above.
        lis.insert(1, f'<!--en-only--><li><b>The short answer.</b> <a href="/questions/{html.escape(QUESTIONS.slug_of(ans["id"]))}/">{html.escape(ans["ask"])}</a></li><!--/en-only-->')
    map_card = EXPLORER.next_card(ROOT, S, relations_graph(), slug, map_entry) if map_entry else ''
    return f'<nav class="where-next" aria-label="Where to go next"><h2>Where to go next</h2><ul>{"".join(lis)}</ul>{map_card}</nav>'

def path_neighbour(slug):
    """(study, path): the published study listed after this one in its first reading path under its own big question
    (any other path after those; wrapping round to the start), counting the studies a path gains by itself
    (reading_paths.auto_steps). A study the page already links under "Related research" is offered only when the paths
    hold no other. None when the study is in no path, or alone in it."""
    pub = {x['slug']: x for x in REG['studies'] if x.get('published')}
    related = {t['slug'] for t, *_ in relations(study_json(slug)) + inverse_relations(slug)}
    paths = RPATHS.auto_steps(ROOT, RPATHS.load(ROOT).get('paths', []), pub)
    q, linked = topic_of(slug), None
    for p in sorted(paths, key=lambda p: p.get('group') != q):  # paths under the study's own big question first
        order = [x['study'] for x in p.get('steps', [])]
        if slug not in order: continue
        i = order.index(slug)
        for o in order[i + 1:] + order[:i]:
            if o not in pub or o == slug: continue
            if o not in related: return pub[o], p
            linked = linked or (pub[o], p)
    return linked

def _title(slug):
    return next((x['title'] for x in REG['studies'] if x['slug'] == slug), slug)

def add_where_next(dest, paths, slug):
    page_f = os.path.join(dest, 'index.html')
    if not os.path.isfile(page_f): return
    doc = open(page_f, encoding='utf-8').read()
    if '<!-- where-next -->' in doc:
        open(page_f, 'w', encoding='utf-8').write(doc.replace('<!-- where-next -->', related_block(slug) + connections_block(slug) + where_next(paths, slug) + follow_box(slug) + support_box(), 1))

def add_data_through(dest):
    box = data_through_box(dest)
    page_f = os.path.join(dest, 'index.html')
    if not box or not os.path.isfile(page_f): return
    doc = open(page_f, encoding='utf-8').read()
    for anchor in ('<!-- data-through -->', '</main>', '</body>'):
        if anchor in doc:
            doc = doc.replace(anchor, box + ('' if anchor.startswith('<!--') else anchor), 1); break
    open(page_f, 'w', encoding='utf-8').write(doc)

def add_press(entry, dest):
    """The study's reuse package, /research/<slug>/press.md (tools/corpus.py press())."""
    card = REUSE.finding_card(ROOT, S, entry, dest)  # embed/finding-v<version>.svg, static and versioned
    open(os.path.join(dest, 'press.md'), 'w', encoding='utf-8').write(CORPUS.press(ROOT, S, REG, entry, card))

def study_facts(entry):
    return REUSE.facts(ROOT, S, entry, CORPUS.study_record(ROOT, S, REG, entry))

def add_ai_context(entry, dest):
    """/research/<slug>/ai-context.md for "Ask your AI about this study" (tools/ai_context.py; founder, Dec 12, 2026:
    every published study). Built only from the published record: the facts file, the built English page and the
    published output files."""
    page_f = os.path.join(dest, 'index.html')
    if not os.path.isfile(page_f): return
    outs = os.path.join(ROOT, 'studies', entry['slug'], 'outputs')
    files = sorted(f'outputs/{f}' for f in os.listdir(outs) if f.endswith(('.md', '.csv', '.json'))) if os.path.isdir(outs) else []
    open(os.path.join(dest, AICTX.CONTEXT_NAME), 'w', encoding='utf-8').write(
        AICTX.context(S, study_facts(entry), study_json(entry['slug']), open(page_f, encoding='utf-8').read(), files))

def add_embeds(entry, dest):
    """Distribution features sit next to what they belong to (founder rule, December 10, 2026):
    - under each reusable chart, an "Embed this chart" control (copy embed code, copy image URL, download SVG, data and
      attribution), placed before the </figure> named by study.json chart "figure";
    - no central section at the end (founder decision, December 10, 2026: redundant with the per-chart controls);
    - a "Use this study" bar under the layers menu at the top: cite, data, reuse package.
    tools/corpus.py writes the files; check() fails a published study whose reusable chart has no control."""
    block, inline = CORPUS.embeds(ROOT, S, entry, dest)
    page_f = os.path.join(dest, 'index.html')
    if not os.path.isfile(page_f): return
    doc = open(page_f, encoding='utf-8').read()
    for fig, ctl in inline.items():
        m = re.search(r'<figure\b[^>]*\bid="' + re.escape(fig) + r'"[^>]*>.*?(</figure>)', doc, re.S)
        if m: doc = doc[:m.start(1)] + ctl + doc[m.start(1):]
    if block:
        for anchor in ('<!-- embed -->', '<!-- where-next -->', '</main>', '</body>'):
            if anchor in doc:
                doc = doc.replace(anchor, block + anchor, 1); break
    use = use_bar(entry, bool(block))
    m = re.search(r'<nav class="layers"[^>]*>.*?</nav>\n?', doc, re.S)
    if use and m: doc = doc[:m.end()] + use + doc[m.end():]
    more = use_more(entry)
    for anchor in ('<nav class="where-next"', '<aside class="follow-box"', '<details class="layer" id="evidence"'):
        if anchor in doc:
            i = doc.find(anchor)
            doc = doc[:i] + more + doc[i:]; break
    open(page_f, 'w', encoding='utf-8').write(doc)

def _use_parts(entry):
    e = html.escape; url = f'{S["base_url"]}/research/{entry["slug"]}/'
    rec = CORPUS.study_record(ROOT, S, REG, entry)
    data = [d['contentUrl'] for d in rec.get('dataset', [])]
    dl = (f'<a href="{e(REUSE.download_url(S, entry, study_json(entry["slug"])))}" download>Download the data</a>'
          + (f' <span class="muted">+{len(data) - 1} more in layer 3</span>' if len(data) > 1 else '')) if REUSE.download_files(ROOT, entry['slug']) else None
    return url, rec, dl, f'<a href="{url}press.md">Reuse package</a>'

def use_bar(entry, has_embeds):
    """The "Use this study" bar, shown twice (founder, Dec 12-13, 2026): before the article (here, short links) and
    after it (use_more, the same bar, where Cite and Ask your AI open in place). The top bar's Cite and Ask your AI
    links jump to the bottom bar and open them. Every link is to a published file (tools/corpus.py)."""
    url, rec, dl, reuse = _use_parts(entry)
    parts = ['<a href="#cite">Cite</a>'] + ([dl] if dl else []) + [reuse, '<a href="#ask-ai">Ask your AI</a>']
    return ('<!--tr--><div class="use-bar" data-audio="skip"><span class="label">Use this study</span> '
            + ' · '.join(parts) + '</div>' + CORPUS.EMBED_CSS + '<!--/tr-->\n')

def use_more(entry):
    """The same "Use this study" bar at the end of the article, before "Where to go next": Cite this study (formats)
    and Ask your AI (tools/ai_context.py) open in place."""
    e = html.escape
    url, rec, dl, reuse = _use_parts(entry)
    tc = REUSE.text_citations(S, entry, study_json(entry['slug']))
    cite = (f'<details class="cite-here" id="cite"><summary>Cite</summary><pre tabindex="0">{e(rec["citation"])}</pre>'
            + ''.join(f'<p class="muted" style="margin:6px 0 2px">{k}</p><pre tabindex="0">{e(v)}</pre>' for k, v in tc.items())
            + f'<button type="button" class="cbtn" data-copytext="{e(rec["citation"])}">Copy citation</button> '
            f'<a class="cbtn" href="{url}cite.bib" download>BibTeX</a> <a class="cbtn" href="{url}cite.ris" download>RIS (Zotero, Mendeley, EndNote)</a></details>')
    parts = [cite] + ([dl] if dl else []) + [reuse, AICTX.menu(S, study_facts(entry), label='Ask your AI')]
    # Where a reader who doubts a finding needs it (founder decision, Dec 13, 2026): the route to a published response.
    challenge = '<p class="challenge-line">Think a finding is wrong? <a href="/challenge/">Challenge it</a>, and the response is published.</p>'
    return ('<!--tr--><div class="use-bar use-end" data-audio="skip"><span class="label">Use this study</span> '
            + ' · '.join(parts) + challenge + '</div>' + CORPUS.COPY_SCRIPT + '<!--/tr-->\n')

def open_questions_items(pub):
    """Every next question (study.json open_questions) and possible connection a published study leaves, newest study
    first: (study entry, anchor, text, status, later studies). Connections are listed only where the study page shows
    them (to another published study), so every link has its anchor."""
    out = []
    for s in pub:
        sj = study_json(s['slug'])
        for q in sj.get('open_questions') or []:
            later = addressed_by(s['slug'], q['id'])
            out.append((s, f'q-{q["id"]}', q['text'], 'taken-up' if later else 'open', later))
        for c in sj.get('connections') or []:
            if not any(x.get('published') and _match(c.get('study'), x) and x['slug'] != s['slug'] for x in REG['studies']): continue
            later = addressed_by(s['slug'], c.get('id'))
            out.append((s, f'c-{c.get("id") or ""}', c.get('question') or '', 'taken-up' if later else 'connection', later))
    return out

OPENQ_STATUS = {'open': 'Open', 'connection': 'Untested connection', 'taken-up': 'Taken up by a later study'}

def open_questions_link(pub):
    """The research register's pointer to /research/open-questions/ (founder, December 18, 2026: the collapsed list
    had grown too long for the register, so it moved to its own page with filters)."""
    n = len(open_questions_items(pub))
    if not n: return ''
    return (f'<p class="openq-link"><a href="/research/open-questions/">Questions our studies leave open ({n})</a>: what each '
            'study could not answer, by topic and status, and where a later study takes one up.</p>')

def open_questions_body():
    """/research/open-questions/: every question our published studies leave open, grouped by study, with topic and
    status filters and a search box. Without the script every question is listed."""
    e = html.escape
    pub = sorted((s for s in REG['studies'] if s.get('published')), key=lambda s: s.get('date') or '', reverse=True)
    items = open_questions_items(pub)
    # topics: the big reader questions, short names on the buttons (one topic vocabulary, UX audit Dec 19, 2026)
    topics = [q for q in topic_questions() if any(topic_of(s['slug']) == q for s, *_ in items)]
    groups = []
    for s in pub:
        lis = []
        for st, anchor, text, status, later in (x for x in items if x[0]['slug'] == s['slug']):
            lab = ('Further studied in ' + ', '.join(f'<a href="/research/{x["slug"]}/">{e(x["title"])}</a>' for x in later)) if later else OPENQ_STATUS[status]
            lis.append(f'<li data-s="{status}" data-t="{e(text.lower())}"><a href="/research/{s["slug"]}/#{e(anchor)}">{e(text)}</a> '
                       f'<span class="oq-st oq-{status}">{lab}</span></li>')
        if not lis: continue
        q = topic_of(s['slug'])
        groups.append(f'<section class="oq-group" data-topic="{topic_id(q) if q else ""}"><h2><a href="/research/{s["slug"]}/">{e(s["title"])}</a></h2>'
                      f'<p class="muted small">{e(topic_label(q))} · published {e(long_date(s.get("date")) if s.get("date") else "")}</p><ul>{"".join(lis)}</ul></section>')
    counts = collections.Counter(st for *_, st, _ in items)
    tchips = ''.join(f'<button type="button" aria-pressed="false" data-k="{topic_id(t)}" title="{e(t)}">{e(topic_short(t))}</button>' for t in topics)
    schips = ''.join(f'<button type="button" aria-pressed="false" data-k="{k}">{e(v)} <b>{counts[k]}</b></button>' for k, v in OPENQ_STATUS.items() if counts[k])
    return ('<div class="oq">'
            '<h1>Questions our studies leave open</h1>'
            f'<p class="lede">Every study we publish ends with the questions it could not answer. There are {len(items)} so far.</p>'
            '<p class="small muted">Each is reviewed at publication and filed into our list of future research. When a later study '
            'takes one up, it is linked here and on the original study. An <b>untested connection</b> is a possible link between '
            'two of our studies: a question, not a finding.</p>'
            '<div class="finder" hidden><div class="tools"><input id="oq-q" type="search" placeholder="Search the questions" '
            'aria-label="Search the questions" autocomplete="off"></div>'
            f'<div class="chips" role="group" aria-labelledby="oq-tl"><span class="clab" id="oq-tl">Topic</span><button type="button" aria-pressed="true" data-k="">All</button>{tchips}</div>'
            f'<div class="chips" role="group" aria-labelledby="oq-sl" data-f="s"><span class="clab" id="oq-sl">Status</span><button type="button" aria-pressed="true" data-k="">All <b>{len(items)}</b></button>{schips}</div>'
            '<p class="count muted" aria-live="polite"></p></div>'
            + ''.join(groups) +
            '<p class="none muted">No question matches. <button type="button" class="oq-reset">Show all questions</button></p>'
            '<p class="muted small" style="margin-top:30px">Questions about Bitcoin\'s economy that we have not studied yet, and earlier work '
            'by others, are in the <a href="/research-index/">Bitcoin economics research index</a>. Studies under way are on the '
            '<a href="/releases/">research program</a> page.</p></div>' + OPENQ_JS)

OPENQ_JS = r'''<script>(function(){var R=document.querySelector('.oq');if(!R)return;
var q=R.querySelector('#oq-q'),bars=R.querySelectorAll('.chips'),G=[].slice.call(R.querySelectorAll('.oq-group')),
cnt=R.querySelector('.count'),F=R.querySelector('.finder'),none=R.querySelector('.none'),total=R.querySelectorAll('.oq-group li').length,t='',st='';
function run(){var w=q.value.trim().toLowerCase(),n=0;G.forEach(function(g){var m=0,tok=!t||g.dataset.topic===t;
[].slice.call(g.querySelectorAll('li')).forEach(function(li){var ok=tok&&(!st||li.dataset.s===st)&&(!w||li.dataset.t.indexOf(w)>-1);
li.hidden=!ok;if(ok)m++});g.hidden=!m;n+=m});cnt.textContent=n===total?'Showing all '+total+' questions':'Showing '+n+' of '+total+' questions';
none.style.display=n?'none':'block'}
[].forEach.call(bars,function(bar){var bs=[].slice.call(bar.querySelectorAll('button'));bs.forEach(function(b){b.addEventListener('click',function(){
bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});if(bar.dataset.f==='s')st=b.dataset.k;else t=b.dataset.k;run()})})});
R.querySelector('.oq-reset').addEventListener('click',function(){q.value='';t='';st='';[].forEach.call(bars,function(bar){
[].forEach.call(bar.querySelectorAll('button'),function(x,i){x.setAttribute('aria-pressed',i?'false':'true')})});run()});
function save(){var u=new URLSearchParams(location.search),w=q.value.trim();if(t)u.set('topic',t);else u.delete('topic');if(st)u.set('status',st);else u.delete('status');
if(w)u.set('q',w);else u.delete('q');var s=u.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:'')+location.hash)}
[].forEach.call(bars,function(bar){bar.addEventListener('click',save)});R.querySelector('.oq-reset').addEventListener('click',save);
(function(){var u=new URLSearchParams(location.search);[].forEach.call(bars,function(bar){var k=u.get(bar.dataset.f==='s'?'status':'topic'),bs=[].slice.call(bar.querySelectorAll('button')),
b=bs.filter(function(x){return k&&x.dataset.k===k})[0];if(!b)return;bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});if(bar.dataset.f==='s')st=k;else t=k});if(u.get('q'))q.value=u.get('q')})();
F.hidden=false;q.addEventListener('input',function(){run();save()});run()})()</script>'''

# Topic links from the homepage (/research/?topic=<topic>, a big question's short-name id such as "money"): a small
# script shows that topic's studies and a line to show them all. Older links name a territory
# (?topic=monetary-structure) and still work. Without the script, or with an unknown topic, every study is listed.
TOPIC_FILTER_NOTE = '<p class="topic-note" hidden></p>'
TOPIC_FILTER_JS = ('<script>(function(){var t=new URLSearchParams(location.search).get("topic");if(!t)return;'
                   'var li=document.querySelectorAll("ul.register>li"),n=0,name="";li.forEach(function(x){var d=x.dataset;'
                   'if(d.topic===t){n++;name=d.topicName}else if(d.territory===t){n++;name=d.territoryName}else x.hidden=true});var p=document.querySelector(".topic-note");'
                   'if(!n){li.forEach(function(x){x.hidden=false});return}p.innerHTML="";var b=document.createElement("b");b.textContent="Research register: ";'
                   'p.append(b,"showing studies on "+name+". ");'
                   'var a=document.createElement("a");a.href="/research/#findings";a.textContent="Show all studies";'
                   'a.onclick=function(ev){ev.preventDefault();li.forEach(function(x){x.hidden=false});p.hidden=true;'
                   'history.replaceState(null,"","/research/#findings")};p.append(a);p.hidden=false})()</script>')

def register_body():
    """The authoritative index of everything we publish. Posts, videos, emails and methods notes link back here."""
    # Newest publication first (site UI/UX audit, founder decision Dec 13, 2026); ordered by publication date, never by
    # study number.
    pub = sorted((s for s in REG['studies'] if s.get('published')), key=lambda s: s.get('date') or '', reverse=True)
    out = ['<h1>Research</h1>',
           '<p class="lede">We test what people say about Bitcoin\'s economy against its public record, and we credit the data and earlier work we use. Each study asks one plain question about money and answers it from that record. '
           'Pick whichever interests you; none needs the others. Newest first, and results that found nothing, or less than we expected, are listed too.</p>',
           '<!--en-only--><p class="muted"><a href="/track-record/">See how our research expectations turned out.</a></p><!--/en-only-->',
           '<!--en-only--><p>Start with a question in our <a href="/reading-paths/">reading paths</a>, or look up a term in '
           'the <a href="/glossary/">glossary</a>. Earlier research by others on these questions, with full credit and plain notes: the '
           '<a href="/research-index/">Bitcoin economics research index</a>.</p><!--/en-only-->',
           # the shared explore card appears with the explorer page, on the founder's go (EXPLORER.live; December 28, 2026)
           EXPLORER.card(ROOT, S, relations_graph(), len(pub)) if pub else '',
           '<h2 id="findings">Studies</h2>']
    if pub:
        # the list changes with every publication: its translations show it item by item (tools/translate/translation.py KEEP)
        out.append(TOPIC_FILTER_NOTE + '<!--tr-keep:list--><ul class="register">' + ''.join(register_item(s) for s in pub) + '</ul><!--/tr-keep-->' + TOPIC_FILTER_JS)
    else:
        out.append('<div class="note"><b>No studies published yet.</b> The first studies are going through their checks. '
                   'Each will appear here with its type, result (confirmed, narrower, null or inconclusive), version and permanent identifier.</div>')
    out.append('<p>This register is the authoritative index of everything we publish. Each study\'s own page carries its current '
               'version, and corrections are listed below.</p>'
               '<dl class="cats">' + ''.join(f'<div><dt>{badge(k)}</dt><dd>{html.escape(d)}</dd></div>' for k, (_, d) in CATS.items()) + '</dl>')
    out.append('<h2 id="methods-notes">Guides and methods notes</h2>'
               '<p>Guides show how to use what we publish; methods notes explain how we work. Neither reports findings, and both are listed apart from studies.</p>' + notes_list())
    out.append('<h2 id="standard">What each study includes</h2><p>The standard every empirical publication, study, must meet before it is listed here.</p><ul class="includes">'
               '<li><b>The question and a short answer,</b> with the result type, which says whether the test used data already explored or held-out data.</li>'
               '<li><b>Version and stable address.</b> Each version is dated and logged, and earlier versions stay online at their own addresses, unchanged; each study also has a permanent DOI.</li>'
               '<li><b>The method and its frozen protocol.</b> The tests and pass/fail rules, with the evidence of when they were fixed: a Bitcoin timestamp made before the run where we have one, otherwise our internal record, and the study says which.</li>'
               '<li><b>What the evidence cannot tell us:</b> definitions, limitations and what a result does not show.</li>'
               '<li><b>Data and code.</b> Aggregate datasets and the code that rebuilds every chart and table.</li>'
               '<li><b>Reviews and responses.</b> Every review, unedited, and our answer to each point.</li>'
               '<li><b>Corrections,</b> dated, on the study and on the corrections page.</li></ul>'
               '<p>Methods notes are not held to this list. They explain procedures rather than report findings, are checked against public sources and approved before release, and include a protocol, data or code only where the note itself says so.</p>')
    out.append('<h2 id="corrections">Corrections and revisions</h2>')
    # page_only entries (founder, Dec 20, 2026: the signing-key note) appear on /corrections/ only, not here or in the feed
    listed = [c for c in REG['corrections'] if not c.get('page_only')]
    if listed:
        # the dated entries live on /corrections/ only (founder, Dec 21, 2026: this list grew too long for the page)
        out.append('<p>Every correction and revision, with its reason and date, is on the <a href="/corrections/">corrections page</a>.</p>')
    else:
        out.append('<p>No corrections to published findings yet. Every revision, with its reason, including changes made before a study was '
                   'first published, is on the <a href="/corrections/">corrections page</a>.</p>')
    out.append('<p>Questions under investigation are listed by question and stage on the <a href="/releases/">research program</a> page. No result appears until a study is published. Our public protocol ledger lists the fingerprint of each published study\'s protocol, with its real dates and whether its Bitcoin timestamp came before or after the run.</p>')
    return '\n'.join(out)

MEDIA_KIT_CSS = ('<style>.mk-study{margin:0 0 30px;padding:0 0 22px;border-bottom:1px solid var(--line)}.mk-study h3{margin:0 0 6px}'
                 '.mk-key{font-family:var(--serif,inherit);font-size:1.6em;font-weight:600;margin:4px 0}.mk-charts{display:grid;'
                 'grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;margin:12px 0 0;padding:0;list-style:none}'
                 '.mk-charts li{border:1px solid var(--line);border-radius:10px;padding:10px;margin:0}.mk-charts img{display:block;width:100%;'
                 'height:auto;background:#fff;border-radius:6px}.mk-charts p{font-size:var(--t-small);margin:8px 0 4px}'
                 '.mk-acts{display:flex;flex-wrap:wrap;gap:4px 12px;font-size:var(--t-small)}.mk-study details{margin:10px 0 0;font-size:var(--t-small)}'
                 '.mk-study pre{white-space:pre-wrap}</style>')

# ---------- chart pages for image search (founder approval, December 16, 2026: idea 6 of the owned-channels list) ----------
# Study pages draw their charts as inline SVG, which image search does not index. Each reusable chart therefore also
# gets its own page, /charts/<study-slug>-<chart>/, with the chart as an ordinary image under a descriptive file name,
# its caption, alt text, "what it doesn't show" line, credit and license, and schema.org ImageObject markup with the
# license fields Google Images reads ("Licensable"). Generated from the published record only; nothing is written for it.

CHART_TITLES = (json.load(open(os.path.join(ROOT, 'content', 'chart-titles.json'), encoding='utf-8'))
                if os.path.isfile(os.path.join(ROOT, 'content', 'chart-titles.json')) else {})
CHART_IMAGES = []   # (source file, destination under dist/) copied once the study folders are built
IMAGE_SITEMAP = {}  # page URL -> [image URL] for the sitemap's image entries

def chart_short_title(c):
    """A short name for a chart from its caption: the part before the first colon or semicolon, else the first
    sentence, cut at a word boundary to about 70 characters."""
    cap = (c.get('caption') or c.get('alt') or '').strip()
    seg = re.split(r'(?<=[a-z0-9)])[:;]\s|\.\s', cap)[0].strip().rstrip('.')
    if len(seg) > 72:
        seg = seg[:72].rsplit(' ', 1)[0].rstrip(',;:') + '…'
    return seg

def chart_shown_title(st, c):
    """The one title a chart is shown under: the title drawn in its image, read from the published chart file, so the
    gallery, the chart page and the picture never carry different titles (founder approval, December 20, 2026, chart
    audit: readers who saw a stronger title beside a chart left believing more than the study shows). It is also the
    browser and search-result title (founder, December 20, 2026, remaining-pages audit: a second, measure-style search
    title drew fewer taps than the plain one, and four charts with no entry showed a caption cut mid-sentence). An entry
    in content/chart-titles.json is used only for a chart with no title drawn in it; then the start of the caption."""
    import standalone_check
    p = os.path.join(ROOT, 'studies', st['slug'], 'outputs', c.get('file') or '')
    drawn = ''
    if p.endswith('.svg') and os.path.isfile(p):
        drawn = standalone_check.drawn_title(open(p, encoding='utf-8').read())
    drawn = drawn[:1].upper() + drawn[1:]
    return drawn or CHART_TITLES.get(st['slug'], {}).get(CORPUS.chart_stem(c['file'])) or chart_short_title(c) or st['title']

def chart_entries():
    """[(study entry, study.json, chart, page slug, image file name, image source path, generated)] for every reusable chart
    of every published study. The page slug is the study slug plus the chart's file stem, so it never changes when a
    caption is reworded. The image is the study's chart card (cards/<stem>.png, with the credit drawn in) when there is
    one, else the embed SVG (also with the credit drawn in), which the build writes into the study folder."""
    out = []
    for st in REG['studies']:
        if not st.get('published'): continue
        sj = study_json(st['slug'])
        for c in CORPUS.embed_charts(sj):
            if not os.path.isfile(os.path.join(ROOT, 'studies', st['slug'], 'outputs', c['file'])): continue
            stem = CORPUS.chart_stem(c['file']); slug = f'{st["slug"]}-{stem}'
            png = os.path.join(ROOT, 'studies', st['slug'], 'cards', stem + '.png')
            if os.path.isfile(png):
                out.append((st, sj, c, slug, slug + '-chart.png', png, False))
            else:
                out.append((st, sj, c, slug, slug + '-chart.svg', os.path.join(DIST, 'research', st['slug'], 'embed', stem + '.svg'), True))
    return out

def png_size(path):
    try:
        with open(path, 'rb') as fh:
            head = fh.read(24)
        if head[:8] == b'\x89PNG\r\n\x1a\n':
            return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')
    except OSError:
        pass
    return None

def phone_chart_state(study_slug, c):
    """('ok' | 'missing' | 'stale' | 'none', path) for a chart's phone version. tools/cards/phone_charts.mjs records the
    SHA-256 of the chart's sources it photographed (phone_chart_source_hash) in cards/phone/sources.json, so a phone image made before the
    chart changed is never served (the desktop card is shown instead) and build.py --check says to remake it."""
    if not c.get('figure'): return 'none', None   # the tool photographs the study page's <figure>; none to photograph
    stem = CORPUS.chart_stem(c['file']); pdir = os.path.join(ROOT, 'studies', study_slug, 'cards', 'phone')
    png = os.path.join(pdir, stem + '.png')
    if not os.path.isfile(png): return 'missing', png
    try: made = json.load(open(os.path.join(pdir, 'sources.json'), encoding='utf-8')).get(stem)
    except (OSError, ValueError): made = None
    return ('ok' if made and made == phone_chart_source_hash(study_slug, c['file']) else 'stale'), png

def phone_chart_source_hash(study_slug, file):
    """SHA-256 of what a chart is drawn from: its outputs/ file and, when there is one, the CSV of the same name.
    tools/cards/phone_charts.mjs computes the same value when it photographs the chart."""
    h = hashlib.sha256()
    for f in (file, os.path.splitext(file)[0] + '.csv'):
        path = os.path.join(ROOT, 'studies', study_slug, 'outputs', f)
        if os.path.isfile(path): h.update(open(path, 'rb').read())
    return h.hexdigest()

def chart_phone_image(study_slug, c, page_slug):
    """(url, (width, height)) of the chart's phone version, or None. A chart card is a 1440px desktop picture whose
    lettering shrinks to 5-8px on a phone (mobile audit, December 19, 2026), so tools/cards/phone_charts.mjs photographs
    the chart as the study page draws it for a 390px screen into studies/<slug>/cards/phone/<stem>.png; chart pages and
    /charts/ show it below 600px wide. The card stays the link target, download and share image."""
    state, src = phone_chart_state(study_slug, c)
    if state != 'ok': return None
    name = f'{page_slug}-phone.png'
    CHART_IMAGES.append((src, os.path.join('charts', 'img', name)))
    return f'/charts/img/{name}', png_size(src)

def chart_picture(img, alt, size, phone, lazy=False):
    """The chart image, with its phone version (chart_phone_image) as a <picture> source below 600px wide."""
    e = html.escape
    tag = (f'<img src="{img}" alt="{e(alt)}"' + (' loading="lazy"' if lazy else '')
           + (f' width="{size[0]}" height="{size[1]}"' if size else '') + '>')
    if not phone: return tag
    url, psize = phone
    return (f'<picture><source media="(max-width:600px)" srcset="{url}"'
            + (f' width="{psize[0]}" height="{psize[1]}"' if psize else '') + f'>{tag}</picture>')

def chart_pages():
    """(meta, body) for each chart page and for the /charts/ index; records the images to copy and the sitemap entries."""
    e = html.escape; b = S['base_url']; pages = []; cards = []
    entries = chart_entries()
    # Each chart page lists the other charts of its study and carries the study's question and finding, so no chart page
    # is a near-empty template that Google treats as thin or orphaned (indexing audit, December 17, 2026).
    siblings = collections.defaultdict(list)
    for st, sj, c, slug, *_ in entries:
        siblings[st['slug']].append((slug, chart_shown_title(st, c)))
    for st, sj, c, slug, img_name, src, generated in entries:
        url = f'/charts/{slug}/'; img = f'/charts/img/{img_name}'; study = f'/research/{st["slug"]}/'
        title = chart_shown_title(st, c)   # the one title: beside the picture, in the gallery, in the browser tab and in search results
        search = title
        alt = c.get('alt') or c.get('caption') or title
        cap = c.get('caption') or ''
        qual = sj.get('does_not_show') or ''
        version = str(sj.get('version') or st.get('version') or '')
        period = sj.get('period') or st.get('date')
        credit = f'Source: The Economic Node, "{st["title"]}" ({USD.rewrite(str(period))}). CC BY 4.0'
        stem = CORPUS.chart_stem(c['file'])
        csv_name = os.path.splitext(c['file'])[0] + '.csv'
        data = f'{study}outputs/{csv_name}' if os.path.isfile(os.path.join(ROOT, 'studies', st['slug'], 'outputs', csv_name)) else f'{study}materials/#data'
        size = None if generated else png_size(src)
        CHART_IMAGES.append((src, os.path.join('charts', 'img', img_name)))
        phone = chart_phone_image(st['slug'], c, slug)
        IMAGE_SITEMAP[b + url] = [b + img]
        obj = {'@type': 'ImageObject', '@id': b + url + '#image', 'contentUrl': b + img, 'url': b + img, 'name': title,
               'caption': cap or title, 'description': alt, 'encodingFormat': 'image/png' if img_name.endswith('.png') else 'image/svg+xml',
               'license': LICENCE_URL, 'acquireLicensePage': f'{b}/licence/', 'creditText': credit,
               'copyrightNotice': f'{S["name"]}, CC BY 4.0', 'creator': {'@id': b + '/#org'}, 'copyrightHolder': {'@id': b + '/#org'},
               'datePublished': sj.get('updated') or st.get('date'), 'representativeOfPage': True, 'isAccessibleForFree': True,
               'isPartOf': {'@type': 'ScholarlyArticle', 'name': st['title'], 'url': b + study}, 'mainEntityOfPage': b + url}
        if size: obj['width'], obj['height'] = size
        body = CHART_CSS + (f'<p class="muted"><a href="/charts/">Charts</a> · from the study <a href="{study}">{e(st["title"])}</a></p>'
                f'<h1>{e(title)}</h1>'
                f'<figure class="chart-page"><a href="{img}">{chart_picture(img, alt, size, phone)}</a>'
                + (f'<figcaption>{e(cap)}</figcaption>' if cap else '') + '</figure>'
                + (f'<p><b>What it doesn\'t show.</b> {e(qual)}</p>' if qual else '')
                + f'<p>From <a href="{study}">{e(st["title"])}</a>'
                + (f'. <a href="{e(study + "#" + c["figure"])}">See this chart in the study</a>' if c.get('figure') else '') + '.</p>'
                + (f'<p><b>In words.</b> {e(alt)}</p>' if c.get('alt') and alt.strip() != cap.strip() else '')
                + ((f'<h2>The study behind this chart</h2>'
                    + (f'<p><b>{e(sj["reader_question"])}</b></p>' if sj.get('reader_question') else '')
                    + (f'<p>{e(sj["finding_sentence"])} <a href="{study}">Read the study</a>.</p>' if sj.get('finding_sentence') else ''))
                   if sj.get('reader_question') or sj.get('finding_sentence') else '')
                + (('<h2>More charts from this study</h2><ul>'
                    + ''.join(f'<li><a href="/charts/{o}/">{e(t)}</a></li>' for o, t in siblings[st['slug']] if o != slug) + '</ul>')
                   if len(siblings[st['slug']]) > 1 else '')
                + f'<h2>Use this chart</h2>'
                f'<p>Free to republish, in print or online, under <a href="{LICENCE_URL}">CC BY 4.0</a>. Keep the credit and link the study:</p>'
                f'<div class="note">{e(credit)}</div>'
                f'<p class="mk-acts"><a href="{img}" download>Download image (credit included)</a> · '
                f'<a href="{study}embed/{stem}.svg" download>SVG</a> · <a href="{study}embed/{stem}-embed.txt">Embed code</a> · '
                f'<a href="{data}">Chart data</a> · <a href="{study}press.md">Reuse package</a></p>')
        desc = cap or alt
        if len(desc) < 70: desc = f'{desc.rstrip(".")}. Chart from our study "{st["title"]}", free to reuse with credit.'
        desc = desc if len(desc) <= 158 else desc[:155].rsplit(' ', 1)[0].rstrip(',;:') + '…'
        # In full. A chart title is at most 80 characters (tools/standalone_check.py); a longer one, which that check
        # already reports, is cut at a word so that no booked release is stopped by a title (chart_pages_check warns).
        seo = search if len(search) <= 80 else search[:80].rsplit(' ', 1)[0].rstrip(',;:(') + '…'
        pages.append(({'title': title, 'seo_title': seo, 'path': url, 'nav': 'research', 'description': desc, 'image': img if not generated else S['og_image'],
                       'image_alt': alt[:420], 'image_width': size[0] if size else 1200, 'image_height': size[1] if size else 630,
                       'ld_extra': [obj], 'chart_page': True}, body))
        cards.append((st, url, img, title, alt, size, CORPUS.chart_stem(c['file']) == CORPUS.chart_stem((sj.get('key_chart') or {}).get('file') or ''), phone))
    if entries:
        # Organized the way Our World in Data organizes its charts (founder, Dec 16, 2026): grouped by topic (since Dec 19,
        # 2026 the big reader questions, the same topics as the register filter and Start here; UX audit), one key chart per
        # study in each topic with the rest behind "More from this study", and a topic filter (/charts/?topic=<topic>;
        # older ?topic=<territory> links still work). Every chart keeps its own page.
        def card(st, u, i, t, a, z, key, ph):
            return f'<li><a href="{u}">{chart_picture(i, a, z, ph, lazy=True)}<span>{e(t)}</span></a></li>'
        pub = sorted((s for s in REG['studies'] if s.get('published')), key=lambda s: s.get('date') or '', reverse=True)
        sections, chips = [], []
        for name in topic_questions():
            studies = [s for s in pub if topic_of(s['slug']) == name and any(c[0]['slug'] == s['slug'] for c in cards)]
            if not studies: continue
            tid = topic_id(name)
            legacy = ' '.join(sorted({territory_id(s.get('territory') or '') for s in studies}))
            n = sum(1 for c in cards if topic_of(c[0]['slug']) == name)
            chips.append(f'<a href="/charts/?topic={tid}#{tid}" data-chip="{tid}">{e(topic_label(name))} <span class="muted">({n})</span></a>')
            blocks = []
            for st in studies:
                mine = [c for c in cards if c[0]['slug'] == st['slug']]
                mine.sort(key=lambda c: not c[6])          # the study's key chart first
                first, rest = mine[0], mine[1:]
                more = (f'<details class="chart-more"><summary>More from this study ({len(rest)})</summary>'
                        f'<ul class="chart-grid">{"".join(card(*c) for c in rest)}</ul></details>') if rest else ''
                blocks.append(f'<div class="chart-study"><h3><a href="/research/{st["slug"]}/">{e(st["title"])}</a></h3>'
                              f'<ul class="chart-grid chart-key">{card(*first)}</ul>{more}</div>')
            sections.append(f'<section class="chart-topic" id="{tid}" data-topic="{tid}" data-legacy="{legacy}"><h2>{e(topic_label(name))}</h2>{"".join(blocks)}</section>')
        body = ('<h1>Charts</h1><p class="lede">Our Bitcoin charts, by topic. Each page explains one chart and gives its numbers. You can use any of them for free with credit.</p>'
                f'<p>All charts are free to republish under <a href="{LICENCE_URL}">CC BY 4.0</a> with credit to The Economic Node and a link to the study. '
                'Journalists: the <a href="/media-kit/">media kit</a> has the findings behind them and how to cite us.</p>'
                + chartbook_box() +
                f'<nav class="chart-topics" aria-label="Topics">{"".join(chips)}</nav><p class="chart-note" hidden></p>'
                + ''.join(sections) + CHART_FILTER_JS)
        pages.append(({'title': 'Charts', 'path': '/charts/', 'nav': 'research', 'seo_title': f'Bitcoin economy charts, free to use | {S["name"]}',
                       'description': 'Charts from our Bitcoin economics studies by topic, free to republish under CC BY 4.0, each with its caption, limits, data and credit.'},
                      CHART_CSS + body))
    return pages

# /charts/?topic=<topic>: show that topic only, with a line to show all (as the research page's filter does). An older
# ?topic=<territory> link shows the topics that territory's studies sit in.
CHART_FILTER_JS = ('<script>(function(){var t=new URLSearchParams(location.search).get("topic");if(!t)return;'
                   'var sec=[].slice.call(document.querySelectorAll("section.chart-topic")),hits=sec.filter(function(x){return x.dataset.topic===t});'
                   'if(!hits.length)hits=sec.filter(function(x){return (" "+x.dataset.legacy+" ").indexOf(" "+t+" ")>-1});'
                   'if(!hits.length)return;sec.forEach(function(x){x.hidden=hits.indexOf(x)<0});var p=document.querySelector(".chart-note");p.innerHTML="";'
                   'p.append("Showing charts on "+hits.map(function(x){return x.querySelector("h2").textContent}).join(" and ")+". ");var a=document.createElement("a");a.href="/charts/";'
                   'a.textContent="Show all topics";a.onclick=function(ev){ev.preventDefault();sec.forEach(function(x){x.hidden=false});p.hidden=true;'
                   'history.replaceState(null,"","/charts/")};p.append(a);p.hidden=false})()</script>')

CHART_CSS = ('<style>.chart-page{margin:16px 0}.chart-page picture,.chart-grid picture{display:block}.chart-page img{width:100%;height:auto;border:1px solid var(--rule,#ddd);background:#fff}'
             '.chart-page figcaption{margin-top:8px}.chart-grid{list-style:none;padding:0;display:grid;gap:20px;'
             'grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}.chart-grid img{width:100%;height:auto;border:1px solid var(--rule,#ddd);'
             'background:#fff}.chart-grid a span{display:block;margin-top:6px;font-weight:600}'
             '.chart-topics{display:flex;flex-wrap:wrap;gap:8px 16px;margin:18px 0}.chart-topic{margin-top:28px}'
             '.chart-study{margin:14px 0 22px}.chart-study h3{margin-bottom:8px}.chart-key{grid-template-columns:minmax(0,560px)}'
             '.chart-more>summary{cursor:pointer;margin:6px 0}</style>')

# ---------- monthly chartbook and release calendar (founder approval, December 16, 2026; tools/chartbook.py) ----------
# The chartbook: the key chart of every published study on one page, one edition a month (issued on the 1st, covering
# studies published up to the day before), each chart as its study published it, with its date, version and data
# period; tools/study_pdf.py prints each edition as a PDF. The release calendar: approved, booked releases from
# distribution/releases.toml, with an iCalendar file and an RSS feed. Both come from the published record only.

CHARTBOOK_CSS = ('<style>.cb-stamp{border-left:3px solid var(--btc,#c2571a);padding:4px 0 4px 12px;margin:14px 0}'
                 '.cb-item{margin:18px 0 34px;break-inside:avoid;page-break-inside:avoid}.cb-item h3{margin:0 0 4px}'
                 '.cb-q{margin:0 0 8px;color:var(--ink3,#59636e)}.cb-item figure{margin:10px 0}.cb-item img{width:100%;max-width:760px;height:auto;'
                 'border:1px solid var(--line,#d0d7de);background:#fff}.cb-item figcaption{margin-top:6px}.cb-meta{font-size:var(--t-small)}'
                 '.cb-box{margin:18px 0 22px;padding:14px 18px}.cb-box h2{margin:0 0 6px;font-size:1.2em}.cb-box p{margin:6px 0}.cb-new{font-size:var(--t-small);font-weight:600;color:var(--btc,#c2571a);margin-left:6px}.cb-topic{margin-top:30px}'
                 '.rel-list{list-style:none;padding:0}.rel-list li{margin:0 0 22px;padding:0 0 18px;border-bottom:1px solid var(--line,#d0d7de)}'
                 '.rel-date{font-weight:600}.rel-list h2{font-size:1.25em;margin:4px 0}'
                 '@media print{.cb-item img{max-width:150mm}.cb-topic{margin-top:12px}}</style>')

def chartbook_body(ed, eds, home):
    e = html.escape
    first = ed is eds[-1]
    pdf = f'/chartbook/{ed["id"]}/{CHARTBOOK.pdf_name(ed["id"])}'
    new = [i for i in ed['items'] if i['new']] if not first else []
    out = [f'<h1>The Economic Node chartbook</h1>',
           '<p class="lede">What our research has found about Bitcoin\'s economy so far, in one chart per study.</p>',
           '<p>Bitcoin\'s public ledger records coins, transactions and fees. It cannot tell us directly who holds them, what is '
           'bought, or how people think about prices. Each of our studies asks one economic question of that record. This chartbook gathers, from every '
           'published study, the chart that best shows its answer, with what the chart doesn\'t show.</p>',
           f'<p class="cb-stamp"><b>{e(ed["label"])} edition.</b> Issued {CHARTBOOK.long_date(ed["issued"])}; covers studies published '
           f'through {CHARTBOOK.long_date(ed["cutoff"])}. The December edition grows as each new study publishes; from January, each month\'s edition is issued on the 1st of the next month.</p>',
           '<p>Each chart is shown as its study published it, in the version current on that day: charts here never update '
           'themselves with newer data. Under each one: when its study was published and the period its data covers.</p>',
           f'<p><!-- chartbook-pdf:{ed["id"]} --> '
           + ('<a href="/charts/#chartbook">Latest edition and earlier ones</a> · ' if ed is not eds[0] else '<a href="/charts/#chartbook">Earlier editions</a> · ')
           + '<a href="/charts/">Every chart</a> · <a href="/research/">All research</a> · <a href="/subscribe/">Get new studies by email</a></p>']
    if new:
        out.append('<p><b>New in this edition:</b> ' + '; '.join(f'<a href="{i["url"]}">{e(i["title"])}</a>' for i in new) + '.</p>')
    for name, _ in TERRITORIES:
        items = [i for i in ed['items'] if i['territory'] == name]
        if not items: continue
        out.append(f'<section class="cb-topic" id="{territory_id(name)}"><h2>{e(name)}</h2>')
        for i in items:
            later = (f' A newer version has since been published: <a href="/research/{i["slug"]}/">read the current study</a>.'
                     if i['superseded'] else '')
            out.append(f'<article class="cb-item"><h3><a href="{i["url"]}">{e(i["title"])}</a>'
                       + ('<span class="cb-new">New</span>' if i['new'] and not first else '') + '</h3>'
                       + (f'<p class="cb-q">{e(i["question"])}</p>' if i['question'] else '')
                       + (f'<p><b>What we found.</b> {e(i["finding"])}</p>' if i['finding'] else '')
                       + f'<figure><img src="{i["img"]}" alt="{e(i["alt"])}" loading="lazy">'
                       + (f'<figcaption>{e(i["caption"])}</figcaption>' if i['caption'] else '') + '</figure>'
                       + (f'<p><b>What it doesn\'t show.</b> {e(i["limits"])}</p>' if i['limits'] else '')
                       + f'<p class="cb-meta muted">Published {CHARTBOOK.long_date(i["published"])}'
                       + (f' · Data: {e(_ym_us(USD.rewrite(i["period"])))}' if i['period'] else '')
                       + (f' · <a href="{i["chart_page"]}">Use this chart</a>' if not i['superseded'] else '') + f'.{later}</p></article>')
        out.append('</section>')
    out.append(f'<p>Free to republish under <a href="{LICENCE_URL}">CC BY 4.0</a> with credit to The Economic Node and a link to the study.</p>')
    return CHARTBOOK_CSS + ''.join(out)

def chartbook_pages():
    """One page per edition, /chartbook/<YYYY-MM>/. The chartbook has no landing page of its own: it is a box at the
    top of /charts/ (founder, December 16, 2026: the two pages looked too alike), and /chartbook/ redirects there."""
    eds = CHARTBOOK.editions(ROOT, REG)
    desc = 'The key chart from every Bitcoin economics study we have published, on one page and in a PDF: one dated edition a month.'
    return [({'title': f'Chartbook, {ed["label"]} edition', 'path': f'/chartbook/{ed["id"]}/', 'nav': 'research',
              'date': ed['issued'].isoformat(), 'seo_title': f'Bitcoin economy chartbook, {ed["label"]} | {S["name"]}', 'description': desc},
             chartbook_body(ed, eds, False)) for ed in eds]

def chartbook_box():
    """The monthly chartbook box at the top of /charts/: the latest edition, its PDF and the earlier editions."""
    eds = CHARTBOOK.editions(ROOT, REG)
    if not eds: return ''
    e = html.escape; ed = eds[0]
    earlier = (' Earlier editions: ' + ', '.join(f'<a href="/chartbook/{x["id"]}/">{e(x["label"])}</a>' for x in eds[1:]) + '.') if len(eds) > 1 else ''
    return (f'<section class="note cb-box" id="chartbook"><h2>Monthly chartbook</h2>'
            f'<p>The key chart from every study on one page, to read or print, with a new edition each month (December 2026 adds each new study as it publishes). '
            f'Latest: the {e(ed["label"])} edition ({len(ed["items"])} chart{"s" if len(ed["items"]) != 1 else ""}).{earlier}</p>'
            f'<p><!-- chartbook-pdf:{ed["id"]} --> <a href="/chartbook/{ed["id"]}/">Read it online</a></p></section>')

def chartbook_redirect():
    to = f'{S["base_url"]}/charts/#chartbook'; e = html.escape(to)
    d = os.path.join(DIST, 'chartbook'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
        f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Chartbook</title>'
        f'<meta name="robots" content="noindex"><link rel="canonical" href="{e}"><meta http-equiv="refresh" content="0; url={e}">'
        f'</head><body><p><a href="{e}">{e}</a></p></body></html>\n')

# /research/open-questions/ was removed by the founder on December 26, 2026 (decision card; the Dec 19 order had been undone by a restore): same redirect.
# /search/ was removed by the founder on December 19, 2026: the old address stays as a noindex redirect to the
# research register so no link or bookmark breaks. Not in the sitemap, nothing links to it.
# A chart page whose chart became page-only keeps its address the same way: the yearly interval chart of the
# six-confirmations study was a shared chart in version 1.0 (December 21, 2026) and is page-only from version 1.1, where the
# plain bar chart replaced it as the key chart; the kept copy of version 1.0 still links the old chart page.
REMOVED_PAGES = {'search': '/research/',
                 'research/open-questions': '/research/',
                 'charts/bitcoins-six-confirmation-bunching-shrank-to-a-seventh-years': '/charts/bitcoins-six-confirmation-bunching-shrank-to-a-seventh-bars/'}

def removed_page_redirects():
    for old, new in REMOVED_PAGES.items():
        to = S['base_url'] + new; e = html.escape(to)
        d = os.path.join(DIST, *old.split('/')); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
            f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title>'
            f'<meta name="robots" content="noindex"><link rel="canonical" href="{e}"><meta http-equiv="refresh" content="0; url={e}">'
            f'</head><body><p><a href="{e}">{e}</a></p></body></html>\n')

def chartbook_check():
    """Every chartbook edition page shows an existing image, with alt text, for every chart it lists."""
    bad = []
    for ed in CHARTBOOK.editions(ROOT, REG):
        f = os.path.join(DIST, 'chartbook', ed['id'], 'index.html')
        if not os.path.isfile(f): bad.append(f'chartbook/{ed["id"]}: not built'); continue
        doc = open(f, encoding='utf-8').read()
        for i in ed['items']:
            if not os.path.isfile(os.path.join(DIST, i['img'].lstrip('/'))): bad.append(f'chartbook/{ed["id"]}: image {i["img"]} missing')
            if not re.search(r'<img src="' + re.escape(i['img']) + r'" alt="[^"]{20,}"', doc): bad.append(f'chartbook/{ed["id"]}: {i["slug"]} chart lacks alt text')
    return bad

def releases_page():
    """/releases/, the research program (founder, December 16, 2026): published research, booked releases with dates,
    (the approved-pipeline list was dropped December 18, 2026, and the "Active investigations" and "What the stages mean"
    sections on December 24, 2026, founder). Unfinished work is never listed: no findings, estimates, charts or dates."""
    e = html.escape; rel = CHARTBOOK.releases(ROOT)
    pub = sorted((x for x in REG['studies'] if x.get('published') and kind_of(x) == 'study'), key=lambda x: x.get('date') or '', reverse=True)
    body = ['<h1>Research program</h1>',
            '<p class="lede">The questions we are investigating about Bitcoin\'s economy: what is published and what comes next.</p>',
            f'<h2 id="published">Published research <span class="muted">({len(pub)})</span></h2>',
            '<ul class="pipe-pub">' + ''.join(f'<li><a href="/research/{x["slug"]}/">{e(x["title"])}</a> <span class="muted">· {CHARTBOOK.long_date(x["date"])}</span></li>' for x in pub) + '</ul>'
            '<p>Every study with its data, methods and DOI is in the <a href="/research/">research register</a>; the key charts are on our <a href="/charts/">charts page</a>.</p>',
            f'<h2 id="upcoming">Coming next</h2>',
            f'<p>Finished, approved studies with their release day. New studies go live on Mondays, Tuesdays, Thursdays and Saturdays, at {CHARTBOOK.TZ_NOTE}; '
            'a date can still move if a last check finds something to fix.</p>']
    if rel:
        body.append('<ul class="rel-list">' + ''.join(
            f'<li><p class="rel-date">{CHARTBOOK.long_date(r["date"])} <span class="muted">({r["date"].strftime("%A")})</span></p>'
            f'<h3>{e(r["title"])}</h3>' + (f'<p>{e(r["question"])}</p>' if r['question'] else '') + '</li>' for r in rel) + '</ul>')
    else:
        body.append('<p class="muted">No release is booked right now.</p>')
    body.append('<p>Add these dates to your calendar app with our <a href="/releases/calendar.ics">calendar file</a>, follow them with the '
                '<a href="/releases/feed.xml">release feed</a>, or <a href="/subscribe/">get each new study by email</a>.</p>')
    return ({'title': 'Research program', 'path': '/releases/', 'nav': 'research',
             'seo_title': f'Bitcoin and money: our research program | {S["name"]}',
             'description': 'The Bitcoin economics questions we are investigating: published studies and approved releases with dates.'},
            CHARTBOOK_CSS + PIPE_CSS + ''.join(body))

PIPE_CSS = ('<style>.pipe-pub{list-style:none;padding:0}'
            '.pipe-pub li{margin:6px 0}'
            '.rel-list h3{font-size:1.15em;margin:4px 0}</style>')

def write_release_feeds():
    rel = CHARTBOOK.releases(ROOT); now = CHARTBOOK.today()
    d = os.path.join(DIST, 'releases'); os.makedirs(d, exist_ok=True)
    stamp = now.strftime('%Y%m%dT000000Z')
    open(os.path.join(d, 'calendar.ics'), 'w', encoding='utf-8', newline='').write(CHARTBOOK.ics(rel, S['base_url'], S['domain'], S['name'], stamp))
    open(os.path.join(d, 'feed.xml'), 'w', encoding='utf-8').write(CHARTBOOK.rss(rel, S['base_url'], S['name'], now))

def data_page():
    """(meta, body) for /data/: every published dataset in one place for teachers and students (founder, December 16,
    2026: our CC0 datasets as ready-made examples for economics courses). Only published files and study.json fields."""
    e = html.escape; b = S['base_url']
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'distribute'))
    from datasets import mirror_slug
    secs, items = [], []
    for st in sorted((x for x in REG['studies'] if x.get('published') and (x.get('kind') or 'study') == 'study'),
                     key=lambda x: x.get('date') or '', reverse=True):
        slug = st['slug']; sj = json.load(open(os.path.join(ROOT, 'studies', slug, 'study.json'), encoding='utf-8'))
        csvs = sorted(f for f in os.listdir(os.path.join(ROOT, 'studies', slug, 'data')) if f.endswith('.csv'))
        if not csvs:
            # A study whose data are packed or in JSON, with no plain CSV in data/: its files and the table behind each
            # chart, without the mirrors and one-line loaders, which carry plain CSV only (December 28, 2026: two such
            # studies were missing here while the page says every study's numbers are on it).
            src = os.path.join(ROOT, 'studies', slug)
            packed = [f'data/{f}' for f in sorted(os.listdir(os.path.join(src, 'data'))) if f.endswith(('.csv.gz', '.json')) and f != 'RUN.json']
            tables = [f'outputs/{f}' for f in sorted(os.listdir(os.path.join(src, 'outputs'))) if f.endswith('.csv')] if os.path.isdir(os.path.join(src, 'outputs')) else []
            if not packed + tables:
                continue
            secs.append(
                f'<section class="data-set" id="{slug}"><h2><a href="/research/{slug}/">{e(st["title"])}</a></h2>'
                f'<p><strong>The question.</strong> {e(sj.get("reader_question") or "")}</p>'
                + (f'<p><strong>What is measured.</strong> {e(sj["unit"])}</p>' if sj.get('unit') else '')
                + (f'<p><strong>Period.</strong> {e(USD.rewrite(sj["period"]))}</p>' if sj.get('period') else '')
                + '<ul>' + ''.join(f'<li><a href="/research/{slug}/{f}"><code>{e(f.split("/")[-1])}</code></a></li>' for f in packed + tables) + '</ul>'
                + '<p class="data-links">' + (f'<!--en-only-->All files: <a href="{REUSE.download_url(S, st, sj)}" download>download (ZIP)</a>. <!--/en-only-->' if REUSE.download_files(ROOT, slug) else '')
                + f'Column notes: <a href="/research/{slug}/data/README.md">data README</a>.</p></section>')
            items.append((f'{b}/research/{slug}/#dataset', st['title']))
            continue
        csvs = REUSE.plain_first(ROOT, slug, csvs)   # the example code opens csvs[0] with a plain reader: a file with no '#' note lines
        files, known = [], {}
        for f in csvs:
            with open(os.path.join(ROOT, 'studies', slug, 'data', f), encoding='utf-8') as fh:
                n = sum(1 for _ in fh) - 1 - REUSE.comment_lines(os.path.join(ROOT, 'studies', slug, 'data', f))   # data rows: not the header, not '#' notes
            cols = measured_variables(slug, [f'data/{f}'])
            # A companion file whose README section says "Same columns" reuses the first file's meanings (Dec 18, 2026 audit).
            for c in cols:
                if c.get('description'): known.setdefault(c['name'], c['description'])
                elif known.get(c['name']): c['description'] = known[c['name']]
            # The file's own README note (status, how it differs), so its status is visible before download (Dec 18, 2026).
            sec = REUSE.readme_section(REUSE.file_readme(ROOT, slug, f), f)
            note = ' '.join(l.strip() for l in sec.strip().split('\n\n')[0].splitlines() if l.strip() and not l.lstrip().startswith('|'))
            note = re.sub(r'`([^`]+)`', r'\1', note)
            # a table whose columns are mostly explained by its note, in words (58 sums by position), gets the note alone
            grouped = bool(note) and sum(not c.get('description') for c in cols) > 20
            table = ''.join(f'<tr><td><code>{e(c["name"])}</code></td><td>{e(c.get("description") or "See the data README.")}</td></tr>' for c in cols)
            files.append(f'<li><a href="/research/{slug}/data/{f}"><code>{e(f)}</code></a>, {n:,} rows, {len(cols)} columns'
                         + (f'<p class="data-note"><b>How this file differs:</b> {e(note)}</p>' if note and f != csvs[0] else '') +
                         ('' if grouped else f'<details><summary>Columns</summary><table><thead><tr><th>Column</th><th>Meaning</th></tr></thead>'
                         f'<tbody>{table}</tbody></table></details>') + '</li>')
        oq = [q['text'] for q in (sj.get('open_questions') or []) if q.get('text')][:2]
        ms = mirror_slug(slug); first = csvs[0]
        notes = os.path.join(os.path.dirname(first), 'README.md')   # a table in a subfolder is described by that folder's README
        notes = notes if os.path.isfile(os.path.join(ROOT, 'studies', slug, 'data', notes)) else 'README.md'
        api = str(sj.get('version') or st.get('version') or '1').split('.')[0] or '1'   # as tools/corpus.py
        secs.append(
            f'<section class="data-set" id="{slug}"><h2><a href="/research/{slug}/">{e(st["title"])}</a></h2>'
            f'<p><strong>The question.</strong> {e(sj.get("reader_question") or "")}</p>'
            + (f'<p><strong>What is measured.</strong> {e(sj["unit"])}</p>' if sj.get('unit') else '')
            + (f'<p><strong>Period.</strong> {e(USD.rewrite(sj["period"]))}</p>' if sj.get('period') else '')
            + f'<ul>{"".join(files)}</ul>'
            + (('<p><strong>Open questions from the study</strong>, for students to take further:</p><ul>'
                + ''.join(f'<li>{e(q)}</li>' for q in oq) + '</ul>') if oq else '')
            + f'<p class="data-links">Also on <a href="https://www.kaggle.com/datasets/theeconomicnode/{ms}">Kaggle</a> (with a notebook that '
              f'reproduces the study\'s charts) and <a href="https://huggingface.co/datasets/theeconomicnode/{ms}">Hugging Face</a>. '
              f'Column notes: <a href="/research/{slug}/data/{notes}">data README</a>. All files: '
              f'<a href="/data/{slug}/v{api}/index.json">data API</a>.</p>'
            + f'<pre><code>pip install theeconomicnode\nimport theeconomicnode\ndf = theeconomicnode.load("{slug}")</code></pre>'
            + f'<pre><code>df &lt;- read.csv("{b}/research/{slug}/data/{first}")</code></pre></section>')
        items.append((f'{b}/research/{slug}/#dataset', st['title']))
    body = ('<h1>Data for teaching and research</h1><p class="lede">Every study\'s numbers are here to download for free. Each set answers one plain question about Bitcoin, with every column explained.</p>'
            '<p>All of it is <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a>: use it in lectures, assignments, '
            'exams and textbooks without asking. A link to the study is welcome but not required. The files are aggregates built '
            'from the public Bitcoin blockchain; the study page explains how each was made and what it does not show.</p>'
            '<p>The numbers start with the public record that <a href="https://bitcoincore.org/">Bitcoin Core</a>, free open-source software, checks and stores on our own computer.</p>'
            '<p>For programs: <a href="/data/index.json">data API</a> (JSON, CSV, a machine-readable description of every file per study (<code>datapackage.json</code>), '
            'no key)<!--en-only-->, the <a href="/research/relations.json">links between our studies</a> (JSON)<!--/en-only--> and the <a href="https://pypi.org/project/theeconomicnode/">Python package</a>. For AI assistants: '
            '<a href="/ai/">connect your AI tool</a> to search our studies and read this data.</p>'
            '<p>Every study package is signed. <a href="/verify/">How to check a file came from us</a>.</p>'
            + ''.join(secs))
    ld = [{'@type': 'ItemList', '@id': f'{b}/data/#datasets', 'name': 'Datasets for teaching and research',
           'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': u, 'name': n} for i, (u, n) in enumerate(items)]}]
    return ({'title': 'Data', 'path': '/data/', 'nav': 'research', 'ld_list': ld,
             'seo_title': f'Bitcoin economics datasets for teaching | {S["name"]}',
             'description': 'Free CC0 Bitcoin economics datasets for economics and statistics classes: each with its question, every column explained, and Python and R code.'},
            DATA_CSS + body)

DATA_CSS = ('<style>.data-set{margin:28px 0;padding-top:8px;border-top:1px solid var(--rule,#ddd)}.data-set table{font-size:.9em;margin:8px 0}'
            '.data-set td,.data-set th{padding:4px 8px;vertical-align:top;text-align:left}.data-set pre{overflow-x:auto;font-size:.85em}'
            '.data-set details>summary{cursor:pointer}</style>')

def copy_chart_images():
    """Copies each chart page's image under its descriptive name; run after the study folders (and their embed SVGs) exist."""
    for src, rel in CHART_IMAGES:
        if os.path.isfile(src):
            os.makedirs(os.path.dirname(os.path.join(DIST, rel)), exist_ok=True)
            shutil.copy(src, os.path.join(DIST, rel))

def chart_pages_check():
    """Every reusable chart of a published study has a chart page whose image exists, carries alt text and ImageObject
    markup with the license fields, and the /charts/ index lists it."""
    bad = []
    idx = os.path.join(DIST, 'charts', 'index.html')
    listing = open(idx, encoding='utf-8').read() if os.path.isfile(idx) else ''
    for st, sj, c, slug, img_name, src, generated in chart_entries():
        f = os.path.join(DIST, 'charts', slug, 'index.html'); where = f'charts/{slug}'
        if not os.path.isfile(f): bad.append(f'{where}: chart page not built'); continue
        doc = open(f, encoding='utf-8').read()
        if not os.path.isfile(os.path.join(DIST, 'charts', 'img', img_name)): bad.append(f'{where}: image charts/img/{img_name} missing')
        if not re.search(r'<img src="/charts/img/' + re.escape(img_name) + r'" alt="[^"]{20,}"', doc): bad.append(f'{where}: chart image lacks alt text')
        objs = [n for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S)
                for n in (json.loads(blob).get('@graph') or [json.loads(blob)]) if n.get('@type') == 'ImageObject']
        if not objs or not all(objs[0].get(k) for k in ('contentUrl', 'license', 'acquireLicensePage', 'creditText', 'creator')):
            bad.append(f'{where}: ImageObject markup missing or lacks license fields')
        if f'href="/charts/{slug}/"' not in listing: bad.append(f'{where}: not listed on /charts/')
        state, _ = phone_chart_state(st['slug'], c)
        if state in ('missing', 'stale'):
            print(f'WARNING: {where}: ' + ('no phone version' if state == 'missing' else 'phone version predates the current chart')
                  + f', so phones get the desktop card (run node tools/cards/phone_charts.mjs {st["slug"]})')
        # One title per chart (warnings, not failures, so a booked release is never stopped by a title).
        shown = chart_shown_title(st, c)
        mt = re.search(r'<title>(.*?)</title>', doc, re.S)
        if len(shown) > 80:
            print(f'WARNING: {where}: the chart title is {len(shown)} characters, so the browser title is cut; keep it to 80')
        elif shown.endswith('…'):
            print(f'WARNING: {where}: the chart has no title drawn in its image and none in content/chart-titles.json, '
                  f'so its title is the start of its caption, cut off ("{shown}"); draw the title in the chart')
        elif mt and not re.sub(r'\s+', ' ', html.unescape(mt.group(1))).startswith(shown):
            print(f'WARNING: {where}: the browser title does not start with the chart\'s own title ("{shown}")')
    return bad

def feed_did_json():
    """/.well-known/did.json for the Bluesky custom feed (founder approval, Dec 16, 2026): when the feed's DID is
    did:web on our own domain, Bluesky reads here where the feed is served (a Cloudflare Worker;
    tools/distribute/bsky_feed.py). Moving the server only changes this file, never the feed."""
    cfg_f = os.path.join(ROOT, 'distribution', 'bluesky-feed.toml')
    if not os.path.isfile(cfg_f): return ''
    import tomllib
    f = tomllib.load(open(cfg_f, 'rb')).get('feed') or {}
    host = S['base_url'].split('://', 1)[-1].strip('/')
    if f.get('did') != f'did:web:{host}' or not str(f.get('endpoint', '')).startswith('https://'): return ''
    return json.dumps({'@context': ['https://www.w3.org/ns/did/v1'], 'id': f['did'],
                       'service': [{'id': '#bsky_fg', 'type': 'BskyFeedGenerator', 'serviceEndpoint': f['endpoint']}]}, indent=1) + '\n'

MEDIA_KIT_ONE_LINER = ('The Economic Node is an independent research project that uses Bitcoin\'s public record to study how money, '
                       'prices and incentives work. Understanding money through Bitcoin, one finding at a time.')
def _ym_us(text):
    """Year-month data periods ("2015-01 to 2026-11") in U.S. form ("January 2015 to November 2026") for display."""
    return re.sub(r'(?<![\w-])((?:19|20)\d{2})-(0[1-9]|1[0-2])(?![\w-])', lambda m: f'{USD.MONTHS[int(m.group(2)) - 1]} {m.group(1)}', text)


MEDIA_KIT_BIO = ('The Economic Node is an independent research project in Bitcoin economics. Each study asks one plain question about money, '
                 'prices or incentives, answers it from Bitcoin\'s public record, and publishes the data and code so anyone can check the result. '
                 'It does not sell the financial, exchange, custody or analytics products it studies, and it has no token. A human editor approves every study before it is published. theeconomicnode.com')
MEDIA_KIT_BOILERPLATE = ('The Economic Node is an independent research project that studies Bitcoin as an economic system. '
                         'It works from the public Bitcoin record, in aggregate, and each study\'s test plan is written down before the test is run, and a public dated record shows which plans also have a Bitcoin timestamp from before the run. '
                         'Studies that found nothing are published too, with what they can and cannot rule out, and every correction is listed. '
                         'Data are free to reuse (CC0), code is MIT-licensed, and text and charts are CC BY 4.0. The project is self-funded, and the founder holds bitcoin, which we say openly. '
                         'It does not sell the financial, exchange, custody or analytics products it studies, and it has no token. theeconomicnode.com/independence/')

def media_kit_body():
    """The media kit, /media-kit/ (founder approval, Dec 15, 2026): for journalists and writers who want to cover and link to
    our research. Generated entirely from the published record (studies.json, each study.json, the facts files and the
    reusable-chart index), so a new study appears here when it publishes. Findings and their qualifications are quoted
    word for word; no metrics, rankings, prices or founder identity."""
    e = html.escape
    pub = sorted((s for s in REG['studies'] if s.get('published')), key=lambda s: s.get('date') or '', reverse=True)
    rel = lambda u: u[len(S['base_url']):] if isinstance(u, str) and u.startswith(S['base_url'] + '/') else u
    charts = [{k: rel(v) for k, v in c.items()} for c in REUSE.charts_index(ROOT, S, REG, CORPUS.embed_charts, CORPUS.chart_stem)['charts']]
    mail = S.get('contact_email')
    out = [MEDIA_KIT_CSS, '<h1>Media kit</h1>',
           '<p class="lede">Reporters and writers: find our findings with their limits, charts you may use, and how to credit and contact us.</p>',
           '<p>Everything here is taken from our published studies. Each finding links to its study, '
           'which carries the full method, data and limitations.</p>',
           '<h2 id="boilerplate">Copy and paste</h2>',
           '<p>Plain descriptions of The Economic Node, ready to use in a story, a program or a speaker note.</p>',
           '<h3>One line</h3>',
           f'<pre tabindex="0">{e(MEDIA_KIT_ONE_LINER)}</pre>',
           '<h3>Short bio</h3>',
           f'<pre tabindex="0">{e(MEDIA_KIT_BIO)}</pre>',
           '<h3>Boilerplate paragraph</h3>',
           f'<pre tabindex="0">{e(MEDIA_KIT_BOILERPLATE)}</pre>',
           '<h2 id="findings">Key findings</h2>']
    if not pub:
        out.append('<p>No studies have been published yet.</p>')
    for s in pub:
        url = f'/research/{s["slug"]}/'
        sj = study_json(s['slug']); f = study_facts(s)
        finding = f.get('finding') or f.get('shortAnswer') or s.get('summary') or ''
        key = f.get('keyNumber') or {}
        qual = f.get('doesNotShow')
        version = str(sj.get('version') or s.get('version') or '1.0')
        tc = REUSE.text_citations(S, s, sj)
        cite = f.get('citation') or tc['APA']
        sc = [c for c in charts if c['study'] == url]
        out.append(f'<section class="mk-study" id="study-{e(s["slug"])}" data-ten-from="{e(s["slug"])}">'
                   f'<h3><a href="{url}">{e(s["title"])}</a></h3>'
                   f'<p class="muted">Study, published {long_date(s["date"])}'
                   + (f'. DOI <a href="https://doi.org/{e(sj["doi"])}">{e(sj["doi"])}</a>' if sj.get('doi') else '') + '</p>'
                   + (f'<p class="mk-key">{e(key["number"])}</p>' + (f'<p class="muted">{e(key["sentence"])}</p>' if key.get('sentence') else '')
                      if key.get('number') else '')
                   + f'<p><b>The finding.</b> {e(finding)}</p>'
                   + (f'<p><b>What it doesn\'t show.</b> {e(qual)}</p>' if qual else '')
                   + f'<p class="mk-acts"><a href="{url}">Read the study</a><a href="{url}press.md">Reuse package</a>'
                   f'<a href="/data/{e(s["slug"])}/facts.json">Facts file</a><a href="{url}materials/#data">Data</a></p>')
        if sc:
            out.append('<ul class="mk-charts">' + ''.join(
                f'<li><a href="{e(c["embedSvg"])}"><img src="{e(c["image"])}" alt="{e(c.get("alt", ""))}" loading="lazy"></a>'
                f'<p>{e(c.get("caption", ""))}</p><p class="mk-acts"><a href="{e(c["embedSvg"])}" download>Download (credit included)</a>'
                f'<a href="{e(c["embedHtml"])}">Embed code</a><a href="{e(c["data"])}">Chart data</a>'
                + (f'<a href="{e(c["figure"])}">In the study</a>' if c.get('figure') else '') + '</p></li>' for c in sc) + '</ul>')
        out.append(f'<details><summary>Cite this study</summary><pre tabindex="0">{e(cite)}</pre>'
                   + ''.join(f'<p class="muted">{k}</p><pre tabindex="0">{e(v)}</pre>' for k, v in tc.items())
                   + f'<p><a href="{url}cite.bib" download>BibTeX</a> · <a href="{url}cite.ris" download>RIS (Zotero, Mendeley, EndNote)</a></p></details>'
                   '</section>')
    out += ['<h2 id="charts">Charts free to use</h2>',
            '<p>Every chart above may be republished, in print or online, free of charge under '
            '<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. "Download (credit included)" gives an image with the '
            'credit and a link to the study drawn in; "Embed code" gives a ready-made HTML snippet. Each study page also has an '
            '"Embed this chart" link under every chart, and every chart has its own page on our <a href="/charts/">charts page</a>. The full list, with images, data and credits, is in our '
            '<a href="/data/charts.json">chart index</a>.</p>',
            '<p>Please keep the chart\'s caption and its "what it doesn\'t show" line with it, and link the study.</p>',
            '<h2 id="credit">How to credit, link and cite us</h2>',
            '<p>Credit the research to <b>The Economic Node</b> and link to the study you are reporting on, not only our home page. A line like this is enough:</p>',
            '<div class="note">Source: The Economic Node, "Study title", theeconomicnode.com, CC BY 4.0.</div>',
            '<p>For academic or formal citation, each study above has its citation in APA and Chicago styles, with BibTeX and RIS files; '
            'once a study has a DOI, cite the DOI. Text and charts are licensed CC BY 4.0, datasets CC0 1.0 and code MIT: see our '
            '<a href="/licence/">license page</a>. Please don\'t imply that we endorse your use of our work.</p>',
            '<p>If you think a finding is wrong, please use <a href="/challenge/">challenge our research</a>, so the response is published. '
            'Every correction is listed on the <a href="/corrections/">corrections page</a>.</p>',
            '<h2 id="about">Who we are</h2>',
            # Order of claims (founder decision, Dec 15, 2026, competitor map): no product to sell first, then the dated
            # record with its nulls, then writing for general readers; fixed-in-advance methods are the proof underneath,
            # not the lead (others now freeze protocols too). House voice, Dec 20-21, 2026: plain words, no method jargon.
            '<p>The Economic Node is an independent research project. We use Bitcoin\'s public record to ask plain questions about money, '
            'prices and incentives, and we publish what we find, including when we find nothing.</p>',
            '<p><b>Nothing to sell.</b> We do not sell the financial, exchange, custody or analytics products we study, '
            'and we have no token. The project is self-funded and editorially independent: see our <a href="/independence/">independence policy</a> '
            'and <a href="/about/">About</a> page.</p>',
            '<p><b>A dated record.</b> We work from the public Bitcoin record, in aggregate, and compare it across periods of Bitcoin\'s history. '
            'Studies that found nothing are published too, with what they can and cannot rule out, and every correction is listed.</p>',
            '<p><b>Written for curious readers.</b> Each study opens with a plain question and a one-sentence finding, with the limits '
            'that change its reading kept in view. A human editor approves every publication before release.</p>',
            '<p><b>Easy to check.</b> Each study\'s test plan is written down before the test is run. The <a href="/methods/timestamps/">dated record of our plans</a> shows which plans also have a Bitcoin timestamp from before the run. '
            'We publish the aggregate data and the code that recalculate every result. We are not a source of market signals, '
            'not a conventional on-chain analytics firm and not a source of investment advice.</p>',
            '<h2 id="contact">Media inquiries</h2>',
            '<p>Available for media discussions about Bitcoin, money, economics and findings from The Economic Node\'s research. '
            'We answer in writing, as The Economic Node, and reply within 48 hours.</p>',
            (f'<p>Write to <a href="mailto:{e(mail)}?subject=Media%20inquiry">{e(mail)}</a>.</p>' if mail else
             '<p>See our <a href="/contact/">contact page</a>.</p>'),
            '<p>We can explain our findings and methods. We don\'t give investment advice, price views or trading signals.</p>']
    return '\n'.join(out)

def _open_csv(path):
    """A published CSV opened as text, gzip-compressed (.csv.gz) or not."""
    if path.endswith('.gz'):
        import gzip
        return gzip.open(path, 'rt', encoding='utf-8')
    return open(path, encoding='utf-8')

def _csv_header(path):
    """Column names of a published CSV: its first line that is not a '#' note (a data file may carry notes above its header)."""
    with _open_csv(path) as fh:
        for line in fh:
            if not line.startswith('#'):
                return line.strip().split(',')
    return []

def iso_coverage(slug, csvs, period=''):
    """The data's own time span as an ISO 8601 interval ("2014-01-01/2025-12-31" or "2016/2026"), which Google Dataset
    Search reads as temporalCoverage. Taken from the published CSVs' date or year columns (day, date, year, y); when none
    has one, from the years named in the study's period text. '' when neither gives a span."""
    lo = hi = None
    for f in csvs:
        path = os.path.join(ROOT, 'studies', slug, f)
        if not os.path.isfile(path): continue
        with _open_csv(path) as fh:
            head = fh.readline().strip().split(',')
            col = next((i for i, c in enumerate(head) if c in ('day', 'date')), None)
            ycol = next((i for i, c in enumerate(head) if c in ('year', 'y')), None)
            if col is None and ycol is None: continue
            for line in fh:
                cells = line.rstrip('\n').split(',')
                v = cells[col] if col is not None else cells[ycol]
                if col is not None and not re.fullmatch(r'\d{4}-\d{2}-\d{2}', v): continue
                if col is None and not re.fullmatch(r'\d{4}', v): continue
                lo = v if lo is None or v < lo else lo; hi = v if hi is None or v > hi else hi
    if lo is None:
        years = sorted(set(re.findall(r'\b(20[0-3]\d)\b', period or '')))
        if years: lo, hi = years[0], years[-1]
    return f'{lo}/{hi}' if lo and hi and lo != hi else (lo or '')

def measured_variables(slug, csvs):
    """schema.org variableMeasured for each published CSV: one PropertyValue per column, described from the
    "| Column | Meaning |" table under that file's heading in data/README.md, else named from the CSV header."""
    out, seen = [], set()
    for f in csvs:
        name = f.split('/')[-1]
        sec = REUSE.readme_section(REUSE.file_readme(ROOT, slug, f.removeprefix('data/')), name)
        rows = re.findall(r'^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*$', sec, re.M)
        desc = {}
        for cols, meaning in rows:
            if cols.lower() == 'column' or set(cols) <= set('-: '): continue
            for c in re.split(r'\s*,\s*', cols.replace('`', '')): desc[c] = meaning.replace('`', '')
        path = os.path.join(ROOT, 'studies', slug, f)
        header = _csv_header(path) if os.path.isfile(path) else []
        ranges = REUSE.column_meanings(REUSE.file_readme(ROOT, slug, f.removeprefix('data/')), name, header)   # 'f0 … f4' covers f1 to f3
        for c in header or list(desc):
            if c in seen: continue
            seen.add(c)
            d = desc.get(c) or next((v for k, v in desc.items() if '…' in k and c.startswith(k.split('…')[0].strip().rstrip('_').rsplit('_', 1)[0])), '') or ranges.get(c, '')
            out.append({k: v for k, v in {'@type': 'PropertyValue', 'name': c, 'description': d[:300]}.items() if v})
    return out

def study_head(entry, sj, files, head_doc=''):
    """Scholarly markup for a published study page, from its study.json: Highwire citation_* tags (Google Scholar,
    Zotero) and JSON-LD ScholarlyArticle + Dataset (Google, Dataset Search, AI crawlers). Added to the study's own
    index.html at build time, so a study page cannot be published without it."""
    b = S['base_url']; url = f'{b}/research/{entry["slug"]}/'; e = html.escape
    doi = sj.get('doi') or entry.get('doi'); concept = sj.get('concept_doi')
    kind = CATS[kind_of(entry)][0]
    tags = [('citation_title', sj['title']), ('citation_author', S['name']), ('citation_publication_date', sj['date'].replace('-', '/')),
            ('citation_online_date', sj['date'].replace('-', '/')), ('citation_publisher', S['name']), ('citation_technical_report_institution', S['name']),
            ('citation_public_url', url), ('citation_abstract_html_url', url), ('citation_language', 'en'), ('DC.rights', LICENCE_URL)]
    if doi: tags.append(('citation_doi', doi))
    if sj.get('version'): tags.append(('citation_technical_report_number', f'{kind}, version {sj["version"]}'))
    csvs = sorted(f for f in files if f.startswith('data/') and f.endswith(('.csv', '.csv.gz')))  # gzipped CSVs for large daily tables (#6)
    dataset = {'@type': 'Dataset', '@id': url + '#dataset', 'name': f'Data for "{sj["title"]}"',
               'description': f'Aggregate data behind {kind.lower()} "{sj["title"]}": {sj.get("unit", "")}; {sj.get("population", "")}; {sj.get("period", "")}. Aggregates only: no addresses, transaction ids or identities.',
               'url': url + 'materials/#data', 'license': 'https://creativecommons.org/publicdomain/zero/1.0/', 'isAccessibleForFree': True,
               'creator': {'@id': b + '/#org'}, 'publisher': {'@id': b + '/#org'}, 'datePublished': sj['date'], 'version': str(sj.get('version', '')),
               'keywords': [k for k in dict.fromkeys(['Bitcoin', 'empirical Bitcoin economics', entry.get('territory', '')] + list(sj.get('keywords') or [])) if k],
               'subjectOf': {'@id': url + '#article'},
               'distribution': [{'@type': 'DataDownload', 'encodingFormat': 'application/gzip' if f.endswith('.gz') else 'text/csv', 'contentUrl': f'{url}{f}', 'name': f.split('/')[-1]} for f in csvs]}
    # ISO 8601 interval from the data itself (Dataset Search reads only that form); the period wording stays in the description.
    if (cov := iso_coverage(entry['slug'], csvs, sj.get('period'))) or sj.get('period'): dataset['temporalCoverage'] = cov or sj['period']
    if (mv := measured_variables(entry['slug'], csvs)) or sj.get('unit'): dataset['variableMeasured'] = mv or sj['unit']
    dataset['measurementTechnique'] = 'Aggregates computed from the public Bitcoin blockchain with our own full node, by a method fixed in advance in a published protocol (see the study\'s methods)'
    dataset['includedInDataCatalog'] = {'@type': 'DataCatalog', 'name': f'{S["name"]} research catalog', 'url': f'{b}/research/'}
    art = {'@type': 'ScholarlyArticle', '@id': url + '#article', 'headline': sj['title'][:110], 'name': sj['title'], 'url': url,
           'abstract': reused_abstract(sj), 'description': reused_abstract(sj), 'datePublished': sj['date'],
           'dateModified': sj.get('updated') or last_revised(sj, sj['date']) or sj['date'], 'version': str(sj.get('version', '')), 'genre': kind,
           'about': entry.get('territory', ''), 'inLanguage': 'en-GB', 'isAccessibleForFree': True, 'license': LICENCE_URL,
           'author': {'@id': b + '/#org'}, 'publisher': {'@id': b + '/#org'},
           # The study's own big-number card (1200x675, also its og:image), so Google's article image matches the share image.
           'image': {'@type': 'ImageObject', 'url': url + 'cards/discovery.png', 'width': png_size(os.path.join(ROOT, 'studies', sj['slug'], 'cards', 'discovery.png'))[0], 'height': png_size(os.path.join(ROOT, 'studies', sj['slug'], 'cards', 'discovery.png'))[1]} if 'cards/discovery.png' in files else b + S['og_image'],
           'isBasedOn': {'@id': url + '#dataset'}, 'mainEntityOfPage': url, 'isPartOf': {'@id': b + '/#website'}}
    ids = []
    if doi:
        ids.append({'@type': 'PropertyValue', 'propertyID': 'DOI', 'value': doi})
        art['sameAs'] = f'https://doi.org/{doi}'
    if concept: ids.append({'@type': 'PropertyValue', 'propertyID': 'DOI (all versions)', 'value': concept})
    if ids: art['identifier'] = ids; dataset['identifier'] = ids[0]
    art['citation'] = [f'{b}/research/{t["slug"]}/' for t, *_ in relations(sj)] or None
    if (sj.get('themes') or {}).get('question'): art['keywords'] = ', '.join([sj['themes']['question']] + list(sj['themes'].get('mechanism') or []))
    art = {k: v for k, v in art.items() if v not in (None, '', [])}
    crumbs = {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u}
        for i, (n, u) in enumerate([('Home', b + '/'), ('Research', b + '/research/'), (sj['title'], url)])]}
    ld = {'@context': 'https://schema.org', '@graph': [org_ld(), art, dataset, crumbs]}
    return (''.join(f'\n<meta name="{k}" content="{e(str(v))}">' for k, v in tags) + share_tags(head_doc, url, sj, kind)
            + f'\n<script type="application/ld+json">{json.dumps(ld, separators=(",", ":"), ensure_ascii=False)}</script>\n')

# Which rendered research-materials pages search engines may index (decided page type by page type, founder Dec 11,
# 2026; SEARCH-METADATA.md). Indexed: pages a researcher could search for on their own (the protocol, the data guide,
# the red-team review and our responses to reviews). Not indexed (still public, linked and in the materials list):
# supporting artefacts (amendments, raw test output, AI review rounds, artefact checks, the license file, which
# /licence/ covers). A study can override any file in study.json "materials_index": {"reviews/x.md": true}.
MATERIAL_RULES = [  # (path pattern, readable label, indexed)
    (r'protocol/protocol\.md$', 'Pre-registered protocol', True),
    (r'protocol/amendment[^/]*\.md$', 'Protocol amendment', False),
    (r'data/README\.md$', 'Data guide', True),
    (r'reviews/red-team[^/]*\.md$', 'Red-team review', True),
    (r'reviews/responses\.md$', 'Our responses to reviews', True),
    (r'reviews/openai-round(\d+)[^/]*\.md$', 'Outside AI review, round {0}', False),
    (r'reviews/artefact-review[^/]*\.md$', 'Artefact check', False),
    (r'outputs/[^/]*\.md$', 'Test results', False),
    (r'LICENSE\.md$', 'License', False),
]

def material_label(f, policy=None):
    """(readable label, indexed?) for a rendered materials file; unknown files are not indexed by default."""
    label, indexed = os.path.basename(f)[:-3].replace('-', ' ').capitalize(), False
    for pat, lab, idx in MATERIAL_RULES:
        if (m := re.search(pat, f)):
            label, indexed = lab.format(*m.groups()), idx
            break
    if policy and f in policy:
        indexed = bool(policy[f])
    return label, indexed

def clip_title(t, n):
    """t cut at a word boundary to at most n characters, with an ellipsis when cut."""
    return t if len(t) <= n else t[:n - 1].rsplit(' ', 1)[0].rstrip(',;:') + '…'

MATERIAL_SHORT = {'Pre-registered protocol': 'Protocol', 'Our responses to reviews': 'Responses', 'Data guide': 'Data',
                  'Red-team review': 'Red team'}

MATERIAL_SUFFIX = {'Pre-registered protocol': 'protocol', 'Data guide': 'data guide', 'Red-team review': 'red-team review',
                   'Our responses to reviews': 'responses to reviews'}

def material_title(suffix, names):
    """<title> of a materials page, searcher intent first: the study's search title (names[-1]) or headline, then a short
    marker ("data and code", "protocol"), at most 60 characters, never cut mid-word, never starting with a bare label.
    The name alone when the marker does not fit; a name over 60 characters is clipped at a word boundary. Same rule for every study."""
    base = (names[-1] if len(names) > 1 else names[0]).strip()
    for n in ([base] + names[:1] if len(names) > 1 else [base]):
        for t in (f'{n} ({suffix})', f'{n}: {suffix}'):
            if len(t) <= 60: return t
    if len(base) <= 60: return base
    room = 60 - len(suffix) - 3
    return f'{clip_title(base, room)} ({suffix})' if room >= 40 else clip_title(base, 60)

def material_index_description(names):
    """Description of /research/<slug>/materials/: the study's question, then what the page holds (70-160 characters)."""
    q = (names[-1] if len(names) > 1 else names[0]).strip()
    tail = ' Data, code, protocol and every review behind the study, free to download.'
    q = q if q[-1:] in '?.!' else q + '.'
    d = q + tail
    if len(d) > 160:
        d = q + ' Data, code, protocol and reviews for the study.'
    if len(d) > 160:
        d = clip_title(q, 160 - len(' Data, code and reviews.')) + ' Data, code and reviews.'
    return d

def material_description(label, f, names):
    """Search description for a materials page: the first of the study's names (headline, then search title) that fits in
    158 characters, else cut at a word boundary, never mid-word."""
    names = [names] if isinstance(names, str) else names
    for title in names:
        d = _material_description(label, f, title)
        if len(d) <= 158: return d
    d = d[:157].rsplit(' ', 1)[0].rstrip(',;:')
    return d + '…'

def _material_description(label, f, title):
    d = {'Pre-registered protocol': f'The tests for "{title}", written down before the confirming run. Timestamps are in the audit trail.',
         'Data guide': f'What each data file behind "{title}" contains: columns, units, coverage and how to reuse it.',
         'Red-team review': f'The adversarial review of "{title}": the strongest objections raised before publication.',
         'Our responses to reviews': f'How we answered every review of "{title}": what changed, what did not, and why.'}.get(label)
    return d or f'{label} for the published study "{title}" by The Economic Node ({f}).'

def search_meta(dest, sj):
    """A study page's search and share metadata from study.json: "search_title" (at most 60 characters, what a searcher
    types and what the page is about; replaces only <title>, the headline stays on the page, in share cards and in
    translations), "search_description" (the question or finding, its
    key qualification, its scope; SEARCH-METADATA.md) replaces the page's description, Open Graph and Twitter
    descriptions; its big-number card (cards/discovery.png) replaces the default share image."""
    page_f = os.path.join(dest, 'index.html')
    if not os.path.isfile(page_f): return
    doc = open(page_f, encoding='utf-8').read(); head, sep, rest = doc.partition('</head>')
    if not sep: return
    if (t := (sj.get('search_title') or '').strip()):   # Google's title (SEARCH-METADATA.md); headline stays on page and cards
        if (old := re.search(r'<title>(.*?)</title>', head, re.S)) and 'ten:translate-title' not in head:
            head += f'<meta name="ten:translate-title" content="{html.escape(html.unescape(old.group(1).split(" | ")[0]))}">\n'
        head = re.sub(r'<title>.*?</title>', lambda m: f'<title>{html.escape(t)}</title>', head, count=1, flags=re.S)
    if (d := (sj.get('search_description') or '').strip()):
        d = html.escape(d)
        if (old := re.search(r'<meta name="description" content="([^"]*)"', head)) and 'ten:translate-description' not in head:
            head += f'<meta name="ten:translate-description" content="{old.group(1)}">\n'
        for probe in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
            head = re.sub(r'(<meta ' + probe + r' content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), head)
    card = os.path.join(dest, 'cards', 'discovery.png')
    if os.path.isfile(card):
        img = f'{S["base_url"]}/research/{sj["slug"]}/cards/discovery.png'
        for probe in ('property="og:image"', 'name="twitter:image"'):
            head = re.sub(r'(<meta ' + probe + r' content=")[^"]*(")', lambda m: m.group(1) + img + m.group(2), head)
        cw, ch = png_size(card)   # the card's real size: new cards are 1200x630, earlier ones 1200x675
        head = re.sub(r'(<meta property="og:image:width" content=")\d+', lambda m: m.group(1) + str(cw), head)
        head = re.sub(r'(<meta property="og:image:height" content=")\d+', lambda m: m.group(1) + str(ch), head)
        alt = html.escape(f'{sj.get("title", "")}: ' + ((sj.get('discovery') or {}).get('sentence') or ''))[:300]
        head = re.sub(r'(<meta (?:property="og:image:alt"|name="twitter:image:alt") content=")[^"]*(")', lambda m: m.group(1) + alt + m.group(2), head)
    open(page_f, 'w', encoding='utf-8').write(head + sep + rest)

def png_size(path):
    """(width, height) of a PNG from its header; (1200, 675) if unreadable."""
    try:
        with open(path, 'rb') as f: head = f.read(24)
        return int.from_bytes(head[16:20], 'big'), int.from_bytes(head[20:24], 'big')
    except Exception: return 1200, 675

def reused_abstract(sj):
    """The text that stands for a study away from its page (JSON-LD abstract, fallback meta description): the finding
    sentence, which is written to stand alone and is checked for it, rather than short_answer, which can answer the page's
    question ("Yes, strongly: ..."). WRITING-STANDARD.md section 3, founder decision December 19, 2026."""
    return sj.get('finding_sentence') or sj.get('short_answer', '')

def share_tags(head, url, sj, kind):
    """Canonical, description, Open Graph and Twitter tags a study page lacks, filled from study.json."""
    e = html.escape; img = S['base_url'] + S['og_image']; t = e(sj['title']); d = e(reused_abstract(sj))
    want = [('<link rel="canonical"', f'<link rel="canonical" href="{url}">'),
            ('name="description"', f'<meta name="description" content="{d}">'),
            ('property="og:title"', f'<meta property="og:title" content="{t}">'),
            ('property="og:description"', f'<meta property="og:description" content="{d}">'),
            ('property="og:url"', f'<meta property="og:url" content="{url}">'),
            ('property="og:type"', '<meta property="og:type" content="article">'),
            ('property="og:image"', f'<meta property="og:image" content="{img}">'),
            ('property="og:site_name"', f'<meta property="og:site_name" content="{S["name"]}">'),
            ('name="twitter:card"', '<meta name="twitter:card" content="summary_large_image">'),
            ('name="twitter:title"', f'<meta name="twitter:title" content="{t}">'),
            ('name="twitter:description"', f'<meta name="twitter:description" content="{d}">'),
            ('name="twitter:image"', f'<meta name="twitter:image" content="{img}">'),
            ('rel="icon"', '<link rel="icon" href="/favicon.ico" sizes="48x48">')]
    return ''.join('\n' + tag for probe, tag in want if probe not in head)

BYLINE = 'By The Economic Node'   # one byline on every piece, never a personal name (founder decision, December 10, 2026)

def add_byline(doc):
    """No byline on study pages (founder, Dec 23, 2026: "By The Economic Node" under the title is obvious and repeats the
    site name). Strips one a package source or an earlier build carries. Methods notes keep theirs (note_page)."""
    return re.sub(r'<!--tr--><p class="byline muted">[^<]*</p><!--/tr-->\n?|<p class="byline[^"]*">[^<]*</p>\n?', '', doc)

def shared_line(slug):
    """'Watch' line: a link to the study's narrated video on YouTube, read from the publishing Action's sent records
    (SHARED_FILE, written on the deploy by tools/distribute/shared_links.py). Shown only once the video went out,
    is public on YouTube, and is no older than the study's latest correction.
    No "Discuss it on Bluesky, X, Nostr" links on study pages (founder, December 14, 2026)."""
    p = os.environ.get('SHARED_FILE')
    if not p or not os.path.isfile(p):
        return ''
    try:
        recs = json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError):
        return ''
    def find(suffix):
        # A re-made video carries a version tail on its id ("-narrated-v2"); the newest one with a link wins.
        pat = re.compile(r'-' + re.escape(slug) + r'-' + re.escape(suffix) + r'(-v\d+)?$')
        hits = sorted(k for k in recs if pat.search(k) and recs[k].get('youtube')
                      and str(recs[k].get('youtube_at') or '') > corrected)
        return recs[hits[-1]] if hits else {}
    # A video made before the study's latest correction (or on the same day: the dates carry no hour) reads the old
    # wording aloud, so it gets no link: the page
    # never sends a reader to a superseded text (founder, Dec 29, 2026; corrections program of Dec 28, 2026).
    try:
        log = json.load(open(os.path.join(ROOT, 'studies', slug, 'study.json'), encoding='utf-8')).get('changelog') or []
    except (OSError, ValueError):
        log = []
    corrected = max([str(c.get('date') or '') for c in log if c.get('type') == 'correction'] or [''])
    e = html.escape
    parts = []
    if S.get('podcast', {}).get('youtube_public') and (v := find('narrated').get('youtube')):
        parts.append(f'<a href="{e(v)}">Watch the narrated study on YouTube</a>')
    if not parts:
        return ''
    return '<!--tr--><p class="shared muted" data-audio="skip">' + ' · '.join(parts) + '</p><!--/tr-->'

def add_shared(doc, slug):
    """Puts the 'Watch' line under the Listen line (or the byline), once."""
    line = shared_line(slug)
    if not line or 'class="shared' in doc:
        return doc
    for anchor in ('</details><!--/tr-->', f'<p class="byline muted">{BYLINE}</p><!--/tr-->'):
        if anchor in doc:
            return doc.replace(anchor, anchor + '\n' + line, 1)
    return doc

def lift_lede(doc):
    """One header order on every study page (founder, Dec 18, 2026): badge and version line, title, "N-minute read",
    lede, Listen line, byline, then the article. A lede written as the first paragraph of the article moves up to sit
    right under the title, so the Listen line and byline always follow it. Display only; the signed source is untouched."""
    if re.search(r'</h1>\s*(?:<[^>]+>\s*)*?<p class="lede"', doc.split('<div id="article">')[0]): return doc
    m = re.search(r'(<div id="article">\s*)(<p class="lede">.*?</p>\n?)', doc, re.S)
    if not m: return doc
    doc = doc[:m.start(2)] + doc[m.end(2):]
    return re.sub(r'(</h1>)', lambda h: h.group(1) + '\n' + m.group(2).strip(), doc, count=1)

def add_standfirst(doc):
    """Who is talking, under a study page's headline and before its opening paragraph (voice audit, founder approval
    Dec 20, 2026; site.json study_standfirst). English page only and skipped by the narration, so it adds no translation
    segment and no audio. Called last, after the byline and the listen box, which look for the opening paragraph right
    after the headline. Never a personal name (BYLINE)."""
    text = ((S.get('study_standfirst') or {}).get('text') or '').strip()
    if not text or 'class="standfirst' in doc: return doc
    line = f'\n<!--en-only--><p class="standfirst muted" data-audio="skip">{html.escape(text, quote=False)}</p><!--/en-only-->'
    return re.sub(r'(<h1[ >].*?</h1>)', lambda m: m.group(1) + line, doc, count=1, flags=re.S)

def standard_version_line(doc):
    """The same version line on every study page: "Version 1.0 · Published December 17, 2026", then " · Last revised <date>"
    when there is one. A whole version number gets ".0", and a first-publication date always says "Published"."""
    def fix(m):
        v = m.group(1) if '.' in m.group(1) else m.group(1) + '.0'
        return f'Version {v} · Published '
    return re.sub(r'Version (\d+(?:\.\d+)?) · (?:Published )?(?=[A-Z][a-z]+ \d{1,2}, \d{4})', fix, doc, count=1)

def add_study_markup(entry, dest):
    """Inserts study_head() into the copied study page unless that page already carries citation tags."""
    page_f = os.path.join(dest, 'index.html'); sj_f = os.path.join(dest, 'study.json')
    if not (os.path.isfile(page_f) and os.path.isfile(sj_f)): return
    doc = lift_lede(open(page_f, encoding='utf-8').read())
    if 'citation_title' in doc or '</head>' not in doc:
        if (bl := add_standfirst(add_shared(add_byline(doc), entry['slug']))) != doc:
            open(page_f, 'w', encoding='utf-8').write(bl)
        return
    files = [os.path.relpath(os.path.join(d, f), dest).replace(os.sep, '/') for d, _, fs in os.walk(dest) for f in fs]
    doc = add_byline(doc)
    head = doc.split('</head>')[0]
    if (lb := listen(f'/research/{entry["slug"]}/', duration=False)) and 'class="listen"' not in doc:
        doc = re.sub(r'(<h1[ >].*?</h1>\s*(?:<p class="lede">.*?</p>)?)', lambda m: m.group(1) + '\n' + lb, doc, count=1, flags=re.S)
    doc = add_shared(doc, entry['slug'])
    doc = doc.replace('</head>', study_head(entry, json.load(open(sj_f, encoding='utf-8')), files, head) + '</head>', 1)
    doc = add_standfirst(doc)
    open(page_f, 'w', encoding='utf-8').write(doc)

VERSIONS = os.path.join(ROOT, 'versions')

def superseded_versions(slug):
    """[(version, folder)] of the kept earlier versions of a study (versions/<slug>/<version>/), oldest first."""
    d = os.path.join(VERSIONS, slug)
    if not os.path.isdir(d): return []
    vs = [v for v in os.listdir(d) if os.path.isfile(os.path.join(d, v, 'index.html'))]
    return [(v, os.path.join(d, v)) for v in sorted(vs, key=lambda v: [int(x) if x.isdigit() else x for x in re.split(r'[.]', v)])]

def serve_versions():
    """Each kept earlier version at /research/<slug>/v<version>/, unchanged except for a superseded notice, noindex and a
    self-canonical address (versions/README.md; website audit, founder decision Dec 13, 2026)."""
    e = html.escape
    for s in REG['studies']:
        if not s.get('published'): continue
        sj = study_json(s['slug']); cur = str(sj.get('version') or '')
        for v, folder in superseded_versions(s['slug']):
            dest = os.path.join(DIST, 'research', s['slug'], 'v' + v)
            shutil.copytree(folder, dest)
            for card in glob.glob(os.path.join(folder, 'embed', 'finding-v*')):  # a published finding card never moves or changes
                keep = os.path.join(DIST, 'research', s['slug'], 'embed', os.path.basename(card))
                if not os.path.exists(keep): shutil.copy2(card, keep)
            # Embed code and charts that this version published at the study's own embed address stay served there when the
            # current version no longer writes them (a 404 on a chart someone embedded; link audit, Dec 22, 2026).
            for emb in glob.glob(os.path.join(folder, 'embed', '*')):
                keep = os.path.join(DIST, 'research', s['slug'], 'embed', os.path.basename(emb))
                if os.path.isfile(emb) and not os.path.exists(keep):
                    os.makedirs(os.path.dirname(keep), exist_ok=True); shutil.copy2(emb, keep)
            for g in glob.glob(os.path.join(dest, '**', 'index.html'), recursive=True):  # every page in the copy: noindex, self-canonical
                url = S['base_url'] + '/' + os.path.relpath(os.path.dirname(g), DIST).replace(os.sep, '/') + '/'
                d = open(g, encoding='utf-8').read()
                d = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', d, count=1)
                d = re.sub(r'<meta name="robots"[^>]*>', '', d)
                d = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', d)
                d = d.replace('"contactType":"research enquiries"', '"contactType":"research inquiries"')  # site metadata, not kept text (US spelling sitewide, founder Dec 15, 2026)
                open(g, 'w', encoding='utf-8').write(d.replace('</head>', '<meta name="robots" content="noindex"></head>', 1))
            # A kept copy links its own version's data archive, which the current build no longer writes: rebuild it
            # from the kept files (the version's CSVs, data README and CITATION.cff), so the download keeps working.
            kept_page = open(os.path.join(dest, 'index.html'), encoding='utf-8').read()
            for zurl in sorted(set(re.findall(re.escape(S['base_url']) + r'(/data/[^"#?]+\.zip)', kept_page))):
                zpath = os.path.join(DIST, zurl.strip('/'))
                if os.path.exists(zpath): continue
                import zipfile
                os.makedirs(os.path.dirname(zpath), exist_ok=True)
                ddir = os.path.join(folder, 'data')
                with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
                    for csv in sorted(glob.glob(os.path.join(ddir, '**', '*.csv'), recursive=True)):
                        z.write(csv, os.path.relpath(csv, ddir).replace(os.sep, '/'))
                    for extra, name in ((os.path.join(ddir, 'README.md'), 'README.md'), (os.path.join(folder, 'CITATION.cff'), 'CITATION.cff')):
                        if os.path.isfile(extra): z.write(extra, name)
                    z.writestr('LICENSE.txt', f'The data files in this archive are released under CC0 1.0 '
                               f'(https://creativecommons.org/publicdomain/zero/1.0/).\nSource study: {S["base_url"]}/research/{s["slug"]}/v{v}/\n'
                               f'Version: {v} (superseded by {cur}; current version: {S["base_url"]}/research/{s["slug"]}/)\n')
            # A kept copy can link a podcast episode that was live in the build it was taken from but is not in this one
            # (episodes go live only from published releases): keep the words, drop the dead link.
            for g in glob.glob(os.path.join(dest, '**', '*.html'), recursive=True):
                d = open(g, encoding='utf-8').read()
                nd = re.sub(r'<a href="(/podcast/[^"#?]*)"[^>]*>(.*?)</a>',
                            lambda m: m.group(0) if os.path.exists(os.path.join(DIST, m.group(1).strip('/'))) else m.group(2), d, flags=re.S)
                if nd != d: open(g, 'w', encoding='utf-8').write(nd)
            f = os.path.join(dest, 'index.html'); doc = open(f, encoding='utf-8').read()
            later = sorted((c for c in (sj.get('changelog') or []) if str(c.get('version')) == cur and c.get('date')), key=lambda c: c['date'])
            when = f' on {long_date(later[0]["date"])}' if later else ''
            note = (f'<aside class="note superseded" role="note"><p><b>This is version {e(v)} of this study, kept unchanged at this address.</b> '
                    f'It was superseded by version {e(cur)}{when}. <a href="/research/{e(s["slug"])}/">Read the current version</a> · '
                    f'<a href="/research/{e(s["slug"])}/#revisions">What changed</a></p></aside>')
            doc = re.sub(r'(<main[^>]*>)', lambda m: m.group(1) + note, doc, count=1)
            # Same page layout as current studies (founder, Dec 14, 2026: "on all languages, past and future studies"):
            # navigation only, the kept text is unchanged. No earlier-versions line at the top; one slim Contents bar.
            doc = re.sub(r'(?:<!--en-only-->)?<(p|details) class="earlier-versions[^"]*">.*?</\1>(?:<!--/en-only-->)?', '', doc, flags=re.S)
            # Kept versions saved before Dec 26, 2026 still hold the removed in-article sign-up box; no page shows it now.
            doc = re.sub(r'<!--en-only--><aside class="follow-box mid".*?</aside><!--/en-only-->\n?', '', doc, flags=re.S)
            doc = add_kept_citation(add_who_answers(compact_top(doc), s), s, v, str(s.get('date') or '')[:4] or str(dt.date.today().year))
            open(f, 'w', encoding='utf-8').write(doc)

def finish_study_pages():
    """Runs before the translations are built, on the English page, so translations are made from the finished page that
    translate.py prepare/check read (website audit, founder decision Dec 13, 2026). (1) The "Layer 2" / "Layer 3" kickers on the closed sections go, in every language:
    the headings ("Methods and full results", "Research materials, code and data") already say what each holds.
    (2) The English page's date line is generated from the record: any hand-written "Last reassessed <date>" is replaced
    by "Last revised <date>", the latest change in the study's changelog after its publication day, or dropped when
    there is none. (3) The footer is replaced by the current site footer."""
    label = re.compile(r'(<summary class="layer-h">)\s*<span class="label">[^<]*</span>')
    for s in REG['studies']:
        if not s.get('published'): continue
        sj = study_json(s['slug'])
        for f in glob.glob(os.path.join(DIST, '**', 'research', s['slug'], 'index.html'), recursive=True):
            doc = open(f, encoding='utf-8').read(); new = label.sub(r'\1', doc)
            # (3) The site footer as it is today, not as it was when the page was signed (site chrome, not study text).
            new = re.sub(r'<footer>.*?</footer>', lambda m: footer(), new, count=1, flags=re.S)
            new = move_listen_up(add_read_time(standard_version_line(new)))
            if os.path.relpath(f, DIST) == os.path.join('research', s['slug'], 'index.html'):
                lr = last_revised(sj, s.get('date'))
                new = re.sub(r' · Last reassessed [A-Z][a-z]+ \d{1,2}, \d{4}', f' · Last revised {long_date(lr)}' if lr else '', new, count=1)
                if lr and ' · Last revised ' not in new:
                    new = re.sub(r'(<p class="kicker">.*?)(</span></p>)', lambda m: m.group(1) + f' · Last revised {long_date(lr)}' + m.group(2), new, count=1, flags=re.S)
                # "Last revised <date>" moves with every revision-log entry: its own span, kept in English in the
                # translations (<!--tr-keep:inline-->), so a new revision never takes a translated page offline (Dec 19, 2026)
                new = re.sub(r' · Last revised ([A-Z][a-z]+ \d{1,2}, \d{4})\s*</span>(\s*)</p>',
                             r'</span><!--tr-keep:inline--><span class="muted lastrev"> · Last revised \1</span><!--/tr-keep-->\2</p>', new, count=1)
                if ' · Last revised ' in new and 'class="muted lastrev"' not in new:
                    raise SystemExit(f'{s["slug"]}: the page\'s "Last revised" line is not at the end of its version line, so it '
                                     'cannot be kept out of the translations; end the version line with it')
                vs = superseded_versions(s['slug'])
                if vs and 'class="earlier-versions"' not in new:
                    links = ', '.join(f'<a href="/research/{s["slug"]}/v{html.escape(v)}/">version {html.escape(v)}</a>' for v, _ in vs)
                    # Founder, Dec 14, 2026: not at the top of the page; listed in layer 3 with the revision log
                    block = f'<!--en-only--><p class="earlier-versions">Earlier versions of this study: {links}.</p><!--/en-only-->'
                    if '<h3 id="revisions">' in new:
                        new = re.sub(r'(<h3 id="revisions">.*?</p>)', lambda m: m.group(1) + block, new, count=1, flags=re.S)
                    else:
                        new = re.sub(r'(<details class="layer" id="materials">.*?</summary>)', lambda m: m.group(1) + block, new, count=1, flags=re.S)
                new = CLAIM_BOX.add(add_check_claim(add_who_answers(add_layer_citation(add_rerun_links(add_label_key(add_method_notes(add_glance(compact_top(new, s['slug']), s, sj), sj)), s), s), s, sj), s, sj), S, s['slug'])
                new = regroup_layers(layer_contents(new), s)
            if new != doc: open(f, 'w', encoding='utf-8').write(new)

READ_WPM = 230  # words a minute for the "N-minute read" line (founder, Dec 17, 2026; layer 1 only, computed at build)

def read_minutes(doc):
    """Minutes to read layer 1 of a study page: its words from the start of the article to the first closed layer,
    at READ_WPM, rounded, at least 1. Scripts, styles and chart SVGs are not counted."""
    m = re.search(r'<div id="article">(.*?)<details class="layer"', doc, re.S)
    if not m: return 0
    t = re.sub(r'<nav class="layers".*?</nav>|<div class="use-bar".*?</div>|<(script|style|svg|noscript)\b.*?</\1>', ' ', m.group(1), flags=re.S | re.I)
    t = re.sub(r'<details class="toc">.*?</details>', ' ', t, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return max(1, round(len(re.findall(r"[^\W_][\w'’-]*", t)) / READ_WPM))

LISTEN_BLOCK = re.compile(r'<!--tr--><details class="listen">.*?</details><!--/tr-->\n?(?:<!--tr--><p class="shared[^>]*>.*?</p><!--/tr-->\n?)?', re.S)

def move_listen_up(doc):
    """Listen player directly under the "N-minute read" line on every study page (founder, Dec 23, 2026), before the
    standfirst and the lede. Display only: the block is already skipped by translations (<!--tr-->), so no segment changes."""
    m = LISTEN_BLOCK.search(doc)
    r = re.search(r'<p class="readtime[^>]*>[^<]*</p><!--/tr-keep-->', doc)
    if not m or not r or m.start() < r.end(): return doc
    block = m.group(0)
    doc = doc[:m.start()] + doc[m.end():]
    r = re.search(r'<p class="readtime[^>]*>[^<]*</p><!--/tr-keep-->', doc)
    return doc[:r.end()] + '\n' + block.rstrip('\n') + doc[r.end():]

def add_read_time(doc):
    """"N-minute read" under a study's title. Kept as it is by the translations (<!--tr-keep:inline-->), so no
    translation goes offline; localize_release_notes() then writes it in each language after they are built."""
    if 'class="readtime' in doc: return doc
    n = read_minutes(doc)
    if not n: return doc
    return re.sub(r'(</h1>)', lambda m: m.group(1) + f'\n<!--tr-keep:inline--><p class="readtime muted" data-min="{n}">{n}-minute read</p><!--/tr-keep-->', doc, count=1)

# Fixed site labels per language (like CONTENTS_LABEL): {n} is the minutes. The release-days sentence on Get new research.
READ_LABEL = {'es': 'Lectura de {n} min', 'pt': 'Leitura de {n} min', 'zh': '阅读约 {n} 分钟', 'ja': '読了時間 約{n}分',
              'ko': '읽는 시간 약 {n}분', 'tr': '{n} dakikalık okuma', 'vi': 'Đọc trong {n} phút', 'hi': 'पढ़ने में {n} मिनट',
              'id': 'Bacaan {n} menit', 'de': '{n} Minuten Lesezeit'}
RELEASE_LABEL = {
    'es': 'Los nuevos estudios se publican los lunes, martes, jueves y sábados (<a href="/releases/" hreflang="en">calendario de publicaciones</a>).',
    'pt': 'Os novos estudos são publicados às segundas, terças, quintas e sábados (<a href="/releases/" hreflang="en">calendário de publicações</a>).',
    'zh': '新研究在每周一、周二、周四和周六发布（<a href="/releases/" hreflang="en">发布时间表</a>）。',
    'ja': '新しい研究は月曜・火曜・木曜・土曜に公開します（<a href="/releases/" hreflang="en">公開スケジュール</a>）。',
    'ko': '새 연구는 월요일, 화요일, 목요일, 토요일에 공개됩니다(<a href="/releases/" hreflang="en">공개 일정</a>).',
    'tr': 'Yeni çalışmalar pazartesi, salı, perşembe ve cumartesi günleri yayımlanır (<a href="/releases/" hreflang="en">yayın takvimi</a>).',
    'vi': 'Nghiên cứu mới được phát hành vào thứ Hai, thứ Ba, thứ Năm và thứ Bảy (<a href="/releases/" hreflang="en">lịch phát hành</a>).',
    'hi': 'नए अध्ययन सोमवार, मंगलवार, गुरुवार और शनिवार को जारी किए जाते हैं (<a href="/releases/" hreflang="en">रिलीज़ शेड्यूल</a>)।',
    'id': 'Studi baru dirilis setiap Senin, Selasa, Kamis, dan Sabtu (<a href="/releases/" hreflang="en">jadwal rilis</a>).',
    'de': 'Neue Studien erscheinen montags, dienstags, donnerstags und samstags (<a href="/releases/" hreflang="en">Veröffentlichungsplan</a>).'}

def localize_release_notes():
    """Writes the kept "N-minute read" line and the release-days sentence in the language of each translated page
    (they are English on the page until now, so adding them never changes a reviewed translation)."""
    html_lang = {'pt': 'pt-BR', 'zh': 'zh-Hans'}
    for d in READ_LABEL:
        hl = html_lang.get(d, d)
        for f in glob.glob(os.path.join(DIST, d, '**', 'index.html'), recursive=True):
            doc = open(f, encoding='utf-8').read(); new = doc
            new = re.sub(r'<p lang="en" class="readtime muted" data-min="(\d+)">[^<]*</p>',
                         lambda m: f'<p lang="{hl}" class="readtime muted" data-min="{m.group(1)}">{READ_LABEL[d].format(n=m.group(1))}</p>', new)
            new = re.sub(r'<p lang="en" class="relnote">.*?</p>', lambda m: f'<p lang="{hl}" class="relnote">{RELEASE_LABEL[d]}</p>', new, flags=re.S)
            if new != doc: open(f, 'w', encoding='utf-8').write(new)

TOPBAR_CSS = ('<style>nav.layers,.use-bar:not(.use-end){display:none}'
              '.topbar{position:relative;font-family:var(--sans);'
              'font-size:14px;margin:18px 0 26px;padding:8px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}'
              '.topbar summary{cursor:pointer;color:var(--acc);font-weight:600;width:max-content}.topbar details,.topbar summary{margin:0;padding:0}.topbar summary,.topbar .acts{line-height:24px}.topbar .acts{position:absolute;right:0;top:-2px}'
              '.topbar ol{margin:8px 0;padding-left:20px;line-height:1.8}.topbar .deeper{margin:4px 0}.topbar .acts{color:var(--ink3)}.topbar .spec{margin:6px 0 0;color:var(--ink2)}.glance{font-family:var(--sans);font-size:var(--t-small);margin:8px 0 22px;padding:12px 14px;border:1px solid var(--line);border-radius:6px}.glance dl{margin:0;display:grid;grid-template-columns:max-content 1fr;gap:6px 14px}.glance dt{font-weight:600;color:var(--ink2)}.glance dd{margin:0}.glance p{margin:10px 0 0}@media (max-width:600px){.glance dl{grid-template-columns:1fr;gap:2px}.glance dd{margin-bottom:8px}}.layer-toc{font-family:var(--sans);font-size:var(--t-small);margin:10px 0 18px}.layer-toc ol{margin:6px 0;padding-left:20px;line-height:1.8;columns:2 240px}.layer-back{font-family:var(--sans);font-size:var(--t-small)}.layer-toc ul{margin:6px 0;padding-left:20px;line-height:1.8}.layer-toc .m{color:var(--ink3)}.fold{border-top:1px solid var(--line);font-family:var(--sans)}.fold>summary{list-style:none;cursor:pointer;padding:14px 0;display:grid;grid-template-columns:1fr auto;gap:2px 12px;align-items:baseline}.fold>summary::-webkit-details-marker{display:none}.fold>summary .ft{font-weight:650;font-size:1.05rem;color:var(--ink)}.fold>summary .ft::after{content:" +";color:var(--ink3);font-weight:400}.fold[open]>summary .ft::after{content:" \\2212"}.fold>summary .fm{font-size:var(--t-label);color:var(--ink3);white-space:nowrap}.fold>summary .fd{grid-column:1/-1;font-size:var(--t-small);color:var(--ink2);max-width:62ch}.fold .fold-body{padding:0 0 18px}.fold.sub{border:1px solid var(--line);border-radius:6px;padding:0 14px;margin:10px 0 22px}.fold.sub>summary{padding:10px 0}.layer-lead{font-family:var(--sans);font-size:var(--t-body);color:var(--ink2);max-width:62ch;margin:6px 0 14px}.fold.one>.fold-body>h3:first-child{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}@media (max-width:600px){main>p.lede{font-size:var(--t-body);margin-bottom:12px}}</style>')

def glossary_terms(doc, slug, most=8):
    """Glossary entries (tools/glossary.py) for the words a study's article uses: entries first used in this study, then
    any other entry whose term appears in the article (layer 1). Shown as one line in the study's Contents menu (UX audit,
    founder decision Dec 19, 2026: link glossary terms where useful, not every technical word in the text)."""
    start, end = max(doc.find('<main'), 0), doc.find('id="evidence"')
    text = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', doc[start:end if end > start else len(doc)])).lower().split())
    mine, used = [], []
    for x in GLOSSARY.entries(ROOT, REG['studies']):
        names = [x['term']] + re.findall(r'\(([^)]+)\)', x['term'])
        names = [re.sub(r'\s*\([^)]*\)', '', n).strip().lower() for n in names]
        if x.get('study') == slug: mine.append(x)
        elif any(n and re.search(r'(?<![\w-])' + re.escape(n) + r's?(?![\w-])', text) for n in names): used.append(x)
    return (mine + used)[:most]

BEHIND = (('/about/', 'About us'), ('/independence/', 'Independence and funding'), ('/corrections/', 'Corrections'), ('/contact/', 'Contact'))

def behind_line():
    """Who stands behind a study, one quiet line under "For specialists" (expert-reader audit, founder approval Dec 20,
    2026: all 30 simulated experts found "who is responsible" only partly, and a study page linked none of these pages
    from its text). Links only, to pages every build makes
    (build.py --check follows them); never a personal name (BYLINE)."""
    return ('<p class="spec behind">Who is behind this: <a href="#who-answers">Who answers for this study</a> · '
            + ' · '.join(f'<a href="{h}">{html.escape(t)}</a>' for h, t in BEHIND)
            + (f'. {html.escape(d)}' if (d := disclosure()) else '') + '</p>')

WHO_ANSWERS_CHECKED = 'The checks this study received are listed in the audit trail below.'

def who_answers_block(entry, sj=None):
    """"Who answers for this study", the first thing in "Research materials, code and data" (return, sign-up and trust
    audit, founder approval Dec 20, 2026: only 1 of 5 simulated experts found how to complain from the one-line "Who is
    behind this"; with this block all 5 did. It does not raise their trust score, so it is housekeeping). Five fixed lines,
    the same on every study: author of record, how it was checked, how to challenge it and where its changes are
    listed, who pays (site.json study_disclosure, word for word), the published program that read the chain
    where there is one, and a contact. English page only. Never a personal
    name (BYLINE), and no sentence about why there is none: that line lowered trust for simulated newcomers."""
    e = html.escape; sj = sj if sj is not None else study_json(entry['slug'])
    # the negative only while it is true: study.json reviews marked `human` (the same record study_trust reads)
    checked = WHO_ANSWERS_CHECKED + (' AI review is not peer review.' if any(r.get('human') for r in sj.get('reviews') or [])
                                     else ' No outside human expert has reviewed it, and AI review is not peer review.')
    rows = [('Author of record', f'{e(S["name"])}, an independent research project. Its founder chose this question, approved this page '
                                 'and is accountable for it. <a href="/about/">About us</a>'),
            ('Checked by', e(checked) + f' Anyone can download the <a href="/research/{e(entry["slug"])}/materials/">data and code</a> and check or repeat this work.'),
            ('If it is wrong', '<a href="/challenge/">Challenge it</a>. A substantive challenge gets a published response, and a material '
                               f'error gets a dated correction. Every change to this study is listed with its date. <a href="/corrections/#{e(entry["slug"])}">Corrections record</a>')]
    if (d := disclosure()):
        rows.append(('Who pays', f'{e(d)} <a href="{e((S.get("study_disclosure") or {}).get("href") or "/independence/")}">Independence and funding</a>'))
    xh = (sj.get('provenance') or {}).get('scan_script_sha256'); xf = extraction_files().get(xh) if xh else None
    if xf:   # only where the program is already published byte-identical (extraction/); 2 of 5 simulated experts asked for it
        rows.append(('Code that read the chain', f'<code>{e(xf)}</code>, the program that read the blockchain for this study, is published '
                                                 'unchanged with its fingerprint. <a href="/research/extraction/">Extraction code and how to run it</a>'))
    rows.append(('Researchers and press', '<a href="/contact/">Contact us</a>'))
    return ('<!--en-only--><h3 id="who-answers">Who answers for this study</h3><div class="glance who-answers" data-audio="skip"><dl>'
            + ''.join(f'<dt>{e(k)}</dt><dd>{v}</dd>' for k, v in rows) + '</dl></div><!--/en-only-->')

def add_who_answers(doc, entry, sj=None):
    """Puts the block first in the materials layer, before the layer's own section list is built. Once."""
    if 'id="who-answers"' in doc: return doc
    m = re.search(r'<details class="layer" id="materials">.*?<h2 class="vh">.*?</h2>', doc, re.S)
    return doc if not m else doc[:m.end()] + who_answers_block(entry, sj) + doc[m.end():]

def _ledger_row(sha):
    """The protocol-ledger row for a protocol fingerprint, or None."""
    import csv
    f = os.path.join(LEDGER, 'freezes.csv')
    if not sha or not os.path.isfile(f): return None
    with open(f, encoding='utf-8') as fh: return next((r for r in csv.DictReader(fh) if r.get('sha256') == sha), None)

def check_claim_block(entry, sj=None):
    """"Check this claim", the first thing in "Research materials, code and data" (founder approval Dec 21, 2026, for every
    study and every language): where to check this study's numbers, from fields that already exist (study.json protocol,
    provenance and changelog, the protocol ledger). It states no finding and rewords none. Fixed labels are translated
    (about fifteen short segments, the same on every study); every value (dates, block numbers, fingerprints, version, a
    study's own timestamp note) is kept as it is (<!--tr-keep:inline-->), so a new revision never takes a translation
    offline. "Before" or "after" the first run is said only where the protocol ledger records it."""
    e = html.escape; sj = sj if sj is not None else study_json(entry['slug'])
    pr = sj.get('protocol') or {}; pv = sj.get('provenance') or {}; base = f'/research/{entry["slug"]}/materials/'
    def kv(label, value): return f'<dt>{label}</dt><dd><!--tr-keep:inline-->{value}<!--/tr-keep--></dd>'
    def when(v):
        v = str(v).replace('Z', ''); d, _, t = v.partition('T')
        return e(long_date(d)) + (f', {e(t[:5])}' if t else '') + ' UTC'
    rows = []
    if pr.get('file'):
        led = _ledger_row(pr.get('sha256')) or _ledger_row(pr.get('manifest_sha256'))      # a plan frozen in a batch is stamped through the list that holds its fingerprint
        stamp = pr.get('timestamped_utc') or (led or {}).get('block_time_utc')
        if stamp:
            note = (pr.get('timestamp_note') or '').strip()   # the study's own words on a late stamp stay beside the date
            rows.append(kv('Bitcoin timestamp of the plan', when(stamp) + (f'. {e(note)}' if note else '')))
            ps = study_trust(entry)['plan_stamp']   # the plan dated above, not another plan of the same study
            rel = {'before': 'Before the first test run', 'after': 'After the first test run'}.get(ps)
            if rel: rows.append(f'<dt>Timestamp compared with the first test run</dt><dd>{rel}</dd>')
            elif ps == 'during' and (led or {}).get('stamp_vs_run') == 'before':
                rows.append(kv('Timestamp compared with the first test run', 'The plan: before. A later change to its code: during the run.'))
        elif pr.get('timestamp_note'):
            rows.append(kv('Bitcoin timestamp of the plan', e(pr['timestamp_note'].strip())))
        if pr.get('frozen_utc'): rows.append(kv('Plan frozen (our own record)', when(pr['frozen_utc'])))
        if pr.get('sha256'): rows.append(kv('Plan fingerprint (SHA-256)', f'<code>{e(pr["sha256"][:16])}…</code>'))
        rows.append(f'<dt>The plan, in full</dt><dd><a href="{base}#protocol">Protocol and proofs</a> · <a href="/methods/timestamps/">Timestamp record</a></dd>')
    if pv.get('extraction_date'): rows.append(kv('Data read from the blockchain on', e(long_date(pv['extraction_date']))))
    br = pv.get('block_range')
    if isinstance(br, list) and len(br) == 2: rows.append(kv('Blocks read', f'{br[0]:,} to {br[1]:,}'))
    ds = pv.get('data_sha256')
    if isinstance(ds, str): rows.append(kv('Data fingerprint (SHA-256)', f'<code>{e(ds[:16])}…</code>'))
    rows.append(f'<dt>The data and code</dt><dd><a href="{base}#data">Data files</a> · <a href="{base}#code">Code</a></dd>')
    rows.append(kv('Version', e(str(sj.get('version') or entry.get('version') or ''))))
    if entry.get('date'): rows.append(kv('Published', e(long_date(entry['date']))))
    lr = last_revised(sj, entry.get('date'))
    if lr: rows.append(kv('Last revised', e(long_date(lr))))
    rows.append('<dt>Changes since publication</dt><dd><a href="#revisions">What changed</a></dd>')
    return ('<h3 id="check-claim">Check this claim</h3><div class="glance who-answers" data-audio="skip"><dl>'
            + ''.join(rows) + '</dl></div>')

def add_check_claim(doc, entry, sj=None):
    """Puts the box first in the materials layer, before "Who answers for this study". Once."""
    if 'id="check-claim"' in doc: return doc
    m = re.search(r'<details class="layer" id="materials">.*?<h2 class="vh">.*?</h2>', doc, re.S)
    return doc if not m else doc[:m.end()] + check_claim_block(entry, sj) + doc[m.end():]

def disclosure():
    """The funding and interests sentence (site.json study_disclosure; founder, Dec 20, 2026: the sentence already live
    on About and Independence, word for word, no amounts). build.py --check fails when those two pages stop carrying it."""
    return ((S.get('study_disclosure') or {}).get('text') or '').strip()

GLANCE_FIELDS = (('question', 'Question'), ('data', 'Data'), ('sample', 'Sample'), ('measure', 'Measure'), ('result', 'Result'),
                 ('set_in_advance', 'Set in advance'), ('verdicts', 'Verdicts'), ('main_threat', 'Main threat'))
GLANCE_CHECKED = 'A rerun from the published data and AI review (not peer review). Anyone can challenge a finding, and the response is published.'

def glance_block(entry, sj=None):
    """"Study at a glance", the card that opens "Methods and full results" (expert-reader audit, founder approval Dec 20,
    2026: the sample size was only partly found in 15 of 30 simulated expert reads and 22 asked for a short structured
    block). Built from study.json at_a_glance, same fields in the same order on every study; a study without the block
    gets no card. English-only, like the layer's section list, so it adds no translation segments."""
    e = html.escape; sj = sj if sj is not None else study_json(entry['slug']); g = sj.get('at_a_glance') or {}
    rows = []
    for k, label in GLANCE_FIELDS:
        v = g.get(k)
        if not v: continue
        v = '; '.join(str(x) for x in v) if isinstance(v, list) else str(v)
        rows.append(f'<dt>{label}</dt><dd>{e(v)}</dd>')
    if not rows: return ''
    rows.append(f'<dt>Checked by</dt><dd>{e(g.get("checked_by") or GLANCE_CHECKED)}</dd>')
    if (d := disclosure()):
        rows.append(f'<dt>Funding and interests</dt><dd>{e(d)} <a href="{e((S.get("study_disclosure") or {}).get("href") or "/independence/")}">Independence and funding</a></dd>')
    base = f'/research/{entry["slug"]}/materials/'
    links = [f'<a href="{base}#data">Data</a>', f'<a href="{base}#code">Code</a>', f'<a href="{base}#protocol">Protocol</a>', '<a href="#cite">Cite</a>']
    if sj.get('doi'): links.append(f'<a href="https://doi.org/{e(sj["doi"])}">DOI {e(sj["doi"])}</a>')
    return ('<!--en-only--><h3 id="at-a-glance">Study at a glance</h3><div class="glance" data-audio="skip"><dl>' + ''.join(rows)
            + '</dl><p>' + ' · '.join(links) + '</p></div><!--/en-only-->')

def add_glance(doc, entry, sj=None):
    """Puts the card first in "Methods and full results", before the technical summary. Once."""
    if 'id="at-a-glance"' in doc: return doc
    block = glance_block(entry, sj)
    if not block: return doc
    m = re.search(r'<details class="layer" id="evidence">.*?</summary>.*?</h2>', doc, re.S)
    return doc[:m.end()] + block + doc[m.end():] if m else doc

# Which methods notes a study's "Methods and full results" layer links to (notes and email audit, founder approval
# Dec 20, 2026: no study page linked to any note, and readers with background who reached one left with more trust).
# (note slug, link text, rule, where). A rule is None (every study) or a regular expression tried on the study's result
# labels (study.json finding_type and outcome; where 'labels') or on the words of the page's <main> (where 'text').
METHOD_NOTES = (
    ('what-a-full-node-can-and-cannot-tell-us', "what Bitcoin's record can and can't show", None, ''),
    ('why-we-timestamp-protocols', 'why tests are fixed before the results', None, ''),
    ('what-happens-when-a-hypothesis-fails', 'what we do when a prediction fails', r'not supported|unresolved|\bnull\b|narrower|inconclusive|ruled out', 'labels'),
    ('when-is-a-result-economically-meaningful', 'how we judge whether an effect is big enough to matter', r'economically meaningful|large enough to matter|smallest effect', 'text'),
    ('when-a-transaction-is-not-a-payment', 'why a transaction is not a payment', r'\bpayments?\b', 'text'),
)
METHOD_NOTES_MOST = 5

def method_notes_block(sj, text=''):
    """"How to read this study's method": up to METHOD_NOTES_MOST links to the methods notes, chosen by rule. English-only,
    like the card above it, so it adds no translation segment; a note that is not in the build is left out."""
    sj = sj or {}
    labels = f'{sj.get("finding_type") or ""} {sj.get("outcome") or ""}'
    # the study's own words only: <main>, without scripts, styles or structured data (the site's JSON-LD mentions payments)
    main = re.search(r'<main\b.*?</main>', text, re.S)
    plain = re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', ' ', main.group(0) if main else text, flags=re.S))
    always = [(n, t) for n, t, rule, _ in METHOD_NOTES if rule is None]
    # the result-label rules first, then the page-text rules, so a study with a failed prediction always gets that note
    by_label = [(n, t) for n, t, rule, where in METHOD_NOTES if rule and where == 'labels' and re.search(rule, labels, re.I)]
    by_text = [(n, t) for n, t, rule, where in METHOD_NOTES if rule and where == 'text' and re.search(rule, plain, re.I)]
    picks = [(n, t) for n, t in (always + by_label + by_text)
             if os.path.isfile(os.path.join(ROOT, 'content', 'methods-notes', n + '.html'))][:METHOD_NOTES_MOST]
    if not picks: return ''
    return ('<!--en-only--><p class="spec method-notes" data-audio="skip">How to read this study\'s method: '
            + ' · '.join(f'<a href="/methods/notes/{n}/">{html.escape(t)}</a>' for n, t in picks) + '</p><!--/en-only-->')

def guide_example_warnings(dist=None):
    """Examples quoted in the guides that no longer match the study they quote (notes and email audit, founder approval
    Dec 20, 2026: the charts guide gave a chart size and the citing guide a citation key from an earlier version of the
    study). Checks, against the built site: the width and height in a quoted embed snippet and the doubled size quoted
    after it, and every BibTeX key quoted beside a link to a study's cite.bib. Warnings, not failures."""
    dist = dist or DIST; W = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'content', 'methods-notes', '*.html'))):
        t = html.unescape(open(f, encoding='utf-8').read()); name = os.path.basename(f)
        for m in re.finditer(r'/research/([a-z0-9-]+)/embed/([a-z0-9.-]+\.svg)"[^>]*?width="(\d+)" height="(\d+)"', t, re.S):
            svg = os.path.join(dist, 'research', m.group(1), 'embed', m.group(2))
            vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', open(svg, encoding='utf-8').read(600)) if os.path.isfile(svg) else None
            if not vb: continue
            if (m.group(3), m.group(4)) != vb.groups():
                W.append(f'{name}: quotes {m.group(2)} as {m.group(3)} by {m.group(4)}; the live chart is {vb.group(1)} by {vb.group(2)}')
            for d in re.finditer(r'gives a ([\d,]+) by ([\d,]+) pixel image', t):
                want = (f'{2 * int(vb.group(1)):,}', f'{2 * int(vb.group(2)):,}')
                if d.groups() != want:
                    W.append(f'{name}: says doubling gives {d.group(1)} by {d.group(2)} pixels; from the live chart it is {want[0]} by {want[1]}')
        bib = re.search(r'/research/([a-z0-9-]+)/cite\.bib', t)
        live = os.path.join(dist, 'research', bib.group(1), 'cite.bib') if bib else ''
        if os.path.isfile(live):
            keys = set(re.findall(r'^@\w+\{([^,]+),', open(live, encoding='utf-8').read(), re.M))
            for k in sorted(set(re.findall(r'@\w+\{([A-Za-z0-9_-]+),', t)) | set(re.findall(r'\\cite\{([A-Za-z0-9_-]+)\}', t))):
                if k not in keys:
                    W.append(f'{name}: quotes citation key {k}; the live cite.bib has {", ".join(sorted(keys))}')
    return W

def add_method_notes(doc, sj):
    """Puts the links after the "Study at a glance" card, or first in "Methods and full results" when there is no card. Once."""
    if 'class="spec method-notes"' in doc: return doc
    block = method_notes_block(sj, doc)
    if not block: return doc
    m = (re.search(r'<h3 id="at-a-glance">.*?</div><!--/en-only-->', doc, re.S)
         or re.search(r'<details class="layer" id="evidence">.*?</summary>.*?</h2>', doc, re.S))
    return doc[:m.end()] + block + doc[m.end():] if m else doc

# The key for our own labels (expert-reader audit, founder approval Dec 20, 2026: simulated experts did not know "ruled
# out", "frozen protocol", "confirmed, narrower" or "territory", and no public page defined the outcome words). The
# definitions live in glossary.json, taken from where each is already fixed; this line only links to them. Glossary ids
# in the order shown; an entry that is not shown today (its study is not published) is left out.
LABEL_KEY = ('research-outcome', 'supported-unresolved', 'confirmed-narrower', 'frozen-protocol', 'smallest-effect',
             'interval-95', 'territory')

def label_key_block():
    shown = {x['id']: x for x in GLOSSARY.entries(ROOT, REG['studies'])}
    picks = [shown[i] for i in LABEL_KEY if i in shown]
    if not picks: return ''
    return ('<!--en-only--><p class="spec label-key" data-audio="skip">What our labels mean: '
            + ' · '.join(f'<a href="/glossary/#{html.escape(x["id"])}">{html.escape(x["term"].lower() if x["id"] != "interval-95" else x["term"])}</a>'
                         for x in picks) + '</p><!--/en-only-->')

def add_label_key(doc):
    """Puts the links under the "Research outcome" line of "Methods and full results". English-only, so it adds no
    translation segment. Once."""
    if 'class="spec label-key"' in doc: return doc
    m = re.search(r'<p class="outcome">.*?</p>', doc, re.S)
    block = label_key_block() if m else ''
    return doc[:m.end()] + '\n' + block + doc[m.end():] if block else doc

REPO_SLUG = 'theeconomicnode/theeconomicnode'
CITE_MARK = re.compile(r'<!--\s*how-to-cite\s*-->')

def _layer_citation(text, bib=None):
    # <!--tr-keep-->: shown in English on translated pages, and a DOI arriving later never takes a translation offline
    # BibTeX shown here, not only behind the Cite link (12 of 100 simulated readers asked for it, Dec 21, 2026)
    return ('<!--tr-keep--><h3 id="how-to-cite">How to cite</h3><div class="cite note"><pre tabindex="0">' + html.escape(text)
            + '</pre>' + (('<p class="muted">BibTeX:</p><pre class="bib" tabindex="0">' + html.escape(bib) + '</pre>') if bib else '')
            + '<p class="muted">Other formats' + ('' if bib else ' and BibTeX') + ' (RIS for Zotero, Mendeley and EndNote): <a href="#cite">Cite</a>.</p></div><!--/tr-keep-->')

def add_layer_citation(doc, entry):
    """One citation per study (expert-reader audit, founder approval Dec 20, 2026: every study carried a hand-written
    "How to cite" in the materials layer that disagreed with the "Cite" button on title, version or DOI). A page that
    carries the marker <!-- how-to-cite --> in its materials layer gets the same record the Cite button shows, so the
    DOI appears there when it is assigned and the version can never differ. Kept in English on translated pages."""
    if not CITE_MARK.search(doc): return doc
    rec = CORPUS.study_record(ROOT, S, REG, entry)
    bib = REUSE.bibtex_text(ROOT, S, entry)
    return CITE_MARK.sub(lambda m: _layer_citation(rec['citation'], bib), doc, count=1)

def add_rerun_links(doc, entry):
    """Rebuild script and reproduce notebook, listed on the study page (coordinator request, Dec 28, 2026: the notebooks in
    notebooks/ and the code/rebuild.py of every study were not linked from the page). Generated from the files that exist, so
    a link can never point at nothing; English page only, so no translation segment changes."""
    if not CITE_MARK.search(doc): return doc
    slug = entry['slug']
    if not os.path.isfile(os.path.join(ROOT, 'studies', slug, 'code', 'rebuild.py')): return doc
    b = f'/research/{slug}'
    nb = os.path.isfile(os.path.join(ROOT, 'notebooks', f'{slug}.ipynb'))
    with open(os.path.join(ROOT, 'studies', slug, 'study.json'), encoding='utf-8') as f:
        what = json.load(f).get('rebuild_redraws') or 'every chart and table in this study'   # a study whose script redraws less says so
    line = (f'<p><b>Rerun it.</b> The <a href="{b}/code/rebuild.py">rebuild script</a> redraws {what} from the published data'
            + (f'. The <a href="https://github.com/{REPO_SLUG}/blob/main/notebooks/{slug}.ipynb">notebook</a> walks through it step by step.' if nb else '.') + '</p>')
    return CITE_MARK.sub(lambda m: '<!--en-only-->' + line + '<!--/en-only-->' + m.group(0), doc, count=1)

def add_kept_citation(doc, entry, v, year):
    """The same marker on a kept earlier version (/research/<slug>/v<N>/): that version's own citation, from the kept
    page's title, its version number and its own address, so an archived page never loses "How to cite"."""
    if not CITE_MARK.search(doc): return doc
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', doc, re.S)
    title = html.unescape(re.sub(r'<[^>]+>', '', h1.group(1))).strip() if h1 else entry.get('title', '')
    text = f'{S.get("name", "The Economic Node")} ({year}). {title} (version {v}). {S["base_url"]}/research/{entry["slug"]}/v{v}/'
    return CITE_MARK.sub(lambda m: _layer_citation(text).replace('<a href="#cite">Cite</a>', f'<a href="/research/{html.escape(entry["slug"])}/#cite">the current version</a>'), doc, count=1)

def layer_contents(doc):
    """A short list of sections at the top of each deeper layer, and a link back to the article at its end (reading
    audit, founder decision Dec 20, 2026: layer 2 is a closed block of 3,000 to 5,500 words in 10 to 14 sections with
    no list of them). Built from the layer's own h3 headings; a heading with no id gets one from its words. English
    page only, like the Contents line."""
    if 'class="layer-toc"' in doc: return doc
    for lid in ('evidence', 'materials'):
        m = re.search(r'<details class="layer" id="%s">.*?</summary>' % lid, doc, re.S)
        if not m: continue
        depth, end = 1, -1                          # the layer's own closing tag, past any details inside it
        for t in re.finditer(r'<details\b|</details>', doc[m.end():]):
            depth += 1 if t.group(0) != '</details>' else -1
            if depth == 0: end = m.end() + t.end(); break
        if end < 0: continue
        body, seen, items = doc[m.end():end], set(re.findall(r'\bid="([^"]+)"', doc)), []
        def head(h):
            attrs, text = h.group(1), h.group(2)
            plain = html.unescape(re.sub(r'<span>.*?</span>|<[^>]+>', '', text)).strip()
            i = re.search(r'\bid="([^"]+)"', attrs)
            if i: hid = i.group(1)
            else:
                hid = base = lid[0] + '-' + re.sub(r'[^a-z0-9]+', '-', plain.lower()).strip('-')[:48]
                n = 2
                while hid in seen: hid, n = f'{base}-{n}', n + 1
                seen.add(hid); attrs += f' id="{hid}"'
            items.append((hid, plain))
            return f'<h3{attrs}>{text}</h3>'
        body = re.sub(r'<h3([^>]*)>(.*?)</h3>', head, body, flags=re.S)
        if len(items) < 3: continue
        toc = ('<!--en-only--><nav class="layer-toc" aria-label="Sections of this layer" data-audio="skip"><b>In this layer</b><ol>'
               + ''.join(f'<li><a href="#{i}">{html.escape(t)}</a></li>' for i, t in items) + '</ol></nav><!--/en-only-->')
        back = '<!--en-only--><p class="layer-back" data-audio="skip"><a href="#article">Back to the article</a></p><!--/en-only-->'
        k = body.find('</h2>')                      # after the layer's own (visually hidden) heading
        k = k + 5 if k >= 0 else 0
        j = body.rfind('</details>')                # the layer's closing tag
        if j < 0: continue
        body = body[:k] + toc + body[k:j] + back + body[j:]
        doc = doc[:m.end()] + body + doc[end:]
    return doc

# Regrouped layers (founder approval, Dec 21, 2026, after 200 simulated readers on #1 and F19; audits/study-sections-sim-2026-12-21):
# the two closed layers keep every word but open on the blocks readers used and fold the rest into labelled groups.
# English page only, like the layer's section list: fold titles are kept in English on translated pages (tr-keep), so no
# segment of any translation changes.
LAYER_FOLDS = {
    'evidence': (
        ('defs', 'Definitions, data and comparability', 'Definitions, where the data comes from, and how the measures were built and compared.'),
        ('tests', 'Tests, results and uncertainty', 'The tests set in advance, their results, how uncertain the numbers are, and what was checked after the run.'),
        ('robust', 'Robustness and alternatives', 'Alternative explanations, sensitivity checks and the table of what survives them.'),
        ('prior', 'Prior work: what this adds', 'The sources we compared against and what this study adds to them. For readers who need the literature.'),
        ('ref', "Further detail and the article's longer wording", "Chart notes, the article's sections in full and other detail. Some of it repeats the article."),
    ),
}
_EV_PRIOR = re.compile(r'adds-to-earlier-work')
_EV_ROBUST = re.compile(r'sensitiv|volatil|alternativ|robust|construction check|specification|made-up|other explanations', re.I)
_EV_DEFS = re.compile(r'^(definitions|data source|how we (measured|counted)|what we measured|can the two measures|where .six confirmations|why round amounts)', re.I)
_EV_TESTS = re.compile(r'\bresults?\b|fixed before|tested, before|we tested|^full results|results by|by (year|era|period|band)|each currency|uncertain|checked after|value velocity|turnover by|measured two ways|correction history|why the numbers changed', re.I)

# The plain lead at the top of each opened layer (founder, Dec 21, 2026: what the section is for, who it is for, and that a reader
# can skip it; chosen from 10 variants per section by the newcomer gate, English only so no translation changes).
LAYER_LEAD = S.get('layer_leads') or {}   # site.json layer_leads: evidence, materials

# A link to a block inside a closed fold opens the folds around it (browsers that do not do it themselves).
FOLD_JS = ('<!--en-only--><script>(function(){function o(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;var e=document.getElementById(h);'
           'for(var d=e&&e.closest("details");d;d=d.parentElement&&d.parentElement.closest("details"))d.open=true;if(e)e.scrollIntoView()}'
           'addEventListener("hashchange",o);if(document.readyState!=="loading")o();else addEventListener("DOMContentLoaded",o)})();</script><!--/en-only-->')

def _plain_words(t): return len(re.sub(r'<[^>]+>', ' ', t).split())

def _fold(fid, title, blurb, inner, sub=False, one=False):
    n = _plain_words(inner)
    return (f'<details class="fold{" sub" if sub else ""}{" one" if one else ""}" id="{fid}"><summary>'
            f'<!--tr-keep:inline--><span class="ft">{html.escape(title)}</span><span class="fm">{n:,} words</span>'
            f'<span class="fd">{html.escape(blurb)}</span><!--/tr-keep--></summary><div class="fold-body">{inner}</div></details>')

def regroup_layers(doc, entry=None):
    """Opens each closed layer on the blocks readers used and puts the rest in labelled folds. Idempotent; returns the
    page unchanged when a layer's blocks cannot be split cleanly (a comment pair that spans two headings)."""
    if 'class="fold' in doc: return doc
    for lid in ('evidence', 'materials'):
        m = re.search(r'<details class="layer" id="%s">.*?</summary>' % lid, doc, re.S)
        if not m: continue
        depth, end = 1, -1
        for t in re.finditer(r'<details\b|</details>', doc[m.end():]):
            depth += 1 if t.group(0) != '</details>' else -1
            if depth == 0: end = m.end() + t.start(); break
        if end < 0: continue
        body = doc[m.end():end]
        sec = re.search(r'<section aria-label="([^"]*)">\s*<h2 class="vh">(.*?)</h2>', body, re.S)
        if not sec: continue
        lead = body[:sec.start()]                      # anything between the layer's summary and its section (earlier-versions line)
        rest = body[sec.end():]
        rest = re.sub(r'<!--en-only--><nav class="layer-toc".*?</nav><!--/en-only-->', '', rest, flags=re.S)
        rest = re.sub(r'<!--en-only--><p class="layer-back".*?</p><!--/en-only-->', '', rest, flags=re.S)
        rest = rest.replace('</section>', '')
        lit = re.search(r'<!--en-only--><div class="lit-std">.*?</div><!--/en-only-->', rest, re.S)
        if lit: rest = rest.replace(lit.group(0), '', 1)   # the prior-work table follows the last block; it goes with "Prior work"
        # split at each <h3>, keeping a comment marker that opens just before it with its block
        cuts = []
        for h in re.finditer(r'<h3\b', rest):
            i = h.start()
            mk = re.search(r'(?:<!--(?:en-only|tr-keep(?::\w+)?)-->)\s*$', rest[:i])
            cuts.append(mk.start() if mk else i)
        if len(cuts) < 3: continue
        pre, blocks = rest[:cuts[0]], [rest[a:b] for a, b in zip(cuts, cuts[1:] + [len(rest)])]
        ok = all(b.count('<!--en-only-->') == b.count('<!--/en-only-->') and len(re.findall(r'<!--tr-keep', b)) == b.count('<!--/tr-keep-->')
                 and b.count('<details') == b.count('</details>') for b in blocks)
        if not ok: continue
        info = []
        for b in blocks:
            h = re.search(r'<h3([^>]*)>(.*?)</h3>', b, re.S)
            bid = (re.search(r'\bid="([^"]+)"', h.group(1)) or [None, ''])[1]
            info.append((bid, html.unescape(re.sub(r'<[^>]+>', '', h.group(2))).strip(), b))
        opened, folds = [], collections.OrderedDict()
        if lid == 'evidence':
            gl = None
            for bid, title, b in info:
                if bid == 'technical-summary':
                    opened.append(('fold', _fold('technical-summary-fold', 'Full technical summary',
                                                 'The method and results in one paragraph, for readers who want it verbatim.', b, sub=True, one=True)))
                elif bid in ('at-a-glance', 'outcome', 'findings', 'limits'): opened.append(('open', b))
                else:
                    if _EV_PRIOR.search(bid or ''): k = 'prior'
                    elif bid == 'what-survives' or _EV_ROBUST.search(title): k = 'robust'
                    elif bid in ('e-definitions', 'e-definitions-and-rules', 'data-source') or _EV_DEFS.search(title): k = 'defs'
                    elif _EV_TESTS.search(title): k = 'tests'
                    else: k = 'ref'
                    folds.setdefault(k, []).append(b)
            if not any(x[0] == 'open' for x in opened): continue
        else:
            for bid, title, b in info:
                if bid in ('who-answers', 'data-and-code', 'how-to-cite', 'set-in-advance'): opened.append(('open', b))
                elif bid == 'how-checked' or title.startswith('Audit trail'):
                    t = re.search(r'(?:<div class="tblwrap"[^>]*>\s*)?<table\b.*?</table>(?:\s*</div>)?', b, re.S)
                    if t and bid == 'how-checked':
                        b = b[:t.start()] + _fold('checklist-fold', 'The checklist: every check and its date', 'Each check, with its date and outcome, in one table.', t.group(0), sub=True) + b[t.end():]
                    opened.append(('open', b))
                elif bid in ('measures-used', 'signed-files', 'archives'): folds.setdefault('files', []).append(b)
                elif bid == 'revisions': folds.setdefault('revisions', []).append(b)
                else: opened.append(('open', b))
            if not any('id="who-answers"' in x[1] or 'id="data-and-code"' in x[1] for x in opened): continue
        out = [lead, f'<section aria-label="{sec.group(1)}"><h2 class="vh">{sec.group(2)}</h2>']
        toc = []
        for kind, b in opened:
            bid = (re.search(r'<h3[^>]*\bid="([^"]+)"[^>]*>(.*?)</h3>', b, re.S))
            if kind == 'open' and bid: toc.append((bid.group(1), html.unescape(re.sub(r'<[^>]+>', '', bid.group(2))).strip(), ''))
        if lid == 'evidence':
            fold_out = []
            for fid, title, blurb in LAYER_FOLDS['evidence']:
                bl = folds.get(fid)
                if not bl: continue
                if fid == 'tests' and str((entry or {}).get('finding_type', '')).startswith('descriptive (class D'):
                    title, blurb = 'Results in full', 'Every table, and what was fixed before the run. This study describes; it ran no tests.'   # F72: nothing was a preset test
                inner = ''.join(bl)
                if fid == 'prior' and lit: inner += lit.group(0)
                f = _fold('f-' + fid, title, blurb, inner)
                fold_out.append(f); toc.append(('f-' + fid, title, f'{_plain_words(inner):,} words'))
            if lit and 'prior' not in folds: fold_out.append(lit.group(0))
            tail = ''.join(fold_out)
        else:
            fo = []
            if folds.get('files'):
                inner = ''.join(folds['files']); fo.append(_fold('f-files', 'Measures, signed files and independent copies', 'Shared definitions, checksums and signatures, and copies held outside this site.', inner))
                toc.append(('f-files', 'Measures, signed files and independent copies', f'{_plain_words(inner):,} words'))
            if folds.get('revisions'):
                inner = ''.join(folds['revisions']); fo.append(_fold('f-revisions', 'Revision log', 'Every change to this study after publication, with its reason and whether it affects the conclusion.', inner, one=True))
                toc.append(('f-revisions', 'Revision log', f'{_plain_words(inner):,} words'))
            tail = ''.join(fo)
        nav = ('<!--en-only--><nav class="layer-toc" aria-label="Sections of this layer" data-audio="skip"><b>In this section</b><ul>'
               + ''.join(f'<li><a href="#{html.escape(i)}">{html.escape(t)}</a>' + (f' <span class="m">· {html.escape(w)}</span>' if w else '') + '</li>' for i, t, w in toc)
               + '</ul></nav><!--/en-only-->')
        out.append((f'<!--en-only--><p class="layer-lead">{html.escape(LAYER_LEAD[lid])}</p><!--/en-only-->' if LAYER_LEAD.get(lid) else '')); out.append(nav); out.append(pre); out += [x[1] for x in opened]; out.append(tail); out.append('</section>')
        if lid == 'materials': out.append(FOLD_JS)
        out.append('<!--en-only--><p class="layer-back" data-audio="skip"><a href="#article">Back to the article</a></p><!--/en-only-->')
        doc = doc[:m.end()] + '\n' + ''.join(out) + doc[end:]
    return doc

def compact_top(doc, slug=None):
    """One slim line between "In 30 seconds" and the article (founder, Dec 14, 2026: the three-parts menu, the section
    list and the "Use this study" box read as busy and repetitive). English page only: "Contents" opens the article's
    sections and the two deeper layers; Cite, Data and Ask your AI sit on the right. The old layers menu and top use bar
    stay in the HTML for translated pages and checks, hidden by the bar's own CSS (inside the English-only block, so translated pages keep them)."""
    if 'class="topbar"' in doc: return doc
    m = re.search(r'<nav class="layers"[^>]*>(.*?)</nav>\n?', doc, re.S)
    if not m: return doc
    deeper = [(h, re.sub(r'^\s*\d+\s*·\s*', '', html.unescape(t)).strip()) for h, t in re.findall(r'<a href="(#(?:evidence|materials))">(.*?)</a>', m.group(1))]
    toc = re.search(r'<!--en-only--><details class="toc"><summary>[^<]*</summary>(<ol>.*?</ol>)</details><!--/en-only-->\n?', doc, re.S)
    ub = re.search(r'<div class="use-bar" data-audio="skip">(.*?)</div>', doc, re.S)
    dl = re.search(r'<a href="([^"]+)" download>', ub.group(1)) if ub else None
    acts = ['<a href="#cite">Cite</a>'] + ([f'<a href="{dl.group(1)}" download>Data</a>'] if dl else []) + ['<a href="#ask-ai">Ask your AI</a>']
    bar = ('<!--en-only--><div class="topbar" data-audio="skip"><details class="contents"><summary>Contents</summary>'
           + (toc.group(1) if toc else '')
           + ('<p class="deeper">Go deeper: ' + ' · '.join(f'<a href="{h}">{html.escape(t)}</a>' for h, t in deeper) + '</p>' if deeper else '')
           + (lambda g: ('<p class="deeper gloss">Words used here, in our <a href="/glossary/">glossary</a>: '
                         + ' · '.join(f'<a href="/glossary/#{html.escape(x["id"])}">{html.escape(x["term"])}</a>' for x in g) + '</p>') if g else '')(
               glossary_terms(doc, slug) if slug else [])
           + '</details><span class="acts">' + ' · '.join(acts) + '</span>'
           # Reading audit, founder decision Dec 20, 2026: the two deeper layers were only reachable through the closed
           # "Contents" or the end of the page, so a specialist could not tell they exist. One quiet line names them.
           + ('<p class="spec">For specialists: ' + ' · '.join(f'<a href="{h}">{html.escape(t)}</a>' for h, t in deeper) + '</p>' if deeper else '')
           + behind_line()
           + '</div>' + TOPBAR_CSS + '<!--/en-only-->\n')
    if toc: doc = doc[:toc.start()] + doc[toc.end():]
    return doc[:m.end()] + bar + doc[m.end():]

CONTENTS_LABEL = {'es': 'Contenido', 'pt': 'Sumário', 'zh': '目录', 'ja': '目次', 'ko': '목차',
                  'tr': 'İçindekiler', 'vi': 'Mục lục', 'hi': 'विषय-सूची', 'id': 'Daftar isi', 'de': 'Inhalt'}

def compact_top_translated():
    """The same slim Contents line on translated study pages (founder, Dec 14, 2026: "we're not translating anything,
    just moving"). Built after translation from the translated page itself: its own section headings and its own
    (already translated) layer names; only the one-word "Contents" label is fixed per language, like the page's
    other site labels. Translated pages have no Cite / Data / Ask your AI bar (those are English files), so none here."""
    for s in REG['studies']:
        if not s.get('published'): continue
        for d, label in CONTENTS_LABEL.items():
            f = os.path.join(DIST, d, 'research', s['slug'], 'index.html')
            if not os.path.isfile(f): continue
            doc = open(f, encoding='utf-8').read()
            if 'class="topbar"' in doc: continue
            m = re.search(r'<nav class="layers"[^>]*>(.*?)</nav>\n?', doc, re.S)
            end = doc.find('<details class="layer"')
            if not m or end < 0: continue
            deeper = [(h, re.sub(r'^\s*\d+\s*·\s*', '', t).strip()) for h, t in re.findall(r'<a href="(#(?:evidence|materials))">(.*?)</a>', m.group(1))]
            heads = re.findall(r'<h2[^>]*\bid="([^"]+)"[^>]*>(.*?)</h2>', doc[m.end():end], re.S)
            items = ''.join(f'<li><a href="#{i}">{re.sub(r"<[^>]+>", "", t).strip()}</a></li>' for i, t in heads)
            bar = ('<div class="topbar" data-audio="skip"><details class="contents"><summary>' + label + '</summary>'
                   + (f'<ol>{items}</ol>' if items else '')
                   + ('<p class="deeper">' + ' · '.join(f'<a href="{h}">{t}</a>' for h, t in deeper) + '</p>' if deeper else '')
                   + '</details></div>' + TOPBAR_CSS + '\n')
            open(f, 'w', encoding='utf-8').write(doc[:m.end()] + bar + doc[m.end():])

def short_path(slug):
    """The short address printed on every chart image posted to social media: /s/<code>/ (tools/shortlink.py; letters
    only, never an internal study number, founder Dec 16, 2026)."""
    return f'/s/{SHORT.code(slug)}/'

def short_links():
    """Redirect pages /s/<code>/ -> the study page, so a screenshot of any of our charts leads back to its study; the
    numeric links used before Dec 16, 2026 keep redirecting."""
    pages = [(short_path(s['slug']), s) for s in REG['studies'] if s.get('published')]
    pages += [(f'/s/{n}/', s) for n, slug in SHORT.LEGACY.items() for s in REG['studies'] if s['slug'] == slug and s.get('published')]
    # Since Dec 28, 2026 (founder) the printed address has no "/s/": theeconomicnode.com/<code>. Both forms redirect, so every
    # earlier link keeps working. A code that is also a real page or folder fails the build rather than print a dead link.
    root = []
    for path, s in list(pages):
        if path.startswith('/s/') and not path[3:-1].isdigit():
            if os.path.exists(os.path.join(DIST, path[3:].strip('/'))): sys.exit(f'short code "{path[3:-1]}" collides with a page or folder of the site; set "short" in studies.json')
            root.append((path[2:], s))
    pages += root
    for path, s in pages:
        to = f'{S["base_url"]}/research/{s["slug"]}/'; e = html.escape(to)
        dest = os.path.join(DIST, path.strip('/'), 'index.html')
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'w', encoding='utf-8').write(
            f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(s.get("title", "Study"))}</title>'
            f'<meta name="robots" content="noindex"><link rel="canonical" href="{e}"><meta http-equiv="refresh" content="0; url={e}">'
            f'</head><body><p><a href="{e}">{e}</a></p></body></html>\n')

def build():
    if os.path.exists(DIST): shutil.rmtree(DIST)
    os.makedirs(DIST)
    raws = []
    for d, _, fs in os.walk(os.path.join(ROOT, 'content')):
        for fn in sorted(fs):
            if not fn.endswith('.html'): continue
            raw = open(os.path.join(d, fn), encoding='utf-8').read()
            m = re.match(r'<!--(\{.*?\})-->\n', raw, re.S)
            raws.append((json.loads(m.group(1)), raw[m.end():]))
    published = {s['path'] for s in MEDIA.N.sources()}
    EPISODES[:] = [e for e in MEDIA.live_episodes() if e['source'] in published]
    NOTES[:] = sorted((m for m, _ in raws if m.get('kind') == 'methods-note'), key=lambda m: m['date'], reverse=True)
    pages = []
    for meta, body in sorted(raws, key=lambda r: r[0]['path']):
        if meta.get('kind') == 'methods-note':
            meta.setdefault('og_type', 'article'); body = note_page(meta, body)
        pages.append((meta, subs(body)))
    pages.append(({'title': 'Research', 'seo_title': f'Studies of money, seen through Bitcoin | {S["name"]}',
                   'description': "Browse empirical studies of Bitcoin's monetary structure, economic behavior, transaction costs and changing use, with findings, data and code.",
                   'path': '/research/', 'nav': 'research'}, register_body()))
    if EPISODES:
        pages.append(({'title': 'Podcast', 'seo_title': f'Bitcoin research podcast | {S["name"]}',
                       'description': 'Listen to published Economic Node studies, read aloud from the original text with transcripts and a disclosed AI voice.',
                       'path': '/podcast/'}, podcast_body()))
    for s in REG['studies']:
        if s.get('published') and os.path.isdir(os.path.join(ROOT, 'studies', s['slug'])):
            pages += materials_pages(s)
    if extraction_files():
        pages.append(({'title': 'Extraction code', 'nav': 'research', 'path': '/research/extraction/',
                       'seo_title': f'Bitcoin blockchain extraction code | {S["name"]}',
                       'description': 'The programs that read the Bitcoin blockchain from our full node into the aggregate data behind our studies, with fingerprints and how to run them.'},
                      extraction_body()))
    if os.path.isfile(os.path.join(LEDGER, 'freezes.csv')):
        pages.append(({'title': 'Protocol timestamp record', 'nav': 'methods', 'path': '/methods/timestamps/',
                       'seo_title': f'Protocol timestamp record | {S["name"]}',
                       'description': 'Every research protocol we froze, with its Bitcoin timestamp and whether that timestamp came before or after the run.'},
                      timestamps_body()))
    pages.append(({'title': 'Corrections and revisions', 'path': '/corrections/', 'nav': 'research',
                   'seo_title': f'Corrections to our Bitcoin research | {S["name"]}',
                   'description': 'Every correction and revision to The Economic Node\'s published research: what changed, when, why and whether it affects a conclusion.'}, corrections_body()))
    if support_on():
        sc = support_cfg()
        rails = ('by card, bitcoin or Lightning' if sc['monthly'] or sc['once'] else 'with an on-chain bitcoin or Lightning contribution')
        pages.append(({'title': 'Support the research', 'path': '/support/', 'seo_title': f'Support independent Bitcoin research | {S["name"]}',
                       'description': f"Support independent research into Bitcoin's economy {rails}. No membership or special access."}, support_body()))
    pages.append(({'title': 'Thank you for your support', 'path': '/thank-you/', 'noindex': True,
                   'description': 'Thank you for supporting The Economic Node\'s independent research into Bitcoin as an economic system.'}, thanks_body()))
    pages.append(({'title': 'Media kit', 'path': '/media-kit/', 'seo_title': f'Media kit for journalists | {S["name"]}',
                   'description': 'For journalists and writers: our key Bitcoin economics findings with their qualifications, charts free to use, how to credit and cite us, and media contact.'},
                  media_kit_body()))
    pages += chart_pages()
    pages += chartbook_pages()
    pages.append(releases_page())
    pages.append(data_page())
    pages.append(({'title': 'Bitcoin economics research index', 'path': '/research-index/', 'nav': 'research', 'ld_list': RINDEX.ld(S, ROOT),
                   'seo_title': f'Bitcoin economics research index | {S["name"]}',
                   'description': 'Papers and reports on Bitcoin economics with full credit to their authors, and plain notes on what each found and how solid its evidence is.'},
                  RINDEX.body(S, ROOT)))
    # Explore the research: the ring map of how our studies connect (founder decision, December 28, 2026;
    # tools/explorer.py). Only published studies, stated links and untested questions; never topic similarity.
    # Launched on the founder's go of December 28, 2026, right after study 22 (EXPLORER.live).
    if EXPLORER.live(sum(1 for x in REG['studies'] if x.get('published'))):
        pages.append(({'title': 'Bitcoin research map', 'path': '/research/explore/', 'nav': 'research', 'wide': True,
                       'noindex': os.environ.get('TEN_EXPLORER_PREVIEW') == '1',
                       'seo_title': 'Bitcoin Research Map: How Our Economic Studies Connect',
                       'description': 'Explore our Bitcoin research map: how our economic studies connect, what each one found, and the open questions between them.',
                       'ld_list': EXPLORER.ld(ROOT, S, relations_graph())},
                      EXPLORER.body(ROOT, S, relations_graph())))
    # Reading paths and TEN operational definitions (founder decision, December 17, 2026; tools/reading_paths.py,
    # tools/glossary.py). Booked releases come from the same source as /releases/, so a "Coming" step never shows a
    # study that the research program page does not.
    pages.extend(QUESTIONS.pages(S, ROOT, REG))  # question list + answer pages, behind questions.json pages_live (tools/questions.py)
    pages.append(({'title': 'Start here', 'path': '/reading-paths/', 'nav': 'start',
                   'ld_list': RPATHS.ld(S, ROOT, REG, CHARTBOOK.releases(ROOT)),
                   'seo_title': f'Start here: Bitcoin as an economy | {S["name"]}',
                   'description': 'New here? Start with a plain question about money, like is bitcoin spent or saved, and see what our studies found and what they can\'t show.'},
                  QUESTIONS.start_link(RPATHS.body(S, ROOT, REG, CHARTBOOK.releases(ROOT),
                              EXPLORER.card(ROOT, S, relations_graph(), sum(1 for x in REG['studies'] if x.get('published'))),
                              home_signup('/reading-paths/', 'sub-email-start', '')))))
    pages.append(({'title': 'Glossary of Bitcoin and money terms', 'path': '/glossary/', 'nav': 'research',
                   'ld_list': GLOSSARY.ld(S, ROOT, REG['studies']),
                   'seo_title': f'Glossary of Bitcoin and money terms | {S["name"]}',
                   'description': 'What our Bitcoin measures and key words mean, in plain language, exactly how we count them, their limits and how to cite each one.'},
                  GLOSSARY.body(S, ROOT, REG['studies'])))
    if MEASURES['measures']:
        pages.append(({'title': 'Measures', 'nav': 'methods', 'path': '/methods/measures/',
                       'seo_title': f'Bitcoin research measures and definitions | {S["name"]}',
                       'description': 'The measures our Bitcoin studies use, with stable names, versioned definitions and the studies that use each one.'}, measures_body()))
    if os.path.isfile(os.path.join(LEDGER, 'freezes.csv')):
        dst = os.path.join(DIST, 'methods', 'timestamps'); os.makedirs(dst, exist_ok=True)
        for f in ('freezes.csv', 'ledger.csv'):
            if os.path.isfile(os.path.join(LEDGER, f)): shutil.copy(os.path.join(LEDGER, f), dst)
        if os.path.isdir(os.path.join(LEDGER, 'proofs')): shutil.copytree(os.path.join(LEDGER, 'proofs'), os.path.join(dst, 'proofs'), dirs_exist_ok=True)
    if extraction_files():
        os.makedirs(os.path.join(DIST, 'research', 'extraction'), exist_ok=True)
        for f in list(extraction_files().values()) + ['README.md']:
            shutil.copy(os.path.join(EXTRACTION, f), os.path.join(DIST, 'research', 'extraction', f))
    for s in REG['studies']:
        src = os.path.join(ROOT, 'studies', s['slug'])
        if s.get('published') and os.path.isdir(src):
            shutil.copytree(src, os.path.join(DIST, 'research', s['slug']))
            sg = SIGN.status(src)
            if sg not in ('signed', 'unsigned'):  # never serve a signature that no longer holds (tools/sign.py)
                print(f'WARNING: {s["slug"]}: {sg}; SHA256SUMS and its signature are left off the site until it is signed again')
                for f in (SIGN.SUMS, SIGN.SIG):
                    if os.path.exists(os.path.join(DIST, 'research', s['slug'], f)): os.remove(os.path.join(DIST, 'research', s['slug'], f))
            add_study_markup(s, os.path.join(DIST, 'research', s['slug']))
            add_literature_block(s, os.path.join(DIST, 'research', s['slug']))
            add_robustness_block(s, os.path.join(DIST, 'research', s['slug']))
            search_meta(os.path.join(DIST, 'research', s['slug']), json.load(open(os.path.join(src, 'study.json'), encoding='utf-8')))
            add_where_next(os.path.join(DIST, 'research', s['slug']), [m['path'] for m, _ in pages], s['slug'])
            add_next_questions(os.path.join(DIST, 'research', s['slug']), s['slug'])
            add_findings(s, os.path.join(DIST, 'research', s['slug']))
            add_layer3_extra(s, os.path.join(DIST, 'research', s['slug']))
            add_build_css(os.path.join(DIST, 'research', s['slug']))
            add_data_through(os.path.join(DIST, 'research', s['slug']))
            add_embeds(s, os.path.join(DIST, 'research', s['slug']))
            add_article_toc(os.path.join(DIST, 'research', s['slug']))
            add_chart_labels(s, os.path.join(DIST, 'research', s['slug']))
            add_support(os.path.join(DIST, 'research', s['slug']))
            add_press(s, os.path.join(DIST, 'research', s['slug']))
            add_ai_context(s, os.path.join(DIST, 'research', s['slug']))
            REUSE.citation_files(ROOT, S, s, os.path.join(DIST, 'research', s['slug']))  # cite.bib, cite.ris
    copy_chart_images()
    for meta, body in pages:
        p = meta['path']
        dest = os.path.join(DIST, p.strip('/'), 'index.html') if p.endswith('/') else os.path.join(DIST, p.strip('/'))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'w', encoding='utf-8').write(page(meta, body))
    shutil.copytree(os.path.join(ROOT, 'static'), DIST, dirs_exist_ok=True)
    open(os.path.join(DIST, 'CNAME'), 'w').write(S['domain'] + '\n')
    open(os.path.join(DIST, '.nojekyll'), 'w').close()
    open(os.path.join(DIST, 'feed.xml'), 'w', encoding='utf-8').write(feed())
    write_release_feeds()
    chartbook_redirect()
    removed_page_redirects()
    short_links()
    mark_404_page()
    # Machine-readable corpus for research tools and AI systems (tools/corpus.py): JSON-LD catalog and JSON Feed.
    json.dump(relations_graph(), open(os.path.join(DIST, 'research', 'relations.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(CORPUS.catalogue(ROOT, S, REG, NOTES), open(os.path.join(DIST, 'research', 'catalogue.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    CORPUS.data_api(ROOT, S, REG, DIST)
    if os.path.isfile(os.path.join(ROOT, 'questions.json')):  # question layer data (tools/questions.py), read by the MCP server
        json.dump(QUESTIONS.payload(ROOT, S, REG), open(os.path.join(DIST, 'research', 'questions.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if MEASURES['measures']:
        json.dump(measures_json(), open(os.path.join(DIST, 'methods', 'measures', 'measures.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    all_facts = []
    for s in REG['studies']:  # facts files (tools/reuse.py), for assistants, journalists and fact-checkers
        if s.get('published') and os.path.isdir(os.path.join(ROOT, 'studies', s['slug'])):
            os.makedirs(os.path.join(DIST, 'data', s['slug']), exist_ok=True)
            all_facts.append(REUSE.facts(ROOT, S, s, CORPUS.study_record(ROOT, S, REG, s)))
            json.dump(all_facts[-1], open(os.path.join(DIST, 'data', s['slug'], 'facts.json'), 'w', encoding='utf-8'),
                      ensure_ascii=False, indent=1)
    # Every published finding in one plain-text file for AI tools (llmstxt.org convention), built from the facts files.
    # The outside-research index is its own file: with it inside, llms-full.txt was 152,000 characters and fetchers that read the
    # first 100,000 stopped inside the index (discovery audit, Dec 20, 2026). The studies and notes now fit in one read.
    open(os.path.join(DIST, 'llms-full.txt'), 'w', encoding='utf-8').write(REUSE.llms_full(S, all_facts, NOTES))
    open(os.path.join(DIST, 'llms-research-index.txt'), 'w', encoding='utf-8').write(RINDEX.llms_section(S, ROOT).lstrip('\n'))
    json.dump(RINDEX.json_index(S, ROOT), open(os.path.join(DIST, 'research-index.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.makedirs(os.path.join(DIST, 'badge'), exist_ok=True)
    open(os.path.join(DIST, REUSE.BADGE_PATH.lstrip('/')), 'w').write(REUSE.badge_svg())
    for s in REG['studies']:  # one static badge per dataset version
        if s.get('published'):
            v = str(study_json(s['slug']).get('version') or s.get('version') or '1.0')
            open(os.path.join(DIST, REUSE.version_badge_path(s, v).lstrip('/')), 'w').write(REUSE.version_badge_svg(v))
    for s in REG['studies']:  # a kept version's press kit links its own badge: write one for every kept version too
        if s.get('published'):
            for v, _ in superseded_versions(s['slug']):
                bp = os.path.join(DIST, REUSE.version_badge_path(s, v).lstrip('/'))
                if not os.path.exists(bp): open(bp, 'w').write(REUSE.version_badge_svg(v))
    atom, js = REUSE.data_feed(ROOT, S, REG)  # dataset change feed: releases, revisions, methodology changes, corrections
    open(os.path.join(DIST, 'data', 'feed.xml'), 'w', encoding='utf-8').write(atom)
    json.dump(js, open(os.path.join(DIST, 'data', 'feed.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(REUSE.charts_index(ROOT, S, REG, CORPUS.embed_charts, CORPUS.chart_stem), open(os.path.join(DIST, 'data', 'charts.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    # RePEc archive (tools/repec.py): built once site.json repec.archive_code holds the code RePEc assigned.
    REPEC.build(DIST, S, REG)
    json.dump(CORPUS.json_feed(ROOT, S, REG, NOTES), open(os.path.join(DIST, 'feed.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    if EPISODES:
        open(os.path.join(DIST, 'podcast', 'feed.xml'), 'w', encoding='utf-8').write(podcast_feed())
        for ep in EPISODES:
            os.makedirs(os.path.join(DIST, 'podcast', ep['id']), exist_ok=True)
            for f in ('transcript.txt', 'captions.vtt', 'captions.srt', 'chapters.json'):
                shutil.copy(os.path.join(MEDIA.MEDIA, ep['id'], f), os.path.join(DIST, 'podcast', ep['id'], f))
    elif os.path.isdir(os.path.join(DIST, 'podcast')):
        shutil.rmtree(os.path.join(DIST, 'podcast'))  # no episodes yet: no podcast pages, cover or feed
    if (nj := nostr_json()):
        os.makedirs(os.path.join(DIST, '.well-known'), exist_ok=True)
        open(os.path.join(DIST, '.well-known', 'nostr.json'), 'w').write(nj)
    if (dj := feed_did_json()):  # identity of the Bluesky feed "Bitcoin Economics" (distribution/bluesky-feed.toml)
        os.makedirs(os.path.join(DIST, '.well-known'), exist_ok=True)
        open(os.path.join(DIST, '.well-known', 'did.json'), 'w').write(dj)
    if S.get('indexnow_key'):  # IndexNow ownership file (tools/indexnow.py); the key is public by design
        open(os.path.join(DIST, S['indexnow_key'] + '.txt'), 'w').write(S['indexnow_key'])
    # Spanish and Portuguese versions (tools/translate): only those that pass the number check and the outside review
    # for the current English text are built; the English page then gets hreflang links and the footer language menu.
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'translate'))
    from translation import build_translations
    # finish_study_pages runs first: build_translations must read the same English page that translate.py reads
    # (the finished one), or every segment it changes (date line, layer kickers) blocks the study's translations.
    finish_study_pages()
    translated = build_translations(DIST, S['base_url'])
    compact_top_translated()
    localize_release_notes()
    serve_versions()
    standardize_footers()
    add_language_menu()
    strip_interim_alternates()
    add_lang_support()
    add_image_sizes()
    focusable_tables()
    preload_fonts()
    # AI crawlers are welcome (founder, Dec 12, 2026: TEN should be a primary source AI tools retrieve and cite). "*" already
    # allows them; the named groups make that explicit for crawlers, and for AI-training opt-outs that read only their own token.
    open(os.path.join(DIST, 'robots.txt'), 'w').write(robots_txt())
    # lastmod only where the date is known (a note's or study's own date), never the build date: search engines
    # ignore lastmod once it proves unreliable.
    urls = {S['base_url'] + m['path']: m.get('updated') or m.get('date') for m, _ in pages if not m.get('noindex')}
    # A study's lastmod is its latest dated revision in the changelog (the record the revision log shows), else its date.
    urls.update({f'{S["base_url"]}/research/{s["slug"]}/': last_revised(study_json(s['slug']), s.get('date')) or s.get('date')
                 for s in REG['studies'] if s.get('published')})
    urls.update(translated)
    # Chart pages list their image too (Google image sitemap extension), so the charts are found by image search.
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + ''.join(f'<url><loc>{u}</loc>' + (f'<lastmod>{urls[u]}</lastmod>' if urls[u] else '')
                  + ''.join(f'<image:image><image:loc>{i}</image:loc></image:image>' for i in IMAGE_SITEMAP.get(u, [])) + '</url>\n'
                  for u in sorted(urls)) + '</urlset>\n')
    pub = [s for s in REG['studies'] if s.get('published')]
    llms = [f'# {S["name"]}', '', S.get('llms_lead') or f'{S.get("identity") or S["name"]}.', '', *([S['disambiguation'], ''] if S.get('disambiguation') else []),
            f'> {S["tagline"]}. Studies of Bitcoin as an economic system, built on aggregate counts from the public Bitcoin record and published with the data and code to reproduce them. Not market signals, not investment advice.', '',
            'Three publication labels: studies (our own research findings), guides (how to use what we publish; not findings) and methods notes (how the research is done; not findings).', '',
            '## Key pages', f'- [Research register]({S["base_url"]}/research/): the authoritative index of everything published: studies and methods notes, with versions and corrections',
            f'- [How our methods work]({S["base_url"]}/methods/): test plans written down and dated before each test is run (some also anchored to the Bitcoin chain); recalculation from published aggregates; reviews',
            f'- [About]({S["base_url"]}/about/): what we are and are not; accountability; funding',
            f'- [Independence policy]({S["base_url"]}/independence/)',
            f'- [Contact]({S["base_url"]}/contact/): research, collaboration and media inquiries',
            f'- [Media kit]({S["base_url"]}/media-kit/): key findings with their qualifications, charts free to use, how to credit and cite us',
            f'- [Charts]({S["base_url"]}/charts/): every chart from our studies on its own page, with caption, limits, data and credit (CC BY 4.0)',
            f'- [Chartbook]({S["base_url"]}/charts/#chartbook): the key chart of every published study on one page and in a PDF, one dated edition a month at /chartbook/<YYYY-MM>/',
            f'- [Research program]({S["base_url"]}/releases/): published studies, approved studies booked for release with dates; calendar {S["base_url"]}/releases/calendar.ics, feed {S["base_url"]}/releases/feed.xml',
            f'- [Bitcoin economics research index]({S["base_url"]}/research-index/): outside papers and reports on Bitcoin economics with authors, title, year and link; plain notes (finding, method, data, how solid the evidence is) only for work read in full; JSON {S["base_url"]}/research-index.json',
            f'- [Reading paths]({S["base_url"]}/reading-paths/): reader questions, each with a short list of our studies that bear on it; an editorial reading order, not a chain of proven steps',
            f'- [TEN operational definitions]({S["base_url"]}/glossary/): plain-language definitions of our measures and key words, how we count them, their limits and a citation for each',
            f'- [Challenge our research]({S["base_url"]}/challenge/): how to submit an objection, replication or correction',
            f'- [Get new research]({S["base_url"]}/subscribe/): email, RSS feed and social accounts',
            f'- [Atom feed]({S["base_url"]}/feed.xml): every new study, methods note and correction',
            f'- [JSON Feed]({S["base_url"]}/feed.json): the same, plus new datasets, new versions and data-through updates, with structured metadata',
            f'- [All findings in full]({S["base_url"]}/llms-full.txt): every published finding with its evidence label (confirmatory, exploratory or interpretive), status, limitations and our definitions of each measure, in one plain-text file (kept under 100,000 characters so one fetch reads every study)',
            f'- [Bitcoin economics research index in full]({S["base_url"]}/llms-research-index.txt): the outside works we have read in full, credited to their authors, in plain text (kept apart from our findings so llms-full.txt stays short)',
            f'- [Research catalog]({S["base_url"]}/research/catalogue.json): one JSON-LD index of everything published: question, short answer, '
            'result type, measure, limitations, open questions, datasets, code, protocol, DOIs and links between studies',
            f'- [Links between studies]({S["base_url"]}/research/relations.json): every stated link and untested question between our studies, as JSON',
            f'- [MCP research server]({S["base_url"]}/ai/): read-only Model Context Protocol server, https://ten-research-mcp.theeconomicnode.workers.dev/mcp (Streamable HTTP, no key): search studies, findings with evidence labels and limits, measure definitions, datasets and rows, citations, and the research index',
            *([f'- [Podcast]({S["base_url"]}/podcast/): each publication read aloud by a disclosed AI voice, with transcripts; feed {S["base_url"]}/podcast/feed.xml'] if EPISODES else []),
            f'- [Privacy]({S["base_url"]}/privacy/) and [terms of use]({S["base_url"]}/terms/)', '', '## Studies']
    llms += [f'- {CATS[kind_of(s)][0]}: [{s["title"]}]({S["base_url"]}/research/{s["slug"]}/): {s.get("summary") or ""} '
             f'Data: {S["base_url"]}/research/{s["slug"]}/materials/#data. Code: {S["base_url"]}/research/{s["slug"]}/code/rebuild.py. '
             f'Protocol: {S["base_url"]}/research/{s["slug"]}/protocol/protocol.md. '
             f'Briefing for AI assistants (findings, limits, how to quote): {S["base_url"]}/research/{s["slug"]}/ai-context.md. '
             f'Reuse package (finding, what it does not show, data, credit): {S["base_url"]}/research/{s["slug"]}/press.md.' for s in pub] or ['- None published yet.']
    llms += ['', '## Data API', f'Static, versioned JSON, CSV and Parquet endpoints for every published dataset, each with a Frictionless datapackage.json describing every column and copy-paste Python, R and DuckDB examples, CC0, no key: {S["base_url"]}/data/index.json. In Python: pip install theeconomicnode, then theeconomicnode.load("<study slug>") (https://pypi.org/project/theeconomicnode/)',
             f'Reusable charts (CC BY 4.0) with image, SVG embed, HTML snippet, data and credit: {S["base_url"]}/data/charts.json',
             'Citation files: each study page has cite.bib and cite.ris next to it (study and dataset).',
             f'Dataset change feed (releases, revisions, methodology changes, corrections): {S["base_url"]}/data/feed.xml and {S["base_url"]}/data/feed.json',
             f'Facts files: {S["base_url"]}/data/<study>/facts.json states each finding with its population, period, measure, outcome and "does not show" line, word for word from the study. Use it to cite a finding correctly.']
    llms += ['', '## Guides and methods notes', 'Guides show how to use what we publish; methods notes explain how we work (tools and procedures). Not research findings, and listed apart from them in the research register.']
    llms += [f'- {CATS[note_kind(m)][0]}: [{m["title"]}]({S["base_url"]}{m["path"]}): {m["description"]}' for m in NOTES] or ['- None published yet.']
    llms += ['', '## Citing', 'Cite the study title, version and DOI shown on each study page. Measurements are aggregates of transaction outputs; '
             'see each study for what they can and cannot show.', '',
             '## License', f'{S["licence_text"]} Reuse is welcome with attribution for text and charts. Details: {S["base_url"]}/licence/']
    open(os.path.join(DIST, 'llms.txt'), 'w').write('\n'.join(llms) + '\n')
    print(f'Built {len(pages)} pages and {len(pub)} published studies into dist/')

def image_size(path):
    """(width, height) of a PNG, or of an SVG from its width/height attributes or viewBox; None if unknown."""
    if (z := png_size(path)): return z
    if not path.endswith('.svg'): return None
    try:
        head = open(path, encoding='utf-8', errors='replace').read(4000)
    except OSError:
        return None
    if not (m := re.search(r'<svg\b[^>]*>', head)): return None
    tag = m.group(0)
    w, h = (re.search(rf'\s{a}="([\d.]+)(?:px)?"', tag) for a in ('width', 'height'))
    if w and h: return round(float(w.group(1))), round(float(h.group(1)))
    if (vb := re.search(r'viewBox="[\d.\-]+[\s,]+[\d.\-]+[\s,]+([\d.]+)[\s,]+([\d.]+)"', tag)):
        return round(float(vb.group(1))), round(float(vb.group(2)))
    return None

IMAGE_SIZE_PAGES = ('charts', 'chartbook', 'media-kit')

def add_image_sizes():
    """Gives every chart <img> on the chart, chartbook and media-kit pages its width and height, so the page does not jump
    while the images load (layout shift, a Core Web Vitals measure; site audit, December 17, 2026). Their CSS keeps
    height:auto, so the attributes only reserve the space."""
    for d in IMAGE_SIZE_PAGES:
        for f in glob.glob(os.path.join(DIST, d, '**', 'index.html'), recursive=True):
            doc = open(f, encoding='utf-8').read()
            def sized(m):
                tag = m.group(0)
                if re.search(r'\swidth=', tag) or not (src := re.search(r'\ssrc="(/[^"?#]+)"', tag)): return tag
                z = image_size(os.path.join(DIST, src.group(1).lstrip('/')))
                return tag[:-1] + f' width="{z[0]}" height="{z[1]}">' if z else tag
            new = re.sub(r'<img\b[^>]*>', sized, doc)
            if new != doc: open(f, 'w', encoding='utf-8').write(new)

def preload_fonts():
    """Study pages (and their kept versions and translations) carry their own @font-face rules but did not preload the two
    fonts, so the text reflowed when they arrived: layout shift 0.09 on a study page in the Dec 17, 2026 Lighthouse run,
    against 0 on pages built by page(), which preload them."""
    tags = ''.join(f'<link rel="preload" href="{f}" as="font" type="font/woff2" crossorigin>' for f in FONTS)
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        doc = open(f, encoding='utf-8').read()
        head, sep, rest = doc.partition('</head>')
        if not sep or 'rel="preload" href="/fonts/' in head or not any(x in head for x in FONTS): continue
        open(f, 'w', encoding='utf-8').write(head + tags + '\n' + sep + rest)

def focusable_tables():
    """Wide tables scroll inside .tblwrap; keyboard users can only scroll one that takes focus (WCAG 2.1.1, axe
    scrollable-region-focusable). Covers pages built before this rule too, such as kept versions (site audit, Dec 17, 2026)."""
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        doc = open(f, encoding='utf-8').read()
        if '<div class="tblwrap">' in doc:
            open(f, 'w', encoding='utf-8').write(doc.replace('<div class="tblwrap">', '<div class="tblwrap" tabindex="0">'))

FLANG_CSS = ('.flang{flex-basis:100%;margin:0;color:var(--ink3);line-height:1.9}.flang a{margin:0 2px;white-space:nowrap}'
             '.flang [aria-current]{color:var(--ink);font-weight:600;margin:0 2px;white-space:nowrap}.flang-note{display:block;font-size:.85em}')

def standardize_footers():
    """One footer on every page (founder, Dec 19, 2026: "footer should be standardized all pages"). Kept study versions and
    other pages built earlier carry an older footer; each is replaced by the current site footer, so the language menu
    and the legal line are the same everywhere."""
    cur = footer()
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        doc = open(f, encoding='utf-8').read()
        if '<footer>' not in doc or 'class="flinks"' in doc.split('<footer>', 1)[1].split('</footer>')[0]: continue
        open(f, 'w', encoding='utf-8').write(re.sub(r'<footer>.*?</footer>', lambda m: cur, doc, count=1, flags=re.S))

def add_language_menu():
    """Footer language menu (founder, Dec 18, 2026: "do it footer", reversing his Dec 12 no-visible-switch rule). Every page that
    has live translations gets a quiet line at the bottom of its footer linking its equivalents: English first, then the
    languages the page is live in, each in its own name. The list is read from the page's own hreflang block, so it can
    never offer a page that is not built, and it appears on the translated pages too (language names are never translated).
    Choosing English records that choice (tools/translate/lang.js) so a reader is not sent back."""
    from translation import LANGS as TL, NOTICE
    by_html = {v['html_lang']: {**v, 'gt': NOTICE[k]['gt']} for k, v in TL.items()}
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        doc = open(f, encoding='utf-8').read()
        if 'class="flegal"' not in doc or 'class="flang"' in doc: continue
        alts = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', doc.split('</head>')[0])
        canon = (re.search(r'<link rel="canonical" href="([^"]+)"', doc) or [None, None])[1]
        if not canon or f.endswith(os.sep + '404.html'): continue   # the 404 page has no page of its own to translate
        live = {h: u for h, u in alts if h in by_html}
        en_url = dict(alts).get('en', canon)
        en_path = en_url.replace(S['base_url'], '')
        host = re.sub(r'^https?://', '', S['base_url']).split('/')[0].replace('-', '--').replace('.', '-')
        links, machine = [], False
        for h, v in by_html.items():
            u = live.get(h)
            if u is None:
                # Not reviewed in this language yet: Google machine translation of the English page, marked as such
                # (the same offer lang.js makes in the reader notice; the English page stays the official one).
                mt = f'https://{host}.translate.goog{en_path}?_x_tr_sl=en&_x_tr_tl={v["gt"]}&_x_tr_hl={v["gt"]}'
                links.append(f'<a class="mt" href="{mt}" lang="{h}" rel="nofollow noopener" title="Machine translation by Google, not reviewed by The Economic Node">{v["name"]}</a>')
                machine = True
            elif u == canon: links.append(f'<span aria-current="true" lang="{h}">{v["name"]}</span>')
            else: links.append(f'<a href="{u.replace(S["base_url"], "")}" hreflang="{h}" lang="{h}">{v["name"]}</a>')
        en = (f'<span aria-current="true" lang="en">English</span>' if en_url == canon
              else f'<a href="{en_path}" hreflang="en" lang="en">English</a>')
        links.insert(0, en)
        note = ''   # no footer line about machine translation (founder, Dec 23, 2026): the page's own notice is enough
        menu = f'<p class="flang" role="group" aria-label="Languages"><span>Languages:</span> {" · ".join(links)}{note}</p>'
        doc = doc.replace('<p class="flinks">', menu + '<p class="flinks">', 1)
        if '.flang{' not in doc: doc = doc.replace('</head>', f'<style>{FLANG_CSS}</style></head>', 1)
        open(f, 'w', encoding='utf-8').write(doc)

def strip_interim_alternates():
    """Interim translations (machine-translated, review pending) carry no hreflang links (link audit, Dec 28, 2026: about 1,290
    pages listed alternates that did not link back, because an interim page lists the reviewed languages but no reviewed page
    lists an interim one). Run after add_language_menu, which reads the block to build the footer menu. The page is
    canonical to itself; once its review passes it is an ordinary page and takes part in the hreflang set."""
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        doc = open(f, encoding='utf-8').read()
        if '<!--interim-->' not in doc: continue
        head, sep, rest = doc.partition('</head>')
        new = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', head)
        if new != head: open(f, 'w', encoding='utf-8').write(new + sep + rest)

def add_lang_support():
    """Keeps readers in their language (founder, Dec 16, 2026; tools/translate/lang.js): writes /lang.js with each
    language's notice text and the English paths live in it, and adds it to every site page. Also adds the visit counter
    to site pages built outside page() (study pages and their translations), which had none."""
    from translation import LANGS as TL, NOTICE
    langs = {}
    for k, v in TL.items():
        if k not in NOTICE: continue   # a language without notice text yet: no notice, links still localised at build
        root = os.path.join(DIST, v['dir'])
        rels = (os.path.relpath(os.path.dirname(f), root) for f in glob.glob(os.path.join(root, '**', 'index.html'), recursive=True))
        live = sorted('/' if r == '.' else '/' + r.replace(os.sep, '/') + '/' for r in rels)
        langs[k] = {'dir': v['dir'], 'name': v['name'], 'read_en': v['read_en'], **NOTICE[k], 'live': live}
    data = json.dumps({'langs': langs, 'origin': S['base_url']}, ensure_ascii=False, separators=(',', ':'))
    js = open(os.path.join(ROOT, 'tools', 'translate', 'lang.js'), encoding='utf-8').read().replace('__TEN_LANG_DATA__', data)
    open(os.path.join(DIST, 'lang.js'), 'w', encoding='utf-8').write(js)
    tag = f'<script src="/lang.js?v={hashlib.sha256(js.encode()).hexdigest()[:10]}" defer></script>'
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        doc = open(f, encoding='utf-8').read()
        if '<header class="site">' not in doc or '</head>' not in doc: continue
        head, rest = doc.split('</head>', 1)
        if 'src="/lang.js' in head: continue
        if 'gc.zgo.at/count.js' not in head: head += analytics().lstrip('\n') + '\n'
        open(f, 'w', encoding='utf-8').write(head + tag + '\n</head>' + rest)

def version_date_check():
    """A study page's header date ("Version 1 · December 17, 2026") must match its studies.json date. Mistake log
    2026-12-18 #2: a release moved from Dec 19 to Dec 17 and the page header kept the old date (fixed by hand in #449)."""
    bad = []
    for s in REG['studies']:
        p = os.path.join(ROOT, 'studies', s['slug'], 'index.html')
        if not s.get('date') or not os.path.isfile(p): continue
        m = re.search(r'class="kicker">.*?Version [\d.]+ · (?:Published )?([A-Z][a-z]+ \d{1,2}, \d{4})', open(p, encoding='utf-8').read())
        if not m: continue
        try: d = dt.datetime.strptime(m.group(1), '%B %d, %Y').date().isoformat()
        except ValueError: bad.append(f"study {s['slug']}: header date {m.group(1)!r} is not a date"); continue
        if d != s['date']: bad.append(f"study {s['slug']}: page header says {m.group(1)}, studies.json says {s['date']}")
    return bad


LLMS_FULL_MAX = 100000  # characters; fetchers that read a file once stop near here (discovery audit, Dec 20, 2026)

def discovery_warnings():
    """WARN-first checks from the Dec 20, 2026 discovery audit: llms-full.txt fits one read, and the version a study page
    shows at the top is the version in study.json (an assistant quoting "version 2.2" for a 2.3 study cites the wrong record)."""
    w = []
    p = os.path.join(DIST, 'llms-full.txt')
    if os.path.isfile(p):
        n = len(open(p, encoding='utf-8').read())
        if n > LLMS_FULL_MAX: w.append(f'llms-full.txt is {n:,} characters (keep it under {LLMS_FULL_MAX:,}, so one fetch reads every study)')
    for s in REG['studies']:
        if not s.get('published'): continue
        sp = os.path.join(ROOT, 'studies', s['slug'])
        try: v = str(json.load(open(os.path.join(sp, 'study.json'), encoding='utf-8')).get('version') or '')
        except (OSError, ValueError): continue
        m = re.search(r'class="kicker">(?:(?!</p>).)*?Version (\d+(?:\.\d+)*)', open(os.path.join(sp, 'index.html'), encoding='utf-8').read(), re.S) if os.path.isfile(os.path.join(sp, 'index.html')) else None
        norm = lambda x: x if '.' in x else x + '.0'
        if m and v and norm(m.group(1)) != norm(v): w.append(f'study {s["slug"]}: page header says version {m.group(1)}, study.json says {v}')
    return w


# Sitewide U.S. dates and versions only on study pages (founder, Dec 23, 2026: "dates should always be U.S. format sitewide"
# and "version numbers should only go on the study pages themselves"). Checks the built English pages that are not study
# pages: display dates must be month first ("December 23, 2026", "Dec 23, 2026"), never day first, year first or numeric,
# and a study version shows only on the study pages. Not checked: study pages and their signed packages (a new version fixes
# those), translated pages (each language keeps its convention; English stays the source), machine-readable files (ISO
# dates in data, feeds, schema.org, file names). Citation guidance keeps the version it teaches readers to cite.
VERSION_OK = ('/licence/', '/methods/notes/how-to-cite-our-research/', '/methods/notes/embedding-our-charts/', '/media-kit/',
              '/methods/measures/', '/glossary/')  # citation lines and registry definition versions, not study labels
VERSION_RE = re.compile(r'\b[Vv]ersions? \d+\.\d+|\(v\d+\.\d+\)')

def us_format_check():
    from translation import LANGS as TL
    langs = {l.replace('-', '_') for l in TL} | set(TL) | {'pt', 'zh'}
    bad = []
    for r, _, fs in os.walk(DIST):
        rel = os.path.relpath(r, DIST).replace(os.sep, '/')
        top = rel.split('/')[0]
        if top in langs or top == 'fonts' or (top == 'research' and rel != 'research'): continue
        if 'index.html' not in fs: continue
        path = '/' + (rel + '/' if rel != '.' else '')
        t = open(os.path.join(r, 'index.html'), encoding='utf-8').read()
        t = re.sub(r'<(script|style|pre|code)[^>]*>.*?</\1>', '', t, flags=re.S)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
        for kind, snip in USD.violations(t)[:3]:
            bad.append(f'{path}: {kind} date not in U.S. form ("{snip.strip()}"): write "December 23, 2026" (tools/usdates.py rewrite())')
        if path not in VERSION_OK:
            m = VERSION_RE.search(t)
            if m: bad.append(f'{path}: a version number ("{t[max(0, m.start() - 20):m.end() + 10].strip()}") outside the study pages: versions show only on study pages')
    return bad


def lang_check():
    """Every site page carries lang.js and the visit counter; every translated page says its own language."""
    from translation import LANGS as TL
    bad = []
    dirs = {v['dir']: v['html_lang'] for v in TL.values()}
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        doc = open(f, encoding='utf-8').read()
        if '<header class="site">' not in doc: continue
        rel = os.path.relpath(f, DIST); head = doc.split('</head>')[0]
        if 'src="/lang.js' not in head: bad.append(f'{rel}: no lang.js')
        if S.get('goatcounter') and 'gc.zgo.at/count.js' not in head: bad.append(f'{rel}: no visit counter')
        want = dirs.get(rel.split(os.sep)[0], 'en-GB')
        if not re.search(f'<html lang="{re.escape(want)}"', doc): bad.append(f'{rel}: html lang is not {want}')
    return bad

# Search-engine crawlers get one more rule (SEO audit, Dec 18, 2026): they skip the machine copies of a study (press.md,
# ai-context.md, study.json, feeds, citation files, embed snippets), which otherwise compete with the study page itself in
# search results. Every HTML page, data CSV, chart image and llms.txt stays crawlable, and AI crawlers keep everything.
SEARCH_CRAWLERS = ('Googlebot', 'Bingbot')
SEARCH_SKIP = ('/*.md$', '/*.json$', '/*.txt$', '/*.bib$', '/*.ris$', '/*.cff$', '/*.sig$', '/*.ots$', '/*SHA256SUMS$', '/feed.xml')
SEARCH_KEEP = ('/llms.txt', '/llms-full.txt') + ((f'/{S["indexnow_key"]}.txt',) if S.get('indexnow_key') else ())  # Bing reads the IndexNow key

# Content signals (contentsignals.org, IETF aipref draft): founder decision, December 25, 2026: all uses allowed.
CONTENT_SIGNAL = 'Content-Signal: search=yes, ai-input=yes, ai-train=yes\n'

def robots_txt():
    ai = [a for a in AI_CRAWLERS if a not in SEARCH_CRAWLERS]
    return (''.join(f'User-agent: {a}\n' for a in ai) + CONTENT_SIGNAL + 'Allow: /\n\n'
            + ''.join(f'User-agent: {a}\n' for a in SEARCH_CRAWLERS) + CONTENT_SIGNAL + ''.join(f'Disallow: {p}\n' for p in SEARCH_SKIP)
            + ''.join(f'Allow: {p}\n' for p in SEARCH_KEEP) + 'Allow: /\n\n'
            f'User-agent: *\n{CONTENT_SIGNAL}Allow: /\n\nSitemap: {S["base_url"]}/sitemap.xml\n')

def robots_blocks(path):
    """True when the search-crawler group of robots.txt keeps search engines off this path (Google's matching rules:
    longest pattern wins, Allow wins a tie)."""
    def hit(pat):
        rx = re.escape(pat).replace(r'\*', '.*'); rx = rx[:-2] + '$' if rx.endswith(r'\$') else rx
        return len(pat) if re.match(rx, path) else -1
    d = max((hit(p) for p in SEARCH_SKIP), default=-1); a = max([hit(p) for p in SEARCH_KEEP] + [hit('/')])
    return d > a

AI_CRAWLERS = ('GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot',
               'Perplexity-User', 'Google-Extended', 'Applebot-Extended', 'CCBot', 'Bingbot', 'meta-externalagent', 'Amazonbot', 'DuckAssistBot', 'MistralAI-User')

def seo_check(files):
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'translate'))
    from translation import LANGS as TR_LANGS
    """Search and AI-discoverability rules for every built page: one h1, no skipped heading levels, a title and a
    description of usable length, a canonical URL matching the page's address, valid JSON-LD with the expected types,
    Open Graph and Twitter tags, and the sitemap listing exactly the indexable pages."""
    bad = []; b = S['base_url']
    sitemap = set(re.findall(r'<loc>([^<]+)</loc>', open(os.path.join(DIST, 'sitemap.xml')).read()))
    short_roots = {SHORT.code(s['slug']) + '/index.html' for s in REG['studies'] if s.get('published')}  # /<code>/ redirects (short_links())
    indexable = set()
    for f in files:
        if not f.endswith('.html'): continue
        rel = os.path.relpath(f, DIST)
        if rel.startswith('RePEc/'): continue  # plain file listings for RePEc's harvester (tools/repec.py), not pages
        if rel.startswith('s/') or rel in short_roots: continue  # short-link redirects printed on chart images (short_links()), noindex
        if rel == 'chartbook/index.html' or rel in {k + '/index.html' for k in REMOVED_PAGES}: continue  # noindex redirects (chartbook_redirect(), removed_page_redirects())
        doc = open(f, encoding='utf-8').read()
        if '<!--landing-stub-->' in doc: continue  # forward to the English homepage for a language whose landing page is not live yet (translation.landing_stub)
        head = doc.split('</head>')[0]
        noindex = 'content="noindex"' in head
        title = re.search(r'<title>(.*?)</title>', head, re.S)
        desc = re.search(r'<meta name="description" content="([^"]*)"', head)
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', head)
        h1 = len(re.findall(r'<h1[ >]', doc))
        # translated pages use their language's limits (CJK characters are about twice as wide in search results)
        lang = (re.search(r'<html lang="([^"]+)"', doc) or [None, 'en'])[1]
        tl, dl = next(((v['title'], v['desc']) for v in TR_LANGS.values() if v['html_lang'] == lang), ((10, 62), (50, 160)))
        if re.match(r'charts/[^/]+/index\.html$', rel):
            tl = (tl[0], 80)   # a chart page's title is the chart's own title, in full (at most 80 characters), never cut
        if not title or not (tl[0] <= len(html.unescape(title.group(1))) <= tl[1]): bad.append(f'{rel}: title missing or not {tl[0]}-{tl[1]} characters')
        if not desc or not (dl[0] <= len(html.unescape(desc.group(1))) <= dl[1]): bad.append(f'{rel}: description missing or not {dl[0]}-{dl[1]} characters')
        if h1 != 1: bad.append(f'{rel}: {h1} h1 headings (want 1)')
        levels = [int(x) for x in re.findall(r'<h([1-6])[ >]', doc.split('<main', 1)[-1].split('</main>')[0])]
        if any(n - p > 1 for p, n in zip(levels, levels[1:])): bad.append(f'{rel}: heading levels skip ({levels})')
        for tag in ('og:title', 'og:description', 'og:url', 'og:image', 'og:type'):
            if f'property="{tag}"' not in head: bad.append(f'{rel}: missing {tag}')
        for tag in ('twitter:card', 'twitter:title', 'twitter:image'):
            if f'name="{tag}"' not in head: bad.append(f'{rel}: missing {tag}')
        types = []
        for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S):
            try:
                data = json.loads(blob)
                types += [n.get('@type') for n in data.get('@graph', [data])]
            except ValueError as e:
                bad.append(f'{rel}: invalid JSON-LD ({e})')
        if 'Organization' not in types: bad.append(f'{rel}: JSON-LD has no Organization')
        if rel.startswith('research/') and rel.count('/') == 2 and rel not in ('research/extraction/index.html', 'research/open-questions/index.html', 'research/explore/index.html') and not {'ScholarlyArticle', 'Dataset'} <= set(types):
            bad.append(f'{rel}: study page lacks ScholarlyArticle and Dataset markup')
        if '/methods/notes/' in '/' + rel and 'TechArticle' not in types: bad.append(f'{rel}: methods note lacks TechArticle markup')
        if noindex: continue
        url = b + '/' + rel[:-len('index.html')] if rel.endswith('index.html') else b + '/' + rel
        indexable.add(url)
        if not canon or canon.group(1) != url: bad.append(f'{rel}: canonical {canon.group(1) if canon else "missing"} != {url}')
    # a translated URL that has ever been live (translations/ever-live.json) must never 404: live in its language or a forward
    from translation import ever_live, tr_path as _trp
    for lang, path in ever_live():
        if not os.path.isfile(os.path.join(DIST, _trp(path, lang).strip('/'), 'index.html')): bad.append(f'translated URL would 404: {_trp(path, lang)}')
    for u in sorted(indexable - sitemap): bad.append(f'sitemap misses {u}')
    for u in sorted(sitemap - indexable): bad.append(f'sitemap lists {u}, which is not an indexable page')
    return bad

def latest_check():
    """The homepage "Latest publication" slot shows the newest published study, never a methods note (founder rule,
    December 12, 2026)."""
    doc = open(os.path.join(DIST, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<aside class="status latest".*?</aside>', doc, re.S)
    pub = sorted((s for s in REG['studies'] if s.get('published') and s.get('date') and kind_of(s) == 'study'),
                 key=lambda s: s['date'])
    if not pub: return []
    if not m: return ['index.html: no "Latest publication" card although a study is published']
    bad = ['index.html: "Latest publication" shows a methods note'] if '/methods/notes/' in m.group(0) else []
    # Reader simulation (founder decision, December 20, 2026): the card and the register show each study's plain line
    # (studies.json "plain"), so every published study needs one.
    bad += [f'studies.json: {s["slug"]} has no "plain" line (one plain sentence of at most 30 words, no unit or statistical term, never wider than the finding)'
            for s in pub if not (s.get('plain') or '').strip() or len(s['plain'].split()) > 30]
    newest = pub[-1]['date']
    if not any(f'/research/{s["slug"]}/' in m.group(0) for s in pub if s['date'] == newest):
        bad.append(f'index.html: "Latest publication" is not the newest study (published {newest})')
    return bad

INTERNAL_NO = re.compile(r'\b(?:[Ss]tud(?:y|ies)|estudio|estudo)\s+#?[A-Z]?\d{1,3}\b(?![\d,.])|研究\s?#\d|연구\s?#\d|第\d+项研究')

def internal_number_check():
    """Study numbers such as "#9" are internal only (founder, Dec 14, 2026): no reader-facing page may say "study #9".
    Frozen records shown as materials (protocols, reviews, published outputs) and archived versions keep their text."""
    bad = []
    for f in glob.glob(os.path.join(DIST, '**', 'index.html'), recursive=True):
        rel = os.path.relpath(f, DIST)
        if re.search(r'/(protocol|reviews|outputs|materials)/|/v\d[\d.]*/', '/' + rel): continue
        doc = open(f, encoding='utf-8').read()
        # Tags are stripped for the text, but meta tags read by Google Scholar and share cards count too (Dec 17 audit:
        # citation_technical_report_number said "Study 16 v2.3").
        meta = ' '.join(re.findall(r'<meta [^>]*content="([^"]*)"', doc))
        m = INTERNAL_NO.search(re.sub(r'<[^>]+>', ' ', doc) + ' ' + meta)
        if m: bad.append(f'{rel}: internal study number "{m.group(0)}" on a reader-facing page (use the study title)')
    # Files that AI tools and data users read (llms files, catalog, facts, AI context) follow the same rule.
    for pat in ('llms.txt', 'llms-full.txt', 'llms-research-index.txt', 'research/catalogue.json', 'data/*/facts.json', 'research/*/ai-context.md'):
        for f in glob.glob(os.path.join(DIST, pat)):
            t = open(f, encoding='utf-8').read()
            if (m := INTERNAL_NO.search(t) or re.search(r'"studyNumber"|\(study #\w+\)', t)):
                bad.append(f'{os.path.relpath(f, DIST)}: internal study number "{m.group(0)}"')
    return bad

def anchor_check():
    """Every link to a section of one of our pages (/path/#id, or #id on the same page) lands on an element with that id
    (site audit, Dec 16, 2026: 31 "Data" links pointed at a #data that study pages no longer had)."""
    ids, bad = {}, []
    def page_ids(path):
        if path not in ids:
            f = os.path.join(DIST, path.strip('/'), 'index.html') if path.endswith('/') else os.path.join(DIST, path.strip('/'))
            ids[path] = set(re.findall(r'\bid="([^"]+)"', open(f, encoding='utf-8').read())) if os.path.isfile(f) else None
        return ids[path]
    base = re.escape(S['base_url'])
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True):
        rel = '/' + os.path.relpath(f, DIST).replace(os.sep, '/')
        here = rel[:-len('index.html')] if rel.endswith('/index.html') else rel
        doc = open(f, encoding='utf-8').read()
        for path, frag in re.findall(r'href="(?:' + base + r')?(/[^"#?]*)?(?:\?[^"#]*)?#([^"]+)"', doc):
            got = page_ids(path or here)
            if got is not None and html.unescape(frag) not in got: bad.append(f'{rel.lstrip("/")} -> {path or here}#{frag}: no such section')
    return sorted(set(bad))

def dead_link_check():
    """Every internal link and image on every built page, kept earlier versions included, and every address inside the
    embed-code text files, lands on a file in the build. A missing one is a 404 for a reader (link audit, Dec 22, 2026:
    kept versions linked chart and badge files that the current build no longer wrote)."""
    base = re.escape(S['base_url']); bad = set()
    def found(path):
        path = urllib.parse.unquote(html.unescape(path)).split('#')[0].split('?')[0]
        f = os.path.join(DIST, path.strip('/'))
        return not path or os.path.isfile(f) or os.path.isfile(os.path.join(f, 'index.html'))
    for f in glob.glob(os.path.join(DIST, '**', '*.html'), recursive=True) + glob.glob(os.path.join(DIST, 'research', '*', '**', '*-embed.txt'), recursive=True):
        rel = os.path.relpath(f, DIST).replace(os.sep, '/')
        if rel == '404.html': continue
        doc = open(f, encoding='utf-8').read()
        for u in re.findall(r'(?:href|src)=(?:"|&quot;)(?:' + base + r')?(/[^"#&\s][^"&\s]*?)(?:"|&quot;|#)', doc):
            if u.startswith('//'): continue
            if not found(u): bad.add(f'{rel} -> {u}: no such file')
    return sorted(bad)

def media_kit_check():
    """The media kit is generated, so tools/consistency_check.py (which reads content/) never sees it: check its quoted
    figures against each study here, and that it links nowhere into GitHub."""
    f = os.path.join(DIST, 'media-kit', 'index.html')
    if not os.path.isfile(f): return ['media-kit/index.html: not built']
    import consistency_check as CC
    doc = open(f, encoding='utf-8').read()
    bad = CC.html_reuse(doc, 'media-kit/index.html', CC.studies())
    if re.search(r'href="https://github\.com/', doc): bad.append('media-kit/index.html: a link into GitHub (link the site\'s own pages)')
    return bad

def embed_check():
    """Every reusable chart of a published study has its "Embed this chart" control directly under the chart."""
    bad = []
    for st in REG['studies']:
        f = os.path.join(DIST, 'research', st['slug'], 'index.html')
        if not st.get('published') or not os.path.isfile(f): continue
        doc = open(f, encoding='utf-8').read()
        for c in CORPUS.embed_charts(study_json(st['slug'])):
            if not c.get('figure'):
                bad.append(f'research/{st["slug"]}: chart {c["file"]} has no "figure" in study.json, so it gets no "Embed this chart" link'); continue
            m = re.search(r'<figure\b[^>]*\bid="' + re.escape(c['figure']) + r'"[^>]*>(.*?)</figure>', doc, re.S)
            if not m: bad.append(f'research/{st["slug"]}: no <figure id="{c["figure"]}"> on the page for chart {c["file"]}')
            elif 'class="embed-here"' not in m.group(1): bad.append(f'research/{st["slug"]}: chart {c["file"]} has no "Embed this chart" link under it')
        if 'class="use-bar"' not in doc: bad.append(f'research/{st["slug"]}: no "Use this study" bar')
        if 'class="ask-ai"' not in doc: bad.append(f'research/{st["slug"]}: no "Ask your AI about this study" item in the use bar')
        ctx_f = os.path.join(DIST, 'research', st['slug'], AICTX.CONTEXT_NAME)
        if not os.path.isfile(ctx_f): bad.append(f'research/{st["slug"]}: no {AICTX.CONTEXT_NAME}')
        else:
            extra = AICTX.unsourced_numbers(open(ctx_f, encoding='utf-8').read(), doc, json.dumps(study_facts(st), ensure_ascii=False),
                                            json.dumps(study_json(st['slug']), ensure_ascii=False))
            if extra: bad.append(f'research/{st["slug"]}: {AICTX.CONTEXT_NAME} has numbers found nowhere in the published study: {", ".join(sorted(extra)[:8])}')
        if re.search(r'github\.com/theeconomicnode/research\b', doc):
            bad.append(f'research/{st["slug"]}: a link into the private research repository (needs a sign-in)')
        if 'class="embeds"' in doc or '<!-- embed -->' in doc:
            bad.append(f'research/{st["slug"]}: a central "Embed this chart" section; each chart carries its own control instead')
    return bad

DATASET_REQUIRED = ('name', 'description', 'url', 'license', 'creator', 'datePublished', 'keywords', 'distribution',
                    'temporalCoverage', 'variableMeasured')

def dataset_check():
    """Every published study's Dataset markup carries what Google Dataset Search and other dataset catalogs read:
    the fields in DATASET_REQUIRED, a description of 50 to 5,000 characters, a DOI identifier once the study has one,
    and a download for every CSV in its data/ folder that resolves in the built site."""
    bad = []
    for st in REG['studies']:
        f = os.path.join(DIST, 'research', st['slug'], 'index.html')
        if not st.get('published') or not os.path.isfile(f): continue
        doc = open(f, encoding='utf-8').read(); where = f'research/{st["slug"]}'
        ds = [n for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S)
              for n in (json.loads(blob).get('@graph') or [json.loads(blob)]) if n.get('@type') == 'Dataset']
        if not ds: bad.append(f'{where}: no Dataset markup'); continue
        d = ds[0]
        bad += [f'{where}: Dataset markup lacks {k}' for k in DATASET_REQUIRED if not d.get(k)]
        if not 50 <= len(d.get('description') or '') <= 5000: bad.append(f'{where}: Dataset description not 50-5,000 characters')
        if (study_json(st['slug']).get('doi') or st.get('doi')) and not d.get('identifier'): bad.append(f'{where}: Dataset markup lacks its DOI')
        csvs = {x for x in os.listdir(os.path.join(DIST, 'research', st['slug'], 'data')) if x.endswith('.csv')} \
            if os.path.isdir(os.path.join(DIST, 'research', st['slug'], 'data')) else set()
        listed = {x.get('name') for x in d.get('distribution') or []}
        bad += [f'{where}: data/{x} has no download in the Dataset markup' for x in sorted(csvs - listed)]
        for x in d.get('distribution') or []:
            u = x.get('contentUrl', '')
            if not u.startswith(S['base_url'] + '/') or not os.path.isfile(os.path.join(DIST, u[len(S['base_url']) + 1:])):
                bad.append(f'{where}: Dataset download {u} does not resolve in the built site')
    return bad

def conversion_check():
    """Conversion path (founder decision, December 10, 2026: finding -> study -> related research -> subscribe): every
    published study page links to the research register after its article and ends that layer with
    the "Get the next finding" box (when the newsletter is set up), with Related research shown whenever the study
    declares relations."""
    bad = []
    for s in REG['studies']:
        if not s.get('published'): continue
        f = os.path.join(DIST, 'research', s['slug'], 'index.html')
        if not os.path.isfile(f): continue
        doc = open(f, encoding='utf-8').read()
        art = doc.split('id="evidence"', 1)[0]
        where = f'research/{s["slug"]}'
        if 'href="/research/"' not in art: bad.append(f'{where}: no link to the research register after the article')
        if (S.get('newsletter') or {}).get('buttondown_username') and 'class="follow-box"' not in art:
            bad.append(f'{where}: no "Get the next finding" subscribe box after the article')
        if relations(json.load(open(os.path.join(ROOT, 'studies', s['slug'], 'study.json'), encoding='utf-8'))) and 'aria-label="Related research"' not in art:
            bad.append(f'{where}: declares related studies but shows no Related research block')
    return bad

def robots_check():
    """robots.txt never keeps search engines off a page we ask them to index, and does keep them off the machine copies."""
    bad = []
    sm = open(os.path.join(DIST, 'sitemap.xml'), encoding='utf-8').read()
    for u in re.findall(r'<loc>([^<]+)</loc>', sm):
        if robots_blocks(urllib.parse.urlparse(u).path or '/'):
            bad.append(f'robots.txt blocks search engines from a sitemap page: {u}')
    for p in ('/research/x/press.md', '/research/x/ai-context.md', '/research/x/study.json', '/feed.json', '/feed.xml'):
        if not robots_blocks(p): bad.append(f'robots.txt lets search engines index the machine copy {p}')
    for p in ('/', '/research/x/', '/research/x/data/a.csv', '/charts/img/a.png') + SEARCH_KEEP:
        if robots_blocks(p): bad.append(f'robots.txt blocks search engines from {p}')
    rt = open(os.path.join(DIST, 'robots.txt'), encoding='utf-8').read()
    if rt.count(CONTENT_SIGNAL) != rt.count('\nAllow: /\n'): bad.append('robots.txt: every group needs the Content-Signal line')
    return bad

def search_title_check():
    """Every indexable top-level page in content/ states a "seo_title" written for what searchers look for
    (SEARCH-METADATA.md), so a new page can't ship with a brand-only or generic title."""
    bad = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'content', '*.html'))):
        m = re.match(r'<!--(\{.*?\})-->', open(f, encoding='utf-8').read(), re.S)
        meta = json.loads(m.group(1)) if m else {}
        if not meta.get('noindex') and not meta.get('seo_title'):
            bad.append(f'content/{os.path.basename(f)}: no seo_title (SEARCH-METADATA.md)')
    return bad

def materials_title_check():
    """build.py --check: every /research/<slug>/materials/ page (and its Markdown subpages) has a <title> of at most 60
    characters, not cut mid-word and not opening with a bare label, and a description of 70-160 characters."""
    bad = []
    for f in glob.glob(os.path.join(DIST, 'research', '*', '**', 'index.html'), recursive=True):
        rel = os.path.relpath(f, DIST); parts = rel.split(os.sep)
        if re.match(r'v\d', parts[2]) or parts[2] not in ('materials', 'protocol', 'reviews', 'data', 'outputs'): continue   # archived versions keep their own snapshot
        doc = open(f, encoding='utf-8').read()
        m = re.search(r'<title>(.*?)</title>', doc, re.S)
        if not m: continue
        t = html.unescape(m.group(1)).split(' | ')[0].strip()
        if len(t) > 60: bad.append(f'{rel}: title is {len(t)} characters (max 60): {t}')
        if re.match(r'(Materials|Research materials|Protocol|Data|Responses|Red team|Data guide)\s*:', t):
            bad.append(f'{rel}: title opens with a bare label, put the searcher question first: {t}')
        d = re.search(r'<meta name="description" content="([^"]*)"', doc)
        if d and not 70 <= len(html.unescape(d.group(1))) <= 160:
            bad.append(f'{rel}: description is {len(html.unescape(d.group(1)))} characters (70-160)')
    return bad

def check():
    bad, files = [], []
    for d, _, fs in os.walk(DIST):
        files += [os.path.join(d, f) for f in fs]
    for f in files:
        if not f.endswith('.html'): continue
        for href in re.findall(r'href="(/[^"#?]*)', open(f, encoding='utf-8').read()):
            t = os.path.join(DIST, href.strip('/'))
            if not (os.path.isfile(t) or os.path.isfile(os.path.join(t, 'index.html'))): bad.append(f'{os.path.relpath(f, DIST)} -> {href}')
    for need in ('index.html', '404.html', 'CNAME', 'robots.txt', 'sitemap.xml', 'feed.xml', 'feed.json', 'research/catalogue.json', 'research/relations.json', 'data/index.json', 'data/charts.json', 'methods/measures/measures.json', 'research-index.json', 'llms.txt', 'llms-full.txt', 'llms-research-index.txt', 'style.css', S['og_image'].lstrip('/')):
        if not os.path.exists(os.path.join(DIST, need)): bad.append('missing ' + need)
    # The funding and interests sentence on study pages is the one already live on About (founder, Dec 20, 2026).
    if (d := disclosure()) and d not in html.unescape(open(os.path.join(ROOT, 'content', 'about.html'), encoding='utf-8').read()):
        bad.append('site.json study_disclosure.text is no longer on the About page word for word: change both together')
    # "Check a claim" box (tools/claim_box.py): every listed study has a valid claims file for its current version,
    # and counting is never on while the box is off.
    _on, _cnt, _studies = CLAIM_BOX.settings(S)
    if (S.get('claim_box') or {}).get('counts') and not _on: bad.append('site.json claim_box.counts is on while claim_box.enabled is off')
    for _slug in _studies:
        _d = CLAIM_BOX.load(_slug)
        if not _d: bad.append(f'claim_box study {_slug}: no content/claim-box/{_slug}.json'); continue
        bad += [f'claim-box/{_slug}: {p}' for p in CLAIM_BOX.validate(_d)]
        _v = str(study_json(_slug).get('version'))
        if _on and str(_d.get('version')) != _v: bad.append(f'claim-box/{_slug}: claims are for version {_d.get("version")}, the study is {_v}; re-read them')
    # Every published study links from its methods layer to the notes that explain its method (founder, Dec 20, 2026).
    for st in REG['studies']:
        pf = os.path.join(DIST, 'research', st['slug'], 'index.html')
        if st.get('published') and os.path.isfile(pf):
            pd = open(pf, encoding='utf-8').read()
            if '<details class="layer" id="evidence"' in pd and 'class="spec method-notes"' not in pd:
                bad.append(f'research/{st["slug"]}/ has no "How to read this study\'s method" links (build.py add_method_notes)')
    for f in files:
        if not f.endswith('.html'): continue
        for src in re.findall(r'<meta (?:property="og:image"|name="twitter:image") content="' + re.escape(S['base_url']) + r'(/[^"]+)"', open(f, encoding='utf-8').read()):
            if not os.path.isfile(os.path.join(DIST, src.strip('/'))): bad.append(f'{os.path.relpath(f, DIST)} -> preview image {src} missing')
    # The extraction programs are published byte-identical to the runs (so their fingerprints match study.json); their
    # docstrings and defaults name the example RPC login file and localhost, which reveal nothing about the node. Only
    # those two strings are allowed, and only in a file whose fingerprint a published study recorded.
    xok = {os.path.join(DIST, 'research', 'extraction', f) for h, f in extraction_files().items()
           if any(study_scan_sha(x['slug']) == h for x in REG['studies'] if x.get('published'))}
    leaks = [f for f in files if re.search(r'/home/|osuser|research@(?!(mail\.)?' + re.escape(S['domain']) + r')'
                                           + ('' if f in xok else r'|\.scanner_rpc|127\.0\.0\.1'), open(f, encoding='utf-8', errors='ignore').read())]
    bad += ['private path in ' + os.path.relpath(f, DIST) for f in leaks]
    bad += seo_check(files)
    bad += search_title_check()
    bad += materials_title_check()
    bad += robots_check()
    bad += podcast_check()
    bad += embed_check()
    bad += internal_number_check()
    bad += anchor_check()
    bad += dead_link_check()
    bad += SHORT.problems(REG)
    bad += media_kit_check()
    bad += latest_check()
    bad += dataset_check()
    bad += chart_pages_check()
    bad += chartbook_check()
    bad += measures_errors()
    bad += QUESTIONS.errors(ROOT, REG)
    qm = QUESTIONS.missing(ROOT, REG)
    if qm: print('Published studies with no entry in questions.json (add a question id, plain question and status):\n  ' + '\n  '.join(qm))
    bad += external_errors()
    bad += ['research index: ' + x for x in RINDEX.errors(ROOT)]
    bad += EXPLORER.check(ROOT, S, relations_graph())
    bad += ['reading paths: ' + x for x in RPATHS.check(ROOT, S.get('research_themes', {}).get('questions', []))]
    bad += ['reading paths: ' + x for x in RPATHS.check_short(S.get('research_themes', {}))]
    bad += ['glossary: ' + x for x in GLOSSARY.check(ROOT)]
    gm = GLOSSARY.missing(ROOT, REG['studies'])
    if gm: print('Measures of published studies with no hand-written glossary entry (an automatic one is shown; add a plainer one to glossary.json):\n  ' + '\n  '.join(gm))
    bad += conversion_check()
    bad += support_check()
    bad += lang_check()
    bad += us_format_check()
    bad += version_date_check()
    ow = one_way_links()
    if ow: print('One-way research links (shown both ways on the pages; add a relation with a note on the other study when it helps):\n  ' + '\n  '.join(ow))
    # Evidence-boundary wording (founder, December 18, 2026; distribution/EVIDENCE-WORDS.md; tools/evidence_words.py).
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import evidence_words
    # Hard failures since December 19, 2026 (founder: standard enforced, not advisory); TEN_STRICT_EVIDENCE=0 downgrades.
    for rel, hit, why in evidence_words.scan(DIST) + evidence_words.scan_studies(os.path.join(ROOT, 'studies')):
        msg = f'{rel}: "{hit}" crosses the evidence boundary; say {why}'
        if os.environ.get('TEN_STRICT_EVIDENCE') != '0': bad.append(msg)
        else: print('WARNING: ' + msg)
    # Study vocabulary (founder, December 28, 2026; tools/vocabulary_check.py, content/study-vocabulary.json): a word a study's
    # protocol does not use must not appear in its chart titles, chart images, captions, alt text, reused texts or posts.
    import vocabulary_check
    for h in vocabulary_check.scan_studies(ROOT):
        if h[0] == 'FAIL' and os.environ.get('TEN_STRICT_VOCABULARY') != '0': bad.append('study vocabulary: ' + vocabulary_check.fmt(h))
        else: print('WARNING: study vocabulary: ' + vocabulary_check.fmt(h))
    # One place sets a chart's title (founder, December 28, 2026; tools/chart_title_source.py): standalone.py SPEC vs the drawn image.
    import chart_title_source
    for sd in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        for lvl, msg in chart_title_source.check_study(os.path.dirname(sd)):
            m = f'{os.path.basename(os.path.dirname(sd))}: chart title source: {msg}'
            if lvl == 'FAIL': bad.append(m)
            else: print('WARNING: ' + m)
    # A review response that says "fixed" is checked by search (founder, December 28, 2026; tools/review_fix_check.py).
    import review_fix_check
    for sd in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        for lvl, msg in review_fix_check.check_study(os.path.dirname(sd)):
            m = f'{os.path.basename(os.path.dirname(sd))}: review response: {msg}'
            if lvl == 'FAIL': bad.append(m)
            else: print('WARNING: ' + m)
    # Words a finding cannot travel without (founder, December 28, 2026; tools/required_words.py, content/study-vocabulary.json "require").
    import required_words
    for h in required_words.scan(ROOT):
        if h[0] == 'FAIL' and os.environ.get('TEN_STRICT_REQUIRED') != '0': bad.append('required words: ' + required_words.fmt(h))
        else: print('WARNING: required words: ' + required_words.fmt(h))
    # Cards come from the text they show (founder, December 28, 2026; tools/card_check.py): provenance of each card, no "/s/None" link.
    import card_check
    for sd in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        for lvl, msg in card_check.check_study(os.path.dirname(sd)):
            m = f'{os.path.basename(os.path.dirname(sd))}: cards: {msg}'
            if lvl == 'FAIL': bad.append(m)
            else: print('WARNING: ' + m)
    for pth in card_check.none_links(ROOT): bad.append(f'{pth}: prints the link "/s/None" (no short address for the study yet)')
    # Outcome labels come from the tests table (founder, December 28, 2026; tools/outcome_label_check.py).
    import outcome_label_check
    for sd in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        for lvl, msg in outcome_label_check.check_study(os.path.dirname(sd)):
            m = f'{os.path.basename(os.path.dirname(sd))}: outcome label: {msg}'
            if lvl == 'FAIL': bad.append(m)
            else: print('WARNING: ' + m)
    for x in published_studies():
        if x['slug'] not in rebuild_scope(): print(f'WARNING: {x["slug"]}: no rebuild_scope line in site.json (does its rebuild script recalculate the tests or redraw saved results?)')
    # Calendar words (founder, December 28, 2026; tools/calendar_words.py): "now", "lately", "last year" need a named period.
    import calendar_words
    for h in calendar_words.scan(ROOT):
        if h[0] == 'FAIL' and os.environ.get('TEN_STRICT_CALENDAR') != '0': bad.append('calendar word: ' + calendar_words.fmt(h))
        else: print('WARNING: calendar word: ' + calendar_words.fmt(h))
    # Headline texts against the study's own record (founder, December 28, 2026; tools/claim_check.py): figures, tie phrases, review stamp.
    import claim_check
    for sd in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        for lvl, msg in claim_check.check_study(os.path.dirname(sd)):
            m = f'{os.path.basename(os.path.dirname(sd))}: claim check: {msg}'
            if lvl == 'FAIL' and os.environ.get('TEN_STRICT_CLAIMS') != '0': bad.append(m)
            else: print('WARNING: ' + m)
    # Writing tells (founder, December 27, 2026; tools/writing_tells.py): filler, buzzwords, the "it's not X, it's Y" flip, vague
    # closers. Warn-only; TEN_STRICT_WRITING_TELLS=1 turns the FAIL-level hits (the flip, a short banned list) into failures.
    import writing_tells
    try: wt = writing_tells.scan_all(DIST)
    except Exception as e:
        print(f'WARNING: writing-tell scan failed: {e}'); wt = {}
    wt_fail = [(k, h) for k, hs in wt.items() for h in hs if h[0] == 'FAIL']
    for k, (lvl, rule, ctx, why) in wt_fail:
        m = f'{k}: writing tell [{rule}] "{ctx}": {why}'
        if os.environ.get('TEN_STRICT_WRITING_TELLS') == '1': bad.append(m)
        else: print('WARNING: ' + m)
    print(f'Writing tells: {sum(len(hs) for hs in wt.values())} hits in {len(wt)} texts ({len(wt_fail)} FAIL-level); '
          'list them with python3 tools/writing_tells.py --all')
    # Standalone ("cold reader") check of each study's reused texts (distribution/WRITING-STANDARD.md).
    import standalone_check
    sys.path.insert(0, os.path.join(ROOT, 'tools', 'reader_sim'))
    import short_items
    for sd in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        for lvl, msg in standalone_check.check_study(os.path.dirname(sd)):
            m = f'{os.path.basename(os.path.dirname(sd))}: {msg}'
            if lvl == 'FAIL' and os.environ.get('TEN_STRICT_STANDALONE') != '0': bad.append(m)
            else: print(('WARNING: ' if lvl == 'WARN' else 'WARNING (downgraded): ') + m)
    # On-chart gap labels (founder, Dec 21 and Dec 26, 2026): a declared gap needs a shaded band and a plain label drawn on the chart.
    import chart_gap_check
    for sd in sorted(glob.glob(os.path.join(ROOT, 'studies', '*', 'study.json'))):
        for lvl, msg in chart_gap_check.check_study(os.path.dirname(sd)):
            m = f'{os.path.basename(os.path.dirname(sd))}: {msg}'
            if lvl == 'FAIL': bad.append(m)
            else: print('WARNING: ' + m)
    # Newcomer-comprehension records (founder, Dec 21, 2026): WARN only until every live text has been read (tools/comprehension_gate.py).
    import comprehension_gate, comprehension_coverage
    try:
        cg_items = short_items.collect(ROOT, DIST)
        cg_problems, cg_ok = comprehension_gate.report(cg_items, comprehension_gate.load_records())
        for w in cg_problems: print('WARNING: newcomer comprehension: ' + w)
        print(f'Newcomer comprehension: {cg_ok} of {len(cg_items)} short texts have a passing reading')
        # Founder, Dec 24, 2026: new or changed public texts must have a passing reader check; the Dec 24 backlog is listed in content/comprehension-grandfathered.json.
        for i in comprehension_gate.blocking(cg_items, comprehension_gate.load_records())[:20]:
            msg = f'{i["id"]}: new or changed text with no passing newcomer reading (tools/comprehension_gate.py; reader_sim/NEWCOMER-WRITING.md)'
            if os.environ.get('TEN_STRICT_COMPREHENSION') != '0': bad.append(msg)
            else: print('WARNING: ' + msg)
    except Exception as e:   # noqa: BLE001 a collection fault must not stop unrelated commits; the gate itself (--all) is strict
        print(f'WARNING: newcomer comprehension could not be collected ({type(e).__name__}: {e})')
    for pth in comprehension_coverage.uncovered(ROOT):   # a public text source no collector reads cannot ship unread
        bad.append(f'{pth}: public text source not covered by the newcomer-comprehension gate (tools/comprehension_coverage.py)')
    for w in guide_example_warnings() + discovery_warnings(): print('WARNING: ' + w)
    print('Check passed' if not bad else 'Check FAILED:\n  ' + '\n  '.join(bad))
    if S['pending']: print('Pending settings:\n  ' + '\n  '.join(S['pending']))
    return not bad

if __name__ == '__main__':
    build()
    if '--check' in sys.argv: sys.exit(0 if check() else 1)
