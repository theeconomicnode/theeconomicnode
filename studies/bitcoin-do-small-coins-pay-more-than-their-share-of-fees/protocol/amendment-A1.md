# PF113 amendment A1: the full-pass and analysis code (December 20, 2026)

Authority: the founder authorised the full historical pass on Dec 20, 2026 at 16:47Z ("yes do F113"). That is step 6
of the protocol's sequence. The frozen text (PF113-protocol.md, frozen Dec 17, 2026) says that the analysis code "is NOT
yet written and needs its own manifest amendment before any run". This file is that amendment. It changes no
hypothesis, threshold, primary year, eligibility rule, band, sensitivity or decision rule. It names the code and records
every convention the code had to settle. It is stamped (protocols/MANIFEST-PF113-A1.txt) before any result exists, and
the confirmatory analysis runs only through the run gate once that stamp is in a Bitcoin block.

## Code (hashes in protocols/MANIFEST-PF113-A1.txt)
- tools/pF113/pass113.py and run_pf113.py: the versions from the evening of Dec 17 (commit 936dba1), used as they are. The
  Dec 17 validation runs used the earlier versions (pass113 e889928b…, run_pf113 28c380df…;
  gates/study-F113/validation-early-result.md and validation-16-dump-and-fee-checks.md). Since then the code gained
  functions: state serialisation for restarts, the publication-suppression accounting, BIP30 detection and a chunk test
  in the validation mode. One line of the accumulator changed: the coinbase flag of a year-end cell is stored as 0 or 1.
  The fee allocation, the alive convention and the dump reader are byte-for-byte the code that passed.
- tools/pF113/full113.py: new. It handles the year ends, the dump read, the chunked restartable block pass, the
  pass-level checks and the analysis.
- tools/pF113/test_pass113.py and test_full113.py: tests on synthetic data only. test_full113.py runs the whole pipeline
  on a synthetic chain served by a fake node: genesis, unspendable outputs, a same-block create-and-spend, unclaimed
  subsidy, a duplicate coinbase and a Core-format dump. It requires every check to pass, chunked and single-chunk runs
  to agree exactly, a lost chunk to be rescanned on restart, and a tampered dump or a wrong BIP30 case to fail. It also
  runs the analysis on hand-built accumulators with a planted effect (R = 50: SUPPORTED, HOLDS), a null (R = 1: NOT
  SUPPORTED) and two ineligible primary years (INCONCLUSIVE).
- pc/pF113-run.sh: the runner. Steps 1 to 4 gather and check data. Step 5, the analysis, runs once through the run gate.

## Conventions settled by the code (none uses any result)
1. **End height E** is the base height of one UTXO dump taken at the current tip when the run starts. The pass reads
   blocks 0..E. The check fails if the block hash at E changes before the pass ends (a reorganisation).
2. **Year of a block**: E_Y is the last height whose timestamp is at or before Dec 31 23:59:59 UTC of Y, using the
   running maximum, as validated. A block counts in year Y if E_{Y-1} < h <= E_Y. Where block timestamps run out of
   order across New Year, this height boundary decides, so that every block sits in exactly one year.
3. **BIP30**: in Bitcoin's history, two coinbase transactions repeated an earlier, still-unspent coinbase txid
   (heights 91842 and 91880 overwrote 91812 and 91722). The older outputs leave the UTXO set at the later block. They
   are treated as alive from creation until the block before the overwrite (the section 1 convention, with the
   overwrite as the "spend") and listed as a named item ("BIP30-removed"). The code checks that the two txids are
   equal. It fails the pass if the events differ from these two, each of 50 BTC.
4. **Single-count check** (section 1): an order-free 128-bit hash sum over outpoints. It adds each output entering
   the set and subtracts each spent input, each coin in the dump and each BIP30-removed output. The check requires the
   sum to be zero and outputs created = inputs spent + coins in the dump + BIP30-removed. Outpoints are never stored or
   written.
5. **Immature coinbase**: a coinbase output aged 0 to 99 blocks at the end of a block (the code's age edge at 100
   blocks). Sensitivity (b) removes these block-ends from the time-weighted denominator.
6. **Accounting** (section 4), per snapshot: total UTXO value; immature coinbase; mature; value in suppressed cells;
   residual. Not in the set, as a separate table: genesis output, unspendable outputs (OP_RETURN or scripts over 10,000
   bytes), BIP30-removed, unclaimed subsidy. The identity UTXO total = subsidy claimed − genesis − unspendable −
   BIP30-removed must hold to 0 sats at every snapshot. Zero-value outputs are counted by year and output type, inside
   and outside the set.
7. **Eligibility** (draft F113-12 section 5, accepted): fees are at least 1% of the year's miner revenue (all coinbase
   outputs); at least 1,000 spent inputs below 0.01 BTC in the year; at least 10,000 coins below 0.01 BTC held at the
   year end.
8. **Bootstrap**: the validated pass113 procedure (seed 20261217, numpy default_rng, 10,000 replications, block
   resampling with the denominator fixed), drawn 100 replications at a time to keep memory small. The draws are
   identical to the one-shot version, and a test checks it.
9. **A sensitivity that cannot be computed** (a band with no stock) counts as weakening, never as holding.
10. **Concentration tables** (draft section 6): shares of the year's fees from the top 1% of blocks, the top 10 and
    100 blocks, the top 10 UTC days (by block timestamp) and the top 100 transactions (fee values only). The stress
    test (e) removes the top 1% of blocks by attributed fees from the fee shares only.
11. **Descriptive** (not a test): the share of fees paid by coins aged 5 years (262,800 blocks) or more.

## Validation scope, stated plainly
The open items in validation-16 (BIP30, multi-year snapshots on real data, suppressed-cell accounting) are not
validated on real data beforehand. Instead they are checks inside the full pass itself, and the analysis is blocked
unless every one passes: reconciliation to 0 sats at every year-end snapshot, the single count, the named-items
identity, the two BIP30 events, the publication accounting, an unchanged end block, and zero allocation failures. A
failed check stops the run before any result and is pushed as failed, never corrected.

A rehearsal on explored data (process/freeze-readiness.md) is not possible for this study. Its exploration read
discovery-sample aggregates, not a chain pass, and the protocol was frozen on Dec 17, before the Dec 19 rule. The
rehearsal's purpose is covered here by the synthetic end-to-end test and by simulations with 200 draws each (noisy
per-block shares, heavy-tailed block fees, 2,000 blocks per year, 1,000 bootstrap replications): null R = 1 gave
SUPPORTED 0 of 200; R = 2 (below the bar) gave SUPPORTED 0 of 200; a planted R = 5 gave SUPPORTED 200 of 200.

Evidence class: as recorded for F113 at its opening. This amendment does not change it.
