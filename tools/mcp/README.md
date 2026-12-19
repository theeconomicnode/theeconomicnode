# Research MCP server

A read-only [Model Context Protocol](https://modelcontextprotocol.io) server that lets AI tools search and cite our
published research. It runs as a Cloudflare Worker (free plan) at
`https://ten-research-mcp.theeconomicnode.workers.dev/mcp` and reads only the public website's machine-readable files
(`/research/catalogue.json`, `/methods/measures/measures.json`, `/data/…`, `/research-index.json`, `cite.bib`, `cite.ris`),
so it can never show anything that is not already published there. No keys, accounts, state or query logs.

Tools: `search_research`, `get_study`, `list_findings`, `get_measure`, `get_dataset`, `read_data`, `get_citation`,
`search_research_index`. Transport: Streamable HTTP, stateless JSON, protocol 2026-07-28 (per-request metadata,
`server/discover`) and the earlier initialize-based versions 2025-11-25, 2025-06-18, 2025-03-26 and 2024-11-05.

- Run over stdio (for clients and directories that start a local process): `node tools/mcp/stdio.mjs`; container: `docker build -t ten-research-mcp . && docker run -i --rm ten-research-mcp` from the repository root (`Dockerfile`).
- Implementation: plain JavaScript, no MCP SDK; `worker.js` handles the JSON-RPC messages, `stdio.mjs` and `local_server.mjs` are the stdio and local HTTP entry points.
- Test: `python3 build.py && node --test tools/mcp/worker.test.mjs`
- Run locally against `dist/`: `node tools/mcp/local_server.mjs dist 8787`, then
  `python3 tools/mcp/e2e.py http://127.0.0.1:8787/mcp` (needs `pip install "mcp>=2.3"`)
- Deploy and live check: `.github/workflows/mcp-server.yml` (on merge to main; daily live check)

`read_data` reads CSV files in byte ranges (at most 512 KB scanned per call, with a cursor to continue), so the largest
file stays inside the free plan's CPU limit.
