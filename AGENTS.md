# Working in this repository (AI agents and people)

The Economic Node is an independent research project. This repository is its public record. Follow these rules exactly.

## Never
- Commit secrets: API keys, RPC passwords or cookie files, wallet data, `.scanner_rpc`.
- Commit machine details: home paths, usernames, IP addresses, the node's location, hardware or holdings.
- Publish anything that identifies a private individual, a private company or an address. Public companies may be named using their own public disclosures, but never linked to addresses they have not published themselves.
- Edit the governing documents (Charter, Methods, Operations) here; they are maintained by the founder and mirrored in as read-only markdown.
- Publish a study that has not passed every gate, or change a frozen protocol. Amendments are new, dated, timestamped files.
- Present a finding as stronger than its evidence, or call AI review "peer review".
- Post automatically to forums, give financial advice or make price predictions.
- Save private material here (founder rule, December 13, 2026). This repository is public; these are always saved only in the private research repository `theeconomicnode/research`: prices and the pricing or services guide; client, commissioned-work or enquiry records; the idea intake, Research ROI rankings, challenge notes, dossiers, gate files and unpublished study plans or drafts (a study's package arrives here only in the pull request that publishes it); plain-language explainers and briefs for the founder; outreach, podcast and follow lists; anything that identifies the founder or the node's location, IP, holdings or machine. Never link into the private repository from here. `python3 tools/privacy_check.py` enforces this on every pull request.
- Assume a GitHub merge is anonymous (privacy audit, December 13, 2026). Every merge done on GitHub (squash, merge commit or rebase) records the merging account's own email in this public history until that account turns on "Keep my email addresses private" (to do after the GitHub reinstatement). Commits made in a session stay authored by Claude's noreply address; never set a personal email in git config.
- Build new marketing automation (new channels, formats, generators, schedules or outreach tools) before 8 studies are published (founder rule, December 10, 2026). Fixes to what exists, and measurement, are allowed.

## Always
- Discover economic truths, not just measurements (founder, Dec 11, 2026): Bitcoin is the empirical environment for understanding human behaviour and economic organisation; metrics are instruments, never the objective. Every study answers: what are we trying to understand, what don't we understand, what evidence could reveal it, what each outcome would teach, and why it matters. Removal test: if the Bitcoin metric or chart were removed, an interesting economic question must remain, or it is analytics, not research. Never force a behavioural explanation where the evidence is mechanical; showing a pattern is mechanical is a discovery too.
- Use external data only under the external-data rule (founder, Dec 11, 2026): it must materially advance a Bitcoin-centred economic investigation and never displace Bitcoin as the subject; document its source, licence, transformations and evidential role; its terms must permit the intended use (if redistribution is not allowed, publish derived results only where the licence allows); label every material empirical claim as node data, proxy or external dataset. Entity-level presentation only where legally permitted and methodologically appropriate.
- Run `python3 build.py --check` before any commit that touches the site; it must pass.
- Run `python3 tools/release_check.py studies/<slug>` before marking a study published; it must pass.
- Sign every study package last, and again after any change to its files (founder decision, December 13, 2026): `python3 tools/sign.py sign studies/<slug> --key <signing key>`. The private key never goes into either repository (RUNBOOK.md, "Signed releases").
- Package studies exactly as `tools/STUDY-PACKAGE.md` describes.
- Correct published studies by publishing a new version; never edit a finding in place. Record it in `studies.json` corrections. A published chart or number never changes because newer data arrived: the freshness check only flags a study for reassessment.
- Work on a branch and open a pull request. The founder's approval of the pull request is the publication decision.
- Use precise terms: outputs, payments, transactions and entities are different things.
- Two publication types only: Study and Methods note (founder decision, December 12, 2026). The former "Research note" type was merged into Study; never label a page, post, card, feed entry or deposit a research note. Frozen protocols and review records that use the old word stay as they are.
- Translations (Spanish, Brazilian Portuguese, Simplified Chinese, Japanese, Korean) are made after a page is published, in their own pull request per page, never in the publication pull request: `translations/README.md`. The English is authoritative; at most 3 outside-review rounds per translation; never publish a translation by any route other than `build.py`, which only builds translations that pass the number check and the outside review. Finish every planned English edit before a page's translations start: after that, change a translated page's English only for a correction or an edit that cannot wait, grouped into one change, because each change restarts all five reviews (founder, Dec 11, 2026, to cut cost; `translations/README.md`).
- Merging (founder rule, Dec 10, 2026): agents may merge their own pull requests for site, tools, translations and fixes once every check passes. New studies are merged only after the founder says "approve" in chat on the HTML preview. Pull requests that only add or change distribution posts are merged by the agent once no critical outside-review finding is open and every check passes; major findings are warnings listed in the pull request (founder decision, December 10, 2026; PLAYBOOK section 2). Posts inside a study's pull request wait for the founder's "approve".
- Everything written for readers outside a study page (posts, video and podcast text, the digest, dataset cards, translations, profiles) follows the one-page voice guide `distribution/VOICE.md`, with the promise line "Understanding Bitcoin's economy, one finding at a time." beside the Charter tagline, never replacing it.
- Distribution posts follow `distribution/PLAYBOOK.md`: generated only from published work, queued in `distribution/queue/` in the pull request that publishes their source (for a study: first its content bank `distribution/bank/<slug>.toml` per PLAYBOOK section 7d, checked with `python3 tools/distribute/bank.py check`, then `python3 tools/distribute/package.py studies/<slug>`), and checked with `python3 tools/distribute/check.py --preview`. The founder's "approve" of that publication approves them, and later post-only pull requests are agent-merged (PLAYBOOK section 2); there is no recurring human step in distribution; never push posts straight to `main`.

## Commands
- Build and check the site: `python3 build.py --check`
- Privacy check of the public repository (runs on every pull request): `python3 tools/privacy_check.py`; test: `python3 -m unittest tools/test_privacy_check.py`
- Release-check a study: `python3 tools/release_check.py studies/<slug>`
- Sign or verify a study package: `python3 tools/sign.py sign studies/<slug> --key <signing key>`, `python3 tools/sign.py verify studies/<slug>`; test: `python3 -m unittest tools/test_sign.py`
- Rebuild every study's outputs and compare byte for byte: `python3 tools/rebuild_check.py`
- Cross-study consistency (a figure reused from a study on another study, a site page, a related/connections note, a post or an explainer must match its source; release check 26, blocks deploy): `python3 tools/consistency_check.py [--research <research checkout>]`; mark this page's own figure inside a sentence that links another study `data-ten-own`, and a reused figure outside such a sentence `data-ten-from="<slug>"`; test: `python3 -m unittest tools/test_consistency_check.py`
- Write a study's Zenodo metadata and CITATION.cff: `python3 tools/zenodo_meta.py studies/<slug>`
- Check the protocol ledger: `python3 tools/ledger_check.py` (CI adds `--online --base origin/main`); it is append-only
- Test these trust tools: `python3 -m unittest tools/test_trust.py`
- Weekly freshness check of published studies against newer data (never edits the site): `python3 tools/freshness/check.py --research <research checkout>`; tests: `python3 -m unittest tools/freshness/test_freshness.py`
- Check translations: `python3 tools/translate/translate.py check` (`--strict` also requires every translation reviewed)
- Check queued posts: `python3 tools/distribute/check.py --preview`
- Narrate published pages (podcast episode of the whole article, narrated video of the page top, subtitles, transcript): `python3 tools/media/make_media.py make --missing`; check: `python3 tools/media/make_media.py check`; test: `python3 -m unittest discover -s tools/media -p 'test_*.py'`
- Plan or render a study's two narrated YouTube Shorts: `python3 tools/media/shorts.py plan studies/<slug>` (package.py renders them)
- Preview next Monday's digest email: `python3 tools/distribute/digest.py --preview`
- Outside review of queued posts (runs in CI once a night, 11:07 PM New York; for a pull request that must merge sooner, dispatch `distribution-review.yml` with `inputs[branch]` once after the last edit, PLAYBOOK §7b): `python3 tools/distribute/review_posts.py --dry-run`
- Test the distribution and monitoring tools: `python3 -m unittest discover -s tools/distribute -p 'test_*.py'` and `python3 -m unittest discover -s tools/monitor -p 'test_*.py'`
- Automated following (Bluesky, Nostr) and the daily X list and audience report (PLAYBOOK 12d): `python3 tools/distribute/follows.py --store <research checkout>/follows --dry-run`, `python3 tools/distribute/audience.py daily --store <research checkout>/follows --dry-run`; settings `distribution/follows.toml`; everything that names an account lives only in the private research repo `follows/`
- Weekly research-question discovery (research tooling; questions and links are saved only in the private research repo `discovery/`, triaged there into the idea intake): `python3 tools/discovery/collect.py --store <research checkout>/discovery --dry-run`; test: `python3 -m unittest tools/discovery/test_collect.py`
- Dataset mirrors (Kaggle, Hugging Face; off until SETUP §15): `python3 tools/distribute/datasets.py --preview <slug> /tmp/ds` shows what would be uploaded
- Data discovery card: `python3 tools/cards/card.py discovery SPEC.json OUT.png`
- AI answer engines sample (monthly; asks nothing in dry run): `python3 tools/monitor/ai_answers.py --dry-run`
- Podcast outreach rules (dormant until 8 studies; data lives only in the private research repo): `python3 -m unittest discover -s tools/outreach -p 'test_*.py'`; `python3 tools/outreach/podcasts.py check <dir> --campaign <name>`
- Deploys run automatically from `main` via `.github/workflows/pages.yml`; approved posts are sent by `.github/workflows/distribution-publish.yml`.
