# Translation review: /de/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `116af3adb3cccb6151231edb1988c82b0f52b019d91d2dbd5e8cd746661bfd9e`; 15429 tokens in, 5442 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to state the comparison factors unambiguously, distinguish the result of excluding coins from a decline observed over time, and preserve the specific limits on what the tests can establish.

## Findings

- **F1** (major, segment 2): In the standalone description, „statistisch reales Ergebnis“ does not clearly convey statistical detectability, and „legen wir“ drops the explicit scope „our studies“.  
  Proposed fix: Warum ein statistisch nachweisbares Ergebnis allein nicht genügt: Wie wir für unsere Studien vor der Dateneinsicht festlegen, welcher Effekt gerade noch bedeutsam wäre und was der Test erkennen kann.
- **F2** (critical, segment 6): „Um das Zweifache“ can be read as a change by twice the starting amount rather than a change by a factor of two. „Die gemessene Änderung lag bei etwa dem Achtfachen“ leaves the same distinction unclear for the measured factor.  
  Proposed fix: <b>Zum Beispiel:</b> Eine Studie legte vorab fest, dass sich ein Abstand um mindestens den Faktor zwei ändern musste, damit das Ergebnis die Schwelle erreichte. Der gemessene Faktor lag bei etwa acht, sodass die Schwelle erreicht war.
- **F3** (major, segment 6): „Dieses knappe Verfehlen wurde als nicht erfüllt berichtet“ makes the near miss, rather than the threshold requirement, the thing that was not met.  
  Proposed fix: Die Senkung blieb knapp unter der Schwelle; die Anforderung wurde daher als „nicht erfüllt“ ausgewiesen.
- **F4** (critical, segment 9): „Das besagt nur, dass …“ adds an exclusive limit on what the test tells the reader. The English gives one specific limit in the next sentence: the test does not say whether the difference is large enough to matter.  
  Proposed fix: Das besagt, dass sich die Daten nur schwer mit der Annahme vereinbaren lassen, es gebe gar keinen Unterschied.
- **F5** (major, segment 11): „Jede Coin auf der Chain“ uses the wrong gender for „Coin“, substitutes „Chain“ for the fixed term „Blockchain“, and leaves both terms unexplained at first use. Without the coin gloss, readers may take the count to mean whole bitcoins.  
  Proposed fix: Wenn eine Studie auf der Blockchain (dem öffentlichen Transaktionsregister von Bitcoin) jeden Coin (ein einzelnes Stück Bitcoin beliebiger Größe) zählt, gibt es keine größere Grundgesamtheit, aus der die Daten gezogen wurden: Der Unterschied zwischen 2015 und 2025 ist schlicht der Unterschied.
- **F6** (major, segment 12): „Klären, was wir nicht verstehen“ can mean resolving what is unknown. The English distinguishes improving understanding from establishing what remains unknown.  
  Proposed fix: Es muss unser Verständnis wesentlich verbessern oder in wesentlichen Punkten klären, was offenbleibt (<a href="/methods/">wie unsere Methoden funktionieren</a>).
- **F7** (major, segment 18): „Coin-Größe und Umschlag“ leaves the subject unnamed in a heading: the glossary requires headings that use „Coin“ to identify Bitcoin.  
  Proposed fix: Ein durchgerechnetes Beispiel: Größe und Umschlag von Bitcoin-Coins
- **F8** (major, segment 19): „In Coins unterschiedlicher Größe gehaltenen Bitcoin“ suggests that someone is holding the bitcoin rather than describing what the coins contain. At first use, „ausgegeben“ also needs the required gloss so readers do not take the measurement to count payments or purchases.  
  Proposed fix: fragt, wie schnell die in Coins unterschiedlicher Größe enthaltenen Bitcoin ausgegeben werden (das heißt: auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung) und ob sich das über drei Zeiträume verändert hat: 2014–19, 2020–22 und 2023–25.
- **F9** (critical, segment 22): „Er sank um höchstens 47,2 %“ can be read as a decline observed over time. The English attributes the difference to excluding the largest coins in the test.  
  Proposed fix: Der Ausschluss der allergrößten Coins verringerte den berechneten Umschlag um höchstens 47,2 %.
- **F10** (critical, segment 23): „Keine Aussage möglich“ is broader than „could not tell“: it suggests nothing can be said, rather than that the test could not determine whether an effect was present.  
  Proposed fix: Nachweisfähigkeit: Wenn „nichts gefunden“ heißt „ob ein Effekt vorlag, ließ sich mit dem Test nicht feststellen“
- **F11** (critical, segment 24): The reporting label „keine Aussage möglich“ makes the limitation categorical. The English rule limits the conclusion to whether the test could tell if an effect was present.  
  Proposed fix: Unsere Regel lautet: Kann der Test einen Effekt von bedeutsamer Größe nicht erkennen, wird ein Nullergebnis als „ob ein Effekt vorlag, ließ sich mit dem Test nicht feststellen“ ausgewiesen, niemals als „kein Effekt“.
- **F12** (critical, segment 26): „Größenverhältnisse von etwa 8 bis über 100“ reads as a ratio of the sizes of the coins themselves. In context, the numbers refer to the measured turnover ratios between coin-size groups.  
  Proposed fix: die in der Exploration beobachteten Effekte (Umschlagsverhältnisse zwischen den Coin-Größengruppen von etwa 8 bis über 100)
- **F13** (major, segment 27): „Durch Schranken ungeklärt“ can mean that the bounds caused the uncertainty, rather than that the bounds were insufficient to resolve the result. The wording also departs from the fixed result label „nicht geklärt“.  
  Proposed fix: Der betreffende Test wurde daher anhand dieser Schranken beurteilt. Das Protokoll sah „anhand der Schranken nicht geklärt“ vorab als mögliches Ergebnis vor. Ein Ergebnis zwischen den Schranken wird als „nicht geklärt“ ausgewiesen, ohne ein eindeutiges Urteil zu erzwingen.

## Could not verify

- Whether the bracketed German titles in segments 17, 19, and 32 match the titles on the linked German pages; those pages were not supplied.
