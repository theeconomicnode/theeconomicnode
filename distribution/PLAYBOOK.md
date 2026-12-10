# Distribution playbook

How The Economic Node shares its work on Bluesky, Nostr and X (Mastodon is supported but switched off). Which channels we use, and why, is in `CHANNELS.md`. Every distribution agent and every person posting in the institution's name follows it. Version of December 9, 2026 (third edition: no recurring founder involvement; study packages, video, email and monitoring added). It sits under the operating rules and `AGENTS.md`: where they differ, they win.

## 0. Operating principle (founder decision, December 9, 2026)

**Distribution, marketing and monitoring run with no recurring human involvement.** The founder's approval is a research-governance safeguard and applies to research publication only. Human execution of routine distribution is an avoidable operating cost.

In practice: every post is generated from a published page and rides in the pull request that publishes that page (a study, research note, methods note or correction). The founder's merge of that pull request is the publication decision, and it approves the posts with it. There is no separate distribution batch to approve, no manual posting, no personal outreach and no relationship management. Monitoring reports are written automatically and are read by agents; only exceptional cases are escalated (section 15).

Never changed by this: every rule below on what a post may and may not say, the claim table, and the rule that distribution never selects research.

## 1. What distribution is for

Distribution helps researchers, journalists and curious readers find published work, and points them to the full study, its methods and its data. It is not research and never selects research. Engagement can break ties between ready posts; it never picks topics, wording or findings (operating rules, section 8).

There are three kinds of output, and a post never blurs them:

| Output | What a post may do |
|---|---|
| **Research** (passed every gate, published) | Report the published finding at its published evidence stage, with its limitations, and link to the study. |
| **Research note** (labelled preliminary) | The same, and every post says "preliminary research note" in its first part. |
| **Distribution** (statistics updates such as "The Week on Chain", announcements) | Describe measurements or news. Never presented as a finding. |

## 2. Who approves, and how

1. The agent preparing a publication (study, research note, methods note or correction) also generates its posts in `distribution/queue/`, in the same pull request. For a study: `python3 tools/distribute/package.py studies/<slug>` (section 12b).
2. The pull request description carries the claim table (section 5) and the output of `python3 tools/distribute/check.py --preview`.
3. The founder merges the publication. **That merge approves the posts that ride with it.** Nothing else approves a post, including a passing check or an agent's recommendation.
4. The publishing Action sends each approved post at its scheduled time. It refuses any post that did not arrive through a pull request merged by an approver.

Statistics updates ("The Week on Chain") are not built yet. When they are, their approval rule is recorded with them; until then nothing posts without a merged pull request.

Never automated: replies, likes, reposts, follows, direct messages, or any posting on forums (Reddit, Hacker News, Stack Exchange, Discord, Telegram groups and the like). Forums ban accounts for it and it would cost credibility. Sharing by hand is also not done: the founder decided on December 9, 2026 that nothing needs their hands after setup (`CHANNELS.md`).

## 3. What a post may claim

A post may say only what a published page on theeconomicnode.com already says, at the same strength or weaker.

- **Source.** Every study, note, statistics or correction post names its source page (`source` in the post file). The check refuses a source that points to a study not marked published in `studies.json`.
- **Evidence stage.** Keep the published wording's stage: observation, classification, interpretation or hypothesis. "We measured" and "we observe" are not "we found that people", and neither is "proves". Transaction behaviour, inferred payment behaviour and intentions stay apart.
- **Numbers.** Every number carries its unit, its period and its definition in plain words, exactly as published. Round only the way the study rounds. A share of outputs is not a share of payments or of people.
- **Limitations.** A thread about a finding includes the study's main limitation, in one plain sentence, in the thread itself.
- **Nulls and narrow results** get the same treatment as positive ones. "We looked, and found little" is a legitimate post.
- **Review.** Say what review happened, by whom, exactly as the study's "How this was checked" box says. AI review is never called peer review. Don't imply any review happened before it has.

## 4. What a post may not claim

The check (`tools/distribute/check.py`) blocks the mechanical cases. The rest is the drafter's responsibility and the founder's review.

- Anything not on a published page: no hints about studies in progress, "coming soon" findings, scan progress or provisional numbers.
- Price predictions, trading signals, "buy" or "sell", or anything that reads as financial advice.
- Being first, only, or the inventor of empirical Bitcoin economics.
- Certainty the study doesn't have ("proves", "settles", "debunks", "guaranteed").
- Anything identifying a person, company, address, transaction or extended key. Aggregates only. Public companies' self-published holdings may be cited only as the study cites them.
- Anything about the node, its location, the machine, holdings, IP addresses or how the scans are run beyond what Methods publishes.
- Opinions on other people, projects or organisations; responses to controversies; politics.
- Leading with AI ("AI-native"). The About page discloses how the work is made; a post may link to it.

## 5. The claim table

Every study, note or correction post lists its claims in the post file:

```toml
[[claims]]
claim = "<the claim, as worded in the post>"
support = "<section name>: '<the published sentence, quoted exactly>'"
```

`support` quotes the published sentence that backs the claim. The pull request description repeats the table so the founder can check each claim against the page in one pass.

## 6. Voice

Plain, precise, calm. Write like a careful researcher explaining a result to a smart friend.

- Lead with the question or the result, not with ourselves. No "we're excited to", no "thread:", no 🧵.
- Short sentences; active voice; one idea per post.
- Numbers as numerals with units and ranges spelled out: "12% of outputs", "blocks 0 to 900,000", "January 2020 to June 2025".
- No hype words (breaking, huge, massive, shocking), no rhetorical questions as hooks, no engagement bait ("thoughts?", "like and share").
- Emoji: none. Hashtags: none, except at most one on Mastodon where it aids discovery (for example `#Bitcoin` or `#Economics`).
- British spelling, as on the site (behaviour, organisation, licence).
- Name what we don't know as readily as what we do.
- Same message on every platform; only the length and link handling change.

## 7. Formats

| Format | Use | Shape |
|---|---|---|
| **Study thread** | A published study | 3 to 6 parts: the question; the main result with its number; how it was measured; the main limitation; what it means and what it doesn't; link to the study. One chart card at most in part 2. |
| **Single post** | A note, a correction, an announcement | One part with the link. |
| **Chart card** | One chart from a published study | One part: one sentence stating what the chart shows, the link, the image with full alt text. |
| **The Week on Chain** | Weekly statistics update | One part, labelled "The Week on Chain", describing measurements only, linking to the statistics page. Generated from the data; approved like any other post until a founder decision says otherwise. |
| **Nostr article** | Every published study, alongside its thread | A long-form copy (NIP-23) of the published page: same title, its published summary, the text in Markdown, a link back. Nothing that isn't on the page. Format: `distribution/queue/README.md`. |
| **Correction** | A published study changed | Single post linking to the corrections entry, replying to (or quoting) the original thread where the platform allows. A correction gets at least the reach of the original. Never delete a post silently: deletion is the founder's call, and a deleted post still gets a correction post. |

Threads: at most 6 parts (the check errors above 8). Each part should make sense on its own, since most readers see only one.

## 8. Platform rules

| | Bluesky | Mastodon | Nostr | X |
|---|---|---|---|---|
| Length per part | 300 characters | 500 (links count 23) | Keep under 600; check allows 2,000 | 280 weighted (links count 23) |
| Links | Made clickable automatically | Normal | Normal | **Each post with a link costs about $0.20 instead of $0.015.** One link per thread, in the last part; X also shows linked posts to fewer people. |
| Images | Up to 4, under 950 KB each, alt text required | Up to 4, alt text required | Linked from the site: each image needs the same file published on theeconomicnode.com (`url`) | Not sent for now (text only) |
| Threads | Replies to the first post | Replies, public | Replies (NIP-10) | Replies |
| Notes | Use the custom-domain handle once set | One hashtag at most | Profile is published from `distribution/profile.toml` | On (founder approved paying, Dec 9, 2026). One link per thread, last part only |

Use a per-platform variant (`[[variants.x.parts]]`) when a platform needs different text, typically shorter for X or without the link. The message must stay the same.

## 8a. Brand kit

Avatars, banners and post templates live in `static/brand/` and are made by `tools/cards/brand.py` in the site's fonts and colours (serif headings, the grey and orange wordmark, the chain-of-blocks motif). Use the same avatar and bio on every platform. Chart cards: `tools/cards/card.py`. Text cards for explainers, methods posts and announcements: `python3 tools/cards/brand.py text SPEC.json OUT.png`. Every image carries alt text (`ALT.txt`, or the `.alt.txt` file written next to it).

## 9. Charts and alt text

- **Charts** come only from a published study's own figures or its published data, unchanged in substance. Make them with `tools/cards/card.py` (1200×675 PNG, under 950 KB; see `tools/cards/README.md`), with the title as a plain statement, axis labels with units, the period, and a source line: "The Economic Node · theeconomicnode.com/research/<slug> · CC BY 4.0".
- No chart that the study doesn't contain; no cropped axes that exaggerate; no dual axes; no colour as the only carrier of meaning.
- **Alt text** is required on every image (the check needs at least 40 characters, at most 1,000). Write it for someone who will never see the chart:
  1. What it is: chart type and subject, for example "Line chart of <measure>, <first year> to <last year>."
  2. The axes and units.
  3. The pattern and the key values, in the study's evidence-stage wording, for example "The share falls from about <A>% in <year> to about <B>% from <year> onward."
  4. Nothing the image does not show, and no claim beyond the study.
  Don't start with "Image of"; don't repeat the post text word for word.
- On Nostr the chart is linked from the site, so publish the image on the site before the post goes out.

## 10. Scheduling and cadence

- No minimum frequency for research posts. Post when there is published work to share; silence is better than filler.
- **No batches.** Posts are scheduled when their publication is prepared and ride in its pull request (section 2). A study's package covers its launch and the following two weeks.
- **Default times (UTC), weekdays:** Bluesky and Mastodon 14:00 to 16:00; X 13:00 to 15:00; Nostr 15:00 to 17:00. These cover morning in the Americas and afternoon in Europe. Vary within the window rather than posting on the minute, and let the metrics (section 13) move the windows once there is enough data.
- **At most one thread per day per platform**, and at most four posts a week per platform outside a study launch.
- **Study launch** (generated by `package.py`): the announcement thread on publication day, with the same summary as a Nostr article and an email to subscribers; the captioned video the next day; up to three chart cards on days 3, 7 and 11, each one chart and one published sentence.
- **Evergreen re-shares.** A published study may be re-shared as a new chart card or single post, at most once a month per study and only with a reason: a new version, a related study published, or a chart not shared before. Never re-post the same text. Re-shares go through the same approval.
- **The Week on Chain:** one post a week, same day and hour each week (default Monday 15:00 UTC), so readers learn when to expect it.
- Posts expire 72 hours after their scheduled time by default, so a platform switched on late is not flooded with old posts. Only test posts may never expire.
- Scheduled times are in UTC in the post file (`scheduled = 2027-01-14T15:00:00Z`).

## 11. Replies and challenges

The accounts don't argue and don't reply. When someone challenges a result, the right answer is the challenge page (theeconomicnode.com/challenge/), which leads to a public, recorded response, and the account bios point there. Replies are never automated. The founder may reply by hand if they choose; nothing expects them to.

## 12. How a distribution agent works

1. Read START HERE, the operating rules, this playbook and `distribution/queue/README.md`.
2. Work inside the publication's own pull request: the source page is published by the same merge. For a study, `studies.json` has `published: true` in that pull request.
3. For a study, run `python3 tools/distribute/package.py studies/<slug>`. For a research note, methods note or correction, write the posts in `distribution/queue/<id>/post.toml` (one folder per post), with images in the same folder.
4. Fill in the claim table from the published page, and the presentation labels (section 13). If the posts run an experiment, say so in the pull request.
5. Run `python3 tools/distribute/check.py --preview` until it passes. Read every warning and either fix the text or explain it in the pull request.
6. Put the claim table, the preview output, the schedule and, if X is on, the cost estimate in the publication pull request.
7. Never merge. Never push posts straight to main (the publisher refuses them anyway).
8. After the posts go out, the sent records on the `distribution-log` branch show the links. A `failed` or `partial` record is handled by the next agent on the distribution workstream; it is never re-queued by hand.

## 12a. Resource-list submissions

Submissions to curated lists follow the standing decision in `CHANNELS.md` and are queued as `distribution/submissions/<id>.toml` in the weekly batch. One line, the study's own title, a description no stronger than its published summary, the list's own format. Check the target's contributing rules first and record them in `distribution/targets.toml`. A rejection is final.

## 12b. Study packages, video and email

`python3 tools/distribute/package.py studies/<slug>` writes a study's whole package from its published files only (`studies.json`, `study.json` and the chart files in `outputs/`): the announcement thread (Bluesky, Nostr, X without the link), the Nostr article and subscriber email (the same summary), up to three chart cards, and a 30 to 60 second captioned vertical video. Captions are the `charts` captions in `study.json`, which are sentences from the page; the tool refuses to cut a sentence that is too long rather than reword it.

- **Video** (`tools/distribute/video.py`): title card, one frame per chart with its published caption, end card with the link. No voice, no music, no AI presenter. Sent to Bluesky and X attached to the first post, and to YouTube with the summary as its description, only while `VIDEO_ENABLED` is true.
- **Narrated video and podcast:** see 12c. The long video goes to YouTube only, two days after the thread.
- **Email** goes through Buttondown to subscribers who opted in on `/subscribe/`, only while `EMAIL_ENABLED` is true. No other email is sent.

## 12c. One narration: podcast, long video, subtitles (founder decision, December 10, 2026)

Every publication (study, research note, methods note) gets one narration, and every audio and video asset comes from it: the podcast episode, the Listen line on the page, the 16:9 long-form YouTube video (studies), its burned-in subtitles, the transcript, captions files and chapters. `tools/media/make_media.py` reads the page's own text, in order, with a free open-weight voice (Kokoro, Apache 2.0; no paid service), so nothing in audio or video can differ from the approved page: no rewording, no summary, no old number, no missing caveat. Left out: tables, code and anything marked `data-audio="skip"`.

- **Disclosure:** a fixed opening and closing say the voice is AI-generated and the words are the published text; the show and every episode description say it too (Apple Podcasts rule 1.11), and YouTube uploads set `containsSyntheticMedia`. Never present the voice as a person.
- **Approval:** the narration is made on the publication's pull request (workflow `media.yml`, or `package.py` for a study) into a draft release; the merge that publishes the page publishes it. `pages.yml` checks each file against `media/<id>/episode.json` before the feed lists it.
- **Hosting:** audio and video in GitHub releases (no bandwidth or size limit); the feed, transcripts and captions on our own domain, so the feed can move hosts without losing listeners.
- **Corrections:** a page whose text changes gets a new narration and a new release; published files are never replaced.

## 13. Measuring and optimising

The aim is for more of the right people to read, use and cite the research. Optimisation may change **how and when** we say something. It never changes **what** we research, conclude or claim (operating rules, sections 5 and 8).

**What we measure, in order of importance**
1. Visits to study pages from each post: the public GoatCounter dashboard, Campaigns (each link carries `?ref=<platform>&campaign=<post id>` when `LINK_TAGGING` is on).
2. Downloads of data and code, citations and reuse (tracked in the monthly review).
3. Interactions on each platform (likes, reposts, replies, quotes; X impressions): the weekly metrics run, `metrics/REPORT.md` on the `distribution-log` branch and the run's summary page.

Follower counts and likes are not goals; they are a weak signal of reach.

**Labels.** Each post may carry labels describing its presentation, which the weekly report groups by:

```toml
[labels]
format = "thread"          # thread | single | chart-card | week-on-chain | correction | re-share
hook = "question"          # how part 1 opens: question | number | finding | method
visual = "chart"           # chart | none
link_position = "last"     # first | last | none
experiment = "hook-2027q1" # optional: a named test (needs arm)
arm = "A"
```

The report also groups by hour and weekday automatically.

**Experiments.** Within one approved batch, two presentations of the same published material can be compared, for example a question opener against a number opener on two chart cards from the same study.
- Both arms are drafted, checked and approved together. They make the same claims, at the same strength, from the same source. Only presentation differs: opener, order, chart or no chart, link position, time.
- Never test claim strength, emotional framing or anything the playbook forbids. A version that is less accurate never "wins".
- Name the experiment and say what you'll compare in the pull request. Conclude only once each arm has at least 8 posts on a platform. Below that, the report marks the group "too few" and the difference is noise.
- Write the result as a one-line change to this playbook (for example "open chart cards with the number") in a later pull request, so the founder approves the change.

**What results may change:** posting times, cadence within the limits above, formats, openers, chart use, link position, which platforms get which formats. **What results may not change:** topics, which studies get distributed, findings, claim wording, or the order of research. Engagement can break ties between ready posts, nothing more.

**Monthly.** The monthly portfolio review includes a short distribution summary: visits to study pages by platform, the best and worst three posts by visits, the state of any experiment, and any proposed playbook change.

## 14. Discoverability beyond the feeds

- **Atom feed:** `https://theeconomicnode.com/feed.xml` lists each published study and correction. Feed readers, aggregators and, later, a newsletter can all use it.
- **Newsletter:** Buttondown, with the signup form on `/subscribe/`. Sent from mail.theeconomicnode.com.
- **Verification:** footer links with `rel="me"` (Mastodon verification), the Bluesky handle `@theeconomicnode.com`, and `theeconomicnode.com` as a verified Nostr name. They are set in `site.json` once the accounts exist.
- **Profiles:** set once at setup, with identical bios. No recurring hand work such as pinning threads or asking for starter packs (founder decision, December 9, 2026).
- **Search and link previews** are handled by the site (preview cards, sitemap, `llms.txt`). Google Search Console and Bing Webmaster Tools are verified, and IndexNow pings run after each deploy; see RUNBOOK.md, "Search engines".

## 14a. Automated checks and reports

| Report | When | What | Where |
|---|---|---|---|
| Site health (`tools/monitor/site_health.py`) | Mondays | Sitemap pages load, canonical URLs, metadata and structured data, internal links, feed, `llms.txt`, study records and DOIs | `monitor/site-health/` on `distribution-log`; a failure emails the repository owner |
| Impact (`tools/monitor/impact.py`) | 2nd of each month | Citations of study DOIs, Zenodo views and downloads, mentions without a DOI citation, GitHub reuse with and without credit, challenges | `monitor/impact/` |
| Discovery (`tools/monitor/discovery.py`) | 2nd of each month | New external research on Bitcoin economics (arXiv, OpenAlex) | `monitor/discovery/`; read by the studies workstream for idea generation and literature checks |

Reports count what happened. They never change what we research or conclude (section 13), and discovery is a reading list, not an agenda: no finding is shaped to join a trend.

## 15. Attribution and escalation

- **Uncredited reuse on GitHub** (a repository containing one of our published dataset files without referencing us) gets one standard, polite attribution request, opened as an issue from the institution's bot account, at most three a month and never twice to the same repository. It is on only while `ATTRIBUTION_REQUESTS_ENABLED` is true, and stays off until 8 studies are published.
- **Everything else is recorded, not chased:** scholarly works or sites that mention us without citing a DOI, and any reuse outside GitHub. Our datasets are CC0, so attribution is a courtesy, never a demand.
- **Escalation** is the only thing that reaches the founder: an issue labelled `escalation` on our repository when a repository with 100 or more stars still has no credit 60 days after our request, and the automatic email when the weekly site-health check fails.
