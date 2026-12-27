# P078 freeze record: fee concentration, first locked test, Dec 26, 2026

**Approved by the founder** Dec 26, 2026, 14:07Z, in writing: "Approve A. Freeze #78 now. Freeze #78 using the exact file set and SHA-256 hashes in the December 26 freeze file. Preserve all recorded limitations, including the same-model-family second-code check, the post-result 2016-2025 rescore, and the untested real-table Gate 4B. Do not modify the frozen protocol after the result is seen." (Option A of the freeze file project files research/study-78/78-freeze-file-2026-12-26.md.) The exact frozen files and hashes are in protocols/MANIFEST-P078.txt (37 files; the 36 of the freeze file's section 7 plus gates/p078/rehearsal.json, taken last). The files count as frozen for a run only once that manifest's Bitcoin timestamp is in a block (tools/stamp/run_gate.py).

Study #78: "Is bitcoin's fee income carried by a few transactions and a few days?" Nothing in this record is a result of the study. No held-out (`in_sample == 0`) row has been read by any check listed here.

## 1. What is frozen
The 37 files of protocols/MANIFEST-P078.txt, byte for byte as hashed there, and nothing else:
- the held-out analysis `tools/p078/heldout_claims.py` with `explore/p078/analysis/claims.py` and the reference values `tools/p078/reference.json` (the discovery values copied from the seen qf078_07 and qf078_08 results); the held-out reader is `heldout_claims.py` itself (it reads the kept table, `txs/in_sample == 0`, 2016 to 2025, before 2025-12-18);
- the design (v7, accepted Dec 23), the frozen-script status note, the definitions and second-code note (`process/measurement-definitions-and-second-code-check.md`);
- the kept-table counts and code quoted for gate 4A (`counts_by_year.json`, `counts_by_year.py`, `kept_scan.py`, the table `MANIFEST.json`) and `gates/p078/gate-4A.json`;
- the rehearsal evidence (synthetic tests, simulation, the Dec 25 run record, `gates/p078/rehearsal.json`), the three second-code checks and their real-table records, and the rehearsal and check runners as hashed evidence.

Claims, margins, thresholds, the 4B stop rules (share band 0.95% to 1.05%, 5-sigma tests, busy-day rule, structural checks) and the wording rule are those of design note v7 and freeze file section 2, restated there. Nothing is changed by this record.

## 2. What the freeze commits us to
- The files and hashes are fixed. A later change is a new dated amendment, stamped before any result is seen, never an edit (AGENTS.md rule 3).
- The held-out rows are read once, by the frozen code through `tools/stamp/run_gate.py run`, logged in `gates/p078/` with code, data and output hashes. After they are opened they count as explored data for every later question (`process/held-out-confirmation.md`).
- **Gate 4B runs first** (the first output of the frozen run is `diagnostic_4b.json`, discovery 1% against held-out 99%). If its predeclared discrepancy conditions are met, the run stops with nothing scored (exit 3). A stop is a designed outcome, reported as such, and is not a verdict on the study.
- Every result is reported: pass, fail on any claim, or a 4B stop. No claim is re-scored, no margin moved, no year dropped afterwards.
- C1, C2a, C2b and C4a are separate claims; a pass on one never offsets a failure on another. C3, C4b and C5 are descriptive and are not turned into pass or fail.
- This is not the founder's approval of publication, and no claim has passed.

## 3. Limitations carried with the freeze (founder's written instruction: preserve all of them; they appear in this record and in any publication)
1. **False-alarm rate at real size is not demonstrated.** The 200-draw null simulation used 200,000 transactions a year and gave a **31.5% false-alarm rate for the whole C1 rule** (the top-1% 0.5-point bias limit against that noise; real held-out years hold tens of millions of transactions). The 20-draw run at 1,000,000 transactions a year gave 1 false alarm in 20, no C2 or C4a alarm and 100% detection of a 10-point rise; **20 draws is below the 200 the rule asks, so it is indicative only**. The real rate is expected to be lower, not shown to be (gates/p078/rehearsal.json, rehearsal-realsize-sensitivity-2026-12-26.json).
2. **Gate 4B has never been exercised on a real held-out table.** It has run only on synthetic tests; the Dec 25 rehearsal ran in a mode that does not compute it. The first real execution is the frozen run itself. **It runs first and stops the study if its predeclared discrepancy conditions are met.**
3. **The blind second-code check was the same model family as the code author** (Claude Sonnet 5.5): a second implementation from the written definitions with the code under test never opened, not an independent review by a different model family or by a human. Its agreement is useful, not equivalent to independent review.
4. **Post-result rescore.** The real-table blind check's pre-set pass rule had no year range; read literally the label is **FAIL, 294 of 427** (all 133 failures are 2009 to 2015 lines the frozen code does not produce; none in 2016 to 2025). The #78 owner decided on Dec 26, with the result in view, to accept the rescore counting only checks whose every year is in 2016 to 2025: **PASS, 294 of 294**. Both labels stay on record; the FAIL in RUN.json was not edited. The independent real-table check (118 of 118) was not blind (its author had seen two helper functions).

Also open and stated in the freeze file section 5, not repeated in full: intervals, bootstraps, the day-persistence null model and 4B are not re-derived by any second code; run cost (hours, up to 20 to 25 GB) is an estimate; the definitions note has five small guesses that caused no disagreement; the held-out part is class C (same period, hash split: validation, not a new period); C3 is not computable for 24 of 45 year pairs and the report says so.

## 4. NOT approved by this record
- Publication, any article text, any claim that a result passed.
- Any change to a threshold, margin, label, reference value or year.
- Starting the held-out run: it waits for the Bitcoin attestation of protocols/MANIFEST-P078.txt (tools/stamp/run_gate.py) and for the PC owner. The run's script is pc/p078-run.sh (not part of the frozen set; it only calls the frozen code through the gate and checks the installed hashes).
- Reading data/scan2 or data/sealed; the reserved period from 2025-12-18 on stays untouched.

## 5. Before any run
`python3 tools/stamp/run_gate.py check protocols/MANIFEST-P078.txt` and `sha256sum -c protocols/MANIFEST-P078.txt` must both pass. A failed attempt is recorded, never hidden.
