# Translation review: /de/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `12919d339e9a265db915995170a63dd1f185de767abad97443bec0ecbee96253`; 43772 tokens in, 12713 out; about $0.21.

## Verdict

Only after the fixes below. The German needs corrections to the strength of the non-detection claim, several descriptions of what was measured, and some standalone text before it can be published as a labelled translation.

## Findings

- **F1** (critical, segment 2): “Bei Yen, Pfund und Yuan zeigte sich kein Muster” can be read as saying there was no pattern. The English says only that none was detected.  
  Proposed fix: Runde Beträge in etwa einer Milliarde Bitcoin-Transaktionen (2020 bis 2026) deuten überwiegend auf den US-Dollar hin; für Yen, Pfund und Yuan ließ sich kein Muster erkennen.
- **F2** (major, segment 5): “Mit einem langen Dezimalschwanz” is a conspicuous calque for a number with many decimal places.  
  Proposed fix: Dann könnte darin ein unrund wirkender Bitcoin-Betrag mit vielen Nachkommastellen stehen.
- **F3** (major, segment 6): “Wir haben nach fünf gesucht: Dollar, Euro, Yen, Pfund und Yuan” makes the currencies themselves the objects of the search. The study looked for traces of round amounts in each currency.  
  Proposed fix: Wir haben nach solchen Spuren für fünf Währungen gesucht: Dollar, Euro, Yen, Pfund und Yuan.
- **F4** (major, segment 12): “Bei Bitcoin-Beträgen … runde Dollarbeträge” blurs what was measured in this standalone finding: Bitcoin amounts corresponded to round dollar values, rather than being dollar amounts themselves.  
  Proposed fix: <b>Bitcoin-Beträge im Wert von unter 10.000 $ entsprechen seit 2020 häufiger runden Dollarwerten als unmittelbar benachbarten Dollarwerten; runde Werte in Euro, Yen, Pfund und Yuan sind weit seltener.</b>
- **F5** (major, segment 15): “In Bitcoin eine Spitze bei runden Dollarbeträgen” is a calque that leaves the standalone bullet unclear about whether the amounts are in bitcoin or dollars.  
  Proposed fix: Seit 2020 entsprachen Bitcoin-Beträge häufiger runden Dollarwerten wie 50 Dollar als unmittelbar benachbarten Dollarwerten. Das zeigt, welche Beträge vorkamen, nicht, wer sie gewählt hat.
- **F6** (major, segment 16): “Yen, Pfund und Yuan zeigten wenig oder nichts” leaves unclear what was scarce or absent. The comparison is about the excess of round amounts, not the presence or use of the currencies.  
  Proposed fix: Bei Yen, Pfund und Yuan gab es kaum oder gar keinen solchen Überschuss.
- **F7** (major, segment 53): “Die Häufigkeit runder Bitcoin-Beträge” can mean amounts that are round in bitcoin units. Here the comparison concerns Bitcoin amounts that are round in the currencies being studied.  
  Proposed fix: Handelsvolumen und die Häufigkeit, mit der Bitcoin-Beträge runden Werten in den untersuchten Währungen entsprechen, messen Verschiedenes; der Vergleich dient also der Einordnung und ist kein Test.
- **F8** (major, segment 56): “Wie viele Bitcoin-Beträge mehr einen runden Dollarwert haben” is a calque that obscures the comparison and the denominator in standalone alt text.  
  Proposed fix: Balkendiagramm für 2020 bis November 2026. Es zeigt, wie viele Bitcoin-Beträge je 100 in der jeweiligen Größenklasse zusätzlich einem runden Dollarwert entsprachen, verglichen mit der durch Zufall erwarteten Zahl: unter 3.000 $, 2,81; 3.000 bis 10.000 $, 1,06; 10.000 bis 30.000 $, 1,18; 30.000 $ oder mehr, 0,04.
- **F9** (major, segment 61): “Wie viele Bitcoin-Beträge mehr einen runden Dollarwert haben” is a calque that obscures the comparison and the denominator in standalone alt text.  
  Proposed fix: Balkendiagramm für 2020 bis November 2026. Es zeigt, wie viele Bitcoin-Beträge je 100 in der jeweiligen Größenklasse zusätzlich einem runden Dollarwert entsprachen, verglichen mit der durch Zufall erwarteten Zahl: unter 3.000 $, 2,81; 3.000 bis 10.000 $, 1,06; 10.000 bis 30.000 $, 1,18; 30.000 $ oder mehr, 0,04.
- **F10** (major, segment 76): “Apps, die Bitcoin verwalten und senden” replaces the specific function of holding bitcoin with the broader and less informative “verwalten.”  
  Proposed fix: Viele Wallets (Apps zum Aufbewahren und Versenden von Bitcoin) und Börsen zeigen Guthaben standardmäßig in Dollar an, und Zahlungsdienste rechnen auf Dollar lautende Rechnungsbeträge in Bitcoin um.
- **F11** (major, segment 79): “Damit sie nicht einfach die Rundheit des Dollars erben” sounds machine-translated and obscures the reason for the exclusion: an amount that is round in dollars can also appear round in another currency.  
  Proposed fix: Für Euro, Yen, Pfund und Yuan haben wir zuvor Beträge ausgeklammert, die auch in Dollar oder in Bitcoin rund waren. So sollten Beträge nicht allein deshalb als rund in einer dieser Währungen zählen, weil sie bereits in Dollar rund waren.
- **F12** (major, segment 80): “Was ‚rund in Dollar‘ zählt” is malformed and obscures that the glossary defines which amounts qualify.  
  Proposed fix: Welche Beträge als „rund in Dollar“ zählen, ist im <a href="/glossary/#round-in-dollars">Glossar</a> definiert.
- **F13** (major, segment 97): “In keiner Größe” and “in den vier getesteten Yen-Zellen” obscure that the four checks cover combinations of periods and amount ranges. “Der Bereich, dessen wir uns zu 95 % sicher sind” also makes the statistical bound unnecessarily hard to parse.  
  Proposed fix: Wir haben gezielt gesucht. In keinem der geprüften Zeiträume und in keiner der geprüften Größenklassen ließ sich ein Yen-Muster erkennen. In den vier untersuchten Kombinationen für den Yen (zwei Zeiträume, zwei Größenklassen) liegt die Obergrenze des 95-%-Intervalls bei höchstens 0,09 je 100 Beträge.
- **F14** (major, segment 102): “Der Dollar-Wert wiederholt deren Messung” makes the numerical result perform the measurement and obscures what the consistency check repeats.  
  Proposed fix: Die Studie weitet den Vergleich runder Beträge in Dollar und in Bitcoin aus der ersten Studie auf fünf Landeswährungen aus. Zur Konsistenzprüfung wiederholt sie die frühere Messung für den Dollar mit einem verfeinerten Schätzverfahren.
- **F15** (critical, segment 106): The bracketed title replaces “2014–25” with the context-dependent “In diesen Jahren.” “Zuletzt aber weniger” can also mean that fewer large coins were spent, rather than that the difference in spending frequency narrowed.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner.]
- **F16** (major, segment 112): “Folgen Sie per RSS und unseren anderen Kanälen” can be read as an instruction to follow the other channels via RSS, rather than as two ways to follow the project.  
  Proposed fix: Oder folgen Sie uns per <a href="/feed.xml">RSS</a> und über <a href="/subscribe/">unsere anderen Kanäle</a>.
- **F17** (major, segment 118): “In der tatsächlich durchgeführten Form bestanden alle drei” is not idiomatic for tests meeting their criteria and can be read as saying that all three tests existed in that form.  
  Proposed fix: Bei der tatsächlichen Durchführung erfüllten alle drei Tests die Erfolgskriterien; zwei Abweichungen vom Wortlaut des Protokolls sind unten festgehalten, und die sekundären Ergebnisse sind deskriptiv.
- **F18** (major, segment 120): “p addiert eins zu Zähler und Nenner” makes the p-value the operator, rather than specifying the adjustment used to calculate it.  
  Proposed fix: (10.000 Ziehungen; bei der Berechnung des p-Werts wird zu Zähler und Nenner jeweils eins addiert)
- **F19** (critical, segment 127): “Einem Viertel des jeweiligen ursprünglichen Werts” supplies a denominator for the protocol threshold. The English says “the protocol's quarter,” but does not explicitly say what the quarter is of.  
  Proposed fix: Jeder Wert änderte sich um weniger als 0,4 % seines ursprünglichen Werts und blieb damit deutlich innerhalb der im Protokoll festgelegten Toleranz von einem Viertel. Alle drei Tests erfüllen weiterhin die Erfolgskriterien.
- **F20** (major, segment 139): “Das Verfahren schätzt den Zufall” confuses chance itself with the expected number of round amounts inferred from nearby values.  
  Proposed fix: <b>Wie wir abschätzen, was durch Zufall zu erwarten wäre.</b> Das Verfahren schätzt anhand der Beträge unmittelbar neben jeder runden Zahl, wie viele Beträge dort allein durch Zufall zu erwarten wären. Das setzt voraus, dass die Häufigkeitsverteilung der Beträge auf dieser Skala glatt verläuft. Andernfalls wäre unsere Schätzung der zusätzlichen runden Beträge ungenau.
- **F21** (major, segment 145): “Eine Gegenrechnung nebeneinander” is a calque that obscures the limitation: the team did not rerun the calculation to compare the two band definitions directly.  
  Proposed fix: Eine Neuberechnung zum direkten Vergleich hätte Histogramme je Output erfordert, die auf unserem Rechner verbleiben. Sie wurde nicht durchgeführt.
- **F22** (major, segment 154): “Was 100 $ an diesem Tag kaufen” makes the amount do the buying and is not idiomatic German.  
  Proposed fix: Der Bitcoin-Betrag entspräche dem Gegenwert von 100 $ an diesem Tag, meist einer unrunden Zahl von sats. Rund wäre nur der Dollarbetrag (der tägliche Schlusskurs der Studie muss nicht dem Kurs des Senders entsprechen).
- **F23** (major, segment 155): “Damit eine Währung nicht die Rundheit des Dollars borgt” obscures the methodological reason for setting amounts aside.  
  Proposed fix: Bei den anderen Währungen haben wir zuerst Beträge ausgeklammert, die in Dollar oder in Bitcoin rund sind. So sollten Beträge nicht allein deshalb als rund in einer anderen Währung zählen, weil sie bereits in Dollar rund sind.
- **F24** (major, segment 158): “Ohne Euro-Preisgestaltung” can mean without a euro pricing strategy. The synthetic-data condition is that no amounts were priced in euros.  
  Proposed fix: Das Euro-Ergebnis für 2020–22 wurde vorab als nicht interpretierbar eingestuft, weil das Verfahren dort selbst bei synthetischen Daten, in denen keine Beträge in Euro festgelegt wurden, einen scheinbaren Überschuss von bis zu 0,18 Prozentpunkten ergibt.
- **F25** (major, segment 211): “Obergrenze über der Untergrenze” sounds like a tautology about the two ends of the interval. It means the upper end of the interval exceeds the separately defined detection threshold. The label also needs to match the explanation in segment 297.  
  Proposed fix: Keine festgestellt (Intervallobergrenze über dem Schwellenwert)
- **F26** (major, segment 229): “Obergrenze über der Untergrenze” sounds like a tautology about the two ends of the interval. It means the upper end of the interval exceeds the separately defined detection threshold. The label also needs to match the explanation in segment 297.  
  Proposed fix: Keine festgestellt (Intervallobergrenze über dem Schwellenwert)
- **F27** (major, segment 265): “Obergrenze über der Untergrenze” sounds like a tautology about the two ends of the interval. It means the upper end of the interval exceeds the separately defined detection threshold. The label also needs to match the explanation in segment 297.  
  Proposed fix: Keine festgestellt (Intervallobergrenze über dem Schwellenwert)
- **F28** (major, segment 297): “Doch 3 seiner 16 Placebos einen mindestens ebenso hohen Schätzwert ergeben” has subordinate-clause word order without a subordinate-clause conjunction. The broken sentence obscures why the positive yuan estimate did not qualify as a signature.  
  Proposed fix: Beim Yuan liegt der Schätzwert für Beträge unter 10.000 $ in 2023–26 bei 0,154 Punkten; das Intervall von 0,053 bis 0,264 liegt vollständig über null. Doch 3 der 16 Placebos ergeben einen mindestens ebenso hohen Schätzwert (Placebo-Spanne −0,262 bis 0,394). Deshalb lautet die Einordnung „keine festgestellt“.
- **F29** (major, segment 299): “Dass er sich womöglich nicht halten würde” makes it sound as if the numerical estimate might not persist. The question was whether the euro pattern would meet the rule in the full data. “Er ist ein deskriptives Sekundärergebnis” further blurs the referent.  
  Proposed fix: Bei der Erkundung anhand der 1-%-Stichprobe lag der Schätzwert mit einer strengeren Fassung der Messung (die nur runde Werte mit klar erkennbarem Hintergrund zählt) innerhalb der Placebo-Spanne. Deshalb hielten wir es für möglich, dass das Euro-Muster die Signaturregel nicht erfüllen würde. In den vollständigen Daten erfüllt das Muster die Regel; sein Überschuss beträgt etwa ein Dreizehntel des Überschusses beim Dollar. Das ist ein deskriptives Sekundärergebnis, kein Bestätigungstest. Die strengere Fassung wurde mit den Bestätigungsdaten nicht erneut geprüft.
- **F30** (major, segment 329): “Die Währung war also vom Handelsplatz bekannt” can read as saying the venue supplied the currency information. The point is that the venue's regulatory currency made the currency known.  
  Proposed fix: jeweils in der für die betreffende Börse maßgeblichen Regulierungswährung; die Währung ergab sich somit aus dem jeweiligen Handelsplatz.
- **F31** (major, segment 366): “Runde Dollarbeträge übertrafen den Zufall” is a literal rendering that does not say naturally in German that the observed count exceeded the expected count.  
  Proposed fix: <b>Runde Dollarbeträge waren in jedem Jahr häufiger, als durch Zufall zu erwarten gewesen wäre.</b>
- **F32** (critical, segment 368): “Das passt dazu, dass manche Beträge in Dollar festgelegt wurden” presents the embedded clause as an established fact. The English presents dollar denomination as an interpretation consistent with the pattern.  
  Proposed fix: Das ist damit vereinbar, dass manche Beträge in Dollar festgelegt worden sein könnten, ob vom Sender oder von der Software. Aus der Aufzeichnung geht nicht hervor, welche der beiden Möglichkeiten zutrifft.
- **F33** (major, segment 370): “Apps, die Bitcoin verwalten und senden” replaces the specific function of holding bitcoin with the broader “verwalten.”  
  Proposed fix: Viele Wallets (Apps zum Aufbewahren und Versenden von Bitcoin) und Börsen zeigen Guthaben standardmäßig in Dollar an, und Zahlungsdienste rechnen auf Dollar lautende Rechnungsbeträge in Bitcoin um.
- **F34** (major, segment 371): “Zusammen mit den Standardwerten” suggests default numerical values. “Defaults” refers to the wallets' default currencies, which would vary along with their users and services.  
  Proposed fix: Um die beiden Erklärungen auseinanderzuhalten, müsste man Beträge aus Wallets mit verschiedenen Standardwährungen vergleichen. Aber auch dann würden sich mit den Standardwährungen zugleich die Nutzer und Dienste unterscheiden.
- **F35** (major, segment 373): “Der nach der vorab festgelegten Regel ermittelte Euro-Wert” makes it sound as if the rule merely calculated the estimate. The English says the rule was fixed before examining the data and governed whether the estimate stood out from the comparison results.  
  Proposed fix: In den 99 % der Daten außerhalb der Entdeckungsstichprobe hob sich das Euro-Ergebnis für 2023 bis 2026 nach der vor der Datensichtung festgelegten Regel tatsächlich von den Ergebnissen seiner erfundenen Vergleichskurse ab, aber nur knapp.
- **F36** (major, segment 392): “Nah- und Erwartungszahlen bei runden Beträgen” introduces opaque shorthand in the data description. The English distinguishes the observed count near round amounts from the expected count.  
  Proposed fix: <b>Daten (CC0):</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/materials/#data">tägliche Aggregate</a> von Bitcoin-Beträgen, 2020 bis November 2026: für jeden Tag, jede Währung bzw. jeden erfundenen Wechselkurs und jede Größenklasse die beobachtete und die erwartete Zahl der Outputs nahe runden Beträgen sowie die Zahl aller infrage kommenden Outputs. Keine Transaktionen, Beträge oder Adressen.
- **F37** (major, segment 419): “Aufgeführt bei jeder Studie, die sie verwendet, auf unserer Seite der Maße” leaves it unclear whether definitions are listed on individual study pages. The English points to a central page that lists the definitions together with the studies that use them.  
  Proposed fix: Auf unserer <a href="/methods/measures/">Seite zu den Messgrößen</a> finden Sie die gemeinsamen Definitionen und zu jeder Definition alle Studien, die sie verwenden.

## Could not verify

- The protocol itself was not supplied, so the denominator intended by “the protocol's quarter” in segment 127 could not be verified.
- The linked German pages were not supplied, so the bracketed title translations could not be checked against the titles used on those pages.
