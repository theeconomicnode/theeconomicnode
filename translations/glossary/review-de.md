# Translation review: /de/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1d3e198f06d85d6f1f2124b5cb5e9afeda3dad1c83409c8ee777258204fc37cd`; 32753 tokens in, 9288 out; about $0.16.

## Verdict

Only after the fixes below. The German repeatedly describes on-chain movements as monetary expenditures, drops the study period from five translated citations, and changes three formulas that must be reproduced verbatim.

## Findings

- **F1** (major, segment 4): “wie wir jede Messgröße zählen” makes the measures themselves the things being counted. The English promises the exact counting method for each measure.  
  Proposed fix: Einfache Erklärungen der Begriffe aus unseren Bitcoin-Studien, mit der genauen Zählweise für jede Messgröße. Sie können jeden Eintrag verlinken.
- **F2** (major, segment 8): “Ausgaben” means expenditure, but this filter covers coins moved on the blockchain, not necessarily payments.  
  Proposed fix: Replace the button text “Ausgaben” with “Ausgeben”; keep the button markup unchanged.
- **F3** (major, segment 25): “Ausgabenrate” suggests an expenditure rate rather than a rate at which bitcoin coins are spent on-chain.  
  Proposed fix: Altersstandardisierte Rate für das Ausgeben von Bitcoin-Coins
- **F4** (major, segment 26): “Ausgabenrate” repeats the misleading expenditure label in the accessible link text.  
  Proposed fix: Link zum Eintrag „Altersstandardisierte Rate für das Ausgeben von Bitcoin-Coins“
- **F5** (major, segment 27): “Ausgaben” classifies the measure as expenditure rather than on-chain spending.  
  Proposed fix: Replace “Ausgaben” with “Ausgeben”.
- **F6** (critical, segment 28): “Dabei bleiben die Anteile alter und junger Coins von Jahr zu Jahr gleich” can be read as an observed finding, rather than as the proportions held fixed for the comparison. This first use also leaves “Coins” and “Ausgeben” unglossed.  
  Proposed fix: So lässt sich das Ausgeben von Bitcoin-Coins über mehrere Jahre fair vergleichen. Ein Coin ist ein einzelnes Stück Bitcoin beliebiger Größe. „Ausgegeben“ heißt hier, dass Bitcoin auf der Blockchain weiterbewegt wird, nicht unbedingt, dass jemand bezahlt wird. Für den Vergleich setzen wir in allen Jahren dieselben Anteile alter und junger Coins an. So entsteht durch einen höheren Anteil alter Coins nicht der Eindruck, dass weniger Coins ausgegeben wurden.
- **F7** (major, segment 30): “die Ausgaben, die wir sähen” makes the hypothetical measure sound like expenditure. It is a rate at which coins would be spent under the stated conditions.  
  Proposed fix: Bei „Nur Alterung“ berechnen wir, wie hoch die Rate wäre, mit der Coins ausgegeben werden, wenn jede Altersgruppe ihre Rate von 2013–16 beibehielte, sich aber die Anteile der Altersgruppen änderten.
- **F8** (major, segment 57): “Difficulty-Periode” leaves the ordinary English word “difficulty” as unexplained mining jargon in the definition of the measurement period.  
  Proposed fix: Für einen vollständigen Zeitraum von 2.016 Blöcken zwischen zwei Anpassungen der Mining-Schwierigkeit: 2.015 Abstände zwischen Blöcken, geteilt durch die in Tagen gemessene Zeitspanne zwischen den Zeitstempeln des ersten und des letzten Blocks.
- **F9** (critical, segment 90): “Im Untersuchungszeitraum” removes the explicit 2014–25 period from the German title and makes the finding depend on surrounding material.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
- **F10** (major, segment 93): “Coin (Output)” does not identify these as bitcoin coins in the heading, as the glossary requires. On its own, “Coin” can mean an entire unit of a cryptocurrency.  
  Proposed fix: Bitcoin-Coin (Output)
- **F11** (major, segment 94): “Link zu Coin (Output)” repeats the heading without identifying the coin as bitcoin.  
  Proposed fix: Link zum Eintrag „Bitcoin-Coin (Output)“
- **F12** (major, segment 98): “1.000 sats” introduces the unit in a study exclusion without the required first-use gloss, leaving readers unable to place the cutoff without finding a later entry.  
  Proposed fix: Coins unter 1.000 sats bleiben in unseren Studien unberücksichtigt. Ein sat ist ein Hundertmillionstel eines Bitcoin.
- **F13** (major, segment 100): “Wir messen, dass Coins verbraucht werden” reads as measuring the fact that coins are consumed, rather than counting the coins used up by transactions. This obscures the contrast with observing purchases or sales.  
  Proposed fix: Coins sind keine Menschen. Wir erfassen, welche Coins ausgegeben werden, nicht, ob Menschen etwas kaufen oder verkaufen.
- **F14** (major, segment 105): “Größenklasse eines Coins (Dollar)” does not identify the coin as bitcoin and leaves the role of dollars unclear in the heading.  
  Proposed fix: Größenklasse eines Bitcoin-Coins nach US-Dollar-Wert
- **F15** (major, segment 106): “Link zu Größenklasse eines Coins (Dollar)” repeats the heading without identifying the coin or stating what the dollar value is used for.  
  Proposed fix: Link zum Eintrag „Größenklasse eines Bitcoin-Coins nach US-Dollar-Wert“
- **F16** (critical, segment 112): The inline formula changes “100,000,000” and the two “10,000” thresholds to point-separated forms. Inline code must remain unchanged; changing its separators also makes the constants ambiguous outside German prose.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F17** (major, segment 119): “Anzahl-Umschlag” is an opaque compound that does not tell the reader what is counted, obscuring the contrast with turnover measured by bitcoin amount.  
  Proposed fix: Umschlag nach Anzahl der Bitcoin-Coins je Größenband
- **F18** (major, segment 120): “Anzahl-Umschlag” leaves what is counted unclear in the accessible link text as well.  
  Proposed fix: Link zum Eintrag „Umschlag nach Anzahl der Bitcoin-Coins je Größenband“
- **F19** (major, segment 121): “Ausgaben” classifies coin turnover as expenditure.  
  Proposed fix: Replace “Ausgaben” with “Ausgeben”.
- **F20** (critical, segment 122): “Gesamtzahl der Coins in dieser Gruppe” can mean every coin assigned to that size group, including spent coins. The denominator is the group's stock of unspent coins.  
  Proposed fix: Wie viele Coins einer Größengruppe in einem Jahr ausgegeben werden, verglichen mit der Zahl der noch nicht ausgegebenen Coins in dieser Gruppe.
- **F21** (major, segment 124): “die das Band an jedem Tag hielt” makes the size band sound like a holder. The denominator is a count of unspent coins classified in that band, averaged first over days and then over years.  
  Proposed fix: Zahl der pro Jahr ausgegebenen Coins, geteilt durch den Mittelwert der jährlichen Tagesdurchschnitte der Zahl nicht ausgegebener Coins im Größenband.
- **F22** (major, segment 128): “Wellen von Dust und Spam bewegen die Zahl” leaves “Dust” unexplained and obscures what happens to the measure.  
  Proposed fix: Jeder Coin zählt einmal, unabhängig von seinem Wert. Ein gehäuftes Auftreten von Kleinstbeträgen und Spam beeinflusst die Kennzahl.
- **F23** (critical, segment 130): “Im Untersuchungszeitraum” removes the 2014–25 period from the German citation title.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
- **F24** (major, segment 134): “Difficulty-Periode und Difficulty-Uhr” turns the description of difficulty adjustments into two unexplained labels; “Uhr” also sounds like a separate clock.  
  Proposed fix: Zeitraum zwischen Anpassungen der Mining-Schwierigkeit und Takt dieser Anpassungen
- **F25** (major, segment 135): The accessible link text repeats the unexplained labels “Difficulty-Periode” and “Difficulty-Uhr”.  
  Proposed fix: Link zum Eintrag „Zeitraum zwischen Anpassungen der Mining-Schwierigkeit und Takt dieser Anpassungen“
- **F26** (major, segment 137): “Difficulty-Uhr” does not tell the German reader that the label refers to the timing of the difficulty adjustments just described.  
  Proposed fix: Diesen Takt nennen wir den Takt der Schwierigkeitsanpassung.
- **F27** (critical, segment 166): “bereits untersucht” does not distinguish prior exploration from other prior analysis, and “das Ergebnis ist schwächer” can mean a smaller effect rather than weaker evidence.  
  Proposed fix: Wenn die Daten zuvor schon explorativ ausgewertet wurden, weist die Studie darauf hin. Das Ergebnis hat dann weniger Aussagekraft.
- **F28** (major, segment 172): “vor einem Reset” leaves the event unnamed for a German reader and can suggest a return to an initial setting. The heading refers to an adjustment of mining difficulty.  
  Proposed fix: Verlangsamung am letzten Tag vor einer Anpassung der Mining-Schwierigkeit
- **F29** (major, segment 173): The accessible link text repeats the ambiguous “Reset”.  
  Proposed fix: Link zum Eintrag „Verlangsamung am letzten Tag vor einer Anpassung der Mining-Schwierigkeit“
- **F30** (major, segment 186): “vor einem Reset” does not identify the difficulty adjustment against which the last timestamp is measured.  
  Proposed fix: Verschiebung des letzten Zeitstempels vor einer Anpassung der Mining-Schwierigkeit
- **F31** (major, segment 187): The accessible link text repeats the ambiguous “Reset”.  
  Proposed fix: Link zum Eintrag „Verschiebung des letzten Zeitstempels vor einer Anpassung der Mining-Schwierigkeit“
- **F32** (major, segment 203): “Ausgaben” classifies the age of coins when spent on-chain as an expenditure measure.  
  Proposed fix: Replace “Ausgaben” with “Ausgeben”.
- **F33** (critical, segment 212): “Im Untersuchungszeitraum” removes the 2014–25 period from the German citation title.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
- **F34** (major, segment 228): “Rund in Bitcoin (1.000 sats)” does not clearly identify a round-amount criterion; “rund” can suggest an approximate amount rather than an exact multiple.  
  Proposed fix: Runde Bitcoin-Beträge (Vielfache von 1.000 sats)
- **F35** (major, segment 229): The accessible link text repeats the ambiguous “Rund in Bitcoin (1.000 sats)”.  
  Proposed fix: Link zum Eintrag „Runde Bitcoin-Beträge (Vielfache von 1.000 sats)“
- **F36** (critical, segment 235): The inline formula changes the divisor “1,000 sats” to “1.000 sats”. Inline code must retain the original convention.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F37** (major, segment 242): “Rund in Bitcoin (10.000 sats)” does not distinguish amounts near 10.000 sats from the intended exact multiples.  
  Proposed fix: Runde Bitcoin-Beträge (Vielfache von 10.000 sats)
- **F38** (major, segment 243): The accessible link text repeats the ambiguous “Rund in Bitcoin (10.000 sats)”.  
  Proposed fix: Link zum Eintrag „Runde Bitcoin-Beträge (Vielfache von 10.000 sats)“
- **F39** (critical, segment 249): The inline formula changes the divisor “10,000 sats” to “10.000 sats”. Inline code must retain the original convention.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F40** (major, segment 256): “abzüglich Zufall” suggests that chance itself is removed. The measure subtracts an estimate of the share expected by chance.  
  Proposed fix: Runde Beträge in US-Dollar (nach Abzug des geschätzten Zufallsanteils)
- **F41** (major, segment 257): The accessible link text repeats “abzüglich Zufall” without identifying the quantity subtracted.  
  Proposed fix: Link zum Eintrag „Runde Beträge in US-Dollar (nach Abzug des geschätzten Zufallsanteils)“
- **F42** (major, segment 286): “Batches” leaves the separately reported transaction type unexplained in German; the reader needs to know that these are transactions combining multiple outputs.  
  Proposed fix: Sammeltransaktionen haben zehn oder mehr Outputs und werden gesondert ausgewiesen.
- **F43** (major, segment 295): “Ausgaben” classifies a grouping of coins used in on-chain spending analysis as expenditure.  
  Proposed fix: Replace “Ausgaben” with “Ausgeben”.
- **F44** (critical, segment 302): “Im Untersuchungszeitraum” removes the 2014–25 period from the German citation title.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]
- **F45** (major, segment 317): “Ausgabenrate nach Coin-Anzahl” suggests expenditure and does not identify the coins as bitcoin in the heading.  
  Proposed fix: Rate für das Ausgeben vorhandener Bitcoin-Coins (nach Anzahl)
- **F46** (major, segment 318): The accessible link text repeats the expenditure label “Ausgabenrate nach Coin-Anzahl”.  
  Proposed fix: Link zum Eintrag „Rate für das Ausgeben vorhandener Bitcoin-Coins (nach Anzahl)“
- **F47** (major, segment 319): “Ausgaben” labels the count-based on-chain measure as expenditure.  
  Proposed fix: Replace “Ausgaben” with “Ausgeben”.
- **F48** (major, segment 326): “keine wiederholten Ausgaben” sounds like an exclusion of repeated purchases, and “je Anfangs-Coin” obscures which coins form the denominator.  
  Proposed fix: Jeder Coin kann nur einmal ausgegeben werden. Die Rate bezieht sich daher auf die zu Quartalsbeginn vorhandenen Coins und zählt nicht, wie oft Bitcoin weiterbewegt wird. Coins, die im selben Quartal erzeugt und ausgegeben werden, bleiben unberücksichtigt.
- **F49** (major, segment 331): “Ausgabenrate nach Coin-Wert” suggests monetary expenditure weighted by market value. This rate is based on the amount of bitcoin, not a price conversion.  
  Proposed fix: Rate für das Ausgeben vorhandener Bitcoin-Coins (nach Bitcoin-Betrag)
- **F50** (major, segment 332): The accessible link text repeats “Ausgabenrate nach Coin-Wert”, obscuring the distinction between bitcoin amount and market value.  
  Proposed fix: Link zum Eintrag „Rate für das Ausgeben vorhandener Bitcoin-Coins (nach Bitcoin-Betrag)“
- **F51** (major, segment 333): “Ausgaben” labels the bitcoin-amount-based on-chain measure as expenditure.  
  Proposed fix: Replace “Ausgaben” with “Ausgeben”.
- **F52** (major, segment 345): “Ungeklärt” is used as the formal result label instead of the glossary's “nicht geklärt”, making the glossary entry harder to match to that label in a study.  
  Proposed fix: Gestützt, nicht geklärt und ausgeschlossen
- **F53** (major, segment 346): The accessible link text repeats “ungeklärt” instead of naming the fixed result label.  
  Proposed fix: Link zum Eintrag „Gestützt, nicht geklärt und ausgeschlossen“
- **F54** (major, segment 350): “Ungeklärt:” names the formal result category differently from the glossary.  
  Proposed fix: Nicht geklärt:
- **F55** (major, segment 352): “Ungeklärt” repeats the wrong result label, and “nicht beurteilen konnten” can suggest inability to make a judgment rather than inability to determine the result from the data.  
  Proposed fix: „Nicht geklärt“ ist nicht dasselbe wie „kein Effekt“. Es bedeutet, dass wir es anhand der Daten nicht sagen konnten.
- **F56** (major, segment 363): “Difficulty-Periode” leaves the period being measured behind unexplained English jargon.  
  Proposed fix: Für einen Zeitraum zwischen zwei Anpassungen der Mining-Schwierigkeit und ein Perzentil (10., 50. oder 90.):
- **F57** (major, segment 373): “Wert-Umschlag” can be read as turnover in market or dollar value. This measure uses bitcoin amounts and is paired with turnover by coin count.  
  Proposed fix: Umschlag nach Bitcoin-Betrag je Größenband
- **F58** (major, segment 374): The accessible link text repeats “Wert-Umschlag” without identifying the basis of the measure.  
  Proposed fix: Link zum Eintrag „Umschlag nach Bitcoin-Betrag je Größenband“
- **F59** (major, segment 375): “Ausgaben” classifies the turnover of bitcoin amounts as expenditure.  
  Proposed fix: Replace “Ausgaben” with “Ausgeben”.
- **F60** (major, segment 378): “vom Band gehaltenen sats” and “das Band … ausgegeben hat” make the size band sound like a holder that spends bitcoin, rather than a classification used to measure flows against a stock.  
  Proposed fix: Zahl der sats, die innerhalb eines Jahres aus Coins des Größenbands ausgegeben wurden, geteilt durch den durchschnittlichen Tagesbestand des Größenbands in sats. Ein Umschlag von 10 bedeutet, dass die ausgegebene Menge dem Zehnfachen des durchschnittlichen Bestands entsprach. Das heißt nicht, dass jeder Coin zehnmal bewegt wurde.
- **F61** (critical, segment 384): “Im Untersuchungszeitraum” removes the 2014–25 period from the German citation title.  
  Proposed fix: [2014–25 wurden Bitcoin-Coins mit hohem Betrag häufiger ausgegeben als solche mit niedrigem Betrag; zuletzt war der Unterschied geringer]

## Could not verify

- Whether the bracketed German citation titles match the titles used on the linked German study pages; those pages were not provided.
