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

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The changes are needed to make the commercial disclaimer, the use and attribution of evidence, and the human approval disclosure clear.

- **F5** (major, segment 5): “Produto de trading” uses English finance jargon that can leave a general Brazilian reader unsure what kind of product the project is disclaiming.  
  Proposed fix: produto para negociar ativos
- **F6** (major, segment 37): “Testamos [...] contra o seu registro público” is a literal calque that can suggest opposition to the record. The English says the public record is the evidence used to test the claims.  
  Proposed fix: Testamos o que se diz sobre a economia do Bitcoin comparando essas afirmações com o registro público do Bitcoin
- **F7** (major, segment 37): “Damos crédito aos dados” can mean that the project trusts the data. The English says the project credits its data sources and the earlier work it uses.  
  Proposed fix: citamos as fontes dos dados e os trabalhos anteriores que usamos
- **F8** (major, segment 44): “Aprovada por humanos” can imply approval by several people. The English label specifies human approval without implying multiple approvers, and the accompanying text identifies the founder as the person who approves every publication.  
  Proposed fix: <b>Condução por IA, com aprovação humana</b>
