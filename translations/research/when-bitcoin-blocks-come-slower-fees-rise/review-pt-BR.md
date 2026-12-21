# Translation review: /pt/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9325c968ce66f2a3035a161c66d9c1eff09449ca23ac08dbc3abf49644c5683a`; 38242 tokens in, 10904 out; about $0.09.

## Verdict

Only after the fixes below. The Portuguese needs to preserve the title’s conditional comparison, distinguish fee rates from total fees where that distinction affects interpretation, and clarify several chart labels and methodological statements.

## Findings

- **F1** (critical, segment 1): “As taxas subiram?” drops “when it did.” The title asks whether fees rose at all, rather than whether they rose when Bitcoin slowed down.  
  Proposed fix: Às vezes, o Bitcoin ficou mais lento. As taxas subiram quando isso aconteceu?
- **F2** (critical, segment 2): “As taxas” replaces the measured fee rates with an expression that can mean total fees, and “caíram com mais” leaves the faster-block comparison unfinished. “Ocupação e concentração de pools” also leaves a standalone reader guessing what was unresolved.  
  Proposed fix: Entre 2016 e 2024, as taxas por byte do Bitcoin subiram quando os blocos chegaram com menos frequência e caíram quando chegaram com mais frequência. As taxas por byte mais baixas foram as que mais variaram. Ainda não se sabe se blocos mais cheios ou a concentração da mineração em poucos grupos alteram essa relação.
- **F3** (critical, segment 4): “As taxas subiram?” again omits the condition that the question concerns periods when Bitcoin slowed down.  
  Proposed fix: Às vezes, o Bitcoin ficou mais lento. As taxas subiram quando isso aconteceu?
- **F4** (major, segment 10): “A ponta barata do mercado de taxas foi a que mais subiu” makes a market segment, rather than the fee rates in that segment, the thing that rose. The literal label obscures the result in a sentence reused on its own.  
  Proposed fix: <b>De 2016 a 2024, as taxas por byte foram mais altas nos períodos em que o Bitcoin produziu menos blocos por dia, e as taxas por byte mais baixas foram as que mais subiram.</b>
- **F5** (major, segment 18): “Distinguir a concorrência comum de mineradores que retêm espaço” contrasts competition with a group of miners, rather than with miners withholding space as a possible explanation.  
  Proposed fix: A seguir: uma possível razão para as taxas por byte mais baixas terem subido mais e por que os dados ainda não permitem distinguir a concorrência comum de uma possível restrição de espaço por parte dos mineradores.
- **F6** (critical, segment 26): “Cada um com seu intervalo de 95%” can refer to the two-week periods; the intervals belong to the three estimates. “Ponta barata” and “ponta cara” do not clearly identify the fee-rate categories in standalone alt text.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de barras que mostra quanto as taxas por byte foram mais altas em períodos de duas semanas com 10% menos blocos por dia, de 2016 a 2024. Cada estimativa tem um intervalo de 95%: taxas por byte mais baixas, +79% (46% a 104%); taxa por byte típica, +36% (21% a 46%); taxas por byte mais altas, +16% (8% a 24%).
- **F7** (critical, segment 31): “Cada um com seu intervalo de 95%” again can assign the intervals to the two-week periods rather than to the three fee-rate estimates. “Ponta barata” and “ponta cara” leave the categories unclear when the text is read alone.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de barras que mostra quanto as taxas por byte foram mais altas em períodos de duas semanas com 10% menos blocos por dia, de 2016 a 2024. Cada estimativa tem um intervalo de 95%: taxas por byte mais baixas, +79% (46% a 104%); taxa por byte típica, +36% (21% a 46%); taxas por byte mais altas, +16% (8% a 24%).
- **F8** (critical, segment 36): “10% menos blocos por dia do que o período anterior” grammatically compares a number of blocks with a period. The 10% is a comparison between the daily block counts in consecutive periods.  
  Proposed fix: <b>Como ler:</b> nos períodos de duas semanas em que o número de blocos por dia foi 10% menor que no período anterior, a taxa por byte típica foi cerca de 36% mais alta. Entre as taxas por byte mais baixas, a diferença foi de cerca de 79%; entre as mais altas, de cerca de 16%. As linhas finas mostram o intervalo de cada estimativa.
- **F9** (major, segment 49): “No ponto da décima parte mais barata de cada bloco” does not clearly identify the cutoff. The study uses the fee rate at the point that marks off the lowest tenth of block space, not a rate averaged over that tenth.  
  Proposed fix: Na faixa das taxas por byte mais baixas, a medida é a taxa no ponto que delimita a décima parte mais barata do espaço de cada bloco.
- **F10** (major, segment 52): “Blocos do Bitcoin mais lentos” can mean that individual blocks took longer to process. The chart title refers to how often blocks arrived.  
  Proposed fix: Quando os blocos do Bitcoin chegaram com menos frequência, as taxas foram mais altas
- **F11** (critical, segment 97): “Não podemos descartar toda outra influência” can be read as ruling out no individual alternative at all. The English says the study cannot rule out all other influences, not that it cannot rule out any.  
  Proposed fix: Levamos em conta as variações do preço, mas não podemos descartar todas as outras influências sobre ambos.
- **F12** (major, segment 103): “Quando o piso de taxas se impõe” is an opaque rendering of “when the fee floor binds.” The question is specifically about periods when the floor prevents rates from falling further.  
  Proposed fix: Quando o piso impede que as taxas caiam ainda mais, quanto espaço de bloco fica sem uso e quem paga acima do piso?
- **F13** (major, segment 107): “Sats por byte virtual” introduces the numerator of the unit without the required first-use gloss. The definition later on the page does not explain the unit here.  
  Proposed fix: A taxa que uma transação oferece por unidade de espaço de bloco que usa, em sats por byte virtual (um sat é um cem milionésimo de um bitcoin). Uma transação maior paga mais no total com a mesma taxa por byte.
- **F14** (major, segment 142): “Agrupamento de operações” obscures the specific practice of exchanges batching payments and omits the glossary term “lote.” “A capacidade de um bloco” can also be read as the protocol’s size limit, rather than how much a block holds in practice.  
  Proposed fix: <b>Alternativas não testadas:</b> taxas padrão e reajustes nas carteiras, pagamentos em lote pelas corretoras e demanda por serviços, aumentos de taxa para acelerar a confirmação (fee-bumping) e seleção de pacotes, além de mudanças no protocolo como o SegWit, podem alterar a composição das taxas por byte das transações confirmadas ou quanto um bloco comporta na prática. Algumas dessas alternativas afetam sobretudo a faixa das taxas por byte mais baixas.
- **F15** (major, segment 143): “Variantes de comprimento de bloco” can refer to Bitcoin blocks. The audit varied the length of the bootstrap blocks of consecutive period pairs.  
  Proposed fix: e as variantes do comprimento dos blocos de reamostragem e da definição de ocupação
- **F16** (major, segment 146): “O que a cadeia mostra” introduces “cadeia” without the required first-use gloss identifying it as Bitcoin’s blockchain.  
  Proposed fix: uma observação conta o que a cadeia (a blockchain do Bitcoin) mostra
- **F17** (critical, segment 150): “Oposto à previsão de restrição” can mean contrary to a prediction that restriction would occur. The estimate instead points in the opposite direction to the effect predicted if miners were restricting space.  
  Proposed fix: limite superior +28% (de +12% a +199%, na direção oposta à prevista pela hipótese de restrição de espaço)
- **F18** (major, segment 167): “Negativo = a previsão de restrição” does not say that a negative value is the direction predicted by the restriction hypothesis. It can be read as classifying a negative value as a prediction that restriction occurs.  
  Proposed fix: (um valor negativo indica a direção prevista pela hipótese de restrição de espaço)
- **F19** (critical, segment 191): “A direção oposta à da previsão de restrição” can imply that the intervals contradict a prediction that miners restrict space. They are opposite to the direction predicted under that hypothesis.  
  Proposed fix: Os dois intervalos ficam acima de zero, na direção oposta à prevista pela hipótese de restrição de espaço; como análise de sensibilidade, isso não muda a classe congelada.
- **F20** (critical, segment 197): “Um percentil de taxa igual a zero” leaves it unclear whether the exclusion checks a percentile of total fees or of fee rates. It checks the fee-rate percentile defined immediately above.  
  Proposed fix: Pares com retorno de preço ausente ou com um percentil da taxa por byte igual a zero são descartados.
- **F21** (critical, segment 204): “Um percentil de taxa igual a zero” again obscures which measure determines whether a pair is excluded.  
  Proposed fix: pares com retorno de preço ausente ou com um percentil da taxa por byte igual a zero.
- **F22** (critical, segment 205): “Usado apenas como controle do retorno do preço” says the daily close controls for the price return. The return is itself the control variable, calculated using the daily close.  
  Proposed fix: <b>Preço:</b> o fechamento diário da cotação BTC/USD, usado apenas para calcular o retorno do preço empregado como variável de controle.
- **F23** (critical, segment 232): “A resposta foi, se tanto, mais fraca” reads like an upper limit on how much weaker the response was. The English gives a tentative direction, not a limit on magnitude. “Previsão de restrição” also obscures that the comparison is with the effect predicted under the restriction hypothesis.  
  Proposed fix: Nas duas medidas, as estimativas apontaram na direção oposta à prevista pela hipótese de restrição de espaço: se houve alguma diferença, a resposta foi mais fraca quando a mineração era mais concentrada.
- **F24** (major, segment 235): In standalone alt text, “limite inferior e limite superior de concentração” can look like two endpoints of a confidence interval rather than two scenarios. “Nenhum intervalo resolve a sua pergunta” leaves the reader guessing which questions the chart addresses.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de pontos com intervalos de 95% para blocos mais cheios e para dois cenários de concentração da mineração, baixo e alto. As mudanças são expressas como fração da resposta habitual das taxas por byte, com uma faixa sombreada de -25% a +25%. Nenhum intervalo permite determinar se blocos mais cheios ou a concentração da mineração alteram essa resposta.
- **F25** (major, segment 241): “Limite inferior e limite superior de concentração” again makes the two scenarios look like interval endpoints, and “a sua pergunta” does not identify the unresolved questions in standalone alt text.  
  Proposed fix: Oferta de blocos do Bitcoin e taxas por byte: gráfico de pontos com intervalos de 95% para blocos mais cheios e para dois cenários de concentração da mineração, baixo e alto. As mudanças são expressas como fração da resposta habitual das taxas por byte, com uma faixa sombreada de -25% a +25%. Nenhum intervalo permite determinar se blocos mais cheios ou a concentração da mineração alteram essa resposta.
- **F26** (major, segment 264): “Blocos mais lentos” can mean slower individual blocks. Also, “Da esquerda para a direita, os blocos vieram mais devagar ... do que no período anterior” can imply a decline at every point, rather than explaining that moving right means fewer blocks per day relative to the preceding period.  
  Proposed fix: <b>Blocos menos frequentes, taxas mais altas.</b> Cada ponto representa um par de períodos consecutivos. Quanto mais à direita, menos blocos por dia em relação ao período anterior; quanto mais acima, mais alta a taxa por byte mediana em relação ao período anterior. Os pontos seguem uma tendência ascendente da esquerda para a direita: períodos com menos blocos por dia tiveram taxas mais altas. A linha é a relação ajustada, levando em conta o preço do bitcoin.
- **F27** (critical, segment 269): “Apontou no sentido contrário ao da restrição” can be read as evidence against miners restricting space at all. The extra check pointed in the opposite direction to the predicted effect; it did not resolve whether anyone restricted space.  
  Proposed fix: Nosso teste de concentração ficou em aberto, e uma verificação adicional que levou em conta a passagem do tempo apontou na direção oposta à prevista pela hipótese de restrição de espaço.
- **F28** (critical, segment 272): “Não podemos descartar toda outra influência” repeats the ambiguity between not ruling out all other influences and not ruling out any other influence.  
  Proposed fix: Levamos em conta as variações do preço, mas não podemos descartar todas as outras influências sobre ambos.
- **F29** (major, segment 278): “Lido ao contrário” may be read as reversing the sign or reading the range backward. The passage is expressing the inverse relationship: the fee response per change in capacity.  
  Proposed fix: Em termos da relação inversa, isso equivale a uma resposta das taxas de cerca de 1,4–2,5% por 1% de mudança na capacidade.
- **F30** (major, segment 284): “Percentis de taxa” can describe percentiles of total fees. In the published period table they are fee-rate percentiles, as defined in the methods.  
  Proposed fix: percentis da taxa por byte

## Could not verify

- The exact referents of “both” in segments 97 and 272 are not explicit in the English; the fixes preserve that reference rather than choosing a pair.
- The wording of headings or measure names on linked pages not supplied here, and the placement and legibility of translated labels in the rendered charts.
