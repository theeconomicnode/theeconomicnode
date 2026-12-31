#!/usr/bin/env python3
"""Coverage check for the newcomer-comprehension gate: lists every text-bearing public source that no collector claims.

    python3 tools/comprehension_coverage.py [--root .]      exit 1 if any source is unclaimed

A source is a file under distribution/, content/, dist/ top level, or a tools/distribute template that holds text a
reader meets. It is covered when a collector in tools/reader_sim/generated_items.py (or study/page/glossary collection in
short_items.py) claims it, or when it is listed in EXCLUDED with a reason. A new source therefore cannot go public unread.
"""
import fnmatch, glob, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, 'reader_sim'))
import generated_items

STUDY_PAGE = ['studies/*/study.json', 'studies/*/index.html', 'studies/*/code/standalone.py', 'content/chart-titles.json',
              'content/*.html', 'content/**/*.html', 'glossary.json', 'dist/**/index.html']
EXCLUDED = {   # pattern: reason
    'distribution/*.md': 'writing rules for authors, not reader text',
    'distribution/reviews/*/review.*': 'review records of posts already sent', 'distribution/queue/*/review.*': 'review records', 'distribution/held/*/review.*': 'review records',
    'distribution/held/*/video.json': 'video build data; the captions are read from distribution/media',
    'distribution/queue/*/*.png': 'pictures (their words come from postcards.toml and the post text)',
    'distribution/pipeline.json': 'machine state', 'distribution/media-hold.json': 'machine state',
    'distribution/digest-order.txt': 'ordering list', 'distribution/voice-released.txt': 'ids', 'distribution/reviews-before-stamps.txt': 'review hashes',
    'distribution/zenodo-github.json': 'machine data', 'distribution/history-rewrite-map.tsv': 'machine data',
    'distribution/*.toml': 'targets, follows, channels, retractions: no new reader text',
    'distribution/withdrawn/**': 'withdrawn, never sent', 'distribution/datawrapper/**': 'chart settings',
    'content/claim-box/*.json': 'claim-box wording, OFF by default (site.json claim_box); the 12-reader misreading check of the design (section 4) must pass before claim_box.enabled is turned on',
    'content/study-vocabulary.json': 'internal avoid-lists for the vocabulary check, never shown', 'content/vocabulary-grandfathered.json': 'hashes of hits already live (vocabulary check)', 'content/required-grandfathered.json': 'hashes of hits already live (required-words check)', 'content/calendar-grandfathered.json': 'hashes of hits already live (calendar-word check)',
    'content/comprehension.json': 'gate records', 'content/comprehension-grandfathered.json': 'gate backlog list (hashes)', 'content/comprehension-log.json': 'gate first-pass log', 'content/methods-notes/*': 'covered as pages (dist) and by the notes review',
    'dist/404.html': 'error page', 'dist/*.txt': 'verification and robots files', 'tools/distribute/brief-posts.md': 'writer brief, not reader text', 'tools/distribute/requirements.txt': 'code',
    'dist/*.xml': 'sitemaps and feeds read via dist/feed.json', 'dist/podcast/*/**': 'audio and per-episode build files',
    'dist/**/*.json': 'machine data', 'dist/og/**': 'share images (their words come from titles and card sentences)',
}


def claimed():
    pats = [g for _, (_, gs) in generated_items.COLLECTORS.items() for g in gs]
    return pats + STUDY_PAGE


def sources(root):
    out = set()
    for pat in ('distribution/**/*', 'content/**/*', 'tools/distribute/*.md', 'tools/distribute/*.txt'):
        out |= {os.path.relpath(p, root) for p in glob.glob(os.path.join(root, pat), recursive=True) if os.path.isfile(p)}
    out |= {f'dist/{f}' for f in os.listdir(os.path.join(root, 'dist'))} if os.path.isdir(os.path.join(root, 'dist')) else set()
    return sorted(x for x in out if x.rsplit('.', 1)[-1] in ('toml', 'md', 'html', 'txt', 'json', 'xml', 'held'))


def match(path, pats):
    return any(fnmatch.fnmatch(path, g) or fnmatch.fnmatch(path, g.replace('**/', '')) for g in pats)


def uncovered(root=ROOT):
    c, ex = claimed(), list(EXCLUDED)
    return [p for p in sources(root) if not match(p, c) and not match(p, ex)]


def main():
    root = sys.argv[sys.argv.index('--root') + 1] if '--root' in sys.argv else ROOT
    un = uncovered(root)
    print('Covered sources: ' + '; '.join(generated_items.COLLECTORS) + '; study fields, charts, "In 30 seconds"; page ledes; glossary')
    if un:
        print(f'{len(un)} text source(s) no collector claims (add a collector or an EXCLUDED reason):'); [print('  ' + p) for p in un]
        return 1
    print('every public text source is claimed'); return 0


if __name__ == '__main__':
    sys.exit(main())
