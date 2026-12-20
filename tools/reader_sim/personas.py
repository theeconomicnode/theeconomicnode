#!/usr/bin/env python3
"""Draw simulated newcomer readers for the reader simulation (tools/reader_sim/README.md).

    python3 tools/reader_sim/personas.py [--n 12] [--seed 20261220]

Prints one reader per line. The same seed gives the same readers, so two versions of a page are read by the same people.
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


def draw(n=12, seed=20261220):
    rnd = random.Random(seed)
    return [f'R{i + 1}: {rnd.choice(AGES)}-year-old {rnd.choice(JOBS)}; {rnd.choice(READING)}; '
            f'patience {rnd.choice(PATIENCE)}; {rnd.choice(MOTIVE)}' for i in range(n)]


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--n', type=int, default=12)
    ap.add_argument('--seed', type=int, default=20261220)
    a = ap.parse_args()
    print('\n'.join(draw(a.n, a.seed)))
