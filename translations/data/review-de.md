# Translation review: /de/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c300929598d67d6531cb86a07dc5167179dd7963f3523f9cabe5b596811e9070`; 26068 tokens in, 11706 out; about $0.08.

## Verdict

Only after the fixes below. The translation obscures several comparisons and measurement definitions, including what small coins’ fee share is compared with and what narrowed in 2014–25. The linked study titles also need to retain their English wording alongside the German translation.

## Findings

- **F1** (major, segment 1): “Daten für Lehre und Forschung” adds a purpose to the standalone title and makes the page sound more narrowly scoped than “Data.” The longer heading already appears in segment 3.  
  Proposed fix: Daten
- **F2** (major, segment 2): “jeder mit seiner Frage, jeder Spalte erklärt” is malformed and obscures that every dataset comes with a question and an explanation of every column. “Freie” does not clearly convey that the datasets are free of charge.  
  Proposed fix: Kostenlose CC0-Datensätze zur Ökonomie von Bitcoin für Lehrveranstaltungen in Wirtschaftswissenschaften und Statistik. Zu jedem Datensatz gibt es eine Fragestellung, Erläuterungen zu allen Spalten und Code in Python und R.
- **F3** (major, segment 4): “mit jeder Spalte erklärt” is not idiomatic German and obscures the promise that every column is explained.  
  Proposed fix: Die Zahlen jeder Studie stehen hier kostenlos zum Herunterladen bereit. Jeder Datensatz beantwortet eine einfache Frage zu Bitcoin. Alle Spalten werden erklärt.
- **F4** (major, segment 5): In “die Studienseite erklärt, wie jede entstand und was sie nicht zeigt,” “sie” can refer to the study page rather than the file. The source says that the study page explains what each file does not show.  
  Proposed fix: Die Dateien enthalten zusammengefasste Daten aus der öffentlichen Bitcoin-Blockchain; auf der jeweiligen Studienseite steht, wie die einzelnen Dateien erstellt wurden und was sich aus ihnen nicht ablesen lässt.
- **F5** (major, segment 6): “ohne Schlüssel” leaves the type of key unspecified and can be read as referring to encryption rather than API access.  
  Proposed fix: kein API-Schlüssel erforderlich
- **F6** (critical, segment 8): “tragen kleine Coins weit mehr Gebühren als Wert” reads as a comparison between absolute fees and coin value, not between their respective shares. The linked study title also omits the English title, and the first use of “Coin” needs its glossary definition.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [Auf kleine Bitcoin-Coins entfällt ein weit größerer Anteil der Gebühren als des Bitcoin-Werts]</a>. Ein Coin ist ein separates Stück Bitcoin beliebiger Größe.
- **F7** (major, segment 9): “mehr als ihren Anteil an den Gebühren” sounds like more than the share already attributed to those coins. It leaves the reader without the comparison to their share of Bitcoin value.  
  Proposed fix: <strong>Die Frage.</strong> Entfällt bei Bitcoin auf Coins im Wert von weniger als 0,01 Bitcoin ein größerer Anteil der Gebühren als des Bitcoin-Werts?
- **F8** (major, segment 10): The first use of “ausgegebene” lacks the glossary explanation that an output was moved, not necessarily used for a payment. “die ihre Transaktion ausgibt” also makes the link between each fee and the transaction in which it arose needlessly hard to follow.  
  Proposed fix: <strong>Was gemessen wird.</strong> Coins (ausgegebene Transaktions-Outputs, also auf der Blockchain weiterbewegte Outputs, nicht unbedingt Zahlungen) nach Wertklasse. Die Gebühr jeder Transaktion wird im Verhältnis der jeweiligen Werte auf die Coins verteilt, die in dieser Transaktion ausgegeben werden; ein Verhältnis pro Kalenderjahr.
- **F9** (major, segment 30): “wenn das neue Bitcoin … weiter abnimmt” does not clearly identify what is shrinking: the amount of newly issued bitcoin going to miners, not the value of that bitcoin.  
  Proposed fix: Steigt oder sinkt der Anteil der Gebühren, der kleinen Coins zugeordnet wird, wenn Miner weiterhin immer weniger neu ausgegebene Bitcoin erhalten?
- **F10** (major, segment 32): The link gives only “Haben größere Bitcoin-Coins Sperren mit mehr Schlüsseln?” and omits the English study title required for links citing the project’s own pages.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [Haben Bitcoin-Coins mit höherem Wert Sperren mit mehr Schlüsseln?]</a>
- **F11** (major, segment 63): “Wallet-Fehler” can mean a mistake by a wallet user rather than a flaw in the wallet. The repeated article in “einem viel beachteten Bitcoin-Diebstahl oder einem Wallet-Fehler” also confines the publicity qualifier to the theft.  
  Proposed fix: Werden nach einem öffentlich viel beachteten Vorfall – einem Bitcoin-Diebstahl oder einer Schwachstelle in einem Wallet – mehr Coins einer bestimmten Größe in Multisig-Sperren verschoben, und hält die Veränderung an?
- **F12** (major, segment 64): “Größenmuster bei Bitcoin-Multisig-Sperren” can be read as a pattern in the size of the locks themselves. The question concerns how the use of multisig locks varies with the value of the coins.  
  Proposed fix: Wie viel vom beobachteten Zusammenhang zwischen dem Wert von Bitcoin-Coins und der Verwendung von Multisig-Sperren geht auf Börsen und andere Dienste zurück, die Coins für viele Menschen verwahren?
- **F13** (major, segment 66): “könnten gemeinsam bremsen” drops what the miners could slow down, making the headline less clear on its own. The link also omits the English study title.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [Die Miner könnten das Bitcoin-Netzwerk gemeinsam verlangsamen. Haben sie das getan?]</a>
- **F14** (major, segment 67): “Tragen Blöcke … spätere Zeiten, als sie sollten?” obscures that the comparison is between recorded timestamps and expected timestamps. “Gegen Ende von zwei Wochen” does not clearly refer to the recurring periods.  
  Proposed fix: <strong>Die Frage.</strong> Haben Blöcke gegen Ende der zweiwöchigen Perioden spätere Zeitstempel als erwartet?
- **F15** (major, segment 68): “Zeiten in den Block-Headern” does not clearly name the recorded timestamps being measured and can be confused with block durations or intervals.  
  Proposed fix: <strong>Was gemessen wird.</strong> Schwierigkeitsperioden (2.016 Blöcke); Zeitstempel in den Block-Headern
- **F16** (critical, segment 87): “das zweiwöchige Zurücksetzen” can mean a reset that takes two weeks, rather than a difficulty adjustment that occurs every two weeks. “ihre Blöcke oder Zeitstempel … anders legen” also blurs when blocks are produced and what timestamps pools assign.  
  Proposed fix: Gibt es bei einzelnen Mining-Pools rund um die alle zwei Wochen stattfindende Anpassung der Mining-Schwierigkeit Unterschiede darin, wann sie Blöcke erzeugen oder welche Zeitstempel sie setzen, die im Durchschnitt des gesamten Netzwerks nicht sichtbar sind?
- **F17** (critical, segment 88): “Verschiebung nach vorn” can mean moving something to an earlier time in German. The source refers to the last timestamp being shifted later.  
  Proposed fix: Wodurch liegt der letzte Zeitstempel einer Periode geringfügig später: durch die Mining-Software, die Uhren der Pools oder etwas anderes?
- **F18** (major, segment 90): The link gives only “Bitcoin lief manchmal langsam. Stiegen dann die Gebühren?” and omits the English study title.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did? [Bitcoin lief manchmal langsam. Stiegen dann die Gebühren?]</a>
- **F19** (critical, segment 92): “Periodenmedian der Gebührenrate im 10., 50. und 90. Perzentil” does not clearly distinguish the separate median for each per-block percentile. “Änderungen aufeinanderfolgender Perioden” obscures that the changes are measured from one period to the next. The first use of “sats” also lacks the required definition.  
  Proposed fix: <strong>Was gemessen wird.</strong> Vollständige Schwierigkeitsperioden mit 2.016 Blöcken; Blöcke pro Tag; für das 10., 50. und 90. Perzentil der Gebührenrate je Block jeweils der Median über die Periode (alle Transaktionen; sats je virtuellem Byte, wobei ein sat ein Hundertmillionstel Bitcoin ist); logarithmische Änderungen von einer Periode zur nächsten
- **F20** (major, segment 105): “primäre Definition der Füllung” is unclear about what the weight threshold defines: whether a block counts as full.  
  Proposed fix: Anteil der Blöcke der Periode mit einem Gewicht ≥ 3.998.000 WU (Hauptdefinition dafür, wann ein Block als voll gilt)
- **F21** (critical, segment 109): “jeder … Block ein eigener Miner” blurs a block with the miner assumed for it. “alle zusammen ein Miner” can be read as assigning all blocks in the period to one miner, rather than only the untagged or unmatched blocks.  
  Proposed fix: Herfindahl-Index für die Blöcke der Periode nach Zuordnung zu Mining-Pools: Untergrenze (für jeden Block ohne Kennzeichnung oder ohne Zuordnung wird ein eigener Miner angesetzt) und Obergrenze (für alle diese Blöcke zusammen wird ein einziger Miner angesetzt)
- **F22** (critical, segment 111): “jeder … Block ein eigener Miner” obscures the assignment assumption. “alle zusammen” does not clearly restrict the upper-bound assumption to untagged or unmatched blocks.  
  Proposed fix: Herfindahl-Index für die Blöcke der Periode nach Zuordnung zu Mining-Pools: Untergrenze (für jeden Block ohne Kennzeichnung oder ohne Zuordnung wird ein eigener Miner angesetzt) und Obergrenze (für alle diese Blöcke zusammen wird ein einziger Miner angesetzt)
- **F23** (major, segment 115): “Median … der Gebührenrate im 10., 50. und 90. Perzentil” can be read as one median combining all three percentile values rather than a separate median across blocks for each percentile.  
  Proposed fix: Für das 10., 50. und 90. Perzentil der Gebührenrate je Block jeweils der Median über die Blöcke der Periode mit mindestens zwei Transaktionen, in sats je virtuellem Byte
- **F24** (major, segment 117): “Median … der Gebührenrate im 10., 50. und 90. Perzentil” can be read as pooling the three percentiles before taking the median.  
  Proposed fix: Für das 10., 50. und 90. Perzentil der Gebührenrate je Block jeweils der Median über die Blöcke der Periode mit mindestens zwei Transaktionen, in sats je virtuellem Byte
- **F25** (major, segment 119): “Median … der Gebührenrate im 10., 50. und 90. Perzentil” does not clearly say that each percentile has a separate median across the eligible blocks.  
  Proposed fix: Für das 10., 50. und 90. Perzentil der Gebührenrate je Block jeweils der Median über die Blöcke der Periode mit mindestens zwei Transaktionen, in sats je virtuellem Byte
- **F26** (critical, segment 121): “bei langsameren Blöcken” can mean that individual blocks take longer to process. The question is about blocks arriving less frequently.  
  Proposed fix: Wenn man das anhand der Perioden von 2027 prüft, die noch niemand gesehen hat: Steigen die Gebühren auch dann, wenn Blöcke in größeren Abständen eintreffen?
- **F27** (major, segment 122): “der niedrigsten beobachteten Rate” and “die Transaktionen darüber” do not clearly identify the fee rate as the measure on which those transactions are above the floor.  
  Proposed fix: Wenn die Gebühren an der Untergrenze liegen (bei der niedrigsten beobachteten Gebührenrate), wie viel Platz in den Blöcken bleibt ungenutzt, und was bieten die Transaktionen mit einer höheren Gebührenrate?
- **F28** (critical, segment 124): “zuletzt weniger” can state that large coins were spent less often in absolute terms. The source says the difference in spending frequency between large and small coins narrowed. The link also omits the English study title.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben als kleine; zuletzt war der Abstand geringer]</a>
- **F29** (major, segment 127): “1. Januar 2026 bis 8. Dezember 2026 zurückgehalten” says awkwardly that the dates were withheld, not that the data for those dates were set aside.  
  Proposed fix: <strong>Zeitraum.</strong> Bewegungen vom 1. Januar 2014 bis 31. Dezember 2025 in drei Zeiträumen (2014–19, 2020–22, 2023–25); die Daten vom 1. Januar 2026 bis 8. Dezember 2026 wurden zurückgehalten.
- **F30** (major, segment 147): “setzte sich … fest” suggests that the bitcoin became stuck or immobile. The source asks about a larger amount of bitcoin ending up in a particular coin-value range.  
  Proposed fix: Warum entfiel nach 2020 eine so viel größere Menge an Bitcoin auf Coins im Wert von 0,001 bis 1 BTC?
- **F31** (major, segment 148): “Wurden die kleinsten Coins … schneller” and “ihnen das Bewegen erlaubte” make the coins themselves sound like actors. The question is about how quickly they were moved and which of two possible explanations accounts for that.  
  Proposed fix: Wurden die kleinsten Coins nach 2022 schneller bewegt, weil die Gebührenbedingungen ihre Bewegung zuließen oder weil sie auf eine bestimmte Weise erzeugt wurden?
- **F32** (major, segment 150): The link omits the English study title. “Bitcoin mehr oder weniger ausgegeben” also leaves it less clear that the question is about how much bitcoin was spent.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be? [Wird mehr oder weniger Bitcoin ausgegeben als früher?]</a>
- **F33** (critical, segment 151): “jedes Jahr weniger” can assert a decline in every successive year, rather than a lower annual amount. “wenn” can make the greater spending frequency of small coins sound like a condition rather than the contrast the question asks about.  
  Proposed fix: <strong>Die Frage.</strong> Warum wird pro Jahr weniger Bitcoin ausgegeben, obwohl kleine Coins häufiger ausgegeben werden?
- **F34** (major, segment 152): “Ausgabegeschwindigkeit” can be read as the speed at which spending happens or is processed. The measure is annual turnover, weighted separately by value and by count.  
  Proposed fix: <strong>Was gemessen wird.</strong> Transaktions-Outputs ab 1.000 sats, die zu Beginn jedes Kalenderquartals vorhanden sind; jährliche Umschlagrate beim Ausgeben, nach Wert (sats) bzw. nach Anzahl gewichtet; Altersklassen seit der Erzeugung; Wertklassen unter 0,01 BTC, von 0,01 bis unter 1 BTC und ab 1 BTC
- **F35** (major, segment 163): “Erzeugungs-Teilband” does not identify the sub-bin as a time interval and can be mistaken for a value band. The start of that interval is the reference point for the age calculation.  
  Proposed fix: Altersklasse zu Quartalsbeginn, in Jahren zu je 365,25 Tagen, gerechnet ab dem Beginn des Teilzeitraums, in dem der Output erzeugt wurde: 0–0,25, 0,25–0,5, 0,5–1, 1–2, 2–3, 3–4, 4–5, 5–8, 8 oder mehr (dargestellt als 8–99)
- **F36** (major, segment 165): “Erzeugungs-Teilband” does not tell the reader that the start of a time interval is used to calculate age.  
  Proposed fix: Altersklasse zu Quartalsbeginn, in Jahren zu je 365,25 Tagen, gerechnet ab dem Beginn des Teilzeitraums, in dem der Output erzeugt wurde: 0–0,25, 0,25–0,5, 0,5–1, 1–2, 2–3, 3–4, 4–5, 5–8, 8 oder mehr (dargestellt als 8–99)
- **F37** (major, segment 167): “sats-Dekaden” can suggest periods of ten years, especially in this table of age and size classes. Here the digits identify value classes based on powers of ten.  
  Proposed fix: unter 1.000 sats (0-2: Wertklassen nach Zehnerpotenzen in sats, von 0 bis 2)
- **F38** (major, segment 177): “das 2009 erfolgte Ausgeben abgezogen” obscures that the correction deducts the spends recorded in 2009. “vom Lader korrigiert” does not clearly identify a data-loading correction, and “vorherige Outputs” could mean simply the preceding entries rather than the previous outputs referenced by transactions.  
  Proposed fix: <b>Wie sich diese Datei unterscheidet:</b> Dasselbe Aggregat aus denselben Dateien für die einzelnen Datenklassen, jedoch nach Abzug der 2009 erfolgten Vorgänge, bei denen Outputs ausgegeben wurden. Dieselben Spalten; 3.499 Zeilen (eine Zeile für Q1 2010 gab es nur wegen des Fehlers). Die Bestände in dieser Datei übersteigen die planmäßige Emission nicht mehr. „Loader-corrected“ (beim Einlesen der Daten korrigiert) bedeutet nur das: Der Abgleich der Quartalsgrenzen, der jeweils referenzierten früheren Outputs und der vollständigen Bestandsaufnahme auf Knotenebene (siehe Validation) steht noch aus.
- **F39** (major, segment 186): “Erzeugungs-Teilband” does not identify the time interval whose start is used as the reference for age.  
  Proposed fix: Altersklasse zu Quartalsbeginn, in Jahren zu je 365,25 Tagen, gerechnet ab dem Beginn des Teilzeitraums, in dem der Output erzeugt wurde: 0–0,25, 0,25–0,5, 0,5–1, 1–2, 2–3, 3–4, 4–5, 5–8, 8 oder mehr (dargestellt als 8–99)
- **F40** (major, segment 188): “Erzeugungs-Teilband” can be mistaken for a value band instead of the time interval used to calculate age.  
  Proposed fix: Altersklasse zu Quartalsbeginn, in Jahren zu je 365,25 Tagen, gerechnet ab dem Beginn des Teilzeitraums, in dem der Output erzeugt wurde: 0–0,25, 0,25–0,5, 0,5–1, 1–2, 2–3, 3–4, 4–5, 5–8, 8 oder mehr (dargestellt als 8–99)
- **F41** (major, segment 190): “sats-Dekaden” does not make clear that 0 to 2 are value-class labels based on powers of ten, not age bands.  
  Proposed fix: unter 1.000 sats (0-2: Wertklassen nach Zehnerpotenzen in sats, von 0 bis 2)
- **F42** (critical, segment 200): “ändern Gebührenbedingungen, wann sie sich bewegen?” selects the causal reading that fee conditions change the timing of coin movements. The English could instead ask whether fee conditions change when the coins move. The two readings produce different research questions.  
  Proposed fix: Confirm the intended reading. If the question is about conditions changing at the time of movement: „Bei welchen Arten von Transaktionen werden kleine Coins häufiger ausgegeben als früher, und ändern sich die Gebührenbedingungen, wenn diese Coins bewegt werden?“ If it is about conditions affecting timing: „Bei welchen Arten von Transaktionen werden kleine Coins häufiger ausgegeben als früher, und beeinflussen die Gebührenbedingungen, wann diese Coins bewegt werden?“
- **F43** (major, segment 203): The link gives only “Wird etwas in Bitcoin bepreist, oder alles in Dollar?” and omits the English title.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars? [Gibt es Preise in Bitcoin, oder lauten alle Preise auf Dollar?]</a>
- **F44** (major, segment 204): “Sahen kleine Coins … in Dollar bepreist aus” can be read as asking about the sale prices of the coins themselves. The question concerns what denomination the recorded amounts appeared to reflect.  
  Proposed fix: <strong>Die Frage.</strong> Sah es 2025 bei den Beträgen kleiner Bitcoin-Coins so aus, als seien sie in Dollar festgelegt worden, etwa auf 20,00 $, oder in Bitcoin?
- **F45** (critical, segment 205): “Anteil rund in Dollar” and “Anteil, der Vielfache … ist” fail to identify what is counted: outputs whose amounts meet the respective criteria, not shares that are themselves round or multiples. “nicht Coinbase” also leaves the exclusion unclear and omits the required first-use explanation.  
  Proposed fix: <strong>Was gemessen wird.</strong> Transaktions-Outputs ab 1.000 sats (keine OP_RETURN-Outputs und keine Outputs aus Coinbase-Transaktionen, über die Miner ihre Blockvergütung erhalten); Anteil der Outputs mit einem runden Dollarbetrag (bereinigt um den zufällig zu erwartenden Anteil) und Anteil der Outputs, deren Wert ein Vielfaches von 10.000 oder 1.000 sats ist
- **F46** (major, segment 236): “Test auf Rundung bei Bitcoin” can be read as a test of a rounding operation rather than a test for round Bitcoin amounts. “erzählt … dieselbe Geschichte” obscures that the question is whether the alternative test leads to the same result.  
  Proposed fix: Ergibt ein Test auf runde Bitcoin-Beträge, der die Höhe der jeweiligen Beträge berücksichtigt, dasselbe Bild?
- **F47** (major, segment 237): “Bleiben wiederkehrende Zahlungen in Dollar oder in Bitcoin fest?” can be read as asking whether the currency used for payment stays fixed. The source asks which currency the amounts stay constant in.  
  Proposed fix: Bleibt der Betrag wiederkehrender Zahlungen in Dollar oder in Bitcoin gleich?

## Could not verify

- Segments 218, 220, 222, 224, 226 and 228 are truncated in both languages after “adds bt” / “ergänzt bt”; the missing ending cannot be checked.
- The destination study pages were not supplied. The linked-title fixes retain the exact English link text provided here; any difference between that text and the official destination titles could not be checked.
- The exact destination heading for “Validation” in segment 177 was not supplied.
- The English in segment 200 does not settle whether fee conditions change when coins move or affect when coins move.

## Minimal-diff review, 2026-12-28

Segments [2, 4, 5, 6, 7, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 71, 93, 95, 126, 129, 130, 131, 150, 151, 153, 154, 155, 168, 172, 174, 178, 180, 182, 184, 185, 187, 188, 190, 210, 211, 213, 214, 226, 228, 230, 240, 249, 251, 253, 263, 266, 267, 268, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The German title in segment 187 omits the study period, segment 210 blurs the distinction between a bitcoin amount and a coin count, and segment 263 commits to a causal reading that the English does not unambiguously support.

- **F48** (major, segment 2): “Kurse in Wirtschaft” can mean business courses rather than economics courses. “Je mit Frage, erklärten Spalten” also loses the promise that each dataset comes with its own question and an explanation of every column.  
  Proposed fix: Kostenlose CC0-Datensätze zur Ökonomie von Bitcoin für Lehrveranstaltungen in Volkswirtschaftslehre und Statistik, jeweils mit der zugehörigen Fragestellung, einer Erläuterung zu jeder Spalte sowie Python- und R-Code.
- **F49** (major, segment 9): The link gives only “Würden neue Bitcoin-Signaturen mehr kosten, als winzige Coins enthalten?” It drops the required English title and leaves “Coins” without identifying them as separate pieces of bitcoin.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [Würden neue Bitcoin-Signaturen mehr kosten, als in sehr kleinen Bitcoin-Coins (einzelnen Stücken Bitcoin) steckt?]</a>
- **F50** (major, segment 11): “Jeweils bewertet mit einer festen Gebühr” can be read as valuing an entire output type or band, rather than assigning each coin the fixed cost of one additional input. The final “Band” no longer identifies the grouping as a value band.  
  Proposed fix: <strong>Was gemessen wird.</strong> Coins (noch nicht ausgegebene Transaktions-Outputs) nach Output-Typ und Wertband, wobei für jeden Coin eine feste Gebühr für einen zusätzlichen Input angesetzt wird; erfasste Output-Beträge nach Form und Wertband
- **F51** (major, segment 69): “Alte Coins auf neue Signaturen umzustellen” can suggest changing the signatures in place. The question is about transferring the coins and measuring the one-time cost per coin, not necessarily making a separate transaction for each coin.  
  Proposed fix: Wie hoch wären die einmaligen Kosten pro Coin, wenn alte Bitcoin-Coins so übertragen würden, dass sie anschließend durch neue Signaturen gesichert wären?
- **F52** (major, segment 71): “Kleine Coins tragen weit mehr Gebühren als Wert” reads as a comparison of absolute amounts: the fees exceed what the coins are worth. The linked study compares the share of fees assigned to small coins with their share of the value moved.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [Auf kleine Bitcoin-Coins entfällt ein weit größerer Anteil an den Gebühren als am Gesamtwert der bewegten Bitcoin-Coins]</a>
- **F53** (major, segment 95): “Größere Bitcoin-Coins” leaves the relevant size unclear, and “Sperren” in isolation can suggest that the coins have been frozen. The question asks whether coins of higher value are secured with more keys, not whether more keys are required to spend them.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [Sind Bitcoin-Coins mit höherem Wert mit mehr Schlüsseln gesichert?]</a>
- **F54** (major, segment 129): “Bitcoins Miner könnten gemeinsam bremsen” drops the object of “slow it down.” In the German title, readers are left to guess what the miners might slow down.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they? [Die Miner könnten das Bitcoin-Netzwerk gemeinsam verlangsamen. Haben sie das getan?]</a>
- **F55** (major, segment 150): “Legen … ihre Blöcke oder Zeitstempel … anders” does not clearly say that the question is about the timing of blocks or the setting of their timestamps. “Zurücksetzen” also suggests a return to a default rather than the recurring adjustment of mining difficulty.  
  Proposed fix: Gehen einzelne Mining-Pools rund um die zweiwöchentliche Anpassung der Mining-Schwierigkeit beim Timing ihrer Blöcke oder beim Setzen der Zeitstempel unterschiedlich vor, ohne dass dies im Durchschnitt für das gesamte Netzwerk sichtbar wird?
- **F56** (major, segment 155): “Perzentile über das Blockgewicht berechnet” can be read as percentiles of block weight. The percentiles are of fee rates within each block, with transactions weighted by their contribution to block weight.  
  Proposed fix: sats je virtuellem Byte; für die Perzentile werden die Transaktionen nach ihrem Anteil am Blockgewicht gewichtet; die Coinbase-Transaktion bleibt dabei unberücksichtigt
- **F57** (critical, segment 187): The bracketed German title omits “In 2014–25.” A reader using only the German gets the finding without its study period. In the standalone title, bare “ausgegeben” can also be mistaken for spending on purchases.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben (auf der Blockchain weiterbewegt) als kleine; zuletzt war der Unterschied geringer]</a>
- **F58** (critical, segment 210): “Die Menge in Coins” can be read as the number of coins. The quantity that grew was the total bitcoin amount contained in coins in the stated value range.  
  Proposed fix: Warum wuchs der gesamte Bitcoin-Betrag, der auf Coins im Wert von 0,001 bis 1 BTC entfiel, zwischen 2016 und 2025 so stark?
- **F59** (major, segment 211): “Schneller bewegt” can mean the transfers themselves took less time to complete. The question is whether the smallest coins turned over faster, not whether their transactions were processed faster.  
  Proposed fix: Hat sich der Umschlag bei den kleinsten Bitcoin-Coins nach 2022 beschleunigt, weil die Gebührenlage es zuließ, sie auszugeben, oder lag es daran, wie diese Coins erzeugt wurden?
- **F60** (major, segment 213): In the standalone German title, “Wird Bitcoin mehr oder weniger ausgegeben” can be read as asking about purchases. Here “spent” includes movements on the blockchain that were not payments.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be? [Wird heute mehr oder weniger Bitcoin ausgegeben (auf der Blockchain weiterbewegt) als früher?]</a>
- **F61** (major, segment 214): “Für ihr Alter häufiger” can sound like a comparison with what is normal for coins of that age. The point is that small coins were spent more often when age is taken into account.  
  Proposed fix: Warum werden kleine Coins dann auch unter Berücksichtigung ihres Alters häufiger ausgegeben?
- **F62** (critical, segment 240): “Die 2009 erfolgten Vorgänge, bei denen Outputs ausgegeben wurden” can mean that whole transactions were deducted. The correction deducts the spends, not every activity in the transactions that spent those outputs.  
  Proposed fix: <b>Wie sich diese Datei unterscheidet:</b> Dasselbe Aggregat aus denselben Dateien mit den Daten je Klasse, jedoch nach Abzug der im Jahr 2009 ausgegebenen Outputs.
- **F63** (critical, segment 263): “Beeinflussen die Gebührenbedingungen, wann diese Coins bewegt werden?” commits to fees affecting the timing of coin movements. The more direct reading of “do fee conditions change when they move?” asks whether fee conditions change at the time of those movements, without assigning a causal direction.  
  Proposed fix: Welche Arten von Transaktionen geben kleine Coins öfter aus als früher, und ändert sich die Gebührenlage, wenn diese Coins bewegt werden?
- **F64** (major, segment 267): “Sahen kleine Beträge … in Dollar bepreist aus, wie 20,00 $, oder in Bitcoin?” makes the contrast hard to parse: the dollar example interrupts the comparison, and “oder in Bitcoin” is left hanging. The question is what the amounts looked like, not how their prices were actually set.  
  Proposed fix: <strong>Die Frage.</strong> Was legten die kleinen Beträge im Jahr 2025 nahe: eine Preisfestsetzung in US-Dollar, etwa auf 20,00 $, oder in Bitcoin?
- **F65** (major, segment 268): “Keine Coinbase-Outputs” can be mistaken for an exclusion of outputs associated with the Coinbase exchange; the filter excludes outputs from the block’s coinbase transaction. “Um den Zufall bereinigt” also leaves unclear that the expected chance share is deducted.  
  Proposed fix: <strong>Was gemessen wird.</strong> Transaktions-Outputs ab 1.000 sats (ohne OP_RETURN-Outputs und ohne Outputs aus Coinbase-Transaktionen); Anteil der Outputs mit rundem Dollarbetrag abzüglich des allein durch Zufall zu erwartenden Anteils; Anteil der Outputs, deren Wert ein Vielfaches von 10.000 oder 1.000 sats ist

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 70 is faithful enough to publish as a labelled translation.

None.
