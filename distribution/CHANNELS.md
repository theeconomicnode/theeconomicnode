# Distribution channels, ranked by return

Where The Economic Node's published work goes, in order of expected return for the founder's time. Version of December 9, 2026. Every channel follows `PLAYBOOK.md`. Nothing is submitted anywhere about a study before it is published, so most of this starts the day study #1 publishes. Preparation can happen now.

"Agent" means an agent can do it end to end in this repository. "Founder" means it needs the founder's sign-in, email or click, because it creates an account or speaks for the institution outside the repository. In those cases the agent prepares everything and the founder's part takes minutes.

## Why this order

The institution's goal is that researchers, journalists and AI systems find, cite and reuse the work (operating rules, section 10). The highest-return channels are the ones that **index the work permanently and bring readers for years without further effort**: scholarly indexes, DOIs, data search and curated resource lists. Social posts reach people for a day. They matter at launch, but they are not where most long-run readers come from.

## Tier 1: permanent indexes (do for every study)

| # | Channel | What it gets us | Who | Founder time | When |
|---|---|---|---|---|---|
| 1 | **Google Scholar** | Study pages appear in Scholar searches and citation counts. Needs `citation_*` meta tags and a PDF on each study page. | Agent (study page template) | None | Built with the #1 page template; indexed after publication |
| 2 | **Zenodo DOIs** | A permanent, citable DOI for each study version and its data. Zenodo also feeds OpenAIRE and Google Dataset Search. | Founder links GitHub to Zenodo once; then agent makes a GitHub release per study, which mints the DOI automatically | 5 minutes, once | Link now; DOI at publication |
| 3 | **RePEc (IDEAS, EconPapers)** | The index economists actually search. We run our own archive: plain text files on our site listing our working paper series. | Agent builds the files in the site build; founder sends one registration email (agent drafts it) | 5 minutes, once | At #1 publication |
| 4 | **Google Dataset Search** | Our published datasets appear in dataset search. Needs schema.org `Dataset` markup on study pages. | Agent | None | With the #1 page template |
| 5 | **SSRN** | Working-paper repository read by finance and economics researchers and journalists. | Founder (account, upload); agent prepares the PDF, abstract and keywords | 10 minutes per study | At each publication |
| 6 | **OSF Preprints / SocArXiv** | Free, open preprint server with DOIs, indexed by Scholar. | Founder (account, upload); agent prepares | 10 minutes per study | Optional; at each publication |

## Tier 2: the Bitcoin audience

| # | Channel | What it gets us | Who | Founder time | When |
|---|---|---|---|---|---|
| 7 | **Curated Bitcoin resource lists**, such as Jameson Lopp's Bitcoin Information & Resources (lopp.net, open to pull requests on GitHub), Bitcoin Resources (bitcoin-resources.com), and the "awesome Bitcoin" lists on GitHub | Long-lived links from pages Bitcoiners and developers actually use | Agent drafts each submission (the entry, the category, a one-line description). They are pull requests to other people's repositories, so they go out from the founder's GitHub account: the founder approves the batch, then opens them or lets an agent open them | 5 minutes per batch | After #1 publishes; lists want published research, not a homepage |
| 8 | **X** | The largest Bitcoin audience. Automated, about $15 a year. | Agent (pipeline) | Account setup once | Now |
| 9 | **Nostr** | Bitcoin-native audience, free, no account to maintain: a key made once. | Agent (pipeline) | 5 minutes, once | Now |
| 10 | **Newsletters and podcasts** that cover Bitcoin economics or research | Readers who trust the curator; one mention can outweigh months of posts | Agent builds a vetted target list and drafts a short, specific pitch per outlet. Pitches are emails in the institution's name, so the founder sends them | 15 minutes per batch | After #1 publishes, only if the result is worth pitching |

## Tier 3: economists and journalists on social

| # | Channel | What it gets us | Who | Founder time | When |
|---|---|---|---|---|---|
| 11 | **Bluesky** | Where many academic economists and journalists moved; links aren't penalised. Automated, free. | Agent (pipeline) | Account setup once | Now |

## Dropped, and why

| Channel | Why not |
|---|---|
| **Mastodon** | Smallest reach for this audience: economists mostly went to Bluesky, Bitcoiners are on X and Nostr. The pipeline still supports it, so it can be switched on later with one token if that changes. |
| **Reddit, Hacker News, Stack Exchange, Discord, Telegram groups (automated)** | Banned by our rules and by theirs; it costs credibility. The founder may share by hand. |
| **Wikipedia** | Our rules forbid editing it. If others cite the work there, good. |
| **Paid directories, listing fees, crypto press-release wires** | Paid placement and low credibility; at odds with an independent research institution. |
| **Kaggle, Hugging Face, data.world** | Low return now: Zenodo plus Dataset Search covers data discovery. Reconsider once there are several datasets. |
| **Medium, Substack or LinkedIn mirrors** | Duplicate content that competes with our own pages in search. A newsletter fed by `feed.xml` can come later, as a founder decision. |
| **arXiv (econ)** | Needs an endorsement from an existing author; revisit after outside reviewers know the work. |

## What an agent prepares now, before #1 publishes

1. The study page template's `citation_*` and `Dataset` markup (items 1 and 4), as part of the #1 research-page template (#81).
2. The RePEc archive files and the registration email draft (item 3), ready to switch on at publication.
3. The target lists for items 7 and 10, with each list's submission rules, checked against the live pages.
4. The launch batch of posts (study thread, chart cards) for items 8, 9 and 11, drafted from the published page on publication day.

The founder's only step before publication: link Zenodo to GitHub (RUNBOOK.md, "First-time setup", item 5).
