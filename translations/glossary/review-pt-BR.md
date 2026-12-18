# Translation review: /pt/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `fa1504103cf76749b4ac5f440939bddcb0330a97d3d893615dedcdb7f2b7c8a4`; 22691 tokens in, 5191 out; about $0.05.

## Verdict

Only after the fixes below. Restore the three inline formulas verbatim and clarify the disclosure about older protocols and the choice of percentile in the fee-rate definition.

## Findings

- **F1** (major, segment 89): The translation changes «100,000,000» and «10,000» inside inline code. The formula must be kept verbatim, even though the surrounding prose uses Brazilian number formatting.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F2** (major, segment 188): The translation changes the modulus from «1,000 sats» to «1.000 sats» inside inline code, where the original notation must be preserved.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F3** (major, segment 202): The translation changes the modulus from «10,000 sats» to «10.000 sats» inside inline code, where the original notation must be preserved.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F4** (major, segment 265): «Os declaram o limite depois do fato, e dizem isso» obscures the disclosure: some older protocols state the threshold after the test and explicitly say that they did so.  
  Proposed fix: Alguns protocolos mais antigos declaram esse limite depois do teste e deixam isso explícito.
- **F5** (major, segment 314): «E as da décima parte mais cara» changes the English «or» to «and», making the three groups sound like a joint input rather than alternatives for the selected percentile.  
  Proposed fix: Quanto as transações da décima parte mais barata, as do meio da distribuição ou as da décima parte mais cara pagaram por espaço em um bloco, em um período de duas semanas.

## Could not verify

- Whether the separately supplied Portuguese accessibility labels are applied in the rendered page.
