# The Economic Node: runbook

How to run, publish, correct and hand over the site and its research. Written so another competent operator could take over. Grown step by step as each piece is set up (#92). Last updated January 1, 2027.

## What lives where

| Thing | Where | Owner |
|---|---|---|
| Website source, study packages, tools | GitHub repository in the theeconomicnode organisation (public), plus a private research repository and off-GitHub bundles of all repositories | Founder's GitHub account |
| Live website | GitHub Pages at theeconomicnode.com | Founder |
| Domain | Namecheap (WHOIS privacy, auto-renew, registrar lock on) | Founder |
| Governing documents | Claude Doc "The Economic Node"; mirrored monthly to the repository as markdown | Founder |
| Full node and scans | Founder's PC; scans run in the non-admin `research` account with a read-only RPC login | Founder |
| Review API key | Founder's PC only, `~/.config/openai/key` | Founder |
| Translation review key | GitHub secret `OPENAI_TRANSLATION_KEY`: a separate OpenAI project key with a hard monthly budget, used only by `.github/workflows/translation-review.yml` | Founder |
| DOIs | Zenodo, deposited through its API with a token (SETUP.md section 17). Zenodo's GitHub integration stays switched Off for this repository: it would archive every release, podcast audio included (December 12, 2026; `distribution/zenodo-github.json`) | Founder |

Institutional assets (brand, domain, code, methods, archive) belong to The Economic Node, not to any personal wallet, node or account. The node's location and machine details are never published.

## Build the site

Type: Source Serif 4 (headings) and Inter (body), self-hosted in `static/fonts/` (SIL Open Font License); no third-party font service. `tools/cards/card.py` uses the same files, so social cards match the site.

```
python3 build.py --check
```
Writes `dist/`, then checks internal links, required files and private paths. Settings in `site.json`; pending settings are printed after the check.

## Publish a study

1. The study passes every gate (decision log in the Record tab).
2. Its package is complete in `studies/<slug>/` (see `tools/STUDY-PACKAGE.md`), including `key_chart` (the register thumbnail) and a `freshness` block. Every chart in `study.json` `charts` names its `figure` (the id of its `<figure>` on the page): reuse features go next to the content they belong to, so build.py puts "Embed this chart" under each chart and a "Use this study" bar (cite, data, reuse package) at the top; there is no central embed section at the end of the page; the release check and `build.py --check` fail a reusable chart without its link. Bring its data to the last complete week with `python3 tools/freshness/check.py --research <research checkout> --apply studies/<slug>`.
3. `python3 tools/zenodo_meta.py studies/<slug>` writes its deposit metadata; then `python3 tools/release_check.py studies/<slug>` passes (it includes the byte-for-byte rebuild and the metadata check).
   Then sign the package last, after every other change to its files: dispatch `sign-release.yml` on main with the branch and slug (see "Signed releases" below); the release check fails a stale signature.
4. In `studies.json`, set `published: true` and fill version, date, finding type and summary.
5. Translations are not part of this pull request. A scheduled task translates each newly published page into every translation language (ten since Dec 16, 2026) the next day and opens one pull request for it (`translations/README.md`).
6. `python3 tools/distribute/repro_notebook.py write` (the study's "reproduce" notebook in `notebooks/`, also pushed to Kaggle by the dataset mirror workflow), then `python3 build.py --check` passes.
7. Claude opens a pull request; the founder approves it. Approval publishes the study. `tools/distribute/package.py` (run in that pull request) also makes the study's narration: podcast episode (whole article), narrated video (page top), transcript and subtitles (`tools/media/make_media.py`; the `media.yml` workflow does it if the agent couldn't). The merge publishes them with the study.
8. Automatic since December 10, 2026: the workflow `distribution-zenodo.yml` (`tools/distribute/zenodo_deposit.py`) deposits each newly published study on Zenodo and opens a pull request writing its DOI back; an agent signs the study again (`sign-release.yml` on that branch, because the DOI changes `study.json`) and merges it once `release_check.py` and `build.py --check` pass (a pull request opened by the workflow token starts no other workflow, so run them on the branch). If the workflow could not open the pull request it opens an `escalation` issue naming the branch. The weekly indexing check reports any study still without a DOI 7 days after publication. Release check 28 fails, and the daily audit lists the study, once a live study has gone 2 days without a DOI (founder decision, December 15, 2026: a DOI on every release); the fix is to dispatch `distribution-zenodo.yml` with `dry_run` false and merge its pull request. Until December 15, 2026 the workflow's job condition read `ZENODO_ENABLED` before the `distribution` environment loaded, so pushes and the daily retry were skipped and only hand-dispatched runs deposited (#20 went live without a DOI). What the workflow does, and what was done by hand before: deposit the study package on Zenodo with the metadata in `studies/<slug>/zenodo.json` (the deposit standard; creator "The Economic Node", never a person), add the DOI and concept DOI to `study.json`, regenerate with `tools/zenodo_meta.py` and open a small follow-up pull request. The repository-level `.zenodo.json` covers archives of the whole repository, not individual studies. Since December 24, 2026 the deposit also covers a new version that still carries the earlier version's DOI in `study.json` (it compares the version Zenodo holds for that DOI), and the DOI pull request moves the old DOI into `supersedes`. Since December 28, 2026 the write-back also regenerates the deposit metadata of every study that cites a changed DOI; the pull request or issue lists every study to sign again. Merge it only after the trust check passes on the signed commit. OpenAlex folds all versions under the concept DOI and keeps the first version's title, so the weekly check notes, and does not fail on, an old title there. Its DOIs flow on to DataCite, OpenAIRE, OpenAlex and Google Scholar without further steps. `CITATION.cff` gives GitHub's "Cite this repository" box the same author.

## Signed releases

Founder decision, December 13, 2026: every study package carries `SHA256SUMS` (each file's SHA-256) and `SHA256SUMS.sig` (an OpenSSH Ed25519 signature, namespace `file`, principal `theeconomicnode.com`), so anyone can check a file came from us (`/verify/`). The public key is `static/allowed_signers` and `static/signing-key.pub`; retired keys are in `static/retired_signers`, so copies signed before a rotation (for example on Zenodo) stay checkable.

Where the key lives (security audit, founder approval, December 19, 2026): only as the secret `RELEASE_SIGNING_KEY` of the GitHub environment `release-signing`, which deploys from main only. No agent session, project file or repository holds it. The founder made it on his PC and put it there himself (SETUP.md, "Release signing key"). Until then it was an unencrypted file in the project's file store, readable by every session; that file is deleted once the rotation below has merged.

- **Sign:** dispatch `sign-release.yml` on main with `branch` = the pull request branch and `studies` = the slugs (or `all`): `gh api -X POST repos/theeconomicnode/theeconomicnode/actions/workflows/sign-release.yml/dispatches -f ref=main -f "inputs[branch]=<branch>" -f "inputs[studies]=<slug>"`. It signs with main's `tools/sign.py` (never code from the branch), commits to the branch and starts the privacy and trust checks there. Pull the branch before your next push. After a rotation has merged, merge main into any open branch before signing it.
- **Check:** `python3 tools/sign.py verify studies/<slug>`.
- Any pull request that changes a signed package (a correction, the DOI write-back in step 8, a regenerated `zenodo.json`) signs it again before merging; until then `build.py` leaves the stale list and signature off the site and `release_check.py` fails.
- **Replace the key:** the founder runs the SETUP.md paste again (a new key into the secret), then an agent dispatches `sign-release.yml` with `rotate` on. It writes the new public key into `static/allowed_signers`, `signing-key.pub` and the fingerprint on `content/verify.html`, moves the old one to `static/retired_signers`, signs every live study again and opens the pull request. The agent adds a dated note to `/verify/` and the corrections page, then merges it once checks pass.

## Protocol ledger

`protocol-ledger/` is the public, append-only list of frozen protocols: SHA-256, OpenTimestamps proof and dates only, never titles or status (decision #82). A hash is added only after its proof has been upgraded with `ots upgrade` and carries a Bitcoin attestation; CI (`.github/workflows/trust-checks.yml`) verifies every proof against two public block explorers, on each change and weekly, and rejects edits to existing rows. Add an entry with `python3 tools/ledger_check.py add <proof.ots> --submitted <UTC time>`. Rules and how to match an entry to a published study: `protocol-ledger/README.md`.

## Weekly freshness check

Every Tuesday a scheduled run reruns each published study's frozen code on the newest weekly refresh and compares the headline numbers with the protocol's tolerances (`tools/freshness/README.md`). Nothing on the site changes. If a study moves beyond tolerance, the run opens a pull request in the research repository with the report (`gates/freshness/<date>.md`) and notifies the founder that the study may need reassessment. Run it by hand: `python3 tools/freshness/check.py --research <research checkout> --report report.md`.

## Correct a published study

Never edit a published finding in place. Publish a new version with a dated note of what changed and why; keep the old version at its own URL; add an entry to `corrections` in `studies.json`; record it in the Record tab.

## First-time setup (all done; kept for a rebuild)

1. ~~GitHub account reinstated → create the repository → Claude pushes the site.~~ Done December 2026.
2. ~~GitHub Pages: deploy from the `dist/` output (a GitHub Action builds it on each merge).~~ Done.
3. Done (kept for a rebuild; HTTPS enforced December 10, 2026). Namecheap DNS for theeconomicnode.com: A records `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`; CNAME `www` → `<github-username>.github.io`. Then tick "Enforce HTTPS" in the repository's Pages settings.
4. ~~Email forwarding on the domain → set `contact_email` in `site.json`.~~ Done Dec 9, 2026: research@theeconomicnode.com, shown on /contact/ and the challenge page.
5. ~~Zenodo linked to the repository.~~ Replaced December 12, 2026: DOIs come from the Zenodo API (SETUP.md section 17); the GitHub integration is switched Off (SETUP.md section 9).
6. ~~Founder confirms the licence and the AI-assistance statement on About.~~ Done Dec 9, 2026: CC BY 4.0 text and charts, MIT code, CC0 datasets (`LICENSING.md`).
7. Done (kept for a rebuild). Search Console and Bing Webmaster: verify the domain and submit `sitemap.xml` once (steps below).

## Search engines (one-time setup)

Done by the founder; sign-ins stay with the founder. Verification by DNS covers every version of the site (http, https, www) and works before HTTPS is enforced; submit the sitemap once the site loads at https://theeconomicnode.com.

**Google Search Console**
1. Open https://search.google.com/search-console, sign in, and choose **Add property**.
2. Pick **Domain** (left box), type `theeconomicnode.com`, and press **Continue**. Google shows a TXT record starting `google-site-verification=`. Copy it and leave the tab open.
3. In Namecheap: **Domain List** → **Manage** next to theeconomicnode.com → **Advanced DNS** → **Add New Record** → **TXT Record**. Host `@`, Value: paste the record, TTL Automatic. Save with the green tick. Keep any existing TXT records (email forwarding adds one).
4. Back in Search Console press **Verify**. If it fails, wait an hour and press it again; it can take up to a day.
5. Once verified: **Sitemaps** (left menu) → enter `sitemap.xml` → **Submit**. "Couldn't fetch" just after submitting is normal; check again the next day.

**Bing Webmaster Tools** (also feeds DuckDuckGo, Ecosia and others that use Bing's index)
1. After Google verifies, open https://www.bing.com/webmasters and sign in.
2. Choose **Import** under "Import your sites from GSC", allow access, tick theeconomicnode.com and press **Import**. This verifies the site and copies the sitemap; nothing else to do.
3. Without Google: **Add a site manually** → `https://theeconomicnode.com/` → choose **DNS** verification → add the CNAME record Bing shows in Namecheap's Advanced DNS → **Verify**, then **Sitemaps** → **Submit sitemap** → `https://theeconomicnode.com/sitemap.xml`.

The sitemap and `robots.txt` are generated by `build.py` on each deploy, so new pages are picked up without resubmitting.

**IndexNow (automatic, nothing to do).** After each deploy, `tools/indexnow.py` compares every page in the sitemap with the live site and submits the new or edited ones to IndexNow, which Bing (and through it DuckDuckGo and Ecosia), Yandex and others use to recrawl within hours. The key in `site.json` (`indexnow_key`) is public by design; `build.py` publishes it as `/<key>.txt` to prove ownership. Google does not use IndexNow and relies on the sitemap.

## Methods notes

A separate publication category (founder decision, Dec 9, 2026): short explanations and demonstrations of how we work. They are not research, are never labelled as findings, and do not count toward the eight research outputs that gate directory submissions.

- **Scope.** Every note is Bitcoin-oriented and inside the Charter: how we study Bitcoin as an economic system (full-node data, Bitcoin Core features, BIPs, measurement, pre-registration, review, reproduction, the AI tooling we use for it). Never other chains, never specific companies or products, never promotion.
- **Source.** Drafted by an agent from material that is already public (published pages, the public repository, published protocols and reviews) and fact-checked line by line against those files. Nothing about studies in progress, scan progress or provisional numbers.
- **Honesty.** Say what has been implemented and what has not yet been demonstrated. A note about a process waits until that process has actually run end to end (the AI-reviewer note waits for a genuine cross-model run).
- **Demonstrations** carry real, small, reproducible material: a dataset, code or a worked example in the repository, never a hypothetical.
- **Reviewer material** is published with enough context to make the criticism intelligible, after checking it for credentials, confidential information and operational details.
- **Files.** `content/methods-notes/<slug>.html` with `"kind": "methods-note"` and `"date"` in its header, path `/methods/notes/<slug>/`. `build.py` lists notes on the Methods page and adds them to the feed and `llms.txt`.
- **Approval.** An HTML preview in chat; the founder's "approve" (or "approve with corrections", once applied) publishes it, and an agent merges the pull request. No release slot and no schedule.
- **Reference only (founder decision, December 12, 2026).** Methods notes live on the site for reference: no social posts, no email digest, no narration, podcast episode or video. `narration.py` and `digest.py` leave them out.
- **Order and series (December 12, 2026).** Process notes first, then one note per reuse feature (citations, data, AI handoff, chart embeds, reproduction), each showing how to make the most of that feature on a real study and leading with the most open-source, portable tool before any proprietary one. The two series share the one type, Methods note, and are listed under "How we work" and "Using our research" on the Methods page and in the register. A guide sets `"series":"use"` in its header, which also gives it the label "a guide to reusing our research, not an empirical finding"; every other note is a process note. The series is judged complete (founder, December 12, 2026): add a note only when a real gap appears.
- **Backlog.** Kept in the project's research files (methods-notes backlog). It is also a source for the article idea-generation step when research ideas run out; an idea taken from it still goes through the challenge note like any other.

## Podcast and narrated video

Each published page is read aloud by a free, disclosed AI voice; see `distribution/PLAYBOOK.md` 12c. The podcast episode reads the whole article; the narrated YouTube video reads only the page top (title, "The finding in one sentence", "In 30 seconds", "What it means"; about 3 minutes; founder, Dec 13, 2026).
- `python3 tools/media/make_media.py list`: which pages have current, stale or missing narrations.
- A pull request narrates only the pages it changes: already published pages as before, and (Dec 21, 2026, podcast and page go live together) a release's new page once its study is signed, so the audio, video and Listen line are ready at release; `make_media.py ready <slug>` is the release-day gate and `distribution/media-hold.json` pauses a page. A failed render never blocks the pull request (`media.yml`, Dec 12, 2026). On main, the catch-up job (daily 07:17 UTC, after merges that touch pages, or by hand from the Actions tab) narrates every missing or stale page and lands the text files on main itself once `make_media.py check`, `build.py --check` and the privacy check pass (`tools/land_on_main.sh`, Dec 18, 2026), then starts the deploy that publishes the audio and video. Only if a check fails does it push a `narration/catch-up-*` branch and open an escalation issue for an agent. The Zenodo DOI write-back still needs an agent: it changes signed packages, and the signing key is not available to Actions.
- `python3 tools/media/narration.py script <slug>`: the exact text a page would be read as in the podcast (check this when a page has tables or code; mark screen-only passages `data-audio="skip"`); add `--top` for the video's page-top script.
- After a catch-up remakes a study's video, update its queued narrated post (`distribution/queue/*-narrated/post.toml`) to the new release and sha256 from `episode.json` (`assets`, `video`), with the description, title and alt from `package.py` `narrated_video_text`.
- `pip install -r tools/media/requirements.txt`, then `python3 tools/media/make_media.py make <slug>`: narrate, render, upload to a draft release (`--no-upload` keeps the files in `media/<id>/` for a preview).
- The site deploy publishes merged drafts (`make_media.py publish`); a missing or mismatched release leaves that episode out of the feed with a warning, never blocks the site.
- Feed: `/podcast/feed.xml`. Cover: `static/podcast/cover.jpg`, from `make_media.py cover`.

## Distribution (social posts)

Posts go to Bluesky, Nostr and X (Mastodon supported, switched off) from `distribution/queue/`. Ranked channel plan, including scholarly indexes and resource lists: `distribution/CHANNELS.md`. Rules: `distribution/PLAYBOOK.md`. Account and key setup: `distribution/SETUP.md`.

- An agent opens a pull request with a batch of posts and merges it itself once the outside review shows no open critical finding and every check passes (founder decision, December 10, 2026; PLAYBOOK section 2). Posts inside a study's pull request wait for the founder's "approve" on its preview.
- `.github/workflows/distribution-publish.yml` runs every 30 minutes and on each merge. It sends due posts that arrived through a pull request merged by someone in `DISTRIBUTION_APPROVERS`, once per platform, and records each send on the `distribution-log` branch.
- Keys are secrets in the `distribution` GitHub environment, restricted to `main`. Master switch: the `DISTRIBUTION_ENABLED` variable; set it to `false` to stop all posting.
- `.github/workflows/distribution-metrics.yml` runs on Mondays and writes public engagement counts to `metrics/REPORT.md` on `distribution-log`. Visits per post are on the public GoatCounter dashboard (Campaigns), once `goatcounter` is set in `site.json`.
- A failed run emails the repository owner. A thread that failed part-way is recorded as `partial` and never re-sent automatically.
- Scheduled workflows in a public repository pause after 60 days without commits; any merge restarts them.

## Deferred work and its triggers

Work the founder deferred until the archive is big enough is raised automatically, so nobody has to remember it. The weekly monitor (`.github/workflows/monitor-weekly.yml`) runs `tools/monitor/milestones.py`, which opens one GitHub issue per milestone when it is reached, once.

| Milestone | Trigger | What the issue asks for |
|---|---|---|
| `reading-paths` (founder decision, December 10, 2026) | 8 published studies (the same gate as directory submissions) | Reader "reading paths": an organisation of all published work by the reader's question, shown on study pages and the research register, built from `study.json` `related` links and the research catalogue. Never framed as "what we know" or "established findings" (economics is not settled science); a path may note where a finding changed, where results remain uncertain, and what the chain cannot show, in the studies' own words. No list of questions under investigation, no new claims. The reading paths page becomes the site's "Start here" page. |
| `research-challenge` (founder decisions, December 10 and 11, 2026) | 8 published studies | One open question from a published study's "what comes next", posted on the existing challenge page for readers to investigate with our public data and code. Not paid, not a bounty; contributions enter the record only through our normal review. The founder approves the question with the page preview. Structured intake: the Challenge issue template's types (failed or successful replication, alternative calculation, objection, conflicting dataset, interpretation, extension, error) feed a review queue that never alters the record automatically; outcomes go to `external.json` and, if a study changes, a new version with a revision-log and corrections entry. |
| `annual-synthesis` (founder decision, December 10, 2026) | From December 1, 2027, then every year (first one due January 2028) | Draft the annual synthesis of the year's published studies (see "Annual synthesis" below). |

| `podcast-outreach` (founder decision, December 10, 2026) | 8 published studies, then a new issue every 182 days | Prepare one podcast outreach campaign for the founder to approve (see "Podcast outreach" below). |

| `mcp-server` (founder decision, December 10, 2026) | 8 published studies | A read-only MCP server over published studies, datasets and citations, built from the static catalogue and data API; every answer returns the source URL, version and citation and quotes published text. No interpretations, no unpublished material, no tracking. Hosting proposed for the founder to decide. |
| `timely-commentary` (founder decision, December 10, 2026) | 8 published studies | Switch on the weekly timely-commentary watch (no calendar of predictable moments, founder, December 26, 2026; see "Timely research commentary" below). |

| `list-submissions` (founder decisions, December 9, 2026) | 8 published studies | Re-check the verified lists in `distribution/targets.toml`, prepare the first submissions, and ask the founder in one message for the three one-time steps: record the standing decision (CHANNELS.md) in the decision log, create the bot account (SETUP.md section 10), and set `SUBMISSIONS_ENABLED` and `ATTRIBUTION_REQUESTS_ENABLED`. |
| `glossary` (founder decision, December 9, 2026) | 8 published studies | One `/glossary/` page of the terms our published work uses, economic meaning first, built only from published definitions, linked from study pages. |
| `measures-glossary` (founder decision, December 12, 2026) | 8 published studies, and only if enough mature measures exist | A citable, versioned `/measures/` page of TEN operational definitions built from `measures.json` (id, definition, calculation rules, data needs, limitations, originating study, version history), with its own version number, citation block and Zenodo DOI. Labelled as TEN's operational definitions, not universal ones. |
| `people-list` (founder decision, December 9, 2026) | 8 published studies | The private people-and-communities list in the research repository (`outreach/people/`), used only by automated channels (follow candidates, podcast show matching). No outreach emails or relationship tracking. |
| `research-map` (founder decisions, December 10, 2026) | 20 published studies | One paste-ready Hacker News submission for the founder to post by hand |
| `syndication-outreach` (founder decision, December 16, 2026) | 25 published studies (moved from 8) | Refresh the private syndication shortlist (`outreach/syndication/` in the research repository) and draft one batch of pitches offering republication of our CC BY text and charts with credit and a link. Organisations and public outlets only, no one selling a Bitcoin product; sent as The Economic Node only, after the founder approves the batch. |
| `mempool-data-request` (founder decision, December 11, 2026) | 25 published studies (again at 50, `mempool-data-request-50`, if still needed) | Draft, for the founder's approval, a request to mempool.space for its historical mempool and fee-queue data, free in return for attribution and promotion in a study. No own mempool collector; nothing is sent without his approval. |

Add a milestone to `MILESTONES` in that file, with its decision date, when the founder defers something to a count. A milestone with `repeat_days` is raised again that many days after its last issue was opened.

## Outside loop: reader questions, outside use, dependencies, lineage

Founder decisions, December 11, 2026. Records and identifiers now; the outside network grows as people use the work.

- **Suggest a research question.** Removed from study pages on December 12, 2026 (founder: the page is busy enough). Questions that still arrive, by GitHub issue form (`reader-question` label) or email. It is research discovery, not a support channel: no promise to answer. The weekly discovery run (`tools/discovery/collect.py`, source `reader`) saves the question text only, scrubbed of people, to the private discovery store; triage files it into the idea intake with origin `reader_question`, and it passes the normal research gates. Emailed questions reach the founder's inbox; they enter the intake only if he forwards them to a thread.
- **Outside use of our research** (`external.json`). The external reuse and replication register: one entry per piece of outside work, read before it is added, with kind (replication, failed replication, data use, measure use, extension, challenge, contradiction, correction, citation) and evidence level (independent analysis > reuse > reference). Downloads and views never go in; they stay aggregate counts in the monthly impact report. The monthly report lists new candidates (citations, classified reuse, referencing repositories) under "Candidates to read before adding to the register"; the monthly literature watch reads them, adds verified entries, files the questions they raise into the idea intake (origin `external_replication` or `contradiction`) and sends challenges and contradictory findings to the literature watch log. Verified entries show under "Outside use of this study" in the study's materials layer and in `/research/relations.json`. `build.py --check` validates the register.
- **Dependencies.** `study.json` `depends_on` [{kind: measure | dataset | finding, id, study, note}] plus every measure in `measures` (its source is `measures.json` `introduced_by`). `/research/relations.json` carries `uses_measure` / `uses_dataset` / `uses_finding` edges and, per study, `used_by` (later studies that build on it), which marks foundational research. Release check 21 warns when `depends_on` is missing.
- **Measure registry.** Each `measures.json` version carries `formula` and `denominator` (hashed in `spec_sha256`: they change only with a new version); each measure carries `introduced_by`, `coverage`, `limitations`, `sensitivities` and `alternatives`. `/methods/measures/` shows them with the studies that use each measure.
- **Question lineage.** Every next question and connection carries `origin` {type, ref, note}, type from `site.json` `question_origins` (unexpected finding, contradiction, reused dataset, external replication, measurement limit, several studies, reader question, public question, literature, founder). Connections default to several studies. `relations.json` `questions` lists each with its origin and the later studies that took it up. The idea intake records the same origin types.
- **Monthly report.** "Three loops" (internal, external, infrastructure) follows the guiding questions; "Outside use of our research" closes the report.

## RePEc

RePEc (IDEAS, EconPapers) is the index economists search (CHANNELS.md, row 3). `tools/repec.py` builds our archive into the site at `/RePEc/<code>/` on every deploy: an archive template, one series (studies), one template per published study, and a plain file listing in each folder (GitHub Pages has no directory browsing). Methods notes are left out. The author is "The Economic Node", never a person. A new publication is indexed on its own at RePEc's next harvest; nothing is sent per study.

**Status (December 29, 2026):** RePEc assigned the code `hzw` (handle RePEc:hzw) and `site.json` `repec.archive_code` is set. Directory: https://theeconomicnode.com/RePEc/hzw/ (archive template, series template, `wpaper/` with one template per published study, an index.html in every folder). Remaining: the founder sends the one-line reply with that URL; then step 4.

**Switching it on (once):**
1. The founder sends the email below from research@theeconomicnode.com. RePEc archives are for institutions, and they assign the three-letter code.
2. When RePEc replies with the code, an agent sets `site.json` `repec.archive_code` to it in an ordinary pull request and merges it (the files go live with the next deploy).
3. The agent drafts the one-line confirmation reply ("Our templates are live at https://theeconomicnode.com/RePEc/<code>/") for the founder to send.
4. Once RePEc lists the series, add its IDEAS link to `llms.txt` and the research register.

Preview without a code: `python3 tools/repec.py --code xxx --out /tmp/repec`.

**Registration email** (to repec@repec.org; if it bounces, use an address from the foot of repec.org):

> Subject: New RePEc archive request: The Economic Node
>
> Hello,
>
> We would like to register a RePEc archive for The Economic Node (https://theeconomicnode.com), an independent research project publishing empirical studies on Bitcoin as an economic system. Each study is tested against a timestamped, pre-registered protocol and published with its data (CC0) and code (MIT). Our register is at https://theeconomicnode.com/research/.
>
> We will maintain one working paper series of studies, served as ReDIF templates from our own site at https://theeconomicnode.com/RePEc/<code>/ with a file listing in each folder. If the code "ten" is free we would be glad to have it; otherwise any code you assign is fine.
>
> Maintainer: The Economic Node research team, research@theeconomicnode.com
>
> Thank you,
> The Economic Node research team

## Annual synthesis

Once a year, starting January 2028 after a full year of archive and data (founder decision, December 10, 2026), one publication brings together what the year's published studies found about Bitcoin as an economic system: denomination, transaction behaviour, saving and holding, block space and change over time. It quotes the studies' own published findings and versions, keeps each one's "what this does not show", separates any outside evidence, and ends with the questions that remain and what the chain cannot observe. It makes no new empirical claim and is not presented as a settled "state of knowledge". It is a publication: HTML preview, merged only after the founder's "approve". The weekly monitor opens the task each December 1.

The synthesis is not a list of articles. It has four sections (founder decision, December 10, 2026): what we changed our mind about, what was replicated or challenged, where studies contradict, and how the state of evidence changed. An empty section says so; no connection or change of mind is forced.

## AI answer engines

AI-search discoverability is part of the ongoing technical strategy (founder decisions, December 10 and 12, 2026: TEN should be a primary source AI tools retrieve and cite accurately; no SEO tactics, no AI-bait content, no change to article wording). Machine-readable layer: robots.txt (AI crawlers named and allowed), llms.txt, llms-full.txt (every published finding with its evidence label, status, limitations and measure definitions, built from the facts files), the research catalogue, JSON Feed, study JSON-LD, /data/<study>/facts.json and reuse packages. Each study.json finding carries `basis` {evidence: confirmatory | exploratory | interpretive, test} so AI tools can keep tested and exploratory evidence apart (tools/STUDY-PACKAGE.md). The monthly monitor (`tools/monitor/ai_answers.py`) asks the fixed question set in `tools/monitor/ai_questions.json` (append-only; never names us; add one to three questions in each study's publication pull request, release check warns otherwise) in two modes reported apart: AI search and research assistants (web search on) and models answering from memory. It scores cited, named, right study, and, only when we are cited or named, a model grade against the study's facts file: accurate, confirmatory and exploratory kept apart, our definitions used, other research cited, invented or misattributed claims. Headline: accurate citations out of study questions. Every flagged answer is listed for a person to check. OpenAI runs on the capped translation key (answers and grading); Claude and Perplexity run only if ANTHROPIC_API_KEY or PERPLEXITY_API_KEY are added (optional, founder's choice). It starts after the first publication, is informational and never fails the run. Report: `monitor/ai-answers/<date>.md` on the distribution-log branch.

## Timely research commentary

Dormant until 8 studies are published (founder decision, December 10, 2026). Then a weekly agent run looks for events or widely shared claims that make our published findings relevant (fee spikes, policy changes, stablecoin moves, claims about bitcoin's use as money), checks the research catalogue for findings that genuinely bear on them, and drafts a short commentary that links the study.

- **No calendar of predictable moments** (founder, December 26, 2026: "Run it without the calendar"). The watch reacts only to events and claims in the news that week; a predictable date appears only if it is in the news. `distribution/calendar.toml` is not built. Procedure: the private research repository's `process/timely-commentary-watch.md`; weekly scheduled run.
- **Not a news feed.** Most weeks there is nothing to write, and a quiet week is never a reason to publish. A commentary exists only when a published finding says something specific about the event or claim.
- **Says only what the research says.** It quotes published findings, keeps each one's "what this does not show" line, states plainly what our data cannot say about the event, and makes no new empirical claim and no price talk. It addresses the claim, never the person or company behind it.
- **It is a publication.** Each commentary goes to the founder as an HTML preview and is merged only after the founder says "approve", and it uses a free weekly publication slot (four a week at most).
- **Site placement** is decided before the first one: the two publication types (study, methods note) are fixed today, so the agent proposes how commentaries appear, for the founder to decide.

## Podcast outreach

Dormant until 8 studies are published (founder decision, December 10, 2026; CHANNELS.md). The rules are code in `tools/outreach/podcasts.py`; the show database and the pitches live only in the private research repository, `outreach/podcasts/`, because they hold contact details.

- **When:** the first campaign when the weekly monitor opens the `podcast-outreach` issue, then twice a year. Between campaigns, after a genuinely strong finding, an off-cycle `priority` batch of at most five pitches may go to shows marked priority, proposed alongside that study's publication.
- **Who:** Bitcoin, economics, money, technology and personal-finance shows whose listeners are likely to become readers. Only contacts the show publishes itself, with the page they came from. A decline is final: the show's status becomes `declined` and it is never pitched again. A show is pitched at most once a year (priority shows: every 120 days).
- **What:** one pitch per show, at most 20 per campaign, each tied to one specific published study and a concrete conversation suited to that audience (for example: what the blockchain shows about how bitcoin is used, for a Bitcoin show; whether monetary behaviour can be observed in an open system, for an economics show). Offer an audio-only interview with The Economic Node. Write as "we", sign "The Economic Node research team", never a personal name or a founder; a person may speak on air for the project without being named, and an AI voice is never presented as a person.
- **Approval:** the agent opens ONE pull request in the research repository with the campaign and sends the founder its preview. Nothing is sent before the founder approves. `podcasts.py check` must pass.
- **Spacing:** `podcasts.py schedule` gives each pitch a send date: Tuesday to Thursday, one a day, at most three a week, and a campaign spreads over at least five weeks, so replies and recordings do not all land in the same week. Each pitch goes out singly on its date; no mass email.
- **Sending route:** not set up yet. The first campaign's pull request proposes one (for example, sending from research@theeconomicnode.com), which needs the founder's decision.

## Advisory and consulting engagements

Selected professional engagements (advisory, consulting, bespoke analysis) are contracted and delivered as The Economic Node, mostly in writing. Confidential, client-specific deliverables are allowed, on these conditions:

- Client work never gets early sight of unpublished findings, draft studies or confirmation data, and never shapes a frozen protocol, method, verdict or publication decision.
- Conflicts are disclosed by materiality, alongside the study they could affect (`disclosures` in `study.json`). An engagement with a client operating in an area a study covers counts as material.
- The same applies to any advisory or investment relationship of anyone involved in a study: if it is relevant to a published study's subject or market, it is disclosed by materiality alongside that study. Studies never name a client, so the disclosure describes the relationship and the market, not the client.
- Advisory covers strategy, positioning, ecosystem and market analysis, product and business-model economics, early-stage venture assessment and data-driven decisions. It does not include investment banking, fundraising, investment management or investment advice.
- Scope, confidentiality and conflicts are agreed in writing before work begins.
- The written engagement terms separate confidential client work from public research: they state which deliverables are confidential to the client and that everything in the public research programme stays outside the engagement.
- The terms also state that a client can never withhold, delay, edit or veto a public finding, including one that is unfavourable to the client or its market. An engagement that would require this is declined.
- The site describes the capability only: no service pages, packages, prices, testimonials, prominent calls to action, personal backgrounds or claims of expertise beyond published work. Inquiries go through the Contact page; there is no payment mechanism on the site.

## Accounts and security

- Payments, passwords and sign-ins stay with the founder. Two-factor authentication on GitHub, Namecheap, Zenodo and OpenAI.
- Never commit keys, cookies, the RPC login file, machine paths or usernames. The release check and `build.py --check` look for them.
- Backups (#96): encrypted, versioned, off-machine copies of the repository, scripts and scan outputs. Secrets are never in backups.

## Recovery notes for the research PC

- Default kernel pinned to 7.3.7 on December 9, 2026, while testing whether 7.3.8 caused hard freezes. Check with `uname -r`; a Fedora update may change the default.
- `/etc/sysctl.d/90-lockup-reboot.conf` makes the PC reboot itself 10 seconds after a detected kernel hang.
- Scans are restartable: finished batches are kept, so after a crash, rerun the same command.
