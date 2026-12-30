# Translation review: /pt/podcast/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5c8bfafea8d11e0eea660ad37000d2557884be76dc5e02a42e3c91b09dfcea05`; 16348 tokens in, 3735 out; about $0.04.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. Faltam as traduções de dois títulos, e outros trechos precisam preservar com mais clareza a divulgação sobre a narração por IA e a distinção entre o que os estudos medem e o que um leitor poderia interpretar como pagamentos.

## Findings

- **F1** (major, segment 2): “Uma voz de IA declarada” não deixa claro o que é informado ao ouvinte: que a voz usada na narração é gerada por IA.  
  Proposed fix: Ouça os estudos publicados do The Economic Node, lidos em voz alta a partir do texto original, com transcrições e indicação explícita de que a voz é gerada por IA.
- **F2** (critical, segment 6): “Além de uma abertura e um encerramento fixos que dizem isso, cada palavra é o texto publicado” não delimita com clareza a exceção: a abertura e o encerramento informam que a voz é gerada por IA; fora desses trechos, a narração reproduz o texto publicado e aprovado por um editor humano.  
  Proposed fix: Com exceção da abertura e do encerramento fixos, que informam que a voz é gerada por IA, todas as palavras da narração reproduzem o texto publicado, aprovado por um editor humano; tabelas, código e gráficos ficam de fora.
- **F3** (critical, segment 6): “A página escrita é a versão oficial” não esclarece que, se a narração divergir do texto, é o texto escrito que prevalece. O áudio também é publicado pelo projeto e pode ser entendido como oficial.  
  Proposed fix: Em caso de divergência, prevalece o texto da página. A pronúncia pode ser imperfeita.
- **F4** (critical, segment 12): “As moedas pequenas carregam muito mais taxas do que valor” pode dizer que as taxas superam o valor das próprias moedas. A comparação é entre duas parcelas: a das taxas e a do valor total. “Moedas pequenas” também não identifica as moedas como porções separadas de bitcoin nem deixa claro que se trata de pequeno valor.  
  Proposed fix: [As moedas de bitcoin de pequeno valor (porções separadas de bitcoin) representam uma parcela muito maior das taxas do que do valor total]
- **F5** (major, segment 13): “Moedas maiores” pode sugerir tamanho físico em vez de valor, e “bloqueios” pode ser entendido como impedimentos ou congelamentos, em vez de travas de segurança com chaves.  
  Proposed fix: [As moedas de bitcoin de maior valor têm travas de segurança com mais chaves?]
- **F6** (major, segment 14): “O bitcoin foi gasto” é o primeiro uso de “gasto” na página e não traz a explicação exigida pelo glossário. Em um título lido isoladamente, pode sugerir compras ou pagamentos, embora a pergunta seja sobre movimentações.  
  Proposed fix: [Depois de uma hora, o bitcoin foi gasto (isto é, movido, não necessariamente em um pagamento) com mais frequência do que o normal?]
- **F7** (major, segment 15): O título “Do Bitcoin amounts match round dollar figures, like $50?” ficou apenas em inglês. Falta a tradução entre colchetes depois do link.  
  Proposed fix: [Quantias em bitcoin correspondem a valores redondos em dólares, como US$ 50?]
- **F8** (major, segment 17): “O Bitcoin às vezes andou devagar” pode ser lido isoladamente como referência ao desempenho do preço do bitcoin, em vez de à lentidão da rede.  
  Proposed fix: [Às vezes, a rede Bitcoin funcionou mais devagar. As taxas subiram nessas ocasiões?]
- **F9** (major, segment 18): O título “In 2014–25, big coins were spent more, but less so lately” ficou apenas em inglês. Falta traduzir tanto o resultado para 2014–25 quanto a ressalva de que a diferença diminuiu mais recentemente.  
  Proposed fix: [Em 2014–25, as moedas de bitcoin de maior valor foram gastas (movidas, não necessariamente em pagamentos) com mais frequência do que as de menor valor, mas a diferença foi menor nos anos mais recentes]
- **F10** (major, segment 19): “O bitcoin é gasto mais ou menos do que antes?” pode ser lido como uma pergunta sobre o volume usado em compras, em vez de sobre a frequência com que o bitcoin é movido.  
  Proposed fix: [O bitcoin é gasto (isto é, movido, não necessariamente em um pagamento) com mais ou com menos frequência do que antes?]

## Could not verify

- A correspondência dos títulos citados nesta página com os títulos exibidos nas páginas de destino, que não foram fornecidas.

## Minimal-diff review, 2026-12-28

Segments [12, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 12 appends a finding from a different study, and segment 16 lacks the required Portuguese title.

- **F11** (critical, segment 12): The bracketed text «No Bitcoin, as moedas pequenas carregam muito mais taxas do que valor» states a finding from a different study. The English asks a conditional question about whether new signatures would cost more than the value in very small bitcoin coins. Replace the bracketed text with a translation of that question, using «moedas de bitcoin de valor muito baixo» so that «tiny» clearly refers to value, not physical size.  
  Proposed fix: [Novas assinaturas do Bitcoin custariam mais do que valem as moedas de bitcoin de valor muito baixo?]
- **F12** (major, segment 12): The linked text «As novas assinaturas do Bitcoin custariam mais do que as moedas minúsculas contêm?» replaces the study’s exact English title. For links to TEN’s own studies, keep the English title inside the link and put the Portuguese translation in square brackets after it.  
  Proposed fix: Would new Bitcoin signatures cost more than tiny coins hold?
- **F13** (major, segment 16): The linked title «Do Bitcoin amounts match round dollar figures, like $50?» correctly stays in English, but the Portuguese translation is missing. Insert it in square brackets immediately after the title link and before the audio element.  
  Proposed fix: [Quantias em bitcoin correspondem a valores redondos em dólares, como US$ 50?]

## Minimal-diff review, 2026-12-29

Segments [12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Yes. Segment 12 is faithful enough to publish as a labelled translation. No critical or major fixes are needed.

None.
