# Translation review: /pt/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `3e0028ad112dec2b38b5a2bdbc118fac507690640cfcd1f23afc16d2f1a1676b`; 8104 tokens in, 4533 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to restore the scope of the method, the exclusion for privately held companies, and several distinctions about what the data can establish.

## Findings

- **F1** (major, segment 1): “A blockchain consegue responder à sua pergunta sobre Bitcoin?” replaces an instruction to check whether a question is answerable with a personalized rhetorical question. It also makes the blockchain the respondent rather than the source of evidence.  
  Proposed fix: Verifique se uma pergunta sobre Bitcoin pode ser respondida pela blockchain
- **F2** (critical, segment 2): “Como o usamos” omits that the framework is used before designing a study, and “qualquer afirmação” drops the restriction to on-chain claims.  
  Proposed fix: Um mapa de quatro tipos de limite: o que o registro público do Bitcoin pode ou não responder, como usamos esse mapa antes de planejar um estudo e como aplicá-lo a qualquer afirmação baseada em dados da blockchain.
- **F3** (major, segment 5): “Classificamos a sua pergunta” can read as “we classify your question.” The English refers to the question the study is designed to answer.  
  Proposed fix: Antes de planejar um estudo, classificamos a pergunta do estudo em um de quatro tipos de limite, que chamamos de fronteira de observabilidade.
- **F4** (major, segment 28): In “uma medida da cadeia parece respondê-los,” the masculine “-los” points to “limites,” making the measure seem to answer the limits themselves. The English pronoun is ambiguous, but the examples make clear that the measure seems to answer a question subject to a limit.  
  Proposed fix: Alguns desses limites passam despercebidos porque uma medida obtida da blockchain parece responder às perguntas sujeitas a esses limites.
- **F5** (critical, segment 29): “Empresas privadas” can mean all nongovernmental companies in Brazilian Portuguese, including publicly traded ones. In contrast with “empresa de capital aberto,” the English exclusion applies to privately held companies.  
  Proposed fix: Mas vincular essas evidências a atividades específicas na blockchain exige respaldo independente e pode não ser possível. Nunca fazemos essa vinculação no caso de pessoas físicas ou empresas de capital fechado.
- **F6** (major, segment 33): “Um teste de valores redondos em bitcoin que acompanhe o tamanho do valor” does not clearly say that the test adjusts to the magnitude of the amount. That adjustment is what requires data missing from the extract.  
  Proposed fix: um teste de valores redondos em bitcoin que se ajuste à magnitude de cada valor
- **F7** (major, segment 36): “Avalia cada saída por um preço” obscures that the study calculates the output's dollar value using the closing price. “Verificação dos dias calmos” can imply that the check verifies whether the days were calm, rather than that it is a check on calm days.  
  Proposed fix: O estudo #1 pergunta se os valores são redondos em dólares. Para isso, calcula o valor em dólares de cada saída usando o preço diário de fechamento de uma fonte externa. Para a verificação em dias de baixa volatilidade, usa os preços máximo e mínimo de cada dia, obtidos de uma corretora. Os dois conjuntos são identificados na página como dados externos, com suas limitações.
- **F8** (major, segment 40): “Detecção perdida” obscures that the measurement missed cases. “A parcela de valores redondos em bitcoin” also leaves unclear what the share is taken over: the English refers to the proportion of outputs whose amounts are round in bitcoin.  
  Proposed fix: Parte dessa diferença se deve a casos que a medição deixou de detectar, e parte se deve a diferenças na atividade, já que a proporção de saídas com valores redondos em bitcoin também aumentou nos dias voláteis.
- **F9** (major, segment 41): “Dizer que medição melhor resolveria a questão” can read as saying that better measurement would resolve the question. The English requires specifying what better measurement would resolve it.  
  Proposed fix: especificar que tipo de melhoria na medição permitiria resolver a questão
- **F10** (major, segment 42): “Apenas suspeito” can describe something dubious or suspicious. The distinction here is whether a limit has been demonstrated or its existence is only suspected.  
  Proposed fix: Limites demonstrados ou apenas suspeitados
- **F11** (major, segment 43): “Um limite pode ser argumentado” obscures the contrast between supporting the existence of a limit with arguments and demonstrating it. “Outros são apenas suspeitos” and “um limite suspeito” can imply that the limits themselves are dubious, rather than that their existence is suspected.  
  Proposed fix: A existência de um limite pode ser sustentada por argumentos ou demonstrada. Mantemos essa distinção. Alguns limites são demonstrados com dados, por exemplo, aplicando a medida a dados sintéticos cuja resposta verdadeira é conhecida ou comparando uma amostra com a blockchain completa. De outros limites, apenas suspeitamos, com base em como os dados são produzidos. Suspeitar de um limite é motivo para testar a medida antes de confiar nela, não para abandonar a pergunta. Mantemos um registro interno atualizado de cada limite que encontramos, de seu tipo e de se ele foi demonstrado ou se apenas suspeitamos de sua existência. Consultamos esse registro antes de planejar qualquer novo estudo.
- **F12** (major, segment 49): “Quão bem o preço é conhecido naquele momento” can refer to what was known at the time. The measurement limitation concerns how precisely the price for that moment can be determined.  
  Proposed fix: e a detecção depende da precisão com que se conhece o preço correspondente àquele momento (o quarto).

## Could not verify

Nothing listed.
