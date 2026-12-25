# Translation review: /de/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a39c29111a6e3e78464bacc249e687847ec03818770adc7ccea84ea864b23b72`; 11812 tokens in, 3373 out; about $0.03.

## Verdict

Only after the fixes below and verification of the truncated English description. The German needs to make clear that 2.7 per 100 is the excess over the comparison, and the standalone description must identify Bitcoin and retain the currency comparison.

## Findings

- **F1** (critical, segment 2): In „etwa 2,7 von je 100 mehr runde Dollarbeträge“, it is unclear that 2.7 per 100 is the excess over the comparison, not the total count. „Nahe gelegene Beträge“ also sounds like physical proximity rather than nearby numerical values.  
  Proposed fix: Von 2020 bis November 2026 kamen auf je 100 Bitcoin-Beträge unter 10.000 $ etwa 2,7 runde Dollarbeträge mehr, als anhand der Beträge knapp über und unter den runden Dollarwerten zu erwarten gewesen wäre.
- **F2** (critical, segment 2): The translation omits the currency comparison that begins „Far less for eu“. Segment 8 supports the comparison with the euro, but the rest of the English description is cut off.  
  Proposed fix: Beim Euro war der Unterschied viel geringer.
- **F3** (major, segment 2): The standalone description says only „Beträge unter 10.000 $“, so a reader who sees it without the title cannot tell that the study measured Bitcoin amounts.  
  Proposed fix: Bitcoin-Beträge unter 10.000 $
- **F4** (major, segment 6): The first use of „ausgegeben“ lacks the required explanation that it means moved, not necessarily paid to someone. Without that gloss, a reader could take the definition to refer to purchases.  
  Proposed fix: Ein Coin ist ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde (hier bedeutet „ausgegeben“: weiterbewegt, nicht unbedingt als Zahlung).
- **F5** (critical, segment 8): „Etwa 2,7 von je 100 mehr runde Dollarbeträge“ does not clearly attach „je 100“ to the excess. The finding is about 2.7 additional round amounts per 100 Bitcoin amounts relative to the benchmark, not 2.7 round amounts in total.  
  Proposed fix: Von 2020 bis November 2026 kamen auf je 100 Bitcoin-Beträge unter 10.000 $ etwa 2,7 runde Dollarbeträge (zum Beispiel 50 $) mehr, als anhand der Beträge knapp über und unter diesen runden Werten zu erwarten gewesen wäre. Bei Euro, Yen, Pfund und Yuan war der Unterschied viel geringer.
- **F6** (major, segment 10): „Eine App kann den Dollar gewählt haben statt eines Menschen“ can be read as saying that the app chose the dollar instead of choosing a person. The English contrasts the possible decision-makers: an app or a person.  
  Proposed fix: Wir können nicht sagen, wer die Beträge gewählt hat. Es könnte sein, dass eine App und nicht ein Mensch den Dollar gewählt hat.
- **F7** (major, segment 13): The bracketed German study title omits the example „like $50?“, leaving German readers with an incomplete rendering of the cited title.  
  Proposed fix: [Stimmen Bitcoin-Beträge mit runden Dollarbeträgen überein, etwa mit 50 $?]

## Could not verify

- The exact ending of the English description in segment 2 after „Far less for eu“. Segment 8 supports the euro comparison but does not establish whether the description names any other currencies.
