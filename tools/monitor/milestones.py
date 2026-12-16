#!/usr/bin/env python3
"""
milestones.py: weekly check for work the founder deferred until the archive is big enough. Standard library only.

  python3 tools/monitor/milestones.py [--dry-run]

When a milestone is reached it opens one GitHub issue on this repository, once (an issue with the milestone's label,
open or closed, means it was already raised). The issue is the task for the next agent; nothing is built here.

Milestones:
  reading-paths   8 published studies (the same gate as directory submissions, submit.py): build
                  reader "reading paths", an organisation of all published work by the reader's question, shown on study
                  pages and the research register (founder decision, December 10, 2026; never framed as "what we know").
                  The cross-linking rule (study.json related) is the groundwork.
  podcast-outreach  8 published studies, then again every 182 days (founder decision, December 10,
                  2026): prepare one podcast outreach campaign (tools/outreach/podcasts.py, RUNBOOK.md "Podcast
                  outreach") for the founder to approve. A milestone with repeat_days opens a new issue once that many
                  days have passed since the last one was opened.
  research-challenge 8 published studies (founder decision, December 10, 2026): publish one open
                  question on the challenge page for readers to investigate with our public data and code.
  annual-synthesis  from December 1, 2027, then yearly (founder decision, December 10, 2026; first one due January
                  2028): draft the annual synthesis of the year's published studies. A milestone with not_before waits
                  for that date as well as its count.
  mcp-server        8 published studies (founder decision, December 10, 2026): a read-only MCP
                  server over published studies, datasets and citations that always cites its sources.
  timely-commentary 8 published studies (founder decision, December 10, 2026): switch on the weekly
                  watch that drafts short research commentaries when an event or claim makes published findings
                  relevant, plus a calendar of predictable moments (halvings, upgrades, annual reviews) (RUNBOOK.md, "Timely research commentary"). Each commentary is a publication.
  list-submissions  8 published studies (founder decisions, December 9, 2026; the gate submit.py
                  enforces): get resource-list submissions and attribution requests switched on. The founder records the
                  standing decision drafted in CHANNELS.md, creates the bot account (SETUP.md section 10) and sets the switches.
  glossary        8 published studies (founder decision, December 9, 2026, "evergreen glossary and
                  territory pages, deferred until there is enough published research"): build the glossary of terms by their
                  economic meaning, from published definitions only.
  measures-glossary 8 published studies (founder decision, December 12, 2026): publish a citable,
                  versioned glossary of TEN operational definitions from measures.json, only if enough mature measures exist.
  footprint-report 8 published studies (founder decision, December 10, 2026): report the footprint
                  metrics (readers.py FOOTPRINT) against their history, and recommend which channels to keep.
  people-list     8 published studies (founder decision, December 9, 2026): build the private
                  people-and-communities list in the private research repository, used only by automated channels (follow
                  candidates, podcast show matching). No outreach emails, no relationship tracking.
Needs GITHUB_TOKEN with issues: write and GITHUB_REPOSITORY (both supplied by the Action).
"""
import argparse, datetime as dt, json, os, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MILESTONES = [{
    'label': 'reading-paths', 'min_published': 8,
    'title': 'Build reading paths: 8 studies are published',
    'body': ('{n} studies are now published, which reaches the threshold the founder set on December 10, '
             '2026 for reading paths.\n\nTask: organise all published work by the reader\'s question (for example "Is '
             'bitcoin used as money?"), using study.json `related` links and the research catalogue '
             '(/research/catalogue.json). Show each path on the study pages it contains and on the research register. '
             'A path is an organisation of the work, not a statement of what is known: no "what we know" or "established '
             'findings" language. Each path may note where a finding changed in a later version, where results remain '
             'uncertain or conflict, and what the chain cannot show, in the studies\' own published words. Use the reader '
             'questions in site.json research_themes and each study\'s themes. Each path opens with a short reference '
             'answer (founder decision, December 10, 2026): a few sentences backed by the published findings (link their '
             'finding ids and show their current status), separating what the evidence supports from what is unresolved, '
             'with a visible "Last reviewed" date that changes only when someone reviews the answer. The path may list '
             'the open questions its studies leave (study.json open_questions). Paths only link published work and add no '
             'new claims. The reading paths page '
             'becomes the site\'s "Start here" page (founder decision, December 10, 2026): link it as "Start here" from the '
             'homepage and navigation. The build goes in an ordinary pull request.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'podcast-outreach', 'min_published': 8, 'repeat_days': 182,
    'title': 'Prepare the next podcast outreach campaign',
    'body': ('{n} studies are published. Podcast outreach campaigns start at 8 and repeat twice a year '
             '(founder decision, December 10, 2026; RUNBOOK.md, "Podcast outreach").\n\nTask, in the private research '
             'repository (outreach/podcasts/), never in this public repository:\n'
             '1. Refresh shows.toml: Bitcoin, economics, money, technology and personal-finance shows whose listeners are '
             'likely to become readers. Only contacts the show publishes itself, with the page they came from. Keep '
             'declines and do-not-contact entries; a decline is final.\n'
             '2. Write one pitch per chosen show (at most 20): one specific published study matched to that audience, a '
             'concrete conversation, an audio-only interview with The Economic Node, signed by the research team. No '
             'personal names.\n'
             '3. Run `python3 tools/outreach/podcasts.py schedule <dir> --campaign <name> --start <date>`: at most 3 '
             'sends a week over at least 5 weeks, so replies do not all land in one week.\n'
             '4. Open ONE pull request in the research repository with the batch and send the founder its preview. '
             'Nothing is sent until the founder approves; each pitch then goes out singly on its date. If no sending '
             'route is set up yet, propose one in that pull request (it needs the founder\'s decision).\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'research-challenge', 'min_published': 8,
    'title': 'Launch the public research challenge',
    'body': ('{n} studies are published, the threshold the founder set on December 10, 2026 for a public '
             'research challenge.\n\nTask: propose ONE open question, taken from a published study\'s "what comes next" '
             '(study.json next_questions, catalogue openQuestions), that readers can investigate with our public data, code '
             'and methods. Publish it on the existing challenge page (/challenge/), not a new section: the question, the '
             'study it comes from, the data and code to start from, what a useful answer would show, and how to submit '
             '(the Challenge issue template). Not a paid competition and not an error bounty. We keep editorial control: '
             'a contribution enters the research record only through our normal review, credited as its author wishes. '
             'The question text goes to the founder for approval with the HTML preview of the challenge page.\n\n'
             'Also make the challenge intake structured (founder, December 11, 2026); the Challenge issue template already '
             'carries the types: failed or successful replication, alternative calculation, methodological objection, '
             'conflicting dataset, new interpretation, extension of a published result, factual or numerical error. Each '
             'submission enters a review queue and NEVER changes the published record automatically: rerun it against the '
             'study\'s data and code, answer it, record the result in external.json (kind challenge, contradiction, '
             'replication or extension; status answered with a link) and, if it changes a study, publish a new dated version '
             'with a revision-log entry and a /corrections/ line. Say this on /challenge/.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'annual-synthesis', 'min_published': 1, 'not_before': '2027-12-01', 'repeat_days': 365,
    'title': 'Prepare the annual synthesis (due in January)',
    'body': ('The annual synthesis is due next month (founder decision, December 10, 2026: the first in January 2028, after '
             'a year of archive and data; RUNBOOK.md, "Annual synthesis"). {n} studies are published.\n\n'
             'Task: draft one publication that brings together what the year\'s published studies found about Bitcoin as an '
             'economic system (denomination, transaction behaviour, saving and holding, block space, changes over time), '
             'in their own published words and versions; clearly separate any outside evidence; give each finding its '
             '"what this does not show"; and end with the questions that remain and what the chain cannot observe. It is not a '
             'list of articles: it has four sections (founder decision, December 10, 2026): "What we changed our mind about" '
             '(earlier interpretations a later study or version revised, with both versions linked); "What was replicated or '
             'challenged" (retests, replications, outside challenges and their outcome, from study.json related links, the '
             'challenge page and the impact reports); "Where studies contradict" (findings in tension, stated plainly, '
             'unresolved where they are unresolved); and "How the state of evidence changed" (what is better measured, '
             'longer observed or more qualified than a year ago, and what is still open). Empty sections say so; never '
             'force a connection or invent a change of mind. No new '
             'empirical claims and no "state of knowledge" overclaiming. It is a publication: HTML preview to the founder, '
             'merged only after "approve". It counts toward the weekly publication slots.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'mcp-server', 'min_published': 8,
    'title': 'Build the read-only MCP server over published research',
    'body': ('{n} studies are published, the threshold the founder set on December 10, 2026 for an MCP '
             'server.\n\nTask: a read-only MCP server that lets AI assistants retrieve our PUBLISHED studies, '
             'datasets and citations, built only from the static files the site already publishes (the research catalogue '
             '/research/catalogue.json, the data API /data/index.json, reuse packages, study pages). Tools such as: search '
             'publications, get a study\'s record (question, finding, what it does not show, limitations, measure, version, '
             'citation), get a dataset. Every answer returns the source URL, version and citation, and quotes published text; '
             'the server never generates interpretations. No write access, no unpublished material, no accounts, no '
             'tracking. Propose where it runs (a static or free host) in the pull request for the founder to decide, and '
             'list it in llms.txt once live.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'timely-commentary', 'min_published': 8,
    'title': 'Switch on the timely research commentary watch',
    'body': ('{n} studies are published, the threshold the founder set on December 10, 2026 for timely '
             'research commentary (RUNBOOK.md, "Timely research commentary").\n\nTask:\n'
             '1. Set up a weekly scheduled agent run. Each run looks for events or widely shared claims that make our '
             'published findings relevant: fee spikes, policy changes, stablecoin moves, claims about bitcoin\'s use as '
             'money. It is not a news feed: most weeks it should find nothing worth writing, and a quiet week is never a '
             'reason to publish.\n'
             '1b. Keep a calendar of predictable moments (halvings and their anniversaries, scheduled protocol upgrades, '
             'year-end and annual reviews, known regulatory dates, network milestones) at distribution/calendar.toml. A '
             'few weeks before each, check which published findings bear on it and prepare the data and a draft, so it is '
             'ready when journalists start researching the topic. Same rules and approval as any commentary.\n'
             '2. For each candidate, the agent checks the research catalogue (/research/catalogue.json) for findings that '
             'bear on it, and writes down what our data can and cannot say.\n'
             '3. When a finding genuinely bears on it, the agent drafts a short commentary (about 400 to 800 words) that '
             'links the study, quotes only published findings, keeps its "what this does not show" line, makes no new '
             'empirical claim, no price talk, and addresses the claim, never the person or company behind it.\n'
             '4. Each commentary is a publication: it goes to the founder as an HTML preview and is merged only after the '
             'founder says "approve". It uses a free weekly publication slot.\n'
             '5. Before the first one, propose how commentaries appear on the site (the three publication types are '
             'fixed today), for the founder to decide.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'list-submissions', 'min_published': 8,
    'title': 'Switch on resource-list submissions and attribution requests',
    'body': ('{n} studies are published, the gate the founder set on December 9, 2026 for resource-list '
             'submissions (enforced by tools/distribute/submit.py) and automated attribution requests.\n\n'
             'Task:\n'
             '1. Re-check every `verified` target in distribution/targets.toml: read its README, contributing rules and pull '
             'request template again, and mark any list that has closed or now forbids self-promotion `not-a-fit`. Promote '
             'a `candidate` only after the same check. This is an agent-merged pull request.\n'
             '2. Run `python3 tools/distribute/submit.py --check` and prepare the first submission files '
             '(distribution/submissions/<id>.toml): one line per list, the study\'s own title, a description no stronger '
             'than its published summary.\n'
             '3. Ask the founder, in ONE message with paste-ready steps, for the three one-time steps only they can do: '
             'record the standing decision drafted in CHANNELS.md ("Resource-list submissions") in the decision log (Record '
             'tab); create the bot account and its token (SETUP.md section 10, secret BOT_GITHUB_TOKEN); and set the '
             'variables SUBMISSIONS_ENABLED and ATTRIBUTION_REQUESTS_ENABLED to true in the distribution environment '
             '(PLAYBOOK section 15). Nothing is submitted, and no attribution request is opened, until all three are done.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'glossary', 'min_published': 8,
    'title': 'Build the evergreen glossary',
    'body': ('{n} studies are published, enough for the evergreen glossary the founder accepted on '
             'December 9, 2026 and deferred until there was enough published research.\n\n'
             'Task: one glossary page (/glossary/) of the terms our published work uses (for example unit of account, '
             'transaction output, fee rate, dust, UTXO), each explained by its economic meaning first and its technical '
             'definition second, under the Audience and Language Standard (PLAYBOOK section 7c). Every definition comes from, '
             'or agrees with, the definition on a published page and links every study that uses the term; study pages link '
             'a term to its entry the first time it appears. No new claims, no "what we know" framing, no list of open '
             'questions. Add the page to the sitemap, llms.txt and the research catalogue; translations follow through the '
             'usual next-day run. An ordinary site pull request, merged by the agent once checks pass.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'measures-glossary', 'min_published': 8,
    'title': 'Publish the citable measures glossary (TEN operational definitions)',
    'body': ('{n} studies are published, the point the founder set on December 12, 2026 for a citable, '
             'versioned glossary of TEN\'s measures.\n\n'
             'First decide whether there are enough mature, reusable measures in measures.json to justify it (measures '
             'used by at least one published study, with coverage and limitations filled). If not, say so on this issue '
             'with the count and leave it open for the next milestone check; do not publish a thin glossary.\n\n'
             'Task: one page (/measures/), built from measures.json only (never retyped), labelled "TEN operational '
             'definitions", not universally accepted economic definitions; publishing it does not make them authoritative. '
             'Each entry: measure name and stable id, precise operational definition, calculation and classification rules, '
             'data requirements, known limitations and interpretive cautions, originating study (linked), and version '
             'history with the reason for each change. Make it independently citable: a stable version number for the '
             'glossary as a whole, a "Cite this glossary" block (BibTeX/RIS like the studies) and a Zenodo deposit with its '
             'own DOI through the existing archive workflow; every entry links its originating research. Distinct from the '
             'evergreen glossary of terms (label glossary), which explains words for readers; this page defines '
             'measures for researchers. An ordinary site pull request, merged by the agent once checks pass.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'people-list', 'min_published': 8,
    'title': 'Build the private people-and-communities list',
    'body': ('{n} studies are published, the gate the founder set on December 9, 2026 for the private '
             'people-and-communities list.\n\n'
             'Task, in the private research repository (outreach/people/), never in this public repository: a list of '
             'public accounts and communities whose readers are likely to value our published work (economists, data '
             'journalists, Bitcoin researchers, open-data and reproducibility groups), each with the public page it came '
             'from, its platform and the published studies it relates to. It is used only by automated channels: as a '
             'source of follow candidates for tools/distribute/follows.py (within its daily cap and veto list) and of show '
             'matching for podcast outreach. Not done: outreach emails, DMs, replies, relationship tracking, scoring people, '
             'or anything that names a person on the public site or in public logs. Keep a do-not-contact list; an opt-out '
             'is final. Agent-merged pull request in the research repository.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'footprint-report', 'min_published': 8,
    'title': 'Report the footprint: 8 studies are published',
    'body': ('{n} studies are published, the milestone the founder set on December 10, 2026: "8 studies '
             'plus a measurable footprint".\n\n'
             'Task: write a one-page footprint report for the founder from the monthly reports on the distribution-log '
             'branch (monitor/impact/ and monitor/readers/): each footprint measure defined in tools/monitor/readers.py '
             '(FOOTPRINT), its value at launch of reporting and now, month by month, using the definitions exactly as '
             'written (never redefined after the fact), plus which channels brought new and returning readers and '
             'subscribers. Say plainly where a source was not connected. Then propose, as recommendations only, which '
             'channels to keep, change or drop, and whether the pause on new marketing automation (founder rule, '
             'December 10, 2026) should end. Recommendations are not decisions until the founder records them.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'research-map', 'min_published': 20,
    'title': 'Build the visual research map and prepare the Hacker News post',
    'body': ('{n} studies are published, the checkpoint the founder set on December 10, 2026 for the visual '
             'research map and the first Hacker News post.\n\n'
             'Task 1, the visual research map (/map/): a static diagram of how our published work connects, drawn ONLY from '
             'declared relationships, as listed in /research/relations.json (study.json `related`, `addresses`, `connections`; '
             'plus `supersedes`). Nodes are publications (title, type badge, version, link); edges are labelled with their type '
             'and explanation. Substantiated relations are solid lines; untested connections are dashed and labelled as questions, '
             'not findings; pending edges (other end unpublished) are left out or visibly distinct (founder, December 11, 2026). '
             'Selecting an edge shows why it exists and what question it raises. Filter by territory. '
             'Group by the reader questions used for the reading paths. Never a "settled knowledge", "what we know" or '
             'knowledge-map framing: no verdict colours, no "proven" or "established" labels, nulls and inconclusive results '
             'shown exactly like positive ones, and each node carries its "what this does not show" line on hover or focus. '
             'Built at build time from the catalogue (no live data, no tracking), with a plain list version for screen readers '
             'and mobile. Before building, audit every published study.json `related` list for missing or one-sided links and '
             'fix them in the same pull request. An ordinary site pull request, merged by the agent once checks pass.\n\n'
             'Task 2, Hacker News (founder decision, December 10, 2026: post once 20 reports are published). Posting there is '
             'by hand only (automation is banned there and by our rules). Prepare ONE submission: the strongest published study '
             'or the research register, its own title (no editorialising), and a short first comment written as The Economic Node '
             'that states the finding with its "what this does not show" line and links the data and code. Send the founder, '
             'in one message, the paste-ready title, URL and comment, and suggest a weekday morning US time. Nothing else on '
             'Hacker News: no repeat posts, no vote requests, no other forums.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'mempool-data-request', 'min_published': 25,
    'title': 'Ask the founder about requesting mempool.space\'s historical data',
    'body': ('{n} studies are published, the checkpoint the founder set on December 11, 2026 for asking '
             'mempool.space for its historical mempool and fee-queue data, free, in return for attribution and promotion in a '
             'study (we run no mempool collector of our own). Task: draft, for the founder\'s approval only, (1) the economic '
             'question the data would answer, checked against the Roadmap and idea intake, (2) what history is needed, (3) the '
             'attribution and promotion offered, and (4) a short request written as The Economic Node. Nothing is sent until '
             'the founder approves it; outreach goes out only as The Economic Node.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'mempool-data-request-50', 'min_published': 50,
    'title': 'Ask the founder again about mempool.space\'s historical data (if still needed)',
    'body': ('{n} studies are published, the second checkpoint the founder set on December 11, 2026. '
             'If the request at 25 studies was not made or did not succeed and the data is still needed, repeat that task; '
             'otherwise close this issue with a note saying why.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}, {
    'label': 'syndication-outreach', 'min_published': 25,
    'title': 'Prepare the first syndication outreach batch',
    'body': ('{n} studies are published, the threshold the founder set on December 16, 2026 for syndication outreach '
             '(moved from 8 to 25).\n\nTask, in the private research repository (outreach/syndication/), never in this '
             'public repository:\n'
             '1. Refresh shortlist.md: check each outlet still exists, still covers money or Bitcoin, and still takes '
             'outside material. Organisations and public outlets only, through routes they publish themselves. Exclude '
             'anyone selling a Bitcoin product (exchanges, brokers, custodians, data vendors, funds, treasury companies '
             'and their media).\n'
             '2. Write one pitch per chosen outlet: one specific published study matched to its readers, offering '
             'republication of our CC BY 4.0 text and charts (credit and link to the study page; CC0 data), unchanged '
             'findings and limits, no payment either way. Signed by The Economic Node research team; no personal names.\n'
             '3. Open ONE pull request in the research repository with the batch (at most 3 sends a week) and send the '
             'founder its preview. Nothing is sent until the founder approves the batch; a decline is final.\n\n'
             'Opened automatically by tools/monitor/milestones.py (RUNBOOK.md, "Deferred work and its triggers").'),
}]


def published_count(root=ROOT):
    reg = json.load(open(os.path.join(root, 'studies.json'), encoding='utf-8'))
    return sum(1 for s in reg['studies'] if s.get('published') and (s.get('kind') or 'study') == 'study')


def gh(method, path, token, body=None):
    req = urllib.request.Request(f'https://api.github.com{path}', method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={'Authorization': f'Bearer {token}', 'Accept': 'application/vnd.github+json',
                                          'Content-Type': 'application/json', 'User-Agent': 'TheEconomicNode-milestones'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def _age_days(issue, now):
    opened = dt.datetime.fromisoformat(issue['created_at'].replace('Z', '+00:00'))
    return (now - opened).days


def run(n, env=os.environ, call=gh, dry=False, now=None):
    """Returns the list of (label, action) taken."""
    repo, token = env.get('GITHUB_REPOSITORY', 'theeconomicnode/theeconomicnode'), env.get('GITHUB_TOKEN', '')
    out = []
    today = (now or dt.datetime.now(dt.timezone.utc)).date()
    for m in MILESTONES:
        if m.get('not_before') and today < dt.date.fromisoformat(m['not_before']):
            out.append((m['label'], f'not yet: due from {m["not_before"]}'))
            continue
        if n < m['min_published']:
            out.append((m['label'], f'not yet: {n} of {m["min_published"]} published'))
            continue
        if dry or not token:
            out.append((m['label'], 'reached; would open the issue' + ('' if token else ' (no GITHUB_TOKEN)')))
            continue
        q = urllib.parse.quote(m['label'])
        last = call('GET', f'/repos/{repo}/issues?labels={q}&state=all&sort=created&direction=desc&per_page=1', token)
        if last:
            rep = m.get('repeat_days')
            age = _age_days(last[0], now or dt.datetime.now(dt.timezone.utc)) if rep and 'created_at' in last[0] else None
            if age is None or age < rep:
                out.append((m['label'], 'reached; issue already open or done'
                            + (f' (next in {rep - age} days)' if age is not None else '')))
                continue
        issue = call('POST', f'/repos/{repo}/issues', token,
                     {'title': m['title'], 'body': m['body'].format(n=n), 'labels': [m['label']]})
        out.append((m['label'], f'reached; opened {issue.get("html_url")}'))
    return out


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    n = published_count()
    for label, what in run(n, dry=a.dry_run):
        print(f'{label}: {what}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
