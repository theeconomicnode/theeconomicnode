#!/usr/bin/env python3
"""
zenodo_meta.py: the one metadata standard for every Zenodo deposit of a study (decision: trust
step E). Generates, from the study's own study.json, so the deposit, the page and GitHub's citation box never
disagree:

  studies/<slug>/zenodo.json     Zenodo deposit metadata (same format as the repository's .zenodo.json)
  studies/<slug>/CITATION.cff    citation file for the study

  python3 tools/zenodo_meta.py studies/<slug>           write both files
  python3 tools/zenodo_meta.py --check studies/<slug>   fail if either is missing or out of date (release check runs this)

The standard (also in tools/STUDY-PACKAGE.md):
  creator        always "The Economic Node", never a person
  title          "<title> (v<version>)"; version and publication date from study.json
  description    older versions: question and short answer, limitations, licence split. From PLAIN_DEPOSIT_FROM (plain_deposit):
                 the finding sentence, the question, what it does not show, the period, where the full study is, AI-review note
  licence        cc-by-4.0 on the record; the notes give MIT for code and CC0 1.0 for data
  keywords       Bitcoin, empirical economics, the territory, the claim type, then study.json keywords
  related identifiers, from study.json, only for identifiers that exist:
                 isVariantFormOf   the study page on theeconomicnode.com (the same work as a web page)
                 isVersionOf       concept_doi (all versions of this study)
                 isNewVersionOf    the DOI of the version listed in supersedes
                 references        earlier studies of ours named in related, once they have a DOI
                 cites             each entry in references: its DOI (an arXiv id as its arXiv DOI, 10.48550/arXiv.<id>;
                                   an NBER working paper URL as its NBER DOI, 10.3386/w<n>), otherwise its URL, so
                                   citation indexes (DataCite, OpenAlex) can connect the record to what it cites
                 isDerivedFrom     each external dataset in sources that has a doi or url
                 isCompiledBy      the code at the exact commit in the public repository (provenance.repo_commit)
                 isSupplementedBy  the study's dataset (data API datapackage.json) and its Hugging Face and Kaggle mirrors
  references     every entry in study.json references, as a formatted citation (with or without an identifier)
Adds no claim of discovery or citation; it only makes the connections machine-readable.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, 'site.json')))
REG = json.load(open(os.path.join(ROOT, 'studies.json')))


def _rid(identifier, relation, rtype=None, scheme=None):
    r = {'identifier': identifier, 'relation': relation}
    if scheme: r['scheme'] = scheme
    if rtype: r['resource_type'] = rtype
    return r


def _doi_url(doi):
    return doi if doi.startswith('http') else f'https://doi.org/{doi}'


NBER_PAPER = re.compile(r'^https?://(?:www\.)?nber\.org/papers/(w\d+)/?$', re.I)


def ref_doi(ref):
    """The DOI of a reference: its own, else one its identifier fixes by rule (arXiv's DataCite DOI, an NBER working
    paper's DOI), else None. Only rules that hold for every identifier of that form; never a lookup or a guess."""
    if ref.get('doi'): return ref['doi']
    if ref.get('arxiv'): return f'10.48550/arXiv.{ref["arxiv"]}'
    m = NBER_PAPER.match(ref.get('url') or '')
    return f'10.3386/{m.group(1)}' if m else None


def _ref_text(ref):
    t = ref['citation'].rstrip('.')
    doi = ref_doi(ref)
    if ref.get('arxiv'): t += f'. arXiv:{ref["arxiv"]}'
    if doi: t += f'. https://doi.org/{doi}'
    elif ref.get('url'): t += f'. {ref["url"]}'
    return t


def related_study_ids(sj):
    """Ids of our studies named in study.json related (entries are {"study": id, ...}; a bare id is accepted too)."""
    out = []
    for r in sj.get('related') or []:
        rid = r.get('study') if isinstance(r, dict) else r
        if rid is not None: out.append(str(rid))
    return out


def _citable_doi(other, root=None):
    """The DOI to cite for one of our studies: its current version's, or, in the hours between a new
    version going live and its DOI being minted, the DOI of the version it supersedes. Without this,
    every study that names it would lose its reference line (and fail the metadata check) each time
    the named study is revised."""
    if other.get('doi'): return other['doi']
    path = os.path.join(root or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'studies'),
                        other.get('slug', ''), 'study.json')
    try:
        prev = json.load(open(path, encoding='utf-8')).get('supersedes') or []
    except (OSError, ValueError):
        return ''
    for p in prev:
        if isinstance(p, dict) and p.get('doi'): return p['doi']
    return ''


# Founder, Dec 20-21, 2026: nothing public goes out without the voice, plain-words and evidence rules. A Zenodo record cannot
# be edited once it has a DOI, so the plain form below applies to every version whose latest revision is dated from
# PLAIN_DEPOSIT_FROM (the next version of each live study, and every new study). Versions revised earlier keep their
# signed zenodo.json, so `--check` keeps passing on them.
PLAIN_DEPOSIT_FROM = '2026-12-22'
OLD_NOTES = ('Research text and charts: CC BY 4.0. Code: MIT. Datasets: CC0 1.0. See LICENSE.md in the deposit. '
             'Reviews by AI models are published with the study; they are not peer review.')
PLAIN_NOTES = ('Text and charts: CC BY 4.0. Code: MIT. Data: CC0 1.0 (no rights reserved). See LICENSE.md in the deposit. '
               'Reviewed by AI models, which is not peer review; the reviews are published with the study.')


def revision_date(sj):
    """The date of this version's latest revision: the newest changelog entry, else the publication date."""
    dates = [str(c.get('date') or '') for c in sj.get('changelog') or [] if isinstance(c, dict)]
    return max(dates + [str(sj.get('date') or '')])


def plain_deposit(sj):
    return revision_date(sj) >= PLAIN_DEPOSIT_FROM


def _plain_ok(t):
    import plain_words as pw
    return not (pw.AUDIT_WORDING.search(t) or pw.PLAIN_TOP_RE.search(t))


def plain_description(sj, url):
    """The deposit text a newcomer can read cold: the finding first, then the question, what it does not show, what was
    measured, and where everything is. Technical wording stays in the full study, not in the opening."""
    finding = sj.get('finding_sentence') or sj['short_answer']
    asked = sj.get('reader_question') or sj['question']
    out = [f'<p>{finding}</p>', f'<p>The question: {asked}</p>']
    lines = [sj['does_not_show']] if sj.get('does_not_show') else []
    for l in sj.get('limitations') or []:
        if len(lines) >= 3: break
        if _plain_ok(l) and not any(l[:40].lower() == x[:40].lower() for x in lines): lines.append(l)
    if lines:
        out.append('<p>What this does not show:</p><ul>' + ''.join(f'<li>{l}</li>' for l in lines) + '</ul>')
    if sj.get('period'): out.append(f'<p>Period covered: {sj["period"]}.</p>')
    out.append(f'<p>The full study, with its data (CC0, free to reuse), code (MIT license) and reviews, is at {url} '
               'Reviewed by AI models, which is not peer review; the reviews are published with the study. '
               'Technical terms and the exact measures are explained in the full study.</p>')
    return out


def zenodo(sj):
    url = f'{S["base_url"]}/research/{sj["slug"]}/'
    rel = [_rid(url, 'isVariantFormOf', 'publication-workingpaper')]
    if sj.get('concept_doi'): rel.append(_rid(_doi_url(sj['concept_doi']), 'isVersionOf', 'publication-workingpaper'))
    for prev in sj.get('supersedes') or []:
        doi = prev.get('doi') if isinstance(prev, dict) else None
        if doi: rel.append(_rid(_doi_url(doi), 'isNewVersionOf', 'publication-workingpaper'))
    ours = {str(s['id']): s for s in REG['studies']}
    for rid in related_study_ids(sj):
        other = ours.get(rid)
        doi = _citable_doi(other) if other else ''
        if doi and other.get('date') and other['date'] < sj['date']:
            rel.append(_rid(_doi_url(doi), 'references', 'publication-workingpaper'))
    for ref in sj.get('references') or []:
        doi = ref_doi(ref)
        if doi: rel.append(_rid(_doi_url(doi), 'cites'))
        elif ref.get('url'): rel.append(_rid(ref['url'], 'cites', scheme='url'))
    for src in sj.get('sources') or []:
        ident = _doi_url(src['doi']) if src.get('doi') else src.get('url')
        if ident: rel.append(_rid(ident, 'isDerivedFrom', 'dataset'))
    commit = (sj.get('provenance') or {}).get('repo_commit')
    if commit:
        # the code at that commit created the study's tables and charts (DataCite IsCompiledBy; founder, Dec 10, 2026)
        rel.append(_rid(f'{S["repo_url"]}/tree/{commit}/studies/{sj["slug"]}', 'isCompiledBy', 'software'))
    else:  # no recorded commit: the study's code folder in the public repository (the deposit zip also holds it)
        rel.append(_rid(f'{S["repo_url"]}/tree/main/studies/{sj["slug"]}/code', 'isCompiledBy', 'software'))
    data_dir = os.path.join(ROOT, 'studies', sj['slug'], 'data')
    if os.path.isdir(data_dir) and any(f.endswith('.csv') for f in os.listdir(data_dir)):
        # the study's dataset and its mirrors supplement the record (DataCite IsSupplementedBy; founder, Dec 10, 2026)
        major = 'v' + (str(sj.get('version') or '1').split('.')[0] or '1')
        mirror = re.sub(r'[^a-z0-9-]+', '-', f'economic-node-{sj["slug"]}'.lower()).strip('-')[:50].rstrip('-')
        for ident in (f'{S["base_url"]}/data/{sj["slug"]}/{major}/datapackage.json',
                      f'https://huggingface.co/datasets/theeconomicnode/{mirror}',
                      f'https://www.kaggle.com/datasets/theeconomicnode/{mirror}'):
            rel.append(_rid(ident, 'isSupplementedBy', 'dataset'))
    if plain_deposit(sj):
        desc = plain_description(sj, url)
        notes = PLAIN_NOTES
    else:
        kind = 'Study'
        desc = [f'<p><b>{kind} {sj["id"]}, version {sj["version"]}.</b> {sj["question"]}</p>', f'<p>{abstract(sj)}</p>']
        if sj.get('limitations'):
            desc.append('<p>What this evidence cannot tell us:</p><ul>' + ''.join(f'<li>{l}</li>' for l in sj['limitations']) + '</ul>')
        desc.append(f'<p>Full study, data, code, frozen protocol with its timestamp proof, and reviews: {url}</p>')
        notes = OLD_NOTES
    meta = {
        'title': f'{sj["title"]} (v{sj["version"]})',
        'creators': [{'name': S['name']}],
        'upload_type': 'publication',
        'publication_type': 'workingpaper',
        'publication_date': sj['date'],
        'version': str(sj['version']),
        'description': ''.join(desc),
        'access_right': 'open',
        'license': 'cc-by-4.0',
        'language': 'eng',
        'keywords': list(dict.fromkeys(['Bitcoin', 'empirical economics', sj['territory'], f'{sj["claim_type"]} claim'] + (sj.get('keywords') or []))),
        'related_identifiers': rel,
        'notes': notes,
    }
    if sj.get('doi'): meta['doi'] = sj['doi']
    refs = [_ref_text(r) for r in sj.get('references') or []]
    if refs: meta['references'] = refs
    return json.dumps(meta, indent=2, ensure_ascii=False) + '\n'


# Founder, Dec 19, 2026 (release-process audit; writing standard section 3): the deposit's description and the citation
# abstract travel alone, so they lead with the one-sentence finding, which is written and checked to stand on its own,
# not the short answer, which answers the page's question. Studies dated from FINDING_LED_FROM; earlier ones keep their
# signed metadata until their next version (same start as standalone_check.SHORT_FROM).
FINDING_LED_FROM = '2026-12-20'


def abstract(sj):
    """The sentence a deposit or citation leads with (see FINDING_LED_FROM)."""
    if (str(sj.get('date') or '') >= FINDING_LED_FROM or plain_deposit(sj)) and sj.get('finding_sentence'):
        return sj['finding_sentence']
    return sj['short_answer']


def _y(s):
    return json.dumps(str(s), ensure_ascii=False)  # JSON strings are valid YAML scalars


def cff(sj):
    url = f'{S["base_url"]}/research/{sj["slug"]}/'
    lines = ['cff-version: 1.2.0',
             'message: "If you use this study, its data or code, please cite it as below."',
             'type: dataset',
             f'title: {_y(sj["title"])}',
             f'version: {_y(sj["version"])}',
             f'date-released: {_y(sj["date"])}',
             'authors:', f'  - name: {_y(S["name"])}', f'    website: {_y(S["base_url"])}',
             f'url: {_y(url)}',
             f'repository-code: {_y(S["repo_url"])}',
             'license:', '  - CC-BY-4.0', '  - MIT', '  - CC0-1.0',
             f'abstract: {_y(abstract(sj))}']
    if sj.get('doi'): lines.append(f'doi: {_y(sj["doi"])}')
    if sj.get('concept_doi'):
        lines += ['identifiers:', '  - type: doi', f'    value: {_y(sj["concept_doi"])}',
                  '    description: "All versions of this study (concept DOI)"']
    lines += ['keywords:'] + [f'  - {_y(k)}' for k in json.loads(zenodo(sj))['keywords']]
    lines += ['preferred-citation:', '  type: report', f'  title: {_y(sj["title"])}',
              '  authors:', f'    - name: {_y(S["name"])}', f'  institution:', f'    name: {_y(S["name"])}',
              f'  year: {int(sj["date"][:4])}', f'  version: {_y(sj["version"])}', f'  url: {_y(url)}']
    if sj.get('doi'): lines.append(f'  doi: {_y(sj["doi"])}')
    return '\n'.join(lines) + '\n'


def outputs(d):
    with open(os.path.join(d, 'study.json'), encoding='utf-8') as f:
        sj = json.load(f)
    return {'zenodo.json': zenodo(sj), 'CITATION.cff': cff(sj)}


def _read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def check(d):
    """Returns a list of problems (empty when both files exist and match study.json)."""
    bad = []
    try:
        want = outputs(d)
    except (KeyError, ValueError, OSError) as e:
        return [f'cannot build Zenodo metadata from study.json: {e!r}']
    for name, text in want.items():
        p = os.path.join(d, name)
        if not os.path.exists(p): bad.append(f'{name} missing (run python3 tools/zenodo_meta.py {d})')
        elif _read(p) != text: bad.append(f'{name} out of date with study.json (run python3 tools/zenodo_meta.py {d})')
    return bad


def main(argv):
    if not argv or argv == ['--check']: sys.exit(__doc__)
    if argv[0] == '--check':
        bad = check(argv[1].rstrip('/'))
        for b in bad: print('FAIL  ' + b)
        print('ZENODO METADATA ' + ('OK' if not bad else 'FAILED'))
        return 1 if bad else 0
    d = argv[0].rstrip('/')
    for name, text in outputs(d).items():
        with open(os.path.join(d, name), 'w', encoding='utf-8') as f:
            f.write(text)
        print(f'wrote {os.path.join(d, name)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
