#!/usr/bin/env python3
"""Monthly review budget guard (founder, Dec 30, 2026): total OpenAI spend must not pass $100 a month, and when the budget
runs short the nightly review simply runs slower: pages wait for a later night, nothing is skipped.

  python3 tools/translate/spend_guard.py allowance          # dollars the nightly translation batch may spend tonight
  python3 tools/translate/spend_guard.py status             # month to date, budget, allowance (for the run log)

Rule: translation reviews get TRANSLATION_BUDGET dollars a month (the $100 ceiling minus a reserve for post reviews, the PC
review runner and reviewer evals). Tonight's allowance is what is left of that budget divided by the nights left in the
month (tonight included), so a night that spends little leaves more for the next and a spike is paid back by quieter nights.
Month to date is read from the review records committed on main this month (git history, so a review that was overwritten
by a restart still counts), priced at the billed cache rates when the record keeps its raw usage.
An urgent manual submit is not limited (the guard is for the nightly run only)."""
import calendar, datetime as dt, io, json, os, subprocess, sys

MONTH_CEILING = 100.0       # founder, Dec 30, 2026: never over $100 a month in total
RESERVE = 40.0              # posts (about $25), PC review bundles (about $10), reviewer evals (capped $3 a run, about $5)
TRANSLATION_BUDGET = MONTH_CEILING - RESERVE
USD_PER_1K_INPUT_TOKENS = 0.0025   # measured Dec 26-28 2026: batch cost per review including the answer, per 1,000 prompt tokens
GUARD_FROM = dt.date(2027, 1, 1)   # the ceiling starts with January 2027 (December's backlog and rebuilds are already spent)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def record_cost(d):
    """Dollars one translation review record cost: raw usage at the billed batch rates when kept, else its own figure."""
    u = d.get('usage')
    if u and d.get('model') == 'gpt-6.2-sol':
        pd = u.get('prompt_tokens_details') or {}
        cached, write = pd.get('cached_tokens', 0), pd.get('cache_write_tokens', 0)
        return ((u.get('prompt_tokens', 0) - cached - write) + 0.1 * cached + 1.25 * write + 5 * u.get('completion_tokens', 0)) / 1e6
    return float(d.get('cost_usd') or 0)


def month_spend(month, ref='origin/main', cwd=ROOT):
    """Translation review dollars recorded in the given month (YYYY-MM): every committed version of every review record
    (a restart overwrites the file, git keeps each), on main and on the open translation pull request branches (results are
    committed there and reach main only at merge), including each minimal-diff review kept in delta_reviews, plus the
    estimated cost of batches submitted this month that are still waiting for their results."""
    since = month + '-01'
    log = subprocess.run(['git', 'log', ref, '--remotes=origin/claude/translations-*', f'--since={since}', '--format=C %H', '--name-only', '-z',
                          '--diff-filter=AM', '--', 'translations/**/review-*.json', 'translations/review-*.json'], cwd=cwd, capture_output=True, text=True)
    if log.returncode: raise RuntimeError(log.stderr[:300])
    pairs, commit = [], None
    for tok in log.stdout.split('\0'):
        for line in tok.split('\n'):
            if line.startswith('C '): commit = line[2:]
            elif line.strip(): pairs.append((commit, line.strip()))
    total = 0.0
    if pairs:
        data = subprocess.run(['git', 'cat-file', '--batch'], cwd=cwd, input=''.join(f'{c}:{p}\n' for c, p in pairs).encode(), capture_output=True).stdout
        buf, seen = io.BytesIO(data), set()
        for _ in pairs:
            head = buf.readline().decode().split()
            if len(head) < 3 or head[1] == 'missing': continue
            blob = buf.read(int(head[2])); buf.read(1)
            try: d = json.loads(blob)
            except ValueError: continue
            for r in [d] + [x for x in d.get('delta_reviews') or [] if isinstance(x, dict)]:
                if not str(r.get('date', '')).startswith(month) or 'cost_usd' not in r: continue
                k = (d.get('page'), d.get('lang'), r.get('translation_sha256') or d.get('translation_sha256'), r.get('round'), r.get('date'), r.get('tokens_in'), r.get('cost_usd'))
                if k in seen: continue
                seen.add(k); total += record_cost(r)
    refs = subprocess.run(['git', 'for-each-ref', '--format=%(refname)', 'refs/remotes/origin/claude/translations-*'], cwd=cwd, capture_output=True, text=True).stdout.split()
    for r in refs:   # a batch still out (its results are not committed yet) counts at its estimated cost
        st = subprocess.run(['git', 'show', f'{r}:translations/_batch.json'], cwd=cwd, capture_output=True, text=True)
        if st.returncode: continue
        try: b = json.loads(st.stdout)
        except ValueError: continue
        if str(b.get('submitted', '')).startswith(month): total += sum(estimate(it.get('bytes', 0)) for it in b.get('items') or [])
    return total


def allowance(spent, today=None, budget=TRANSLATION_BUDGET):
    """What tonight's nightly batch may spend: the budget left, spread over the nights left this month (tonight included)."""
    today = today or dt.datetime.now(dt.timezone.utc).date()
    nights_left = calendar.monthrange(today.year, today.month)[1] - today.day + 1
    return max(0.0, (budget - spent) / nights_left)


def estimate(size_bytes):
    """Rough batch cost of one review from the bytes sent (system prompt included, about 4 bytes a token)."""
    return size_bytes / 4 / 1000 * USD_PER_1K_INPUT_TOKENS


def choose(items, allow):
    """Items (dicts with page, lang, bytes) to send tonight within the allowance, the rest wait for a later night.
    Study pages first (live research), then the cheapest first so more pages get through. An item is sent only if it fits in
    what is left of the allowance; when nothing is sent yet, one item may still go if the allowance covers at least half of
    it (a page is never split), so a small allowance cannot starve the queue for ever. Returns (send, wait, estimated dollars)."""
    order = sorted(items, key=lambda i: (0 if str(i.get('page', '')).startswith('/research/') else 1, i.get('bytes', 0)))
    send, wait, used = [], [], 0.0
    for it in order:
        cost = estimate(it.get('bytes', 0))
        if allow <= 0 or (used + cost > allow and not (not send and allow >= cost / 2)): wait.append(it); continue
        send.append(it); used += cost
    return send, wait, used


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'status'
    today = dt.datetime.now(dt.timezone.utc).date()
    spent = month_spend(today.strftime('%Y-%m'))
    allow = allowance(spent, today) if today >= GUARD_FROM else None   # before January: no limit
    if cmd == 'allowance': print('none' if allow is None else f'{allow:.2f}')
    else:
        print(f'Translation reviews this month so far (main): ${spent:.2f} of ${TRANSLATION_BUDGET:.0f} '
              f'(ceiling ${MONTH_CEILING:.0f} in total, ${RESERVE:.0f} reserved for posts, PC bundles and evals); tonight may spend ' + ('anything (the guard starts January 1, 2027).' if allow is None else f'${allow:.2f}.'))


if __name__ == '__main__':
    main()
