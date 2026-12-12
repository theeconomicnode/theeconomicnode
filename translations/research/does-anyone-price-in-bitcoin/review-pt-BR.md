# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-12; brief sha256 `40a9f8b616453253cb9eb1eb840eae8c80239b4f23406dfc870d9160e2a829a8`; translation sha256 `ccb0e7270788b744444d087d1e7a51e1e02e9ac617921e584a6b3fa234570627`; 34202 tokens in, 7854 out; about $0.07.

## Verdict

Somente após as correções abaixo. A descrição precisa distinguir a abertura dos dados do momento em que eles foram vistos, e o título do gráfico precisa deixar claro que a liderança é medida por ano, não em cada dia individual.

## Findings

- **F1** (critical, segment 2): “Analisamos [...] com previsões congeladas antes de ver os dados” não deixa claro que as previsões foram testadas e troca o marco verificável da abertura dos dados pelo momento em que alguém os viu. O estudo distingue expressamente esses dois eventos.  
  Proposed fix: Os valores pequenos em bitcoin hoje são redondos em dólares ou em bitcoin? Testamos as previsões, congeladas antes da abertura dos dados, usando todos os blocos desde 2010.
- **F2** (major, segment 3): “Versão 1,0” altera o identificador da versão publicada. “1.0” é um rótulo de versão, não um número decimal a ser localizado; ele também aparece no nome do arquivo de dados.  
  Proposed fix: <span class="badge b-study">Estudo</span> <span class="muted">Versão 1.0 · Publicado em 10 de dezembro de 2026 · Última reavaliação em 10 de dezembro de 2026</span>
- **F3** (critical, segment 71): “Os dólares lideram em todos os dias” pode ser lido como liderança em cada dia desde 2025. O achado compara, por ano, a série que inclui todos os dias com a série restrita aos dias calmos.  
  Proposed fix: Desde 2025, os dólares lideram na comparação anual, tanto considerando todos os dias quanto considerando apenas os dias calmos
- **F4** (major, segment 75): “2023–24 ficaram próximos demais para decidir” põe os anos como objeto da comparação. O que ficou próximo demais para determinar a liderança foram as duas parcelas em cada um desses anos.  
  Proposed fix: Nos dias calmos, os dólares já estavam à frente em 2020–22, mas, em 2023–24, as duas parcelas ficaram próximas demais para determinar qual liderava. Por isso, a regra que fixamos de antemão situa em 2025 o início da liderança duradoura.
- **F5** (major, segment 106): “Cada achado é [...] reexecutado” atribui a reexecução ao achado, em vez de à análise que o produziu, e obscurece o procedimento de verificação descrito no link.  
  Proposed fix: <b>Veja como a pesquisa é feita.</b> <a href="/methods/">Nossos métodos: como testamos cada achado, repetimos a análise que o produziu e revisamos o achado.</a>
- **F6** (major, segment 270): “Transferências avulsas” pode indicar transferências não recorrentes. O contraste do trabalho citado é estrutural: uma única transferência na transação, em oposição a várias transferências na mesma transação.  
  Proposed fix: com valores em dólares inteiros muito mais frequentes nas transações com uma única transferência do que nas transações com várias transferências
- **F7** (major, segment 330): “Variação de preço do dia” pode indicar a mudança entre a abertura e o fechamento, ou entre fechamentos. O gráfico agrupa os dias pela amplitude entre a máxima e a mínima do próprio dia.  
  Proposed fix: os valores redondos segundo a amplitude entre a máxima e a mínima do preço de cada dia em 2025

## Could not verify

- No segmento 133, “first lead” não pode ser entendido literalmente como a primeira liderança histórica sem entrar em conflito com a liderança anterior mencionada na mesma frase. “Vantagem duradoura” segue a regra explicitada nos segmentos 70 e 247.
- No segmento 326, o inglês “open links” não esclarece se a revisão verificou o funcionamento dos links ou se eles levavam a materiais de acesso aberto. O trecho não permite confirmar qual sentido “acessibilidade dos links” deve preservar.
