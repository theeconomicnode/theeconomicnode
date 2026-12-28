# Distribution channels, ranked by return

Where The Economic Node's published work goes, in order of expected return for the founder's time. Version of December 9, 2026. Every channel follows `PLAYBOOK.md`. Nothing is submitted anywhere about a study before it is published, so most of this starts the day study #1 publishes. Preparation can happen now.

"Agent" means an agent can do it end to end in this repository. "Founder" means it needs the founder's sign-in, email or click, because it creates an account or speaks for the institution outside the repository. In those cases the agent prepares everything and the founder's part takes minutes.

**Founder decision, December 9, 2026 (later the same day): no recurring human involvement in routine marketing, distribution or monitoring.** Founder approval applies only to research publication; each publication's posts ride in its pull request (PLAYBOOK.md, section 0). Decisions on the automated marketing set: study distribution packages (announcement, platform-tailored threads, three chart cards, summary) accepted; 30 to 60 second captioned videos accepted, natively on Bluesky and X and on YouTube after Google's one-time API audit (this reverses the earlier "YouTube Shorts declined"); new-study emails through Buttondown to opted-in subscribers accepted; weekly site-health and monthly impact and discovery reports accepted; automated attribution requests accepted, recorded otherwise, escalating only exceptional cases; a private people-and-communities list accepted but dormant until 8 studies are published and used only through automated channels; evergreen glossary and territory pages accepted, deferred until there is enough published research; GitHub list submissions kept behind the 8-study gate. Rejected: researcher and journalist outreach emails, podcast pitches, researcher relationship tracking and Mastodon (Bridgy Fed stays the fediverse route).

**Founder decisions, December 10, 2026:** per-study emails replaced by one weekly digest (Mondays, only in weeks with a new publication); two narrated YouTube Shorts per study (the finding; what the study does not establish), YouTube only; Search Console internal-linking recommendations in the monthly report; daily podcast feed and listing health (Spotify, then Apple), alerting only on failure; a weekly indexing check; mention classes in the impact report; a machine-readable research catalogue, a JSON Feed and embeddable key charts; five fixed editorial formats, the ten editorial rules with an outside AI review of every post, and weekly publication slots (four a week) that follow-ups and update posts may only fill when free. Still rejected: posting to or preparing submissions for Hacker News, Reddit or forums; LinkedIn; YouTube Music; a dashboard; tracking pixels. (The static data API and a dormant MCP server were accepted later the same day, see below.)

**Founder decision, December 10, 2026: a free podcast and long-form narrated video.** Each publication is read aloud by a disclosed AI voice (free, open-weight Phonon, voice Miles since December 12, 2026, run in GitHub Actions; a monthly check compares newer free voices) from its published text: one narration feeds the podcast (the whole article), the YouTube video (the page top only, about 3 minutes, since December 13, 2026), subtitles and transcripts (PLAYBOOK.md 12c). The feed is on our own domain; the only founder step is listing the show on Apple Podcasts and Spotify once (SETUP.md section 13). This is our own podcast. Pitching other podcasts was accepted later the same day, dormant until 8 studies (see above).

**Founder decision, December 10, 2026: podcast outreach, dormant until 8 published studies.** This reverses the earlier rejection of podcast pitches. A recurring, low-frequency campaign, not continuous outreach: the first after 8 published studies, then twice a year, plus off-cycle pitches to a short list of priority shows when a genuinely strong finding appears. Each pitch matches one specific published study to one show's audience and offers an audio-only interview with The Economic Node; no personal names, and the founder is never named. Shows are chosen for listeners likely to become readers, not download numbers. The founder approves each batch (one pull request in the private research repository) before anything is sent; sends are drip-fed (at most three a week over at least five weeks) so replies do not all land in one week; no mass email. The show database is private. Rules: `tools/outreach/podcasts.py`; procedure: RUNBOOK.md, "Podcast outreach"; the weekly monitor raises each campaign as an issue.

**Founder decisions, December 10, 2026 (later): reuse package and timely commentary.** Every study package carries a one-line "what this does not show" (study.json `does_not_show`, else the first limitation) in the launch thread, follow-ups, Nostr article and summary, weekly digest, JSON Feed and catalogue, and each published study gets a reuse package at `/research/<slug>/press.md` (the finding, the key chart and its embed, what it means, what it does not show, data and credit) for journalists, newsletter writers, educators and researchers. A timely research commentary watch is dormant until 8 published studies; each commentary is a publication approved by the founder (RUNBOOK.md, "Timely research commentary").

**Founder decisions, December 10, 2026 (later still):** a monthly sample of whether AI answer engines cite or mention us (`tools/monitor/ai_answers.py`); a public research challenge on the existing challenge page, dormant until 8 published studies; reading paths stay the single way the archive is organised by reader question, never framed as "what we know"; an annual synthesis, the first due January 2028. Rejected: interactive economic experiments and teaching resources.

**Founder decisions, December 10, 2026 (last of the day):** every study package carries a standalone data discovery (one number, one sentence, one caveat, the link, with a big-number card), built for social media; each study's CC0 datasets are mirrored to Kaggle and Hugging Face with a dataset card linking back, starting after study #1 (`tools/distribute/datasets.py`, off until SETUP.md section 15); a static, versioned data API on the site (`/data/index.json`, no server); a read-only MCP server over published research, dormant until 8 studies; a calendar of predictable moments added to the timely-commentary watch. The annual lecture is the annual synthesis narrated by the podcast pipeline, so nothing separate is built. Rejected: a guessing game, a quiz, Wikipedia work, a prediction scoreboard, Observable, an atlas, chart showcases, a benchmark, assignments and a replication record.

**Founder decisions, December 10, 2026 (evening):** a "Most read" list on the research register (removed December 15, 2026, founder decision); the reading paths page becomes the site's "Start here" page when it is built (8-study trigger); a book is on the roadmap for 2028.

**Founder decision, December 9, 2026: nothing by hand after setup.** A channel is used only if, once its one-time setup is done, it runs without the founder's hands. The founder's only recurring step is approving research publications; distribution batches are merged by agents once no critical outside-review finding is open (founder decision, December 10, 2026). Channels that would need a per-study upload, a hand-sent pitch or a hand-made post are not used (see "Not used: needs the founder's hands" below). Also declined that day: a Telegram channel and YouTube Shorts. Google Search Console and Bing Webmaster Tools are verified, and IndexNow pings run after each deploy.

## Why this order

The institution's goal is that researchers, journalists and AI systems find, cite and reuse the work (operating rules, section 10). The highest-return channels are the ones that **index the work permanently and bring readers for years without further effort**: scholarly indexes, DOIs, data search and curated resource lists. Social posts reach people for a day. They matter at launch, but they are not where most long-run readers come from.

## Tier 1: permanent indexes (do for every study)

| # | Channel | What it gets us | Who | Founder time | When |
|---|---|---|---|---|---|
| 1 | **Google Scholar** | Study pages appear in Scholar searches and citation counts. Needs `citation_*` meta tags and a PDF on each study page. | Agent (study page template) | None | Built with the #1 page template; indexed after publication |
| 2 | **Zenodo DOIs** | A permanent, citable DOI for each study version and its data. Zenodo also feeds OpenAIRE and Google Dataset Search. | Founder links GitHub to Zenodo once; then agent makes a GitHub release per study, which mints the DOI automatically | 5 minutes, once | Link now; DOI at publication |
| 3 | **RePEc (IDEAS, EconPapers)** | The index economists actually search. We run our own archive: plain text files on our site listing our working paper series. | Agent builds the files in the site build; founder sends one registration email (agent drafts it) | 5 minutes, once | At #1 publication |
| 4 | **Google Dataset Search** | Our published datasets appear in dataset search. Needs schema.org `Dataset` markup on study pages. | Agent | None | With the #1 page template |

## Tier 2: the Bitcoin audience

| # | Channel | What it gets us | Who | Founder time | When |
|---|---|---|---|---|---|
| 7 | **Curated Bitcoin resource lists**, such as Jameson Lopp's Bitcoin Information & Resources (lopp.net, open to pull requests on GitHub), Bitcoin Resources (bitcoin-resources.com), and the "awesome Bitcoin" lists on GitHub | Long-lived links from pages Bitcoiners and developers actually use | Agent, end to end, under the standing decision below: entries ride in the weekly batch, and the Action opens the pull requests from the institution's bot account. The founder doesn't review them | 5 minutes once (bot account) | After #1 publishes; lists want published research, not a homepage |
| 8 | **X** | The largest Bitcoin audience. Automated, about $15 a year. | Agent (pipeline) | Account setup once | Now |
| 9 | **Nostr** | Bitcoin-native audience, free, no account to maintain: a key made once. | Agent (pipeline) | 5 minutes, once | Now |

| 10 | **YouTube** (vertical captioned videos) | Video search and Shorts; each study's 30 to 60 second chart video, uploaded automatically | Agent (pipeline) | 20 minutes once, plus Google's audit (SETUP.md 12c) | From the first study, once audited |

## Tier 3: economists and journalists on social

| # | Channel | What it gets us | Who | Founder time | When |
|---|---|---|---|---|---|
| 11 | **Bluesky** | Where many academic economists and journalists moved; links aren't penalised. Automated, free. | Agent (pipeline) | Account setup once | Now |

## Not used: needs the founder's hands

Founder decision, December 9, 2026. Each would need the founder's time per study or per post. They can come back only if the founder records otherwise.

| Channel | Why it would need hands |
|---|---|
| **SSRN** | Upload through the founder's account for every study. |
| **OSF Preprints / SocArXiv** | Same: a per-study upload. |
| **Newsletter pitches, researcher and journalist emails** | Each pitch is sent by a person; rejected again on December 9, 2026. Inbound inquiries use the Contact page. Podcast pitches are the exception, accepted on December 10, 2026 as a dormant, founder-approved campaign (see above). |
| **Hacker News and Reddit, by hand** | Posting is manual only (automation is banned there and by our rules). Exception (founder decision, December 10, 2026): one Hacker News post by the founder once 20 reports are published, prepared by the `research-map` milestone. |
| **Telegram channel** | Declined. |
| **Bluesky starter packs and feed requests** | Asking curators is manual outreach. |

## Dropped, and why

| Channel | Why not |
|---|---|
| **Mastodon** | Smallest reach for this audience: economists mostly went to Bluesky, Bitcoiners are on X and Nostr. Rejected again on December 9, 2026: Bridgy Fed is the fediverse route. The code stays. |
| **Reddit, Hacker News, Stack Exchange, Discord, Telegram groups (automated)** | Banned by our rules and by theirs; it costs credibility. Sharing there by hand is also not done (founder decision, December 9, 2026). |
| **Wikipedia** | Our rules forbid editing it. If others cite the work there, good. |
| **Paid directories, listing fees, crypto press-release wires** | Paid placement and low credibility; at odds with an independent research project. |
| **Kaggle, Hugging Face, data.world** | Low return now: Zenodo plus Dataset Search covers data discovery. Reconsider once there are several datasets. |
| **Medium, Substack or LinkedIn mirrors** | Duplicate content that competes with our own pages in search. A newsletter fed by `feed.xml` can come later, as a founder decision. |
| **arXiv (econ)** | Needs an endorsement from an existing author; revisit after outside reviewers know the work. |

## Minimum body of content before any submission

Founder decision, December 9, 2026: **no submission to any list or directory until 8 studies are published.** A list sends a visitor once; with eight studies on the site, there is enough for them to stay. `tools/distribute/submit.py` enforces this: it opens nothing while `studies.json` lists fewer than 8 published studies.

**Superseded, founder brief of December 10, 2026:** directory and resource-list submissions start now, free listings only (anything that charges for inclusion is not a fit), each tailored to the list's audience and rules, with no fabricated credentials, endorsements or affiliations, and nothing that creates a conversation the founder must follow up. Item (0) of the standing approval below no longer applies; every other limit stands. The same brief added automated audience discovery and following (PLAYBOOK.md 12d).

Social posting is different: it starts with #1, since each post links straight to the study.

## Resource-list submissions (standing decision)

**Outreach targets are Bitcoin-focused first (founder, December 27, 2026).** General lists, directories and sites are used only with a clear category fit (open data, economics) that the founder has already approved. This covers list pull requests, directory forms, GitHub issues, emails, podcasts and newsletters.

Under the governance freeze, distribution needs the founder's approval. Rather than approve each list entry, the founder records this standing decision once in the decision log (Record tab):

> **Decision (date recorded): standing approval for resource-list submissions.** Agents may submit The Economic Node's published studies to curated resource lists on GitHub without the founder reviewing each entry, within these limits: (0) not before 8 studies are published; (1) only targets on the allowlist in `distribution/targets.toml` marked verified, after checking that each list accepts such pull requests and does not prohibit self-promotion; (2) only studies marked published, linking to the study page, using the study's own title and a one-line description no stronger than its published summary; (3) at most one submission per list per study, and at most three new pull requests per run; (4) every pull request says it was opened by the institution's submission tool; (5) no forums, comment sections, issue trackers used as forums, Wikipedia, paid listings or directories that ask for payment; (6) submissions travel in the weekly distribution batch, whose merge is the founder's only step, and pass `tools/distribute/submit.py --check`; (7) a maintainer's rejection is final: no resubmission, no argument. The founder can revoke this at any time by setting `SUBMISSIONS_ENABLED` to false.

How it runs: `tools/distribute/submit.py`, called by the publishing Action. It forks the target from the bot account, inserts the entry after an exact anchor line, and opens the pull request. Records are kept on the `distribution-log` branch. Replies from maintainers are read by the distribution agent; any change goes through a new submission file.

## Outreach without a personal identity

No outreach is sent (founder decision, December 9, 2026). This section stays for reference if that ever changes. The founder stays anonymous. All outreach is in the institution's name, which matches the About page (a human editor is accountable; no name).

- **Sender:** "The Economic Node" from research@theeconomicnode.com, signed "The Economic Node research team". Never a made-up person's name.
- **Formats we offer:** written Q&A and email interviews; guest posts and op-eds under the institution's byline; data and charts for reuse with attribution (CC BY 4.0); a short methods note for an editor who wants to check the work.
- **Audio and video:** only with a voice or avatar that is clearly disclosed as AI-generated, said at the start and in the show notes. Many podcasts will decline that; we offer the written formats instead.
- **Not done:** presenting an AI voice, avatar or persona as a real person, or letting a host believe they are talking to one. It would be deceptive. It would also be the fastest way to lose the credibility the institution depends on if it came out, and with AI media it usually does.
- **What anonymity costs:** some journalists won't quote an unnamed source. The answer is to make the work checkable instead: public methods, data, code, timestamped protocols and published reviews.
- **Needs:** a mailbox that can send from research@theeconomicnode.com. Domain forwarding alone only receives. That is a founder decision when outreach starts.

## What an agent prepares now, before #1 publishes

1. The study page template's `citation_*` and `Dataset` markup (items 1 and 4), as part of the #1 research-page template (#81).
2. The RePEc archive files and the registration email draft (item 3): built December 10, 2026 (`tools/repec.py`, RUNBOOK.md "RePEc"); live once RePEc assigns the archive code.
3. The target list for item 7, with each list's submission rules, checked against the live pages.
4. The launch batch of posts (study thread, chart cards) for items 8, 9 and 11, drafted from the published page on publication day.

The outreach section above applies only if the founder later reverses the "nothing by hand" decision.

Setup finished on December 9, 2026 (accounts, secrets, Zenodo link, Buttondown, Search Console, Bing). From here, the founder's only recurring step is merging each batch.
