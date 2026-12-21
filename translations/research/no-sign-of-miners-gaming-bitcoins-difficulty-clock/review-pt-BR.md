# Translation review: /pt/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c2030f99fdc592f5091ed33b0b0bba2bfc9a950c076611d00839f20728230f27`; 37075 tokens in, 10687 out; about $0.09.

## Verdict

Only after the fixes below. The translation preserves the main conclusion, but several passages obscure what was measured, what the reported numbers refer to, or how strongly the evidence supports a claim.

## Findings

- **F1** (major, segment 2): The standalone description says “alterem horários” without identifying the recorded block times, and “o próximo ajuste” omits that the adjustment is to mining difficulty.  
  Proposed fix: De 2009 a 2026, não encontramos evidências de que os mineradores do Bitcoin tenham reduzido o ritmo da mineração ou adiantado os horários registrados nos blocos para facilitar o próximo ajuste de dificuldade. Não é possível descartar efeitos pequenos ou isolados.
- **F2** (critical, segment 5): In “Não encontramos desaceleração, nem empurrão nos horários registrados, grande o bastante para importar”, the singular qualifier can attach only to “empurrão”, leaving an unqualified claim that there was no slowdown. The English qualifies both findings by size.  
  Proposed fix: Não encontramos desaceleração nem adiantamento dos horários registrados que fossem grandes o bastante para serem relevantes.
- **F3** (major, segment 11): In the standalone finding, “desacelerado os blocos” can suggest slower transmission of blocks, and “empurrado os horários registrados” does not clearly convey that the recorded times were moved later.  
  Proposed fix: <b>Em metade dos períodos de duas semanas do Bitcoin, de 2009 a 2026, não encontramos nenhum sinal relevante de que os mineradores, em conjunto, tenham reduzido o ritmo de produção dos blocos ou adiantado os horários registrados para tornar a mineração mais fácil.</b>
- **F4** (critical, segment 15): “2018 a 2021 foi 5,1% mais lento” attaches 5.1% to the span of years rather than to the measured last-day slowdown. “Os mesmos anos [...] deram 0,8%” also leaves the comparison measure unstated.  
  Proposed fix: <b>Um intervalo de anos ficou um pouco acima desse limiar.</b> Considerando apenas os períodos testados de 2018 a 2021, a desaceleração no último dia foi de 5,1%. Não testamos intervalos de anos separadamente. Para os mesmos anos, na outra metade dos períodos, a desaceleração foi de 0,8%.
- **F5** (critical, segment 16): “Mais tardio que nossa estimativa de onde estaria de outro modo” obscures the reference for the 74 seconds: the estimated time for the last block if its recorded time had not been shifted. “Empurrão relevante no relógio” also reads like a physical clock adjustment rather than a result about recorded times.  
  Proposed fix: <b>Não encontramos adiantamento relevante nos horários registrados.</b> Na média dos períodos, o horário registrado no último bloco ficou 74 segundos à frente do horário esperado para esse bloco, segundo nossa estimativa. Isso é cerca de um oitavo dos 600 segundos que importariam.
- **F6** (major, segment 23): “Fecharia um desses ataques” is an opaque calque. The English says the proposed change would prevent one such attack.  
  Proposed fix: Uma mudança proposta na regra impediria um desses ataques
- **F7** (major, segment 47): In the standalone chart title, “datado só um pouco à frente” does not tell readers that the recorded time was later than expected. “Eras” also reads like a reference to historical epochs rather than the chart’s groups of years.  
  Proposed fix: Antes dos ajustes de dificuldade do Bitcoin, o horário registrado no último bloco foi só um pouco posterior ao esperado em todas as faixas de anos
- **F8** (major, segment 48): “O horário [...] foi empurrado para a frente [...] por era” is opaque in a standalone caption: it reads like a postponed schedule and leaves the grouping label unexplained.  
  Proposed fix: Adiantamento médio, em segundos e por faixa de anos, do horário registrado no último bloco de cada período de dificuldade do Bitcoin. A linha tracejada marca 600 segundos, o menor adiantamento que havíamos definido de antemão como relevante
- **F9** (major, segment 49): In the standalone alt text, “do último carimbo de tempo por era” can mean the last timestamp in each era, rather than the last block’s timestamp in each difficulty period, averaged by group of years.  
  Proposed fix: Reajustes de dificuldade do Bitcoin: gráfico de colunas do adiantamento médio do carimbo de tempo do último bloco de cada período de dificuldade, por faixa de anos:
- **F10** (major, segment 60): The repeated alt text has the same ambiguity: “do último carimbo de tempo por era” can refer to the last timestamp of an era rather than to the last timestamp of each difficulty period.  
  Proposed fix: Reajustes de dificuldade do Bitcoin: gráfico de colunas do adiantamento médio do carimbo de tempo do último bloco de cada período de dificuldade, por faixa de anos:
- **F11** (major, segment 71): “Cada coluna é a média de um intervalo de anos” makes the interval of years sound like the quantity being averaged, rather than the group for which the average is calculated.  
  Proposed fix: <b>Como ler:</b> para cada faixa de anos, a coluna mostra o adiantamento médio do horário registrado no último bloco de cada período da metade testada.
- **F12** (major, segment 80): “Empurrado os carimbos de tempo” is a literal calque that does not clearly say the pools might have recorded later times.  
  Proposed fix: Ou suponha que alguns pools tenham adiantado os carimbos de tempo, mas a maioria não.
- **F13** (major, segment 81): “O pequeno deslocamento [...] não precisa ser alguém mexendo em um relógio” equates a measured shift with a person’s action. The English says a person changing a clock need not be the cause.  
  Proposed fix: O pequeno deslocamento do carimbo de tempo também pode ocorrer sem que ninguém mexa em um relógio.
- **F14** (major, segment 83): “Cronometramos os 144 blocos” suggests the researchers directly timed block arrivals. They measured elapsed time from the recorded block times.  
  Proposed fix: Para o teste de desaceleração, medimos quanto tempo levaram os 144 blocos do último dia e comparamos esse tempo com o ritmo dos cinco dias anteriores.
- **F15** (major, segment 84): “Um horário escrito mais tarde que o verdadeiro” can mean the entry was made later, rather than that the time entered was later than the actual time.  
  Proposed fix: Um horário registrado que seja posterior ao horário real torna o primeiro intervalo mais longo e o segundo mais curto.
- **F16** (major, segment 126): “Dois testes, decididos separadamente” can mean that the choice of which tests to run was made separately. The English refers to deciding each test’s outcome separately.  
  Proposed fix: <b>Dois testes,</b> com resultados classificados separadamente; nenhuma correção para múltiplos testes foi declarada ou aplicada.
- **F17** (major, segment 130): “A cadeia” is introduced without the required first-use gloss. A reader unfamiliar with Bitcoin cannot readily tell which record an observation counts from.  
  Proposed fix: uma observação conta o que a cadeia (o registro público de blocos do Bitcoin) mostra
- **F18** (major, segment 136): “144 intervalos de bloco consecutivos pela hora do cabeçalho” can be read as ordering the blocks by header time. The header times are used to measure the intervals between consecutive blocks.  
  Proposed fix: <b>Janela:</b> 144 intervalos consecutivos entre blocos, medidos pelos horários dos cabeçalhos (não pelos horários de chegada observados), cerca de um dia;
- **F19** (critical, segment 142): “Altura divisível por 2.016, menos um” does not clearly say that the subtraction applies to the block height, not to the divisor. That distinction identifies which block to check.  
  Proposed fix: (uma unidade abaixo de uma altura de bloco divisível por 2.016)
- **F20** (major, segment 155): “Cada estimativa é a média dos períodos” makes the periods themselves sound like the quantity averaged. “Intervalos bootstrap percentis de 95%” can also be read as referring to the 95th percentile rather than to 95% intervals constructed by the percentile method.  
  Proposed fix: Cada estimativa é a média dos valores obtidos nos períodos. Cada linha da tabela usa 235 períodos (pares ou ímpares); os intervalos de 95% são calculados pelo método dos percentis do bootstrap, com reamostragem dos períodos (10.000 reamostragens).
- **F21** (critical, segment 202): “Assim como mudanças [...] ou erros” carries over the indicative “eleva” and loses the conditional “as would”. The English states what would raise the measure if those factors were present.  
  Proposed fix: <b>O que mais altera H2:</b> um intervalo maior até o último bloco ou um intervalo menor depois dele eleva a medida sem nenhuma mudança no relógio. O mesmo ocorreria se houvesse mudanças no poder computacional na transição entre períodos, diferenças nas convenções de temporização dos pools ou dos modelos de bloco, ou erros em qualquer um dos dois carimbos de tempo vizinhos.
- **F22** (major, segment 256): “Os blocos não desaceleraram antes dos ajustes nem perto do limiar” can initially be read as an absolute denial of any slowdown. The English says the slowdown did not approach the threshold.  
  Proposed fix: Antes dos ajustes, não houve desaceleração dos blocos que chegasse perto do limiar.
- **F23** (critical, segment 262): “Leva em conta o crescimento do poder computacional” treats growth as something that occurred. “Allows for computing power growing” says the fitted line accommodates possible growth.  
  Proposed fix: (o que permite levar em conta um eventual aumento do poder computacional durante o período)
- **F24** (major, segment 265): The repeated “empurrado os carimbos de tempo” does not clearly convey the hypothetical recording of later times.  
  Proposed fix: Ou suponha que alguns pools tenham adiantado os carimbos de tempo, mas a maioria não.
- **F25** (major, segment 272): “A tenham entortado a seu favor” is a literal calque that obscures the claim about miners manipulating the difficulty rule to their advantage.  
  Proposed fix: Este estudo não encontrou sinal, em média, de que os mineradores tenham manipulado a regra de ajuste a seu favor de forma economicamente significativa.
- **F26** (critical, segment 281): “Não encontramos sinal de que o façam em grau relevante” moves the qualifier from the strength of the observed signal to the degree of the miners’ action. The English says “no meaningful sign”.  
  Proposed fix: Em média, não encontramos nenhum sinal relevante de que os mineradores façam isso.
- **F27** (major, segment 284): At its first use, “as moedas” has no Bitcoin qualifier or gloss. A Brazilian reader can take it to mean currencies rather than separate pieces of bitcoin.  
  Proposed fix: e argumentaram que a estratégia expõe as moedas de bitcoin (porções distintas de bitcoin) a ataques;

## Could not verify

- Whether the bracketed title in segment 106 and the measure names in segments 317–318 match the wording on the linked Portuguese pages; those pages were not supplied.
- Which charts are shared and which are page-only, and how their labels render in the published images; the chart images and publication metadata were not supplied.
