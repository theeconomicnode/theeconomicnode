# Translation review: /de/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3bfc37d6b23a55386d6f7434a09336a182b50fa88295ea9cc1f3a9a14e19369e`; 13968 tokens in, 6294 out; about $0.09.

Segments reviewed this round: [13, 33, 40, 83, 137, 182, 243, 263, 299, 308] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The supplied German text should not be published as a labelled translation until the scope of the result in segment 182 and the limitation in segment 308 are clear. Several other passages need to say more precisely what was counted or compared.

## Findings

- **F1** (major, segment 137): “Anteil bei 1.000 sats” can be read as the share of outputs worth exactly 1,000 sats rather than the share of amounts that are exact multiples of 1,000 sats. “Dollar-Anteil” also leaves the comparison implicit: the lead is over the adjusted share of amounts that are round in dollars.  
  Proposed fix: Die im Protokoll vorgesehene Zufallskorrektur für die Rundung in sats (unter Annahme einer Gleichverteilung: Abzug von 0,01 % beim Raster von 10.000 sats und von 0,1 % beim Raster von 1.000 sats) kehrt kein Ergebnis um. Sie verkleinert aber 2026 den Vorsprung des Anteils der exakten Vielfachen von 1.000 sats gegenüber dem bereinigten Anteil der in Dollar runden Beträge auf 0,03 Prozentpunkte. Diesen Abstand halten wir nicht für praktisch bedeutsam.
- **F2** (critical, segment 182): “Das Ergebnis bei 1.000 sats steht neben der Überschrift. Der Rückgang bleibt bestehen.” makes both clauses independent assertions. In the English, both can fall under “only when.” The German should not rule out that reading without confirming the authors’ intended scope.  
  Proposed fix: If all three clauses are conditions: “Der Vorsprung beim Anteil der in Dollar runden Beträge besteht nur, wenn für das Runden in Bitcoin ein Raster von 10.000 sats oder gröber zugrunde gelegt wird, das Ergebnis bei 1.000 sats neben der Überschrift genannt wird und der Rückgang bestehen bleibt.”
- **F3** (major, segment 243): In “Es ist auch 2025 an sehr ruhigen Tagen,” the pronoun does not clearly refer back to the year from which the dollar-round share stays ahead. “Spanne innerhalb von 2 %” also obscures that 2% is the maximum daily range for this group.  
  Proposed fix: Auch bei Auswertung der sehr ruhigen Tage (Tagesspanne von höchstens 2 %) ist 2025 das Jahr, ab dem der Anteil der in Dollar runden Beträge durchgehend vorn liegt. In dieser Gruppe gibt es für 2021 zu wenige Tage für eine Beurteilung; 2023 liegt der Anteil der in Dollar runden Beträge vorn.
- **F4** (major, segment 263): “Outputs mit ganzen Bitcoin-Beträgen” can mean outputs containing a full amount expressed in bitcoin. The 10% and 0.6% refer specifically to outputs whose amounts are integer multiples of one bitcoin.  
  Proposed fix: … und der Anteil der Outputs mit Beträgen in ganzen Bitcoin sank von etwa 10 % im Jahr 2012 auf etwa 0,6 % ab 2019.
- **F5** (major, segment 263): “Noch immer ein wenig Fantasie” can describe a degree of imagination rather than convey the cited authors’ judgment that bitcoin’s status as a unit of account was still to some extent unreal.  
  Proposed fix: … und kam zu dem Schluss, der Status als Recheneinheit sei „noch immer bis zu einem gewissen Grad eine Fantasievorstellung“.
- **F6** (major, segment 299): “Blau ist rund in Dollar” does not plainly say what the blue bars show. In the comparison that follows, “Anteil bei 10.000 sats” can also be read as a share for amounts of exactly 10,000 sats rather than for multiples of that step.  
  Proposed fix: Der blaue Balken zeigt den Anteil der in Dollar runden Beträge. Der vollflächig orangefarbene Balken zeigt den Anteil der Beträge, die exakte Vielfache von 10.000 sats sind; der hellere Balken zählt auch Vielfache von 1.000 sats. Nur bei Beträgen unter 100 $ ist der Anteil der in Dollar runden Beträge höher als der Anteil der exakten Vielfachen von 10.000 sats.
- **F7** (critical, segment 308): “Aus keinem der beiden Anteile” makes “Neither” refer specifically to the two shares. The English can instead refer to the two preceding observations: the ten-year change and the final 2024–25 step. Restricting the limitation to the shares leaves unclear whether either comparison explains why a share changed.  
  Proposed fix: Aus beidem geht nicht hervor, warum sich ein Anteil verändert hat.
- **F1@r3** (major, segment 2): “Vorhersagen … getestet an jedem Block” makes the standalone description sound as though the predictions were tested separately on each block. The English gives the coverage of the test and says when the predictions were frozen.  
  Proposed fix: Der Test umfasste alle Blöcke seit 2010 und verwendete Vorhersagen, die eingefroren worden waren, bevor die Daten geöffnet wurden.
- **F6@r3** (major, segment 87): “Netto-Dollar-Anteil” does not identify the measured share as the share of amounts round in dollars after subtracting the share expected by chance.  
  Proposed fix: <b>Hat sich bestätigt (vorab festgelegte Prüfung):</b> Unter den kleinen Outputs in einfachen Transaktionen liegt der um den zufällig zu erwartenden Anteil bereinigte Anteil der in Dollar runden Beträge 2025 und 2026 über dem Anteil der exakten Vielfachen von 10.000 sats.
- **F7@r3** (major, segment 107): “Wann gingen die Dollar in Führung?” can sound like a question about the currency’s performance, and “2023–24 waren zu knapp, um zu entscheiden” does not say that the two shares were too close to call.  
  Proposed fix: <b>Seit wann war der Anteil der in Dollar runden Beträge höher?</b> Bei Auswertung aller Tage liegt dieser Anteil in jedem Jahr seit 2025 vorn (2026 nur bis zum Stichtag); er lag auch 2021 und 2022 vorn. Bei Auswertung nur der ruhigen Tage lag er auch 2020–22 vorn. Für 2023–24 lagen die Anteile zu dicht beieinander, um einen Vorsprung festzustellen.
- **F11@r3** (major, segment 244): “Alle Formen zusammen”, “einfache Transaktionen als primäre” and “beide ausgeführten Gruppen” obscure which group the amendment specified and which two groups the code actually analyzed. That distinction is the disclosed deviation.  
  Proposed fix: <b>Population und Regeln:</b> Die Änderung legt für die Auswertung der ruhigen Tage alle Transaktionsformen zusammen als Grundgesamtheit fest (Outputs unter 100 $); die Aufschlüsselung nach Transaktionsform ist nachrangig. Unser Code wertete als Hauptgruppe nur einfache Transaktionen aus und als zweite Gruppe alle Transaktionsformen außer Zusammenführungen. Ein Ergebnis für alle vier Transaktionsformen zusammen wurde nicht berechnet. […] Das sind offengelegte Abweichungen; die Auswertung ergibt für beide tatsächlich untersuchten Gruppen 2025 und Klasse C1.
- **F13@r3** (major, segment 266): “Netto-Dollar-Anteil” hides the rounding criterion, and “Anteil bei 10.000 sats” can be read as the share of outputs worth exactly 10.000 sats rather than the share whose amounts are multiples of that step.  
  Proposed fix: Bei kleinen Outputs in einfachen Transaktionen lag der um den zufällig zu erwartenden Anteil bereinigte Anteil der in Dollar runden Beträge 2025 und im bislang erfassten Teil von 2026 über dem Anteil der exakten Vielfachen von 10.000 sats. Das gilt bei Auswertung aller Tage ebenso wie bei Auswertung nur der ruhigen Tage; für ruhige Tage wurde nur das Raster von 10.000 sats geprüft. Der bereinigte Anteil lag jedoch nicht über dem Anteil der exakten Vielfachen von 1.000 sats.
- **F14@r3** (major, segment 297): In “Outputs mit <dfn>Inskriptionen</dfn> (kleine Coins …)”, the parenthesis can be read as defining inscriptions themselves as small coins. The English describes the outputs that carry the data.  
  Proposed fix: Kleine Outputs mit <dfn>Inskriptionen</dfn> – also kleine Coins, die in Bitcoin gespeicherte Daten wie Bilder tragen – könnten die Anteile der in Bitcoin runden Beträge 2023 beeinflusst haben. Diese Hypothese lässt sich mit den vorliegenden Daten nicht prüfen. Wir können solche Outputs hier nicht von den übrigen trennen.
- **F19@r1@r2@r3** (critical, segment 45): The trailing “nicht auf einen Preis von 50 $” can be read as ruling out a price. The English presents non-price explanations as possibilities, not as a reason to exclude a price.  
  Proposed fix: <b>Bitcoin kaufen oder einen Preis zahlen?</b> Ein runder Betrag von 50 $ muss kein Preis von 50 $ sein: Er könnte auch auf einen Bitcoin-Kauf im Wert von 50 $ oder auf eine Wallet mit Betragseingabe in Dollar zurückgehen.
- **F22@r1@r2@r3** (major, segment 61): “Große einfache Outputs” puts the structural classification on the outputs instead of on their transactions. “Preisgestaltung” in the conclusion can also suggest a pricing strategy rather than the unit in which prices are set.  
  Proposed fix: Use “Etwa 11 % der großen Outputs in einfachen Transaktionen” at the start and “Daher werten wir das weder als Beleg für in Bitcoin noch für in Dollar festgelegte Preise.” at the end.
- **F29@r1@r2@r3** (major, segment 95): “Kleiner einfacher Outputs” attaches “simple” to the outputs themselves, obscuring which transactions enter this finding.  
  Proposed fix: <span class="fmeta"><a href="#finding-F2">Befund 3</a> · Beobachtung · <b>Gestützt</b></span><br>Der über die Jahresanteile gemittelte Anteil kleiner Outputs in einfachen Transaktionen, deren Beträge exakte Vielfache von 1.000 sats waren, lag 2015–19 bei 21,5 % und 2022–26 bei 6,7 % (2026 nur teilweise erfasst).
- **F30@r1@r2@r3** (critical, segment 96): “Kein identifizierter Spam” does not plainly preserve the limitation that the exclusion used dates, not individual outputs identified as spam.  
  Proposed fix: Der Rückgang bleibt bestehen, wenn Juli–September 2015 ausgeschlossen wird (ein Kalenderfenster; es wurden keine einzelnen Outputs als Spam identifiziert und ausgeschlossen) oder der Vergleich erst 2016 beginnt.
- **F33@r1@r2@r3** (major, segment 101): “Bewegungen von Verwahrstellen, Börsen und Unternehmenskassen” can read as movements of those organizations and narrows “treasury” to corporate treasuries. “Preisgestaltung” does not make clear that the caveat concerns the unit in which prices are set.  
  Proposed fix: Transfers im Zusammenhang mit Verwahrung, Börsen oder der Verwaltung von Geldbeständen sind mögliche Ursachen dafür, dass große Outputs in Bitcoin rund sind. Daneben kommen andere Ursachen infrage. Keine davon wird hier identifiziert, und das Muster ist kein Beleg dafür, in welcher Einheit Preise festgelegt werden.
- **F39@r1@r2@r3** (critical, segment 174): “Und ab 2016” can say that T5 holds from that year onward rather than that this check starts the comparison in 2016. “Kein identifizierter Spam” obscures what was and was not identified for the date-based exclusion.  
  Proposed fix: T5 gilt weiterhin, wenn Juli–September 2015 ausgeschlossen wird (ein Kalenderfenster; es wurden keine einzelnen Outputs als Spam identifiziert und ausgeschlossen) oder wenn der Vergleich erst 2016 beginnt.
- **F42@r1@r2@r3** (major, segment 185): “Prüfung auf technische Artefakte” makes the review sound like a search for spurious technical effects, rather than a review of technical materials. “Outputs” then conflates the files reviewed line by line with Bitcoin transaction outputs.  
  Proposed fix: Bei einer Prüfung der technischen Materialien wurden die Ausgabedateien Zeile für Zeile durchgesehen. Anschließend prüfte ein separates KI-Red-Team den Seitenentwurf anhand des Protokolls, des Codes und der Ausgabedateien.
- **F65@r1@r2@r3** (major, segment 349): “Prüfung auf technische Artefakte” labels this as a check for spurious effects rather than a review of the technical materials.  
  Proposed fix: Prüfung der technischen Materialien
- **F66@r1@r2@r3** (major, segment 361): “Artefaktprüfung” does not clearly identify the review of technical materials and can instead refer to a check for spurious artefacts.  
  Proposed fix: <b>Prüfungen:</b> <a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">die Prüfung der technischen Materialien, die Prüfung durch das KI-Red-Team (25 Anmerkungen) und beide externen KI-Prüfungen</a>, unbearbeitet, mit unserer Antwort auf jede Anmerkung.

## Could not verify

- Whether the authors intend all three clauses in segment 182 to fall under “only when,” or intend the last two as separate statements.
- Whether “Neither” in segment 308 refers to the two observations or to the two shares.
- Whether the first uses of “sats” and “Coinbase” are glossed elsewhere on the page, and whether the link text in segment 299 exactly matches the German heading at #comparability.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 8, 11, 12, 13, 14, 15, 21, 23, 25, 31, 32, 33, 43, 74, 76, 77, 83, 100, 103, 137, 141, 152, 180, 181, 187, 188, 253, 255, 257, 262, 266, 269, 297, 298, 307] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation can be published as a labelled translation once it preserves the timing of the checks and makes clear which shares, step sizes, and groups of days are being compared.

- **F23** (critical, segment 2): “Blöcke bis 9. Dezember 2026; Vorhersagen vor dem Öffnen des zweiten Scans festgelegt” drops the statement that the blocks were tested using the fixed predictions. It also says the scan itself was opened, rather than its output data.  
  Proposed fix: Sind kleine Bitcoin-Beträge in Dollar oder in Bitcoin rund? Wir prüften Bitcoin-Blöcke bis einschließlich 9. Dezember 2026 anhand von Vorhersagen, die wir festlegten, bevor wir die Ausgabedaten des zweiten Scans öffneten.
- **F24** (major, segment 13): “Der Dollar [lag] vor Bitcoin” and “der Dollar übertraf das nicht” can read as statements about the currencies’ performance. The comparison is between the shares of small amounts that were round by each measure.  
  Proposed fix: 2025 waren kleine Beträge häufiger in Dollar rund als exakte Vielfache der groben Bitcoin-Schrittweite. 5,6 % der kleinen Beträge waren exakte Vielfache der feinen Bitcoin-Schrittweite; der Anteil der in Dollar runden Beträge war nicht höher.
- **F25** (major, segment 15): “In den wichtigsten runden Einheiten von Bitcoin” sounds as though the comparison is between units of measurement, such as BTC and sats. It is about round increments within Bitcoin.  
  Proposed fix: Ein Hinweis, kein Beweis. 2025 waren kleine Beträge häufiger in Dollar rund als exakte Vielfache der wichtigsten Schrittweiten in Bitcoin.
- **F26** (major, segment 21): In “Es ist nicht das, was irgendein Geschäft berechnet,” “Es” has no clear antecedent and “berechnet” can mean ‘calculates.’ The closing limitation is that the rounding results do not measure what shops charge.  
  Proposed fix: Die Auswertung runder Beträge misst nicht, welche Preise Geschäfte verlangen.
- **F27** (critical, segment 25): “Auf 0,0001 Bitcoin … und auf 0,00001 Bitcoin … runde Beträge, etwa 10 $ und 1 $” can make the numbers read as amounts to which values were rounded or as the plotted amounts themselves. They are the two step sizes and their approximate dollar equivalents.  
  Proposed fix: <b>So lesen Sie das:</b> Beide orangefarbenen Linien enden weit unter ihrem Ausgangspunkt. Die durchgezogene Linie zeigt den Anteil der Beträge, die exakte Vielfache von 0,0001 Bitcoin sind, die gestrichelte den Anteil der exakten Vielfachen von 0,00001 Bitcoin. Bei einem Preis von 100.000 $ pro Bitcoin entsprechen diese Schrittweiten etwa 10 $ bzw. 1 $. 2025 liegt die blaue Linie (Anteil der in Dollar runden Beträge: 3,9 %) über der durchgezogenen orangefarbenen Linie (2,0 %) und unter der gestrichelten (5,6 %). Die 21,5 % und 6,7 % sind Durchschnitte der Jahresanteile auf der gestrichelten Linie. Für 2026 ist nur ein Teil des Jahres erfasst.
- **F28** (major, segment 31): “In groben Bitcoin-Schritten rund” does not tell a standalone reader whether amounts were rounded in steps or were already exact multiples of a specified increment.  
  Proposed fix: Von den großen Beträgen waren 10,9 % exakte Vielfache der groben Schrittweite in Bitcoin; 0,4 % waren in Dollar rund.
- **F29** (critical, segment 32): “Anteil der Beträge, die in Dollar und in Bitcoin rund waren” can mean a single share for amounts round in both units. The chart shows separate shares.  
  Proposed fix: Anteil der in Dollar runden Beträge und Anteil der in Bitcoin runden Beträge, 2025, nach Betragsgröße
- **F30** (major, segment 152): “Die Ergebnisse des zweiten Scans” blurs a distinction in the disclosure: this sentence concerns opening the scan’s output data; the later sentence separately discusses when results were first looked at.  
  Proposed fix: Das Bestätigungsprotokoll und seine Änderung wurden in den Blöcken 979.441 und 979.463 (beide vom 9. Dezember 2026) auf der Bitcoin-Blockchain mit Zeitstempeln versehen, bevor die Ausgabedaten des zweiten Scans geöffnet wurden.
- **F31** (major, segment 180): “Tagesspanne innerhalb von etwa 3 %” leaves both the measured quantity and the cutoff unclear. The range is the daily price range, and about 3% is its upper limit.  
  Proposed fix: Jahr des Überholens an ruhigen Tagen, unsere Umsetzung (eine Variante von A2, nicht die in der Änderung festgelegte Prüfung; tägliche Preisspanne von höchstens etwa 3 %)
- **F32** (critical, segment 181): “2025 an allen Tagen, an ruhigen Tagen und an sehr ruhigen Tagen” can mean that the crossover happened on every day in 2025. The three groups of days are separate analysis samples, and each gives 2025 as the crossover year.  
  Proposed fix: Nicht gemäß dem Wortlaut der Änderung durchgeführt. Unsere Variante ergibt Klasse C1: Das Jahr des Überholens ist 2025, sowohl bei Auswertung aller Tage als auch bei Auswertung nur der ruhigen bzw. nur der sehr ruhigen Tage.
- **F33** (major, segment 187): “Im größeren Bitcoin-Schritt” leaves a standalone reader to guess what it means for an amount to be round ‘in’ a step. The comparison counts exact multiples of the larger Bitcoin increment.  
  Proposed fix: 2025 waren kleine Beträge häufiger in Dollar rund als exakte Vielfache der größeren Schrittweite in Bitcoin
- **F34** (major, segment 188): “Glatte Dollarwerte häufiger waren als grobe Bitcoin-Schritte” compares dollar values with step sizes, not with amounts that are multiples of the coarser step. The phrasing also obscures what the difference per 100 amounts represents.  
  Proposed fix: Differenz je 100 kleine Beträge, nach Jahr: Zahl der in Dollar runden Beträge minus Zahl der exakten Vielfachen der groben Schrittweite in Bitcoin
- **F35** (critical, segment 253): “Kein identifizierter Spam” can read as a claim that no spam was identified in the period. The limitation is that the exclusion was defined by dates, not by identifying spam.  
  Proposed fix: Juli–September 2015 aus dem frühen Zeitraum entfernt (nach Kalenderdaten abgegrenzt, nicht anhand einer Spam-Erkennung)
- **F36** (critical, segment 266): “Netto-Dollar-Anteil” can mean a share denominated in dollars, and “Anteil bei 10.000 sats” or “bei 1.000 sats” can mean the share at that exact amount. These are rounding shares. The placement of “nicht aber” also leaves room to apply the fine-step comparison to calm days, although that check used only the coarse step.  
  Proposed fix: Bei kleinen Outputs in einfachen Transaktionen liegt der um den Zufallsanteil bereinigte Anteil der in Dollar runden Beträge 2025 und im bisher erfassten Teil von 2026 über dem Anteil der exakten Vielfachen von 10.000 sats. Das gilt bei Auswertung aller Tage ebenso wie bei Auswertung nur der ruhigen Tage. Bei Auswertung aller Tage liegt der bereinigte Anteil der in Dollar runden Beträge jedoch nicht über dem Anteil der exakten Vielfachen von 1.000 sats. Für ruhige Tage wurde nur die grobe Schrittweite geprüft.
- **F37** (major, segment 297): “Die Bitcoin-Seite” can mean a website or page in German. In this caption it refers to the chart values for amounts round in Bitcoin.  
  Proposed fix: Die Werte für in Bitcoin runde Beträge könnten 2023 durch Outputs mit <dfn>Inskriptionen</dfn> (kleine Coins, die in Bitcoin gespeicherte Daten wie Bilder tragen) beeinflusst worden sein. Diese Hypothese lässt sich mit den vorliegenden Daten nicht prüfen. Die betreffenden Outputs lassen sich hier nicht gesondert erfassen.
- **F38** (major, segment 298): “In groben Bitcoin-Schritten rund” does not tell a standalone reader whether amounts were rounded in steps or were already exact multiples of a specified increment.  
  Proposed fix: <b>Von den großen Beträgen waren 10,9 % exakte Vielfache der groben Schrittweite in Bitcoin; 0,4 % waren in Dollar rund.</b>
- **F39** (major, segment 307): “Mit immer feinerer Genauigkeit geschrieben” suggests improving accuracy. BitMEX’s finding was about finer numerical precision in the recorded amounts, not about whether the amounts were more accurate.  
  Proposed fix: zeigte, dass Bitcoin-Beträge in immer feineren Abstufungen angegeben wurden

## Minimal-diff review, 2026-12-29

Segments [67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 67 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2027-01-01

Segments [50, 66] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 50 is faithful; segment 66 needs to clarify how the fee study grouped transactions and distinguish a possible shift off the Bitcoin blockchain from a shift away from bitcoin as a currency.

- **F40** (major, segment 66): “Dollar-Größenbänder” is an opaque calque. It does not clearly convey that the fee study uses the same dollar-denominated amount ranges but applies them to whole transactions.  
  Proposed fix: Die Gebührenstudie verwendet dieselben in Dollar definierten Betragsklassen, wendet sie aber auf ganze Transaktionen an.
- **F41** (major, segment 66): “Dass kleine Zahlungen von Bitcoin abwanderten” can be read as a shift away from bitcoin as a currency. The English refers to payments possibly moving off the Bitcoin blockchain, and neither study tests whether that happened.  
  Proposed fix: Das ist für eine weitere mögliche Erklärung des Ergebnisses dieser Studie relevant: Als die Gebühren stiegen, könnten kleine Zahlungen von der Bitcoin-Blockchain auf andere Zahlungswege verlagert worden sein. Keine der beiden Studien prüft diese Erklärung.
