# Study package layout

Every study is published as one folder, `studies/<slug>/`. The release check (`tools/release_check.py`) refuses to pass a study whose folder doesn't match this layout.

```
studies/<slug>/
  index.html               the study page (research-page template). build.py adds citation_* tags, JSON-LD
                           ScholarlyArticle + Dataset, and any missing canonical/Open Graph/Twitter tags from study.json
  study.json               the findings index entry (fields below)
  data/                    aggregate CSVs only: no addresses, txids or keys
    README.md              one entry per CSV: columns, units, period, source
  code/
    rebuild.py             rebuilds every published table and chart from data/ into a folder given as its argument
  outputs/                 the published tables and charts, exactly as rebuild.py writes them
  protocol/
    protocol.md            the frozen confirmation protocol
    protocol.md.ots        its OpenTimestamps proof
  reviews/
    <reviewer>-<date>.md   each review, unedited
    responses.md           our answer to every finding: fixed / rejected (reason) / limitation
  LICENSE.md               CC BY 4.0 text and charts, MIT code, CC0 data (template in LICENSING.md)
```

## study.json (findings index, #79)

| Field | Meaning |
|---|---|
| id, slug, title | study number, URL name, title |
| version, date | e.g. "1.0", ISO date of this version |
| question, short_answer | the research question and the one-sentence answer |
| finding_type | confirmed · confirmed-narrower · null · inconclusive |
| outcome | the protocol's outcome class, verbatim |
| unit, population, period | what is counted, which outputs, which dates (mark partial years) |
| claim_type | descriptive · predictive · causal |
| territory | one of the five territories |
| provenance | core_version, block_range [start, end], scan_script and its sha256, price_file sha256, extraction_date |
| protocol | file, sha256, timestamped_utc |
| reviews | list of {reviewer, model, date, brief_sha256, cost_usd, file} |
| doi, concept_doi | Zenodo identifiers once minted |
| supersedes, superseded_by | study versions this replaces or that replace it |
| related | ids this builds on or leads to |
| limitations | short list, mirrored on the page |
| disclosures | optional: material conflicts of interest relevant to this study (independence policy: disclosed by materiality, alongside the study they could affect), mirrored on the page |
| updated | optional ISO date of the latest revision of this version (dateModified, sitemap lastmod) |
| charts | optional, for distribution: list of {file (in outputs/), caption (a sentence from the page), alt (alt text, 40 to 1,000 characters)}; `tools/distribute/package.py` turns the first three into chart cards and the video |
