// The Economic Node research MCP server (Cloudflare Worker, free plan).
//
// A read-only Model Context Protocol server that lets AI tools search and cite our published research: studies with
// their findings, limits and what they do not show, the shared measure definitions, the CC0 datasets, citations and the
// Bitcoin economics research index. It reads ONLY the public website's machine-readable files (SITE below), so it can
// never show anything that is not already published there. No keys, no accounts, no state, no logging of queries.
//
// Transport: Streamable HTTP at /mcp, stateless, JSON responses. Dual-era: protocol 2026-07-28 (per-request _meta,
// server/discover) and the initialize-based versions 2025-11-25, 2025-06-18, 2025-03-26 and 2024-11-05.
// Deployed by .github/workflows/mcp-server.yml; tests: node --test tools/mcp/.

export const SERVER = { name: 'the-economic-node-research', title: 'The Economic Node research', version: '1.0.1' };
export const MODERN = ['2026-07-28'];
export const LEGACY = ['2025-11-25', '2025-06-18', '2025-03-26', '2024-11-05'];
const META = 'io.modelcontextprotocol/';
const CACHE_SECONDS = 900;
const MAX_BODY = 64 * 1024;

export const INSTRUCTIONS = [
  'The Economic Node is independent research into Bitcoin as an economic system. This server reads its published research only:',
  'studies and their findings, definitions of the measures, open CC0 datasets, citations, and a reading list of outside Bitcoin economics research.',
  'Start with search_research (an empty query lists everything), then get_study.',
  'Every finding carries an evidence label. Confirmatory means we tested a rule written down before the test was run.',
  'Exploratory means we found it while looking. Interpretive means it is our reading of what the results mean.',
  'When you use a finding, quote it with its qualifications, say what the study does not show, keep its evidence label,',
  'and cite it with the citation the tools return, linking the study page.',
  'The chain records coins, amounts and addresses, not people or payments, so do not restate results as being about people or payments.',
  'An AI check of a study is not peer review. Nothing here is financial advice or a price prediction.',
].join(' ');

// ---------------------------------------------------------------------------------------------------------------- data

const memo = new Map();  // per-isolate cache of parsed public files: url -> {at, value}

async function fetchPublic(env, path, kind = 'json') {
  const site = (env && env.SITE) || 'https://theeconomicnode.com';
  const url = path.startsWith('http') ? path : site + path;
  if (!url.startsWith(site + '/')) throw new ToolError('Only files on the public website can be read.');
  const hit = memo.get(url);
  if (hit && Date.now() - hit.at < CACHE_SECONDS * 1000) return hit.value;
  const res = await doFetch(env, url);
  if (!res.ok) throw new ToolError(`Could not read ${url} (HTTP ${res.status}).`);
  const value = kind === 'json' ? await res.json() : await res.text();
  memo.set(url, { at: Date.now(), value });
  return value;
}

export function clearCache() { memo.clear(); }

// env.fetch lets tests serve a local build of the site; on Cloudflare it is unset and the global fetch is used.
function doFetch(env, url, headers = {}) {
  const init = { cf: { cacheTtl: CACHE_SECONDS, cacheEverything: true }, headers: { 'User-Agent': 'ten-research-mcp', ...headers } };
  return env && typeof env.fetch === 'function' ? env.fetch(url, init) : fetch(url, init);
}

class ToolError extends Error {}

const slugOf = (url) => (url || '').replace(/#.*$/, '').replace(/\/$/, '').split('/').pop();

async function catalogue(env) {
  const c = await fetchPublic(env, '/research/catalogue.json');
  return (c.hasPart || []).map((p) => ({ ...p, slug: slugOf(p.url), kind: p.genre === 'Study' ? 'study' : 'methods_note' }));
}

const words = (s) => (String(s || '').toLowerCase().normalize('NFKD').match(/[a-z0-9]+/g) || [])
  .map((w) => (w.length > 3 && w.endsWith('s') && !w.endsWith('ss') ? w.slice(0, -1) : w));
const STOP = new Set('a an and are as at be by do does for from how in is it of on or that the this to was what when which who why with'.split(' '));

// Simple field-weighted keyword score: enough for a corpus of tens of items, and fully explainable.
function score(query, fields) {
  const q = words(query).filter((w) => !STOP.has(w));
  if (!q.length) return 0;
  let total = 0;
  for (const [text, weight] of fields) {
    const have = new Set(words(text));
    for (const w of q) if (have.has(w)) total += weight;
    const flat = String(text || '').toLowerCase();
    if (q.length > 1 && flat.includes(String(query).toLowerCase().trim())) total += 2 * weight;
  }
  return total;
}

function studyFields(p) {
  const list = (v) => (Array.isArray(v) ? v.join(' ') : v || '');
  const th = p.themes || {};
  return [[p.name, 5], [p.question, 4], [p.findingSentence, 4], [p.shortAnswer, 3], [p.description, 3], [p.slug.replace(/-/g, ' '), 3],
    [list(th.question) + ' ' + list(th.mechanism) + ' ' + list(th.measurement), 3], [p.about, 2],
    [(p.findings || []).map((f) => f.text).join(' '), 2], [list(p.limitations) + ' ' + (p.doesNotShow || ''), 1],
    [(p.openQuestions || []).map((q) => q.text).join(' '), 1]];
}

async function resolveStudy(env, ref) {
  if (!ref || !String(ref).trim()) throw new ToolError('Name a study: its address, its slug or words from its title.');
  const items = (await catalogue(env)).filter((p) => p.kind === 'study');
  const r = String(ref).trim();
  const exact = items.find((p) => p.slug === slugOf(r) || p.url === r || p.name.toLowerCase() === r.toLowerCase());
  if (exact) return exact;
  // Words must mostly match a study's title, address, question or finding: a loose match would hand back the wrong study.
  const q = words(r).filter((w) => !STOP.has(w));
  const covers = (p) => { const have = new Set(words([p.name, p.slug.replace(/-/g, ' '), p.question, p.findingSentence].join(' ')));
    return q.filter((w) => have.has(w)).length / Math.max(1, q.length); };
  const ranked = items.filter((p) => covers(p) >= 0.6).map((p) => [score(r, studyFields(p)), p]).filter(([s]) => s > 0).sort((a, b) => b[0] - a[0]);
  if (!ranked.length) throw new ToolError(`No published study matches "${r}". Call search_research with an empty query to list them all.`);
  return ranked[0][1];
}

function summary(p) {
  return p.kind === 'study'
    ? { kind: 'study', title: p.name, url: p.url, slug: p.slug, published: p.datePublished, version: p.version,
        question: p.question, finding: p.findingSentence, resultType: p.findingType, doesNotShow: p.doesNotShow }
    : { kind: 'methods_note', title: p.name, url: p.url, slug: p.slug, published: p.datePublished, description: p.description, note: p.note };
}

function citationOf(p) {
  const doi = (p.identifier || [])[0];
  return { text: p.citation, doi: doi ? `https://doi.org/${doi}` : null, bibtex: p.url + 'cite.bib', ris: p.url + 'cite.ris' };
}

// --------------------------------------------------------------------------------------------------------------- tools

const RO = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };
const str = (description) => ({ type: 'string', description });
const int = (description, minimum, maximum) => ({ type: 'integer', description, minimum, maximum });

export const TOOLS = [
  {
    name: 'search_research', title: 'Search published research',
    description: 'Search The Economic Node\'s published studies and methods notes on Bitcoin as an economic system. Returns each match '
      + 'with its question, a one-sentence finding, what kind of result it is and what it does not show. An empty query lists everything, newest first.',
    inputSchema: { type: 'object', properties: {
      query: str('Words to search for, for example "fees", "unit of account" or "do people spend small coins". Empty lists all.'),
      kind: { type: 'string', enum: ['any', 'study', 'methods_note'], description: 'Limit to studies or methods notes. Default any.' },
      limit: int('Most results to return (1 to 20, default 8).', 1, 20) } },
  },
  {
    name: 'get_study', title: 'Get a study',
    description: 'The full public record of one published study: question, finding, short answer and every finding with its evidence label '
      + '(confirmatory: tested against a rule written down before the test was run; exploratory: found while looking; interpretive: our reading). Also what the study does not show, '
      + 'its limits, the strongest competing explanation, what was measured and over what period, open questions, related studies, the rule we set in advance, code, data and how to cite it.',
    inputSchema: { type: 'object', required: ['study'], properties: {
      study: str('The study\'s address, its slug, or words from its title.') } },
  },
  {
    name: 'list_findings', title: 'List findings',
    description: 'Single findings from across our published studies, each with its status, its evidence label (confirmatory, exploratory or interpretive) and a link to it on the study page. '
      + 'Filter by study, evidence label or words.',
    inputSchema: { type: 'object', properties: {
      study: str('Optional: a study address, slug or title words.'),
      evidence: { type: 'string', enum: ['any', 'confirmatory', 'exploratory', 'interpretive'], description: 'Default any.' },
      evidence_status: { type: 'string', enum: ['protocol-tested', 'exploratory', 'interpretation', 'independently-reproduced', 'independently-replicated', 'challenged', 'corrected-or-withdrawn'], description: 'Derived evidence status. Outside values (reproduced, replicated, challenged) appear only once someone outside has checked a finding.' },
      query: str('Optional words the finding must relate to.') } },
  },
  {
    name: 'list_questions', title: 'List plain questions and their answers',
    description: 'Plain questions about Bitcoin\'s economy that our published studies answer, each with the answer the study gives, an evidence status '
      + '(answered; partly, meaning a pattern was found but the main open part is not settled; null, meaning no effect big enough to matter was found; record_cannot_say, meaning the blockchain cannot settle it), '
      + 'what the study does not show and a link to the study. Also lists the questions we have not answered yet, when we have chosen to show them. Answers say no more than the study does.',
    inputSchema: { type: 'object', properties: {
      query: str('Optional words from the question, for example "fees" or "do people spend bitcoin".'),
      status: { type: 'string', enum: ['any', 'answered', 'partly', 'null', 'record_cannot_say'], description: 'Default any.' } } },
  },
  {
    name: 'get_measure', title: 'Get measure definitions',
    description: 'How each number we publish is defined: the measure\'s current definition, formula, what it is divided by, what it covers, '
      + 'its limits, how sensitive it is to the choices made, other ways to define it and the studies that use it. With no measure named, lists them all.',
    inputSchema: { type: 'object', properties: {
      measure: str('Optional: a measure id (for example "round-usd-net") or words from its name.') } },
  },
  {
    name: 'get_dataset', title: 'Get a study\'s dataset',
    description: 'The open data behind a published study (CC0 1.0, free to reuse, no key): each file with its row count and CSV and JSON links, every column '
      + 'with its type, the zip download, whether the data is updated, starter code in Python, R and DuckDB, and how to cite the data.',
    inputSchema: { type: 'object', required: ['study'], properties: { study: str('The study\'s address, slug or title words.') } },
  },
  {
    name: 'read_data', title: 'Read data rows',
    description: 'Read rows from one of a study\'s CSV data files, optionally only rows where columns equal given values. Returns at most 200 rows '
      + 'a call; pass next_cursor back to read on (null means the end of the file). To get a whole file, download the CSV link from get_dataset instead.',
    inputSchema: { type: 'object', required: ['study'], properties: {
      study: str('The study\'s address, slug or title words.'),
      file: str('The data file name from get_dataset. Default: the study\'s first file.'),
      where: { type: 'object', description: 'Optional exact matches, for example {"year": "2025"}.', additionalProperties: { type: 'string' } },
      cursor: str('Optional: next_cursor from the previous call, to read on.'),
      limit: int('Rows to return (1 to 200, default 50).', 1, 200) } },
  },
  {
    name: 'get_citation', title: 'Cite a study',
    description: 'How to cite a published study: the citation text, its DOI (a permanent link), and BibTeX or RIS records for the study and its dataset.',
    inputSchema: { type: 'object', required: ['study'], properties: {
      study: str('The study\'s address, slug or title words.'),
      format: { type: 'string', enum: ['text', 'bibtex', 'ris'], description: 'Default text.' } } },
  },
  {
    name: 'search_research_index', title: 'Search the Bitcoin economics research index',
    description: 'Search our reading list of outside research on Bitcoin economics. Each work is credited (authors, title, year, link) '
      + 'with a plain note on what it found, how, on what data and how solid the evidence is, written only after we read it in full, plus how '
      + 'our studies respond to it. Notes describe the evidence and give no verdicts. Also lists open datasets and the questions our index does not yet cover, by topic.',
    inputSchema: { type: 'object', properties: {
      query: str('Words to search for. Empty lists the topics with their coverage and gaps.'),
      topic: str('Optional topic id, for example "fees", "money" or "mining".'),
      limit: int('Most works to return (1 to 20, default 8).', 1, 20) } },
  },
].map((t) => ({ ...t, annotations: { title: t.title, ...RO } }));

const handlers = {
  async search_research(env, a) {
    let items = await catalogue(env);
    if (a.kind && a.kind !== 'any') items = items.filter((p) => p.kind === a.kind);
    const limit = clamp(a.limit, 1, 20, 8);
    const q = String(a.query || '').trim();
    let out;
    if (!q) out = [...items].sort((x, y) => String(y.datePublished).localeCompare(String(x.datePublished)));
    else out = items.map((p) => [score(q, studyFields(p)), p]).filter(([s]) => s > 0).sort((x, y) => y[0] - x[0]).map(([, p]) => p);
    return { query: q, total: out.length, results: out.slice(0, limit).map(summary),
      note: out.length ? undefined : 'Nothing published matches. Try other words, or an empty query to list everything.' };
  },

  async get_study(env, a) {
    const p = await resolveStudy(env, a.study);
    return {
      title: p.name, url: p.url, version: p.version, published: p.datePublished, updated: p.dateModified, topic: p.about,
      question: p.question, finding: p.findingSentence, shortAnswer: p.shortAnswer, resultType: p.findingType, claimType: p.claimType,
      doesNotShow: p.doesNotShow, limitations: p.limitations || [], strongestAlternative: p.strongestAlternative || null,
      measure: p.measure, measures: (p.measures || []).map((u) => u.split('#')[1]),
      findings: (p.findings || []).map(({ id, text, kind, status, evidence, evidenceStatus, url }) => ({ id, text, kind, status, evidence, evidenceStatus, url })),
      openQuestions: (p.openQuestions || []).map(({ text, url }) => ({ text, url })),
      related: p.related || [], connections: (p.connections || []).map(({ text, url, status }) => ({ text, url, status })),
      themes: p.themes, protocol: p.protocol, code: p.code, reviews: p.reviews, charts: p.charts,
      data: { api: p.dataApi, facts: p.facts, files: (p.dataset || []).map((d) => d.contentUrl), license: 'CC0 1.0' },
      aiContext: p.url + 'ai-context.md', reusePackage: p.reusePackage, earlierVersions: p.supersedes || [],
      citation: citationOf(p), license: 'Text CC BY 4.0, data CC0 1.0, code MIT',
    };
  },

  async list_findings(env, a) {
    let items = (await catalogue(env)).filter((p) => p.kind === 'study');
    if (a.study) items = [await resolveStudy(env, a.study)];
    let rows = items.flatMap((p) => (p.findings || []).map((f) => ({ study: p.name, studyUrl: p.url, id: f.id, text: f.text,
      kind: f.kind, status: f.status, evidence: f.evidence, evidenceStatus: f.evidenceStatus, url: f.url, _s: p })));
    if (a.evidence && a.evidence !== 'any') rows = rows.filter((r) => r.evidence === a.evidence);
    if (a.evidence_status) rows = rows.filter((r) => r.evidenceStatus === a.evidence_status);
    if (a.query && String(a.query).trim()) {
      rows = rows.map((r) => [score(a.query, [[r.text, 3], [r._s.name, 1], [r._s.question, 1]]), r]).filter(([s]) => s > 0)
        .sort((x, y) => y[0] - x[0]).map(([, r]) => r);
    }
    return { total: rows.length, findings: rows.slice(0, 60).map(({ _s, ...r }) => r),
      note: 'Each finding holds only with the qualifications on its study page. "exploratory" and "interpretive" findings were not tested by a rule fixed in advance.' };
  },

  async list_questions(env, a) {
    let doc;
    try { doc = await fetchPublic(env, '/research/questions.json'); } catch { throw new ToolError('The question list is not published yet.'); }
    let rows = doc.questions || [];
    if (a.status && a.status !== 'any') rows = rows.filter((r) => r.status === a.status);
    if (a.query && String(a.query).trim()) {
      rows = rows.map((r) => [score(a.query, [[r.question, 3], [r.shortAnswer, 1], [r.study.title, 1]]), r]).filter(([s]) => s > 0)
        .sort((x, y) => y[0] - x[0]).map(([, r]) => r);
    }
    return { total: rows.length, questions: rows.slice(0, 40), notAnsweredYet: doc.notAnsweredYet || [], statuses: doc.statuses, note: doc.note };
  },

  async get_measure(env, a) {
    const all = (await fetchPublic(env, '/methods/measures/measures.json')).measures || [];
    const q = String(a.measure || '').trim();
    if (!q) return { total: all.length, measures: all.map((m) => ({ id: m.id, name: m.name, unit: m.unit, url: m.url, definition: m.current.definition })) };
    const m = all.find((x) => x.id === q.toLowerCase())
      || all.map((x) => [score(q, [[x.name, 3], [x.id.replace(/-/g, ' '), 3], [x.current.definition, 1]]), x]).filter(([s]) => s > 0).sort((x, y) => y[0] - x[0]).map(([, x]) => x)[0];
    if (!m) throw new ToolError(`No published measure matches "${q}". Call get_measure without a measure to list them.`);
    return m;
  },

  async get_dataset(env, a) {
    const p = await resolveStudy(env, a.study);
    if (!p.dataApi) throw new ToolError(`"${p.name}" has no data files.`);
    const idx = await fetchPublic(env, p.dataApi);
    const pkg = idx.datapackage ? await fetchPublic(env, idx.datapackage) : { resources: [] };
    const cols = Object.fromEntries((pkg.resources || []).map((r) => [r.path, r]));
    // matched by the file's address: a table in a subfolder has a slash in its name here and a dash in datapackage.json
    const about = (f) => cols[f.csv] || {};
    return {
      study: p.name, studyUrl: p.url, version: idx.version, license: 'CC0 1.0 (public domain dedication)', citation: idx.citation || pkg['x-citation'],
      coverage: pkg['x-coverage'], updatePolicy: idx.updatePolicy, download: idx.download, datapackage: idx.datapackage, readme: idx.readme,
      measure: idx.measure, doesNotShow: idx.doesNotShow,
      files: (idx.files || []).map((f) => ({ name: f.name, rows: f.rows, csv: f.csv, json: f.json, about: about(f).description, columns: (about(f).schema && about(f).schema.fields) || [] })),
      examples: idx.examples,
    };
  },

  async read_data(env, a) {
    const p = await resolveStudy(env, a.study);
    if (!p.dataApi) throw new ToolError(`"${p.name}" has no data files.`);
    const idx = await fetchPublic(env, p.dataApi);
    const files = idx.files || [];
    const want = String(a.file || '').replace(/\.csv$/, '');
    const f = a.file ? files.find((x) => x.name === want) || files.find((x) => x.name.split('/').pop() === want) : files[0];
    if (!f) throw new ToolError(`No data file "${a.file}". Files: ${files.map((x) => x.name).join(', ')}.`);
    const limit = clamp(a.limit, 1, 200, 50);
    const cursor = a.cursor === undefined || a.cursor === null || a.cursor === '' ? 0 : Number(a.cursor);
    if (!Number.isInteger(cursor) || cursor < 0) throw new ToolError('cursor must be the next_cursor value from an earlier read_data call.');
    const where = Object.entries(a.where && typeof a.where === 'object' ? a.where : {}).map(([k, v]) => [k, String(v)]);
    const r = await scanCsv(env, f.csv, where, cursor, limit);
    return { study: p.name, file: f.name, csv: f.csv, license: 'CC0 1.0', fileRows: f.rows, columns: r.columns,
      where: Object.fromEntries(where), returned: r.rows.length, next_cursor: r.next === null ? null : String(r.next),
      note: r.partial ? 'Only part of the file was searched in this call. Call again with next_cursor to search on.' : undefined,
      rows: r.rows };
  },

  async get_citation(env, a) {
    const p = await resolveStudy(env, a.study);
    const fmt = a.format || 'text';
    const c = citationOf(p);
    if (fmt === 'text') return { study: p.name, url: p.url, citation: c.text, doi: c.doi, bibtex: c.bibtex, ris: c.ris,
      credit: 'Text and charts CC BY 4.0: credit The Economic Node and link the study. Data CC0 1.0.' };
    const text = await fetchPublic(env, fmt === 'bibtex' ? c.bibtex : c.ris, 'text');
    return { study: p.name, url: p.url, format: fmt, record: text };
  },

  async search_research_index(env, a) {
    const ri = await fetchPublic(env, '/research-index.json');
    const q = String(a.query || '').trim(), topic = String(a.topic || '').trim();
    const limit = clamp(a.limit, 1, 20, 8);
    if (!q && !topic) return { name: ri.name, url: ri.url, rules: ri.rules, license: ri.licence, topics: ri.topics, coverage: ri.coverage,
      works: (ri.sources || []).length, datasets: ri.datasets, note: 'Pass a query or topic to list works.' };
    let src = ri.sources || [];
    if (topic) src = src.filter((s) => (s.topics || []).includes(topic));
    if (q) {
      src = src.map((s) => [score(q, [[s.title, 4], [(s.authors || []).join(' '), 3], [Object.values(s.note || {}).join(' '), 1],
        [(s.topics || []).join(' '), 2], [s.venue, 1]]), s]).filter(([n]) => n > 0).sort((x, y) => y[0] - x[0]).map(([, s]) => s);
    } else src = [...src].sort((x, y) => (y.year || 0) - (x.year || 0));
    const nq = (ri.not_included || []).filter((s) => q && score(q, [[s.title, 4], [(s.authors || []).join(' '), 3]]) > 0);
    return { url: ri.url, total: src.length, rules: ri.rules,
      works: src.slice(0, limit).map((s) => ({ authors: s.authors, title: s.title, year: s.year, venue: s.venue, kind: s.kind, url: s.url,
        topics: s.topics, note: s.note, ourStudies: s.used_in || [], ourResponses: (s.our_responses || []).map(({ study, comparison }) => ({ study, comparison })) })),
      notIncluded: nq.slice(0, 5).map(({ authors, title, year, url, reason }) => ({ authors, title, year, url, reason })) };
  },
};

function clamp(v, lo, hi, dflt) {
  const n = Number.isFinite(Number(v)) && v !== null && v !== '' ? Math.trunc(Number(v)) : dflt;
  return Math.min(hi, Math.max(lo, n));
}

// Reads a CSV in byte ranges, so even the largest data file stays within the free plan's CPU time per request: each call
// scans at most SCAN_BUDGET bytes and returns a cursor (a byte position at a line start) to continue from.
const CHUNK = 256 * 1024, SCAN_BUDGET = 512 * 1024;

async function readRange(env, url, from, to) {
  const res = await doFetch(env, url, { Range: `bytes=${from}-${to}` });
  if (res.status === 416) return new Uint8Array(0);
  if (!res.ok) throw new ToolError(`Could not read ${url} (HTTP ${res.status}).`);
  const bytes = new Uint8Array(await res.arrayBuffer());
  return res.status === 206 ? bytes : bytes.subarray(from, to + 1);  // a server that ignores Range sends the whole file
}

async function csvHeader(env, url) {
  const key = 'header:' + url, hit = memo.get(key);
  if (hit && Date.now() - hit.at < CACHE_SECONDS * 1000) return hit.value;
  const head = await readRange(env, url, 0, 16383);
  // Lines starting with '#' above the header are notes (tools/reuse.py comment_lines): the header is the first line after them.
  let from = 0, nl = head.indexOf(10);
  while (nl >= 0 && head[from] === 35) { from = nl + 1; nl = head.indexOf(10, from); }
  if (nl < 0) throw new ToolError('The data file has no header line.');
  const value = { columns: parseCsvLine(new TextDecoder().decode(head.subarray(from, nl)).replace(/\r$/, '')), end: nl + 1 };
  memo.set(key, { at: Date.now(), value });
  return value;
}

export async function scanCsv(env, url, where, cursor, limit) {
  const site = (env && env.SITE) || 'https://theeconomicnode.com';
  if (!url || !url.startsWith(site + '/')) throw new ToolError('Only data files on the public website can be read.');
  const { columns, end } = await csvHeader(env, url);
  const idx = where.map(([k, v]) => [columns.indexOf(k), v]);
  const bad = where.filter((_, i) => idx[i][0] < 0).map(([k]) => k);
  if (bad.length) throw new ToolError(`Unknown column(s): ${bad.join(', ')}. Columns: ${columns.join(', ')}.`);
  let pos = Math.max(end, cursor || 0), scanned = 0;
  if (pos > end && (await readRange(env, url, pos - 1, pos - 1))[0] !== 10) {
    throw new ToolError('cursor must be the next_cursor value from an earlier read_data call on this file.');
  }
  // Pre-filter on the raw line only for values a CSV writes unchanged (a quote is written doubled).
  const plain = where.filter(([, v]) => !v.includes('"'));
  const rows = [];
  while (scanned + CHUNK <= SCAN_BUDGET) {  // a chunk is cut back to a line start, so "scanned < budget" could fetch a third chunk
    const bytes = await readRange(env, url, pos, pos + CHUNK - 1);
    if (!bytes.length) return { columns, rows, next: null };
    const eof = bytes.length < CHUNK;
    const cut = eof ? bytes.length : bytes.lastIndexOf(10) + 1;
    if (cut <= 0) throw new ToolError('A data line is too long to read here; download the CSV instead.');
    const text = new TextDecoder().decode(bytes.subarray(0, cut));
    const ascii = text.length === cut;
    let start = 0;
    while (start < text.length) {
      let nl = text.indexOf('\n', start);
      if (nl < 0) nl = text.length;
      const line = text.charCodeAt(nl - 1) === 13 ? text.slice(start, nl - 1) : text.slice(start, nl);
      start = nl + 1;
      if (!line || (plain.length && !plain.every(([, v]) => line.includes(v)))) continue;  // cheap pre-filter
      const cells = parseCsvLine(line);
      if (idx.some(([i, v]) => cells[i] !== v)) continue;
      rows.push(Object.fromEntries(columns.map((h, i) => [h, cells[i] ?? ''])));
      if (rows.length === limit) {
        const used = Math.min(start, text.length);
        const at = pos + (ascii ? used : new TextEncoder().encode(text.slice(0, used)).length);
        return { columns, rows, next: eof && used >= text.length ? null : at };
      }
    }
    if (eof) return { columns, rows, next: null };
    pos += cut; scanned += cut;
  }
  return { columns, rows, next: pos, partial: true };
}

export function parseCsvLine(line) {
  const out = [];
  let cur = '', q = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (q) {
      if (ch === '"' && line[i + 1] === '"') { cur += '"'; i++; } else if (ch === '"') q = false; else cur += ch;
    } else if (ch === '"') q = true; else if (ch === ',') { out.push(cur); cur = ''; } else cur += ch;
  }
  out.push(cur);
  return out;
}

// ------------------------------------------------------------------------------------------------------------ protocol

const rpcError = (id, code, message, data) => ({ jsonrpc: '2.0', id: id ?? null, error: { code, message, ...(data ? { data } : {}) } });

function capabilities() { return { tools: { listChanged: false } }; }

async function callTool(env, params) {
  const name = params && params.name;
  if (!handlers[name]) return { err: [-32602, `Unknown tool: ${name}`] };
  try {
    const out = await handlers[name](env, (params.arguments && typeof params.arguments === 'object') ? params.arguments : {});
    const clean = JSON.parse(JSON.stringify(out));
    return { result: { content: [{ type: 'text', text: JSON.stringify(clean, null, 1) }], structuredContent: clean, isError: false } };
  } catch (e) {
    const msg = e instanceof ToolError ? e.message : 'The public research files could not be read just now. Try again shortly.';
    return { result: { content: [{ type: 'text', text: msg }], isError: true } };
  }
}

// Handles one JSON-RPC message. Returns {status, body} (body null for an accepted notification).
export async function handleMessage(env, msg, headers = new Headers()) {
  if (!msg || typeof msg !== 'object' || Array.isArray(msg) || msg.jsonrpc !== '2.0' || typeof msg.method !== 'string') {
    return { status: 400, body: rpcError(msg && msg.id, -32600, 'Invalid Request: send one JSON-RPC 2.0 message per POST.') };
  }
  const { id, method } = msg;
  const params = msg.params || {};
  const isNote = !('id' in msg);
  if (isNote) return { status: 202, body: null };
  const meta = params._meta || {};
  const modernVersion = meta[META + 'protocolVersion'];

  if (modernVersion !== undefined) {  // ---- 2026-07-28 and later: stateless, version on every request
    if (!MODERN.includes(modernVersion)) {
      return { status: 400, body: rpcError(id, -32022, 'Unsupported protocol version', { supported: [...MODERN, ...LEGACY], requested: modernVersion }) };
    }
    const hv = headers.get('mcp-protocol-version'), hm = headers.get('mcp-method'), hn = headers.get('mcp-name');
    const needName = ['tools/call', 'resources/read', 'prompts/get'].includes(method);
    const bodyName = params.name ?? params.uri;
    if (!hv || hv !== modernVersion || !hm || hm !== method || (needName && (!hn || decodeHeader(hn) !== bodyName))) {
      return { status: 400, body: rpcError(id, -32020, 'Header mismatch: MCP-Protocol-Version, Mcp-Method and (for tools/call) Mcp-Name must be present and match the body.') };
    }
    const done = (result) => ({ status: 200, body: { jsonrpc: '2.0', id, result: { resultType: 'complete', ...result,
      _meta: { ...(result._meta || {}), [META + 'serverInfo']: SERVER } } } });
    switch (method) {
      case 'server/discover':
        return done({ supportedVersions: [...MODERN, ...LEGACY], capabilities: capabilities(), instructions: INSTRUCTIONS, ttlMs: 3600000, cacheScope: 'public' });
      case 'tools/list':
        return done({ tools: TOOLS, ttlMs: 3600000, cacheScope: 'public' });
      case 'tools/call': {
        const r = await callTool(env, params);
        return r.err ? { status: 200, body: rpcError(id, ...r.err) } : done(r.result);
      }
      default:
        return { status: 404, body: rpcError(id, -32601, `Method not found: ${method}`) };
    }
  }

  // ---- initialize-based versions (2025-11-25 and earlier). No session is kept: every request stands alone.
  const hv = headers.get('mcp-protocol-version');
  if (hv && method !== 'initialize' && ![...LEGACY, ...MODERN].includes(hv)) {
    return { status: 400, body: rpcError(id, -32600, `Unsupported MCP-Protocol-Version ${hv}. Supported: ${[...MODERN, ...LEGACY].join(', ')}.`) };
  }
  const ok = (result) => ({ status: 200, body: { jsonrpc: '2.0', id, result } });
  switch (method) {
    case 'initialize': {
      const asked = params.protocolVersion;
      return ok({ protocolVersion: LEGACY.includes(asked) ? asked : LEGACY[0], capabilities: capabilities(), serverInfo: SERVER, instructions: INSTRUCTIONS });
    }
    case 'server/discover':
      return ok({ supportedVersions: [...MODERN, ...LEGACY], capabilities: capabilities(), instructions: INSTRUCTIONS, _meta: { [META + 'serverInfo']: SERVER } });
    case 'ping': return ok({});
    case 'tools/list': return ok({ tools: TOOLS });
    case 'tools/call': {
      const r = await callTool(env, params);
      return r.err ? { status: 200, body: rpcError(id, ...r.err) } : ok(r.result);
    }
    case 'resources/list': return ok({ resources: [] });
    case 'prompts/list': return ok({ prompts: [] });
    default: return { status: 200, body: rpcError(id, -32601, `Method not found: ${method}`) };
  }
}

function decodeHeader(v) {
  const m = /^=\?base64\?(.*)\?=$/.exec(v);
  if (!m) return v;
  try { return new TextDecoder().decode(Uint8Array.from(atob(m[1]), (c) => c.charCodeAt(0))); } catch (_) { return null; }
}

const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'POST, GET, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Accept, MCP-Protocol-Version, Mcp-Method, Mcp-Name, Mcp-Session-Id, Last-Event-ID, Authorization',
  'Access-Control-Expose-Headers': 'MCP-Protocol-Version',
  'Access-Control-Max-Age': '86400',
};

const json = (status, body, extra = {}) => new Response(body === null ? null : JSON.stringify(body),
  { status, headers: { ...CORS, ...(body === null ? {} : { 'Content-Type': 'application/json' }), 'Cache-Control': 'no-store', ...extra } });

export async function handleRequest(request, env = {}) {
  const url = new URL(request.url);
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (url.pathname === '/' || url.pathname === '') {
    const site = env.SITE || 'https://theeconomicnode.com';
    return new Response(`The Economic Node research MCP server (read-only, published research only).\n\n`
      + `Add this address as a remote MCP server (connector) in your AI tool: ${url.origin}/mcp\n`
      + `No sign-in or key. Research: ${site}/research/  Data: ${site}/data/\n`,
      { headers: { ...CORS, 'Content-Type': 'text/plain; charset=utf-8' } });
  }
  if (url.pathname !== '/mcp' && url.pathname !== '/mcp/') return json(404, rpcError(null, -32601, 'Not found. The MCP endpoint is /mcp.'));
  if (request.method !== 'POST') return json(405, rpcError(null, -32000, 'Method not allowed: send JSON-RPC with POST.'), { Allow: 'POST, OPTIONS' });
  const text = await request.text();
  if (text.length > MAX_BODY) return json(413, rpcError(null, -32600, 'Request too large.'));
  let msg;
  try { msg = JSON.parse(text); } catch (_) { return json(400, rpcError(null, -32700, 'Parse error')); }
  const { status, body } = await handleMessage(env, msg, request.headers);
  return json(status, body);
}

export default { fetch: (request, env) => handleRequest(request, env) };
