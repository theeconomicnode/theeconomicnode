# The Economic Node

Independent research into Bitcoin as an economic system. Source for [theeconomicnode.com](https://theeconomicnode.com): the website, each study's data and code, and the tools that check them before publication.

- `python3 build.py --check` builds the site into `dist/` and checks links, required files and private paths.
- `python3 tools/release_check.py studies/<slug>` is the gate every study must pass before publication.
- `RUNBOOK.md` explains how to publish, correct and hand over the site.
- `AGENTS.md` holds the rules for AI agents and people working in this repository.

Studies publish only aggregate measurements from the public Bitcoin ledger. Nothing here identifies people, companies or addresses.

Licence: research text and charts CC BY 4.0, code MIT ([`LICENSE`](LICENSE)), datasets CC0 1.0. See [`LICENSING.md`](LICENSING.md).
