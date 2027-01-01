#!/usr/bin/env python3
"""
improve.py: the weekly "where each platform is succeeding or struggling" list inside the Monday metrics report.

Founder request, December 29, 2026: make the free analytics a standing loop. Each week, from the numbers metrics.py already
collected, say where each platform is doing well or badly (formats, hooks, posting times, opening seconds of video) and write
specific recommendations. This is part of the existing report: no new review stage, no new job. It only writes
recommendations. It changes no post, rule or schedule; the founder decides (PLAYBOOK.md section 13: results may change
presentation and timing, never topics, studies, findings or claim wording).

Noise rule: a group needs at least MIN_GROUP posts on the platform to be compared, and the gap between two groups must be at
least RATIO times, or it is called noise. With fewer, the report says so instead of guessing. Recommendations are rules,
not opinions: every line names the numbers it rests on. Posts are compared by r['week1'] (metrics.prepare: the numbers at 7 to
14 days old); a post without them is left out, never counted as zero.
"""
import math, statistics

MIN_GROUP = 8
RATIO = 1.5          # best group's median must be at least this many times the worst's
MIN_BEST = 2         # ... and at least this many interactions, so 0.5 vs 0.2 is never a finding
ALPHA = 0.05         # shared across the comparisons made in one run (Bonferroni), so a lucky split is rare
DIMENSIONS = ('format', 'opening', 'length', 'visual', 'angle', 'link_position', 'kind', 'daypart', 'weekday')
SUGGEST = {
    'format': 'use {best} more often on {pl} and {worst} less',
    'opening': 'on {pl}, open with the "{best}" form more often than "{worst}" (presentation only; the claim and its strength do not change)',
    'length': 'on {pl}, favor {best} posts over {worst} ones',
    'visual': 'on {pl}, prefer posts with {best} over {worst}',
    'angle': 'give {pl} more {best} posts and fewer {worst}',
    'link_position': 'on {pl}, put the link {best}',
    'kind': 'on {pl}, lean toward {best} posts over {worst}',
    'daypart': 'on {pl}, move posts toward the {best} (UTC) and away from the {worst}',
    'weekday': 'on {pl}, favor {best} over {worst} for the slots that can move',
}


def interactions(c):
    return sum(c.get(k, 0) for k in ('likes', 'reposts', 'replies', 'quotes'))


def group_labels(labels):
    """[(label, value)]. An arm means something only inside its own experiment, so the two are one group."""
    # "hook" is the pre-January-2027 label (a figure anywhere in the text counted as a number hook). It stays visible in the report's
    # label table but is never compared or recommended on: "opening" (hooks.py, from the first sentence) replaces it.
    out = [(k, v) for k, v in labels.items() if k not in ('experiment', 'arm')]
    if labels.get('experiment') and labels.get('arm'):
        out.append((f'experiment {labels["experiment"]}', labels['arm']))
    return out


def daypart(when):
    h = when.hour
    return 'night 00-06' if h < 6 else 'morning 06-12' if h < 12 else 'afternoon 12-18' if h < 18 else 'evening 18-24'


def _groups(rows, dim):
    g = {}
    for r in rows:
        if dim == 'daypart':
            v = daypart(r['scheduled'])
        elif dim == 'weekday':
            v = f'{r["scheduled"]:%a}'
        elif dim == 'kind':
            v = r.get('kind')
        else:
            v = r['labels'].get(dim)
        if v:
            g.setdefault(str(v), []).append(interactions(r['week1']))
    return g


def rank_p(a, b):
    """Two-sided p-value of a rank-sum (Mann-Whitney) test, normal approximation with a tie correction."""
    n1, n2 = len(a), len(b)
    allv = sorted(a + b)
    ranks = {}
    i = 0
    while i < len(allv):
        j = i
        while j + 1 < len(allv) and allv[j + 1] == allv[i]:
            j += 1
        ranks[allv[i]] = (i + j) / 2 + 1
        i = j + 1
    u = sum(ranks[x] for x in a) - n1 * (n1 + 1) / 2
    n = n1 + n2
    ties = sum((allv.count(v) ** 3 - allv.count(v)) for v in set(allv))
    var = n1 * n2 / 12 * ((n + 1) - ties / (n * (n - 1)))
    if var <= 0:
        return 1.0
    z = abs(u - n1 * n2 / 2) / math.sqrt(var)
    return math.erfc(z / math.sqrt(2))


def platform_hits(pl, rows):
    """Comparisons that clear the noise rule on one platform: [(dim, best, worst, med_best, med_worst, n_best, n_worst)]."""
    out = []
    for dim in DIMENSIONS:
        g = {k: v for k, v in _groups(rows, dim).items() if len(v) >= MIN_GROUP}
        if len(g) < 2:
            continue
        med = {k: statistics.median(v) for k, v in g.items()}
        best, worst = max(med, key=med.get), min(med, key=med.get)
        if (med[best] >= MIN_BEST and med[best] >= RATIO * max(med[worst], 0.01)
                and rank_p(g[best], g[worst]) < ALPHA / len(DIMENSIONS)):
            out.append((dim, best, worst, med[best], med[worst], len(g[best]), len(g[worst])))
    return out


# PILOT 1 (GPT+Claude vote creative-loop r2, January 1, 2027): the only test that can ever support a lesson. One contrast fixed in
# advance, existing supporting slots only, a fixed window of fresh posts, a minimum absolute effect. The report states the numbers
# and their uncertainty; it never confirms anything by itself. A lesson needs this AND a Claude-GPT vote (LEARNINGS.md).
PILOT = {'dim': 'opening', 'a': ('comparison', 'expectation'), 'b': ('finding',), 'slot': 'follow-up',
         'start': '2027-01-05', 'window_days': 28, 'min_abs_gain': 2.0}   # mean interactions per post at 7-14 days


def pilot_report(rows, pl, today=None):
    """Descriptive numbers for Pilot 1 on one platform: posts with a current-version label, slot follow-up, sent inside the window.
    Returns None when either arm is empty. Interval: bootstrap 95% of the difference in mean interactions (fixed seed)."""
    import datetime as dt, random
    start = dt.date.fromisoformat(PILOT['start']); end = start + dt.timedelta(days=PILOT['window_days'])
    a, b = [], []
    for r in rows:
        if not r.get('label_version') or r['labels'].get('slot') != PILOT['slot'] or not (start <= r['sent'].date() < end):
            continue
        v = r['labels'].get(PILOT['dim'])
        (a if v in PILOT['a'] else b if v in PILOT['b'] else []).append(interactions(r['week1']))
    if not a or not b:
        return None
    diff = statistics.mean(a) - statistics.mean(b)
    rng = random.Random(1)
    boots = sorted(statistics.mean(rng.choices(a, k=len(a))) - statistics.mean(rng.choices(b, k=len(b))) for _ in range(2000))
    return {'n_a': len(a), 'n_b': len(b), 'diff': diff, 'lo': boots[50], 'hi': boots[1949],
            'meets_effect': diff >= PILOT['min_abs_gain'] and boots[50] > 0}


def platform_lines(pl, rows):
    """Recommendation lines for one platform ([] when nothing clears the noise rule)."""
    return [f'**{pl}, {dim.replace("_", " ")}:** "{best}" posts got a median of {mb:g} interactions ({nb} posts) against '
            f'{mw:g} for "{worst}" ({nw} posts), a gap too big to be luck at this size. **Descriptive only, not a lesson**: a lesson needs the predefined pilot and a Claude-GPT vote (LEARNINGS.md). Suggestion: '
            + SUGGEST[dim].format(pl=pl, best=best, worst=worst) + '.'
            for dim, best, worst, mb, mw, nb, nw in platform_hits(pl, rows)]


def cross_lines(by_platform):
    """A pattern that clears the noise rule on two or more platforms is the best guide for a platform with no numbers of its
    own to judge by (X numbers arrive late and cost money): offered as a test there, never as a finding about it."""
    seen = {}
    for pl, hits in by_platform.items():
        for dim, best, worst, *_ in hits:
            seen.setdefault((dim, best, worst), []).append(pl)
    return [f'**Holds on {len(pls)} platforms ({", ".join(sorted(pls))}), {dim.replace("_", " ")}:** "{best}" beat "{worst}" on each. '
            f'Suggestion: test it on X, where the numbers come late and cost money; treat the result as one more data point, '
            f'not proof that X behaves the same.'
            for (dim, best, worst), pls in sorted(seen.items()) if len(pls) >= 2]


def video_lines(recs):
    """Opening-seconds lines from YouTube retention and from Buffer's average watch time on TikTok and Instagram."""
    out = []
    yt = [r for r in recs if r['platform'] == 'youtube' and r.get('yt', {}).get('retention')]
    halves = [r['yt']['half_left_at'] * r['yt']['length_s'] for r in yt
              if r['yt'].get('half_left_at') is not None and r['yt'].get('length_s')]
    if len(yt) >= MIN_GROUP and halves:
        out.append(f'**YouTube, opening seconds:** across {len(yt)} videos the median video had lost half its viewers by '
                   f'{statistics.median(halves):.0f} seconds. Suggestion: the finding and the number go in the first '
                   f'{max(3, round(statistics.median(halves) * 0.6)):.0f} seconds, before any setup.')
    elif yt:
        out.append(f'**YouTube, opening seconds:** {len(yt)} video(s) have retention so far; fewer than {MIN_GROUP}, so '
                   'the pattern is not yet readable.')
    for pl in ('tiktok', 'instagram'):
        v = [r['buf']['metrics']['averageTimeWatched'] for r in recs
             if r['platform'] == pl and r.get('buf', {}).get('metrics', {}).get('averageTimeWatched')]
        if len(v) >= MIN_GROUP:
            out.append(f'**{pl}, watch time:** the median video was watched {statistics.median(v):.0f} seconds on average '
                       f'({len(v)} videos). Suggestion: whatever must be understood goes inside that window.')
        elif v:
            out.append(f'**{pl}, watch time:** {len(v)} video(s) with watch time so far; fewer than {MIN_GROUP}, so noise.')
    return out


def recommendations(recs, visits=None, today=None):
    """Markdown lines for the section. recs: metrics.py records (counts, labels, scheduled, kind, optional yt/buf)."""
    got = [r for r in recs if r.get('week1')]
    L = ['## Recommendations: where each platform is working or struggling', '',
         'Written from this week\'s numbers by fixed rules, for the founder to decide. Nothing here changes a post, a rule or '
         f'the schedule on its own. A comparison needs at least {MIN_GROUP} posts in each group and a gap of '
         f'{RATIO:g} times or more that a rank test says is not luck; anything smaller is noise and is left out. Only presentation and timing are '
         'ever recommended, never topics or claims (PLAYBOOK.md section 13).', '']
    lines, status, hits = [], [], {}
    for pl in sorted({r['platform'] for r in got}):
        rows = [r for r in got if r['platform'] == pl]
        inter = [interactions(r['week1']) for r in rows]
        quiet = sum(1 for x in inter if x == 0)
        status.append(f'- **{pl}:** {len(rows)} post(s) with one-week numbers, median {statistics.median(inter):g} interactions, '
                      f'{quiet} with none.' + ('' if len(rows) >= MIN_GROUP else f' Fewer than {MIN_GROUP} posts: noise.'))
        if len(rows) >= MIN_GROUP and quiet / len(rows) >= 0.75:
            lines.append(f'**{pl}, struggling:** {quiet} of {len(rows)} posts got no interactions. Suggestion: look at '
                         'whether the format fits the platform before posting more of it; the cause is not in these numbers.')
        hits[pl] = platform_hits(pl, rows)
        lines += platform_lines(pl, rows)
    for pl in sorted({r['platform'] for r in got}):
        pr = pilot_report([r for r in got if r['platform'] == pl], pl)
        if pr:
            lines.append(f'**{pl}, Pilot 1 (descriptive; comparison or expectation opening against plain finding, follow-up slots, from {PILOT["start"]}):** '
                         f'{pr["n_a"]} against {pr["n_b"]} posts, difference in mean interactions {pr["diff"]:+.1f} (95% range {pr["lo"]:+.1f} to {pr["hi"]:+.1f}); '
                         f'the pilot asks for at least +{PILOT["min_abs_gain"]:g}. Nothing is confirmed by this line.')
    lines += cross_lines(hits)
    lines += video_lines(recs)
    if visits:
        for ch, label in (('Bluesky', 'bluesky'), ('X', 'x'), ('Nostr', 'nostr'), ('Mastodon and the fediverse', 'mastodon'),
                          ('TikTok', 'tiktok'), ('Instagram', 'instagram'), ('Threads', 'threads'), ('Facebook', 'facebook')):
            sent = sum(1 for r in recs if r['platform'] == label)
            if sent >= MIN_GROUP and visits['this'].get(ch, 0) + visits['prev'].get(ch, 0) == 0:
                lines.append(f'**{ch}, visits:** {sent} posts in 90 days and no visits to the site in the last 14 days. '
                             'Suggestion: check that the link sits where readers see it (link position).')
    L += ['### What to look at', ''] + (status or ['- No posts with one-week numbers yet.']) + ['']
    L += ['### Recommendations', ''] + ([f'{i}. {t}' for i, t in enumerate(lines, 1)] or
          ['None this week: no comparison cleared the noise rule. Keep posting as planned and let the groups fill.']) + ['']
    return L
