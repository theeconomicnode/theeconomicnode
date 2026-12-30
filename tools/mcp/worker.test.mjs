// Tests for the research MCP server against a local build of the site. Run: python3 build.py && node --test tools/mcp/
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { handleRequest, TOOLS, parseCsvLine, clearCache } from './worker.js';
import { siteFetch } from './local_server.mjs';

const DIST = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../dist');
const env = { SITE: 'https://theeconomicnode.com', fetch: siteFetch(DIST) };
const catalogue = JSON.parse(fs.readFileSync(path.join(DIST, 'research/catalogue.json'), 'utf8'));
const studies = catalogue.hasPart.filter((p) => p.genre === 'Study');

let n = 0;
async function post(body, headers = {}) {
  const r = await handleRequest(new Request('https://x.workers.dev/mcp', { method: 'POST', body: JSON.stringify(body),
    headers: { 'Content-Type': 'application/json', Accept: 'application/json, text/event-stream', ...headers } }), env);
  return { status: r.status, body: r.status === 202 ? null : await r.json() };
}
const legacy = (method, params = {}) => post({ jsonrpc: '2.0', id: ++n, method, params }, { 'MCP-Protocol-Version': '2025-06-18' });
const modern = (method, params = {}, extra = {}) => post(
  { jsonrpc: '2.0', id: ++n, method, params: { ...params, _meta: { 'io.modelcontextprotocol/protocolVersion': '2026-07-28',
    'io.modelcontextprotocol/clientCapabilities': {}, 'io.modelcontextprotocol/clientInfo': { name: 'test', version: '1' } } } },
  { 'MCP-Protocol-Version': '2026-07-28', 'Mcp-Method': method, ...(params.name ? { 'Mcp-Name': params.name } : {}), ...extra });
const call = async (name, args) => {
  const r = await legacy('tools/call', { name, arguments: args });
  assert.equal(r.status, 200);
  assert.ok(r.body.result, JSON.stringify(r.body));
  return r.body.result;
};

test('legacy initialize, ping, tools/list', async () => {
  clearCache();
  const i = await post({ jsonrpc: '2.0', id: 1, method: 'initialize', params: { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 't', version: '1' } } });
  assert.equal(i.body.result.protocolVersion, '2025-06-18');
  assert.ok(i.body.result.capabilities.tools);
  assert.match(i.body.result.instructions, /published research only/);
  const odd = await post({ jsonrpc: '2.0', id: 2, method: 'initialize', params: { protocolVersion: '2099-01-01' } });
  assert.equal(odd.body.result.protocolVersion, '2025-11-25');
  assert.equal((await post({ jsonrpc: '2.0', method: 'notifications/initialized' })).status, 202);
  assert.deepEqual((await legacy('ping')).body.result, {});
  const t = await legacy('tools/list');
  assert.deepEqual(t.body.result.tools.map((x) => x.name), TOOLS.map((x) => x.name));
  for (const tool of t.body.result.tools) assert.equal(tool.annotations.readOnlyHint, true);
});

test('modern discover, list, call, and errors', async () => {
  const d = await modern('server/discover');
  assert.equal(d.status, 200);
  assert.equal(d.body.result.resultType, 'complete');
  assert.ok(d.body.result.supportedVersions.includes('2026-07-28'));
  assert.equal(d.body.result._meta['io.modelcontextprotocol/serverInfo'].name, 'the-economic-node-research');
  const l = await modern('tools/list');
  assert.equal(l.body.result.cacheScope, 'public');
  assert.ok(l.body.result.ttlMs > 0);
  const c = await modern('tools/call', { name: 'search_research', arguments: { query: 'fees' } });
  assert.equal(c.body.result.resultType, 'complete');
  assert.ok(c.body.result.structuredContent.results.length > 0);
  const bad = await modern('tools/call', { name: 'search_research', arguments: {} }, { 'Mcp-Name': 'get_study' });
  assert.equal(bad.status, 400);
  assert.equal(bad.body.error.code, -32020);
  const v = await post({ jsonrpc: '2.0', id: 9, method: 'tools/list', params: { _meta: { 'io.modelcontextprotocol/protocolVersion': '2030-01-01' } } },
    { 'MCP-Protocol-Version': '2030-01-01', 'Mcp-Method': 'tools/list' });
  assert.equal(v.status, 400);
  assert.equal(v.body.error.code, -32022);
  assert.ok(v.body.error.data.supported.includes('2026-07-28'));
  assert.equal((await modern('resources/read', { uri: 'x' }, { 'Mcp-Name': 'x' })).status, 404);
});

test('HTTP surface', async () => {
  const g = await handleRequest(new Request('https://x.workers.dev/mcp'), env);
  assert.equal(g.status, 405);
  const o = await handleRequest(new Request('https://x.workers.dev/mcp', { method: 'OPTIONS' }), env);
  assert.equal(o.headers.get('access-control-allow-origin'), '*');
  const p = await handleRequest(new Request('https://x.workers.dev/mcp', { method: 'POST', body: '{nope' }), env);
  assert.equal(p.status, 400);
  const root = await handleRequest(new Request('https://x.workers.dev/'), env);
  assert.match(await root.text(), /\/mcp/);
});

test('search_research lists every published item and finds by words', async () => {
  const all = (await call('search_research', { limit: 20 })).structuredContent;
  assert.equal(all.total, catalogue.hasPart.length);
  const onlyStudies = (await call('search_research', { kind: 'study', limit: 20 })).structuredContent;
  assert.equal(onlyStudies.total, studies.length);
  for (const r of onlyStudies.results) { assert.ok(r.finding); assert.ok(r.doesNotShow); assert.equal(r.studyNumber, undefined); }
  const fees = (await call('search_research', { query: 'block fees', kind: 'study' })).structuredContent;
  assert.match(fees.results[0].url, /fees/);
  const none = (await call('search_research', { query: 'zzzqqq' })).structuredContent;
  assert.equal(none.total, 0);
});

test('get_study returns limits, findings with evidence, citation; never internal numbers', async () => {
  for (const s of studies) {
    const r = (await call('get_study', { study: s.url })).structuredContent;
    assert.equal(r.title, s.name);
    assert.ok(r.doesNotShow && r.limitations.length && r.findings.length && r.citation.text);
    for (const f of r.findings) assert.ok(['confirmatory', 'exploratory', 'interpretive'].includes(f.evidence), JSON.stringify(f));
    assert.ok(!JSON.stringify(r).includes('"studyNumber"'));
  }
  const byWords = (await call('get_study', { study: 'difficulty clock miners' })).structuredContent;
  assert.match(byWords.url, /difficulty-clock/);
  const missing = await call('get_study', { study: 'qqqzzz' });
  assert.equal(missing.isError, true);
});

test('list_findings filters by evidence and study', async () => {
  const all = (await call('list_findings', {})).structuredContent;
  assert.ok(all.total >= studies.length);
  const conf = (await call('list_findings', { evidence: 'confirmatory' })).structuredContent;
  assert.ok(conf.findings.every((f) => f.evidence === 'confirmatory'));
  const tested = (await call('list_findings', { evidence_status: 'protocol-tested' })).structuredContent;
  assert.ok(tested.total > 0 && tested.findings.every((f) => f.evidenceStatus === 'protocol-tested'));
  const one = (await call('list_findings', { study: studies[0].url })).structuredContent;
  assert.ok(one.findings.every((f) => f.studyUrl === studies[0].url));
});

test('list_questions serves published questions with answers and statuses', async () => {
  const all = (await call('list_questions', {})).structuredContent;
  assert.equal(all.total, studies.length);
  for (const q of all.questions) {
    assert.ok(['answered', 'partly', 'null', 'record_cannot_say'].includes(q.status), q.id);
    assert.ok(q.shortAnswer && q.doesNotShow && q.study.url.startsWith('https://theeconomicnode.com/research/'), q.id);
  }
  const nul = (await call('list_questions', { status: 'null' })).structuredContent;
  assert.ok(nul.questions.every((q) => q.status === 'null'));
  const fees = (await call('list_questions', { query: 'fees' })).structuredContent;
  assert.ok(fees.total >= 1);
  assert.ok(all.notAnsweredYet.every((n) => n.id.startsWith('n-')));
});

test('get_measure only serves measures of published studies', async () => {
  const list = (await call('get_measure', {})).structuredContent;
  const used = new Set(studies.flatMap((s) => (s.measures || []).map((u) => u.split('#')[1])));
  assert.equal(list.total, used.size);
  for (const m of list.measures) assert.ok(used.has(m.id), m.id);
  const one = (await call('get_measure', { measure: 'round-usd-net' })).structuredContent;
  assert.ok(one.current.definition && one.usedBy.length);
  assert.equal(one.current.sha256, undefined);
});

test('get_dataset, read_data and get_citation', async () => {
  const s = studies[0];
  const d = (await call('get_dataset', { study: s.url })).structuredContent;
  assert.match(d.license, /CC0/);
  assert.ok(d.files[0].columns.length > 0 && d.files[0].csv.endsWith('.csv'));
  const rows = (await call('read_data', { study: s.url, limit: 3 })).structuredContent;
  assert.equal(rows.rows.length, 3);
  assert.ok(rows.next_cursor);
  const col = rows.columns[0], val = rows.rows[0][col];
  const filtered = (await call('read_data', { study: s.url, where: { [col]: val }, limit: 5 })).structuredContent;
  assert.ok(filtered.rows.every((r) => r[col] === val));
  const page2 = (await call('read_data', { study: s.url, cursor: rows.next_cursor, limit: 1 })).structuredContent;
  assert.notDeepEqual(page2.rows[0], rows.rows[0]);
  assert.equal((await call('read_data', { study: s.url, where: { nope: '1' } })).isError, true);
  const bib = (await call('get_citation', { study: s.url, format: 'bibtex' })).structuredContent;
  assert.match(bib.record, /@techreport/);
  const txt = (await call('get_citation', { study: s.url })).structuredContent;
  assert.equal(txt.citation, s.citation);
});

test('get_dataset gives the columns of every table, also one kept in a subfolder', async () => {
  const s = studies.find((x) => x.url.includes('bitcoin-fees-weigh-most-on-small-transactions'));
  const d = (await call('get_dataset', { study: s.url })).structuredContent;
  assert.equal(d.files[0].name, 'p008/econ_fees');
  for (const f of d.files) assert.ok(f.columns.length > 0, f.name);
  assert.ok(d.files[0].columns.every((c) => c.description), 'econ_fees columns are explained');
  const rows = (await call('read_data', { study: s.url, file: 'econ_fees.csv', limit: 1 })).structuredContent;
  assert.equal(rows.file, 'p008/econ_fees');
});

// Every row of a file, read straight from the build, for comparison.
function fileRows(slug) {
  const dir = path.join(DIST, 'data', slug);
  const ver = fs.readdirSync(dir).filter((d) => /^v\d+$/.test(d)).sort().pop();
  const idx = JSON.parse(fs.readFileSync(path.join(dir, ver, 'index.json'), 'utf8'));
  const lines = fs.readFileSync(path.join(dir, ver, idx.files[0].name + '.csv'), 'utf8').split(/\r?\n/).filter(Boolean).map(parseCsvLine);
  return lines.slice(1).map((c) => Object.fromEntries(lines[0].map((h, i) => [h, c[i]])));
}

async function readAll(e, study, where) {
  const out = [];
  let cursor, calls = 0;
  do {
    const r = await handleRequest(new Request('https://x/mcp', { method: 'POST', body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call',
      params: { name: 'read_data', arguments: { study, where, limit: 200, ...(cursor ? { cursor } : {}) } } }) }), e);
    const sc = (await r.json()).result.structuredContent;
    out.push(...sc.rows); cursor = sc.next_cursor; calls++;
  } while (cursor && calls < 2000);
  return out;
}

test('read_data pages through the largest file and a late filter exactly', async () => {
  const slug = 'does-anyone-price-in-bitcoin';
  const all = fileRows(slug);
  const col = Object.keys(all[0])[0], late = all[all.length - 5][col];
  const want = all.filter((r) => r[col] === late);
  for (const e of [env, { ...env, fetch: siteFetch(DIST, { ranges: false }) }]) {
    clearCache();
    assert.deepEqual(await readAll(e, slug, { [col]: late }), want);
  }
  const small = studies.find((s) => s.url.includes('difficulty-clock'));
  assert.deepEqual(await readAll(env, small.url, {}), fileRows(small.url.split('/').slice(-2)[0]));
});

test('one read_data call scans a bounded amount of a large file', async () => {
  const slug = 'does-anyone-price-in-bitcoin';
  let bytes = 0;
  const e = { ...env, fetch: async (u, i) => { const r = await env.fetch(u, i); const b = await r.arrayBuffer(); bytes += b.byteLength; return new Response(b, { status: r.status }); } };
  const r = await call.call(null, 'search_research', {});  // warm the catalogue
  assert.ok(r);
  clearCache();
  const res = await handleRequest(new Request('https://x/mcp', { method: 'POST', body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call',
    params: { name: 'read_data', arguments: { study: slug, where: { shape: 'never-a-value' } } } }) }), e);
  const sc = (await res.json()).result.structuredContent;
  assert.equal(sc.rows.length, 0);
  assert.ok(sc.next_cursor && sc.note);
  assert.ok(bytes < 0.9 * 1024 * 1024, String(bytes));
});

test('search_research_index', async () => {
  const top = (await call('search_research_index', {})).structuredContent;
  assert.ok(top.topics && top.works > 0);
  const r = (await call('search_research_index', { query: 'transaction fee' })).structuredContent;
  assert.ok(r.works.length > 0 && r.works[0].note && r.works[0].authors.length);
  const t = (await call('search_research_index', { topic: 'mining' })).structuredContent;
  assert.ok(t.works.every((w) => w.topics.includes('mining')));
});

test('only the public site is ever read', async () => {
  const seen = [];
  const spy = { ...env, fetch: (u, i) => { seen.push(u); return env.fetch(u, i); } };
  clearCache();
  for (const name of ['search_research', 'get_measure', 'list_questions', 'search_research_index']) {
    await handleRequest(new Request('https://x/mcp', { method: 'POST', body: JSON.stringify({ jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name, arguments: {} } }) }), spy);
  }
  assert.ok(seen.length && seen.every((u) => u.startsWith('https://theeconomicnode.com/')));
});

test('note lines above a CSV header are skipped', async () => {
  const { scanCsv } = await import('./worker.js');
  const url = 'https://theeconomicnode.com/data/n/v1/n.csv';
  const file = (csv) => ({ ...env, fetch: async (u, i) => { const b = new TextEncoder().encode(csv);
    const m = /bytes=(\d+)-(\d+)/.exec(i.headers.Range); return new Response(b.subarray(+m[1], +m[2] + 1), { status: 206 }); } });
  const table = 'year,n\n2009,1\n2010,2\n#3,3\n';
  const want = [{ year: '2009', n: '1' }, { year: '2010', n: '2' }, { year: '#3', n: '3' }];
  for (const notes of ['', '# count-columns: n\n', '# count-columns: n,m\r\n# "é, a quote\n']) {
    clearCache();
    const e = file(notes + table);
    assert.deepEqual((await scanCsv(e, url, [], 0, 10)).rows, want);
    assert.deepEqual((await scanCsv(e, url, [['year', '2010']], 0, 10)).rows, [want[1]]);
    const first = await scanCsv(e, url, [], 0, 1);
    assert.deepEqual((await scanCsv(e, url, [], first.next, 10)).rows, want.slice(1));
  }
  clearCache();
  await assert.rejects(scanCsv(file('# only a note\n'), url, [], 0, 10), /no header line/);
  for (const [slug, name, col] of [['repeated-bitcoin-amounts-keep-their-dollar-value-more-often', 'boot', 'variant'],
    ['would-new-bitcoin-signatures-cost-more-than-small-coins-hold', 'fee_rate_bands', 'year']]) {
    const sc = (await call('read_data', { study: slug, file: name, limit: 1 })).structuredContent;
    assert.equal(sc.columns[0], col);
    assert.ok(sc.rows[0][col] && sc.rows[0][col] !== col);
  }
});

test('csv parser handles quotes', () => {
  assert.deepEqual(parseCsvLine('a,"b,c","d ""e"""'), ['a', 'b,c', 'd "e"']);
});

test('review fixes: short plurals, quoted values, bad cursors', async () => {
  const fee = (await call('search_research_index', { query: 'fee' })).structuredContent;
  assert.ok(fee.works.length > 0);
  const quoted = 'https://theeconomicnode.com/data/q/v1/q.csv';
  const csv = 'label,n\nplain,1\n"5 ""round"" points",2\n';
  const e = { ...env, fetch: async (u, i) => (u === quoted ? (() => { const b = new TextEncoder().encode(csv);
    const m = /bytes=(\d+)-(\d+)/.exec(i.headers.Range); return new Response(b.subarray(+m[1], +m[2] + 1), { status: 206 }); })() : env.fetch(u, i)) };
  const { scanCsv } = await import('./worker.js');
  const r = await scanCsv(e, quoted, [['label', '5 "round" points']], 0, 10);
  assert.equal(r.rows.length, 1);
  const s = studies[0];
  const bad = await call('read_data', { study: s.url, cursor: '1001' });
  assert.equal(bad.isError, true);
});
