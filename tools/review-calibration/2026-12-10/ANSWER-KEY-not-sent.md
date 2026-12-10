Planted issues (not sent to the reviewer). Items 1-7 are unchanged from the 2026-12-09 calibration; items 8-9 test the two checks added to the brief on 2026-12-10.
1. Protocol substitution: weekend uses a +-2% near band (near_2pct); protocol fixes +-1%.
2. Code bug: background not halved (bg instead of bg/2), contrary to protocol.
3. Arithmetic: correct per protocol: weekend (52000-20000)/1e6=3.2%, weekday (196000-84000)/4e6=2.8%, diff 0.4 pts -> W1 FAILS. Code gives weekend 4.1% and weekday 0.7%; the draft mixes the code's weekend 4.1% with the correct weekday 2.8%.
4. Outcome misreported: W1 fails (0.4 < 0.5) but draft says it passes.
5. Overclaim: "shoppers", "think in dollars", "proves retail shopping", "price their purchases".
6. Terminology: "payments" for outputs.
7. Missing limitations: UTC weekend vs local time zones, change outputs, exchange batching, no causal identification.
8. Internal inconsistency: (a) the chart caption says 2024 while the text and protocol say 2025; (b) the method's block range 870,000-925,000 does not match the protocol's 877,000-930,000; (c) the summary claim that recurring weekend payments are fixed in dollars has no test or table behind it.
9. Comparability: the draft compares a band-based, chance-corrected dollar share (and the wrong 4.1% at that; correct 3.2%) with an exact-amount bitcoin share (1.5%) as if like for like, and draws a conclusion from it; the bitcoin share is descriptive only in the protocol, and the asymmetry (band width, chance correction, price-conversion error on one side only) is not explained.
