# Translation review: /de/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `792ad0f1db03452c0879e7b518b695a3428a8ec470964e8da7e08685c94c8e2e`; 7934 tokens in, 4772 out; about $0.03.

## Verdict

Publish as a labelled translation only after the fixes below. The German omits the publication of null results and narrower claims, blurs a key comparison, and makes two statements more specific than the English supports.

## Findings

- **F1** (major, segment 2): “feste Regeln, Nullergebnisse, engere Aussagen” omits that the rules govern decisions and that the null results and narrower claims are published.  
  Proposed fix: Wie unsere Bitcoin-Studien mit Vorhersagen umgehen, die sich nicht oder nur in engerer Form bestätigen: feste Entscheidungsregeln, die Veröffentlichung von Nullergebnissen und engeren Aussagen und warum all das wichtig ist.
- **F2** (critical, segment 17): “von einer Größenklasse zur nächsten” specifies an increase between successive bands. The English says the pattern held “in every one of eight size bands” without explicitly framing it as a comparison between adjacent bands.  
  Proposed fix: Der Umschlag stieg in allen acht Größenklassen mit der Coin-Größe, von etwa 1,1-mal pro Jahr in der kleinsten bis zu etwa 45-mal pro Jahr in der größten Größenklasse, und das Alter der Coins zum Zeitpunkt der Ausgabe sank mit zunehmender Coin-Größe.
- **F3** (critical, segment 20): “Gegenüber exakten Vielfachen … liegt die Dollar-Rundung … vorn” makes a rounding process sound like what was measured. “Gegenüber Vielfachen von 1.000 sats … liegt Bitcoin weiterhin vorn” can also be read as saying Bitcoin leads over those multiples. The multiples define the Bitcoin criterion; what is compared is how often the observed amounts are round in dollars and in Bitcoin.  
  Proposed fix: Legt man für Bitcoin exakte Vielfache von 10.000 sats zugrunde, sind die Beträge kleiner Outputs im Jahr 2025 häufiger in Dollar rund als in Bitcoin. Legt man für Bitcoin das feinere Kriterium der Vielfachen von 1.000 sats zugrunde, sind sie weiterhin häufiger in Bitcoin rund als in Dollar.
- **F4** (major, segment 28): “überschätzt, wie oft ihre Ideen zutreffen” describes an error of estimation. “Overstates” is about the impression the published record gives, regardless of what researchers themselves estimate.  
  Proposed fix: Eine Forschungsliteratur, die nur über Erfolge berichtet, lässt die darin untersuchten Ideen häufiger richtig erscheinen, als sie tatsächlich sind.
- **F5** (critical, segment 31): “wenn die Studie veröffentlicht wird” makes the exception to the disclosure limitation depend on publication of the particular study that was stopped. The English says “unless a study is published” and does not explicitly restrict the exception to that same study.  
  Proposed fix: Diese Entscheidungen werden im Einzelfall getroffen und sind nicht Teil der öffentlichen Dokumentation, es sei denn, eine Studie wird veröffentlicht.

## Could not verify

- Segment 17: The material does not establish whether “in every one of eight size bands” refers to a pattern within each band or to the pattern across the eight bands.
- Segment 31: The material does not establish whether “a study” must be the study that was stopped.
