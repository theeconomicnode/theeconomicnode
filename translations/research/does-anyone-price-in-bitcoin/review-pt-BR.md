# Translation review: /pt/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `be899f0b3b91894a491a65a2d7d0b484c28c68f4ea9d6f7c49d846de9dacc693`; 35579 tokens in, 8153 out; about $0.08.

## Verdict

Only after the fixes below. The first-use definition of a sat needs to make the unit clear, and the revision log needs to identify the wording actually used in Portuguese, describe the removed stablecoin paper accurately, and state what must be disclosed about unavailable work.

## Findings

- **F1** (major, segment 10): “Um sat é um centésimo milionésimo de bitcoin” makes the first-use definition hard to parse. The English defines one sat as one bitcoin divided by one hundred million, as the translation itself states in segment 22.  
  Proposed fix: (um sat corresponde a um bitcoin dividido por cem milhões)
- **F2** (major, segment 329): The revision log leaves “small outputs” and “large outputs” in English and quotes “pequenas quantias enviadas” and “grandes quantias enviadas” as the replacement labels. Those are not the labels readers see in segments 10 and 12: “Valores pequenos enviados” and “Valores grandes enviados”.  
  Proposed fix: Redação em linguagem simples no topo da página: &quot;saídas pequenas&quot; e &quot;saídas grandes&quot; passaram a ser &quot;valores pequenos enviados&quot; e &quot;valores grandes enviados&quot;
- **F3** (major, segment 337): “O artigo sobre stablecoins e dólares redondos” presents stablecoins and round dollars as separate topics. “The round-dollar stablecoin paper” refers to round dollar amounts in stablecoin activity.  
  Proposed fix: o artigo sobre valores redondos em dólares em movimentações de stablecoins (Applied Economics Letters, 2026)
- **F4** (major, segment 337): “Declarar os trabalhos indisponíveis” can mean declaring that works are unavailable. “Disclose unavailable work” requires identifying which works the authors could not access.  
  Proposed fix: informar quais trabalhos não estavam disponíveis para leitura

## Could not verify

- In segment 127, “Dollars first lead in 2025” is ambiguous because the same sentence reports an earlier lead on calm days. The Portuguese reads it as the first lasting lead, consistent with the rule stated elsewhere on the page.
