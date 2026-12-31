# Amendment A1 to the Dec 14 shared confirmation scan: validator label set (P154 only)

Drafted December 15, 2026, 06:3x UTC. Status: DRAFT, awaiting the founder's approval; frozen only when listed in
protocols/MANIFEST-PDEC14-A1.txt and that manifest's timestamp is attested on Bitcoin.

## What happened

The PC runner (pc/pdec14-run.sh) ran the frozen validator protocols/pdec14/validate_dec14.py on the finished scan on
December 15, 2026. Every common check passed (323 of 323 parts, transaction and weight reconciliation with the node
exact, fees 99%), P022 and PF17 passed, and P154 failed one check: "known labels (classes, input bins, value bands, R
bands)". As the protocol requires, #154 was not analysed (gates/study-154/p154-run/validation.json, commit f191f2d).
No #154 outcome measure has been computed or seen.

## Cause (found from the frozen code alone, without opening the scan)

scan_dec14.py writes four merge classes, CLS = ('strict', 'probable', 'ambiguous', 'multi') ('multi' = 3 or more
inputs and 3 or more outputs), and study154.py reads the same four. The validator's known-label set lists only three:
CLASSES = {'strict', 'probable', 'ambiguous'}. The other label sets (input bins, value bands, R bands) are the exact
outputs of scan_dec14.py's ibin, vband and rband functions. The validator's synthetic test built only 3-input,
2-output merges, so it never produced a 'multi' row and missed the gap.
test_validate_dec14_a1.py reproduces the failure: with one 3-in/3-out transaction a day, the frozen validator fails
P154 on exactly this check and passes P022 and PF17, as on the real scan.

## The change

validate_dec14_a1.py = validate_dec14.py with 'multi' added to CLASSES (and a header note). Nothing else changes: no
threshold, no other check, no analysis code, no data. study154.py, P154-protocol.md and the scan stay as frozen in
protocols/MANIFEST-PDEC14.txt (hashes repeated in the A1 manifest).

## Run after approval

Validation reruns on the same scan parts with validate_dec14_a1.py; if every P154 check passes, study154.py runs ONCE
through tools/stamp/run_gate.py on MANIFEST-PDEC14-A1.txt. If any P154 check still fails, #154 is again not analysed
and the failure is reported. P022 and PF17 are unaffected (their validation passed and their analyses run under the
original manifest).

## Disclosure

The #154 page will state that the shared-scan validator needed this one-line label correction before #154 could run,
with both validation files and this amendment published.
