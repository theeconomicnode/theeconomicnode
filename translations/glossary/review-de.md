# Translation review: /de/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bd8bbb68fc28fc20b35283f6f30cc75a0ca64bda32d0d2b4bb9f8d08a4d07a97`; 22831 tokens in, 5937 out; about $0.05.

## Verdict

Only after the fixes below. Clarify what is measured when coins are spent and which direction the timestamp shifts, and restore the three altered inline formulas verbatim.

## Findings

- **F1** (major, segment 77): „Wir messen, dass Coins verbraucht werden“ reads as establishing that coins are spent. The English says coin spending itself is what the studies measure, rather than people's purchases or sales.  
  Proposed fix: Coins sind keine Menschen. Wir erfassen das Ausgeben von Coins, nicht ob Menschen etwas kaufen oder verkaufen.
- **F2** (major, segment 89): „100.000.000“ and „10.000“ localize numeric literals inside protected inline code. The formula must retain the source notation.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F3** (critical, segment 154): „nach hinten verschoben“ can be read as shifting a timestamp backward to an earlier time. The English refers to a later recorded time than would otherwise be expected.  
  Proposed fix: Um wie viel der im letzten Block aufgezeichnete Zeitpunkt gegenüber dem Zeitpunkt, der sich sonst ergeben hätte, in die Zukunft verschoben wurde.
- **F4** (major, segment 188): „1.000“ replaces „1,000“ inside protected inline code and can be read as a decimal literal there.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F5** (major, segment 202): „10.000“ replaces „10,000“ inside protected inline code and can be read as a decimal literal there.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>

## Could not verify

- Whether the separately supplied German accessibility labels replace the English aria-label values in the rendered page.
