# The Economic Node

Independent research into Bitcoin as an economic system. This is the source for [theeconomicnode.com](https://theeconomicnode.com): the website, each study's data and code, and the tools that check them before we publish.

- `python3 build.py --check` builds the site into `dist/` and checks its links, required files and that nothing private slipped in.
- `python3 tools/release_check.py studies/<slug>` is the check every study must pass before we publish it.
- `RUNBOOK.md` explains how to publish, correct and hand over the site.
- `AGENTS.md` holds the rules for AI agents and people who work in this repository.

## MCP server: search and cite our research from an AI tool

This repository contains a read-only [Model Context Protocol](https://modelcontextprotocol.io) (MCP) server, in [`tools/mcp/`](tools/mcp/). It lets an AI tool look up our published Bitcoin economics research and cite it correctly. It returns studies with their findings, limits and evidence labels (confirmatory: tested against a rule written down before the test was run; exploratory: found while looking; interpretive: our reading), how each number is defined, open CC0 datasets, citations, and our reading list of outside research. It reads only the public website, needs no key or account, and keeps no records of what you ask on our side.

- **Code:** [`tools/mcp/worker.js`](tools/mcp/worker.js) (the server, its tools and what they return), [`tools/mcp/stdio.mjs`](tools/mcp/stdio.mjs) (stdio entry point), [`Dockerfile`](Dockerfile).
- **Implementation:** plain JavaScript (Node 22 or Cloudflare Workers) that implements the MCP JSON-RPC protocol directly, without an SDK. Protocol 2026-07-28 and the earlier versions 2025-11-25, 2025-06-18, 2025-03-26 and 2024-11-05. It is tested with the official MCP Python SDK (`tools/mcp/e2e.py`).
- **Tools (8):** `search_research`, `get_study`, `list_findings`, `get_measure`, `get_dataset`, `read_data`, `get_citation`, `search_research_index`. It offers no resources or prompts.
- **Connect (remote, Streamable HTTP, no key):** `https://ten-research-mcp.theeconomicnode.workers.dev/mcp`
- **Run locally (stdio):** `node tools/mcp/stdio.mjs`, or `docker build -t ten-research-mcp . && docker run -i --rm ten-research-mcp`
- **Client config example:** `{"mcpServers": {"the-economic-node": {"command": "node", "args": ["tools/mcp/stdio.mjs"]}}}`

How to set it up in Claude and ChatGPT: [theeconomicnode.com/ai/](https://theeconomicnode.com/ai/). Details: [`tools/mcp/README.md`](tools/mcp/README.md).

Our studies publish only totals and counts measured from the public Bitcoin ledger. Nothing here names a person, a company or an address.

License: research text and charts CC BY 4.0, code MIT ([`LICENSE`](LICENSE)), datasets CC0 1.0. See [`LICENSING.md`](LICENSING.md).
