# Translation review: /pt/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `9b561f14a9d7bd77085f63a0bcf91921a1b64898bed057bcc27668796848e0c5`; 32566 tokens in, 12108 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs corrections to the main turnover comparisons, the statistical test criteria, the limits of the 2026 check, and several technical labels before it can be published as a labelled translation.

## Findings

- **F1** (major, segment 1): “Moedas grandes” drops “bitcoin” from the title, leaving the type of coin unspecified.  
  Proposed fix: Moedas grandes de bitcoin se movem mais rápido, mas a diferença diminuiu
- **F2** (critical, segment 2): “Quanto ela se move” asks how much the coin moves, not how often. “Uma moeda” drops “bitcoin,” “giraram” obscures the turnover measure, and “de 54” drops “about.”  
  Proposed fix: O tamanho de uma moeda de bitcoin prevê com que frequência ela se move? As moedas grandes tiveram rotatividade muito maior em 2014–2025, mas a diferença caiu de cerca de 54 vezes para 6,5 vezes em 2023–25.
- **F3** (critical, segment 10): “Foi gasto cerca de 39 vezes mais” can refer to the amount spent. The English specifies a ratio of spending frequencies relative to the amount held.  
  Proposed fix: <b>Moedas maiores são gastas com mais frequência:</b> em 2014–2025, a frequência de gasto do bitcoin em moedas de 100 BTC ou mais, em relação à quantia guardada, foi cerca de 39 vezes a do bitcoin em moedas de 1.000–10.000 sats (um sat é um centésimo de milionésimo de bitcoin).
- **F4** (critical, segment 11): “Foi gasto cerca de 54 vezes mais” does not specify that the multiples compare how often bitcoin was spent, rather than how much was spent.  
  Proposed fix: <b>Mas a diferença diminuiu:</b> ao ajustar uma única linha aos oito tamanhos, a frequência de gasto do bitcoin nas maiores moedas, em relação à quantia guardada, foi cerca de 54 vezes a das menores em 2014–19, 38 vezes em 2020–22 e 6,5 vezes em 2023–25.
- **F5** (major, segment 12): “Sem volta” can mean that a change is irreversible. The heading reports only that the rate has not returned to the earlier high level so far.  
  Proposed fix: <b>Sem retorno ao nível de 2020–22 até agora:</b>
- **F6** (critical, segment 19): “A maior foi gasta cerca de 39 vezes mais do que a menor” says the band itself was spent and can be read as a comparison of amounts rather than frequencies.  
  Proposed fix: No período todo, as oito faixas se alinharam em ordem de tamanho: em relação à quantia guardada, a frequência de gasto do bitcoin na maior faixa foi cerca de 39 vezes a da menor.
- **F7** (critical, segment 22): “A diferença se fechou” implies that the gap disappeared, whereas the heading describes a narrowing.  
  Proposed fix: Ano a ano: as faixas intermediárias desaceleraram, e a diferença diminuiu
- **F8** (major, segment 23): “Células mais escuras são mais rápidas” makes the cells themselves faster instead of telling the reader what the shading represents.  
  Proposed fix: células mais escuras indicam maior rotatividade
- **F9** (major, segment 24): “Células mais escuras são mais rápidas” does not state clearly that darker shading represents higher turnover.  
  Proposed fix: Células mais escuras indicam maior rotatividade.
- **F10** (major, segment 36): “Células mais escuras são mais rápidas” does not state clearly that darker shading represents higher turnover.  
  Proposed fix: Células mais escuras indicam maior rotatividade.
- **F11** (major, segment 48): “Aproximadamente o mesmo múltiplo mais rápido” obscures the rule for reading the color scale: each step corresponds to approximately the same multiplicative increase.  
  Proposed fix: A cada passo para um tom mais escuro, a rotatividade aumenta aproximadamente pelo mesmo fator.
- **F12** (critical, segment 52): “Medido através dos oito tamanhos, bitcoin [...] foi gasto cerca de 54 vezes mais” attaches the measurement to bitcoin and does not say the multiples compare spending frequency. “2023–25 é bem menor” leaves it unclear what is smaller.  
  Proposed fix: Na comparação que leva em conta as oito faixas, a frequência de gasto do bitcoin nas maiores moedas foi cerca de 54 vezes a das menores em 2014–19, cerca de 38 vezes em 2020–22 e cerca de 6,5 vezes em 2023–25. A comparação apenas entre a menor e a maior faixa dá cerca de 66, 115 e 9 vezes: os dois períodos anteriores trocam de ordem, mas, nos dois casos, a diferença é bem menor em 2023–25.
- **F13** (major, segment 73): “Aquele tamanho mudou muito” can suggest the size itself changed, rather than its turnover. “Cada passo da escala multiplica” is incomplete as an instruction for reading the axis.  
  Proposed fix: Pontos muito afastados indicam que a frequência de gasto daquela faixa mudou muito. A escala é multiplicativa: 1, 3, 10, 30, 100.
- **F14** (critical, segment 75): “De um quinto a um terço das vezes” reads as a fraction of individual occasions rather than a ratio between the two periods’ spending frequencies. “O quanto mais mudou bastante” obscures what changed in the main finding.  
  Proposed fix: Em 2023–25, a frequência de gasto das moedas de 0,01 a 1 BTC ficou entre um quinto e um terço da registrada em 2014–19. As menores moedas, de 1.000 a 10.000 sats, aceleraram de menos de uma vez por ano para cerca de duas. E as maiores, de 100 BTC ou mais, caíram de 44 por ano em 2014–19 e de 74 em 2020–22 para 17. Este é o achado principal. Em 2014–2025, as moedas maiores foram gastas com mais frequência, mas a diferença de frequência entre os tamanhos variou muito, por isso ela não é uma característica fixa do sistema.
- **F15** (major, segment 78): “Uma rajada de regastos rápidos” is an opaque calque and can suggest that the same output was spent repeatedly. The heading refers to a burst of spending soon after the very largest coins were created.  
  Proposed fix: As moedas de maior valor: um pico de gastos logo após a criação
- **F16** (critical, segment 121): “Mais do que testa o padrão de novo” can imply the check does retest the pattern, just to a lesser extent. The English explicitly contrasts checking for a return with testing the pattern afresh.  
  Proposed fix: Era uma verificação fácil de passar: 2023–25 já estava muito abaixo do patamar. Assim, o resultado mostra que não houve retorno ao nível do período mais ativo, e não constitui um novo teste do padrão.
- **F17** (major, segment 130): In “se ele caía,” the masculine pronoun points to the dot or the year. The threshold applies to the spending rate.  
  Proposed fix: A verificação definida de antemão era se a taxa de gasto havia caído para metade do nível de 2020–22 ou menos.
- **F18** (critical, segment 134): “Entre meio centavo e cinco centavos” and “entre US$ 1 e US$ 10” omit the approximation on both historical dollar ranges and present their endpoints as exact.  
  Proposed fix: As faixas são definidas em bitcoin, portanto seu valor em dólares mudou muito ao longo do tempo: 1.000–10.000 sats valiam de cerca de meio centavo de dólar a cinco centavos em 2014 e de cerca de US$ 1 a US$ 10 em 2025, com base no preço médio de fechamento diário de cada ano.
- **F19** (major, segment 134): “Quem detém uma faixa de tamanho nem por que ela se move” makes the size band itself the thing that someone holds and that moves.  
  Proposed fix: Não conseguimos dizer quem detém as moedas de uma faixa de tamanho nem por que elas se movem, e não tentamos identificar ninguém.
- **F20** (critical, segment 136): “Taxas que deixaram moedas pequenas mais caras ou mais baratas de mover” treats the effect of fees as established inside a list of untested explanations.  
  Proposed fix: da possibilidade de as taxas terem tornado mais caro ou mais barato movimentar moedas pequenas em anos diferentes
- **F21** (major, segment 136): “Padrões das carteiras de seleção de moedas e de troco” can be read as patterns of a type of wallet, rather than default settings for coin selection and change. “Lotes” names the batches, not the practice of batching.  
  Proposed fix: O mesmo vale para as configurações padrão das carteiras para seleção de moedas e troco, para os envios em lote e a consolidação, e para movimentos de preço que deslocam quantias entre faixas fixas em bitcoin.
- **F22** (major, segment 138): “Cédulas grandes” can mean physically large notes rather than high-denomination notes. “Distinguir saldos de uso de poupança” merges the two categories that the source contrasts.  
  Proposed fix: Use “com as cédulas de maior valor nominal amplamente guardadas como poupança” and “Então, o tamanho da moeda por si só não permite distinguir os saldos mantidos para pagamentos dos saldos mantidos como poupança”.
- **F23** (major, segment 162): The cited The Economic Node study title appears only in translation; the glossary requires the English title followed by the translation in brackets.  
  Proposed fix: <b>Dá contexto a:</b> <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small coins move more, while bitcoin as a whole moves less [Moedas pequenas se movem mais, enquanto o bitcoin como um todo se move menos]</a>.
- **F24** (major, segment 166): The linked methods note’s title is given only in Portuguese, rather than keeping the English title with a bracketed translation.  
  Proposed fix: <b>Ainda não conhece nosso modo de trabalhar?</b> <a href="/methods/notes/why-we-timestamp-protocols/">Why we fix our tests before looking at the results [Por que fixamos nossos testes antes de olhar os resultados].</a>
- **F25** (critical, segment 177): “A soma do estoque de fim do dia do período” can be read as the closing stock on the period’s final day. The denominator sums the closing stock from each day in the period.  
  Proposed fix: Rotatividade em valor = 365,25 × sats gastos em um período ÷ a soma dos estoques no fim de cada dia do período.
- **F26** (critical, segment 177): “Inclinação do ln da rotatividade entre b1 e b8” can mean the slope between the two endpoints. The fit uses all eight bands, unlike the separately reported end-band ratios.  
  Proposed fix: exp de 7 × a inclinação obtida no ajuste do ln da rotatividade às oito faixas, de b1 a b8
- **F27** (major, segment 187): “A idade média ao ser gasta” makes age the thing that is spent. “Em 10 BTC ou mais” does not clearly identify the coins to which the 7–8 days apply.  
  Proposed fix: A idade média das moedas no momento do gasto caiu com o tamanho, de 96 dias para 7–8 dias nas moedas de 10 BTC ou mais (ρ −0,98).
- **F28** (major, segment 191): “Ajustada pela construção” leaves unclear that the adjustment is for how transactions are structured.  
  Proposed fix: A diferença de idade, ajustada pela estrutura das transações, diminuiu de 9,63 vezes em 2014–2022 para 1,98 vez em 2023–2025 (razão 0,21, intervalo de 95% 0,15–0,30).
- **F29** (major, segment 192): “Transferências de serviços” can mean transfers of services themselves. The source means transfers carried out by service operators.  
  Proposed fix: Transferências feitas por serviços, troco, seleção de moedas e taxas são mecanismos possíveis.
- **F30** (critical, segment 195): “54% do valor gasto de 100+ BTC” can make 100+ BTC look like the total spent rather than the size threshold for the coins that define the denominator.  
  Proposed fix: Moedas criadas com 10.000 BTC ou mais responderam por 54% do valor gasto a partir de moedas de 100 BTC ou mais em 2020–22 (idade média por moeda de 0,7 dia);
- **F31** (major, segment 198): “Idade média ao ser gasta” does not name the coins being spent; the timing clause grammatically attaches to “idade.”  
  Proposed fix: Rotatividade em valor por ano; idade média das moedas no momento do gasto, em dias (média por moeda).
- **F32** (major, segment 201): The table heading “Idade média ao ser gasta” leaves age as the apparent subject of “ser gasta.”  
  Proposed fix: Idade média das moedas no momento do gasto: 2014–19 / 2020–22 / 2023–25
- **F33** (critical, segment 225): “Difere em ≥ 2” reads as an additive difference, but the criterion is a factor of at least 2. “Entre b1 e b8” can also imply an endpoint-only fit rather than a fit across all eight bands.  
  Proposed fix: H2 dependência do período: a razão ajustada do topo à base (exp de 7 × a inclinação obtida no ajuste do ln da rotatividade às oito faixas, de b1 a b8) varia entre os períodos por um fator ≥ 2 (limite inferior de 95% de máx ÷ mín)
- **F34** (critical, segment 235): “Não há rotatividade superior finita” can be read as saying that there is no higher finite turnover value. The correction says there is no finite upper bound on turnover.  
  Proposed fix: A saída da execução congelada é mantida sem alterações; data/p009c_correction.json registra os valores corrigidos legíveis por máquina e informa que, se o estoque residual não for positivo, a rotatividade não tem limite superior finito, em vez de assumir um valor negativo.
- **F35** (critical, segment 242): “Dividida pelas moedas gastas” does not identify the denominator as a count, rather than the value of the coins. The wording also makes the order of the two divisions unclear.  
  Proposed fix: <b>Idade média das moedas no momento do gasto A:</b> em 2014–2025, soma das idades em blocos das moedas gastas dividida pelo número de moedas gastas; o resultado é dividido por 144 blocos por dia. <b>Rotatividade por contagem (exploratória):</b> a mesma razão de médias, usando a contagem de moedas em vez da quantidade em sats.
- **F36** (critical, segment 244): “Nenhum dia de faixa negativo” does not say what must not be negative. This stopping rule concerns the reconstructed stock for each band on each day.  
  Proposed fix: T0: estoque reconstruído entre 99,9% e 100% da emissão no bloco 979.414 e estoque não negativo em todas as faixas em todos os dias; interromper o teste se alguma condição não for atendida. Passou (99,9996%).
- **F37** (major, segment 249): The standalone label “Idade média ao ser gasta” does not identify what is spent.  
  Proposed fix: Idade média das moedas no momento do gasto
- **F38** (major, segment 276): “Verificação de construção” does not identify what is constructed and can be mistaken for a check on dataset or model construction.  
  Proposed fix: Verificação da estrutura das transações (P009b)
- **F39** (critical, segment 281): “ρ de Spearman ≤ −0,7 entre b1 e b8” can imply a comparison of the two endpoints. The correlation criterion applies across all eight bands.  
  Proposed fix: H1: limite inferior de 95% de R padronizado ≥ 2 e ρ de Spearman ≤ −0,7 nas oito faixas, de b1 a b8
- **F40** (critical, segment 289): “Sustentada (enfraquecendo)” can imply that support for the hypothesis is weakening. The verdict is that the hypothesis of a weakening age gap was supported.  
  Proposed fix: Sustentada (redução da diferença de idade)
- **F41** (major, segment 290): “O gradiente sobrevive à construção” does not convey the result label: the gradient remains after accounting for transaction construction.  
  Proposed fix: Classe de resultado fixada de antemão: <b>o gradiente se mantém após o ajuste pela estrutura das transações</b>.
- **F42** (major, segment 293): “Reenviadas em cerca de uma hora” can mean resent at roughly the one-hour mark, excluding faster resends. The source describes a cutoff of about one hour and classifies those resends as internal movement.  
  Proposed fix: e trata as moedas reenviadas em até cerca de uma hora como movimentação interna
- **F43** (major, segment 302): “Verificação de construção P009b” fails to identify transaction construction as the object of this audit-trail entry.  
  Proposed fix: Verificação da estrutura das transações P009b
- **F44** (major, segment 303): “O gradiente sobrevive à construção” obscures what the check found: the gradient persists after adjusting for transaction construction.  
  Proposed fix: Concluído (12 de dezembro de 2026, 19:08 UTC): o gradiente se mantém após o ajuste pela estrutura das transações
- **F45** (major, segment 306): “Verificações de pesquisa prévia” can be read as verification of the project’s earlier research. This entry records checks of prior work in the literature.  
  Proposed fix: Verificações de trabalhos anteriores: etapa A na abertura, etapa B antes do teste por período, verificação final da contribuição
- **F46** (major, segment 308): “Carimbo de tempo no Bitcoin a seguir” can suggest that the timestamp is shown next in the text. The audit entry says the Bitcoin timestamp was to be added later.  
  Proposed fix: Teste por período P009c congelado por commit antes da execução (carimbo de tempo no Bitcoin a ser feito posteriormente); executado uma vez
- **F47** (major, segment 323): The cited versioned measure “Value turnover by output size band” is identified only by its translated title.  
  Proposed fix: <a href="/methods/measures/#value-turnover-by-band">Value turnover by output size band [Rotatividade em valor por faixa de tamanho da saída]</a> <span class="muted">(versão 1)</span>
- **F48** (major, segment 324): The cited versioned measure “Count turnover by output size band” is identified only by its translated title.  
  Proposed fix: <a href="/methods/measures/#count-turnover-by-band">Count turnover by output size band [Rotatividade por contagem por faixa de tamanho da saída]</a> <span class="muted">(versão 1)</span>
- **F49** (major, segment 325): The cited versioned measure “Mean age at spending” loses its English title, and “Idade média ao ser gasta” does not identify what is spent.  
  Proposed fix: <a href="/methods/measures/#age-at-spending">Mean age at spending [Idade média das moedas no momento do gasto]</a> <span class="muted">(versão 1)</span>
- **F50** (major, segment 335): “Verificações de pesquisa prévia” can imply a recheck of the project’s own earlier research rather than checks of prior work in the literature.  
  Proposed fix: Primeira publicação. <span class="muted">Por quê: publicação após os testes congelados P09, P009b e P009c, as sessões de exploração, as verificações de trabalhos anteriores e as revisões, aprovada pelo fundador.</span>

## Could not verify

- Segment 236: “outside review” can mean external review, as translated, or that the check was outside the scope of the review. The supplied text does not settle which was intended.
- The rendered charts and the contents of linked pages and files were not provided. The review covers their supplied labels, descriptions and link text.
