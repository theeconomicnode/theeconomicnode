# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f2c142c7bb9972cd8b08d13313a557ba7fa12d539258a6d26543701924eb9c53`; 26587 tokens in, 6552 out; about $0.06.

## Verdict

Only after the fixes below. The description omits which property of mining pools was tested, the chart labels can be read as transaction ranks rather than market tenths, and two passages need to clarify which result or decision rule they refer to.

## Findings

- **F1** (major, segment 2): “Ocupação e pools: em aberto” omits concentration, so it no longer identifies what remains unresolved about mining pools. “Caíram com mais frequentes” also leaves the faster-block comparison grammatically incomplete.  
  Proposed fix: Entre 2016 e 2024, as taxas por byte do Bitcoin subiram quando os blocos chegaram com menos frequência e caíram quando chegaram com mais frequência, com as maiores variações na ponta barata do mercado. Ocupação dos blocos e concentração dos pools de mineração: questões em aberto.
- **F2** (major, segment 54): “Décimo mais barato” and “décimo mais caro” can be read as the tenth-cheapest and tenth-most-expensive items. The chart refers to the cheapest and most expensive tenths of block space.  
  Proposed fix: Gráfico de pontos da resposta da taxa por byte a 1% a mais de blocos por dia, com intervalos de 95%: décima parte mais barata -5,5%, mediana -2,9%, décima parte mais cara -1,4%.
- **F3** (major, segment 55): “Décimo mais barato” can be read as the tenth-cheapest item rather than the cheapest tenth of block space.  
  Proposed fix: Décima parte mais barata
- **F4** (major, segment 57): “Décimo mais caro” can be read as the tenth-most-expensive item rather than the most expensive tenth of block space.  
  Proposed fix: Décima parte mais cara
- **F5** (major, segment 58): “Décimo mais barato” and “décimo mais caro” can be read as the tenth-cheapest and tenth-most-expensive items. The chart refers to the cheapest and most expensive tenths of block space.  
  Proposed fix: Gráfico de pontos da resposta da taxa por byte a 1% a mais de blocos por dia, com intervalos de 95%: décima parte mais barata -5,5%, mediana -2,9%, décima parte mais cara -1,4%.
- **F6** (major, segment 59): “Décimo mais barato” can be read as the tenth-cheapest item rather than the cheapest tenth of block space.  
  Proposed fix: Décima parte mais barata
- **F7** (major, segment 61): “Décimo mais caro” can be read as the tenth-most-expensive item rather than the most expensive tenth of block space.  
  Proposed fix: Décima parte mais cara
- **F8** (critical, segment 167): “Só se ambos forem opostos” can mean the two bounds must point in opposite directions to each other. The rule instead uses the direction opposite to the restriction prediction as a classification for each bound.  
  Proposed fix: “não sustentada” só se, para ambos os limites, a classificação for de direção oposta à prevista pela hipótese de restrição ou de ausência de interação de magnitude relevante; caso contrário, em aberto
- **F9** (critical, segment 185): In “é mais acentuada que essa faixa, estimada com dados de todos os períodos de dificuldade ao longo de nove anos”, “estimada” can attach to “essa faixa”, attributing nine years of data to Buterin's range. The nine years belong to this study's estimate; Buterin's range came from two episodes.  
  Proposed fix: Nossa inclinação para a taxa por byte mediana, de 2,9 (equivalente a uma elasticidade de cerca de 0,35), foi estimada com dados de todos os períodos de dificuldade ao longo de nove anos, em vez de dois episódios, e com as pontas barata e cara medidas separadamente. Essa inclinação é mais acentuada do que a faixa estimada por Buterin.

## Could not verify

- The official titles of linked project pages were not supplied, so I could not verify whether any descriptive link text is also a page title subject to the bilingual citation rule.
