# How big a bite do Bitcoin fees take from small amounts? (v1.2)

A study by The Economic Node. The page for readers, with the DOI of every version: https://theeconomicnode.com/research/bitcoin-fees-weigh-most-on-small-transactions/

## Rerun the published tables and charts

From this folder:

    mkdir -p /tmp/rerun && TZ=UTC SOURCE_DATE_EPOCH=0 python3 -I -B code/rebuild.py /tmp/rerun

This reads the files in `data/` and writes 22 files into `/tmp/rerun`, a folder outside the package (a file added inside the package would no longer match its signed list of files). Each one should be identical, byte for byte, to the file of the same name in `outputs/`:

- `outputs/annual.csv`
- `outputs/annual.svg`
- `outputs/bands.csv`
- `outputs/burden.svg`
- `outputs/composition.svg`
- `outputs/elasticity.svg`
- `outputs/episodes.csv`
- `outputs/events.csv`
- `outputs/fee_rule_full_chain.csv`
- `outputs/feerate.svg`
- `outputs/gaps.svg`
- `outputs/large_reference.csv`
- `outputs/mechanism.svg`
- `outputs/months.csv`
- `outputs/pricecheck.svg`
- `outputs/results008b.json`
- `outputs/sensitivities.csv`
- `outputs/share2021.svg`
- `outputs/spikes.svg`
- `outputs/tests.json`
- `outputs/yardstick.svg`
- `outputs/yearly.csv`

It needs Python 3 and nothing else: no packages to install and no internet connection.
This is how our own checks run it on every change to the site (`tools/rebuild_check.py` in the public repository).
To compare the two folders: `diff -r outputs /tmp/rerun`. No output means every file matches.

## What a rerun checks, and what it does not

It checks that the published tables and charts follow from the data files in this package.
It does not repeat the first step, which read Bitcoin's full record on our own node to produce those data files. The code for that step is published with the study and the plan it followed is in `protocol/`; repeating it needs a Bitcoin full node.
It does not check whether the method is the right one. The reviews in `reviews/` and our answers to them cover that.

## What is in this folder

- `study.json`: the study's details in one file (question, finding, limits, sources, versions).
- `data/`: the data behind every published number, with column notes in `data/README.md`.
- `code/`: the code. `rebuild.py` is the one to run.
- `outputs/`: the published tables and charts.
- `protocol/`: the plan, fixed before the results were seen.
- `reviews/`: the reviews and our answers.
- `codecheck.yml`: the list of files a rerun must recreate, for an outside reproducibility check.
- `SHA256SUMS` and `SHA256SUMS.sig`: fingerprints of every file, and our signature on them.
- `LICENSE.md`: text and charts CC BY 4.0, code MIT, data CC0 1.0.

Found a mismatch or an error? Tell us: https://theeconomicnode.com/contact/
