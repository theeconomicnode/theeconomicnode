# Translation review: /de/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `312474c4fec9232bf3ff6766bad4223be6f3674e04169ae312e1c71aee5e8447`; 38518 tokens in, 11865 out; about $0.10.

## Verdict

Only after the fixes below. The German needs to distinguish observed round amounts from the act of rounding, restore the scope of the pricing and methodological limitations, and clarify several measurement definitions and result labels.

## Findings

- **F1** (critical, segment 8): „In den runden Haupteinheiten von Bitcoin“ makes the comparison sound like one between currency units. The finding compares the dollar share with the primary measure of round bitcoin amounts.  
  Proposed fix: <b>Kleine im Bitcoin-Netzwerk erfasste Beträge sind heute häufiger in Dollar rund als nach dem Hauptmaß für runde Bitcoin-Beträge, vor allem weil runde Bitcoin-Beträge deutlich seltener geworden sind.</b>
- **F2** (critical, segment 13): „Den Unterschied beim Runden“ makes the finding sound like a difference in rounding behavior. The data show a difference in the frequency of round amounts, not how those amounts came about.  
  Proposed fix: Die Daten zeigen, wie unterschiedlich häufig die Beträge in den beiden Währungen rund sind, nicht aber, warum.
- **F3** (major, segment 19): „Outputs innerhalb von 1 % einer runden Dollarzahl“ does not clearly say that the converted amount may deviate by up to 1 % from the round figure.  
  Proposed fix: Die blaue Linie zählt Outputs, deren Betrag zum Kurs des jeweiligen Tages höchstens 1 % von einem runden Dollarbetrag abweicht, abzüglich der Zahl der Outputs, die in diesem Bereich zufällig zu erwarten sind.
- **F4** (major, segment 25): „Kleine neigen zu Dollar“ leaves out what the tendency concerns. As a standalone chart heading, it can be read as a claim about denomination rather than observed roundness.  
  Proposed fix: Große Outputs sind häufiger in Bitcoin rund; bei kleinen liegen eher in Dollar runde Beträge vorn
- **F5** (major, segment 27): „Durchgezogenes Orange“ describes a solid line, but this chart uses a solid orange bar and a lighter bar.  
  Proposed fix: Der kräftig orangefarbene Balken steht für exakte Vielfache von 10.000 sats; der hellere Balken zählt auch exakte Vielfache von 1.000 sats.
- **F6** (major, segment 34): „Auseinanderdriften“ adds a direction: the English says the measures could be shifting for mechanical reasons, not necessarily moving farther apart.  
  Proposed fix: Doch die beiden Messgrößen könnten sich aus mechanischen Gründen verändern, ohne dass sich das Verhalten ändert. Am wichtigsten sind dabei zwei Mechanismen.
- **F7** (critical, segment 37): „Könnten beides unterscheiden“ weakens the conditional claim that the two checks would distinguish the mechanisms. „Wird … wiederholt“ also turns the instruction for the detection check into a statement about its execution, and „unser nächster Scan wird es“ leaves the final commitment incomplete.  
  Proposed fix: Mit zwei Prüfungen ließen sich die Mechanismen auseinanderhalten. Für die Erkennung ist der Vergleich an ruhigen Tagen zu wiederholen: Dann schwankt der Kurs weniger, und es werden weniger in Dollar runde Beträge übersehen, aber immer noch einige. Diese Prüfung haben wir festgelegt, bevor wir die Daten angesehen haben. Für den festen Schritt in sats braucht es einen Bitcoin-Test, der mit dem Betrag skaliert. Mit diesen Daten ist ein solcher Test nicht möglich; unser nächster Scan wird ihn ermöglichen.
- **F8** (major, segment 38): „Ruhige und volatile Tage tragen also unterschiedliche Aktivität, nicht nur eine unterschiedliche Erkennung“ obscures the distinction between different activity on the network and different detection rates.  
  Proposed fix: An volatilen Tagen stieg auch der Bitcoin-Anteil etwas, von 1,9 % auf 2,8 %. Ruhige und volatile Tage unterscheiden sich also nicht nur darin, welche runden Beträge erkannt werden, sondern auch in den Aktivitäten auf dem Netzwerk.
- **F9** (major, segment 39): „Das Runden in Dollar“ can make the heading sound like people round amounts more on calm days. The chart shows where dollar-round amounts are most visible.  
  Proposed fix: In Dollar runde Beträge sind an ruhigen Tagen am deutlichsten erkennbar
- **F10** (major, segment 53): „Eine … Zahlung schwerer erfassen“ can mean missing the payment itself, rather than failing to recognize its amount as dollar-round. „Tage tragen … unterschiedliche Aktivität“ also obscures the distinction between detection and activity.  
  Proposed fix: Die blauen Balken werden kleiner, je stärker der Kurs schwankt, unter anderem weil eine in Dollar eingegebene Zahlung bei Kursschwankungen im Tagesverlauf leichter aus dem Dollar-Rundungsmaß fällt. Die orangefarbenen Balken werden etwas größer. Ruhige und volatile Tage unterscheiden sich also nicht nur in der Erkennung runder Beträge, sondern auch in den Aktivitäten auf dem Netzwerk.
- **F11** (critical, segment 59): „Dass Waren oder Dienstleistungen in Dollar oder in Bitcoin festgelegt werden“ drops the object of the limitation: the study does not show that the prices of goods or services are set in either currency.  
  Proposed fix: <b>Keines der Ergebnisse zeigt, dass die Preise für Waren oder Dienstleistungen in Dollar oder in Bitcoin festgesetzt werden.</b>
- **F12** (critical, segment 60): „Was wir nicht wissen können“ suggests the answers are unknowable in principle. The section is about what cannot be determined from these data. The quoted heading in segment 326 should follow the corrected heading.  
  Proposed fix: Was sich aus diesen Daten nicht erkennen lässt
- **F13** (critical, segment 62): „Was das Runden in Bitcoin auf der Chain senken würde“ turns the hypothesized decline in observed on-chain roundness into a change in the act of rounding.  
  Proposed fix: Menschen, die in sats rechnen, könnten ihre kleinen Zahlungen dorthin verlagert haben, als die Gebühren stiegen. Dadurch würde der Anteil der auf der Blockchain erfassten Beträge sinken, die in Bitcoin rund sind.
- **F14** (major, segment 73): „Die Zahl … springt … an“ suggests the count starts rising or picks up. The English reports sharp increases in the count in the two named years.  
  Proposed fix: Die Zahl der kleinen Outputs steigt 2024 und 2026 sprunghaft an.
- **F15** (major, segment 76): „Keine von beiden maß das Runden in Dollar“ and „vergleicht keine das Runden“ describe measuring an act. The comparison concerns observed round amounts in the same outputs.  
  Proposed fix: Keine der beiden Arbeiten maß, wie häufig Beträge in Dollar rund waren. Unter den Studien, die wir gelesen haben, vergleicht keine anhand derselben Outputs, nach Größenklasse und über die gesamte Geschichte von Bitcoin, wie häufig Beträge in Dollar beziehungsweise in Bitcoin rund sind.
- **F16** (critical, segment 77): „Dass das Runden in Bitcoin nachließ“ reads as a decline in rounding behavior, rather than a decline in the observed share of round bitcoin amounts.  
  Proposed fix: Über zehn Jahre war der größte Teil der Veränderung des Abstands darauf zurückzuführen, dass in Bitcoin runde Beträge seltener wurden; zur letzten Veränderung von 2024 auf 2025 trugen beide Anteile bei.
- **F17** (critical, segment 83): „Belegt das sein eigenes Hauptbuch nicht“ says the ledger does not establish the claim. The English says it does not support the claim, not merely that it falls short of proof.  
  Proposed fix: Wenn Sie hören, Bitcoin sei zu Alltagsgeld geworden, in dem Menschen Preise angeben, stützt das Hauptbuch von Bitcoin diese Behauptung nicht.
- **F18** (critical, segment 86): „Nach etwa 21 %“ leaves the decline implicit, whereas the English states it. „Runden zeigt“ also attributes the observation to the act of rounding rather than to the recorded pattern.  
  Proposed fix: Zählt man auch exakte Vielfache von 1.000 sats, liegt der Anteil der in Bitcoin runden Beträge bei 5,6 %, gegenüber etwa 21 % im Zeitraum 2015–19. Runde Beträge zeigen, wie die Beträge erfasst wurden, nicht, was Menschen beabsichtigten.
- **F19** (major, segment 88): „Innerhalb von 1 % einer runden Dollarzahl“ does not explicitly specify the permitted deviation. The sentence also attaches the chance subtraction to whether an individual output qualifies, rather than to the aggregate estimate.  
  Proposed fix: Für die Messung zählen Outputs, deren Betrag zum Tagesschlusskurs höchstens 1 % von einem runden Dollarbetrag abweicht (1, 2, 2,5 oder 5, jeweils multipliziert mit 10ⁿ Dollar). Von der so ermittelten Anzahl wird die Zahl der Outputs abgezogen, die in diesem Bereich zufällig zu erwarten sind.
- **F20** (major, segment 92): „Wir zählen Beträge und Daten über alle infrage kommenden Outputs“ can be read as collecting data about each output. „Summen“ can then suggest summed monetary amounts rather than aggregate counts. Here „dates“ means calendar dates.  
  Proposed fix: Nein. Wir zählen die infrage kommenden Outputs nach Betrag und Datum und veröffentlichen nur aggregierte Zählwerte. Es werden keine Adressen, Personen oder Unternehmen identifiziert.
- **F21** (major, segment 101): „Jeder Befund … erneut ausgeführt“ says the finding itself is executed. It is the analysis behind the finding that is rerun.  
  Proposed fix: <b>Sehen Sie, wie wir forschen.</b> <a href="/methods/">Unsere Methoden: wie wir jeden Befund testen, die zugrunde liegende Auswertung wiederholen und den Befund prüfen.</a>
- **F22** (critical, segment 117): „Sank von 2015–19 bis 2022–26“ reads as a decline over one continuous interval rather than a comparison of shares from two separate periods.  
  Proposed fix: Der Anteil der exakten Vielfachen von 1.000 sats war 2022–26 niedriger als 2015–19. Das gilt auch, wenn die Spam-Monate von 2015 entfallen oder der Vergleich erst 2016 beginnt.
- **F23** (major, segment 119): „Hauptüberholvorgang“ is opaque, and „der feinere Bitcoin-Test aber nicht“ can suggest that the finer test itself was invalid, rather than that the predicted dollar lead did not hold at that level.  
  Proposed fix: Die Ergebnistabelle des Protokolls verwendet diese Bezeichnung, wenn sich der Wechsel zum Dollar-Vorsprung im Hauptvergleich und der Rückgang bestätigen, der Dollar-Vorsprung beim feineren Bitcoin-Maß aber ausbleibt.
- **F24** (major, segment 120): „Kein eindeutiger Vorsprung“ gives the gist but drops the formal result label „gleichauf“, defined in segment 194 by the bootstrap interval, not by equality of the shares.  
  Proposed fix: An ruhigen Tagen lagen Dollar bei einfachen Transaktionen auch 2020–22 vorn; 2023–24 lautete die Einstufung „gleichauf“.
- **F25** (major, segment 128): „Kein eindeutiger Vorsprung“ drops the defined result label „gleichauf“ from the registered finding. The English uses the label, not a separate judgment about the two years.  
  Proposed fix: Bei Beschränkung auf ruhige Tage lag das Dollar-Maß auch 2020–22 vorn; 2023–24 lautete die Einstufung „gleichauf“.
- **F26** (critical, segment 131): „Das Runden großer Outputs in Bitcoin“ makes the interpretation concern an observed act of rounding. The observation is that the amounts of large outputs are round in bitcoin.  
  Proposed fix: Dass die Beträge großer Outputs in Bitcoin rund sind, ist mit Bewegungen im Zusammenhang mit Verwahrung, Börsen und Treasury vereinbar, aber kein Beleg für Preisfestsetzungen. Die Daten lassen diese Arten von Bewegungen nicht unterscheiden.
- **F27** (critical, segment 146): „Outputs derselben Form, Größe“ can define the denominator using identical output sizes or an output's own shape. The denominator uses transaction shape and output size class.  
  Proposed fix: Anzahl geteilt durch die Gesamtzahl der gezählten Outputs derselben Transaktionsform und Größenklasse im selben Jahr
- **F28** (major, segment 149): „Innerhalb von 1 % einer runden Zahl“ leaves the deviation unclear, and „oberhalb des Rasters“ sounds as though the grid has an upper edge. The distinction is between amounts below the minimum step and amounts above it.  
  Proposed fix: Der Dollar-Test ist relativ: Er lässt eine Abweichung von höchstens 1 % von einem runden Betrag zu und ist in jeder Größenklasse gleich streng. […] Oberhalb der Mindeststufe hängt es von der Verteilung der Beträge ab, ob ein Betrag ein exaktes Vielfaches ist, und nicht allein von seiner Größe.
- **F29** (major, segment 155): „Die Preisquelle und ihr Zeitpunkt“ attaches the timing uncertainty to the source itself. The uncertainty concerns when the price was observed or fixed.  
  Proposed fix: <b>Messung:</b> die Preisquelle, der Zeitpunkt der Kursfeststellung und die Zufallskorrektur.
- **F30** (major, segment 178): „Kleine Outputs, Batch-Form gegenüber einfach“ leaves the shape labels attached to the outputs. T4 compares small outputs grouped by the shape of their transactions.  
  Proposed fix: Kleine Outputs: Transaktionen mit Batch-Form gegenüber einfachen Transaktionen (Ergebnisse ohne Einstufung als bestanden oder nicht bestanden)
- **F31** (critical, segment 184): „T5 gilt weiterhin … ab 2016“ can mean T5 holds in each year from 2016 onward. The check instead changes the starting year of the early comparison period.  
  Proposed fix: Die Vorhersage aus T5 bestätigt sich auch dann, wenn die Glücksspiel- und Spam-Monate von 2015 ausgeschlossen werden oder der frühe Vergleichszeitraum erst 2016 beginnt.
- **F32** (critical, segment 192): „Dass Waren oder Dienstleistungen in Dollar festgelegt werden“ drops the pricing limitation: no result shows that their prices are set in dollars.  
  Proposed fix: Keines der Ergebnisse zeigt, dass die Preise für Waren oder Dienstleistungen in Dollar festgesetzt werden.
- **F33** (major, segment 194): „Vergleich kleiner einfacher Outputs“ describes the outputs themselves as simple. The restriction is to small outputs in simple transactions.  
  Proposed fix: Die Tabelle wiederholt den Vergleich kleiner Outputs in einfachen Transaktionen ausschließlich für ruhige Tage, und zwar für jedes Jahr ab dem ersten vollständigen Kraken-Jahr
- **F34** (critical, segment 199): „Differenz zwischen Dollar- und Bitcoin-Anteil“ does not specify the order of subtraction. The sign in this column means dollar share minus bitcoin share.  
  Proposed fix: 95-%-Intervall: Dollar-Anteil minus Bitcoin-Anteil (Prozentpunkte)
- **F35** (critical, segment 242): „An allen Tagen liegt Bitcoin vorn“ can mean a lead on each individual day, including calm days. The English contrasts the annual estimate using all days with the estimate using only calm days. The translation also drops the defined „gleichauf“ label for 2023–24.  
  Proposed fix: Anhand der eingefrorenen Regel ergibt sich 2025 als das Jahr, ab dem das Dollar-Maß in jedem späteren Jahr vorn liegt – sowohl in der Auswertung nur ruhiger Tage als auch in der Auswertung aller Tage (Klasse C1 in der Änderung). […] In der Auswertung der ruhigen Tage liegt das Dollar-Maß 2020 vorn; in der Auswertung aller Tage liegt das Bitcoin-Maß vorn. Die beiden als „gleichauf“ eingestuften Jahre, 2023–24, sind die Jahre, für die wir eine Verzerrung vermuten.
- **F36** (major, segment 243): „Im Code festgehalten und protokolliert“ does not preserve the distinction between a pre-run commitment of the implementation choice and the record of that choice. This distinction matters because the choice was not in the frozen text.  
  Proposed fix: Diese Wahl wurde vor dem Lauf im Code verbindlich festgeschrieben und gesondert protokolliert, steht aber nicht im eingefrorenen Text.
- **F37** (critical, segment 256): „Kleine einfache Outputs“ assigns simplicity to the outputs, not to the transactions. That obscures which population is capped in the denominator check.  
  Proposed fix: Die Zahl der kleinen Outputs in einfachen Transaktionen wird für 2022–26 auf das Niveau von 2022 begrenzt (60,0 Millionen pro Jahr, für 2026 anteilig auf 343 Tage umgerechnet).
- **F38** (major, segment 258): „Der Wechsel von Börsen zu Batch-Transaktionen“ can mean a switch from exchanges to batch transactions. The exchanges are the actors that may have switched transaction types.  
  Proposed fix: Alle Transaktionsformen außer Zusammenführungen werden gemeinsam ausgewertet, für den Fall, dass Börsen auf Batch-Transaktionen umgestiegen sind und dadurch die Gruppe der einfachen Transaktionen ausgedünnt haben.
- **F39** (major, segment 261): „Ging die Outputs Zeile für Zeile durch“ and „gegen … die Outputs“ make the review sound like a review of Bitcoin transaction outputs. Here the objects of review are the analysis outputs.  
  Proposed fix: Bei einer Prüfung auf technische Artefakte wurden die Analyseergebnisse Zeile für Zeile durchgesehen. Anschließend glich ein separates KI-Red-Team den Seitenentwurf mit dem Protokoll, dem Code und den Analyseergebnissen ab.
- **F40** (major, segment 264): „Methodisch nächstliegende“ adds a criterion the English does not state. „Maß aber das Runden in Fiat nicht“ also describes an act rather than the frequency of amounts that are round in fiat currency.  
  Proposed fix: <b>Die am nächsten verwandte frühere Arbeit.</b> […] Sie vermutete, dass in Fiatwährung festgelegte Zahlungen die höhere Genauigkeit erklärten, maß aber nicht, wie häufig Beträge in Fiatwährung rund waren.
- **F41** (major, segment 267): „Prüfung der ruhigen Tage gegen Preisschwankungen“ suggests acting against price swings instead of checking whether the measured pattern persists when swings are smaller. „Misst keine das Runden“ also makes the novelty claim sound like one about measuring an act.  
  Proposed fix: <b>Was diese Studie hinzufügt.</b> Unter den Arbeiten, die wir gelesen haben, misst keine anhand derselben Bitcoin-Outputs, wie häufig Beträge in Dollar und wie häufig sie in Bitcoin rund sind. […] Hinzu kommt eine Prüfung anhand ruhiger Tage, um den Einfluss von Kursschwankungen zu prüfen.
- **F42** (major, segment 310): „Ob sie die Schlussfolgerung betrifft“ asks whether a revision concerns the conclusion. The log discloses whether a revision affects it.  
  Proposed fix: Jede Änderung an dieser Studie nach der Veröffentlichung, mit Begründung und der Angabe, ob sie sich auf die Schlussfolgerung auswirkt.
- **F43** (major, segment 315): „Betrifft es die Schlussfolgerung?“ asks about relevance, not whether the revision has an effect on the conclusion.  
  Proposed fix: Wirkt sich die Änderung auf die Schlussfolgerung aus?
- **F44** (major, segment 338): „Das Papier zu in Dollar runden Stablecoins“ describes the stablecoins themselves as round. The subject is round dollar amounts in the context of stablecoins.  
  Proposed fix: Die Arbeit zu runden Dollarbeträgen bei Stablecoins (Applied Economics Letters, 2026), deren Volltext wir nicht lesen konnten, wurde aus den Quellen entfernt, und der darauf gestützte Vergleich entfiel.
- **F45** (major, segment 354): „Die Anpassungen von Zufallsband und Sats“ suggests that the band and the sats themselves were changed. The alternatives adjust the chance-band correction and the measure based on sats.  
  Proposed fix: die Anpassung der Korrektur anhand der Zufallsbänder und die Korrektur des Maßes auf Basis von sats
- **F46** (major, segment 355): „In ihren Outputs veröffentlichte Ergebnisse“ can refer to Bitcoin transaction outputs in this study. The English means the published outputs of the analysis.  
  Proposed fix: Die Tabelle gibt Ergebnisse wieder, die bereits auf dieser Seite oder in den veröffentlichten Ergebnisdateien der Studie stehen.

## Could not verify

- In segment 128, the English says „first lead in 2025“ but also says dollars led on calm days in 2020–22. The German interprets „first“ as the start of the lasting lead, consistent with the rule elsewhere on the page. Only the authors can confirm that this was intended in segment 128.
- In segment 322, „open links“ does not establish whether the founder checked that the links worked, that the destinations were publicly accessible, or both.
- The linked pages and files, chart renderings, logs and protocol proofs were not supplied. Their contents, exact destination titles and operation cannot be verified from the segments alone.
