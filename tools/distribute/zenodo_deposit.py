#!/usr/bin/env python3
"""
zenodo_deposit.py: deposits each published study on Zenodo and writes its DOI back. Standard library only.

  python3 tools/distribute/zenodo_deposit.py deposit --state <dir> [--dry-run]   deposit what has no DOI yet
  python3 tools/distribute/zenodo_deposit.py apply --state <dir>                 write recorded DOIs into the study files
  python3 tools/distribute/zenodo_deposit.py sync [--dry-run]                     bring published records' metadata in step

Why: RUNBOOK "Publish a study", step 8, was a manual deposit, and agents cannot create GitHub releases, so study #1
went out without a DOI and the scholarly indexes (DataCite, OpenAlex, Google Scholar) had nothing to pick up.

deposit: for every study in studies.json that is published, is a study, has no DOI in study.json,
and has no published deposit recorded in <state>/zenodo/<slug>-v<version>.json:
  1. zips studies/<slug>/ (page, data, code, protocol and its timestamp proof, reviews, licence, citation file);
  2. creates the deposit (a new version of concept_doi when the study already has one), uploads the zip, and sets the
     metadata from studies/<slug>/zenodo.json, the one deposit standard (tools/zenodo_meta.py: creator "The Economic
     Node", never a person);
  3. publishes it and records the DOI and concept DOI in the state file at once, so a run never deposits twice. A run
     that fails between creating and publishing leaves the draft id in the state file, and the next run reuses it.
apply: copies recorded DOIs into study.json (doi, concept_doi) and studies.json (doi), then regenerates zenodo.json
and CITATION.cff. The workflow runs it on a branch and opens a pull request, which an agent merges (a fix).

Runs only when ZENODO_ENABLED is "true" and the secret ZENODO_TOKEN is set (a Zenodo personal access token with the
scopes deposit:write and deposit:actions; distribution/SETUP.md section 17). ZENODO_URL may point at
https://sandbox.zenodo.org for a test.
"""
import argparse, html, io, json, os, re, sys, urllib.error, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
KINDS = ('study',)
UA = 'TheEconomicNode-zenodo/1.0 (+https://theeconomicnode.com)'


def _record_version(z, doi):
    """The version Zenodo holds for a DOI, or None when it cannot be read (then nothing is deposited)."""
    try:
        md = z.call('GET', f'/api/records/{doi.rsplit(".", 1)[1]}').get('metadata') or {}
    except RuntimeError:
        return None
    return str(md.get('version') or '').lstrip('v') or None


def todo(root=ROOT, state=None, z=None):
    """Studies to deposit: published and without a DOI, or (when z is given) whose DOI is that of an earlier version,
    which needs a new version deposit. Until December 24, 2026 a version bump that left the earlier DOI in study.json
    was never deposited: #9 v1.3 sat on the v1.2 record, so Zenodo, DataCite and the weekly check showed v1.2."""
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    out = []
    for s in reg['studies']:
        if not s.get('published') or (s.get('kind') or 'study') not in KINDS:
            continue
        p = os.path.join(root, 'studies', s['slug'], 'study.json')
        if not os.path.isfile(p):
            continue
        sj = json.load(open(p, encoding='utf-8'))
        version = str(sj.get('version') or s.get('version') or '1.0')
        rec = load(state, s['slug'], version) if state else {}
        if sj.get('doi'):
            # a recorded DOI for this version means it is deposited and only waits for its write-back pull request
            if z is None or rec.get('doi') or not sj['doi'].startswith('10.5281/zenodo.'):
                continue
            held = _record_version(z, sj['doi'])
            if held is None or held == version.lstrip('v'):
                continue
        elif rec.get('doi'):
            continue
        out.append((s, sj, rec))
    return out


def rec_path(state, slug, version):
    return os.path.join(state, 'zenodo', f'{slug}-v{version}.json')


def load(state, slug, version):
    p = rec_path(state, slug, version)
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}


def load_all(state, slug):
    d = os.path.join(state, 'zenodo')
    out = []
    for n in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if n.startswith(slug + '-v') and n.endswith('.json'):
            try:
                r = json.load(open(os.path.join(d, n), encoding='utf-8'))
                if r.get('slug') == slug:
                    out.append(r)
            except ValueError:
                pass
    return out


def save(state, slug, version, rec):
    p = rec_path(state, slug, version)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(rec, open(p, 'w', encoding='utf-8'), indent=1)


def package_zip(root, slug):
    """The study folder as a zip, without caches. Returns (filename, bytes)."""
    d = os.path.join(root, 'studies', slug)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        for base, dirs, files in os.walk(d):
            dirs[:] = sorted(x for x in dirs if x not in ('__pycache__', '.git'))
            for f in sorted(files):
                if f.endswith('.pyc'):
                    continue
                full = os.path.join(base, f)
                z.write(full, os.path.join(slug, os.path.relpath(full, d)))
    return f'{slug}.zip', buf.getvalue()


def _study_links(root, slug):
    """Links between our own studies that can change after a deposit (founder, December 15, 2026: richer Zenodo
    metadata, so citation graphs connect the studies). For this study: references to every study it names in related,
    and isReferencedBy from every published study that names it, wherever that study has a DOI. They are added at
    deposit and kept current by sync, not written into the signed zenodo.json, which would go out of date each time a
    later study gets its DOI."""
    sys.path.insert(0, os.path.dirname(HERE))
    import zenodo_meta
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    pub = {str(s['id']): s for s in reg['studies'] if s.get('published') and s.get('doi')}
    me = next((s for s in reg['studies'] if s['slug'] == slug), None)
    if me is None:
        return []
    out = []

    def related_of(sl):
        p = os.path.join(root, 'studies', sl, 'study.json')
        return zenodo_meta.related_study_ids(json.load(open(p, encoding='utf-8'))) if os.path.isfile(p) else []

    for rid in related_of(slug):
        other = pub.get(rid)
        if other and other['slug'] != slug:
            out.append({'identifier': f'https://doi.org/{other["doi"]}', 'relation': 'references',
                        'resource_type': 'publication-workingpaper'})
    for other in pub.values():
        if other['slug'] != slug and str(me['id']) in related_of(other['slug']):
            out.append({'identifier': f'https://doi.org/{other["doi"]}', 'relation': 'isReferencedBy',
                        'resource_type': 'publication-workingpaper'})
    return out


def _key(r):
    ident = str(r.get('identifier') or '').strip().lower()
    for pre in ('https://doi.org/', 'http://doi.org/', 'doi:'):
        if ident.startswith(pre):
            ident = ident[len(pre):]
    return (str(r.get('relation') or '').lower(), ident.rstrip('/'))


def metadata(root, slug):
    meta = json.load(open(os.path.join(root, 'studies', slug, 'zenodo.json'), encoding='utf-8'))
    meta.pop('doi', None)  # Zenodo assigns it
    rel, seen = [], set()
    for r in (meta.get('related_identifiers') or []) + _study_links(root, slug):
        if _key(r) not in seen:
            seen.add(_key(r))
            rel.append(r)
    meta['related_identifiers'] = rel
    return meta


class Zenodo:
    def __init__(self, token, base='https://zenodo.org', opener=None):
        self.token, self.base = token, base.rstrip('/')
        self.opener = opener or urllib.request.urlopen

    def call(self, method, url, body=None, raw=None):
        url = url if url.startswith('http') else self.base + url
        data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
        h = {'User-Agent': UA, 'Accept': 'application/json'}
        if self.token:  # a dry run without a token reads public records only
            h['Authorization'] = f'Bearer {self.token}'
        if raw is not None:
            h['Content-Type'] = 'application/octet-stream'
        elif body is not None:
            h['Content-Type'] = 'application/json'
        req = urllib.request.Request(url, data=data, method=method, headers=h)
        try:
            with self.opener(req, timeout=300) as r:
                txt = r.read()
                return json.loads(txt) if txt else {}
        except urllib.error.HTTPError as e:
            raise RuntimeError(f'Zenodo {method} {url}: HTTP {e.code} {e.read()[:300]!r}') from None


def draft_for(z, sj, rec):
    """The deposit to fill: the recorded unpublished draft, a new version of concept_doi, or a new deposit."""
    if rec.get('deposition_id'):
        return z.call('GET', f'/api/deposit/depositions/{rec["deposition_id"]}')
    concept = sj.get('concept_doi') or ''
    if concept.startswith('10.5281/zenodo.'):
        latest = z.call('GET', f'/api/records/{concept.rsplit(".", 1)[1]}')  # the concept id resolves to the latest version
        nv = z.call('POST', f'/api/deposit/depositions/{latest["id"]}/actions/newversion')
        d = z.call('GET', nv['links']['latest_draft'])
        for f in d.get('files', []):  # the new version starts with the old files; it carries only the new package
            z.call('DELETE', f['links']['self'])
        return z.call('GET', nv['links']['latest_draft'])
    return z.call('POST', '/api/deposit/depositions', body={})


def deposit(root, state, z, dry=False, log=print):
    done = []
    for s, sj, rec in todo(root, state, z):
        slug, version = s['slug'], sj.get('version') or s.get('version') or '1.0'
        if dry:
            log(f'{slug} v{version}: would deposit ({"new version of " + sj["concept_doi"] if sj.get("concept_doi") else "new record"})')
            continue
        d = draft_for(z, sj, rec)
        rec.update({'slug': slug, 'version': version, 'deposition_id': d['id']})
        save(state, slug, version, rec)
        name, data = package_zip(root, slug)
        if not any(f.get('filename', f.get('key')) == name for f in d.get('files', [])):
            z.call('PUT', f'{d["links"]["bucket"]}/{name}', raw=data)
        z.call('PUT', f'/api/deposit/depositions/{d["id"]}', body={'metadata': metadata(root, slug)})
        pub = z.call('POST', f'/api/deposit/depositions/{d["id"]}/actions/publish')
        rec.update({'doi': pub.get('doi'), 'concept_doi': pub.get('conceptdoi'), 'record_url': pub.get('links', {}).get('html')})
        save(state, slug, version, rec)
        log(f'{slug} v{version}: deposited, DOI {rec["doi"]} (concept {rec["concept_doi"]})')
        done.append(rec)
    return done


SYNCED = ('title', 'related_identifiers', 'references')


def sync(root, z, dry=False, log=print):
    """Brings each study's published Zenodo record in step with its metadata (same version only): the title when the
    page was retitled after its DOI was minted, and the related identifiers and references, including links to and
    from studies that received their DOI later (founder, December 15, 2026: richer Zenodo metadata). A metadata edit
    keeps the DOI. A different version is a new deposit, never an edit, so a record whose version differs is left
    alone. Identifiers Zenodo holds that are not ours to set are kept. Returns the slugs edited."""
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    done = []
    for s in reg['studies']:
        if not s.get('published') or (s.get('kind') or 'study') not in KINDS:
            continue
        d = os.path.join(root, 'studies', s['slug'])
        if not os.path.isfile(os.path.join(d, 'zenodo.json')):
            continue
        sj = json.load(open(os.path.join(d, 'study.json'), encoding='utf-8'))
        doi = sj.get('doi') or ''
        if not doi.startswith('10.5281/zenodo.'):
            continue
        want = metadata(root, s['slug'])
        dep = z.call('GET', f'/api/deposit/depositions/{doi.rsplit(".", 1)[1]}')
        have = dep.get('metadata') or {}
        if str(have.get('version') or '') != str(want.get('version') or ''):
            continue
        have_rel = {_key(r) for r in have.get('related_identifiers') or []}
        missing = [r for r in want.get('related_identifiers') or [] if _key(r) not in have_rel]
        changes = []
        if have.get('title') != want.get('title'):
            changes.append(f'title "{have.get("title")}" -> "{want.get("title")}"')
        if missing:
            changes.append(f'{len(missing)} related identifier(s): ' + ', '.join(f'{r["relation"]} {r["identifier"]}' for r in missing))
        if (want.get('references') or []) != (have.get('references') or []) and want.get('references'):
            changes.append('references')
        if not changes:
            continue
        if dry:
            log(f'{s["slug"]}: would update {doi}: ' + '; '.join(changes))
            continue
        meta = dict(have)
        meta['title'] = want['title']
        mine = {_key(r) for r in want.get('related_identifiers') or []}
        meta['related_identifiers'] = list(want.get('related_identifiers') or []) + [
            r for r in have.get('related_identifiers') or [] if _key(r) not in mine]
        if want.get('references'):
            meta['references'] = want['references']
        z.call('POST', f'/api/deposit/depositions/{dep["id"]}/actions/edit')
        z.call('PUT', f'/api/deposit/depositions/{dep["id"]}', body={'metadata': meta})
        z.call('POST', f'/api/deposit/depositions/{dep["id"]}/actions/publish')
        log(f'{s["slug"]}: updated {doi}: ' + '; '.join(changes))
        done.append(s['slug'])
    return done


def apply(root, state, log=print):
    """Writes every recorded DOI that the study files lack, then refreshes the deposit metadata of every study, because
    studies cite each other's DOIs (December 28, 2026: five new DOIs left three citing studies out of date and the trust
    check failed on main). Returns the slugs whose DOI changed."""
    sys.path.insert(0, os.path.dirname(HERE))
    import zenodo_meta
    reg_p = os.path.join(root, 'studies.json')
    reg = json.load(open(reg_p, encoding='utf-8'))
    changed = []
    for s in reg['studies']:
        p = os.path.join(root, 'studies', s['slug'], 'study.json')
        if not os.path.isfile(p):
            continue
        sj = json.load(open(p, encoding='utf-8'))
        rec = load(state, s['slug'], sj.get('version') or s.get('version') or '1.0')
        if not rec.get('doi') or sj.get('doi') == rec['doi']:
            continue
        old = sj.get('doi')
        if old and old != rec['doi'] and not any(isinstance(x, dict) and x.get('doi') == old for x in sj.get('supersedes') or []):
            # a new version's DOI replaces the earlier one, which moves to "supersedes" (isNewVersionOf links)
            prev = next((r.get('version') for r in (load_all(state, s['slug'])) if r.get('doi') == old), None)
            if prev:
                sj['supersedes'] = [{'version': str(prev), 'doi': old}] + list(sj.get('supersedes') or [])
        sj['doi'] = rec['doi']
        if rec.get('concept_doi'):
            sj['concept_doi'] = rec['concept_doi']
        json.dump(sj, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        open(p, 'a', encoding='utf-8').write('\n')
        s['doi'] = rec['doi']
        changed.append(s['slug'])
        log(f'{s["slug"]}: DOI {rec["doi"]} written')
    if changed:
        json.dump(reg, open(reg_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        open(reg_p, 'a', encoding='utf-8').write('\n')
        refresh_metadata(root, reg, zenodo_meta, log)
    return changed


def refresh_metadata(root, reg, zenodo_meta, log=print):
    """Regenerates zenodo.json and CITATION.cff of every study from the register given. Returns the slugs written."""
    zenodo_meta.REG = reg   # read at import, before the new DOIs were written
    written = []
    for s in reg['studies']:
        d = os.path.join(root, 'studies', s['slug'])
        if not os.path.isfile(os.path.join(d, 'study.json')):
            continue
        for name, text in zenodo_meta.outputs(d).items():
            p = os.path.join(d, name)
            if os.path.isfile(p):
                with open(p, encoding='utf-8') as f:
                    if f.read() == text:
                        continue
            with open(p, 'w', encoding='utf-8') as f:
                f.write(text)
            if s['slug'] not in written:
                written.append(s['slug'])
                log(f'{s["slug"]}: deposit metadata refreshed, sign again')
    return written


def request_community(root, z, slug, community, comment='', dry=False, log=print):
    """Asks a Zenodo community's curators to include a study's current record (founder, December 29, 2026: a place in
    a community with independent curation is what an outside reproducibility check, CODECHECK, asks of a working paper).
    It is a request: the curators decide, and Zenodo shows their answer on the record. Nothing in the deposit changes,
    so the signed package and the DOI stay as they are. Returns True when Zenodo took the request."""
    if not re.fullmatch(r'[a-z0-9][a-z0-9_-]*', community or ''):
        raise SystemExit(f'bad community id: {community!r}')
    p = os.path.join(root, 'studies', slug, 'study.json')
    if not os.path.isfile(p):
        raise SystemExit(f'no study at studies/{slug}')
    doi = json.load(open(p, encoding='utf-8')).get('doi') or ''
    m = re.fullmatch(r'10\.5281/zenodo\.(\d+)', doi)
    if not m:
        raise SystemExit(f'{slug} has no Zenodo DOI yet')
    entry = {'id': community, 'require_review': True}
    if comment.strip():
        entry['comment'] = {'payload': {'content': html.escape(comment.strip()), 'format': 'html'}}
    if dry:
        log(f'would ask community {community} to include record {m.group(1)} ({slug}); note: {comment.strip() or "none"}')
        return True
    r = z.call('POST', f'/api/records/{m.group(1)}/communities', {'communities': [entry]})
    errors = r.get('errors') or []
    for e in errors:
        log(f'Zenodo refused: {e}')
    for ok in r.get('processed') or []:
        log(f'request sent to {ok.get("community_id") or community}: request {ok.get("request_id") or ok.get("request")}')
    return not errors and bool(r.get('processed'))


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('deposit', 'apply', 'sync', 'community'))
    ap.add_argument('--state')
    ap.add_argument('--study', help='community: the study slug')
    ap.add_argument('--community', help='community: the Zenodo community id (its address after /communities/)')
    ap.add_argument('--comment', default='', help='community: a short note to the curators')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    if a.cmd in ('deposit', 'apply') and not a.state:
        ap.error('--state is required for deposit and apply')
    if a.cmd == 'apply':
        apply(ROOT, a.state)
        return 0
    token = os.environ.get('ZENODO_TOKEN', '')
    if os.environ.get('ZENODO_ENABLED') != 'true' and not a.dry_run:
        print('ZENODO_ENABLED is not "true": nothing ' + ('sent.' if a.cmd == 'community' else 'deposited.'))
        return 1 if a.cmd == 'community' else 0   # a request someone asked for by hand must not look sent
    if not token and not a.dry_run:
        print('ZENODO_TOKEN is not set (SETUP.md section 17): nothing deposited.')
        return 1
    z = Zenodo(token, os.environ.get('ZENODO_URL') or 'https://zenodo.org')
    if a.cmd == 'community':
        if not (a.study and a.community):
            ap.error('--study and --community are required for community')
        return 0 if request_community(ROOT, z, a.study, a.community, a.comment, dry=a.dry_run) else 1
    if a.cmd == 'sync':
        sync(ROOT, z, dry=a.dry_run)
    else:
        deposit(ROOT, a.state, z, dry=a.dry_run)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
