# Translation review: /pt/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f8ddafef4dd40ea0af13e45e954935365d88c6493760138620a59916fe9d79c9`; 15252 tokens in, 3632 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to distinguish what a test can detect from what it actually detects, make clear which quantities are compared, and explain that moving bitcoin on the chain does not necessarily mean making a payment.

## Findings

- **F1** (critical, segment 2): “O que o teste detecta” says what the test actually detects. The English says what it can detect, a capability specified before the data are examined.  
  Proposed fix: Por que um resultado estatisticamente real não basta: como nossos estudos fixam, antes de ver os dados, o menor efeito que importa e o que o teste é capaz de detectar.
- **F2** (critical, segment 6): “Mudar pelo menos o dobro” and “a mudança medida foi de cerca de oito vezes” can be read as describing the size of an increase, rather than the ratio between the two values of the gap. “Esse resultado […] foi relatado como não atingido” also misidentifies what was not met: it was the threshold, not the result.  
  Proposed fix: <b>Por exemplo:</b> um estudo definiu de antemão que, para a mudança ser considerada relevante, o maior valor da diferença tinha de ser pelo menos o dobro do menor. Na medição, o maior valor foi cerca de oito vezes o menor, por isso a mudança foi considerada relevante. Em outro teste, o patamar era uma redução de pelo menos 50%, e a redução medida foi de no máximo 47,2%. O resultado ficou perto, mas foi registrado como abaixo do patamar exigido.
- **F3** (major, segment 11): “Todas as moedas da cadeia” is the first use of both terms and explains neither. Readers may take “moedas” to mean whole bitcoins or currencies rather than separate pieces of bitcoin of any size.  
  Proposed fix: Quando um estudo conta todas as moedas de bitcoin (porções separadas de bitcoin, de qualquer tamanho) registradas na cadeia (o registro público das transações do Bitcoin), não há uma população mais ampla da qual essas moedas tenham sido selecionadas: a diferença entre 2015 e 2025 simplesmente é a diferença.
- **F4** (major, segment 12): “Estabelecer de forma relevante o que não entendemos” reads as establishing the thing that is not understood. The English is elliptical: in context, it means establishing the limits of what is understood.  
  Proposed fix: Ele tem de ampliar de modo substancial o que entendemos ou estabelecer de modo substancial os limites desse entendimento (<a href="/methods/">como funcionam nossos métodos</a>).
- **F5** (major, segment 17): “Carimbamos nossos testes” can suggest stamping or approving the tests. It omits the time component of “timestamp”, which matters to the explanation of how the plans are fixed in advance.  
  Proposed fix: <a href="/methods/notes/why-we-timestamp-protocols/">por que carimbamos nossos testes com data e hora</a>
- **F6** (major, segment 18): “Tamanho das moedas e rotatividade” does not identify Bitcoin. Read on its own, the heading could be about physical coins or different currencies.  
  Proposed fix: Um exemplo prático: tamanho e rotatividade das moedas de bitcoin
- **F7** (major, segment 19): “Bitcoin guardado” can suggest deliberate saving rather than bitcoin contained in coins. At the first use of “gasto”, the translation also omits the gloss that distinguishes movement on the chain from a payment.  
  Proposed fix: pergunta com que velocidade o bitcoin contido em moedas de diferentes tamanhos é gasto (isto é, movido na cadeia, não necessariamente em um pagamento) e se essa velocidade mudou entre três períodos: 2014–19, 2020–22 e 2023–25.
- **F8** (critical, segment 26): “Razões de tamanho” makes the values from about 8 to over 100 sound like ratios of the coin sizes themselves. In context, they are turnover ratios comparing coins of different sizes. “Uma falha” can also be read as a malfunction rather than a failure to meet the threshold.  
  Proposed fix: Seu protocolo observa que os efeitos vistos na exploração (razões de rotatividade entre moedas de diferentes tamanhos, de cerca de 8 a mais de 100) superam em muito um fator de 2, de modo que não atingir esse limiar teria sido informativo.
- **F9** (major, segment 27): “Seu teste foi decidido por esses limites” can mean that the bounds determined which test to run. The English means that the bounds were used to judge the test result and might not suffice to resolve it.  
  Proposed fix: No mesmo estudo, conhece-se apenas o intervalo em que está o estoque das maiores moedas, não seu valor exato. Por isso, o resultado do teste foi avaliado com base nesses limites, e o protocolo já previa um desfecho possível: “em aberto porque os limites não permitem decidir”.

## Could not verify

- Whether the bracketed Portuguese study titles in segments 17, 19 and 32 match the titles on the linked pages, which were not supplied.
