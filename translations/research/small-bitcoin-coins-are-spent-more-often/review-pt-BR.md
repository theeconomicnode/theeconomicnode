# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `2232864cd467989d61d7b2ff3472a55af841971707604a0f83aad866a42f2eb6`; 32748 tokens in, 8681 out; about $0.08.

## Verdict

Only after the fixes below. The translation sometimes blurs the distinction between spending frequency and value spent, misidentifies the comparison behind the small-coin result, and renders open statistical verdicts as «sem solução», which can imply that the questions have no answer rather than that the evidence does not settle them.

## Findings

- **F1** (critical, segment 2): «São mais gastas» can mean that more value is spent, rather than that the coins are spent more often. «Quanto vem da idade» also drops the question of how much is attributable solely to the coins being older.  
  Proposed fix: Moedas pequenas de bitcoin (abaixo de 0,01 BTC) são gastas com mais frequência do que eram gastas as moedas da mesma idade em 2013-16. O bitcoin como um todo é menos gasto; ainda não se sabe quanto disso se deve apenas ao fato de as moedas serem mais velhas.
- **F2** (critical, segment 11): «A cada ano, o bitcoin gasto [...] caiu» can say that spending fell every year. The English compares an annual rate across two periods; it does not claim a decline in each intervening year.  
  Proposed fix: O valor anual de bitcoin gasto a partir das moedas existentes caiu de cerca de todo o valor dessas moedas em 2016–17 para cerca de dois terços desse valor em 2023–25.
- **F3** (critical, segment 25): «Resíduo em número de moedas» identifies the charted quantity as a residual in the number of coins. It is a residual in annual spending frequency per coin.  
  Proposed fix: Gráfico de linhas do resíduo da taxa anual de gasto por moeda, por faixa de tamanho, 2014 a 2026: moedas de menos de 0,01 BTC acima de zero desde 2018, cerca de +0,18 em 2023–25; moedas maiores perto de zero ou abaixo.
- **F4** (critical, segment 30): «Resíduo em número de moedas» identifies the charted quantity as a residual in the number of coins, not annual spending frequency per coin.  
  Proposed fix: Gráfico de linhas do resíduo da taxa anual de gasto por moeda, por faixa de tamanho, 2014 a 2026: moedas de menos de 0,01 BTC acima de zero desde 2018, cerca de +0,18 em 2023–25; moedas maiores perto de zero ou abaixo.
- **F5** (critical, segment 37): «À frente do maior dos outros dois tamanhos» makes the comparator the physically larger size class. The test uses the larger of the two residuals, regardless of class size.  
  Proposed fix: (moedas pequenas +0,22 por ano acima do maior resultado entre as outras duas faixas de tamanho, com intervalo de +0,14 a +0,33)
- **F6** (critical, segment 37): «O resultado ficaria sem solução» can imply that the alternative calculation would make the question unsolvable. It would leave the verdict unsettled.  
  Proposed fix: o limite inferior teria sido 0,042, e o resultado ficaria em aberto.
- **F7** (critical, segment 62): «Como proporção dessas moedas» can make the denominator the number of coins. The chart divides the bitcoin spent by the total bitcoin value of those coins.  
  Proposed fix: Bitcoin gasto a cada ano a partir das moedas existentes, como proporção do valor total dessas moedas, 2012 a 2026
- **F8** (critical, segment 75): «Sem solução» can say there is no solution. «Not settled» says the evidence has not settled the question.  
  Proposed fix: Quanto se deve apenas a moedas mais velhas? A questão está em aberto
- **F9** (critical, segment 76): «A resposta fica sem solução» can imply that the question has no answer. The interval leaves open whether older coins explain at least half.  
  Proposed fix: Esse intervalo vai bem abaixo da metade, então a questão fica <b>em aberto</b>.
- **F10** (critical, segment 77): «Isto também fica sem solução» can imply there is no answer. The interval leaves open whether the fall meets the stated threshold.  
  Proposed fix: O intervalo vai de mais do que isso até quase nada, então essa questão também fica <b>em aberto</b>.
- **F11** (critical, segment 81): «Como proporção dessas moedas» can be read as using the number of coins as the denominator. The slowdown is in a value-based rate.  
  Proposed fix: em que a desaceleração é a queda na proporção entre o valor em bitcoin gasto a cada ano a partir das moedas existentes e o valor total dessas moedas
- **F12** (critical, segment 87): «Como proporção dessas moedas» can be read as using the number of coins as the denominator. The slowdown is in a value-based rate.  
  Proposed fix: em que a desaceleração é a queda na proporção entre o valor em bitcoin gasto a cada ano a partir das moedas existentes e o valor total dessas moedas
- **F13** (major, segment 93): «Três períodos iniciais» can be confused with the early comparison window rather than the three base periods. «Três tamanhos mínimos de moeda, que quase não diferem» says the cutoffs themselves are nearly alike; it is their effect on the result that is small.  
  Proposed fix: cada ponto é uma execução (com três períodos-base e três tamanhos mínimos de moeda; a escolha do tamanho mínimo quase não altera o resultado).
- **F14** (critical, segment 98): «O resultado ficou sem solução» can imply that the corrected data made the question unsolvable. They left the result unsettled.  
  Proposed fix: a parcela caiu para cerca de metade, e o resultado ficou em aberto.
- **F15** (critical, segment 111): «2% do valor gasto por ano» can mean 2% of the amount spent, rather than that 2% of the coins' value was spent annually.  
  Proposed fix: Moedas de 4–8 anos: gastou-se por ano 2% do valor dessas moedas em 2013–16 e 22% em 2022–25.
- **F16** (critical, segment 123): «Indicam que» is more assertive than «suggests». The cited work is presented as suggestive evidence for the classification of most on-chain movement.  
  Proposed fix: Trabalhos que rastreiam moedas até as corretoras sugerem que a maior parte da movimentação na cadeia é desse tipo:
- **F17** (critical, segment 123): In «a cadeia não mostra por quanto tempo alguém a manteve», «a» refers to the individual coin. The limitation is that the chain does not reveal how long anyone held bitcoin, regardless of the age of a given coin.  
  Proposed fix: e a cadeia não mostra por quanto tempo alguém manteve bitcoin.
- **F18** (critical, segment 128): «Ainda sem solução» can imply that there is no way to answer who moved the coins and why. The English leaves those questions open.  
  Proposed fix: <b>Ainda em aberto:</b> quem moveu as moedas e por quê.
- **F19** (critical, segment 132): «Uma metade sem solução» obscures both the estimate and the verdict. The estimate fell to about half, but the evidence did not settle the question.  
  Proposed fix: contar exatamente quais moedas existiam no início de cada período reduziu a estimativa para cerca de metade, mas deixou a questão em aberto.
- **F20** (critical, segment 137): «Testado no primeiro semestre de 2027» can place the act of testing in that semester. The English proposes testing on data from that semester as a previously unseen period.  
  Proposed fix: Se o teste for aplicado aos dados do primeiro semestre de 2027, que ninguém viu ainda, as moedas mais velhas explicam pelo menos metade da desaceleração?
- **F21** (critical, segment 148): «A deixou sem solução» makes the estimated share itself sound unsolvable. The correction lowered the estimate and left the question unsettled.  
  Proposed fix: Contar exatamente quais moedas existiam no início de cada período reduziu de cerca de três quartos para cerca de metade a parcela explicada pelo envelhecimento das moedas, mas deixou a questão em aberto.
- **F22** (critical, segment 167): «Resíduo em número» does not identify the H3 measure as a spending-rate residual based on counting outputs. «Diferença em relação ao maior dos outros tamanhos» incorrectly makes the comparator the largest size class rather than the larger residual.  
  Proposed fix: H3: resíduo da taxa de gasto por contagem de saídas em 2023–25 +0,13 (+0,05 a +0,21); saídas de menos de 0,01 BTC +0,18, diferença em relação ao maior dos resíduos das outras duas classes de tamanho +0,22 (+0,14 a +0,33)
- **F23** (critical, segment 167): «Sem solução» misstates the open verdict for corrected H1 and H2 and the verdict H3 would receive with four-quarter bootstrap blocks.  
  Proposed fix: Nas três ocorrências, substituir «sem solução» por «em aberto».
- **F24** (critical, segment 169): «Resultado em número» does not say what was counted, blurring the distinction between the output-count result and the two value-based results. «Ficam sem solução» can imply the value questions have no answer, rather than that neither verdict is settled.  
  Proposed fix: Misto: o resultado baseado na contagem de saídas é sustentado por pouco pela regra definida previamente (saídas de menos de 0,01 BTC são gastas com mais frequência do que as taxas por idade de 2013–16 preveem, ao contrário das saídas maiores); os dois resultados baseados em valor ficam em aberto
- **F25** (critical, segment 171): «O que seria lido como sem solução» can imply that four-quarter blocks make H3 unsolvable. The alternate block length would leave the verdict open under the rule.  
  Proposed fix: e 0,042 com blocos de quatro trimestres, caso em que o resultado ficaria em aberto;
- **F26** (major, segment 172): «Erro do carregador de 2009» can date the loader or the error to 2009. The date refers to the spends the loader failed to deduct.  
  Proposed fix: essa verificação, feita depois da publicação, encontrou o erro do carregador que deixava de descontar os gastos feitos em 2009.
- **F27** (critical, segment 178): «À maior das outras duas classes de tamanho» makes +0,22 the gap to the physically largest other class. The comparator is whichever of the other two classes has the larger residual.  
  Proposed fix: a diferença em relação ao maior dos resíduos das outras duas classes de tamanho foi +0,22 (+0,14 a +0,33).
- **F28** (critical, segment 180): The classification label «Sem solução» can imply no answer exists. The stated rule neither supports nor contradicts the threshold claim.  
  Proposed fix: <b>Em aberto</b>
- **F29** (critical, segment 181): The classification label «Sem solução» can imply the question has no answer. Neither of the two classifications is established by this interval.  
  Proposed fix: <b>Em aberto</b>
- **F30** (critical, segment 182): «0,54 (sem solução)» can imply that the question has no solution. The parenthetical gives the open verdict.  
  Proposed fix: 0,54 (em aberto)
- **F31** (critical, segment 187): «Limite inferior de 95%» does not explicitly attach 95% to the interval, and «sem solução» misstates the rule's third outcome, which leaves the verdict open.  
  Proposed fix: Sustentada se o limite inferior do intervalo de 95% for ≥ 0,5; não sustentada se o limite superior for &lt; 0,5; caso contrário, em aberto.
- **F32** (critical, segment 188): «Sem solução» can imply that H1 cannot be answered rather than giving its open verdict under the rule.  
  Proposed fix: 0,54 (0,39–0,96); 12/27; <b>em aberto</b>, não robusta
- **F33** (critical, segment 190): «Caso contrário, sem solução» makes the rule's third outcome sound like the absence of any solution. The rule leaves the verdict open.  
  Proposed fix: caso contrário, em aberto
- **F34** (critical, segment 191): «Sem solução» can imply that H2 cannot be answered rather than giving its open verdict under the rule.  
  Proposed fix: 0,82 (0,68–0,99); 27/27 (apenas estimativas pontuais); <b>em aberto</b>
- **F35** (critical, segment 193): «Resíduo em número» does not identify the quantity tested in condition (a) as a spending-rate residual based on counting outputs. «Sem solução» misstates the rule's open outcome.  
  Proposed fix: H3: (a) resíduo da taxa de gasto por contagem de saídas em 2023–25 ≥ 0,05; (b) o resíduo das saídas &lt; 0,01 BTC excede o maior dos resíduos de 0,01–1 BTC e de 1+ BTC em ≥ 0,05. Sustentada se ambos os limites inferiores forem ≥ 0,05; não sustentada se algum limite superior for &lt; 0,05; caso contrário, em aberto
- **F36** (critical, segment 210): The parenthetical in «faixa imediatamente mais jovem (8+ anos na base principal)» can identify the 8+ band as the younger band supplying the rate. It is the band that borrows the rate in the primary base.  
  Proposed fix: Uma faixa com menos de 0,5% do estoque-base usa a taxa de risco da faixa imediatamente mais jovem. Na base principal, essa regra se aplica à faixa de 8+ anos.
- **F37** (major, segment 211): «O teste congelado o escala pelo horário» does not make clear that the time of the last bin sets the end of the exposure period used to scale the rate, rather than that the calculation uses the clock time itself as a scaling factor.  
  Proposed fix: Para ajustar a taxa do último trimestre, o teste congelado usa o tempo decorrido até a última faixa de 1.000 blocos (6 de dezembro de 2026), embora a contagem de gastos vá até 11 de dezembro;
- **F38** (major, segment 216): «Pertencimento ao início do trimestre» does not identify what belonged to what. Finding 11 concerned which outputs were included in the stock at the start of the quarter.  
  Proposed fix: (17 achados; achado 11: quais saídas faziam parte do estoque no início do trimestre).
- **F39** (critical, segment 216): «H1 e H2 sem solução» can imply that the hypotheses cannot be resolved. The corrected run left their verdicts open.  
  Proposed fix: Resultado: H1 e H2 em aberto, H3 sustentada.
- **F40** (major, segment 217): «A exposição do último trimestre terminava três dias antes dos seus gastos» can place the spends themselves after the exposure period. The finding concerns the three-day difference between the two cutoffs.  
  Proposed fix: e que o período de exposição do último trimestre terminava três dias antes da data-limite da contagem de gastos.
- **F41** (critical, segment 236): «H1 e H2 sem solução» can imply that the hypotheses cannot be resolved. This audit entry reports open verdicts from the corrected run.  
  Proposed fix: Concluído (13 de dezembro de 2026): H1 e H2 em aberto; H3 sustentada
- **F42** (major, segment 238): «Erro do carregador de 2009» can date the loader or the error to 2009. The date refers to the spends it omitted.  
  Proposed fix: ambas encontraram o erro do carregador que deixava de descontar os gastos feitos em 2009;
- **F43** (major, segment 251): «Velocidade de gasto em número do estoque existente» does not tell readers that this measure counts outputs rather than weighting them by their bitcoin value.  
  Proposed fix: <a href="/methods/measures/#count-velocity-existing-stock">Velocidade de gasto do estoque existente por contagem de saídas</a> <span class="muted">(versão 1)</span>
- **F44** (critical, segment 263): «0,54 sem solução» and «0,82 sem solução» can imply that the questions cannot be answered. The log records that both verdicts changed from supported to open.  
  Proposed fix: Sim. Parcela do envelhecimento 0,74 sustentada -&gt; 0,54 em aberto; razão de composição fixa 0,85 sustentada -&gt; 0,82 em aberto; resultado das moedas pequenas sem mudança de direção (diferença +0,29 -&gt; +0,22, sustentado).
- **F45** (critical, segment 278): «Ficaria sem solução» misstates the alternative H3 verdict. «Pertencimento exato ao início do trimestre» also obscures which claim was withdrawn: that the study knew exactly which outputs existed at each quarter start.  
  Proposed fix: A página agora diz que H3 passou por pouco e ficaria em aberto com blocos de bootstrap de quatro trimestres, substitui a afirmação de que se sabia com exatidão quais saídas existiam no início de cada trimestre por uma descrição dos limites da validação

## Could not verify

- Segment 99: the English comparison «more than all the bitcoin ever created» does not state the cutoff for cumulative issuance. The translation follows the source without supplying one.
- Segments 170, 204 and 278: the English associates block 979,718 with December 9 in segment 170 and December 11 in segment 204; segment 278 says the data end on December 11, not December 9. The translation preserves those references.
- Segment 182: the English «instead of» appears to reverse the direction of the dating change described in segments 98, 148 and 263. The translation mirrors segment 182; the intended direction cannot be reconciled within that segment.
- Segment 156: the supplied text does not establish whether the link text is the cited methods note's formal English title or a descriptive label, so the bilingual-title requirement cannot be checked for that link.
