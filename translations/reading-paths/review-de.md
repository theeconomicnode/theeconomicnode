# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `919aaadbb8f3d4feb488247c5f19195321b58ea63471e82bd7c4388221181a93`; 8964 tokens in, 5622 out; about $0.04.

## Verdict

Only after the fixes below. The repeated study summaries and titles narrow an aggregate spending result to frequency, and the mining section changes how the behavioral premise and a limitation are stated.

## Findings

- **F1** (critical, segment 17): “Bitcoin insgesamt bewegt sich seltener” specifies that bitcoin moves less frequently. The English title says “bitcoin overall moves less,” without specifying frequency for the aggregate result.  
  Proposed fix: Replace the bracketed translation with “[Kleine Bitcoin-Coins bewegen sich häufiger; insgesamt ist Bitcoin weniger in Bewegung]”.
- **F2** (critical, segment 18): “Bitcoin insgesamt seltener ausgegeben wird” makes the aggregate finding a claim about frequency. The English explicitly says “more often” for small coins but only “spent less” for bitcoin overall.  
  Proposed fix: Replace “während Bitcoin insgesamt seltener ausgegeben wird” with “während Bitcoin insgesamt in geringerem Umfang ausgegeben wird”.
- **F3** (major, segment 22): “seit 2014–19” leaves the time reference unclear in German. The full 2014–19 period is the reference for the narrowing gap.  
  Proposed fix: Replace “doch der Abstand ist seit 2014–19 stark kleiner geworden” with “doch seit dem Zeitraum 2014–19 hat sich der Abstand stark verringert”.
- **F4** (critical, segment 42): “Bitcoin insgesamt bewegt sich seltener” again specifies lower frequency where the English title says only that bitcoin overall moves less.  
  Proposed fix: Replace the bracketed translation with “[Kleine Bitcoin-Coins bewegen sich häufiger; insgesamt ist Bitcoin weniger in Bewegung]”.
- **F5** (critical, segment 43): “Bitcoin insgesamt seltener ausgegeben wird” again narrows “bitcoin overall is spent less” to a claim about how often spending occurs.  
  Proposed fix: Replace “während Bitcoin insgesamt seltener ausgegeben wird” with “während Bitcoin insgesamt in geringerem Umfang ausgegeben wird”.
- **F6** (critical, segment 48): “verlangen” makes the expected behavior sound like a protocol requirement rather than something the rules ask of miners. “Die Regeln … beugen” is also a literal calque that can suggest changing the rules themselves rather than exploiting the leeway they allow.  
  Proposed fix: Die Regeln von Bitcoin erwarten von anonymen, miteinander konkurrierenden Minern, dass sie sich korrekt verhalten. Wenn es sich nach diesen Regeln auszahlt, ihren Spielraum auszunutzen, tun Miner das dann?
- **F7** (critical, segment 52): “einzelne Manipulationen” makes the limitation sound like it applies to individual incidents. In context, “isolated manipulation by one miner or pool” contrasts action by a lone miner or pool with coordinated action, not occasional manipulation with repeated manipulation.  
  Proposed fix: <b>Was sie nicht zeigt:</b> Sie kann nicht ausschließen, dass ein einzelner Miner oder Pool allein manipuliert hat. Ebenso wenig kann sie Effekte unterhalb der Schwellen ausschließen, die wir vorab festgelegt haben.

## Could not verify

- The excerpts do not define the exact aggregate measure behind “bitcoin overall moves less” and “bitcoin overall is spent less” in segments 17, 18, 42 and 43. The proposed wording preserves the English without choosing a measure.
