# Translation review: /pt/research/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2f4163f7a913b9c40310d3c5e526d23edf7ae01204471c5b41ba56a73133d32f`; 12483 tokens in, 2643 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve how studies are tested, distinguish reviews from revisions, and state that methods notes are exempt from the study requirements rather than saying they do not follow them.

## Findings

- **F1** (major, segment 8): “Testados com um protocolo” presents the protocol as something used to run the tests. “Tested against a protocol” says the findings were evaluated against criteria fixed before the run.  
  Proposed fix: Achados empíricos originais, testados segundo os critérios de um protocolo fixado antes da execução.
- **F2** (major, segment 21): “Um carimbo de tempo do Bitcoin” can be read as a timestamp belonging to the Bitcoin network, rather than a timestamp made using Bitcoin to document when the tests and rules were fixed.  
  Proposed fix: um carimbo de tempo feito por meio da blockchain do Bitcoin antes da execução
- **F3** (major, segment 24): “Revisões” and “Cada revisão” can be read as changes to the study, especially because “revisões” means exactly that in segments 27 and 28. Here the English means evaluations published unedited alongside the authors’ responses.  
  Proposed fix: <b>Avaliações e respostas.</b> Cada avaliação, sem edição, e nossa resposta a cada ponto.
- **F4** (critical, segment 26): “Não seguem esta lista” says methods notes do not follow the list. “Are not held to this list” says they are not required to follow it; they can still meet some of its requirements.  
  Proposed fix: As notas metodológicas não precisam cumprir os requisitos desta lista.
- **F5** (major, segment 29): “Registro público de protocolos” drops the glossary distinction between the protocol ledger and the publication register. “O carimbo de tempo do Bitcoin” again makes it sound like a timestamp of the network rather than one made using Bitcoin.  
  Proposed fix: Nosso registro contábil público de protocolos lista a impressão digital do protocolo de cada estudo publicado, com as datas reais do protocolo e a indicação de se o carimbo de tempo foi feito por meio da blockchain do Bitcoin antes ou depois da execução.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 10, 12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 4 should make clear that the public record is the evidence used to test claims, that the project credits its sources rather than merely trusting them, and that it also lists results from studies that found nothing or less than expected.

- **F6** (major, segment 4): “Testamos o que se diz sobre a economia do Bitcoin contra o seu registro público” is a calque that can read as opposition to the public record rather than testing claims against the evidence it contains.  
  Proposed fix: Usamos o registro público do Bitcoin para testar o que se diz sobre sua economia
- **F7** (major, segment 4): “Damos crédito aos dados” can mean that the project trusts the data. The English says that the project gives attribution for the data and earlier work it uses.  
  Proposed fix: e citamos as fontes dos dados e os trabalhos anteriores que usamos.
- **F8** (major, segment 4): “Os resultados que não encontraram nada, ou menos do que esperávamos” makes the results themselves sound as if they did the looking. The English means that the list also includes results from studies that found nothing or less than expected.  
  Proposed fix: Os mais recentes vêm primeiro, e também listamos os resultados dos estudos em que não encontramos nada ou encontramos menos do que esperávamos.
