# Translation review: /de/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3747b095375fcb0f6d1b1cf1c5efc16a6acef60860ece40816452ca869bd54a2`; 18736 tokens in, 10537 out; about $0.07.

## Verdict

Only after the fixes below. The title omits one of the report’s two subjects, and several passages blur what was counted, what the tests found, or what the blockchain evidence cannot establish.

## Findings

- **F1** (major, segment 1): The standalone title drops “and multi-key locks,” leaving out what the report examines about larger coins.  
  Proposed fix: Beispiel für eine Standarduntersuchung: größere Bitcoin-Coins und Sperren mit mehreren Schlüsseln
- **F2** (major, segment 2): “Beispiel einer Standarduntersuchung” omits that this is a sample report, and “unsere eigene Studie” omits that the underlying study was published.  
  Proposed fix: Beispielbericht zu einer Standarduntersuchung: Ein Kunde fragt, wie Bitcoin-Coins je nach Größe gesperrt sind. Als Beleg dient unsere eigene veröffentlichte Studie zur öffentlichen Blockchain.
- **F3** (major, segment 5): “Verwenden größere Bitcoin-Coins” makes the coins the agents using the locks. The heading also leaves “Bitcoin-Coins” unexplained at its first visible use on the page.  
  Proposed fix: Sind größere Bitcoin-Coins (einzeln erfasste Bitcoin-Beträge) häufiger mit Sperren versehen, die mehrere Schlüssel vorsehen?
- **F4** (major, segment 6): The first use of “beim Ausgeben” lacks the required gloss. A general reader could take it to mean that the coin was used to make a payment.  
  Proposed fix: Ein Beispielbericht für einen Kunden darüber, wie die Größe eines Coins mit der Sperre zusammenhängt, die sichtbar wird, wenn der Coin ausgegeben wird (das heißt: auf der Blockchain weiterbewegt, nicht unbedingt für eine Zahlung), und wie sich dieser Zusammenhang im Zeitverlauf verändert hat.
- **F5** (major, segment 9): “Umfang der Untersuchungen ansehen” sounds like a link explaining the scope of the investigations rather than showing the available investigation sizes.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Die ursprüngliche Studie lesen</a> · <a href="/work-with-us/#sizes">Verfügbare Untersuchungsstufen ansehen</a>
- **F6** (critical, segment 14): “Der Anteil über 1 Bitcoin” can be read as the proportion above the threshold, rather than the share showing a multi-key lock within the size groups above that threshold.  
  Proposed fix: Bei der Einteilung nach Größe in Bitcoin war für Coins mit mehr als 1 Bitcoin kein klarer weiterer Anstieg des Anteils mit einer Sperre mit mehreren Schlüsseln zu erkennen.
- **F7** (major, segment 15): “Anteil der einzeln ausgegebenen Coins” labels the comparison as a share of coins without making the denominator explicit: spending events in which only one coin was spent.  
  Proposed fix: Zentraler Vergleich: Anteil mit einer Sperre mit mehreren Schlüsseln unter den Vorgängen, bei denen jeweils nur ein Bitcoin-Coin ausgegeben wurde. Winzige Coins enthalten weniger als 0,01 Bitcoin; mittelgroße Coins enthalten 0,1 bis 1 Bitcoin.
- **F8** (major, segment 20): “Auf Bitcoin” does not clearly name the record being examined. “Eine Sperre mit mehreren Schlüsseln” also drops the title’s explicit point that the lock lists several keys, not that several keys were necessarily used.  
  Proposed fix: Auf der Bitcoin-Blockchain zeigten mittelgroße Coins in allen drei Zeiträumen häufiger als winzige Coins eine Sperre, in der mehrere Schlüssel genannt wurden.
- **F9** (major, segment 21): “Von je 100 Coins” does not identify Bitcoin in this reusable chart text. “Eine Sperre mit mehreren Schlüsseln” also omits that the keys were listed in the lock.  
  Proposed fix: Von je 100 Bitcoin-Coins: Bei wie vielen nannte die Sperre mehrere Schlüssel? Winzige und mittelgroße Coins im Vergleich.
- **F10** (critical, segment 22): “Kann … manche Sperren verbergen” states a capability where the alt text says the format “may hide” some locks in the period shown.  
  Proposed fix: Von 2023 bis 2025 könnte ein neueres Coin-Format manche Sperren verbergen.
- **F11** (major, segment 26): “Eine Sperre mit mehreren Schlüsseln” omits what the standalone caption says was observed: the lock named several keys.  
  Proposed fix: Winzige Bitcoin-Coins zeigten selten eine Sperre, in der mehrere Schlüssel genannt wurden. Bei mittelgroßen Coins war das von 2017 bis 2025 häufiger der Fall.
- **F12** (critical, segment 26): “Kann … manche Sperren verbergen” replaces the caption’s “may hide” with a statement of capability.  
  Proposed fix: Ein neueres Format könnte 2023–25 manche Sperren verbergen.
- **F13** (major, segment 29): “Verwenden größere Bitcoin-Coins … Schlüsselanordnungen” makes the coins the agents using the arrangements rather than asking how the coins are locked.  
  Proposed fix: „Sind größere Bitcoin-Coins häufiger mit komplexeren Schlüsselanordnungen gesperrt, und wie verändert sich das im Zeitverlauf?“
- **F14** (major, segment 31): “Anteil der einzeln ausgegebenen Coins” leaves the one-coin-per-event restriction implicit in the question that defines the scope.  
  Proposed fix: Wie unterschied sich der Anteil mit einer Sperre mit mehreren Schlüsseln je nach Größe des Coins, wenn nur Vorgänge betrachtet wurden, bei denen jeweils ein einzelner Coin ausgegeben wurde? Wie veränderte sich dieser Anteil von einem Zeitraum zum nächsten?
- **F15** (major, segment 33): “Gelesen von unserer eigenen veröffentlichten Studie” makes the study itself the reader and obscures that the evidence is blockchain data examined in the published study.  
  Proposed fix: Daten aus der öffentlichen Bitcoin-Blockchain, die wir in unserer eigenen veröffentlichten Studie vom 22. Dezember 2026 ausgewertet haben
- **F16** (major, segment 37): “Ein einzeln ausgegebener Coin” drops the parenthetical definition that connects the coin to the unit used throughout the methods: an event in which only one coin was spent.  
  Proposed fix: Ein Coin, der für sich allein ausgegeben wurde (ein Vorgang, bei dem nur ein Coin ausgegeben wurde)
- **F17** (major, segment 39): “Anteil dieser einzeln ausgegebenen Coins” changes the technical definition from a share of the specified spending events to a share of coins.  
  Proposed fix: Anteil dieser Vorgänge, bei denen eine Sperre mit mehreren Schlüsseln (Multisig) sichtbar war
- **F18** (major, segment 46): “Die einzeln ausgegebenen Coins klassifiziert” recasts the classification as one of coins rather than of spending events restricted to one coin each.  
  Proposed fix: <strong>Die öffentliche Blockchain gescannt und Vorgänge klassifiziert, bei denen jeweils nur ein Coin ausgegeben wurde</strong> – nach Coin-Größe, Zeitraum und der jeweils sichtbaren Sperre.
- **F19** (major, segment 48): “Die Suche” refers to a search rather than the blockchain scan documented in the appendix.  
  Proposed fix: Der Scan der Blockchain, die Schwellenwerte und die Prüfungen sind im <a href="#s-appendix">technischen Anhang</a> beschrieben.
- **F20** (critical, segment 50): “Höhere Anteile an Sperren” can refer to a share of the locks themselves. The finding is that a higher share showed a multi-key lock in the mid-sized coin group.  
  Proposed fix: Bei mittelgroßen Bitcoin-Coins war der Anteil mit einer Sperre mit mehreren Schlüsseln höher
- **F21** (critical, segment 51): “Der erste Test … hat sich … bestätigt” sounds as if the test itself was validated. The English reports that the result met the first test in each period.  
  Proposed fix: Das Kriterium des ersten Tests der Studie war in allen drei Zeiträumen erfüllt.
- **F22** (major, segment 52): “Anteil der einzeln ausgegebenen Coins … nach Coin-Größe” does not explicitly identify Bitcoin or the one-coin spending events used as the denominator in this reusable label.  
  Proposed fix: Anteil mit einer Sperre mit mehreren Schlüsseln unter den Vorgängen, bei denen jeweils nur ein Bitcoin-Coin ausgegeben wurde, nach Coin-Größe und Zeitraum
- **F23** (critical, segment 58): “Größere Gruppen” can mean groups with more observations rather than groups of larger coins. “Die Ergebnisse begründen keinen … Anstieg” also obscures the evidentiary limitation: the results do not establish a further increase.  
  Proposed fix: Das Muster setzte sich bei Coins mit mehr als 1 Bitcoin nicht klar fort. Bei Coins von 1 bis 10 Bitcoin lagen die Anteile nahe denen mittelgroßer Coins; in den Gruppen mit noch größeren Coins lagen sie im Allgemeinen niedriger. Aus den Ergebnissen lässt sich kein durchgängiger weiterer Anstieg mit der Coin-Größe ableiten. In der Gruppe ab 100 Bitcoin gab es nur wenige Vorgänge, bei denen Coins ausgegeben wurden; daher haben die Zahlen für diese Gruppe wenig Gewicht.
- **F24** (critical, segment 60): “Rückgang der Verwendung von mehreren Schlüsseln” can mean a decline in the number of keys actually used to sign. The limitation concerns whether the observed gap measures a decline in the use of multi-key locks.  
  Proposed fix: Der kleinere Abstand lässt sich nicht als gemessener Rückgang der Verwendung von Sperren mit mehreren Schlüsseln interpretieren.
- **F25** (major, segment 63): “Anteil der einzeln ausgegebenen Coins … nach dem Dollarwert” does not explicitly identify Bitcoin or the one-coin spending events used as the denominator in this reusable label.  
  Proposed fix: Anteil mit einer Sperre mit mehreren Schlüsseln unter den Vorgängen, bei denen jeweils nur ein Bitcoin-Coin ausgegeben wurde, nach dem Dollarwert des Coins am jeweiligen Tag
- **F26** (critical, segment 72): “Der Anteil der winzigen Coins auf 0,5 % sank” reads as though tiny coins fell to 0.5% of the sample. The number is the share showing a multi-key lock within the tiny-coin group.  
  Proposed fix: Das Verhältnis für 2023–25 ist nur deshalb groß, weil der Anteil mit einer Sperre mit mehreren Schlüsseln bei den winzigen Coins auf 0,5 % sank.
- **F27** (critical, segment 75): “Diese letzte Zahl, 0,30” points to the last number in the preceding list, which is 0,79. The interval is for the 2020–22 estimate in the last size group.  
  Proposed fix: Für diese letzte Größenklasse lag der Wert für 2020–22 bei 0,30, mit einem Intervall von 0,21 bis 0,42.
- **F28** (critical, segment 76): “Sensitivitätstest der Obergrenze” makes the upper bound sound like what was tested. “Mit einem Schlüssel ausgegebene” implies actual use of one key rather than an event that appeared to have a one-key lock. “Das keinen Unterschied einschließt” can be read as saying the interval does not include a difference, instead of explicitly including zero difference.  
  Proposed fix: <strong>Das Taproot-Szenario.</strong> Diese Sensitivitätsprüfung betrachtet die höchstmögliche Zahl verdeckter Sperren. Sie schätzt nicht, wie viele Sperren tatsächlich verborgen waren, und aus ihr lässt sich keine Umkehr des Musters ableiten. Wenn sich 2023–25 hinter jedem Taproot-Vorgang, der wie das Ausgeben eines Coins mit einer Ein-Schlüssel-Sperre aussah, eine Sperre mit mehreren Schlüsseln verborgen hätte, läge der Anteil bei 18,4 % für winzige und bei 15,9 % für mittelgroße Coins. Für den Unterschied von −2,6 Prozentpunkten reicht das Intervall von −8,1 bis 2,4 Prozentpunkten; es schließt damit auch den Fall ein, dass kein Unterschied besteht. Das Ergebnis für 2023–25 könnte also eine Messgrenze statt einer tatsächlichen Veränderung widerspiegeln. Für 2017 bis 2022 bleibt das Muster auch unter dieser Annahme bestehen.
- **F29** (critical, segment 81): “Keine Anteile an allen Bitcoin” drops “held” and can be read as referring to a count of whole bitcoins rather than the total Bitcoin holdings excluded as a denominator.  
  Proposed fix: <strong>Coins, die nie ausgegeben wurden.</strong> Gezählt werden nur ausgegebene Coins. Die Anteile geben daher keinen Anteil am gesamten gehaltenen Bitcoin-Bestand an.
- **F30** (critical, segment 82): “Zählt Muster … als mehrere Schlüssel” says the classifier counts patterns as keys. It actually classifies the patterns as multi-key locks.  
  Proposed fix: Der Klassifikator ordnet Muster nach dem Schema „eines von vielen“ als Sperren mit mehreren Schlüsseln ein und übersieht eine Art von Taproot-Skript.
- **F31** (critical, segment 87): “Anteil mittelgroßer Coins” and “Anteil winziger Coins” can refer to how common each size group is in the sample. The thresholds apply to the share showing a multi-key lock within each group.  
  Proposed fix: Bei mittelgroßen Coins muss der Anteil mit einer Sperre mit mehreren Schlüsseln mindestens doppelt so hoch sein wie bei winzigen Coins, und die Intervalle müssen vollständig oberhalb des Werts liegen, der keinem Unterschied entspricht. In keiner Größenklasse über 1 Bitcoin darf dieser Anteil um 50 % oder mehr über dem Anteil bei mittelgroßen Coins liegen.
- **F32** (major, segment 88): “Eingefrorene Suche” sounds like a paused search rather than a scan run using a fixed procedure. “Ausgegebene Coins wurden … gezählt” also changes the object counted from spending events to coins.  
  Proposed fix: <strong>Scan nach festgeschriebenem Verfahren.</strong> Für den Zeitraum vom 1. Januar 2013 bis zum 17. Dezember 2025 wurden die Vorgänge, bei denen Coins ausgegeben wurden, mithilfe eines Scans der öffentlichen Blockchain nach festgeschriebenem Verfahren gezählt und in sechs Coin-Größenklassen und vier Zeiträume eingeteilt.
- **F33** (major, segment 89): “1-zu-100-Stichprobe” and “auf den zurückgehaltenen 99 von 100” leave the sampling split unclear; “beide Ausgänge” does not clearly refer to the two results being reported on the same basis.  
  Proposed fix: Für die Exploration wurde 1 von 100 Beobachtungen beiseitegelegt. Die Tests wurden mit den übrigen, dafür zurückgehaltenen 99 von 100 Beobachtungen durchgeführt. Über beide Ergebnisse wurde in gleicher Weise berichtet.
- **F34** (critical, segment 90): “Keine Transaktionsdaten” is broader than “no transaction records.” The package contains aggregates derived from transactions, but no records of individual transactions.  
  Proposed fix: Die Daten enthalten Anteile und Anzahlen nach Coin-Größe und Zeitraum, aber keine Datensätze zu einzelnen Transaktionen.
- **F35** (critical, segment 93): “Die … Ergebnisse sind der erneute Lauf” confuses the results with the run that produced them. “Punktschätzer” names an estimator, whereas “point estimate” is the value that did not change.  
  Proposed fix: Die berichteten Ergebnisse stammen aus dem erneuten Lauf der Studie mit dem im Protokoll festgelegten Zufalls-Seed. Der erste Lauf nutzte einen leicht abweichenden Seed, eine Abweichung, die die Studie festhält. Zwischen den beiden Läufen änderten sich weder die Bezeichnungen noch die Punktschätzwerte.
- **F36** (critical, segment 97): “Uns die Veröffentlichung untersagen” says the client could not forbid publication. “Stop us publishing it” is broader: the client could not prevent publication.  
  Proposed fix: oder uns daran hindern, die Ergebnisse zu veröffentlichen.
- **F37** (major, segment 98): “Umfang und Ablauf eines Auftrags” does not tell readers that the linked page shows the available investigation sizes as well as how an engagement works.  
  Proposed fix: Keine Anlage-, Rechts-, Rechnungslegungs- oder Sicherheitsberatung. <a href="/work-with-us/">Untersuchungsstufen und Auftragsablauf ansehen</a>.

## Could not verify

Nothing listed.
