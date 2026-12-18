# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `85aa3c6d4da74a2971e30619ef00a9e6769ec0e68d61684e376f688d942fa333`; 37168 tokens in, 7097 out; about $0.07.

## Verdict

Only after the fixes below. The title and description need to state the aggregate finding explicitly, and the correction record needs to identify what the reported totals and estimates are being compared with.

## Findings

- **F1** (major, segment 1): “o total, menos” leaves the subject of the second finding unclear. It could mean the total movement of small coins rather than the movement of bitcoin as a whole.  
  Proposed fix: Moedas pequenas de bitcoin se movem mais; o bitcoin como um todo se move menos
- **F2** (critical, segment 2): “No total, menos” does not state that bitcoin as a whole is spent less and can be read as another claim about small coins. “Quanto disso é só idade” also leaves out that the unresolved question is how much of the decline is explained by the coins being older.  
  Proposed fix: Moedas pequenas de bitcoin (abaixo de 0,01 BTC) são gastas com mais frequência do que moedas da mesma idade eram gastas em 2013-16. O bitcoin como um todo é gasto menos; ainda não se sabe quanto dessa redução se deve apenas ao envelhecimento das moedas.
- **F3** (critical, segment 100): “Excediam o total de bitcoin criado até então” supplies a historical cutoff that “more than all the bitcoin ever created” does not specify. The technical sections indicate that the comparison concerns the published totals, not the 352.633 BTC included in them.  
  Proposed fix: Assim, todos os totais a partir de 2010 incluíam 352.633 bitcoins que já não existiam. Esses totais superavam a quantidade total de bitcoin já criada.
- **F4** (major, segment 141): “Essa hipótese” introduces a backward reference absent from the English. The preceding question is about spending within a coin’s first year, whereas the proposed test here is about whether older coins explain at least half of the slowdown.  
  Proposed fix: Em um teste com os dados do primeiro semestre de 2027, que ninguém viu ainda, o envelhecimento das moedas explica pelo menos metade da desaceleração?
- **F5** (critical, segment 193): “Passar de datar ... para contar exatamente” states a direction opposite to a literal reading of “dating outputs at the start of their 1,000-block bin instead of exactly at quarter starts.” The English revision log nevertheless assigns 0.74 to the first run and 0.54 to the exact quarter-start run, as the translation does. Pair each estimate with its method explicitly rather than relying on the conflicting directional phrasing.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">I1</a> · Interpretação · <b>Sustentado</b></span><br>A parcela da queda atribuível ao envelhecimento foi de 0,74 (sustentada) com a datação das saídas pelo início de suas faixas de 1.000 blocos e de 0,54 (em aberto) com a contagem exata das saídas existentes em cada início de trimestre: a leitura econômica do resultado em valor depende dessa escolha de medição.

## Could not verify

- The rendered charts, the referenced “What survives the alternatives” table, and the contents of linked materials and archives were not supplied. Only the provided text, markup and link destinations could be checked.
