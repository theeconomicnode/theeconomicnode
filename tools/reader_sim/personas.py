#!/usr/bin/env python3
"""Draw simulated newcomer readers for the reader simulation (tools/reader_sim/README.md).

    python3 tools/reader_sim/personas.py [--n 12] [--seed 20261220]
    python3 tools/reader_sim/personas.py --experts

Prints one reader per line. The same seed gives the same readers, so two versions of a page are read by the same people.
--experts prints the fixed expert panel instead (one line each: id, who they are, how they arrived), for brief_expert.txt.
"""
import argparse, random

AGES = [17, 19, 24, 29, 34, 41, 47, 52, 58, 63, 68, 74]
JOBS = ['hospital nurse', 'university student', 'retired teacher', 'bakery owner', 'civil engineer', 'delivery driver',
        'accountant', 'graphic designer', 'electrician', 'stay-at-home parent', 'sales assistant', 'lawyer', 'farmer',
        'call-centre worker', 'journalist']
PATIENCE = ['about 2 minutes', 'about 3 minutes', 'about 5 minutes', 'about 6 minutes', 'about 10 minutes',
            'as long as it stays clear and interesting']
READING = ['reads English as a second language at about grade 7', 'average reader, dislikes jargon',
           'strong reader, numerate', 'average reader, weak on statistics and percentages',
           'strong reader, not numerate', 'skims, scrolls past tables and dense paragraphs']
MOTIVE = ['wants to know "what does this mean for me"', 'mildly curious about money and economics',
          'sceptical of bitcoin', 'only reading as a favour to the friend', 'likes surprising facts',
          'wants to judge whether the claim is believable']

# The expert panel (founder, Dec 20, 2026): five fixed readers for "Methods and full results" and "Research materials,
# code and data". Each is (who they are and what they read for, how they arrived at the page).
EXPERTS = {
    'E1': ("Academic monetary economist, 46, associate professor; publishes on money demand, currency substitution and payment systems; knows econometrics well; knows Bitcoin only in outline (blocks, transactions, miners) and no on-chain analytics vocabulary. Skeptical of crypto 'research' from non-academic sources. Reads for: the economic question, identification, how it relates to the literature, effect size with interval.",
           "a co-author pasted the link in an email: 'saw this, is it usable as a citation for our paper?'"),
    'E2': ("Quantitative researcher, 34, PhD in statistics, works at a trading firm on crypto market data. Reads for: exact estimator, sample size, null model, multiple-testing control, robustness checks, whether the data file and code let them rerun it in an afternoon. Impatient with prose; scans for numbers, tables and formulas. Knows Bitcoin data well (UTXOs, outputs, fees, mempool).",
           "it came up in a search while checking whether anyone had already measured this."),
    'E3': ("Data journalist, 39, on the economics desk of a national newspaper; strong on statistics for a journalist, not a specialist in Bitcoin. Reads for: one quotable number with its caveat, who is behind this and who pays, whether an independent expert could check it, whether the chart and data can be reused and how to credit, a contact. Has been burned by crypto PR dressed as research.",
           "a source posted the link on social media; they are considering one paragraph about it in a story due tomorrow."),
    'E4': ("Journal referee, 52, professor of financial econometrics; referees for finance and economics journals, including papers using blockchain data. Reads as if refereeing: pre-registration credibility, exact hypotheses and decision rules, estimator and standard errors, robustness, data provenance, replication package, conflicts of interest, whether claims match evidence. Notices any gap between summary wording and results tables.",
           "a PhD student cited it in a draft and they want to know whether it can stand as a reference."),
    'E5': ("Bitcoin protocol developer and long-time node operator, 37; contributes to open-source wallet software. Knows consensus rules, UTXO model, script types, fee market, difficulty adjustment, coinjoin, exchange batching and change detection in depth; little formal statistics or economics. Reads for: are the technical terms right, are known on-chain confounders handled (change outputs, exchange consolidation, batching, coinjoin, inscriptions, dust), which node software and data extraction, can they rerun it against their own node.",
           "someone posted it on a developer mailing list asking 'is this right?'"),
}


def draw(n=12, seed=20261220):
    rnd = random.Random(seed)
    return [f'R{i + 1}: {rnd.choice(AGES)}-year-old {rnd.choice(JOBS)}; {rnd.choice(READING)}; '
            f'patience {rnd.choice(PATIENCE)}; {rnd.choice(MOTIVE)}' for i in range(n)]


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=12)
    ap.add_argument('--seed', type=int, default=20261220)
    ap.add_argument('--experts', action='store_true', help='print the fixed expert panel')
    a = ap.parse_args()
    print('\n'.join(f'{k}\t{who}\t{how}' for k, (who, how) in EXPERTS.items()) if a.experts else '\n'.join(draw(a.n, a.seed)))
