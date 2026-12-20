# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `b4252b45c8701d9d0f78d4c1fbcac674d17923d157acfb01624414fd99ccf4da`; 30267 tokens in, 8242 out; about $0.07.

## Verdict

Only after the fixes below. The description needs to distinguish fee rates from total fees, and several titles and chart labels need to make clear that the study measured how often blocks arrived. A few methods and disclosure passages also need more precise wording before publication.

## Findings

- **F1** (major, segment 1): “Blocos do Bitcoin mais lentos” can be read as blocks taking longer to process. The finding is about how often blocks arrived.  
  Proposed fix: Quando os blocos do Bitcoin chegaram com menos frequência, as taxas foram mais altas
- **F2** (critical, segment 2): “As taxas do Bitcoin” does not identify the measured quantity as fee rates. “Caíram com mais, sobretudo as baixas” leaves the comparison unfinished and can imply that only the decrease was greatest at the cheap end. “Ocupação e concentração de pools” does not identify what occupancy or concentration refers to.  
  Proposed fix: Entre 2016 e 2024, as taxas por byte do Bitcoin subiram quando os blocos chegaram com menos frequência e caíram quando chegaram com mais frequência. As menores taxas foram as que mais variaram. Ficou em aberto se blocos cheios ou a concentração da mineração em poucos pools reforçaram esse efeito.
- **F3** (major, segment 4): “Blocos do Bitcoin mais lentos” describes the blocks themselves as slower rather than saying they arrived less frequently.  
  Proposed fix: Quando os blocos do Bitcoin chegaram com menos frequência, as taxas foram mais altas
- **F4** (major, segment 32): In the chart title, “Blocos mais lentos” can suggest slower block processing rather than fewer blocks arriving per day.  
  Proposed fix: Menos blocos do Bitcoin por dia, taxas mais altas
- **F5** (major, segment 36): “Blocos mais rápidos” can be read as faster individual blocks. The axis refers to more blocks arriving per day.  
  Proposed fix: ← Mais blocos por dia
- **F6** (major, segment 37): “Blocos mais lentos” can be read as slower individual blocks. The axis refers to fewer blocks arriving per day.  
  Proposed fix: Menos blocos por dia →
- **F7** (major, segment 42): “Blocos mais rápidos” can be read as faster individual blocks. The axis refers to more blocks arriving per day.  
  Proposed fix: ← Mais blocos por dia
- **F8** (major, segment 43): “Blocos mais lentos” can be read as slower individual blocks. The axis refers to fewer blocks arriving per day.  
  Proposed fix: Menos blocos por dia →
- **F9** (major, segment 52): “A ponta barata do mercado de taxas subiu mais” makes it sound as if a market segment rose. The chart shows that the lowest fee rates rose the most.  
  Proposed fix: As taxas por byte mais baixas do Bitcoin foram as que mais subiram
- **F10** (major, segment 54): “Intervalos de 95% de quanto mais alta ficou a taxa” can be parsed as 95% of the increase, rather than as intervals around the estimated increases.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: o gráfico de pontos mostra quanto as taxas por byte foram mais altas quando chegaram 10% menos blocos por dia. As estimativas e seus intervalos de 95% são: décima parte mais barata +79% (46% a 104%), mediana +36% (21% a 46%), décima parte mais cara +16% (8% a 24%).
- **F11** (major, segment 58): “Intervalos de 95% de quanto mais alta ficou a taxa” can be parsed as 95% of the increase, rather than as intervals around the estimated increases.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: o gráfico de pontos mostra quanto as taxas por byte foram mais altas quando chegaram 10% menos blocos por dia. As estimativas e seus intervalos de 95% são: décima parte mais barata +79% (46% a 104%), mediana +36% (21% a 46%), décima parte mais cara +16% (8% a 24%).
- **F12** (major, segment 71): “Nenhum intervalo resolve a sua pergunta” can sound like a reference to the reader’s question. The alt text needs to state which questions the intervals leave open.  
  Proposed fix: Replace “nenhum intervalo resolve a sua pergunta” with “os intervalos não permitem concluir se a resposta das taxas por byte muda quando os blocos estão mais cheios ou quando a mineração está mais concentrada”.
- **F13** (major, segment 77): “Nenhum intervalo resolve a sua pergunta” can sound like a reference to the reader’s question. The alt text needs to state which questions the intervals leave open.  
  Proposed fix: Replace “nenhum intervalo resolve a sua pergunta” with “os intervalos não permitem concluir se a resposta das taxas por byte muda quando os blocos estão mais cheios ou quando a mineração está mais concentrada”.
- **F14** (major, segment 96): “Os blocos ficam parcialmente vazios” drops the distinction between blocks merely being partly empty and blocks being left partly empty despite transactions waiting. That distinction matters to the proposed check for withholding space.  
  Proposed fix: se as taxas sobem enquanto os blocos são deixados parcialmente vazios mesmo com transações à espera, algo que este estudo não testou
- **F15** (major, segment 103): “Ao testar essa relação” adds a reference to surrounding text and makes “as taxas” read as the subject of “testar”. The English question names the relationship it asks about without that reference.  
  Proposed fix: No teste com os dados ainda não vistos dos períodos de 2027, as taxas ainda sobem quando os blocos chegam com menos frequência?
- **F16** (major, segment 104): “O piso de taxas se impõe” can suggest that someone imposes a minimum fee. “Binds” asks about the case where the floor actually limits how low fees can go.  
  Proposed fix: Quando o piso limita até onde as taxas podem cair, quanto espaço de bloco fica sem uso e quem paga acima do piso?
- **F17** (major, segment 105): “Blocos ficam parcialmente vazios” drops “are left,” which connects the proposed check to unused capacity rather than simply describing block occupancy.  
  Proposed fix: As taxas sobem enquanto os blocos são deixados parcialmente vazios, depois de levar em conta a passagem do tempo?
- **F18** (critical, segment 121): “Antes que esses períodos sejam examinados” allows the data to be seen before the rules are set, provided they have not been examined. The English commitment is that the rules will be set before the periods are seen.  
  Proposed fix: Um teste com os dados dos períodos de 2027, com script de execução próprio e regras definidas antes que esses dados sejam vistos, será publicado como uma nova versão datada, e esta versão será mantida.
- **F19** (critical, segment 179): “Percentil de taxa igual a zero” can refer to a percentile of total fees. The exclusion rule applies to a zero fee-rate percentile.  
  Proposed fix: Pares sem retorno do preço ou com um percentil de taxa por byte igual a zero são descartados.
- **F20** (major, segment 184): “Lido ao contrário” does not clearly say that the fee response is obtained by taking the reciprocal of the demand elasticity.  
  Proposed fix: Tomando o recíproco dessa elasticidade, obtém-se uma resposta das taxas de cerca de 1,4–2,5% por 1% de mudança na capacidade.
- **F21** (critical, segment 184): “Taxas diárias por unidade de espaço de bloco” imports the study’s block-space measure into the description of Brown, Chiu and Koeppl’s work. The English explicitly distinguishes their measure, USD per KB.  
  Proposed fix: estimam, para cada dia, as taxas em USD por KB em função do congestionamento, do preço e da adoção do SegWit em 2016–2021
- **F22** (major, segment 186): “Cada revisão” can refer to each revision of the study, especially given the separate “Registro de revisões.” The English promises access to the assessments and the authors’ responses.  
  Proposed fix: cada avaliação com as nossas respostas
- **F23** (major, segment 204): “Percentis de taxa” leaves it unclear whether the period table contains percentiles of total fees or of fee rates. It contains fee-rate percentiles.  
  Proposed fix: percentis da taxa por byte
- **F24** (major, segment 207): “Revisões” can be mistaken for revisions to the study rather than the assessments published unedited with the authors’ responses.  
  Proposed fix: <b>Avaliações:</b> <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/materials/#reviews">todas as avaliações, sem edição, com as nossas respostas</a>.

## Could not verify

- The segments do not show which charts are marked page-only or how their titles, labels and captions appear in the rendered charts.
