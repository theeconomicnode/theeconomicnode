# P022 confirmatory run: attempt 1 failed before reading data (Dec 15, 2026)

- econ-pdec14 (pc/pdec14-run.sh, frozen in protocols/MANIFEST-PDEC14.txt) collected and validated the Dec 14 scan;
  P022 and PF17 validation passed (P154 failed on the label set; fixed by Amendment A1, protocols/pdec14/AMENDMENT-A1.md).
- 05:26:51Z: the run gate logged attempt 1 of study022.py as started, then exit 1. Cause (journal, founder's paste
  09:20Z): `ModuleNotFoundError: No module named 'numpy'` at study022.py line 10, the import line, before any file was
  opened. No results022.json exists; no #22 number was computed or seen by anyone. studyf17.py never started (the
  runner stops on the first failure).
- Fix: python3-numpy installed on the PC (no code change). Attempt 2 runs the SAME frozen study022.py, same scan
  parts, same validation.json, same command and end date (ENDDAY fixed in the first run), through the run gate, via
  pc/pdec14-attempt2-run.sh. F17 then has its first and only run. Both attempts stay in gates/RUN-GATE-LOG.csv.
- Precedent: F19 attempt 1 (exit before output, nothing seen), rerun as attempt 2 (gates/study-F19/run/RUN-NOTE.md).
- Disclosed in each study's methods layer if published.
