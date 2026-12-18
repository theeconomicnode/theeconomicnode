# Translation review: /de/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bf008118d571f04724991e30147c04cb73302135bbc2025f5b511fcf88ae1404`; 38765 tokens in, 9796 out; about $0.09.

## Verdict

Only after the fixes below. The German text changes or obscures several material points: which Bitcoin rounding measures the summary refers to, which outputs are used in the dollar chance correction, what the protocol’s outcome class requires, and when the price-file hash was recorded.

## Findings

- **F1** (critical, segment 8): “Nach dem Hauptmaß” turns the plural “bitcoin’s main round units” into a single primary measure. This changes the scope of the headline finding.  
  Proposed fix: <b>Kleine Beträge, die im Bitcoin-Netzwerk erfasst sind, sind heute häufiger in Dollar rund als nach den wichtigsten Bitcoin-Rundungsrastern, vor allem weil in Bitcoin runde Beträge deutlich seltener geworden sind.</b>
- **F2** (major, segment 25): “Bei kleinen sind eher Dollarbeträge rund” can be read as a finding about amounts already denominated in dollars. The English compares how the same small outputs fare under the two rounding measures.  
  Proposed fix: Große Outputs sind häufiger in Bitcoin rund; bei kleinen Outputs liegt eher das Dollar-Maß vorn
- **F3** (major, segment 33): “Runde Beträge in Dollar [übertreffen] das wichtigste Maß … zahlenmäßig” compares a group of amounts with a measure, rather than comparing the shares that meet the two criteria.  
  Proposed fix: Die Belege legen nahe, dass in Bitcoin runde Beträge unter kleinen On-Chain-Outputs selten geworden sind und dass der Anteil der in Dollar runden Beträge inzwischen über dem Anteil nach dem wichtigsten Bitcoin-Rundungsmaß liegt.
- **F4** (major, segment 34): “Die beiden Maße könnten … verändern” leaves the verb without an object or reflexive pronoun. The English says the measures themselves could be shifting for mechanical rather than behavioral reasons.  
  Proposed fix: Die beiden Maße könnten sich jedoch aus mechanischen Gründen verändern und nicht aufgrund eines veränderten Verhaltens. Zwei Mechanismen sind dabei am wichtigsten.
- **F5** (major, segment 58): “Dann womit sie ausgeben” leaves the spending stage incomplete in German. The English says people use the money to pay for things.  
  Proposed fix: Geld entwickelt sich in Stufen: Zuerst sparen Menschen darin, dann bezahlen sie damit, und erst danach geben sie Preise darin an.
- **F6** (major, segment 77): “Über dem Anteil des wichtigsten Maßes” makes the share sound like a property of the measure. The comparison is with the share of the same small outputs that meet the main Bitcoin rounding criterion.  
  Proposed fix: <b>Jetzt:</b> Wir können sagen, dass bei kleinen On-Chain-Outputs der zufallsbereinigte Anteil der in Dollar runden Beträge über dem Anteil der nach dem wichtigsten Bitcoin-Rundungsmaß runden Beträge liegt.
- **F7** (critical, segment 88): “Von der Gesamtzahl” introduces an unspecified total and can mean all eligible outputs. The expected chance count is subtracted from the count inside the ±1% band, not from the total number of outputs.  
  Proposed fix: Für die Dollar-Rundung zählen wir die Outputs, deren Dollarwert zum Schlusskurs des jeweiligen Tages höchstens 1 % von einer runden Dollarzahl (1, 2, 2,5 oder 5 × 10ⁿ Dollar) abweicht. Von dieser Zahl ziehen wir die Anzahl der Outputs ab, die in diesem Band zufällig zu erwarten sind.
- **F8** (critical, segment 119): “Wenn sich der Dollar-Vorsprung im Hauptvergleich … bestätigt” replaces the main crossover with a dollar lead. The outcome criterion concerns the change in which measure leads, not just the existence of a lead.  
  Proposed fix: Die Ergebnistabelle des Protokolls verwendet diese Einstufung, wenn sich der Wechsel zum Dollar-Vorsprung im Hauptvergleich und der Rückgang bestätigen, nicht aber der Dollar-Vorsprung beim feineren Bitcoin-Maß.
- **F9** (major, segment 129): “Vorhersagen haben sich bestätigt, enger” leaves it unclear what “enger” qualifies. The English limits the form in which the predictions held, separately from naming the protocol class.  
  Proposed fix: Forschungsergebnis: Die Vorhersagen haben sich in engerer Form bestätigt (die Klasse &quot;bestätigt, enger&quot; des Protokolls; eine vorab festgelegte Prüfung an bereits untersuchten Daten).
- **F10** (critical, segment 131): “Dass die Beträge großer Outputs in Bitcoin rund sind” reads as a general claim that large outputs have round amounts. The English interprets the rounding observed among large outputs, without saying they are generally round.  
  Proposed fix: Der Umstand, dass ein Teil der großen Outputs in Bitcoin runde Beträge aufweist, ist mit Verwahr-, Börsen- und Treasury-Bewegungen vereinbar, aber kein Beleg dafür, in welcher Währung Preise festgelegt werden. Die Daten können diese Arten von Bewegungen nicht voneinander unterscheiden.
- **F11** (critical, segment 164): “Am 9. Dezember in unserem Entscheidungsprotokoll und im Laufprotokoll festgehalten” makes December 9 apply to both log entries. The English dates only the entry in the decision log.  
  Proposed fix: Vor T1 wurde geprüft, ob die Preisdatei mit der des ersten Scans byteidentisch war: Beide Scans verwendeten dieselbe Datei mit dem SHA-256-Hash <code>95c8d6aaa9b31a8fa11bd9ed557407f8ae75935914de4918e64b7802a640ca75</code>. Der Hash wurde am 9. Dezember im Entscheidungsprotokoll festgehalten und ist auch im Laufprotokoll vermerkt.
- **F12** (major, segment 194): “Wenn mehr als ein Drittel der Jahre außerhalb von 0,8–1,25 läge” does not say what is compared with the interval. The criterion applies to the ratio of the calm-day Bitcoin share to the all-days Bitcoin share in each year, not to the years themselves.  
  Proposed fix: Die Änderung sieht einen Warnhinweis zur Zusammensetzung vor, wenn das Verhältnis des Bitcoin-Anteils an ruhigen Tagen zum Bitcoin-Anteil über alle Tage in mehr als einem Drittel der Jahre außerhalb des Bereichs von 0,8 bis 1,25 liegt. Das Verhältnis liegt in keinem Jahr außerhalb dieses Bereichs.
- **F13** (major, segment 243): “Das betrifft kein Jahr ab 2014” can mean that the sparse trading and single-trade days do not occur in any relevant year. The English says they do not affect any year that could be the crossover year.  
  Proposed fix: Das hat keinen Einfluss auf die Auswertung eines Jahres ab 2014, das als Jahr des Überholens infrage kommt.
- **F14** (major, segment 261): “Prüfung auf technische Artefakte” describes a search for spurious technical effects. The review described in English examined the technical research artefacts, going through the analysis outputs line by line.  
  Proposed fix: Bei einer Prüfung der technischen Analyseunterlagen wurden die Analyseergebnisse Zeile für Zeile durchgesehen,
- **F15** (critical, segment 264): “Bis zur letzten Satoshi-Stelle ausgeschrieben” suggests a display convention, such as printing all digits, rather than an amount that uses the full precision of a single satoshi. The 40%, 70% and 60.1% figures refer to precision, not formatting.  
  Proposed fix: Der Anteil der Outputs, deren Beträge die volle Genauigkeit bis auf einen einzelnen satoshi ausschöpften, stieg von etwa 40 % im Jahr 2012 auf über 70 % in den letzten Jahren (60,1 % über alle Jahre).
- **F16** (critical, segment 264): “Ganze Bitcoin-Beträge sanken” says the amounts fell. The figures refer to a drop in the share of outputs whose amounts were whole numbers of BTC.  
  Proposed fix: Der Anteil der Outputs mit ganzzahligen Bitcoin-Beträgen sank von etwa 10 % im Jahr 2012 auf etwa 0,6 % ab 2019.
- **F17** (major, segment 284): “Prüfung auf technische Artefakte” labels this audit step as a check for artefacts rather than a review of the technical analysis materials, as described in segment 261.  
  Proposed fix: Prüfung der technischen Analyseunterlagen
- **F18** (major, segment 298): “Ergebnisdateien” replaces “outputs,” the name the English uses for the location of the generated tables and charts. The location name should remain recognizable.  
  Proposed fix: das Neuaufbauskript, das die eingefrorenen Tests anhand der Tagestabelle erneut ausführt und alle Tabellen und Diagramme unter <a href="/research/does-anyone-price-in-bitcoin/materials/#outputs">outputs</a> neu erzeugt.
- **F19** (major, segment 322): “Auf Lesbarkeit und offene Links” can mean that the founder checked for unresolved links. The English refers to reviewing readability and whether the linked material could be opened.  
  Proposed fix: <span class="muted">Grund: Der Gründer prüfte die veröffentlichte Seite auf Lesbarkeit und darauf, ob sich die verlinkten Inhalte öffnen ließen.</span>
- **F20** (major, segment 334): “Gutachter-Audit R1, R7” can read as an audit performed by a referee. The English describes a review conducted by the project’s own AI agents in the style of a referee, not a review conducted by a referee.  
  Proposed fix: <span class="muted">Grund: Genauigkeit und Offenlegung: Glaubwürdigkeits-Audit H3, M2, M4 und KI-Prüfung im Gutachterstil R1, R7 (13. Dezember 2026), vom Gründer freigegeben.</span>
- **F21** (major, segment 338): “Dessen Artikeltext” cannot grammatically refer to “die Arbeit,” leaving it unclear what the authors could not read. The disclosure concerns the full text of the stablecoin paper, not the journal.  
  Proposed fix: Die Arbeit zu runden Dollarbeträgen bei Stablecoins (Applied Economics Letters, 2026), deren Volltext wir nicht lesen konnten, wurde aus den Quellen entfernt, und der Vergleich mit dieser Arbeit entfiel.

## Could not verify

- Segment 8: The English summary uses the plural “main round units” without identifying them. The surrounding results say dollars lead at 10,000 sats but not at 1,000 sats, so the intended scope of the plural cannot be verified from the supplied text.
- Segment 128: “First lead in 2025” conflicts with the earlier calm-day lead stated in the same sentence if “first” means the first lead of any kind. The German interprets it as the first lasting lead, consistent with the rule explained elsewhere on the page.
- The rendered charts, linked materials, and archive copies were not supplied. The review could check the provided text, tags, and link targets, but not the contents or availability of those destinations.
