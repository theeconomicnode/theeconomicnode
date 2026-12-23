# Translation review: /pt/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a6d117fb6f44c4f4ebd5429e7d2820a05d4126fdc8892b922a8919f54303a7e5`; 32501 tokens in, 8382 out; about $0.15.

## Verdict

Only after the fixes below. Five translated citations omit the study period, three inline formulas have been altered, and several definitions or result labels could mislead readers about what was measured or concluded.

## Findings

- **F1** (major, segment 2): In the standalone description, “palavras-chave” can read as search keywords, and “como as contamos” can make it sound as though the glossary explains how those words are counted. The English refers to key terms and to how the measures are calculated.  
  Proposed fix: Em linguagem simples: o que significam os principais termos e as medidas que usamos para estudar o Bitcoin, como calculamos exatamente cada medida, quais são seus limites e como citar cada uma.
- **F2** (critical, segment 28): “Um número maior de moedas antigas” describes an increase in the absolute count, but the comparison holds the age proportions fixed. This is also the first use of “moeda de bitcoin,” and it lacks the required gloss distinguishing a coin from a whole bitcoin.  
  Proposed fix: Uma forma justa de comparar, de um ano para outro, com que frequência as moedas de bitcoin (porções individuais de bitcoin) foram gastas (movimentadas, não necessariamente em pagamentos). Mantém constantes as proporções de moedas mais antigas e mais novas, para que uma proporção maior de moedas antigas não dê a impressão de que as moedas foram gastas com menos frequência.
- **F3** (critical, segment 90): “Nos anos estudados” omits the exact 2014–25 period from the Portuguese study title.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
- **F4** (major, segment 93): The heading “Moeda (saída)” does not identify a piece of bitcoin; “moeda” alone can mean a currency. The glossary requires “bitcoin” in headings that use this term.  
  Proposed fix: Moeda de bitcoin (saída)
- **F5** (major, segment 94): The accessibility label names “Moeda (saída)” without identifying it as a bitcoin coin.  
  Proposed fix: Link para Moeda de bitcoin (saída)
- **F6** (major, segment 98): “1.000 sats” is the first use of “sats,” but the unit is not explained until later. A reader cannot place the study’s exclusion threshold here.  
  Proposed fix: Moedas de menos de 1.000 sats (cada sat equivale a um cem milionésimo de bitcoin) ficam de fora de nossos estudos.
- **F7** (major, segment 105): “Classe de tamanho da moeda (dólares)” can sound like a classification of a currency, rather than a classification of an individual bitcoin coin by its dollar value.  
  Proposed fix: Classe de valor em dólares da moeda de bitcoin
- **F8** (major, segment 106): The accessibility label “Classe de tamanho da moeda” does not identify the individual bitcoin coin being classified.  
  Proposed fix: Link para Classe de valor em dólares da moeda de bitcoin
- **F9** (critical, segment 112): The translation changes the numeric notation inside the inline formula, including the divisor “100,000,000” and the cutoff “10,000.” Inline code must be preserved exactly.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F10** (major, segment 128): “Ondas de poeira (dust)” gives a literal translation without conveying that the limitation concerns waves of very low-value coins, not physical dust.  
  Proposed fix: Ondas de moedas de valor ínfimo (dust) e de spam alteram o giro.
- **F11** (critical, segment 130): “Nos anos estudados” omits the exact 2014–25 period from the Portuguese study title.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
- **F12** (critical, segment 212): “Nos anos estudados” omits the exact 2014–25 period from the Portuguese study title.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
- **F13** (major, segment 220): “Os horários escritos neles, somados entre todos os mineradores” can be read as saying the study adds the timestamps themselves together. The point is that the measurements aggregate data across all miners.  
  Proposed fix: Vemos blocos, não as pessoas por trás deles. Nossos estudos sobre mineração medem o ritmo dos blocos e os horários registrados neles com dados agregados de todos os mineradores.
- **F14** (critical, segment 235): “1,000 sats” was changed to “1.000 sats” inside the formula. The source notation must be retained in inline code.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F15** (major, segment 237): “Mais moedas passam por acaso” does not say that the coins meet the roundness criterion and can sound as though the coins move by chance. “Degrau” also obscures the comparison with multiples of 10.000 sats.  
  Proposed fix: Mais moedas atendem a esse critério por acaso do que ao critério de múltiplos de 10.000 sats, e não há correção pelo acaso.
- **F16** (critical, segment 249): “10,000 sats” was changed to “10.000 sats” inside the formula. The source notation must be retained in inline code.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F17** (major, segment 251): “O degrau é fixo, então fica mais rigoroso” makes the fixed interval sound like the thing that becomes stricter. It is the criterion for classifying small coins as round that becomes stricter.  
  Proposed fix: O intervalo entre os múltiplos é fixo, por isso o critério fica mais rigoroso para as moedas de bitcoin de menor valor à medida que o preço sobe.
- **F18** (major, segment 274): “Uma parte em cem milhões de um bitcoin” leaves the fraction awkwardly attached and does not use the fixed definition “cem milionésimo.”  
  Proposed fix: A pequena unidade do bitcoin: um sat equivale a um cem milionésimo de bitcoin.
- **F19** (major, segment 286): “São relatados separadamente” does not agree with “transações em lote,” obscuring what is reported separately.  
  Proposed fix: As transações em lote têm dez ou mais saídas e são relatadas separadamente.
- **F20** (critical, segment 302): “Nos anos estudados” omits the exact 2014–25 period from the Portuguese study title.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]
- **F21** (major, segment 312): The broken construction “os declaram o limite depois do fato” obscures the limitation: some older protocols specify the threshold retrospectively and disclose that they did so.  
  Proposed fix: O limite é um julgamento sobre o que importa. Alguns protocolos mais antigos só declaram esse limite depois da execução do teste e deixam isso explícito.
- **F22** (major, segment 317): “Moedas existentes” in the heading can be read as existing currencies rather than existing pieces of bitcoin.  
  Proposed fix: Taxa de gasto por contagem (moedas de bitcoin existentes)
- **F23** (major, segment 318): The accessibility label “moedas existentes” does not identify the items counted as bitcoin coins.  
  Proposed fix: Link para Taxa de gasto por contagem (moedas de bitcoin existentes)
- **F24** (major, segment 326): “Não gastos repetidos” can be read as excluding repeated purchases. The limitation is that the rate counts each starting coin at most once, rather than counting repeated uses of that coin.  
  Proposed fix: Cada moeda só pode ser gasta uma vez. A taxa é calculada por moeda existente no início do trimestre, sem contar usos repetidos da mesma moeda. Moedas criadas e gastas dentro do trimestre ficam de fora.
- **F25** (major, segment 331): “Moedas existentes” in the heading can be read as existing currencies rather than existing pieces of bitcoin.  
  Proposed fix: Taxa de gasto por valor (moedas de bitcoin existentes)
- **F26** (major, segment 332): The accessibility label “moedas existentes” does not identify the population as bitcoin coins.  
  Proposed fix: Link para Taxa de gasto por valor (moedas de bitcoin existentes)
- **F27** (major, segment 345): “Não resolvido” replaces “Em aberto,” the fixed Portuguese label for the unresolved result category.  
  Proposed fix: Sustentado, em aberto e descartado
- **F28** (major, segment 346): The accessibility label uses “não resolvido” rather than the fixed result label “em aberto.”  
  Proposed fix: Link para Sustentado, em aberto e descartado
- **F29** (major, segment 350): “Não resolvido” is not the fixed result label, and “os dados não puderam resolver” leaves unclear what the data could not settle.  
  Proposed fix: Sustentado: o resultado atendeu à regra que escrevemos antes da execução. Em aberto: a faixa era ampla demais ou cruzava o limite, de modo que os dados não permitiram chegar a uma conclusão. Descartado: toda a faixa ficou abaixo do menor efeito que importa.
- **F30** (major, segment 352): “Não resolvido” does not name the fixed result category “Em aberto,” weakening the link between the label and its distinction from no effect.  
  Proposed fix: Um resultado em aberto não é o mesmo que ausência de efeito. Significa que não foi possível chegar a uma conclusão.
- **F31** (major, segment 378): “A faixa gastou” and “suas posses médias” make a size category sound like a holder spending its own assets. The measure compares sats spent from coins in the category with the average amount of bitcoin in that category.  
  Proposed fix: Dividimos o total de sats gastos das moedas da faixa em um ano pela quantidade média diária de sats contida nessa faixa. Um giro de 10 significa que a quantidade gasta foi dez vezes a quantidade média contida na faixa. Isso não significa que cada moeda foi movimentada dez vezes.
- **F32** (critical, segment 384): “Nos anos estudados” omits the exact 2014–25 period from the Portuguese study title.  
  Proposed fix: [No período de 2014–25, as moedas de bitcoin com valores maiores foram gastas com mais frequência, mas a diferença diminuiu no período mais recente]

## Could not verify

- Whether the separate Portuguese accessibility strings replace the English aria-label values in the rendered page.
