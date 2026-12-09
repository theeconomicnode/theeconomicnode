# The Economic Node: runbook

How to run, publish, correct and hand over the site and its research. Written so another competent operator could take over. Grown step by step as each piece is set up (#92). Last updated December 9, 2026.

## What lives where

| Thing | Where | Owner |
|---|---|---|
| Website source, study packages, tools | GitHub repository (pending: account under review) | Founder's GitHub account |
| Live website | GitHub Pages at theeconomicnode.com | Founder |
| Domain | Namecheap (WHOIS privacy, auto-renew, registrar lock on) | Founder |
| Governing documents | Claude Doc "The Economic Node"; mirrored monthly to the repository as markdown | Founder |
| Full node and scans | Founder's PC; scans run in the non-admin `research` account with a read-only RPC login | Founder |
| Review API key | Founder's PC only, `~/.config/openai/key` | Founder |
| DOIs | Zenodo, linked to the GitHub repository (pending) | Founder |

Institutional assets (brand, domain, code, methods, archive) belong to The Economic Node, not to any personal wallet, node or account. The node's location and machine details are never published.

## Build the site

```
python3 build.py --check
```
Writes `dist/`, then checks internal links, required files and private paths. Settings in `site.json`; pending settings are printed after the check.

## Publish a study

1. The study passes every gate (decision log in the Record tab).
2. Its package is complete in `studies/<slug>/` (see `tools/STUDY-PACKAGE.md`).
3. `python3 tools/release_check.py studies/<slug>` passes.
4. In `studies.json`, set `published: true` and fill version, date, finding type and summary.
5. `python3 build.py --check` passes.
6. Claude opens a pull request; the founder approves it. Approval publishes.
7. Mint the Zenodo DOI for the release and add it to `study.json` and the page.

## Correct a published study

Never edit a published finding in place. Publish a new version with a dated note of what changed and why; keep the old version at its own URL; add an entry to `corrections` in `studies.json`; record it in the Record tab.

## First-time setup still to do

1. GitHub account reinstated → create the repository → Claude pushes the site.
2. GitHub Pages: deploy from the `dist/` output (a GitHub Action builds it on each merge).
3. Namecheap DNS for theeconomicnode.com: A records `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; CNAME `www` → `<github-username>.github.io`. Then tick "Enforce HTTPS" in the repository's Pages settings.
4. Email forwarding on the domain → set `contact_email` in `site.json`.
5. Zenodo linked to the repository.
6. Founder confirms the licence (provisional CC BY 4.0 / MIT) and the AI-assistance statement on About.
7. Search Console and Bing Webmaster: verify the domain and submit `sitemap.xml` once.

## Distribution (social posts)

Posts go to Bluesky, Mastodon, Nostr and (if paid for) X from `distribution/queue/`. Rules: `distribution/PLAYBOOK.md`. Account and key setup: `distribution/SETUP.md`.

- An agent opens a pull request with a batch of posts; the founder merges it; merging is the approval.
- `.github/workflows/distribution-publish.yml` runs every 30 minutes and on each merge. It sends due posts that arrived through a pull request merged by someone in `DISTRIBUTION_APPROVERS`, once per platform, and records each send on the `distribution-log` branch.
- Keys are secrets in the `distribution` GitHub environment, restricted to `main`. Master switch: the `DISTRIBUTION_ENABLED` variable; set it to `false` to stop all posting.
- A failed run emails the repository owner. A thread that failed part-way is recorded as `partial` and never re-sent automatically.
- Scheduled workflows in a public repository pause after 60 days without commits; any merge restarts them.

## Accounts and security

- Payments, passwords and sign-ins stay with the founder. Two-factor authentication on GitHub, Namecheap, Zenodo and OpenAI.
- Never commit keys, cookies, the RPC login file, machine paths or usernames. The release check and `build.py --check` look for them.
- Backups (#96): encrypted, versioned, off-machine copies of the repository, scripts and scan outputs. Secrets are never in backups.

## Recovery notes for the research PC

- Default kernel pinned to 7.3.7 on December 9, 2026, while testing whether 7.3.8 caused hard freezes. Check with `uname -r`; a Fedora update may change the default.
- `/etc/sysctl.d/90-lockup-reboot.conf` makes the PC reboot itself 10 seconds after a detected kernel hang.
- Scans are restartable: finished batches are kept, so after a crash, rerun the same command.
