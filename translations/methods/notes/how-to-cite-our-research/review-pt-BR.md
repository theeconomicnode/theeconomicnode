# Translation review: /pt/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `54b6e4ec5b3cc6316259bad480249c4c0bdc0de3e250b853b1e604b072471831`; 7186 tokens in, 3457 out; about $0.02.

## Verdict

Only after the fixes below. The translation should clarify what can change a finding’s status, what is archived, how the rounding comparison works, and why adversarial review should not be cited as journal peer review.

## Findings

- **F1** (major, segment 24): In “replicar, qualificar ou contrariar o achado”, “qualificar” can mean classifying or rating the finding rather than establishing a qualification to it. The preceding label “com ressalvas” conveys the intended meaning, but the verb does not.  
  Proposed fix: O status é a avaliação atual e muda se um estudo posterior replicar o achado, mostrar que ele precisa de ressalvas ou contradizê-lo.
- **F2** (major, segment 30): “Seu download de dados” can refer to the act of downloading rather than to the downloadable data. The English lists the materials that are saved to the archive.  
  Proposed fix: Independentemente dos DOIs, a página de cada estudo publicado, sua página de materiais de pesquisa, os dados disponibilizados para download e os arquivos de código são salvos no <a href="https://web.archive.org/">Internet Archive</a> após a publicação, e o repositório público é enviado ao <a href="https://www.softwareheritage.org/">Software Heritage</a>.
- **F3** (major, segment 32): “Em degraus de 10.000 sats” and “em degraus de 1.000 sats” can suggest ranges or bins. The comparison is with how often the output amounts are exact multiples of each increment.  
  Proposed fix: O estudo #1 constata que os valores das saídas pequenas são redondos em dólares com mais frequência do que são múltiplos de 10.000 sats, mas não com mais frequência do que são múltiplos de 1.000 sats.
- **F4** (major, segment 33): “Não são revisão por pares de periódico” can carry over “Nossos estudos” as its subject, as though the disclosure were that the studies themselves are not reviews. The point is that the adversarial reviews do not constitute journal peer review.  
  Proposed fix: Essas revisões adversariais não constituem revisão por pares de periódico, e uma citação não deve dar a entender o contrário.

## Could not verify

- The BibTeX example introduced in segment 15 and the Python example and its output introduced in segments 25–26 were not included in the supplied segments.
