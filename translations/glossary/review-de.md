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

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.09.

Only after the fixes below. The German titles for the coin-size study omit the study period and can misstate what narrowed. The glossary also needs corrections where it changes what is counted, implies that statistical groups hold or spend bitcoin, or overstates what a test could determine.

- **F6** (major, segment 28): „Ausgaben“ suggests monetary outlays rather than coins moving on the Blockchain. „Den Anteil alter und junger Coins gleich“ can also read as making the two shares equal to each other rather than keeping each share fixed across years.  
  Proposed fix: Eine Methode, um das Ausgeben von Coins über mehrere Jahre hinweg fair zu vergleichen. Dabei bleiben die Anteile alter und junger Coins von Jahr zu Jahr gleich, damit es bei mehr alten Coins nicht so aussieht, als würde weniger ausgegeben.
- **F7** (critical, segment 90): „In diesen Jahren“ omits the 2014–25 period from the German title and leaves it dependent on the English. „Zuletzt aber weniger“ can mean large coins were spent less often than before, rather than that the difference between large and small coins narrowed. The German title also fails to identify the coins as Bitcoin coins.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
- **F8** (major, segment 122): „Wie viele die Gruppe hält“ makes a statistical size group sound like a holder. The denominator is the count of coins in the group.  
  Proposed fix: Wie viele Coins einer Größengruppe in einem Jahr ausgegeben werden, verglichen mit der Gesamtzahl der Coins in dieser Gruppe.
- **F9** (critical, segment 130): „In diesen Jahren“ omits the 2014–25 period from the German title. „Zuletzt aber weniger“ can describe a decline in spending frequency rather than a narrower difference between large and small coins. The German title also omits Bitcoin.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
- **F10** (major, segment 137): „Difficulty-Uhr“ introduces unexplained English jargon into a German glossary definition. The English label uses the ordinary word for the difficulty just described.  
  Proposed fix: Wir nennen das die Schwierigkeitsuhr.
- **F11** (critical, segment 212): „In diesen Jahren“ omits the 2014–25 period from the German title. „Zuletzt aber weniger“ can describe a decline in spending frequency rather than a narrower difference between large and small coins. The German title also omits Bitcoin.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
- **F12** (major, segment 231): „Eine ganze Zahl von Tausendern von sats“ obscures the criterion: the coin's amount must be an exact multiple of one thousand sats.  
  Proposed fix: Der Anteil der Coins, deren Betrag ein ganzzahliges Vielfaches von tausend sats ist. Ein sat ist ein Hundertmillionstel eines Bitcoin.
- **F13** (critical, segment 245): „Mit einem glatten Betrag von 10.000 sats“ says the amount is exactly 10.000 sats. The examples show that the measure counts amounts that are exact multiples of 10.000 sats.  
  Proposed fix: Der Anteil der Coins, deren Betrag ein ganzzahliges Vielfaches von 10.000 sats ist, zum Beispiel genau 50.000 oder 120.000 sats. Ein sat ist ein Hundertmillionstel eines Bitcoin.
- **F14** (major, segment 284): In „Unsere wichtigsten Zahlen zu runden Beträgen verwenden diese“, a reader can take „diese“ to mean the immediately preceding amounts. In context, the English „these“ most naturally refers to transactions of the type just defined.  
  Proposed fix: Für unsere wichtigsten Zahlen zu runden Beträgen verwenden wir solche Transaktionen.
- **F15** (critical, segment 302): „In diesen Jahren“ omits the 2014–25 period from the German title. „Zuletzt aber weniger“ can describe a decline in spending frequency rather than a narrower difference between large and small coins. The German title also omits Bitcoin.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
- **F16** (major, segment 334): „Große Coins wiegen stärker“ does not clearly convey that larger coins get more weight in the calculation, not that they have physical weight or are spent more often.  
  Proposed fix: Große Coins gehen mit mehr Gewicht in die Berechnung ein als kleine.
- **F17** (critical, segment 348): „Nicht feststellbar“ can imply that the result cannot be determined at all, rather than that this test could not tell. „Zu klein, um zu zählen“ can imply that a result was excluded from the count, rather than that it was too small to matter.  
  Proposed fix: Einfache Bezeichnungen für ein Testergebnis: „hat unseren Test bestanden“, „wir konnten es nicht feststellen“ oder „zu klein, um eine Rolle zu spielen“.
- **F18** (major, segment 376): „Das Bitcoin, das sie hält“ and „dass sie das Zehnfache … ausgegeben hat“ make a statistical size group sound like an actor that holds and spends bitcoin. The ratio compares two bitcoin amounts, not actions by a holder or counts of coins.  
  Proposed fix: Der Bitcoin-Betrag, der in einem Jahr aus einer Größengruppe ausgegeben wird, geteilt durch den Bitcoin-Betrag in dieser Gruppe. Ein Wert von 10 bedeutet, dass in diesem Jahr aus der Gruppe das Zehnfache des Bitcoin-Betrags in der Gruppe ausgegeben wurde.
- **F19** (critical, segment 384): „In diesen Jahren“ omits the 2014–25 period from the German title. „Zuletzt aber weniger“ can describe a decline in spending frequency rather than a narrower difference between large and small coins. The German title also omits Bitcoin.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
