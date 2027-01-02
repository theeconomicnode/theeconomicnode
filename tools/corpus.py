"""
corpus.py: the machine-readable research corpus, built by build.py from the published files only (standard library).

  /research/catalogue.json   one JSON-LD index (schema.org DataCatalog) of every published study and
                             methods note: question, short answer, finding type, measure, limitations, open questions,
                             datasets, code, protocol, DOIs, charts, and links between studies (related, supersedes)
  /feed.json                 JSON Feed 1.1 of new studies and methods notes, new datasets, new versions
                             (reassessments), corrections, and data-through updates, with the same metadata under
                             "_economicnode"
  /research/<slug>/embed/    for the key chart (and any chart listed in study.json "embed", at most two): an SVG with the
                             attribution, study link, period and licence drawn into the image, so the credit travels with
                             it; the original PNG where the chart is a PNG (its source line is already in the image,
                             PLAYBOOK.md section 9); and the HTML snippet (<name>-embed.txt) shown under "Embed this chart" on the page

Nothing here adds a claim: every field is copied from studies.json, study.json, the methods notes' metadata or the
corrections list. No tracking: reuse is measured from ordinary referrer counts (GoatCounter) and the monthly impact report.
"""
import base64, html, json, os, re



def stamped_file(p, url):
    """Which file the Bitcoin proof covers. A plan frozen with others is stamped through a list of fingerprints (its manifest),
    and then a check of the proof against protocol.md itself fails (credibility audit, Dec 30, 2026)."""
    f = p.get('manifest') or 'protocol/protocol.md'; name = f.rsplit('/', 1)[1]
    how = f'ots verify {name}.ots' + ('' if f == 'protocol/protocol.md' else f'; then sha256sum protocol.md, and find that fingerprint in {name}')
    return {'proof': f'{url}{f}.ots', 'proofCovers': url + f, 'proofCoversSha256': p.get('manifest_sha256') if p.get('manifest') else p.get('sha256'), 'howToCheck': how}


def _published(reg):
    return [s for s in reg['studies'] if s.get('published') and s.get('date')]


def _sj(root, slug):
    p = os.path.join(root, 'studies', slug, 'study.json')
    return json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}


def _files(root, slug, sub, ext):
    d = os.path.join(root, 'studies', slug, sub)
    return sorted(f for f in os.listdir(d) if f.endswith(ext)) if os.path.isdir(d) else []


def data_tables(root, slug):
    import reuse
    return reuse.data_tables(root, slug)


def last_changed(sj, first):
    """The date of a study's latest version: its newest changelog entry, never earlier than its publication."""
    return max([first, sj.get('updated') or ''] + [c.get('date') or '' for c in sj.get('changelog') or []])


def study_record(root, site, reg, s):
    b = site['base_url']
    url = f'{b}/research/{s["slug"]}/'
    sj = _sj(root, s['slug'])
    by_id = {str(x['id']): f'{b}/research/{x["slug"]}/' for x in _published(reg)}
    by_id.update({x['slug']: f'{b}/research/{x["slug"]}/' for x in _published(reg)})
    rec = {
        '@type': 'ScholarlyArticle', '@id': url + '#article', 'url': url, 'name': s['title'],
        'genre': 'Study',
        'version': str(sj.get('version') or s.get('version') or ''), 'datePublished': s['date'],
        'dateModified': last_changed(sj, s['date']), 'about': s.get('territory'),
        'identifier': [x for x in (sj.get('doi') or s.get('doi'), sj.get('concept_doi')) if x],
        'license': 'https://creativecommons.org/licenses/by/4.0/',
        'question': sj.get('question'), 'shortAnswer': sj.get('short_answer') or s.get('summary'),
        'feedSummary': sj.get('feed_summary'), 'findingSentence': sj.get('finding_sentence'), 'findingType': sj.get('finding_type') or s.get('finding_type'),
        'claimType': sj.get('claim_type'),
        'measure': {'unit': sj.get('unit'), 'population': sj.get('population'), 'period': sj.get('period')},
        'doesNotShow': sj.get('does_not_show') or (sj.get('limitations') or [None])[0],
        'limitations': sj.get('limitations') or [], 'strongestAlternative': sj.get('counterargument'),
        'openQuestions': ([{'id': q['id'], 'text': q['text'], 'url': f'{url}#q-{q["id"]}'} for q in sj['open_questions']]
                          if sj.get('open_questions') else sj.get('next_questions') or []),
        'measures': [f'{b}/methods/measures/#{m}' for m in sj.get('measures') or []] or None,
        'connections': [{'id': c.get('id'), 'study': c.get('study'), 'text': c.get('question'), 'url': f'{url}#c-{c.get("id")}', 'status': 'untested'}
                        for c in sj.get('connections') or []] or None,
        'addresses': sj.get('addresses'),
        'protocol': ({'url': url + 'protocol/protocol.md', 'sha256': (sj.get('protocol') or {}).get('sha256'),
                      'timestamped': (sj.get('protocol') or {}).get('timestamped_utc'), **stamped_file(sj['protocol'], url)}
                     if sj.get('protocol') else None),
        'dataset': [{'@type': 'Dataset', 'name': f, 'contentUrl': f'{url}data/{f}', 'encodingFormat': 'text/csv',
                     'license': 'https://creativecommons.org/publicdomain/zero/1.0/'} for f in data_tables(root, s['slug'])],
        'code': url + 'code/rebuild.py' if os.path.isfile(os.path.join(root, 'studies', s['slug'], 'code', 'rebuild.py')) else None,
        'reviews': [url + 'reviews/' + f for f in _files(root, s['slug'], 'reviews', '.md')],
        'charts': [{'url': f'{url}outputs/{c["file"]}', 'caption': c.get('caption'), 'alt': c.get('alt')}
                   for c in ([sj['key_chart']] if sj.get('key_chart') else []) + [c for c in shared_charts(sj)
                   if c.get('file') != (sj.get('key_chart') or {}).get('file')] if c.get('file')],
        'reusePackage': url + 'press.md',
        'facts': f'{b}/data/{s["slug"]}/facts.json',
        'dataApi': (f'{b}/data/{s["slug"]}/v' + (str(sj.get('version') or s.get('version') or '1').split('.')[0] or '1') + '/index.json'
                    if data_tables(root, s['slug']) else None),
        'related': [{'url': by_id[str(r['study'])], 'relation': r.get('relation'), 'note': r.get('note')} if isinstance(r, dict) else by_id[str(r)]
                    for r in sj.get('related') or [] if str(r['study'] if isinstance(r, dict) else r) in by_id],
        'themes': sj.get('themes'),
        'supersedes': sj.get('supersedes'), 'supersededBy': sj.get('superseded_by'),
        'findings': [{k: v for k, v in {'id': f['id'], 'text': f['text'], 'kind': f.get('kind'), 'status': f.get('status'),
                      'evidence': (f.get('basis') or {}).get('evidence'), 'evidenceStatus': evidence_status(sj, f), 'url': f'{url}#finding-{f["id"]}'}.items() if v}
                     for f in sj.get('findings') or []] or None,
        'citation': f'The Economic Node ({s["date"][:4]}). {s["title"]} (version {sj.get("version") or s.get("version")}). {url}'
                    + (f' https://doi.org/{sj.get("doi") or s.get("doi")}' if (sj.get('doi') or s.get('doi')) else ''),
    }
    return {k: v for k, v in rec.items() if v not in (None, '', [], {})}


EVIDENCE_STATUS_BY_BASIS = {'confirmatory': 'protocol-tested', 'exploratory': 'exploratory', 'interpretive': 'interpretation'}


def evidence_status(sj, f):
    """One derived evidence status per finding, for machines only (facts.json, the catalogue, the MCP server); no page
    shows it (founder, December 28, 2026: "internal field only"). Values, strongest claim last in each group:
    exploratory, interpretation, protocol-tested (the finding's basis.evidence), then, only when study.json records
    them in `outside_checks` [{finding (optional id), kind: reproduced | replicated | challenged, resolved (challenged only)}],
    independently-reproduced, independently-replicated or challenged. A superseded study reads corrected-or-withdrawn.
    No outside check exists yet, so the outside values are not emitted today."""
    if sj.get('superseded_by'):
        return 'corrected-or-withdrawn'
    checks = [c for c in sj.get('outside_checks') or [] if isinstance(c, dict) and c.get('finding') in (None, f.get('id'))]
    if any(c.get('kind') == 'challenged' and not c.get('resolved') for c in checks):
        return 'challenged'
    for kind, label in (('replicated', 'independently-replicated'), ('reproduced', 'independently-reproduced')):
        if any(c.get('kind') == kind for c in checks):
            return label
    return EVIDENCE_STATUS_BY_BASIS.get((f.get('basis') or {}).get('evidence'), 'not-recorded')


def catalogue(root, site, reg, notes):
    b = site['base_url']
    items = [study_record(root, site, reg, s) for s in _published(reg)]
    items += [{'@type': 'TechArticle', '@id': b + m['path'] + '#article', 'url': b + m['path'], 'name': m['title'],
               'genre': 'Methods note', 'description': m['description'], 'datePublished': m['date'],
               'dateModified': m.get('updated') or m['date'], 'note': ('A guide to reusing our research, not an empirical finding.' if m.get('series') == 'use'
                        else 'A methodological explanation, not an empirical finding.')}
              for m in notes]
    return {'@context': 'https://schema.org', '@type': 'DataCatalog', '@id': b + '/research/catalogue.json',
            'name': f'{site["name"]}: research catalog', 'description': site['tagline'] + '. Every published study, research '
            'note and methods note, with its question, answer, measure, limitations, data, code, protocol and links between studies.',
            'url': b + '/research/', 'publisher': {'@type': 'Organization', 'name': site['name'], 'url': b + '/'},
            'license': 'https://creativecommons.org/licenses/by/4.0/', 'inLanguage': 'en',
            'dateModified': max([i.get('dateModified', '') for i in items] or [site['launch_date']]),
            'numberOfItems': len(items), 'hasPart': items}


def json_feed(root, site, reg, notes):
    """JSON Feed 1.1 (jsonfeed.org): publications, datasets, new versions, corrections and data-through updates."""
    b = site['base_url']
    items = []
    for s in _published(reg):
        url = f'{b}/research/{s["slug"]}/'
        rec = study_record(root, site, reg, s)
        kind = 'new-version' if str(rec.get('version', '1')).split('.')[0] not in ('', '1') or rec.get('supersedes') else 'new-publication'
        items.append({'id': f'{url}#v{rec.get("version", "")}', 'url': url, 'title': f'{rec["genre"]}: {s["title"]}',
                      'summary': rec.get('feedSummary') or ' '.join(x for x in (rec.get('findingSentence') or rec.get('shortAnswer'),
                                                      "What it doesn't show: " + rec['doesNotShow'] if rec.get('doesNotShow') else None) if x),
                      'date_published': s['date'] + 'T00:00:00Z',
                      'date_modified': rec['dateModified'] + 'T00:00:00Z', 'tags': [rec['genre'], kind],
                      'content_text': '\n\n'.join(x for x in (rec.get('question'), rec.get('shortAnswer'),
                                                              'What this evidence cannot tell us: ' + '; '.join(rec.get('limitations', []))
                                                              if rec.get('limitations') else None) if x),
                      '_economicnode': {'type': kind, 'record': rec['@id'], 'catalogue': b + '/research/catalogue.json'}})
        if rec.get('dataset'):
            items.append({'id': f'{url}#data-v{rec.get("version", "")}', 'url': url + '#data', 'title': f'Dataset: {s["title"]}',
                          'summary': _sj(root, s['slug']).get('feed_data_summary') or f'Free data files (CC0 1.0, no sign-up) behind the study "{s["title"]}": ' + ', '.join(d['name'] for d in rec['dataset']),
                          'date_published': s['date'] + 'T00:00:00Z', 'tags': ['Dataset'],
                          'attachments': [{'url': d['contentUrl'], 'mime_type': 'text/csv'} for d in rec['dataset']],
                          '_economicnode': {'type': 'dataset', 'study': url}})
        st = os.path.join(root, 'studies', s['slug'], 'data', 'latest', 'status.json')
        if os.path.isfile(st):
            d = json.load(open(st, encoding='utf-8'))
            items.append({'id': f'{url}#data-through-{d.get("data_through")}', 'url': url + '#data-through',
                          'title': f'Data through {d.get("data_through")}: {s["title"]}',
                          'summary': f'Newer data run through the same code as the published study "{s["title"]}". The published result stays as it was unless a reviewed new version of the study says otherwise.', 'date_published': f'{d.get("data_through")}T00:00:00Z',
                          'tags': ['Reassessment'], '_economicnode': {'type': 'data-through', 'study': url}})
    for m in notes:
        items.append({'id': b + m['path'], 'url': b + m['path'], 'title': f'Methods note: {m["title"]}', 'summary': m.get('feed_summary') or m['description'],
                      'date_published': m['date'] + 'T00:00:00Z', 'tags': ['Methods note'],
                      '_economicnode': {'type': 'methods-note'}})
    for i, c in enumerate(reg.get('corrections', [])):
        if c.get('date'):
            items.append({'id': f'{b}/research/#correction-{i}', 'url': f'{b}/research/', 'title': 'Correction to a published study',
                          'content_text': c['text'], 'date_published': c['date'] + 'T00:00:00Z', 'tags': ['Correction'],
                          '_economicnode': {'type': 'correction'}})
    items.sort(key=lambda x: x['date_published'], reverse=True)
    return {'version': 'https://jsonfeed.org/version/1.1', 'title': site['name'], 'home_page_url': b + '/',
            'feed_url': b + '/feed.json', 'description': ((site['promise'] + ' ') if site.get('promise') else '') + site['tagline'] + '. New studies, datasets, new versions, corrections and methods notes.',
            'language': 'en', 'authors': [{'name': site['name'], 'url': b + '/'}], 'items': items}


def data_api(root, site, reg, dist):
    """The static data API (founder decision, December 10, 2026): no server, only versioned files on the site.
      /data/index.json                         every published study with data, and its endpoints
      /data/<slug>/v<major>/index.json         the study's record (catalogue fields) and its files
      /data/<slug>/v<major>/<name>.csv         the CC0 file as published
      /data/<slug>/v<major>/<name>.json        the same rows as JSON: {"columns": [...], "rows": [[...], ...]}
      /data/<slug>/v<major>/datapackage.json   column types and meanings, licence, version (tools/reuse.py), plus
                                               README.md with Python, R and DuckDB examples and <name>.parquet
    A new major version of a study gets a new path, so a link to /v1/ never silently starts returning different data;
    earlier versions stay available through the study's Zenodo version DOIs. Returns the top-level index."""
    import csv, shutil
    b = site['base_url']
    top = {'name': site['name'] + ' data API', 'description': 'Static, versioned JSON and CSV endpoints for the aggregate '
           'data behind each published study. CC0 1.0. No API key or sign-up: plain files.',
           'license': 'https://creativecommons.org/publicdomain/zero/1.0/', 'catalogue': b + '/research/catalogue.json',
           'changes': {'atom': b + '/data/feed.xml', 'json': b + '/data/feed.json'},
           'studies': []}
    for s in _published(reg):
        files = data_tables(root, s['slug'])
        import reuse  # datapackage.json, README.md with examples, Parquet copies; reads past '#' note lines (tools/reuse.py)
        if not files:      # packed tables or tables in a subfolder: no endpoints, but the same download as every study
            packed = reuse.download_files(root, s['slug'])
            if packed:
                url = reuse.download_url(site, s, _sj(root, s['slug']))
                rel = url[len(b) + 1:].rsplit('/', 1)[0]
                os.makedirs(os.path.join(dist, rel), exist_ok=True)
                reuse.download_zip(root, site, s, _sj(root, s['slug']), os.path.join(dist, rel), rel,
                                   study_record(root, site, reg, s).get('citation'), packed)
            continue
        files = reuse.plain_first(root, s['slug'], files)   # the first table is the default one: a file with no note lines
        sj = _sj(root, s['slug'])
        major = 'v' + (str(sj.get('version') or s.get('version') or '1').split('.')[0] or '1')
        rel = f'data/{s["slug"]}/{major}'
        out = os.path.join(dist, rel)
        os.makedirs(out, exist_ok=True)
        eps = []
        for f in files:
            src = os.path.join(root, 'studies', s['slug'], 'data', f)
            os.makedirs(os.path.dirname(os.path.join(out, f)), exist_ok=True)
            shutil.copy(src, os.path.join(out, f))
            rows = reuse.csv_rows(src)
            stem = os.path.splitext(f)[0]
            json.dump({'columns': rows[0] if rows else [], 'rows': rows[1:]}, open(os.path.join(out, stem + '.json'), 'w', encoding='utf-8'),
                      ensure_ascii=False, separators=(',', ':'))
            eps.append({'name': stem, 'csv': f'{b}/{rel}/{f}', 'json': f'{b}/{rel}/{stem}.json', 'rows': max(len(rows) - 1, 0)})
        rec = study_record(root, site, reg, s)
        parquet, ex = reuse.data_package(root, site, s, sj, rel, out, files, rec.get('citation'))
        download = reuse.download_zip(root, site, s, sj, out, rel, rec.get('citation'), files)
        for ep in eps:
            if ep['name'] in parquet:
                ep['parquet'] = parquet[ep['name']]
        doc = {'study': rec['url'], 'title': s['title'], 'version': rec.get('version'), 'apiVersion': major,
               'download': download, 'datapackage': f'{b}/{rel}/datapackage.json', 'readme': f'{b}/{rel}/README.md', 'examples': ex,
               'updatePolicy': reuse.UPDATE_POLICY,
               'question': rec.get('question'), 'finding': rec.get('findingSentence') or rec.get('shortAnswer'),
               'doesNotShow': rec.get('doesNotShow'), 'measure': rec.get('measure'), 'citation': rec.get('citation'),
               'license': 'https://creativecommons.org/publicdomain/zero/1.0/', 'files': eps}
        json.dump({k: v for k, v in doc.items() if v}, open(os.path.join(out, 'index.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
        top['studies'].append({'study': rec['url'], 'title': s['title'], 'index': f'{b}/{rel}/index.json', 'apiVersion': major,
                               'facts': f'{b}/data/{s["slug"]}/facts.json'})
    os.makedirs(os.path.join(dist, 'data'), exist_ok=True)
    json.dump(top, open(os.path.join(dist, 'data', 'index.json'), 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
    return top


def press(root, site, reg, entry, card=None):
    """The reuse package for one study, served at /research/<slug>/press.md: the finding, the key chart, what it means,
    the one-line "what this does not show", the study and its data, and how to credit it. Every sentence comes from
    study.json, so it says only what the published page says. For journalists, newsletter writers, educators and
    researchers; no claims of its own."""
    rec = study_record(root, site, reg, entry)
    url = rec['url']
    chart = (rec.get('charts') or [None])[0]
    L = [f'# {entry["title"]}: reuse package', '',
         f'{rec["genre"]} by {site["name"]}, version {rec.get("version", "")}, published {rec["datePublished"]}.', '']
    if rec.get('findingSentence') or rec.get('shortAnswer'):
        L += ['## The finding', '', rec.get('findingSentence') or rec['shortAnswer'], '']
    if chart:
        stem = os.path.splitext(os.path.basename(chart['url']))[0]
        L += ['## The chart', '', f'![{chart.get("alt") or ""}]({chart["url"]})', '']
        if chart.get('caption') and chart['caption'] != (rec.get('findingSentence') or rec.get('shortAnswer')):
            L += [chart['caption'], '']
        L += [f'Embeddable version with credit and source: {url}embed/{stem}.svg (snippet: {url}embed/{stem}-embed.txt)', '']
    if rec.get('question') and rec.get('shortAnswer'):
        L += ['## What it means', '', f'The question: {rec["question"]}', '']
        if rec['shortAnswer'] != rec.get('findingSentence'):
            L += [rec['shortAnswer'], '']
    if rec.get('doesNotShow'):
        L += ["## What it doesn't show", '', rec['doesNotShow'], '']
    m = rec.get('measure') or {}
    if any(m.values()):
        L += ['## What was measured', '', '; '.join(f'{k}: {v}' for k, v in m.items() if v) + '.', '']
    L += ['## The study and its data', '', f'- Full study, with methods and every limitation: {url}']
    L += [f'- Data (CC0 1.0): {d["contentUrl"]}' for d in rec.get('dataset', [])]
    if rec.get('code'):
        L.append(f'- Code: {rec["code"]}')
    if rec.get('protocol'):
        L.append(f'- Protocol, timestamped before the test: {rec["protocol"]["url"]}')
    import reuse
    fc = card
    if fc:
        L += ['', '## Embed the finding', '', f'A static card of the key number, with its caveat and credit (version {rec.get("version")}; it never changes):',
              '', f'- Image: {fc[0]}', f'- HTML snippet: {fc[1]}']
    md, htm = reuse.badge_markdown(site, entry, rec.get('version'))
    L += ['', '## Badge for a repository that uses this data', '', 'Markdown:', '', f'    {md}', '', 'HTML:', '', f'    {htm}']
    if rec.get('dataApi'):
        L += ['', f'Facts file (the finding, population, period, measure and caveat, word for word): {site["base_url"]}/data/{entry["slug"]}/facts.json']
    L += ['', '## Reuse and credit', '',
          'Text and charts: CC BY 4.0. Data: CC0 1.0. Code: MIT. Quote, republish, teach or adapt freely with credit.',
          '', f'Suggested credit: {rec["citation"]}', '',
          'Please keep the "what this does not show" line with the finding, and link the full study.', '']
    return '\n'.join(L)


EMBED_CSS = ('<style>.use-bar{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:baseline;font-size:14px;margin:12px 0 22px;'
             'padding:10px 14px;border:1px solid var(--line);border-radius:10px}.use-bar .label{font-weight:600;margin-right:4px}'
             '.use-end{margin:28px 0 8px}.use-bar details{display:inline;scroll-margin-top:120px}.use-bar details[open]{display:block;flex-basis:100%;order:9}.use-bar summary,.embed-here summary{cursor:pointer;color:var(--acc)}'
             '.embed-here{margin:8px 0 0;font-size:14px}.embed-acts{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0 4px}'
             'a.cbtn{display:inline-flex;align-items:center;text-decoration:none}.embeds details{margin:10px 0}</style>')
COPY_SCRIPT = ('<script>document.querySelectorAll("[data-copytext]").forEach(b=>b.addEventListener("click",async()=>{const o=b.textContent;'
               'try{await navigator.clipboard.writeText(b.dataset.copytext);b.textContent="Copied"}catch(e){b.textContent="Copy not allowed here"}'
               'setTimeout(()=>b.textContent=o,1600)}));const op=()=>{const t=location.hash&&document.getElementById(location.hash.slice(1));'
               'if(t&&t.tagName==="DETAILS"){t.open=true;}};addEventListener("hashchange",op);op();</script>')


def shared_charts(sj):
    """The study's charts that leave the page (embeds, chart pages and gallery, cards, posts, video, corpus): every chart
    in study.json "charts" except those marked "page_only": true, which show how a finding was checked and stay beside
    the paragraph that explains them (founder, December 19, 2026; distribution/WRITING-STANDARD.md section 3b)."""
    return [c for c in sj.get('charts') or [] if not c.get('page_only')]


def embed_charts(sj):
    """The study's reusable charts: every shared chart in study.json "charts" (and key_chart) whose file is an image in
    outputs/. Each one gets its own embed files and an "Embed this chart" link under its figure (study.json chart
    "figure": the id of its <figure> on the page). Page-only charts get neither."""
    out, seen = [], set()
    key = sj.get('key_chart') or {}
    charts = shared_charts(sj)
    if key.get('file') and key['file'] not in {c.get('file') for c in charts}:
        charts.insert(0, key)
    for c in charts:
        f = c.get('file') or ''
        if f in seen or not f.lower().endswith(('.png', '.svg', '.jpg', '.jpeg')):
            continue
        seen.add(f)
        out.append(dict(c, figure=c.get('figure') or (key.get('figure') if f == key.get('file') else None)))
    return out


def chart_stem(file):
    return re.sub(r'[^a-z0-9-]+', '-', os.path.splitext(file)[0].lower()).strip('-')


def embeds(root, site, entry, dest):
    """Writes the embed files for each reusable chart into dest/embed/ and returns ('', inline): inline maps each chart's
    figure id to the "Embed this chart" control placed directly under that chart (id embed-<stem>: embed code, image URL,
    SVG/PNG, data, HTML snippet, credit). There is no central section (founder decision, December 10, 2026). Outside
    narration and translation."""
    sj = _sj(root, entry['slug'])
    url = f'{site["base_url"]}/research/{entry["slug"]}/'
    blocks, inline = [], {}
    e = html.escape
    for c in embed_charts(sj):
        src = os.path.join(root, 'studies', entry['slug'], 'outputs', c['file'])
        if not os.path.isfile(src):
            continue
        os.makedirs(os.path.join(dest, 'embed'), exist_ok=True)
        stem = chart_stem(c['file'])
        w, h = _size(src)
        mime = {'.png': 'image/png', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg'}[os.path.splitext(src)[1].lower()]
        data = base64.b64encode(open(src, 'rb').read()).decode()
        # Credit band: three lines whose font size is chosen so each fits the width without textLength, which some
        # converters (rsvg-convert, older viewers) ignore, cutting the credit off at the right edge.
        credit = f'Source: The Economic Node, "{entry["title"]}" ({sj.get("period") or entry.get("date")}). CC BY 4.0'
        line1 = f'Source: The Economic Node, "{entry["title"]}"'
        line2 = f'({sj.get("period") or entry.get("date")}). CC BY 4.0'
        link = url.replace('https://', '') + ' · data, methods and limitations'
        if len(link) * 0.56 * 18 > w - 48: link = url.replace('https://', '')
        # The essential qualification travels with the chart (coordinator check, Dec 15, 2026): the study's
        # "does not show" line, wrapped under the credit, so an embed never shows the chart without it.
        caveat = sj.get('does_not_show') or (sj.get('limitations') or [''])[0]
        cfs = 14 if w >= 600 else 12
        cav = _wrap_px("What it doesn't show: " + caveat, cfs, w - 48) if caveat else []
        band = 128 + (len(cav) * (cfs + 6) + 10 if cav else 0)
        fs = lambda text, top: max(9, min(top, int((w - 48) / (len(text) * 0.56))))
        cy = h + 92
        cav_svg = ''.join(f'<text x="24" y="{cy + i * (cfs + 6)}" font-family="Inter,Arial,sans-serif" font-size="{cfs}" fill="#4a4a4a">{e(l)}</text>'
                          for i, l in enumerate(cav))
        ly = h + 104 + (len(cav) * (cfs + 6) + 10 if cav else 0)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h + band}" '
               f'viewBox="0 0 {w} {h + band}" role="img" aria-label="{e(c.get("alt", ""))}"><title>{e(c.get("caption", ""))}</title>'
               f'<desc>{e(c.get("alt", ""))} {e(credit)}. {url}</desc><rect width="100%" height="100%" fill="#fff"/>'
               f'<image width="{w}" height="{h}" href="data:{mime};base64,{data}"/>'
               f'<rect y="{h}" width="{w}" height="{band}" fill="#f6f5f2"/><rect y="{h}" width="{w}" height="3" fill="#f7931a"/>'
               f'<text x="24" y="{h + 38}" font-family="Inter,Arial,sans-serif" font-size="{fs(line1, 20)}" font-weight="600" fill="#191919">{e(line1)}</text>'
               f'<text x="24" y="{h + 68}" font-family="Inter,Arial,sans-serif" font-size="{fs(line2, 17)}" fill="#191919">{e(line2)}</text>'
               + cav_svg +
               f'<text x="24" y="{ly}" font-family="Inter,Arial,sans-serif" font-size="{fs(link, 18)}" fill="#1f5fae">{e(link)}</text></svg>\n')
        open(os.path.join(dest, 'embed', f'{stem}.svg'), 'w', encoding='utf-8').write(svg)
        img = f'{url}embed/{stem}.svg'
        png = f'{url}outputs/{c["file"]}' if mime == 'image/png' else ''
        csv = os.path.splitext(c['file'])[0] + '.csv'
        dlink = f'{url}outputs/{csv}' if os.path.isfile(os.path.join(root, 'studies', entry['slug'], 'outputs', csv)) else f'{url}#materials'
        snippet = (f'<figure style="margin:0;max-width:{w}px"><a href="{url}"><img src="{img}" '
                   f'alt="{e(c.get("alt", ""))}" width="{w}" height="{h + band}" style="max-width:100%;height:auto" loading="lazy"></a>'
                   f'<figcaption>{e(c.get("caption", ""))} Source: <a href="{url}">The Economic Node, &quot;{e(entry["title"])}&quot;</a>'
                   f' ({e(sj.get("period") or "")}), <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.'
                   + (f" What it doesn't show: {e(caveat)}" if caveat else '') + '</figcaption></figure>')
        open(os.path.join(dest, 'embed', f'{stem}-embed.txt'), 'w', encoding='utf-8').write(snippet + '\n')
        blocks.append(stem)
        if c.get('figure'):
            inline[c['figure']] = (
                f'<!--tr--><details class="embed-here" id="embed-{stem}" data-audio="skip"><summary>Embed this chart <span class="muted reuse-note">· Free to reuse with credit</span></summary><p class="embed-acts">'
                f'<button type="button" class="cbtn" data-copytext="{e(snippet)}">Copy HTML embed code</button> '
                f'<button type="button" class="cbtn" data-copytext="{e(img)}">Copy image URL</button> '
                f'<a class="cbtn" href="{img}" download="{stem}.svg">Download SVG</a> '
                + (f'<a class="cbtn" href="{png}" download>Download PNG</a> ' if png else '')
                + f'<a class="cbtn" href="{dlink}">Data</a> <a class="cbtn" href="{url}embed/{stem}-embed.txt">HTML snippet file</a> '
                f'<a class="cbtn" href="/charts/{entry["slug"]}-{stem}/">Chart page</a></p>'
                f'<p class="muted">Free to reuse under <a href="/licence/">CC BY 4.0</a>. The credit and a link to this study are drawn into the image. '
                f'The <a href="{url}press.md">reuse package</a> has the finding, what it does not show, data and credit.</p></details><!--/tr-->\n')
    # No central section at the end of the page (founder decision, December 10, 2026): each chart's own control has it all.
    return '', inline


def _wrap_px(text, size, width):
    """Wrap text into lines that fit width pixels at font size (Inter, about 0.56 em per character)."""
    per = max(20, int(width / (size * 0.52)))
    words, lines, cur = str(text).split(), [], ''
    for wd in words:
        if cur and len(cur) + 1 + len(wd) > per:
            lines.append(cur); cur = wd
        else:
            cur = f'{cur} {wd}'.strip()
    return lines + ([cur] if cur else [])


def _fit(text, char_px, w):
    """Squeezes a credit line that would run past the image's width."""
    return f' textLength="{w - 48}" lengthAdjust="spacingAndGlyphs"' if len(text) * char_px > w - 48 else ''


def _size(path):
    """(width, height) of a PNG, JPEG or SVG; a 1200x675 default if unknown."""
    head = open(path, 'rb').read(65536)
    if head[:8] == b'\x89PNG\r\n\x1a\n':
        import struct
        return struct.unpack('>II', head[16:24])
    if path.lower().endswith('.svg'):
        t = head.decode('utf-8', 'ignore')
        m = re.search(r'viewBox="[\d.\-]+ [\d.\-]+ ([\d.]+) ([\d.]+)"', t)
        if m:
            return int(float(m.group(1))), int(float(m.group(2)))
        m = re.search(r'width="([\d.]+)(?:px|pt)?"[^>]*height="([\d.]+)', t)
        if m:
            return int(float(m.group(1))), int(float(m.group(2)))
    if head[:2] == b'\xff\xd8':
        import sys
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'distribute'))
        import postqueue
        _, w, h = postqueue.image_info(path)
        return w, h
    return 1200, 675
