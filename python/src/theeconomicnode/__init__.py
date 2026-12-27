"""
theeconomicnode: load the open data behind The Economic Node's studies.

The Economic Node (https://theeconomicnode.com) is an independent research project into Bitcoin as an economic system.
Every published study comes with its aggregate data (CC0 1.0), served as plain files from the site's data API
(https://theeconomicnode.com/data/index.json). This package reads those files: no key, no sign-up, standard library only
(pandas is used when it is installed).

    import theeconomicnode as ten
    ten.studies()                          # every published study with data: slug, title, study page
    df = ten.load("does-anyone-price-in-bitcoin")   # the study's main table (a pandas DataFrame if pandas is installed)
    ten.files("does-anyone-price-in-bitcoin")       # the tables a study publishes
    ten.cite("does-anyone-price-in-bitcoin")        # how to cite the study and its data

The study page is the authoritative version of every finding: read its methods and limitations before reusing a number.
"""
import csv, io, json, urllib.request

__version__ = '0.1.0'
__all__ = ['studies', 'study', 'files', 'load', 'datapackage', 'facts', 'cite', 'page']

BASE_URL = 'https://theeconomicnode.com'
USER_AGENT = f'theeconomicnode-python/{__version__} (+https://theeconomicnode.com/data/)'
_cache = {}


def _get(url):
    """The bytes at url (cached for the session). Replaced in tests."""
    if url not in _cache:
        req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
        with urllib.request.urlopen(req, timeout=60) as r:
            _cache[url] = r.read()
    return _cache[url]


def _json(url):
    return json.loads(_get(url).decode('utf-8'))


def studies():
    """Every published study with data: a list of dicts with slug, title, page (the study page), index and apiVersion."""
    out = []
    for s in _json(f'{BASE_URL}/data/index.json')['studies']:
        slug = s['study'].rstrip('/').rsplit('/', 1)[-1]
        out.append({'slug': slug, 'title': s['title'], 'page': s['study'], 'index': s['index'],
                    'apiVersion': s.get('apiVersion'), 'facts': s.get('facts')})
    return out


def _entry(slug):
    slug = str(slug).strip().rstrip('/').rsplit('/', 1)[-1]  # a slug, or a study page URL
    for s in studies():
        if s['slug'] == slug:
            return s
    names = ', '.join(s['slug'] for s in studies())
    raise KeyError(f'no published study with data called {slug!r}; published: {names}')


def page(slug):
    """The study page: the authoritative version, with methods and limitations."""
    return _entry(slug)['page']


def study(slug):
    """The study's data index: question, finding, what it does not show, citation, licence and its files."""
    return _json(_entry(slug)['index'])


def files(slug):
    """Names of the tables a study publishes (pass one to load)."""
    return [f['name'] for f in study(slug)['files']]


def datapackage(slug):
    """The Frictionless Data package: every column with its type and meaning."""
    return _json(study(slug)['datapackage'])


def facts(slug):
    """The study's facts file: its finding, numbers and their limits, for quoting accurately."""
    url = _entry(slug).get('facts')
    if not url:
        raise KeyError(f'{slug!r} has no facts file')
    return _json(url)


def cite(slug):
    """The recommended citation of the study and its data (with its DOI when it has one)."""
    return study(slug)['citation']


def load(slug, name=None, as_frame=None):
    """One of a study's tables. name defaults to the study's first table (see files). Returns a pandas DataFrame when
    pandas is installed (as_frame=None or True), otherwise a list of dicts with the values as strings."""
    idx = study(slug)
    tables = idx['files']
    if name is None:
        f = tables[0]
    else:
        f = next((t for t in tables if t['name'] == name), None)
        if f is None:
            raise KeyError(f'{idx["title"]!r} has no table {name!r}; tables: {", ".join(t["name"] for t in tables)}')
    if as_frame is not False:
        try:
            import pandas as pd
        except ImportError:
            if as_frame:
                raise
        else:
            return pd.read_csv(io.StringIO(_table_text(f['csv'])))
    return list(csv.DictReader(io.StringIO(_table_text(f['csv']))))


def _table_text(url):
    """A table's CSV text without the '#' note lines some files carry above their header row."""
    lines = _get(url).decode('utf-8').splitlines(keepends=True)
    while lines and lines[0].startswith('#'):
        lines.pop(0)
    return ''.join(lines)
