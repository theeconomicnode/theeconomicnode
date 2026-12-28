# Translation review: /pt/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `c96284b1b4edc42e7d108b17ec8d8bb8e629ccd242d179c23a5050841e3ab223`; 7564 tokens in, 3321 out; about $0.02.

## Verdict

Yes. The translation is faithful enough to publish as a labelled translation; no critical or major fixes are required.

## Findings

None.

## Could not verify

- Segment 9: The English does not specify whether “output size” means the amount of bitcoin in an output or its size in bytes. The Portuguese preserves that ambiguity.
- Segments 24–25: The two OpenTimestamps commands are mentioned but not included in the supplied segments, so their transcription could not be checked.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 12, 19, 24, 38, 39, 42, 45, 51, 52, 55, 60] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to make clear which data were kept out of exploration, what readers can check against Bitcoin’s public record, and what a timestamp made after the run actually shows.

- **F1** (major, segment 19): “dados reservados fora da exploração” can describe where or when the data were set aside without making clear that they were not used in exploration.  
  Proposed fix: Alguns estudos posteriores usaram dados que haviam sido reservados e não tinham sido usados na exploração.
- **F2** (major, segment 38): “conferi-los com o Bitcoin” leaves it unclear what readers check the documents against. The reference is to Bitcoin’s public record.  
  Proposed fix: para que qualquer pessoa possa conferi-los com base no registro público do Bitcoin
- **F3** (critical, segment 39): “existia até aquela data posterior” reads as “existed until that later date.” The proof shows only that the protocol already existed by that date; it does not establish how long it existed.  
  Proposed fix: Essa prova mostra apenas que, naquela data posterior, o protocolo já existia.
- **F4** (major, segment 39): “registro público de protocolos” uses the generic term for a record or registry, losing the distinction between “ledger” here and “internal record” earlier in the segment. The glossary and segment 11 use “registro contábil” for “ledger.”  
  Proposed fix: ao nosso registro contábil público de protocolos
