# Translation review: /pt/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `8477478e2f461b073b9eadd55fe6c48a4c9b9ec977f5e7ae11f950311deda326`; 6019 tokens in, 3856 out; about $0.03.

## Verdict

Only after the fixes below. The description omits the comparison step, several passages blur the distinction between generated files and study results, and the redistribution limitation needs to be explicit.

## Findings

- **F1** (major, segment 2): The description ends at “dados e do código publicados,” omitting “and compare.” It describes rebuilding the tables and charts but leaves out checking them against the published versions.  
  Proposed fix: Você não precisa confiar nos nossos números: como reconstruir cada tabela e cada gráfico de um estudo sobre Bitcoin a partir dos dados e do código publicados e comparar a sua versão com a publicada.
- **F2** (major, segment 15): “Os resultados publicados” makes <code>outputs/</code> sound like a folder for study results rather than for all published output files, including tables and charts.  
  Proposed fix: os arquivos de saída publicados em <code>outputs/</code>
- **F3** (major, segment 17): “Os doze resultados publicados” and “reconstrói cada resultado” make the count and the rebuild apply to study results. The English refers to twelve published files and to rebuilding every output file.  
  Proposed fix: Este script baixa o código e os dados do estudo #1 e os doze arquivos de saída publicados listados na página de materiais do estudo, imprime a impressão digital dos dados, reconstrói cada arquivo de saída e compara as duas pastas.
- **F4** (major, segment 17): “Um arquivo ausente ou inacessível nunca pode passar por uma correspondência” is unclear about what cannot happen: a failed download cannot be reported as a match.  
  Proposed fix: Ele para no primeiro download que falhar, de modo que um arquivo ausente ou inacessível nunca é dado como correspondente:
- **F5** (major, segment 19): “Um resultado publicado” refers to a file, not a study result. “Doze arquivos idênticos byte a byte significam os resultados dos testes” also obscures that each file is matched against its counterpart in the other folder, and that those matches cover all the listed material.  
  Proposed fix: Um arquivo de saída publicado que a reconstrução não gerou aparece como "Only in published", um arquivo que a reconstrução gerou e que não publicamos aparece como "Only in rebuilt", e qualquer alteração aparece como "Files … differ". A correspondência byte a byte entre os doze pares de arquivos abrange os resultados dos testes, todas as tabelas e todos os gráficos, até o último byte de cada SVG.
- **F6** (critical, segment 24): “Que não nos cabe redistribuir” can mean that redistribution is not the authors’ role. “Not ours to redistribute” gives a limitation on what they have the right to redistribute, not a choice about who should do it.  
  Proposed fix: A verificação dos dias calmos precisa de uma série diária de preços máximos e mínimos que não temos o direito de redistribuir.
- **F7** (major, segment 26): “A pasta completa de resultados” can be read as a folder containing only study results. The automatic check covers the entire output folder, including files such as charts.  
  Proposed fix: Ela compara, nos dois sentidos, todo o conteúdo da pasta de arquivos de saída: qualquer arquivo ausente, extra ou alterado faz a verificação falhar.
- **F8** (major, segment 28): In “a sua versão do Python e, se o estudo listar alguma,” “alguma” can point back to a Python version. The English makes only the check of package versions conditional on the study listing them.  
  Proposed fix: Primeiro confira a sua versão do Python e, caso o estudo indique versões de pacotes em <code>requirements.txt</code>, confira essas versões: uma versão diferente de uma biblioteca pode mudar a forma como um arquivo de gráfico é gravado sem mudar um único número.

## Could not verify

- The script and its example output introduced in segments 17 and 18 were not supplied, so their preservation in the translation could not be checked.
