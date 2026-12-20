# The Economic Node

Independent research into Bitcoin as an economic system. Source for [theeconomicnode.com](https://theeconomicnode.com): the website, each study's data and code, and the tools that check them before publication.

- `python3 build.py --check` builds the site into `dist/` and checks links, required files and private paths.
- `python3 tools/release_check.py studies/<slug>` is the gate every study must pass before publication.
- `RUNBOOK.md` explains how to publish, correct and hand over the site.
- `AGENTS.md` holds the rules for AI agents and people working in this repository.

## MCP server: search and cite our research from an AI tool

This repository contains a read-only [Model Context Protocol](https://modelcontextprotocol.io) (MCP) server, in [`tools/mcp/`](tools/mcp/). It gives AI tools access to our published Bitcoin economics research: studies with their findings, limits and evidence labels, measure definitions, CC0 datasets, citations and an index of outside research. It reads only the public website, needs no key or account, and keeps no state.

- **Code:** [`tools/mcp/worker.js`](tools/mcp/worker.js) (server, tool definitions and handlers), [`tools/mcp/stdio.mjs`](tools/mcp/stdio.mjs) (stdio entry point), [`Dockerfile`](Dockerfile).
- **Implementation:** plain JavaScript (Node 22 or Cloudflare Workers) that implements the MCP JSON-RPC protocol directly, without an SDK. Protocol 2026-07-28 and the earlier versions 2025-11-25, 2025-06-18, 2025-03-26 and 2024-11-05. It is tested with the official MCP Python SDK (`tools/mcp/e2e.py`).
- **Tools (8):** `search_research`, `get_study`, `list_findings`, `get_measure`, `get_dataset`, `read_data`, `get_citation`, `search_research_index`. It offers no resources or prompts.
- **Connect (remote, Streamable HTTP, no key):** `https://ten-research-mcp.theeconomicnode.workers.dev/mcp`
- **Run locally (stdio):** `node tools/mcp/stdio.mjs`, or `docker build -t ten-research-mcp . && docker run -i --rm ten-research-mcp`
- **Client config example:** `{"mcpServers": {"the-economic-node": {"command": "node", "args": ["tools/mcp/stdio.mjs"]}}}`

Setup steps for Claude and ChatGPT: [theeconomicnode.com/ai/](https://theeconomicnode.com/ai/). Details: [`tools/mcp/README.md`](tools/mcp/README.md).

Studies publish only aggregate measurements from the public Bitcoin ledger. Nothing here identifies people, companies or addresses.

Licence: research text and charts CC BY 4.0, code MIT ([`LICENSE`](LICENSE)), datasets CC0 1.0. See [`LICENSING.md`](LICENSING.md).
