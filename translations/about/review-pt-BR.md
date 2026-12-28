# Translation review: /pt/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9befc6001c120c62de3335676b48df0fc228a4819a3d0a0ac2f747e4fd0a8b7c`; 15072 tokens in, 4305 out; about $0.07.

## Verdict

Only after the fixes below. The translation narrows the scope of the founder’s stated experience and risks misleading readers about what the public record shows, who approves publication, and which parts of the research process are already in use.

## Findings

- **F1** (critical, segment 18): “Mais de dez anos de experiência em pesquisa na cadeia do Bitcoin” makes the entire period specifically about Bitcoin. The English gives the duration for on-chain research without naming a particular blockchain.  
  Proposed fix: mais de dez anos de experiência em pesquisa na cadeia (com dados registrados em blockchain)
- **F2** (major, segment 35): “Informações sobre os tempos registrados” can be read as recorded durations. Here, “timing” refers to when the activity recorded on the ledger occurred.  
  Proposed fix: O registro mostra moedas (porções separadas de bitcoin, de qualquer tamanho), valores, taxas e quando as transações foram registradas, mas não mostra as pessoas nem seus motivos.
- **F3** (major, segment 43): “Aprovada por humanos” can suggest that several people approve the work. “Human-approved” does not imply multiple approvers, and the accompanying text assigns approval to one human editor.  
  Proposed fix: <b>Conduzida por IA, com aprovação humana</b>
- **F4** (major, segment 47): “Os planos de teste travados estão funcionando hoje” can make the plans sound blocked while also suggesting they have been shown to work. The English says the plans are locked and currently in use, not that their effectiveness has been demonstrated.  
  Proposed fix: Hoje, o nó completo está em operação, as varreduras de dados são executadas e os planos de teste já fixados estão em uso.

## Could not verify

- Segment 18: “an early-stage investor in Bitcoin and technology companies” can refer to early-stage companies in the Bitcoin and technology sectors, as the translation reads it, or to investing in Bitcoin itself as well as in early-stage technology companies. The supplied text does not settle which reading is intended.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to clarify what the project does not sell, how test plans are locked, how the public record is used to test claims, how sources are credited, and who approves publication.

- **F5** (major, segment 5): In “não uma empresa que vende bitcoin nem um produto de trading,” the last phrase can read as a separate description of what the project is not, rather than as a second thing the company would sell.  
  Proposed fix: If both items are objects of “selling,” use: “É um pequeno projeto de pesquisa independente, não uma empresa que vende bitcoin ou que vende um produto voltado à negociação no mercado.”
- **F6** (major, segment 24): “O plano de testes [...] é escrito e travado” can suggest that the plan is stalled or blocked, rather than that it is closed to changes before the run.  
  Proposed fix: “O plano de testes de cada estudo é registrado por escrito e fechado para alterações antes da execução que confirma o resultado. Depois, o plano é publicado com o estudo.”
- **F7** (major, segment 37): “Testamos [...] contra o seu registro público” can suggest opposition to the record instead of using it as evidence to check what people say.  
  Proposed fix: “Usamos o registro público do Bitcoin para testar o que se diz sobre sua economia”
- **F8** (major, segment 37): “Damos crédito aos dados e aos trabalhos anteriores” can mean that the project trusts them, rather than that it credits the sources it uses.  
  Proposed fix: “e damos os devidos créditos às fontes dos dados e aos trabalhos anteriores que usamos.”
- **F9** (major, segment 44): “Aprovada por humanos” can imply multiple human approvers. “Human-approved” does not specify a number, and the accompanying disclosure identifies the founder as the person who approves every publication.  
  Proposed fix: <b>Condução por IA, aprovação humana</b>
