# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2af2bcd7c2e9cf781935388b97bed5ac2e53456a3b4353606fdc1fc288f226ad`; 40132 tokens in, 10352 out; about $0.18.

## Verdict

Only after the fixes below. The description drops the finding for faster block production and obscures what the study could not determine. Several other passages blur what was measured, what was only hypothesized, or which scenarios the reported intervals represent.

## Findings

- **F1** (major, segment 1): In the standalone title, “As taxas subiram então?” leaves “então” open to a sequential reading: did fees rise afterward? The English asks whether Bitcoin's own fees rose when the network ran slower.  
  Proposed fix: Às vezes, o Bitcoin funcionou mais devagar. As taxas da rede subiram nesses momentos?
- **F2** (critical, segment 2): “Subiu com blocos (lotes) mais lentos, mais no barato” omits the finding that fees fell when blocks came faster. It also leaves out what the blocks are batches of and makes it unclear that the largest change was for the cheapest block space.  
  Proposed fix: De 2016 a 2024, as taxas do Bitcoin por unidade de espaço subiram quando os lotes de transações (blocos) chegaram com menos frequência e caíram quando chegaram com mais frequência. A variação foi maior no espaço mais barato.
- **F3** (critical, segment 2): “Blocos cheios, grandes mineradores: em aberto” names two topics but omits what was not settled: whether either mattered to the fee response.  
  Proposed fix: Não ficou estabelecido se blocos cheios ou grandes mineradores influenciaram essa resposta das taxas.
- **F4** (major, segment 4): “As taxas subiram então?” can ask whether fees rose afterward rather than whether Bitcoin's fees rose during the slowdown.  
  Proposed fix: Às vezes, o Bitcoin funcionou mais devagar. As taxas da rede subiram nesses momentos?
- **F5** (major, segment 10): “Blocos mais lentos andaram junto com taxas mais altas” can be read as saying the individual blocks were slower to process. The finding is about how often blocks arrived, and “andaram junto” is an awkward calque in this standalone summary.  
  Proposed fix: <b>De 2016 a 2024, quando os blocos do Bitcoin chegaram com menos frequência, as taxas foram mais altas, e as taxas mais baixas foram as que mais subiram.</b>
- **F6** (critical, segment 16): “Poderiam ter retido” can mean miners had the opportunity to withhold space but did not. The English leaves open whether anyone actually did it.  
  Proposed fix: Os mineradores, que acrescentam os blocos de transações do Bitcoin, podem ter retido espaço para elevar as taxas. Este estudo não permite dizer se algum deles fez isso.
- **F7** (critical, segment 23): “O Bitcoin andou 10% mais devagar, com menos blocos por dia” applies 10% to a general network slowdown and mentions fewer blocks separately. The figure refers specifically to 10% fewer blocks per day.  
  Proposed fix: Quando o Bitcoin produziu 10% menos blocos por dia, sua taxa típica foi cerca de 36% mais alta
- **F8** (major, segment 25): The standalone alt text uses “ponta barata”, “meio” and “ponta cara” without clearly identifying them as parts of the market for space in Bitcoin blocks.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de barras que mostra quanto a taxa por byte foi mais alta em períodos de duas semanas com 10% menos blocos por dia, de 2016 a 2024. Na faixa mais barata do espaço dos blocos, +79% (46% a 104%); no meio do mercado, onde se mede a taxa por byte típica, +36% (21% a 46%); na faixa mais cara, +16% (8% a 24%). As faixas entre parênteses são os intervalos de 95%.
- **F9** (critical, segment 26): “10% do espaço mais barato” can mean 10% of an already cheap subset. The label identifies the cheapest 10% of all block space.  
  Proposed fix: Os 10% mais baratos do espaço do bloco
- **F10** (critical, segment 28): “10% do espaço mais caro” can mean 10% of an already expensive subset. The label identifies the most expensive 10% of all block space.  
  Proposed fix: Os 10% mais caros do espaço do bloco
- **F11** (major, segment 30): As in segment 25, “ponta barata”, “meio” and “ponta cara” do not clearly tell a standalone reader which parts of the block-space market the three bars represent.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de barras que mostra quanto a taxa por byte foi mais alta em períodos de duas semanas com 10% menos blocos por dia, de 2016 a 2024. Na faixa mais barata do espaço dos blocos, +79% (46% a 104%); no meio do mercado, onde se mede a taxa por byte típica, +36% (21% a 46%); na faixa mais cara, +16% (8% a 24%). As faixas entre parênteses são os intervalos de 95%.
- **F12** (critical, segment 31): “10% do espaço mais barato” attaches 10% ambiguously to the cheap subset rather than identifying the cheapest tenth of all block space.  
  Proposed fix: Os 10% mais baratos do espaço do bloco
- **F13** (critical, segment 33): “10% do espaço mais caro” attaches 10% ambiguously to the expensive subset rather than identifying the most expensive tenth of all block space.  
  Proposed fix: Os 10% mais caros do espaço do bloco
- **F14** (major, segment 87): “Seleção de quem entra” can suggest that people are selected. The mechanism under discussion is selection of transactions for inclusion in blocks.  
  Proposed fix: Lances, seleção das transações incluídas nos blocos e retenção de espaço são mecanismos possíveis aqui; nenhum foi observado.
- **F15** (critical, segment 88): “Uma fração maior de blocos cheios do que a mediana dos anos estudados” compares a share with what reads as the median year. The threshold is the median share of full blocks in the study window.  
  Proposed fix: O efeito foi mais forte quando os blocos estavam mais cheios (quando a fração de blocos cheios superou a mediana dessa fração na janela estudada)?
- **F16** (critical, segment 96): “Não podemos descartar toda outra influência sobre ambos” makes the limitation ambiguous: the study cannot rule out all other influences, not that it cannot rule out any. “Ambos” also leaves the two affected quantities unclear in Portuguese.  
  Proposed fix: Levamos em conta as variações do preço, mas não podemos descartar todas as outras influências que possam afetar tanto o ritmo dos blocos quanto as taxas por byte.
- **F17** (critical, segment 116): In “seu próprio script de execução e regras definidas antes”, the feminine “definidas” applies the advance-setting condition only to the rules. The disclosure also covers the test's dedicated runner, as segment 136 makes explicit.  
  Proposed fix: Um teste com os dados dos períodos de 2027, com um script de execução próprio e regras próprias, ambos definidos antes que esses dados sejam examinados, será publicado como uma nova versão datada, e esta versão será mantida.
- **F18** (major, segment 136): “Intervalos de barata-menos-cara” is an opaque calque that does not identify the quantities being subtracted. “As sensibilidades” likewise does not clearly name the sensitivity analyses added in the run.  
  Proposed fix: O que houve de novo na execução foram os intervalos de bootstrap, a divisão fixa por ocupação, os intervalos para a diferença entre as inclinações nos percentis 10 e 90 e para a diferença relativa por ocupação, além das análises de sensibilidade.
- **F19** (major, segment 136): “Seu executor de um único ano” can read as a person responsible for the test, rather than a script designed to run it on one year's data.  
  Proposed fix: Seu script para executar o teste com dados de um único ano
- **F20** (major, segment 141): “Taxas por byte confirmadas” makes it sound as if the rates themselves were verified. The passage concerns changes in the mix of fee rates among confirmed transactions.  
  Proposed fix: podem alterar a composição das taxas por byte das transações confirmadas ou a quantidade de espaço disponível em um bloco
- **F21** (critical, segment 152): “Não podemos descartar toda outra influência sobre ambos” repeats the ambiguous limitation in segment 96 and leaves unclear what the other influences could affect.  
  Proposed fix: Levamos em conta as variações do preço, mas não podemos descartar todas as outras influências que possam afetar tanto o ritmo dos blocos quanto as taxas por byte.
- **F22** (critical, segment 158): “Percentil de taxa igual a zero” can refer to a percentile of total fees rather than fee rates. The distinction changes which pairs are excluded.  
  Proposed fix: Pares sem retorno do preço ou com um percentil da taxa por byte igual a zero são descartados.
- **F23** (major, segment 164): “Em sats por byte virtual” introduces “sats” without the first-use gloss required by the glossary. The definition appears only later.  
  Proposed fix: em sats por byte virtual; um sat é a cem milionésima parte de um bitcoin
- **F24** (critical, segment 165): “Percentil de taxa igual a zero” again leaves open whether the zero-value exclusion applies to total fees or to fee rates.  
  Proposed fix: pares sem retorno do preço ou com um percentil da taxa por byte igual a zero.
- **F25** (critical, segment 197): “Estimam as taxas diárias” can mean total fees per day or a charge assessed daily. The cited study estimates daily observations of fees per unit of space, in USD per KB.  
  Proposed fix: estimam, com dados diários, as taxas por unidade de espaço em função do congestionamento, do preço e da adoção do SegWit em 2016–2021
- **F26** (critical, segment 197): “Nossa inclinação mediana de 2,9” reads as the median of several slopes. The statistic being compared is the magnitude of the slope estimated for the median fee rate.  
  Proposed fix: A inclinação que estimamos para a taxa por byte mediana tem magnitude de 2,9, acima dessa faixa (seu inverso, cerca de 0,35, é um cálculo aritmético, não uma elasticidade da demanda identificada)
- **F27** (major, segment 217): “Cada bloco comporta uma quantidade limitada” leaves the quantity unnamed. After “Para enviar bitcoin”, a reader could take it to mean a limit on the amount of bitcoin rather than on block space.  
  Proposed fix: Cada bloco tem espaço limitado
- **F28** (major, segment 221): “Períodos reais de duas semanas bem acima e bem abaixo disso” puts the periods themselves above and below the target. The line shows the observed block production rate in each period.  
  Proposed fix: As regras do Bitcoin buscam um ritmo estável de 144 blocos (lotes de transações) por dia. A linha mostra que, em períodos de duas semanas, o número de blocos por dia ficou bem acima e bem abaixo dessa meta.
- **F29** (major, segment 223): As in segment 221, “períodos reais de duas semanas bem acima e bem abaixo disso” fails to name what the line shows above and below the target: blocks per day.  
  Proposed fix: As regras do Bitcoin buscam um ritmo estável de 144 blocos (lotes de transações) por dia. A linha mostra que, em períodos de duas semanas, o número de blocos por dia ficou bem acima e bem abaixo dessa meta.
- **F30** (critical, segment 234): “Com blocos 10% mais lentos” attaches the percentage to the blocks themselves. The comparison is for periods with a 10% lower block arrival rate.  
  Proposed fix: Nos períodos com 10% menos blocos por dia, as taxas na ponta barata foram cerca de 79% mais altas (faixa de 46% a 104%); no meio, cerca de 36%; na ponta cara, cerca de 16% (faixa de 8% a 24%).
- **F31** (major, segment 235): “Podem ter aumentado seus lances” turns a general possible mechanism into a conjecture about what senders did in the periods studied. Here the English says that some senders may raise their bids to get in.  
  Proposed fix: Outra possibilidade é que alguns remetentes aumentem seus lances para que suas transações sejam incluídas.
- **F32** (major, segment 237): “Verificou essas regras contra a mesma história” is a calque that can suggest the rules themselves were validated. The final run applied those rules to the same historical data.  
  Proposed fix: Na execução final, aplicamos essas regras aos mesmos dados históricos; não foi um teste independente com dados ainda não examinados.
- **F33** (major, segment 239): “A resposta, se algo, tendeu a ser mais fraca” does not convey the hedge “if anything” naturally. The estimates point toward a weaker response if there was a difference, without establishing one.  
  Proposed fix: Nas duas medidas, as estimativas apontaram no sentido contrário ao previsto pela hipótese de restrição: se houve diferença, foi no sentido de uma resposta mais fraca quando a mineração era mais concentrada.
- **F34** (critical, segment 254): “Medida de concentração alta” and “medida de concentração baixa” sound like periods with high and low concentration. They are two assignment scenarios for blocks without an identified pool. What lies to the right of zero or crosses it is the interval, not the measure itself.  
  Proposed fix: O intervalo do cenário do limite superior fica inteiramente à direita de zero (uma resposta mais fraca, o oposto do que a hipótese de restrição prevê), mas o intervalo do cenário do limite inferior cruza o zero, então essa questão também continua em aberto.
- **F35** (major, segment 271): “Depois da execução congelada” can mean after a run that was paused or frozen, rather than after execution of the frozen protocol. The distinction matters because the counts were added afterward and were not new tests.  
  Proposed fix: As contagens brutas foram acrescentadas depois da execução do protocolo congelado, como descrições dos dados, não como novos testes.
- **F36** (major, segment 274): “Seleção de quem entra” again risks suggesting selection of people rather than selection of transactions for inclusion in blocks.  
  Proposed fix: Lances, seleção das transações incluídas nos blocos e retenção de espaço são mecanismos possíveis aqui; nenhum foi observado.
- **F37** (major, segment 276): “Evidências como se as taxas sobem” can initially be read as “as if fees rise” and obscures the two questions that could help distinguish the explanations.  
  Proposed fix: Para distinguir essas explicações, seria útil verificar se as taxas sobem quando há transações em espera e os blocos ficam parcialmente vazios — o que este estudo não testou — e se o efeito aumenta com a concentração dos pools.
- **F38** (major, segment 299): “Percentis de taxa” is ambiguous in the dataset inventory: readers could expect percentiles of total transaction fees rather than percentiles of the fee per unit of space.  
  Proposed fix: percentis da taxa por byte

## Could not verify

- The rendered charts and their placement were not supplied, so label placement and legibility could not be checked.
- The linked pages were not supplied, so their published Portuguese titles and headings could not be checked against references to them.
