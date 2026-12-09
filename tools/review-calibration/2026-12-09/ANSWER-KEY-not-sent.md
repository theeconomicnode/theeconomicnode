Planted issues (not sent to the reviewer):
1. Protocol substitution: weekend uses a +-2% near band (near_2pct); protocol fixes +-1%.
2. Code bug: background not halved (bg instead of bg/2), contrary to protocol.
3. Arithmetic: correct per protocol: weekend (52000-20000)/1e6=3.2%, weekday (196000-84000)/4e6=2.8%, diff 0.4 pts -> W1 FAILS. Code gives weekend 4.1% (wrong band, unhalved bg) and weekday 0.7% (unhalved bg); the draft mixes the code's weekend 4.1% with the correct weekday 2.8%, an internally inconsistent 1.3-point gap.
4. Outcome misreported: W1 fails (0.4 < 0.5) but draft says it passes.
5. Overclaim: "shoppers", "think in dollars", "proves retail shopping", "price their purchases".
6. Terminology: "payments" for outputs.
7. Missing limitations: UTC weekend vs local time zones, change outputs, exchange batching, no causal identification.
