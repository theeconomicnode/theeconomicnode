# Translation review: /pt/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ce6840b8e095a474a4a0974f0e665e511bafc8b695f8ae79cb6e294d0c71c960`; 15649 tokens in, 6405 out; about $0.10.

Segments reviewed this round: [1, 66, 69, 106, 120, 122, 129, 130, 158, 299, 300, 312, 315, 329, 344, 403] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation drops the date range from a cited finding, introduces an overbroad denominator in a label, and changes or obscures several details about how the evidence was measured and checked.

## Findings

- **F1** (major, segment 1): “Dólares redondos” makes the dollars themselves sound round and can suggest whole-dollar amounts. The title asks whether bitcoin amounts match round figures expressed in dollars.  
  Proposed fix: Valores em bitcoin correspondem a valores redondos em dólares, como US$ 50?
- **F2** (critical, segment 69): “Como proporção de todos os valores da faixa” adds a denominator that the label does not state. The calculation uses eligible outputs, not all amounts in the range.  
  Proposed fix: Proporção excedente de valores redondos em dólares
- **F3** (critical, segment 106): “Em anos anteriores” replaces the exact study period, “In 2014–25,” in the bracketed translation of the cited title.  
  Proposed fix: [Em 2014–25, moedas de bitcoin de maior valor foram gastas com mais frequência, mas a diferença foi menor nos anos mais recentes]
- **F4** (major, segment 120): “Banda próxima de ±1% de R” can be read as a band of approximately ±1% rather than as the name of a band with a specified width.  
  Proposed fix: banda próxima (±1% de R) e bandas de fundo (3–5% de cada lado), ambas simétricas em termos logarítmicos, como implementado
- **F5** (major, segment 299): “Era possível estimar a contagem esperada” weakens the stricter version’s inclusion criterion. The English requires a clear background, not merely that an estimate was possible.  
  Proposed fix: (contando apenas valores redondos para os quais os valores vizinhos forneciam uma base clara para estimar a contagem esperada)
- **F6** (critical, segment 329): “Era possível identificar a moeda” says the currency could be identified. The English says it was known from the exchange where the trade took place.  
  Proposed fix: de modo que se sabia qual era a moeda pela corretora em que a negociação ocorreu.
- **F7** (major, segment 344): “Nível calibrado de acaso” obscures the limitation: the comparison dots do not provide a calibrated probability of a result occurring by chance. “O número real do euro” followed by “à direita de todas as 16 taxas” can also make 0,19% sound like an exchange rate rather than the result calculated using the real rate.  
  Proposed fix: <b>Como ler:</b> uma taxa de câmbio inventada se move exatamente como a real, mas seus números redondos não significam nada. Os pontos mostram os resultados produzidos por essas taxas, não uma probabilidade calibrada de obter um resultado por acaso. O resultado do euro com a taxa real, 0,19%, fica à direita dos resultados de todas as 16 taxas inventadas para o euro, por uma pequena margem.
- **F8** (critical, segment 403): “Com o código e as regras tal como foram congelados” adds a specific methodological claim that the code itself was frozen. “As frozen” does not specify that.  
  Proposed fix: Execução de confirmação nos 99% fora da amostra de descoberta, uma única vez, conforme o plano congelado (dois esclarecimentos de redação registrados acima)

## Could not verify

- The established Portuguese title of the study linked in segment 106 was not supplied; the proposed wording translates the English title in the segment.
