# Internal methods audit, version 2 (December 14, 2026)

Published as written on December 14, 2026, before the outside reviews returned (both are now done: see responses.md). Paths beginning `protocols/`, `pc/` or `gates/` and commit ids refer to our internal research record, which is not public; the frozen files themselves are in this package (protocol/, code/).

# #8 v2 internal methods audit (Dec 14, 2026; founder list of 11:17Z). Checks re-run from the committed files.
| Check | Result |
|---|---|
| Frozen files vs manifest MANIFEST-2026-12-13-p008b.txt (2619bd38…) | protocol, scan, preflight, analysis, test and runner hashes all match; no commit touched protocols/p008b or pc/p008b-run.sh after freeze commit ecc1a5f |
| Hypotheses and bars vs preregistration | H1 0.5 upper bound every year; H2a/H2b 0.5 lower bound with denominator rules; H3 10 points lower bound 2024-26: as frozen; result labels follow the frozen rules |
| Confirmation sample exclusion | p008b_scan.py skips txid[-8:] % 100 == 0 before counting (13,130,670 set aside); counted 1,192,556,828 |
| Window | 2017-01-01 to 2026-12-06 = "last Sunday" at collection start (runner line 41), as frozen; 2026 = 340 days |
| Preflight | passed: 268/268 parts, no day without a close, identity error 1.7e-11 |
| Output integrity | results008b.json sha256 c435100f… = RUN.json; price file 95c8d6aa… = RUN.json |
| H1, all ten years and six variants | every upper bound < 0.5 (recomputed); robust label correct |
| H2a | 0.7206 = mean b_rate / mean b_fee recomputed from yearly series; denominator interval > 0; 8 of 10 years rate > size |
| H2b | exd 0.8009 and all 0.7090 recomputed from components; 0 undefined draws; qualification carried to page |
| H3 | lower bounds 18.5 / 10.9 / 29.0 points >= 10; page says two classification universes, not prevalence |
| b_fee = b_vsize + b_rate | max error 1.8e-11 across all variants |
| No post-result change | no hypothesis, bar or subset added; new descriptive figures on the page (data-excluded rate share 0.55, 2026 exd elasticity 0.09) are labelled descriptive, not tested |
Disclosures carried to the page: not blind; same-history near-census; OTS stamp added after the run (commit is the freeze record); intervals = day-to-day only.
Not audited here: the outside AI review (pending) and the scan code's kind rules beyond the manifest hash (reviewed at freeze).
