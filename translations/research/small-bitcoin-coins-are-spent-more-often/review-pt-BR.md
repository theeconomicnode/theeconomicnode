# Translation review: /pt/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `b0dadc855352daa0b07d803e9cdbbe382df11c0d86f2e875c49d7b90444753db`; 34203 tokens in, 6118 out; about $0.06.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. A descrição perde uma ressalva sobre o envelhecimento das moedas, o relato do erro de 2009 altera a comparação com a emissão de bitcoin e uma pergunta sobre dois padrões observados passa a sugerir causalidade. Também é preciso corrigir rótulos metodológicos e referências a um estudo do próprio site.

## Findings

- **F1** (critical, segment 2): “Moedas pequenas” omite que são moedas de bitcoin; “O bitcoin todo, menos” deixa implícito o que diminuiu; e “quanto disso vem da idade” perde a distinção entre o efeito de as moedas terem ficado mais velhas e outros efeitos ligados à idade. O inglês pergunta quanto da redução se deve apenas a moedas mais velhas.  
  Proposed fix: Moedas pequenas de bitcoin (abaixo de 0,01 BTC) são gastas com mais frequência do que as moedas da mesma idade eram gastas em 2013-16. No conjunto, o bitcoin é gasto menos; ainda não se sabe quanto dessa redução se deve apenas ao fato de as moedas estarem mais velhas.
- **F2** (major, segment 7): Em “do que eram moedas da mesma idade no passado”, “eram moedas” pode ser lido como uma afirmação sobre o que elas eram, em vez de retomar a frequência com que eram gastas.  
  Proposed fix: são gastas com mais frequência do que as moedas da mesma idade eram gastas no passado
- **F3** (critical, segment 99): “352.633 bitcoins já gastos e, por isso, excediam a quantidade total de bitcoin emitida até então” omite que esses bitcoins já não existiam, fixa os totais como o termo da comparação e acrescenta a relação causal “por isso”. Também troca “all the bitcoin ever created” por uma referência explícita à emissão acumulada até cada data.  
  Proposed fix: Moedas já gastas em 2009 nunca tinham sido retiradas dos totais iniciais, então todos os totais a partir de 2010 incluíam 352.633 bitcoins que já não existiam, mais do que todo o bitcoin já criado.
- **F4** (major, segment 155): O título do estudo citado aparece apenas em português. O glossário exige o título original em inglês seguido da tradução entre colchetes.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu]</a>
- **F5** (critical, segment 159): “É a mesma mudança que faz as moedas pequenas serem gastas” introduz uma relação de causa e efeito. O inglês pergunta se os dois padrões observados são a mesma mudança, não se um provoca o outro.  
  Proposed fix: O aumento da rotatividade nas menores classes de tamanho depois de 2022 e o gasto de moedas pequenas com frequência acima da prevista pela idade são a mesma mudança?
- **F6** (major, segment 159): O título do estudo citado aparece apenas em português. O glossário exige o título original em inglês seguido da tradução entre colchetes.  
  Proposed fix: <span class="muted">Com <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu]</a>.</span>
- **F7** (major, segment 176): “Verificação definida previamente sobre dados já explorados” não usa o rótulo fixo do glossário para a classe metodológica “pre-specified check on previously explored data”.  
  Proposed fix: Classe: verificação pré-especificada (em dados já explorados), não uma confirmação com dados reservados.
- **F8** (major, segment 200): “Resíduo em número” pode ser entendido como uma diferença na contagem bruta de saídas. O limiar de 0,05 se aplica ao resíduo da taxa de gasto calculada por contagem, não a um número absoluto de saídas.  
  Proposed fix: H3: (a) resíduo da taxa de gasto calculada pela contagem de saídas em 2023–25 ≥ 0,05;
- **F9** (major, segment 213): “Primeiro trimestre separado” pode indicar o primeiro trimestre do calendário, especialmente porque o método usa trimestres do calendário em outras etapas. Aqui trata-se dos primeiros três meses de idade das moedas como uma faixa própria.  
  Proposed fix: Faixas etárias {faixa própria para moedas com menos de três meses de idade (principal: menos de 3 meses, 3–12 meses, 1–2, 2–4, 4–8, 8+ anos);
- **F10** (major, segment 218): “A data da última faixa” indica apenas o dia. O inglês usa o momento da última faixa de 1.000 blocos como fim da exposição, o que importa para a anualização da taxa.  
  Proposed fix: o teste congelado anualiza a taxa usando como fim do período de exposição a data e a hora associadas à última faixa de 1.000 blocos (6 de dezembro de 2026)
- **F11** (major, segment 277): “Verificação definida previamente sobre dados já explorados” repete, no histórico de revisões, o rótulo metodológico que diverge do glossário.  
  Proposed fix: o resultado agora é rotulado como uma verificação pré-especificada (em dados já explorados), não como uma confirmação com dados reservados

## Could not verify

- No segmento 99, o inglês não deixa inequívoco se “more than all the bitcoin ever created” se refere aos 352.633 bitcoins incluídos indevidamente ou a cada total que os incluía. Os segmentos técnicos comparam os estoques publicados com a emissão programada, mas não confirmam o referente pretendido nessa frase.
