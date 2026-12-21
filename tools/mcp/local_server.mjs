// Serves the MCP Worker locally against a local build of the site (dist/), for tests and end-to-end checks.
// Usage: node tools/mcp/local_server.mjs <dist dir> <port>
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { handleRequest } from './worker.js';

export function siteFetch(dist, { site = 'https://theeconomicnode.com', ranges = true } = {}) {
  return async (url, init) => {
    if (!url.startsWith(site + '/')) return new Response('not found', { status: 404 });
    let p = path.join(dist, decodeURIComponent(new URL(url).pathname));
    if (p.endsWith('/')) p = path.join(p, 'index.html');
    if (path.relative(path.resolve(dist), p).startsWith('..') || !fs.existsSync(p)) return new Response('not found', { status: 404 });
    const bytes = fs.readFileSync(p);
    const m = /^bytes=(\d+)-(\d+)$/.exec((init && init.headers && init.headers.Range) || '');
    if (m && ranges) {  // like the live site: answer a byte range with 206 (416 past the end)
      const from = Number(m[1]), to = Math.min(Number(m[2]), bytes.length - 1);
      if (from >= bytes.length) return new Response(null, { status: 416 });
      return new Response(bytes.subarray(from, to + 1), { status: 206 });
    }
    return new Response(bytes);
  };
}

if (process.argv[1] && process.argv[1].endsWith('local_server.mjs')) {
  const [dist, port] = [path.resolve(process.argv[2] || 'dist'), Number(process.argv[3] || 8787)];
  const env = { SITE: 'https://theeconomicnode.com', fetch: siteFetch(dist) };
  http.createServer(async (req, res) => {
    const chunks = [];
    for await (const c of req) chunks.push(c);
    const r = await handleRequest(new Request(`http://127.0.0.1:${port}${req.url}`, { method: req.method, headers: req.headers,
      body: ['GET', 'HEAD'].includes(req.method) ? undefined : Buffer.concat(chunks) }), env);
    res.writeHead(r.status, Object.fromEntries(r.headers));
    res.end(Buffer.from(await r.arrayBuffer()));
  }).listen(port, '127.0.0.1', () => console.log(`MCP test server on http://127.0.0.1:${port}/mcp`));
}
