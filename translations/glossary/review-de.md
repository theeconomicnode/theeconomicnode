# Translation review: /de/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `578cd7d74a069d33c6b1304399823f84641737b751081a23c37d29febe5d81c7`; 22788 tokens in, 7976 out; about $0.06.

## Verdict

Only after the fixes below. Restore the exact formula text and correct the wording that obscures how the measures are calculated, what they count, and what conclusions they support.

## Findings

- **F1** (major, segment 18): “Es ist keine Wahrscheinlichkeit von 95 %, dass …” can be read as a claim about the actual probability, rather than a warning against interpreting the interval as a 95% probability statement.  
  Proposed fix: Das bedeutet nicht, dass der wahre Wert mit einer Wahrscheinlichkeit von 95 % in diesem Intervall liegt.
- **F2** (critical, segment 77): “Nicht Menschen, die kaufen oder verkaufen” says the measure does not count people who trade. The English also makes clear that spending an output is not a measurement of buying or selling.  
  Proposed fix: Coins sind keine Menschen. Wir erfassen, dass Coins verbraucht werden, nicht ob Menschen etwas kaufen oder verkaufen.
- **F3** (critical, segment 89): The protected formula changes “100,000,000” and both instances of “10,000” to period-grouped literals. In this English formula, “10.000” can be read as 10 rather than as a class boundary of 10,000.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F4** (major, segment 142): “Minus einer Geraden durch die fünf Tage davor” leaves unclear what value is subtracted; the formula evaluates the fitted line on the last day. “Eine Kontrolle gegen den Zufall” can also sound like a safeguard that removes randomness, rather than a check for a chance result.  
  Proposed fix: Vom natürlichen Logarithmus der Zeit, die die letzten 144 Blöcke brauchten, ziehen wir den für den letzten Tag extrapolierten Wert einer an die fünf vorangegangenen Tage angepassten Geraden ab. Danach ziehen wir die auf dieselbe Weise berechnete Abweichung für einen Tag in der Mitte der Periode ab, um zu prüfen, ob das Ergebnis auf Zufall beruhen könnte.
- **F5** (major, segment 154): “Um wie viel später … liegt” describes a later timestamp but drops the source’s explicit displacement (“was pushed”). The English does not say who caused the shift or whether it was intentional.  
  Proposed fix: Um wie viel der aufgezeichnete Zeitpunkt des letzten Blocks gegenüber dem Zeitpunkt, an dem er sonst gelegen hätte, nach hinten verschoben wurde.
- **F6** (critical, segment 188): The protected formula changes “1,000 sats” to “1.000 sats”. In this English formula, the latter can be read as 1 sat rather than the 1,000-sat step.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F7** (critical, segment 202): The protected formula changes “10,000 sats” to “10.000 sats”. In this English formula, the latter can be read as 10 sats rather than the 10,000-sat step.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F8** (critical, segment 214): “1, 2, 2,5 oder 5 × 10ⁿ Dollar” carries over ambiguous English shorthand: it can be read as applying the multiplier only to 5, whereas the series starts at $0.50. Also, “der … stellvertretend für den Zufall steht” explicitly attributes the chance estimate to the full 3–5% band share, whereas the formula uses half of that share.  
  Proposed fix: Ein Coin zählt als rund, wenn sein Wert zum Tagesschlusskurs höchstens 1 % von einem runden Betrag abweicht. Die runden Beträge ergeben sich aus 1, 2, 2,5 und 5, jeweils multipliziert mit 10ⁿ, in US-Dollar. Berücksichtigt werden runde Beträge ab 0,50 US-Dollar. Als Schätzung für den Zufallsanteil ziehen wir die Hälfte des Anteils der Coins ab, deren Wert 3–5 % von einem solchen runden Betrag abweicht. Coins unter 0,50 US-Dollar bleiben in der Gesamtzahl, zählen aber nie als rund.
- **F9** (critical, segment 218): “Tagespreise verfehlen … einige runde Beträge” can mean that market prices fail to reach certain round levels. The limitation is that using daily prices fails to detect some round coin amounts on volatile days.  
  Proposed fix: An Tagen mit starken Kursschwankungen bleiben bei der Verwendung von Tagespreisen manche runden Beträge unerkannt.
- **F10** (major, segment 239): “Wofür sie gedacht war” limits the caveat to intended use. The English says the transaction’s shape does not tell us what it was for, including what purpose it actually served.  
  Proposed fix: Die Form zeigt, wie eine Transaktion aufgebaut ist. Sie zeigt nicht, welchem Zweck die Transaktion diente.

## Could not verify

- Whether the glossary links and copy-citation buttons work on the live page.
