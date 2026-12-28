# Translation review: /pt/contact/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `18113ea1a7fd5f7917028fbce10a3a226fcbc14daf3ad4eb98b61ee917bf5d78`; 12095 tokens in, 1593 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to state explicitly that funders cannot decide whether a study is published and clarify what readers can find on the Work With Us page and what data The Economic Node publishes.

## Findings

- **F1** (critical, segment 14): “Nem a publicação de um estudo” can refer to managing the publication process. The English explicitly says funders do not control the decision to publish or not publish a study.  
  Proposed fix: Financiadores podem propor uma pergunta, mas nunca controlam o método, os achados nem a decisão de publicar ou não um estudo.
- **F2** (major, segment 18): “Relatórios de amostra” can be read as reports about a data sample. The English means examples of the reports clients can expect.  
  Proposed fix: exemplos de relatórios
- **F3** (major, segment 21): “Publicamos apenas agregados” leaves unclear what is published. The English limits publication to aggregate data rather than individual records.  
  Proposed fix: Publicamos apenas dados agregados.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 17, 18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation blurs the distinction between commissioning research and funding it, changes a team briefing into guidance, and leaves the commissioned-research link in English.

- **F4** (major, segment 4): “Uma pergunta do Bitcoin” does not clearly say that Bitcoin is the subject of the question.  
  Proposed fix: quiser contratar nossa pesquisa sobre uma questão relacionada ao Bitcoin
- **F5** (major, segment 4): “Ajudar a pagar a pesquisa” can sound like an invitation to help pay for the commissioned project just mentioned. The English separately invites research funding in general.  
  Proposed fix: quiser ajudar a financiar pesquisas
- **F6** (major, segment 18): “Orientar sua equipe” offers guidance to the team. “Brief your team” means giving the team the key information, not advising it.  
  Proposed fix: repassar as informações essenciais à sua equipe
- **F7** (major, segment 18): The link text “Work With Us” remains in English instead of using the fixed pt-BR label “Contrate nossa pesquisa,” already used in segment 17.  
  Proposed fix: <a href="/work-with-us/">Contrate nossa pesquisa</a>
