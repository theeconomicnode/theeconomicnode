# Translation review: /pt/work-with-us/sample-complex/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `360f4c27b1f42f75201adf9b88f7c51b286d3f48d445a34d98d314ad4665f667`; 23748 tokens in, 10652 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish the measured excess from the raw frequency of round amounts, clarify what several numbers refer to, and preserve the scope of the reproduction and robustness checks.

## Findings

- **F1** (major, segment 2): “Evidência: nosso estudo” omits that the authors’ study was published. This disclosure needs to travel with the standalone description.  
  Proposed fix: A evidência vem de um estudo que nós mesmos publicamos.
- **F2** (major, segment 5): “Análise nova da cadeia” uses “cadeia” before identifying it as the Bitcoin blockchain. A reader encountering the term here has no way to place it.  
  Proposed fix: O cliente e o trabalho contratado são fictícios; nenhuma nova análise da cadeia (a blockchain do Bitcoin) foi encomendada nem realizada para este exemplo.
- **F3** (major, segment 5): “Veja os tamanhos e como funciona um trabalho” does not tell readers that the link explains project sizes and how to commission research.  
  Proposed fix: <a href="/work-with-us/">Veja os portes dos projetos e como funciona a contratação</a>.
- **F4** (major, segment 6): “A pergunta que um cliente encomendou” suggests the client commissioned the wording of a question, rather than research to answer it.  
  Proposed fix: A pergunta que o cliente encomendou a pesquisa para responder
- **F5** (major, segment 9): “Cliente ilustrativo” can suggest a real client chosen as an example. This is a fictional client, as the report discloses above.  
  Proposed fix: Preparado pela The Economic Node para um cliente fictício · Data do relatório: 24 de dezembro de 2026
- **F6** (critical, segment 14): “E muito mais do que números redondos em euro, iene, libra ou yuan” reads as a comparison of raw frequencies across currencies. The comparison is of how much more frequent round amounts were than nearby amounts in each currency.  
  Proposed fix: Para valores em bitcoin abaixo de US$ 10.000, de 2020 a novembro de 2026, os valores redondos em dólares foram mais frequentes do que os valores próximos a eles. Essa diferença de frequência foi muito maior para o dólar do que para o euro, o iene, a libra ou o yuan.
- **F7** (critical, segment 17): “Todas as 11 tabelas, gráficos e o arquivo de resultados” makes 11 sound like the number of tables. It is the total number of files, including the charts and results file.  
  Proposed fix: Ao executar novamente o código congelado sobre as contagens diárias publicadas, reproduzimos, byte a byte, os 11 arquivos publicados: as tabelas, os gráficos e o arquivo de resultados.
- **F8** (major, segment 18): “Com uma amostra de descoberta reservada” can suggest an unused sample reserved for later confirmation. This was the discovery sample, which was left out of the measurement.  
  Proposed fix: O estudo publicado mediu isso nas saídas elegíveis de cerca de 99% das transações do período (2.526 dias), sem incluir a amostra de exploração.
- **F9** (major, segment 18): “Células que podem ser lidas” suggests that some table cells are illegible or inaccessible. The qualifier is about which results can be interpreted.  
  Proposed fix: A mesma medida aplicada ao euro, ao iene, à libra e ao yuan encontrou pouco ou nada. Na comparação com taxas de câmbio inventadas, entre os resultados que podiam ser interpretados, apenas o do euro, de 2023 a novembro de 2026, se destacou, e por uma pequena margem.
- **F10** (major, segment 19): “Introduzir uma nova medida” suggests introducing a new metric. The sentence is about what makes the work complex, not about carrying out a new measurement.  
  Proposed fix: A complexidade vem da profundidade e da amplitude do trabalho, não da realização de uma nova medição.
- **F11** (major, segment 20): In standalone alt text, “Excesso do dólar por tamanho do valor” can sound like a surplus of dollars. It does not tell readers what occurs more often than expected or that the chart is about Bitcoin.  
  Proposed fix: Excesso de valores em bitcoin próximos de valores redondos em dólares, por faixa de valor, de 2020 a novembro de 2026, em percentual das saídas elegíveis.
- **F12** (major, segment 27): In the standalone caption, “Excesso do dólar por tamanho do valor” obscures what was measured. Also, “elas aparecem só como estimativas” makes the size bands themselves sound like estimates; it is the excess within each band that is estimated.  
  Proposed fix: Excesso de valores em bitcoin próximos de valores redondos em dólares, por faixa de valor, em percentual das saídas elegíveis (zero indica ausência de padrão). A faixa sombreada mostra o intervalo de 95% para o conjunto dos valores abaixo de US$ 10.000. O relatório não informa intervalos para as faixas individuais; por isso, o gráfico mostra apenas a estimativa do excesso em cada faixa. Quase todo o excesso está em valores abaixo de US$ 3.000.
- **F13** (critical, segment 34): “Saídas ... menos o número ... dividido por todas as saídas” does not clearly identify the first term as a count or say that the entire difference is divided by the total. The denominator could be read as applying only to the expected count.  
  Proposed fix: <strong>Métrica.</strong> A proporção excedente, em pontos percentuais: conta-se, ao preço de fechamento do dia, o número de saídas a até 1% de um valor redondo (1, 2, 2,5 ou 5 vezes uma potência de dez). Subtrai-se a contagem prevista pelas faixas situadas entre 3% e 5% de distância. Divide-se essa diferença pelo número total de saídas elegíveis. A métrica é apresentada para o conjunto dos valores abaixo de US$ 10.000 e por faixa de valor.
- **F14** (major, segment 56): “1.000 sats” is the first use of “sats,” but the unit is left unexplained. Readers unfamiliar with Bitcoin cannot tell what the eligibility threshold measures.  
  Proposed fix: Mantidas: saídas de pelo menos 1.000 sats (um sat é um cem milionésimo de um bitcoin) que não sejam saídas OP_RETURN (de dados).
- **F15** (major, segment 60): “O intervalo de blocos passa alguns dias de 30 de novembro” obscures that the block range extends several days beyond the cutoff and that those later days are excluded.  
  Proposed fix: O intervalo de blocos se estende por alguns dias após 30 de novembro, mas o script de análise exclui esses dias.
- **F16** (critical, segment 62): “Fechamento diário do dólar americano da Bitview” reads as the closing price of the US dollar, not the daily closing price of bitcoin expressed in US dollars.  
  Proposed fix: Preço diário de fechamento do bitcoin em dólares americanos, fornecido pela Bitview, e taxas de referência do BCE para o euro. Nos fins de semana e feriados, usa-se a última taxa disponível.
- **F17** (major, segment 66): “As bandas de fundo são mascaradas para corresponder” does not say what is made to correspond. The reader needs to know that the corresponding portions of the background bands are excluded as well.  
  Proposed fix: Ficam de fora das contagens tanto as saídas com valores a até 5% de um valor redondo em dólares quanto as saídas com valores que são múltiplos de 0,001 BTC. Excluem-se também os trechos correspondentes das faixas de fundo. Na análise do dólar, entram todas as saídas elegíveis.
- **F18** (major, segment 70): The bare “lotes” can refer to lots of bitcoin or groups of observations, rather than transactions that combine multiple outputs.  
  Proposed fix: O estudo não separou exchanges, serviços de pagamento nem transações em lote.
- **F19** (major, segment 89): “Dólar abaixo de US$ 3.000 menos US$ 30.000 em diante” makes H3 look like a subtraction involving the dollar amounts themselves. It subtracts the measured excess in one band from the measured excess in the other.  
  Proposed fix: H3: excesso do dólar abaixo de US$ 3.000 menos o excesso do dólar de US$ 30.000 em diante
- **F20** (critical, segment 93): “A contagem do dólar, próxima menos esperada” does not identify 55.4 million and about 1.7 million as differences between the observed counts near round dollar figures and the expected counts.  
  Proposed fix: Para o dólar, a diferença entre a contagem observada de valores próximos de números redondos e a contagem esperada é de 55,4 milhões na menor faixa e de cerca de 1,7 milhão nas outras três juntas.
- **F21** (major, segment 136): “Sem correção entre elas” does not clearly convey the statistical limitation: the study did not adjust for multiple comparisons across these results.  
  Proposed fix: O estudo apresenta os resultados dessas células como descritivos, sem ajuste para comparações múltiplas.
- **F22** (critical, segment 137): In “3 dos seus 16 placebos são tão grandes quanto ele,” “ele” can refer to the interval, and “tão grandes quanto” can imply exact equality. The count refers to placebo estimates at least as large as the yuan estimate.  
  Proposed fix: O intervalo do yuan está acima de zero, mas 3 dos 16 placebos produziram estimativas iguais ou superiores à do yuan. Por isso, o resultado é classificado como “nenhuma detectada”.
- **F23** (critical, segment 138): “Dias úteis (1.804 dias)” ordinarily excludes public holidays in Brazilian Portuguese. The check used weekdays, meaning Monday through Friday regardless of holidays.  
  Proposed fix: Considerando apenas os dias de segunda a sexta-feira (1.804 dias), H1 é de 2,54 pontos, H2 de 2,31 e H3 de 2,58; os três testes continuam passando.
- **F24** (major, segment 141): “O registro da execução está no pacote de origem” can point to the original study run and its package rather than the rerun log and the source pack.  
  Proposed fix: O registro da nova execução está no pacote de materiais de referência.
- **F25** (critical, segment 145): “Dias úteis” changes the sample by implying that weekday holidays were excluded. “Ainda passam apenas com dias úteis e com blocos” can also imply that the tests pass only when both changes are applied together, rather than continuing to pass in each separate check.  
  Proposed fix: O protocolo excluía os dias de fim de semana, mas a execução usou todos os 2.526 dias; a seção 4 apresenta uma verificação restrita aos dias de segunda a sexta-feira. [...] Os três testes continuam passando tanto na verificação restrita aos dias de segunda a sexta-feira quanto na verificação com blocos de meses consecutivos.
- **F26** (major, segment 147): “Um padrão de carteira” suggests a wallet standard rather than a default setting, and “converte faturas em dólares” can mean converting invoices into dollars. The invoices are already denominated in dollars.  
  Proposed fix: Uma pessoa, a configuração padrão de uma carteira ou um serviço de pagamento que converte valores de faturas denominadas em dólares podem, cada qual, definir a unidade.
- **F27** (major, segment 150): “Em que os valores ... foram definidos” does not identify what the evidence cannot determine: the monetary unit in which those amounts were set.  
  Proposed fix: Em que unidade monetária foram definidos os valores acima de US$ 30.000. A quase ausência de um padrão de valores redondos em dólares nessa faixa não responde a essa pergunta.
- **F28** (major, segment 153): “Distinguir essas causas” treats the proposed contributors as established causes, while “junto com os padrões” can refer to observed patterns rather than wallet defaults. “Qual carteira fez um valor” also obscures the limitation on identifying the wallet that produced an amount.  
  Proposed fix: Para distinguir essas possíveis contribuições, seria preciso comparar os valores gerados por carteiras configuradas para usar moedas diferentes por padrão. Mesmo assim, além das moedas padrão, também seriam diferentes os usuários e os serviços. A blockchain, por si só, não mostra qual carteira gerou determinado valor.
- **F29** (major, segment 154): “Serviços de pagamento que convertem faturas em dólares” can mean that the services convert invoices into dollars, rather than that they convert invoices already denominated in dollars.  
  Proposed fix: Serviços de pagamento que convertem valores de faturas denominadas em dólares
- **F30** (major, segment 156): “Ele informa o estudo publicado e seu pacote” does not convey that the report presents material from the published study and its research package, rather than merely announcing them.  
  Proposed fix: O relatório apresenta o conteúdo do estudo publicado e do pacote de pesquisa que o acompanha.
- **F31** (major, segment 158): “O nível do acaso” can be read as the degree of randomness in the data. The quantity being estimated is the frequency expected by chance near a round amount.  
  Proposed fix: A frequência esperada por acaso é estimada a partir dos valores logo ao lado de cada número redondo.

## Could not verify

- Whether the bracketed Portuguese title in segment 32 matches the title on the study’s translated page; that page was not supplied.
- Whether “outputs” in segment 142 is the literal directory name or a description of the folder; the package directory listing was not supplied.
