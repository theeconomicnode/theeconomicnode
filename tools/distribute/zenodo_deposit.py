#!/usr/bin/env python3
"""
zenodo_deposit.py: deposits each published study on Zenodo and writes its DOI back. Standard library only.

  python3 tools/distribute/zenodo_deposit.py deposit --state <dir> [--dry-run]   deposit what has no DOI yet
  python3 tools/distribute/zenodo_deposit.py apply --state <dir>                 write recorded DOIs into the study files
  python3 tools/distribute/zenodo_deposit.py sync [--dry-run]                     bring published records' titles in step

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
import argparse, io, json, os, sys, urllib.error, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
KINDS = ('study',)
UA = 'TheEconomicNode-zenodo/1.0 (+https://theeconomicnode.com)'


def todo(root=ROOT, state=None):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    out = []
    for s in reg['studies']:
        if not s.get('published') or (s.get('kind') or 'study') not in KINDS:
            continue
        p = os.path.join(root, 'studies', s['slug'], 'study.json')
        if not os.path.isfile(p):
            continue
        sj = json.load(open(p, encoding='utf-8'))
        if sj.get('doi'):
            continue
        rec = load(state, s['slug'], sj.get('version') or s.get('version') or '1.0') if state else {}
        if rec.get('doi'):
            continue
        out.append((s, sj, rec))
    return out


def rec_path(state, slug, version):
    return os.path.join(state, 'zenodo', f'{slug}-v{version}.json')


def load(state, slug, version):
    p = rec_path(state, slug, version)
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}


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


def metadata(root, slug):
    meta = json.load(open(os.path.join(root, 'studies', slug, 'zenodo.json'), encoding='utf-8'))
    meta.pop('doi', None)  # Zenodo assigns it
    return meta


class Zenodo:
    def __init__(self, token, base='https://zenodo.org', opener=None):
        self.token, self.base = token, base.rstrip('/')
        self.opener = opener or urllib.request.urlopen

    def call(self, method, url, body=None, raw=None):
        url = url if url.startswith('http') else self.base + url
        data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
        h = {'Authorization': f'Bearer {self.token}', 'User-Agent': UA, 'Accept': 'application/json'}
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
    for s, sj, rec in todo(root, state):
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


def sync(root, z, dry=False, log=print):
    """Brings the title of each study's published Zenodo record in step with its zenodo.json when the page was
    retitled after its DOI was minted (same version). A different version is a new deposit, never an edit, so a
    record whose version differs is left alone. Returns the slugs edited."""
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
        if str(have.get('version') or '') != str(want.get('version') or '') or have.get('title') == want.get('title'):
            continue
        if dry:
            log(f'{s["slug"]}: would retitle {doi} "{have.get("title")}" -> "{want.get("title")}"')
            continue
        z.call('POST', f'/api/deposit/depositions/{dep["id"]}/actions/edit')
        meta = dict(have)
        meta['title'] = want['title']
        z.call('PUT', f'/api/deposit/depositions/{dep["id"]}', body={'metadata': meta})
        z.call('POST', f'/api/deposit/depositions/{dep["id"]}/actions/publish')
        log(f'{s["slug"]}: retitled {doi} to "{want["title"]}"')
        done.append(s['slug'])
    return done


def apply(root, state, log=print):
    """Writes every recorded DOI that the study files lack. Returns the slugs changed."""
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
        sj['doi'] = rec['doi']
        if rec.get('concept_doi'):
            sj['concept_doi'] = rec['concept_doi']
        json.dump(sj, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        open(p, 'a', encoding='utf-8').write('\n')
        s['doi'] = rec['doi']
        d = os.path.join(root, 'studies', s['slug'])
        for name, text in zenodo_meta.outputs(d).items():
            open(os.path.join(d, name), 'w', encoding='utf-8').write(text)
        changed.append(s['slug'])
        log(f'{s["slug"]}: DOI {rec["doi"]} written')
    if changed:
        json.dump(reg, open(reg_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        open(reg_p, 'a', encoding='utf-8').write('\n')
    return changed


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=('deposit', 'apply', 'sync'))
    ap.add_argument('--state')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    if a.cmd in ('deposit', 'apply') and not a.state:
        ap.error('--state is required for deposit and apply')
    if a.cmd == 'apply':
        apply(ROOT, a.state)
        return 0
    token = os.environ.get('ZENODO_TOKEN', '')
    if os.environ.get('ZENODO_ENABLED') != 'true' and not a.dry_run:
        print('ZENODO_ENABLED is not "true": nothing deposited.')
        return 0
    if not token and not a.dry_run:
        print('ZENODO_TOKEN is not set (SETUP.md section 17): nothing deposited.')
        return 1
    z = Zenodo(token, os.environ.get('ZENODO_URL') or 'https://zenodo.org')
    if a.cmd == 'sync':
        sync(ROOT, z, dry=a.dry_run)
    else:
        deposit(ROOT, a.state, z, dry=a.dry_run)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
