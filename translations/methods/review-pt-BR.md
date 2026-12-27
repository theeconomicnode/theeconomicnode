# Translation review: /pt/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8542d266e9c0d4e6c01ed265ffd54b61ef422373f16c00a6272193e618134c8e`; 17800 tokens in, 8912 out; about $0.06.

## Verdict

Only after the fixes below. The translation omits the commitment to publish criticisms, misstates what the timestamp can verify, and obscures the distinction between bitcoin moving and ownership changing.

## Findings

- **F1** (major, segment 2): The standalone description omits “criticisms” from “dados, código e correções,” replaces the AI reviewers with generic “a IA,” and uses the literal phrases “carimbamos no tempo” and “tenta quebrá-lo,” which obscure what the reviewers and authors do.  
  Proposed fix: Como testamos achados sobre o Bitcoin: registramos cada teste por escrito e o carimbamos com data e hora. Modelos de IA atuam como revisores e tentam encontrar falhas nos testes, e publicamos dados, código, críticas e correções.
- **F2** (major, segment 6): “Revisores separados” can suggest that the reviewers are separated from one another. “Quebrar cada estudo” obscures that their role is to try to find flaws.  
  Proposed fix: <b>Outros tentam encontrar falhas no estudo.</b> Essa revisão é feita à parte por modelos de IA, não por pessoas. Os modelos tentam encontrar falhas em cada estudo. Publicamos as críticas deles e nossas respostas junto com o estudo.
- **F3** (major, segment 8): “Carimbamos nossos testes no tempo” is a literal rendering that does not clearly tell readers that the tests are timestamped.  
  Proposed fix: <a href="/methods/notes/why-we-timestamp-protocols/">Por que carimbamos nossos testes com data e hora antes de ver os resultados</a>
- **F4** (major, segment 13): “Conferir o resultado com outras escolhas razoáveis” can read as comparing the result with the choices themselves, rather than checking whether the result holds when other reasonable choices are used.  
  Proposed fix: <b>Executar o teste como foi escrito</b> e depois verificar se o resultado se mantém com outras escolhas razoáveis.
- **F5** (major, segment 14): “Submetê-lo a desafio” and “Revisores de IA tentam quebrá-lo” obscure what is scrutinized and by whom. “Revisores de IA” can mean people who review AI rather than AI models acting as reviewers.  
  Proposed fix: <b>Submeter o estudo a contestação e reconstrução.</b> Modelos de IA revisam o estudo e tentam encontrar falhas. Publicamos as críticas e nossas respostas, e cada gráfico é reconstruído a partir dos dados divulgados.
- **F6** (major, segment 19): “Como esperamos” can mean “as we expect,” turning the contrast with what the researchers want to see into a contrast with what they predict.  
  Proposed fix: Perguntamos como a economia do Bitcoin se comporta, não se ela se comporta como gostaríamos.
- **F7** (major, segment 20): “Somada a toda a atividade do estudo” says the per-transaction difference is added to the activity itself. The example is about accumulating that difference across all the activity studied.  
  Proposed fix: Por exemplo, uma diferença minúscula por transação poderia continuar desprezível mesmo se acumulada em todas as transações do estudo.
- **F8** (critical, segment 26): “Existia naquela data” says the plan existed on that date. “Existed by that date” sets an upper bound: the plan could have existed earlier.  
  Proposed fix: Qualquer pessoa pode então verificar que, até aquela data, o plano já existia, antes dos resultados.
- **F9** (major, segment 28): “Rodamos de novo cada achado” makes a finding something that can be executed. The procedure reruns the analysis under alternative choices to check the finding.  
  Proposed fix: Para cada achado, repetimos a análise com as outras escolhas razoáveis que poderíamos ter feito: outra janela de tempo, outra amostra, outra medição, outra forma de somar os dados ou outra forma de tratar os dados ausentes.
- **F10** (major, segment 30): “Desafio por revisores separados” can suggest that the reviewers are kept apart from one another. The heading refers to scrutiny by reviewers separate from the study authors.  
  Proposed fix: <b>Contestação por revisores externos.</b>
- **F11** (major, segment 31): In “Toda crítica é respondida: corrigida...,” the thing corrected is the criticism. The English says the issue it raises is fixed, or the criticism is rejected with reasons or recorded as a limitation.  
  Proposed fix: Para cada crítica, corrigimos o problema apontado, explicamos por que rejeitamos a crítica ou registramos o ponto como uma limitação.
- **F12** (critical, segment 40): “Pessoas trocando de mãos” says that people change hands. The point is that movement of bitcoin does not establish a change of owner. The first uses of “moeda” and “gastas” also lack the required glosses, leaving room to mistake a coin for a whole bitcoin or a spend for a payment.  
  Proposed fix: <b>O movimento de uma moeda de bitcoin não significa necessariamente uma troca de dono.</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [No Bitcoin, moedas de maior valor se movem mais rápido, mas a diferença diminuiu] conta com que frequência as moedas — porções separadas de bitcoin, de qualquer tamanho — são gastas (ou seja, movidas, não necessariamente para pagar alguém). Uma moeda também pode ser movida entre carteiras do mesmo dono. Por isso, o estudo relata a movimentação de moedas, não mudanças de dono.
- **F13** (critical, segment 41): “Os blocos de bitcoin ficam mais lentos” makes the blocks themselves slower, which can suggest slower processing or propagation. The historical comparison concerns how long blocks took to arrive.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">When bitcoin blocks come slower, fees rise</a> [Quando os blocos de bitcoin demoram mais a chegar, as taxas sobem] relata que, de 2016 a 2024, as taxas foram maiores quando os blocos demoraram mais a chegar.
- **F14** (major, segment 43): “Registro público” does not identify the ledger as a “registro contábil,” the fixed term. The trailing “em um momento no tempo” also leaves unclear whether the point in time applies to recording the amount or to its locking condition.  
  Proposed fix: O registro contábil público do Bitcoin contém <b>saídas</b>: valores registrados na rede do Bitcoin em um momento específico, cada um bloqueado por uma condição (um script).
- **F15** (major, segment 45): “Registro público do Bitcoin” drops “contábil” from the fixed term for the ledger, the specific source that defines this evidence label.  
  Proposed fix: <b>Dados do nó:</b> observados diretamente no registro contábil público do Bitcoin ou em seu protocolo, como o momento em que um bloco chegou.
- **F16** (major, segment 46): “Sinal de preço em dólares” can mean a sign that a dollar price exists or can be observed. The proxy is used to infer whether prices were set in dollars.  
  Proposed fix: <b>Indicador indireto (proxy):</b> uma medida indireta usada para inferir um comportamento econômico, como tratar valores redondos em dólares como indício de que os preços foram definidos em dólares.
- **F17** (major, segment 47): “De fora do registro” does not specify which record the evidence comes from outside of. The evidence label distinguishes external sources from Bitcoin’s ledger, for which the fixed term is “registro contábil.”  
  Proposed fix: <b>Conjunto de dados externo:</b> evidência de fora do registro contábil do Bitcoin, como uma série de preços.
- **F18** (critical, segment 49): In Brazil, “empresas privadas” can mean non-state-owned companies, including publicly traded ones, which conflicts with the preceding permission to name “empresas de capital aberto.” “A própria pessoa” can also be read as limiting the address rule to individuals rather than covering companies as well.  
  Proposed fix: Empresas de capital aberto podem ser citadas a partir de suas próprias divulgações públicas. Nunca identificamos pessoas físicas nem empresas de capital fechado e nunca associamos uma pessoa ou empresa a um endereço que ela própria não tenha publicado.
- **F19** (major, segment 51): “Ele diz o que contribui” can mean that the study identifies what contributes, rather than stating its own contribution. “Um desafio a um resultado anterior” does not clearly convey that the contribution may be to contest that result.  
  Proposed fix: Na seção de métodos, em "O que isso acrescenta ao trabalho anterior", o estudo explica qual é sua contribuição: evidência atualizada, uma medição diferente, uma nova comparação, uma interpretação econômica ou uma contestação de um resultado anterior.
- **F20** (critical, segment 59): “Quando uma nova literatura afeta a interpretação” makes an actual effect on the interpretation the trigger for a new version. The English also requires a new version when new research is relevant to the interpretation, whether or not the interpretation changes.  
  Proposed fix: Um estudo ganha uma <b>nova versão</b> sempre que muda um achado, um número publicado, um gráfico ou a interpretação, ou quando surgem novos trabalhos relevantes para a interpretação.

## Could not verify

- Whether the links in segment 8 use official page titles or descriptive link text; the destination pages were not supplied.
- Whether the result labels in segment 35 and the quoted headings or page labels in segments 51 and 59 match the wording used on the relevant Portuguese pages.
