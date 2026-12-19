# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e0b14801d67b970934f5005ba7f8578f17d35a01f7861dbbbd62eb04b706797c`; 8929 tokens in, 2194 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs the required Portuguese rendering of the cited study title and clearer wording about what is checked against Bitcoin and where protocol dates are recorded.

## Findings

- **F1** (major, segment 36): The linked title “Does anyone price in bitcoin?” is missing the bracketed Portuguese translation required for citations to the project's own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Alguém define preços em bitcoin?]
- **F2** (major, segment 36): “verificá-los no Bitcoin” can suggest that the materials themselves are available on-chain. “Check them against Bitcoin” describes using blockchain data as the reference for verification.  
  Proposed fix: para que qualquer pessoa possa conferi-los com base nos dados da blockchain do Bitcoin
- **F3** (major, segment 37): “registro público de protocolos” drops the fixed glossary rendering of “ledger” and blurs the distinction between the public protocol ledger, the internal record, and the research register.  
  Proposed fix: registro contábil público de protocolos

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included in the supplied segments, so their text and order could not be checked.
