# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `642d3068e64f48f40013c3179f9826cdb99f8f0e96f2a8ac3e7b3f4c4a8d735a`; 9943 tokens in, 4378 out; about $0.03.

## Verdict

Only after the fixes below. The translation omits a limitation in the page description, leaves another limitation incomplete, and risks misrepresenting what the studies measured.

## Findings

- **F1** (critical, segment 2): «lesen Sie, was unsere Studien fanden» omits “and what they can't show,” dropping the description's explicit limitation.  
  Proposed fix: Neu in der Bitcoin-Ökonomie? Beginnen Sie mit einer einfachen Frage, etwa ob Bitcoin ausgegeben oder gespart wird, und lesen Sie, was unsere Studien ergeben haben und was sie nicht zeigen können.
- **F2** (major, segment 5): «sie zu umgehen» suggests bypassing the rules, whereas “bending them” asks about stretching the rules to gain an advantage.  
  Proposed fix: Halten sich Miner an die Regeln, wenn es sich lohnen würde, sie zu ihren Gunsten zurechtzubiegen?
- **F3** (critical, segment 24): «in geringerem Umfang ausgegeben» suggests a lower total volume. The comparison concerns how often existing bitcoin is spent overall, as segment 25 makes clear.  
  Proposed fix: während Bitcoin insgesamt seltener ausgegeben wird
- **F4** (major, segment 36): «Die Rundung» suggests that a rounding operation was performed. The passage is about whether the recorded amounts are round, not whether someone rounded them.  
  Proposed fix: Ob die Beträge rund sind, zeigt, in welcher Form sie auf der Blockchain erfasst sind, nicht aber, was jemand dachte oder was etwas kostete.
- **F5** (major, segment 38): «in den wichtigsten runden Einheiten von Bitcoin» can be read as referring to different units of account, such as BTC and sats, rather than to round amount levels. The same comparison is clearer in segments 9 and 32.  
  Proposed fix: Kleine Beträge, die im Netzwerk von Bitcoin erfasst werden, entsprechen inzwischen häufiger runden Dollarbeträgen als den wichtigsten runden Betragsstufen in Bitcoin. Das liegt vor allem daran, dass runde Bitcoin-Beträge deutlich seltener geworden sind.
- **F6** (critical, segment 49): «in geringerem Umfang ausgegeben» suggests a lower total volume rather than less frequent spending of existing bitcoin overall. This repeats the change in segment 24.  
  Proposed fix: während Bitcoin insgesamt seltener ausgegeben wird
- **F7** (major, segment 54): «ihren Spielraum auszunutzen» makes “bending the rules” sound like ordinary use of discretion the rules explicitly allow.  
  Proposed fix: Wenn es sich nach diesen Regeln auszahlt, sie zu ihren Gunsten zurechtzubiegen, tun Miner das dann?
- **F8** (major, segment 56): «Die Blöcke wurden nicht nennenswert langsamer» leaves it unclear what slowed and can suggest slower processing or propagation of individual blocks. The observation is about the time between blocks.  
  Proposed fix: Die Blöcke folgten nicht in nennenswert größeren Abständen aufeinander
- **F9** (critical, segment 58): «ein einzelner Miner oder Pool allein» identifies a lone actor but does not preserve the qualification “isolated manipulation.” The sentence beginning «Ebenso wenig kann sie Effekte» also lacks «ausschließen», leaving the limitation about effects below the pre-set thresholds incomplete.  
  Proposed fix: <b>Was sie nicht zeigt:</b> Sie kann weder vereinzelte Manipulationen durch einen einzelnen Miner oder Pool noch Effekte unterhalb der von uns vorab festgelegten Schwellen ausschließen.

## Could not verify

Nothing listed.
