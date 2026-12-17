# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `68d3872065420d10edca5accd10ff57cb18e2a53a21ad46e92ce457bb709fe41`; 36632 tokens in, 6505 out; about $0.07.

## Verdict

Only after the fixes below. The description obscures a key limitation: the study did not resolve how much of the overall slowdown is explained by older coins alone. Several other passages need clarification to preserve the meaning of the English.

## Findings

- **F1** (critical, segment 2): “No todo, gasta-se menos; quanto por idade, em aberto” leaves the subject of the overall decline implicit and obscures what remains unresolved. The English asks how much of the decline in bitcoin spending is explained by older coins alone, not how much is spent at each age.  
  Proposed fix: Moedas pequenas de bitcoin (abaixo de 0,01 BTC) são gastas com mais frequência do que moedas da mesma idade em 2013-16. O bitcoin como um todo é gasto menos; ainda não se sabe quanto dessa queda se deve apenas ao envelhecimento das moedas.
- **F2** (major, segment 95): “O agrupamento pesa mais nas moedas jovens” can be read as saying that young coins receive greater statistical weight. The English says that the choice of age bands makes the most difference for young coins.  
  Proposed fix: A forma de agrupar as moedas por idade faz mais diferença no caso das moedas mais novas.
- **F3** (major, segment 132): “Detentores agarrados às suas moedas” suggests that holders are reluctant to part with their coins. The English asks whether less movement indicates that holders are keeping their coins without spending them; it does not ascribe an attitude to them.  
  Proposed fix: Começamos perguntando se o fato de o bitcoin se mover menos indica que os detentores estão mantendo suas moedas sem gastá-las.
- **F4** (major, segment 137): “Se o teste for repetido” specifies a rerun of the existing test. The English proposes testing the question on the first half of 2027 without specifying that the existing test must be rerun.  
  Proposed fix: Ao testar essa hipótese com os dados do primeiro semestre de 2027, que ninguém viu ainda, o envelhecimento das moedas explica pelo menos metade da desaceleração?
- **F5** (major, segment 301): “Cada fonte lida agora também diz” makes the cited sources themselves appear to comment on this study. The revision adds an explanation on the study page of how its result relates to each source.  
  Proposed fix: Para cada fonte lida, a página agora também explica como o resultado deste estudo se relaciona com ela (verificação de publicação 29, mostrada no índice de pesquisa).

## Could not verify

- Segment 99: The English does not explicitly attach “more than all the bitcoin ever created” to the published totals or specify the issuance cutoff. The technical account in segments 174, 224 and 285 supports reading the comparison as applying to the totals, not to the 352,633 BTC.
- Segment 185: “The larger of the two other size classes” could refer to the largest coin-size class or the class with the higher residual. The translation follows the latter reading, which is supported by the explicit test definition in segment 200.
- Segment 189: The wording “instead of” leaves the direction of the measurement change open to misreading. The translation follows the correction history in segments 98 and 148: the share fell from 0.74 to 0.54 when the proxy was replaced.
