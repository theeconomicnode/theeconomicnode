# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5f9663bfff06595c9d13cea089aec40ba8fd13f4fe0cb9e61a67de730798db4f`; 27581 tokens in, 7335 out; about $0.06.

## Verdict

Publish as a labelled translation only after the fixes below. The description and several chart labels blur the distinction between fees and fee rates, and some technical passages obscure what was measured, compared, or reproduced.

## Findings

- **F1** (major, segment 1): “Com blocos mais lentos” omits Bitcoin and describes the blocks themselves as slower rather than saying they arrived more slowly.  
  Proposed fix: Quando os blocos do Bitcoin chegaram mais devagar, as taxas foram mais altas
- **F2** (critical, segment 2): “As taxas do Bitcoin” does not distinguish fee rates from total fees, and “mais as baixas” does not clearly say that the largest changes were at the cheap end of the market.  
  Proposed fix: De 2016 a 2024, as taxas por byte do Bitcoin subiram quando os blocos chegaram com menos frequência e caíram quando chegaram com mais frequência. As maiores variações ocorreram na ponta mais barata do mercado. Ocupação dos blocos e concentração da mineração em pools: questões em aberto.
- **F3** (major, segment 4): “Com blocos mais lentos” omits Bitcoin and describes the blocks themselves as slower rather than saying they arrived more slowly.  
  Proposed fix: Quando os blocos do Bitcoin chegaram mais devagar, as taxas foram mais altas
- **F4** (major, segment 23): “Oferta de blocos do Bitcoin e taxas” labels fee rates as fees in the chart's alternative text.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte
- **F5** (major, segment 25): “Oferta de blocos do Bitcoin e taxas” labels fee rates as fees in the chart's alternative text.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte
- **F6** (major, segment 34): “Oferta de blocos do Bitcoin e taxas” labels fee rates as fees, even though the chart plots changes in the median fee rate.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte
- **F7** (major, segment 40): “Oferta de blocos do Bitcoin e taxas” labels fee rates as fees, even though the chart plots changes in the median fee rate.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte
- **F8** (major, segment 51): “Com blocos 10% mais lentos” makes the 10% sound like a change in the speed of individual blocks rather than in the rate at which blocks arrived.  
  Proposed fix: Quando os blocos chegaram a um ritmo 10% menor,
- **F9** (major, segment 54): “Oferta de blocos do Bitcoin e taxas” labels fee rates as fees in the chart's alternative text.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte
- **F10** (major, segment 58): “Oferta de blocos do Bitcoin e taxas” labels fee rates as fees in the chart's alternative text.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte
- **F11** (major, segment 71): “Oferta de blocos do Bitcoin e taxas” labels fee rates as fees in the chart's alternative text.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte
- **F12** (major, segment 77): “Oferta de blocos do Bitcoin e taxas” labels fee rates as fees in the chart's alternative text.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte
- **F13** (major, segment 89): In “por unidade de espaço, medida dentro de cada bloco”, “medida” can attach to “unidade de espaço”. The English says it is the fee rate that is measured within each block.  
  Proposed fix: <b>Taxas por byte, não pessoas.</b> Medida dentro de cada bloco, a taxa por byte é o que uma transação ofereceu por unidade de espaço, e não o que alguma pessoa pagou no total nem por que pagou.
- **F14** (major, segment 104): “Quando o piso de taxas se impõe” can suggest that a floor is imposed. “When the fee floor binds” asks about periods when the floor prevents fees from falling further.  
  Proposed fix: Quando o piso impede que as taxas caiam mais, quanto espaço de bloco fica sem uso e quem paga acima do piso?
- **F15** (major, segment 140): “Intervalos de barato menos caro e de ocupação relativa” obscures the cheap-minus-dear slope contrast and makes the second interval sound like an interval for occupancy itself rather than for the relative difference in the fee response.  
  Proposed fix: os intervalos para a diferença entre as inclinações da ponta barata e da ponta cara e para a diferença de inclinação por ocupação como fração do valor absoluto da inclinação da mediana da taxa por byte
- **F16** (major, segment 175): “Barato menos caro” does not identify the two slopes being subtracted, and “fração por ocupação” can be read as the fraction of full blocks rather than the fullness-related slope difference expressed as a share of the median fee-rate slope.  
  Proposed fix: diferença entre as inclinações da ponta barata e da ponta cara de -3,55 a -4,41; diferença de inclinação por ocupação, como fração do valor absoluto da inclinação da mediana da taxa por byte, de -29% a -68%
- **F17** (critical, segment 180): “Um percentil de taxa igual a zero” can mean a percentile of total fees. The exclusion rule refers to a zero value for one of the fee-rate percentiles defined in the preceding segment.  
  Proposed fix: Pares sem retorno de preço ou com um percentil da taxa por byte igual a zero são descartados.
- **F18** (major, segment 205): “Percentis de taxa” can be read as percentiles of total fees, but the period table contains fee-rate percentiles.  
  Proposed fix: percentis da taxa por byte
- **F19** (critical, segment 244): “Cada saída é reconstruída byte a byte” can describe how reconstruction is performed. The English claims that rebuilding reproduces every output exactly, down to the byte.  
  Proposed fix: e a reconstrução reproduz todos os resultados de forma idêntica, byte por byte.

## Could not verify

- Text embedded in the chart images and content in the linked materials were not supplied.
