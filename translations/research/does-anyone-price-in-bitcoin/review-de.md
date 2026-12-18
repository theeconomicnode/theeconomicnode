# Translation review: /de/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `cd2ddbae2294a71255751ee08a93d1fc80e9ce84d9a0f295c3168655925ddbc9`; 38163 tokens in, 14554 out; about $0.11.

## Verdict

Only after the fixes below. The German title asks about reckoning in Bitcoin rather than setting prices in it, and several results describe amounts as having been rounded when the test only checks whether their recorded values are exact multiples. The aggregation across days, percentage-point units, and audit disclosures also need to be made explicit where the current wording changes what a reader would understand.

## Findings

- **F1** (major, segment 1): “Rechnet jemand in Bitcoin?” asks whether anyone reckons in Bitcoin, not whether anyone sets prices in Bitcoin.  
  Proposed fix: Setzt jemand Preise in Bitcoin fest?
- **F2** (major, segment 4): “Rechnet jemand in Bitcoin?” repeats the title’s shift from setting prices to reckoning.  
  Proposed fix: Setzt jemand Preise in Bitcoin fest?
- **F3** (major, segment 8): “In den runden Haupteinheiten von Bitcoin” sounds as if Bitcoin has several principal denominations, rather than referring to the units used to classify recorded amounts as round.  
  Proposed fix: <b>Kleine im Bitcoin-Netzwerk erfasste Beträge sind heute häufiger in Dollar rund als nach dem maßgeblichen Bitcoin-Rundungsraster, vor allem weil runde Bitcoin-Beträge deutlich seltener geworden sind.</b>
- **F4** (major, segment 11): “Der auf 1.000 sats rund ist” is unclear about exact multiples, and “Der Dollaranteil” can sound like the share denominated in dollars rather than the share classified as round in dollars.  
  Proposed fix: Unter den erfassten kleinen Beträgen (unter 100 $) in einfachen Transaktionen lag der Anteil der exakten Vielfachen von 1.000 sats (ein sat ist ein Hundertmillionstel Bitcoin) 2015–19 im Durchschnitt bei 21,5 % und 2022–26 bei 6,7 %. Der Anteil der in Dollar runden Beträge lag je nach Jahr zwischen 1,7 % und 5,1 % und war im Durchschnitt etwas höher als 2015–19.
- **F5** (critical, segment 12): “Bis hinunter zu 1.000 sats gezählt” can be read as lowering the minimum eligible amount. The 5.6% instead uses the finer exact-multiple rule on the same amounts.  
  Proposed fix: <b>Kleine Beträge im Jahr 2025:</b> 3,9 % waren in Dollar rund und 2,0 % waren exakte Vielfache von 10.000 sats. Zählt man exakte Vielfache von 1.000 sats, waren 5,6 % in Bitcoin rund.
- **F6** (critical, segment 18): “Auf 1.000 sats gerundeter Beträge” and “auf 10.000 sats gerundeter Beträge” imply that amounts were rounded. The lines show shares whose recorded amounts are already exact multiples.  
  Proposed fix: Der Anteil der Beträge, die exakte Vielfache von 1.000 sats sind, fällt von 37 % im Jahr 2014 auf 2,5 % im Jahr 2026. Der Anteil der exakten Vielfachen von 10.000 sats fällt von 31 % auf 0,9 %.
- **F7** (major, segment 26): “Nach Größe zum Tagesschluss” does not make clear that the closing price is used to determine the size class; it can read as if output size itself were measured at the end of the day.  
  Proposed fix: Anteil der Outputs in einfachen Transaktionen, die 2025 in der jeweiligen Währung rund waren, nach Größenklasse auf Basis des jeweiligen Tagesschlusskurses
- **F8** (critical, segment 27): “Auf 10.000 sats gerundet” describes a rounding operation instead of the exact-multiple criterion represented by the orange bar.  
  Proposed fix: Der kräftig orangefarbene Balken steht für exakte Vielfache von 10.000 sats; der hellere Balken berücksichtigt auch exakte Vielfache von 1.000 sats. Nur bei Beträgen unter 100 $ ist der Anteil der in Dollar runden Beträge höher als der Anteil der exakten Vielfachen von 10.000 sats.
- **F9** (critical, segment 31): “13 Punkte”, “weniger als 1”, “2,3 Punkte” and “minus 0,7” leave the units unspecified. These are differences between percentage shares, not relative percent changes.  
  Proposed fix: Zwischen 2015–19 und 2022–26 sank der Anteil der exakten Vielfachen von 10.000 sats um etwa 13 Prozentpunkte, während der Anteil der in Dollar runden Beträge um weniger als 1 Prozentpunkt stieg. Beim letzten Schritt von 2024 auf 2025 änderten sich beide Anteile: Der Dollaranteil stieg um 2,3 Prozentpunkte, der Bitcoin-Anteil sank um 0,7 Prozentpunkte.
- **F10** (major, segment 34): “Auseinanderdriften” says the two measures are moving apart. The English says their movement could have mechanical rather than behavioral causes, without specifying that the gap must widen.  
  Proposed fix: Die beiden Maße könnten sich aber aus mechanischen Gründen verändern und nicht, weil sich das Verhalten geändert hat. Zwei Mechanismen sind am wichtigsten.
- **F11** (critical, segment 37): “Könnten beides unterscheiden” weakens “would tell these apart”; “wird … wiederholt” then turns the instruction for the first check into a statement about what is being done.  
  Proposed fix: Mit zwei Prüfungen ließen sich die beiden Mechanismen auseinanderhalten. Um die Erkennung zu prüfen, wiederholt man den Vergleich an ruhigen Tagen, an denen sich der Preis weniger bewegt und weniger in Dollar runde Beträge übersehen werden (weniger, aber nicht gar keine).
- **F12** (critical, segment 58): “Runden bestimmt weder Preise” can mean that rounding does not set prices. The limitation is that the observed roundness cannot identify prices, anyone’s unit of thought, or a stage of monetary development.  
  Proposed fix: Diese Vorstellung lässt sich mit der Studie nicht prüfen: An runden Beträgen lässt sich weder erkennen, ob es sich um Preise handelt, noch in welcher Währung jemand denkt oder in welcher Entwicklungsstufe sich das Geld befindet.
- **F13** (critical, segment 59): “Ausgepreist werden” is ambiguous in financial German and obscures the explicit limitation about setting prices in either currency.  
  Proposed fix: <b>Keines der Ergebnisse zeigt, dass Preise für Waren oder Dienstleistungen in Dollar oder in Bitcoin festgelegt werden.</b>
- **F14** (major, segment 63): “Ein runder Betrag … könnte jemand sein … oder eine Wallet” confuses the amount with its possible origin. “Ausschüttungen” suggests distributions such as dividends rather than ordinary payouts.  
  Proposed fix: <b>Bitcoin kaufen oder einen Preis zahlen?</b> Ein runder Betrag von 50 $ könnte auf einen Bitcoin-Kauf im Wert von 50 $ oder auf die Betragseingabe in Dollar in einer Wallet zurückgehen, statt einen Preis von 50 $ darzustellen. Die Verfahren von Diensten können beide Anteile beeinflussen, ohne dass sich die Preisfestsetzung ändert: etwa Abhebungen bei Börsen und Auszahlungen, Wallet-Voreinstellungen, Gebührenabzug und die Auswahl der Coins.
- **F15** (critical, segment 65): “An allen Tagen liegen Dollar seit 2025 in jedem Jahr vorn” can assert a lead on each individual day. The comparison is annual, with all days pooled.  
  Proposed fix: <b>Wann übernahm das Dollar-Maß die Führung?</b> In der Auswertung über alle Tage hinweg liegt das Dollar-Maß seit 2025 in jedem Jahr vorn (2026 nur teilweise erfasst); es lag auch 2021 und 2022 vorn.
- **F16** (critical, segment 66): “An allen Tagen und an ruhigen Tagen” can be read as a day-by-day claim. The chart compares annual results for two sets of days.  
  Proposed fix: Seit 2025 liegt das Dollar-Maß in der Jahresauswertung vorn – sowohl über alle Tage hinweg als auch bei Beschränkung auf ruhige Tage
- **F17** (critical, segment 67): After defining the first share for small outputs in simple transactions, “minus Anteil der Outputs” can be read as switching the denominator for the second share to all outputs.  
  Proposed fix: Anteil der kleinen Outputs (unter 100 $) in einfachen Transaktionen, die in Dollar rund sind (zufallsbereinigt), abzüglich des Anteils derselben Gruppe, der auf exakte Vielfache von 10.000 sats entfällt; in Prozentpunkten, 2018–2026
- **F18** (major, segment 70): “Der zweite Balken je Jahr zählt nur ruhige Tage” says the bar counts days. It shows the difference between shares of outputs, using only outputs from calm days.  
  Proposed fix: Der zweite Balken für jedes Jahr berücksichtigt nur Outputs von ruhigen Tagen.
- **F19** (critical, segment 73): “Jeder Output oberhalb des Niveaus von 2022” can refer to output value. The assumption applies to outputs above the 2022 level in the count of small outputs.  
  Proposed fix: Nimmt man für alle kleinen Outputs, die über die Anzahl von 2022 hinausgehen, an, dass ihre Beträge nicht in Bitcoin rund sind, bleibt der Rückgang bestehen: 21,5 % in 2015–19 gegenüber 8,7 % in 2022–26.
- **F20** (major, segment 76): “Was gegen Bitcoin als Recheneinheit sprach” drops “becoming”: the earlier result pointed against a development, not simply against Bitcoin’s status as a unit of account.  
  Proposed fix: was dagegen sprach, dass sich Bitcoin zu einer Recheneinheit entwickelt
- **F21** (critical, segment 86): “Kleine einfache Outputs” assigns the classification to the outputs rather than their transactions; “auf 10.000 sats gerundet” implies an operation. “Beträge auf 1.000 sats” also leaves the finer rule unclear.  
  Proposed fix: 2025 waren 2,0 % der kleinen Outputs in einfachen Transaktionen exakte Vielfache von 10.000 sats, gegenüber 3,9 %, die in Dollar rund waren. Zählt man exakte Vielfache von 1.000 sats, liegt der Bitcoin-Anteil bei 5,6 %, gegenüber etwa 21 % in 2015–19.
- **F22** (major, segment 94): “Großen einfachen Outputs” makes “simple” a property of the output rather than of the transaction it belongs to.  
  Proposed fix: Etwa 11 % der großen Outputs in einfachen Transaktionen sind exakte Vielfache von 10.000 sats, etwa 0,25 oder 1,5 BTC, gegenüber 0,4 %, die in Dollar rund sind.
- **F23** (major, segment 101): “Jeder Befund … erneut ausgeführt” suggests that the finding itself is executed. The underlying calculation is what gets rerun.  
  Proposed fix: <b>Sehen Sie, wie wir forschen.</b> <a href="/methods/">Unsere Methoden: Wie wir jeden Befund testen, die zugrunde liegende Berechnung wiederholen und den Befund prüfen.</a>
- **F24** (critical, segment 111): “Outputs des zweiten Scans” can be mistaken for Bitcoin transaction outputs rather than the scan’s generated output. “Er bleibt niedrig” also replaces the robustness of the decline with a claim about the level being low.  
  Proposed fix: Die Vorhersagen wurden eingefroren und mit einem Zeitstempel versehen, bevor die Ergebnisdateien des zweiten Scans geöffnet wurden, und in einem einzigen Lauf getestet. […] Der Rückgang bleibt bestehen, wenn die Spam-Monate von 2015 ausgeschlossen werden oder der Zeitraum 2016 beginnt (beides präregistriert), und auch bei der explorativen Sensitivitätsprüfung, die den Nenner für Token-Outputs variiert.
- **F25** (critical, segment 113): “Bevor die Outputs des zweiten Scans geöffnet wurden” obscures what was unopened at the time of the timestamp: the scan’s generated output, not the transaction outputs on the blockchain.  
  Proposed fix: bevor die Ergebnisdateien des zweiten Scans geöffnet wurden
- **F26** (critical, segment 115): “Outputs des zweiten Scans” again makes the timing disclosure sound as if it refers to transaction outputs rather than the scan’s generated output.  
  Proposed fix: bevor die Ergebnisdateien des zweiten Scans geöffnet wurden
- **F27** (critical, segment 117): “Sank von 2015–19 bis 2022–26” sounds like a decline over a continuous span. The result compares the shares for two specified periods.  
  Proposed fix: Der Anteil der exakten Vielfachen von 1.000 sats war 2022–26 niedriger als 2015–19. Das gilt auch ohne die Spam-Monate von 2015 und bei einem Vergleichsbeginn im Jahr 2016.
- **F28** (major, segment 119): “Der Hauptüberholvorgang” is opaque, and “der feinere Bitcoin-Test aber nicht” can suggest that the test itself was not validated rather than that the prediction did not hold at the finer level.  
  Proposed fix: <b>Warum „enger“:</b> Die Ergebnistabelle des Protokolls verwendet diese Bezeichnung, wenn sich der Führungswechsel im Hauptvergleich und der Rückgang bestätigen, nicht aber die Vorhersage für die feinere Bitcoin-Rundungsstufe.
- **F29** (critical, segment 120): “2023–24 lagen gleichauf” can report equal shares. In this study, “tied” means the interval for the difference includes zero, not that the estimates are equal.  
  Proposed fix: Bei einfachen Transaktionen an ruhigen Tagen lag das Dollar-Maß auch 2020–22 vorn; für 2023–24 ließ sich kein eindeutiger Vorsprung feststellen.
- **F30** (critical, segment 122): “Bestätigen … oder widerlegen” changes the criteria for a status change: replication is more specific than confirmation, and contradiction need not amount to refutation.  
  Proposed fix: Der Status ändert sich nur, wenn spätere Belege einen Befund reproduzieren, einschränken oder ihm widersprechen; dieser Bericht wird nie umgeschrieben.
- **F31** (critical, segment 123): F1 says “auf 10.000 sats gerundet”, making an observed exact multiple sound like a value produced by rounding.  
  Proposed fix: und 2,0 % waren exakte Vielfache von 10.000 sats.
- **F32** (critical, segment 124): “Bis hinab zu 1.000 sats gezählt” can be read as a lower cutoff for eligible outputs. The finding changes the exact-multiple rule, not the population.  
  Proposed fix: Legt man exakte Vielfache von 1.000 sats zugrunde, waren 5,6 % derselben Outputs in Bitcoin rund; auf dieser feineren Stufe liegt der Bitcoin-Anteil also weiterhin vorn.
- **F33** (critical, segment 125): “Kleinen einfachen Outputs, die auf 1.000 sats gerundet sind” puts the shape classification on outputs and presents the observed exact multiples as the result of rounding.  
  Proposed fix: Bei kleinen Outputs in einfachen Transaktionen lag der Anteil der exakten Vielfachen von 1.000 sats 2015–19 im Mittel bei 21,5 % und 2022–26 bei 6,7 %.
- **F34** (critical, segment 127): F4 says “auf 10.000 sats gerundet”, rather than reporting exact multiples of 10,000 sats.  
  Proposed fix: Unter den großen Outputs (über 10.000 $) in einfachen Transaktionen waren 2025 10,9 % exakte Vielfache von 10.000 sats, gegenüber 0,4 %, die in Dollar rund waren.
- **F35** (critical, segment 128): “Erstmals 2025 … an allen Tagen” can mean the first-ever or a daily lead, even though the sentence lists earlier leads. The rule defined elsewhere dates the lasting annual lead. “Lagen gleichauf” can also imply numerical equality.  
  Proposed fix: Der dauerhafte Vorsprung des Dollar-Maßes beginnt 2025, sowohl in der Auswertung über alle Tage hinweg als auch bei Beschränkung auf ruhige Tage. Bei den ruhigen Tagen lag das Dollar-Maß auch 2020–22 vorn; für 2023–24 ließ sich kein eindeutiger Vorsprung feststellen.
- **F36** (critical, segment 129): “Runden auf 10.000 sats” and “Runden auf 1.000 sats” describe rounding to a value rather than comparing the shares of recorded exact multiples.  
  Proposed fix: Der Anteil der in Dollar runden Beträge ist höher als der Anteil der exakten Vielfachen von 10.000 sats, nicht aber höher als der Anteil der exakten Vielfachen von 1.000 sats.
- **F37** (critical, segment 142): “Die etwa doppelt so breit sind” can be read as saying that each background band is about twice as wide as the near band. The half-share correction uses the width of the bands taken together.  
  Proposed fix: Der ausgewiesene Anteil ist der Anteil im Nahband abzüglich der Hälfte des Anteils in den Bändern in 3–5 % Abstand, die zusammen etwa doppelt so breit sind wie das Nahband.
- **F38** (critical, segment 146): “Derselben … Größe” can be read as requiring the same exact amount. The denominator is the group in the same size class, transaction shape, and year.  
  Proposed fix: Anzahl geteilt durch die Gesamtzahl der erfassten Outputs derselben Transaktionsform und Größenklasse im selben Jahr
- **F39** (major, segment 150): “Die Dollar-Menge ist eng” obscures that the set of dollar values that can qualify as round is restricted, not that dollar volume is limited.  
  Proposed fix: Die Auswahl der Dollarbeträge, die als rund gelten, ist begrenzt (30 $, 40 $ und 75 $ zählen nicht), während jedes Vielfache von 10.000 sats zählt.
- **F40** (critical, segment 151): “X $ kaufen” sounds like buying dollars, and “ohne jeden Preis” can sound like the transaction was free. The point is that buying bitcoin for a specified dollar amount can generate a round output without recording a price. “Verdrängt” also adds forced displacement to the migration hypothesis.  
  Proposed fix: Gebührendruck und Lightning könnten dazu geführt haben, dass Nutzer, die in sats rechnen, ihre Aktivität von der Blockchain weg verlagert haben. Wallets mit Fiat-Eingabe und Abhebungen nach dem Muster „Bitcoin im Wert von X $ kaufen“ erzeugen in Dollar runde Outputs, ohne dass der runde Betrag einen Preis darstellt.
- **F41** (critical, segment 152): “Gleichmäßige Zufallskorrektur” does not say that the correction assumes a uniform distribution. “0,03 Punkte” omits the unit of the remaining gap.  
  Proposed fix: Die Zufallskorrektur für sats nach dem Protokoll, die von einer Gleichverteilung ausgeht (Abzug eines Zufallsanteils von 0,01 % bei 10.000 sats und 0,1 % bei 1.000 sats), kehrt kein Ergebnis um, verringert aber 2026 den Vorsprung des Bitcoin-Anteils auf der 1.000-sats-Stufe gegenüber dem Dollaranteil auf 0,03 Prozentpunkte.
- **F42** (critical, segment 155): “Um etwa 0,1 Punkte” does not specify that the reduction in the annual share is in percentage points.  
  Proposed fix: Die Verwendung des exakten Verhältnisses senkt den Dollaranteil in jedem Jahr um etwa 0,1 Prozentpunkte (2025: von 3,94 % auf 3,82 %) und ändert weder einen Test noch die Rangfolge.
- **F43** (critical, segment 156): “Die Intervalle der ruhigen Tage ziehen Tage neu” is not intelligible as a description of the uncertainty calculation. Days are the resampling unit used to construct the intervals.  
  Proposed fix: Die Intervalle für die Auswertung an ruhigen Tagen beruhen auf einem Bootstrap mit ganzen Tagen als Ziehungseinheit.
- **F44** (major, segment 157): “Zufallsbändern von 3–5 %” can refer to the bands’ widths rather than their distance from a round amount, and “nah minus die Hälfte des Hintergrunds” leaves the quantities in the subtraction unclear.  
  Proposed fix: <b>Unbereinigte Dollaranteile.</b> Kleine Outputs in einfachen Transaktionen: der Anteil innerhalb von ±1 % eines runden Dollarbetrags, der Anteil in den Zufallsbändern in 3–5 % Abstand davon und der auf dieser Seite verwendete Nettoanteil (Anteil im Nahband abzüglich der Hälfte des Anteils in den Zufallsbändern).
- **F45** (critical, segment 163): “Was wir getestet haben, bevor wir hinsahen” reads as though the tests themselves were run before the authors looked. The section documents what they specified in advance.  
  Proposed fix: Welche Tests wir vor Sichtung der Ergebnisse festgelegt haben
- **F46** (critical, segment 164): “Outputs des zweiten Scans” makes a key part of the timestamp disclosure ambiguous by using the study’s term for transaction outputs where the source refers to generated scan output.  
  Proposed fix: bevor die Ergebnisdateien des zweiten Scans geöffnet wurden
- **F47** (major, segment 172): “Kleine einfache Outputs” obscures T2’s population: small outputs in transactions classified as simple.  
  Proposed fix: Kleine Outputs in einfachen Transaktionen: Dollar-Maß 2025 und 2026 vor dem Bitcoin-Maß für exakte Vielfache von 10.000 sats
- **F48** (major, segment 184): “Ohne die … Monate von 2015 und ab 2016” can be read as one combined condition, or as saying the result holds from 2016 onward. A1 repeats the comparison under two separate changes.  
  Proposed fix: T5 bestätigt sich auch, wenn die Glücksspiel- und Spam-Monate von 2015 ausgeschlossen werden, und auch, wenn der Vergleich erst 2016 beginnt
- **F49** (major, segment 187): “Große einfache Outputs” makes the shape classification sound like a property of outputs. T6 uses large outputs from simple transactions.  
  Proposed fix: Große Outputs in einfachen Transaktionen: Bitcoin-Maß vor Dollar-Maß
- **F50** (critical, segment 191): “2025 an allen Tagen” can make C1 sound like a finding for every individual day, rather than the same crossover year in three aggregate comparisons.  
  Proposed fix: Klasse C1: 2025 in der Auswertung über alle Tage hinweg, bei Beschränkung auf ruhige Tage und bei Beschränkung auf sehr ruhige Tage
- **F51** (critical, segment 192): “Ab 10.000 sats gezählt” suggests a minimum eligible value rather than an exact-multiple grid. “In Dollar ausgepreist” also obscures the limitation about prices being set in dollars.  
  Proposed fix: Der Vorsprung des Dollar-Maßes gilt nur, wenn für die Bitcoin-Rundung ein Raster von 10.000 sats oder gröber verwendet wird; das Ergebnis bei 1.000 sats steht neben der Hauptzahl, und der Rückgang bleibt bestehen. Keines der Ergebnisse zeigt, dass Preise für Waren oder Dienstleistungen in Dollar festgelegt werden.
- **F52** (critical, segment 194): “Zehn Daten aus 2014” does not clearly say that ten calendar days are missing. “Etwa 28 Punkte” omits the percentage-point unit. The wording about years lying outside the range also obscures that the flag uses the ratio of the two shares.  
  Proposed fix: Die Tabelle wiederholt den Vergleich kleiner Outputs in einfachen Transaktionen nur für ruhige Tage, für jedes Jahr ab dem ersten vollständigen Kraken-Jahr (2014; in der Kraken-Datei fehlen für 2014 zehn Tage. 2014 liegt das Bitcoin-Maß um etwa 28 Prozentpunkte vorn und kann das Jahr des Führungswechsels daher nicht beeinflussen). […] Die in der Änderung vorgesehene Warnung zur Zusammensetzung würde ausgelöst, wenn das Verhältnis für mehr als ein Drittel der Jahre außerhalb von 0,8–1,25 läge. Das trifft auf kein Jahr zu.
- **F53** (critical, segment 198): “Auf 10.000 sats gerundet” mislabels the table column as an operation that changed amounts, rather than the exact-multiple measure.  
  Proposed fix: Exakte Vielfache von 10.000 sats
- **F54** (critical, segment 199): “Punkte” does not give the unit of the difference between the two percentage shares.  
  Proposed fix: 95-%-Intervall für die Differenz zwischen Dollar- und Bitcoin-Anteil (Prozentpunkte)
- **F55** (critical, segment 242): “An allen Tagen” can be read as a per-day finding, and “Jahre mit Gleichstand” can be read as equality despite the defined interval-based rule.  
  Proposed fix: Nach der eingefrorenen Regel liegt das Dollar-Maß ab 2025 in jedem Jahr vorn, sowohl bei Beschränkung auf ruhige Tage als auch in der Auswertung über alle Tage hinweg. […] In der Auswertung nur ruhiger Tage lag das Dollar-Maß 2020 vorn; in der Auswertung über alle Tage hinweg lag für 2020 das Bitcoin-Maß vorn. Und gerade für die beiden Jahre ohne eindeutigen Vorsprung, 2023–24, vermuten wir eine Verzerrung.
- **F56** (critical, segment 243): “Festgelegt und protokolliert” loses that the choice was committed in the code before the run. “An allen Tagen” also leaves it unclear that the reported shares are for the pooled annual comparison.  
  Proposed fix: Diese Wahl war vor dem Lauf bereits im eingecheckten Code festgehalten und protokolliert, steht aber nicht im eingefrorenen Text. Beide Auswertungen ergeben 2025 und Klasse C1. Fasst man alle Formen außer Zusammenführungen zusammen, liegt das Dollar-Maß ab 2025 erstmals durchgehend jährlich vorn, sowohl in der Auswertung über alle Tage hinweg (3,66 % gegenüber 2,34 %) als auch bei Beschränkung auf ruhige Tage (4,74 % gegenüber 2,30 %); die Warnung zur Zusammensetzung wird nicht ausgelöst.
- **F57** (critical, segment 245): “Die auf 1.000 sats gerundet sind” incorrectly describes a transformation in the definition of the share used throughout the sensitivity table.  
  Proposed fix: Jede Zeile vergleicht den Anteil der kleinen Outputs, deren Beträge exakte Vielfache von 1.000 sats sind, in einem frühen Zeitraum mit demselben Anteil in 2022–26.
- **F58** (major, segment 256): “Kleine einfache Outputs” leaves the population unclear: the cap applies to small outputs from simple transactions.  
  Proposed fix: Die Zahl der kleinen Outputs in einfachen Transaktionen wird 2022–26 auf das Niveau von 2022 begrenzt (60,0 Millionen pro Jahr, für 2026 anteilig auf 343 Tage umgerechnet).
- **F59** (major, segment 261): Both uses of “Outputs” can make the review sound as if it inspected raw transaction outputs line by line. Here the objects of review are the generated results.  
  Proposed fix: Bei der technischen Artefaktprüfung wurden die Ergebnisdateien Zeile für Zeile durchgesehen. Anschließend glich ein separates KI-Red-Team den Seitenentwurf mit dem Protokoll, dem Code und den Ergebnisdateien ab.
- **F60** (major, segment 264): “Nächste frühere Arbeit” suggests sequence rather than relevance. “Bis auf den vollen Satoshi geschrieben” suggests rounding to a whole satoshi rather than recording an amount to the full satoshi precision.  
  Proposed fix: <b>Die methodisch nächstliegende frühere Arbeit.</b> […] Der Anteil der Beträge, die bis zur letzten satoshi-Stelle ausgeschrieben waren, stieg von etwa 40 % im Jahr 2012 auf über 70 % in den letzten Jahren (60,1 % über alle Jahre).
- **F61** (critical, segment 266): “75 % des realen Volumens” can be read as 75% of inflation-adjusted volume. The denominator is the economically meaningful volume identified in the cited study.  
  Proposed fix: und dass etwa 75 % des wirtschaftlich relevanten Volumens mit Börsen oder ähnlichen Intermediären verbunden sind.
- **F62** (critical, segment 267): “Verschwinden runder Bitcoin-Beträge” strengthens “fading” into disappearance. The same passage’s “an allen Tagen” also makes an annual aggregate result sound daily.  
  Proposed fix: Bei kleinen Outputs in einfachen Transaktionen liegt der zufallsbereinigte Anteil der in Dollar runden Beträge 2025 und im bisher erfassten Teil von 2026 über dem Anteil der exakten Vielfachen von 10.000 sats, sowohl in der Auswertung über alle Tage hinweg als auch bei Beschränkung auf ruhige Tage, nicht aber über dem Anteil der exakten Vielfachen von 1.000 sats. Der größte Teil der langfristigen Veränderung erklärt sich dadurch, dass runde Bitcoin-Beträge seltener wurden. Diesen Rückgang hatte <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> bereits auf der Bitcoin-Seite beobachtet.
- **F63** (major, segment 279): “Vorhersagen haben sich bestätigt, enger” leaves the qualifier syntactically detached. The qualification applies to which predictions held, separately from the name of the protocol class.  
  Proposed fix: Erledigt (10. Dezember 2026): Die Vorhersagen haben sich in engerer Form bestätigt (Protokollklasse „bestätigt, enger“)
- **F64** (major, segment 282): “Festgelegtem Code und festgelegten Daten” conveys prior selection but omits the reproducibility detail that specific versions of both were pinned for the rerun.  
  Proposed fix: Separater erneuter Durchlauf beider Auswertungen mit den festgeschriebenen Versionen des Codes und der Daten durch unsere eigenen KI-Agenten (nicht unabhängig)
- **F65** (major, segment 290): “Herausforderer und Änderung” reads as a person and a change. In this audit label, the words denote the critical challenge and the editorial work, although the English does not specify whether they are roles or phases.  
  Proposed fix: Externe KI-Prüfung, Runde 2 (kritische Gegenprüfung und Redaktion)
- **F66** (major, segment 296): “Auf dieser Seite gehostet” says the materials are hosted on this page. The English says they are hosted on this website, and links to a separate materials page.  
  Proposed fix: Alles Folgende steht in den <a href="/research/does-anyone-price-in-bitcoin/materials/">Forschungsmaterialien der Studie</a>, die auf dieser Website bereitgestellt werden.
- **F67** (major, segment 298): “In den … Outputs” suggests that tables and charts are in transaction outputs rather than in the generated results. “Eine Prüfung der Änderung” says the amendment was checked, rather than that a check came from the amendment.  
  Proposed fix: <b>Code (MIT):</b> <a href="/research/does-anyone-price-in-bitcoin/materials/#code">beide eingefrorenen Testskripte</a> und das Skript zur Reproduktion, das die eingefrorenen Tests mit der Tagestabelle erneut ausführt und alle Tabellen und Diagramme in den <a href="/research/does-anyone-price-in-bitcoin/materials/#outputs">Ergebnisdateien</a> neu erstellt. Unsere Prüfungen führen es bei jeder Änderung erneut aus und vergleichen das Ergebnis Byte für Byte. Jede Zahl auf dieser Seite geht auf einen eingefrorenen Test, eine in der Änderung festgelegte Prüfung oder eine gekennzeichnete explorative Berechnung zurück.
- **F68** (major, segment 322): “Die Forschungsmaterialien werden auf dieser Seite gehostet” changes the hosting location from the website to the study page itself.  
  Proposed fix: die Forschungsmaterialien werden auf dieser Website bereitgestellt
- **F69** (major, segment 350): “Zitat korrigiert” says a quotation was corrected. The change is to the bibliographic attribution, not to quoted text.  
  Proposed fix: Quellenangabe korrigiert:
- **F70** (major, segment 354): “Jede gelesene Quelle sagt nun auch” attributes the comparison to the cited works themselves. The revision added a statement alongside each source on this site.  
  Proposed fix: Zu jeder gelesenen Quelle steht nun auch, wie das Ergebnis dieser Studie zu ihr in Beziehung steht (Veröffentlichungsprüfung 29, angezeigt im Forschungsindex).
- **F71** (major, segment 355): “In ihren Outputs” can be mistaken for transaction outputs. The revision note refers to the study’s published generated output.  
  Proposed fix: Die Tabelle gibt Ergebnisse erneut wieder, die bereits auf dieser Seite oder in den Ergebnisdateien der Studie veröffentlicht wurden.

## Could not verify

- Segment 8: “bitcoin’s main round units” does not name the grid in the summary itself. The proposed wording uses the main-grid reading supported by the later distinction between the 10,000-sat headline comparison and the 1,000-sat comparison.
- Segment 128: The English “first lead” is ambiguous in isolation because the same sentence identifies earlier leads. The proposed wording follows the lasting-lead rule defined in segments 65 and 242.
- Segment 290: The supplied text does not identify whether “challenger and edit” names reviewers, roles, or phases of the second review.
