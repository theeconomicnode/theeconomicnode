# Translation review: /pt/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fdf3c1628e9825a07e998c432e161f4ae3a623f8a74891c687bf8917beb421d1`; 16418 tokens in, 3455 out; about $0.07.

## Verdict

Publicável como tradução identificada somente após as correções abaixo. O título perde a distinção entre reproduzir um trecho e dar a referência de um estudo, e o exemplo de BibTeX altera um identificador de versão.

## Findings

- **F1** (major, segment 1): “Como citar” funde as duas ações que o título em inglês distingue: reproduzir as palavras do estudo e indicar sua referência.  
  Proposed fix: Como reproduzir um trecho de um dos nossos estudos ou fazer referência a ele?
- **F2** (major, segment 2): Na descrição lida isoladamente, “citações prontas” pode indicar trechos prontos para reproduzir, mas “ready-made citations” se refere a referências bibliográficas prontas para copiar.  
  Proposed fix: Trocar “com citações prontas” por “com referências prontas para copiar”.
- **F3** (major, segment 4): “Como citar” não explicita que o guia trata tanto de reproduzir um trecho quanto de indicar a referência.  
  Proposed fix: Como reproduzir um trecho de um dos nossos estudos ou fazer referência a ele?
- **F4** (critical, segment 19): “versão 1,4” aplica a convenção de números decimais a um identificador de versão. A chave “v14” corresponde à versão “1.4”.  
  Proposed fix: (1 e v14 para a versão 1.4)
- **F5** (major, segment 28): “a linha "não mostra" do estudo” parece indicar um rótulo literal, sem esclarecer que o arquivo contém a frase que explicita o que o estudo não demonstra.  
  Proposed fix: além da frase que diz o que o estudo não mostra
- **F6** (major, segment 30): “citar junto a linha "não mostra"” pode ser entendido como apenas dar uma referência. O original orienta a reproduzir junto com o número a frase que explicita o limite do estudo.  
  Proposed fix: Se você reproduzir um número, reproduzir junto a frase que diz o que o estudo não mostra é a forma mais simples de evitar que o leitor tire desse número uma conclusão que o estudo não sustenta.
- **F7** (major, segment 35): “sats” aparece pela primeira vez sem a definição exigida pelo glossário. Sem ela, um leitor iniciante não sabe qual unidade está sendo usada na comparação.  
  Proposed fix: Na primeira ocorrência, usar “10.000 sats (um sat é um cem milionésimo de um bitcoin)”.
- **F8** (major, segment 55): A tradução do título entre colchetes, “Como citar um dos nossos estudos?”, omite a distinção entre reproduzir um trecho e indicar a referência.  
  Proposed fix: [Como reproduzir um trecho de um dos nossos estudos ou fazer referência a ele?]

## Could not verify

- O rótulo exibido para “Cite this study” nas páginas de estudo em português (segmentos 5, 10 e 15).
- A correspondência entre o título em português do estudo usado como exemplo e o título exibido na página desse estudo (segmentos 5, 9 e 40).

## Minimal-diff review, 2026-12-28

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 19 is faithful enough to publish as part of the labelled translation.

None.

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 19 is faithful enough to publish as a labelled translation. No critical or major fixes are needed.

None.
