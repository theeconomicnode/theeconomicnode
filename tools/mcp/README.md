# Research MCP server

A read-only [Model Context Protocol](https://modelcontextprotocol.io) server that lets an AI tool search our
published research and cite it correctly. It runs as a Cloudflare Worker (free plan) at
`https://ten-research-mcp.theeconomicnode.workers.dev/mcp` and reads only the public website's machine-readable files
(`/research/catalogue.json`, `/methods/measures/measures.json`, `/data/…`, `/research-index.json`, `cite.bib`, `cite.ris`),
so it can never show anything that is not already published there. No keys, no accounts, and no record of what you ask on our side.

Tools, and what each returns:

- `search_research`: matching studies and methods notes, each with its question, finding and what it does not show.
- `get_study`: one study in full: findings with evidence labels, limits, data, code and how to cite it.
- `list_findings`: single findings across studies, filtered by study, evidence label or words.
- `list_questions`: plain questions with the answer each published study gives, an evidence status (answered, partly, null, record_cannot_say) and what it does not show.
- `get_measure`: how a published number is defined, with its limits.
- `get_dataset`: the open data behind a study: files, columns, download links and starter code.
- `read_data`: rows from one data file, 200 at a time.
- `get_citation`: the citation, DOI, BibTeX or RIS for a study.
- `search_research_index`: our reading list of outside research, each work with a plain note on what it found and how solid it is.

Evidence labels: confirmatory means tested against a rule written down before the test was run; exploratory means found while looking; interpretive means our reading of what the results mean.

Technical details. Transport: Streamable HTTP, stateless JSON, protocol 2026-07-28 (per-request metadata,
`server/discover`) and the earlier initialize-based versions 2025-11-25, 2025-06-18, 2025-03-26 and 2024-11-05.

- Run over stdio (for clients and directories that start a local process): `node tools/mcp/stdio.mjs`; container: `docker build -t ten-research-mcp . && docker run -i --rm ten-research-mcp` from the repository root (`Dockerfile`).
- Implementation: plain JavaScript, no MCP SDK; `worker.js` handles the JSON-RPC messages, `stdio.mjs` and `local_server.mjs` are the stdio and local HTTP entry points.
- Test: `python3 build.py && node --test tools/mcp/worker.test.mjs`
- Run locally against `dist/`: `node tools/mcp/local_server.mjs dist 8787`, then
  `python3 tools/mcp/e2e.py http://127.0.0.1:8787/mcp` (needs `pip install "mcp>=2.3"`)
- Deploy and live check: `.github/workflows/mcp-server.yml` (on merge to main; daily live check)

`read_data` reads CSV files in byte ranges (at most 512 KB scanned per call, with a cursor to continue), so the largest
file stays inside the free plan's CPU limit.

Registry listing: `tools/mcp/server.json` is the official MCP Registry entry (`io.github.theeconomicnode/research`). To publish a new version, raise `version` in it and in `worker.js` `SERVER` (the publish step checks they match), merge (this redeploys the Worker), then run `.github/workflows/mcp-registry-publish.yml` by hand on main with the same version (keyless GitHub sign-in, no stored secret).

Approval gate (founder, December 23, 2026): the publish job runs in the GitHub Environment `mcp-registry-publish`, which must require the founder as reviewer, so nothing reaches the registry until he approves the run. An agent cannot create the environment; the founder does this once, signed in to GitHub:

1. Open `https://github.com/theeconomicnode/theeconomicnode/settings/environments`.
2. Click **New environment**, name it exactly `mcp-registry-publish`, click **Configure environment**.
3. Tick **Required reviewers**, search for and select his own GitHub account, click **Save protection rules**.
4. Leave **Allow administrators to bypass configured protection rules** unticked, and under **Deployment branches and tags** choose **Selected branches and tags**, then **Add deployment branch or tag rule** with `main`.
5. After dispatching the workflow, open the run in the Actions tab, click **Review deployments**, tick `mcp-registry-publish`, click **Approve and deploy**.

Until the environment exists, GitHub creates it on first run with no reviewer and the job runs without approval, so create it before the first dispatch.
