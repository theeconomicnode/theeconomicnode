# Translation review: /de/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c0dd42294674d18c1488c843a9de15f64ab1bdf2217e439d0f3feb01c46eb005`; 46209 tokens in, 14828 out; about $0.12.

## Verdict

Only after the fixes below. The German translation is not ready to publish as a labelled translation: some passages blur the distinction between amounts that meet a rounding criterion and amounts that someone actively rounded, and several obscure what was counted or how the comparisons were made. The chart text also needs targeted fixes so it can be read on its own.

## Findings

- **F1** (major, segment 5): „den seine Transaktionen ausgezahlt haben“ suggests actual payouts, although the sentence expressly includes change and transfers between a person's own wallets.  
  Proposed fix: Die öffentliche Aufzeichnung von Bitcoin erfasst jeden Betrag, der aus einer Transaktion hervorgeht, ob es sich um eine Zahlung, Wechselgeld oder einen Übertrag zwischen den eigenen Wallets einer Person handelt.
- **F2** (major, segment 8): „in den wichtigsten runden Bitcoin-Einheiten“ sounds like a comparison between denominations, rather than a comparison using criteria for when an amount is round in bitcoin.  
  Proposed fix: <b>Kleine Beträge, die im Bitcoin-Netzwerk erfasst werden, gelten heute häufiger als in Dollar rund als nach den wichtigsten Kriterien für runde Bitcoin-Beträge, vor allem weil in Bitcoin runde Beträge deutlich seltener geworden sind.</b>
- **F3** (critical, segment 11): „auf 1.000 sats rund“ can be read as rounding amounts to 1,000 sats, or to the nearest 1,000 sats. The percentages refer to amounts that were already exact multiples.  
  Proposed fix: Bei kleinen im Bitcoin-Netzwerk erfassten Beträgen lag der Anteil der exakten Vielfachen von 1.000 sats (ein sat ist ein Hundertmillionstel Bitcoin) 2015–19 im Durchschnitt bei 21,5 % und 2022–26 bei 6,7 %.
- **F4** (critical, segment 12): „auf 10.000 sats rund“ and „bis hinunter zu 1.000 sats“ can be read as rounding operations or minimum amounts. Both levels count exact multiples; neither is a cutoff on the size of the amounts counted.  
  Proposed fix: <b>Wo kleine Beträge 2025 stehen:</b> 3,9 % waren in Dollar rund, und 2,0 % waren exakte Vielfache von 10.000 sats. Zählt man auch exakte Vielfache von 1.000 sats, waren 5,6 % in Bitcoin rund, mehr als die 3,9 % in Dollar. Die Antwort hängt also davon ab, wie rund ein Bitcoin-Betrag sein muss.
- **F5** (critical, segment 14): „Das Runden zeigt“ makes the stated limitation sound as though the study observes an act of rounding. It observes whether the recorded amounts are round.  
  Proposed fix: Ob Beträge rund sind, zeigt, wie sie angegeben wurden, nicht, was Menschen damit beabsichtigten.
- **F6** (major, segment 20): „dem geht auch das zu weit“ attributes the judgment to the person hearing the claim. The English makes that judgment itself.  
  Proposed fix: Die Behauptung, dass niemand in Bitcoin rechnet, geht aber ebenfalls zu weit: Nach dem feineren Maß von 1.000 sats sind in Bitcoin runde Beträge weiterhin häufiger als in Dollar runde.
- **F7** (major, segment 21): „unter kleinen Beträgen“ can sound like a lower size cutoff rather than a group within which the share fell. The standalone chart title should make the comparison clear.  
  Proposed fix: Kleine Bitcoin-Beträge waren im Zeitverlauf deutlich seltener in Bitcoin rund
- **F8** (major, segment 22): The standalone caption leaves „Outputs“ unexplained as a German loanword. A cold reader cannot tell what the percentages are shares of.  
  Proposed fix: Anteil runder Beträge bei kleinen Outputs (Beträgen unter 100 $, die aus einfachen Bitcoin-Transaktionen hervorgehen), nach Jahr, 2014–2026 (2026 bis zum 9. Dezember)
- **F9** (major, segment 31): The standalone caption uses „Outputs“ without explaining that these are individual amounts produced by transactions, not whole transactions or payments.  
  Proposed fix: Anteil runder Beträge je Währung bei Outputs (einzelnen Beträgen, die aus einfachen Bitcoin-Transaktionen hervorgehen), 2025, nach Größenklasse auf Basis des jeweiligen Tagesschlusskurses
- **F10** (critical, segment 39): „innerhalb von 1 % von 50 $“ can be read as a value within 1% of the full amount rather than as a deviation of at most 1% on either side of $50.  
  Proposed fix: Ein Betrag gilt als in Dollar rund, wenn sein Dollarwert zum Schlusskurs des jeweiligen Tages um höchstens 1 % von 50 $ abweicht.
- **F11** (critical, segment 43): „die Rundung in Bitcoin auf der Blockchain senken würde“ does not say what would decrease and suggests a change in how amounts are rounded. The hypothesis concerns the share of recorded amounts that are round in bitcoin.  
  Proposed fix: Menschen, die in sats rechnen, könnten ihre kleinen Zahlungen dorthin verlagert haben, als die Gebühren stiegen. Dadurch würde der Anteil der auf der Blockchain erfassten Beträge sinken, die in Bitcoin rund sind.
- **F12** (major, segment 52): „auf der Chain“ replaces the defined glossary term „auf der Blockchain“ with an unexplained English label. „Gegenüber“ also leaves the stated decline implicit.  
  Proposed fix: Nach diesem einen Maß zeigt das Hauptbuch bei kleinen Outputs auf der Blockchain wenig Anzeichen dafür. […] Zählt man auch exakte Vielfache von 1.000 sats, liegt der Anteil in Bitcoin runder Beträge bei 5,6 %, nach etwa 21 % in 2015–19.
- **F13** (major, segment 56): „die Hauptzahl 10.000 sats verwendet“ obscures that 10,000 sats is the grid for the main comparison, not the headline number itself. „Das Runden in Bitcoin [...] liegt vorn“ describes an action rather than the measured share.  
  Proposed fix: Wir haben vorab festgelegt, dass für den Hauptvergleich das Raster von 10.000 sats verwendet und das Ergebnis für 1.000 sats daneben gezeigt wird. Beim Raster von 1.000 sats ist der Anteil in Bitcoin runder Beträge weiterhin höher.
- **F14** (major, segment 60): „die Chain“ departs from the fixed term „die Blockchain“. „In keiner Richtung als Beleg für Preisgestaltung“ obscures the limitation: the result is not evidence that prices are denominated in either currency.  
  Proposed fix: Kleine Outputs können unter dem kleinsten möglichen Vielfachen von 10.000 sats liegen, große nie. Auf der Blockchain lassen sich Ersparnisse nicht von Zahlungen oder Überträgen zwischen Konten unterscheiden. Deshalb werten wir das Ergebnis weder als Beleg für Preise in Bitcoin noch als Beleg für Preise in Dollar.
- **F15** (major, segment 65): „Darauf aufgebaut von“ is a calque that obscures which study builds on which. The linked study builds on the current one.  
  Proposed fix: <b>Darauf baut folgende Studie auf:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Dollars, euros or yen: which shows up most in Bitcoin? [Dollar, Euro oder Yen: Welche Währung kommt in Bitcoin am häufigsten vor?]</a>.
- **F16** (major, segment 78): The first use of „Coinbase-Outputs“ provides no required gloss and can be mistaken for outputs from the exchange Coinbase. It refers to outputs of a block's coinbase transaction.  
  Proposed fix: Anhand aller Blöcke von 0 bis 979.414 klassifizieren wir Outputs ab 1.000 sats an Tagen mit einem Kurs als in Dollar rund oder in Bitcoin rund. Ausgeschlossen sind OP_RETURN-Outputs und Outputs aus der coinbase-Transaktion, der ersten Transaktion eines Blocks, mit der die Blockvergütung beansprucht wird.
- **F17** (major, segment 82): „Prüfungen der Änderung“ suggests the amendment itself was checked. A1 and A2 are checks laid down in the amendment. „Stichprobenintervall“ also obscures that the missing intervals are specifically intervals for sampling uncertainty.  
  Proposed fix: Mehrfachtests: sechs Tests (T1 bis T6) und zwei in der Änderung festgelegte Prüfungen (A1, A2), jeweils nach eigener Regel als bestanden oder nicht bestanden gewertet und anhand der Ergebnistabelle des Protokolls zusammengeführt. […] Die Jahresanteile beruhen auf Zählungen aller infrage kommenden Outputs und haben daher keine Intervalle für die Stichprobenunsicherheit; nur für den Vergleich an ruhigen Tagen werden Intervalle angegeben.
- **F18** (major, segment 87): „das Runden in Bitcoin [...] liegt [...] vorn“ describes an act of rounding rather than which share is higher.  
  Proposed fix: <b>Hat sich nicht bestätigt:</b> der Dollar-Vorsprung beim Raster von 1.000 sats. Dort ist der Anteil in Bitcoin runder Beträge weiterhin höher.
- **F19** (critical, segment 88): „der Dollar-Vorsprung im Hauptvergleich“ drops the crossover and makes the protocol criterion sound like any dollar lead, rather than the change to a dollar lead.  
  Proposed fix: Die Ergebnistabelle des Protokolls vergibt dieses Etikett, wenn sich der Wechsel zum Dollar-Vorsprung im Hauptvergleich und der Rückgang bestätigen, nicht aber die Vorhersage für das feinere Bitcoin-Maß.
- **F20** (major, segment 91): „was die Chain zeigt“ switches from the defined term „Blockchain“ to an unexplained English label in the definition of an observation.  
  Proposed fix: Eine Beobachtung zählt, was die Blockchain zeigt
- **F21** (major, segment 93): „das Runden in Bitcoin liegt [...] vorn“ can suggest observed rounding behavior. The finding compares shares of outputs meeting the two criteria.  
  Proposed fix: Legt man exakte Vielfache von 1.000 sats zugrunde, waren 5,6 % derselben Outputs in Bitcoin rund; auf dieser feineren Stufe liegt der Anteil in Bitcoin runder Beträge also weiterhin über dem Anteil in Dollar runder Beträge.
- **F22** (critical, segment 97): „sowohl an allen Tagen als auch an ruhigen Tagen“ can be read as a lead on each individual day. The finding is about yearly comparisons under two day selections. „2023–24 waren gleichauf“ can also be read as exact equality, which the test does not establish.  
  Proposed fix: Der anhaltende Dollar-Vorsprung setzte 2025 ein, sowohl in der Auswertung aller Tage als auch in der Auswertung nur ruhiger Tage. In der Auswertung der ruhigen Tage lagen Dollar auch 2020–22 vorn; für 2023–24 ließ sich kein Vorsprung feststellen.
- **F23** (major, segment 98): „Vorhersagen haben sich bestätigt, enger“ leaves the narrowing as a dangling label. The English says that the predictions held in a narrower form, then separately gives the protocol label.  
  Proposed fix: Forschungsergebnis: Die Vorhersagen haben sich in engerem Umfang bestätigt (die Klasse &quot;bestätigt, enger&quot; des Protokolls; eine vorab festgelegte Prüfung an bereits untersuchten Daten).
- **F24** (major, segment 99): „Outputs auf der Chain“ replaces the defined glossary wording with unexplained English jargon in the finding.  
  Proposed fix: Kleine Outputs auf der Blockchain
- **F25** (critical, segment 100): „Dass die Beträge großer Outputs in Bitcoin rund sind“ presents roundness as a property of large outputs generally. The English interprets the observed roundness among large outputs without asserting that large outputs as a class are round.  
  Proposed fix: Der beobachtete Anteil in Bitcoin runder Beträge bei großen Outputs ist mit Überträgen im Zusammenhang mit Verwahrung, Börsen oder Treasury-Aktivitäten vereinbar. Er ist kein Beleg dafür, in welcher Währung Preise festgelegt werden; anhand der Daten lassen sich diese Arten von Überträgen nicht voneinander unterscheiden.
- **F26** (critical, segment 118): „ein exaktes Vielfaches jeder Bitcoin-Einheit“ can mean outputs that satisfy all bitcoin grids at once. The extraction counts exact multiples separately for each grid.  
  Proposed fix: Jeder infrage kommende Output wird zum Schlusskurs des Tages bewertet. Nach Tag, Transaktionsform und Größenklasse zählen wir, wie viele Outputs es gibt, für jedes Bitcoin-Raster getrennt, bei wie vielen der Betrag ein exaktes Vielfaches der jeweiligen Schrittweite ist, und wie viele Beträge nahe einer runden Dollarzahl oder in den Zufallsbändern liegen.
- **F27** (major, segment 127): „von der Chain weg“ switches to an unexplained English label where the distinction between activity on and off the Blockchain is the point.  
  Proposed fix: Gebührendruck und Lightning könnten Nutzer, die in sats rechnen, dazu veranlasst haben, ihre Aktivitäten von der Blockchain wegzuverlagern.
- **F28** (major, segment 132): „auf der Chain“ obscures the scope limitation by switching away from the defined glossary term.  
  Proposed fix: Die Ergebnisse gelten für die infrage kommenden Outputs auf der Blockchain und nur für den Vergleich zwischen Dollar und Bitcoin.
- **F29** (major, segment 156): „Kleine Outputs: Transaktionen in Batch-Form gegenüber einfachen Transaktionen“ makes the comparison sound as though it counts transactions. The comparison is between small outputs grouped by transaction shape.  
  Proposed fix: Kleine Outputs in Batch-Transaktionen im Vergleich zu kleinen Outputs in einfachen Transaktionen (nur berichtet, ohne Einstufung als bestanden oder nicht bestanden)
- **F30** (critical, segment 221): „genau wie an allen Tagen“ can mean the lead holds on each day. The comparison is between annual results using all days and annual results using calm days only.  
  Proposed fix: Nach der eingefrorenen Regel ist das erste Jahr, ab dem Dollar in jedem späteren Jahr vorn liegen, in der Auswertung nur ruhiger Tage 2025, ebenso wie in der Auswertung aller Tage zusammengenommen (Klasse C1 in der Änderung).
- **F31** (major, segment 238): „das gesamte Wachstum [...] keine Bitcoin-Rundung trägt“ does not clearly specify the assumption applied to the additional outputs. Their amounts are treated as not round in bitcoin.  
  Proposed fix: In der Token-Zeile wird angenommen, dass die Beträge aller kleinen Outputs, die über die Anzahl von 2022 hinausgehen, nicht in Bitcoin rund sind.
- **F32** (major, segment 240): „Prüfung auf technische Artefakte“ describes a search for spurious technical effects. The English describes a review of technical artefacts and specifies that the analysis outputs were examined line by line.  
  Proposed fix: Bei der Prüfung der technischen Analyseunterlagen wurden die Analyseergebnisse Zeile für Zeile durchgesehen. Anschließend prüfte ein separates KI-Red-Team den Seitenentwurf anhand des Protokolls, des Codes und der Analyseergebnisse.
- **F33** (critical, segment 245): „auf 1.000 sats rund“ can be read as rounding amounts to 1,000 sats instead of measuring the share of exact multiples.  
  Proposed fix: Bei kleinen im Bitcoin-Netzwerk erfassten Beträgen lag der Anteil der exakten Vielfachen von 1.000 sats (ein sat ist ein Hundertmillionstel Bitcoin) 2015–19 im Durchschnitt bei 21,5 % und 2022–26 bei 6,7 %.
- **F34** (major, segment 247): „On-Chain-Outputs“ stacks two English terms instead of using the defined glossary wording for the location of the observed outputs.  
  Proposed fix: bei kleinen Outputs auf der Blockchain
- **F35** (critical, segment 249): „die Volatilität verdeckt also das Runden in Dollar“ suggests that price moves hide an act of rounding, rather than causing the measurement to miss amounts that are round in dollars.  
  Proposed fix: Kursschwankungen führen also dazu, dass in Dollar runde Beträge übersehen werden. Wie stark der Kurs schwankt, ändert sich von Jahr zu Jahr.
- **F36** (major, segment 253): „an Tagen mit ruhigem Preis“ is a calque that makes the standalone chart title unclear. The grouping is by the size of price swings within the day.  
  Proposed fix: Bitcoin-Beträge sind an Tagen mit geringen Kursschwankungen am häufigsten in Dollar rund
- **F37** (major, segment 254): „Outputs“ is unexplained in the standalone caption, and „wie weit sich der Preis zwischen Tageshoch und Tagestief bewegte“ makes a high–low range sound like a directional price move.  
  Proposed fix: Anteil runder Beträge je Währung bei kleinen Outputs (Beträgen unter 100 $, die aus einfachen Bitcoin-Transaktionen hervorgehen), 2025, nach Abstand zwischen Tageshoch und Tagestief des Bitcoin-Kurses
- **F38** (major, segment 273): The standalone caption leaves „Outputs“ unexplained and does not otherwise identify them as amounts generated by Bitcoin transactions.  
  Proposed fix: Bei kleinen Outputs (Beträgen unter 100 $, die aus einfachen Bitcoin-Transaktionen hervorgehen): Anteil der in Dollar runden Beträge (zufallsbereinigt) minus Anteil der exakten Vielfachen von 10.000 sats, in Prozentpunkten, 2018–2026
- **F39** (major, segment 276): The reused caption opens with unexplained „Outputs“, and the chart cross-reference repeats the same loanword without clarification. The reference must also match the corrected heading in segment 280.  
  Proposed fix: <b>So ist das zu lesen:</b> Balken nach rechts bedeuten, dass mehr kleine Beträge aus Bitcoin-Transaktionen in Dollar rund waren; Balken nach links, dass mehr Beträge exakte Vielfache von 10.000 sats waren. Der zweite Balken je Jahr berücksichtigt nur ruhige Tage. An ruhigen Tagen lagen Dollar schon früher vorn, 2020–22, aber für 2023–24 ließ sich kein Vorsprung feststellen. Nach der vorab festgelegten Regel beginnt der anhaltende Vorsprung daher 2025. Vor 2018 lag Bitcoin mit viel größerem Abstand vorn: siehe das Diagramm „Runde Bitcoin-Beträge sind bei kleinen Outputs (Beträgen aus Transaktionen) seltener geworden“ im Artikel.
- **F40** (major, segment 280): The chart heading uses „Outputs“ as an unexplained loanword. Give its meaning in the heading and use the same wording in the cross-reference in segment 276.  
  Proposed fix: <b>Runde Bitcoin-Beträge sind bei kleinen Outputs (Beträgen aus Transaktionen) seltener geworden</b>
- **F41** (major, segment 282): The standalone heading leaves „Outputs“ unexplained, and „kleine neigen zu Dollar“ can sound like a preference instead of a comparison of how often the recorded amounts are round.  
  Proposed fix: <b>Große Bitcoin-Outputs (Beträge aus Transaktionen) sind häufiger in Bitcoin rund, kleine eher in Dollar</b>
- **F42** (critical, segment 285): „keinerlei Anzeichen“ adds emphasis to a deliberately bounded claim. The sentence also switches from the defined „Blockchain“ to „Chain“.  
  Proposed fix: Mehr können wir nicht sagen: Dieses eine Maß zeigt keine Anzeichen dafür, dass in Bitcoin runde Beträge bei kleinen Outputs auf der Blockchain häufiger werden.
- **F43** (major, segment 286): „außerhalb der Chain“ switches to an unexplained English label at the point where the reader needs to understand what additional evidence would be required.  
  Proposed fix: Dafür wären Belege von außerhalb der Blockchain nötig, etwa Preislisten von Händlern und Wallet-Voreinstellungen.
- **F44** (major, segment 287): „Die Chain“ switches to an unexplained English label, and „Schlagzeilenzahl“ obscures the point that foregrounding a single result can hide the role of definitions.  
  Proposed fix: Die Blockchain liefert tatsächliche, aber fragile Hinweise darauf, in welcher Währung Menschen rechnen. Eine einzelne hervorgehobene Zahl kann verdecken, wie stark die Antwort von den Definitionen abhängt.
- **F45** (major, segment 288): „dem geht auch das zu weit“ attributes the objection to the person hearing the claim. The authors, not the listener, say that the claim goes too far.  
  Proposed fix: Die Behauptung, dass niemand in Bitcoin rechnet, geht aber ebenfalls zu weit: Nach dem feineren Maß von 1.000 sats sind in Bitcoin runde Beträge weiterhin häufiger als in Dollar runde.
- **F46** (critical, segment 291): „kann [...] landen und daher [...] verschieben“ runs two different claims together. Change can fall into those count categories; whether that shifts either reported share is hypothetical.  
  Proposed fix: Wechselgeld kann in die Bitcoin-Zählung eingehen, nahe an einer runden Dollarzahl liegen oder im Hintergrundband liegen. Dadurch könnte sich jeder der beiden Anteile verschieben. Anhand dieser Daten lassen sich Wechselgeld-Outputs nicht gesondert erfassen.
- **F47** (major, segment 292): „auf der Chain“ appears three times where the distinction between visible and invisible activity is essential. It replaces the defined glossary wording with unexplained jargon.  
  Proposed fix: Zahlungen über Lightning oder innerhalb von Verwahrkonten sind auf der Blockchain nicht einzeln sichtbar; sichtbar sind nur die Transaktionen, die sie finanzieren oder abwickeln. Menschen, die in sats rechnen, könnten ihre kleinen Zahlungen dorthin verlagert haben, als die Gebühren stiegen. Dadurch würde der Anteil der auf der Blockchain erfassten Beträge sinken, die in Bitcoin rund sind. Es handelt sich nur um kleine Outputs <i>auf der Blockchain</i>.
- **F48** (major, segment 295): „auf der Chain gespeicherte Bilder und Texte“ uses an unexplained label in what is meant to be the explanation of inscriptions.  
  Proposed fix: Inscriptions (auf der Blockchain gespeicherte Bilder und Texte) und Token könnten die Ergebnisse für 2023–24 beeinflusst haben, aber mit diesen Daten lässt sich das nicht prüfen.
- **F49** (major, segment 297): „Dieselbe Chain, zweite Lesung“ uses unexplained jargon and a German phrase associated with readings of legislation. The heading states a methodological limitation: the Blockchain was read again, not sampled independently.  
  Proposed fix: <b>Dieselbe Blockchain erneut ausgewertet.</b>
- **F50** (major, segment 299): „mit immer feinerer Genauigkeit geschrieben“ can be read as increasing accuracy, rather than as amounts specified to finer decimal precision.  
  Proposed fix: zeigte, dass Bitcoin-Beträge mit immer feinerer Dezimalauflösung angegeben wurden
- **F51** (major, segment 300): „bei kleinen Outputs auf der Chain“ replaces the defined glossary term in the statement of which population the finding covers.  
  Proposed fix: bei kleinen Outputs auf der Blockchain
- **F52** (major, segment 301): „außerhalb der Chain“ leaves the boundary of the study unexplained in the list of unknowns.  
  Proposed fix: und was außerhalb der Blockchain geschieht.
- **F53** (major, segment 303): „an denselben Outputs auf der Chain“ obscures the methodological point that both measures are applied to the very same recorded outputs.  
  Proposed fix: Unter den Arbeiten, die wir gelesen haben, zählt keine die in Dollar und die in Bitcoin runden Beträge auf Grundlage derselben Outputs auf der Blockchain nebeneinander, aufgeschlüsselt nach Größe und über die gesamte Geschichte von Bitcoin hinweg.
- **F54** (critical, segment 304): „bis zur letzten Satoshi-Stelle ausgeschrieben“ suggests a display format, not the precision of the recorded amount. „Ganze Bitcoin-Beträge sanken“ makes the amounts, rather than their share of outputs, the thing that fell.  
  Proposed fix: Sie ermittelte die Dezimalpräzision von etwa 1,28 Milliarden Outputs mit einem Betrag ungleich null bis Block 613.999. Der Anteil der bis auf den einzelnen satoshi genau angegebenen Beträge stieg von etwa 40 % im Jahr 2012 auf über 70 % in den letzten Jahren (60,1 % über alle Jahre). Der Anteil der Outputs mit einem Betrag in ganzen Bitcoin sank von etwa 10 % im Jahr 2012 auf etwa 0,6 % ab 2019.
- **F55** (major, segment 306): „auf der Chain“ departs from the defined glossary term in both comparisons with earlier work. „Börsenabhebung einer festen Dollarsumme“ can also sound like a withdrawal of dollars, although the example is a Bitcoin output with a set dollar value.  
  Proposed fix: Use „auf der Blockchain“ in both places. Replace the final example with: „Ein Output ist keine Zahlung, und ein kleiner, in Dollar runder Betrag kann statt eines Preises eine Auszahlung von Bitcoin durch eine Börse im Gegenwert einer festgelegten Dollarsumme darstellen.“
- **F56** (major, segment 308): „mit einer engen neuen Messung“ is a calque that does not clearly convey the limited scope of the one new measurement.  
  Proposed fix: Neu ist der methodische Beitrag mit einer neuen, eng umrissenen Messung.
- **F57** (major, segment 325): „Tests am zweiten Scan“ can be read as tests of the scan itself. The predictions were tested using the second scan's results.  
  Proposed fix: Tests anhand der Ergebnisse des zweiten Scans
- **F58** (major, segment 331): „Prüfung auf technische Artefakte“ mislabels the review as a search for spurious effects instead of the review of technical artefacts described in segment 240.  
  Proposed fix: Prüfung der technischen Analyseunterlagen

## Could not verify

- Whether the German title in brackets in segment 65 matches the title actually used on the linked German page.
- The rendered charts, their visual series mappings, and which chart text is configured for reuse beyond the page.
- Whether “outputs” in segment 315 is the literal name of a directory that must be retained, or descriptive link text for the result files.
