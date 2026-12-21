# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0a6557639104efd6b2c0fe76945ac0c7f3bbd8cb5d771ddeaeab6837e328a48e`; 37712 tokens in, 13319 out; about $0.10.

## Verdict

Only after the fixes below. The German generally preserves the study’s results, but the search description drops a limitation, several passages blur what was measured, and the comparison of the two data halves makes the exploratory results sound more formally tested than they were.

## Findings

- **F1** (major, segment 1): “bei Bitcoin” drops “Bitcoin’s rules.” On its own, the search title could be about any kind of cheating involving Bitcoin.  
  Proposed fix: Trickst jemand bei den Regeln von Bitcoin, um mehr zu verdienen? Wir haben das geprüft
- **F2** (critical, segment 2): “kleine Effekte bleiben möglich” drops isolated effects. “die nächste Anpassung zu erleichtern” also makes the adjustment itself sound easier rather than saying miners would use the next difficulty adjustment to make mining easier.  
  Proposed fix: Kein Beleg dafür, dass Bitcoin-Miner von 2009 bis 2026 das Mining drosselten oder aufgezeichnete Zeiten verschoben, um das Mining mit der nächsten Schwierigkeitsanpassung zu erleichtern. Kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (major, segment 4): “bei Bitcoin” omits what the question is about: cheating Bitcoin’s rules, not cheating in connection with Bitcoin generally.  
  Proposed fix: Trickst jemand bei den Regeln von Bitcoin, um mehr zu verdienen? Wir haben das geprüft
- **F4** (critical, segment 14): “5 % mehr” does not say that the threshold is a duration 5% longer than expected from the preceding days’ pace. It can be read as 5% more than the slowdown just reported.  
  Proposed fix: Als kleinste relevante Verlangsamung hatten wir vorab eine um 5 % längere Dauer gegenüber der nach dem Tempo der Vortage erwarteten Dauer festgelegt.
- **F5** (critical, segment 15): “Einzelne Abschnitte haben wir nicht getestet” can mean that some stretches were left untested. The limitation is that there were no separate tests for individual stretches.  
  Proposed fix: Wir haben keine Mehrjahresabschnitte separat getestet; für dieselben Jahre lag der Wert in der anderen Hälfte der Zeiträume bei 0,8 %.
- **F6** (critical, segment 16): “Verschiebung der Uhr” makes the finding sound as though it concerns a change to an actual clock. The study compares recorded block times with an estimated baseline.  
  Proposed fix: <b>Wir fanden keine nennenswerte Verschiebung der aufgezeichneten Blockzeiten hin zu späteren Zeitpunkten.</b> Der Zeitstempel im letzten Block eines Zeitraums lag im Mittel 74 Sekunden später als der Zeitpunkt, den wir ohne eine solche Verschiebung geschätzt haben.
- **F7** (major, segment 18): “mehrere, die sich gegenseitig aufheben, würden nicht sichtbar werden” makes the groups themselves cancel out or be invisible. The limitation concerns whether their actions are detectable when their effects offset each other.  
  Proposed fix: Die Handlungen einer einzelnen Gruppe, die allein vorgeht, wären ebenso wenig erkennbar wie die Handlungen mehrerer Gruppen, deren Effekte sich gegenseitig aufheben.
- **F8** (major, segment 23): “einen solchen Angriff schließen” does not clearly say the proposed change would prevent the attack. “Großteil der Rechenleistung” also suggests a large share rather than the relevant condition of a majority.  
  Proposed fix: „würde einen solchen Angriff verhindern“ und „Miner mit der Mehrheit der Rechenleistung“
- **F9** (major, segment 24): “wenn alle die Heizung herunterdrehten” adds unanimity to the example. The point is that the savings are shared when residents turn down the heat, even though each person bears the cost of doing so.  
  Proposed fix: Stellen Sie sich eine Wohngemeinschaft vor, in der die Heizkosten für alle sinken würden, wenn Bewohner die Heizung herunterdrehten, in der es aber jeder Einzelne wärmer hätte, wenn er seine Heizung anlässt.
- **F10** (major, segment 26): “wie viel länger oder kürzer die Erzeugung der Blöcke … dauerte” sounds like a measurement of the actual time spent producing blocks. The chart shows how quickly blocks followed one another relative to the period’s trend.  
  Proposed fix: Um wie viel langsamer oder schneller die Bitcoin-Blöcke an jedem Tag eines Zwei-Wochen-Zeitraums aufeinanderfolgten als nach dem Trend des jeweiligen Zeitraums zu erwarten, gemittelt über die 235 getesteten Zeiträume (jeder zweite Zeitraum, Dezember 2009 bis November 2026)
- **F11** (major, segment 27): “die Erzeugung der Blöcke … dauerte” describes block production time rather than the pace of the block sequence. “Eine gestrichelte Linie markiert 5 % langsamer” does not clearly say what is 5% slower.  
  Proposed fix: Bitcoin-Schwierigkeitsanpassungen: Das Liniendiagramm zeigt, um wie viel langsamer oder schneller die Blöcke an jedem der 14 Tage zwischen zwei Anpassungen aufeinanderfolgten als nach dem Trend des jeweiligen Zeitraums zu erwarten, gemittelt über 235 Zeiträume: Tag 1 +1,2 %, Tag 2 -0,3 %, Tag 3 -0,1 %, Tag 4 +1,0 %, Tag 5 -0,4 %, Tag 6 -0,7 %, Tag 7 -0,6 %, Tag 8 -0,4 %, Tag 9 -0,5 %, Tag 10 +0,0 %, Tag 11 -0,1 %, Tag 12 +0,1 %, Tag 13 -0,3 %, Tag 14 +1,4 %. Die gestrichelte Linie steht für eine um 5 % langsamere Blockfolge.
- **F12** (major, segment 33): “die Erzeugung der Blöcke … dauerte” describes block production time rather than the pace of the block sequence. “Eine gestrichelte Linie markiert 5 % langsamer” does not clearly say what is 5% slower.  
  Proposed fix: Bitcoin-Schwierigkeitsanpassungen: Das Liniendiagramm zeigt, um wie viel langsamer oder schneller die Blöcke an jedem der 14 Tage zwischen zwei Anpassungen aufeinanderfolgten als nach dem Trend des jeweiligen Zeitraums zu erwarten, gemittelt über 235 Zeiträume: Tag 1 +1,2 %, Tag 2 -0,3 %, Tag 3 -0,1 %, Tag 4 +1,0 %, Tag 5 -0,4 %, Tag 6 -0,7 %, Tag 7 -0,6 %, Tag 8 -0,4 %, Tag 9 -0,5 %, Tag 10 +0,0 %, Tag 11 -0,1 %, Tag 12 +0,1 %, Tag 13 -0,3 %, Tag 14 +1,4 %. Die gestrichelte Linie steht für eine um 5 % langsamere Blockfolge.
- **F13** (major, segment 39): “Der Test, anders gemessen” says the test itself was measured differently. It is the slowdown that the chart and the test measure in different ways.  
  Proposed fix: Im Test wurde die Verlangsamung anders gemessen; dabei ergaben sich 1,6 %.
- **F14** (major, segment 47): “kaum zu spät datiert” suggests there was a correct deadline for the block rather than an estimated comparison time. The standalone title also leaves the reader to guess what “Anpassung” and “Epoche” refer to.  
  Proposed fix: Vor Bitcoins Schwierigkeitsanpassungen war der letzte Block in allen untersuchten Jahresabschnitten im Mittel nur wenig später datiert als erwartet
- **F15** (major, segment 48): “später lag, nach Epoche” leaves the comparison for “später” unstated and uses an unexplained grouping label in a caption that is reused on its own.  
  Proposed fix: Um wie viele Sekunden der Zeitstempel des letzten Bitcoin-Blocks vor einer Schwierigkeitsanpassung je Jahresabschnitt im Mittel später lag als erwartet. Die gestrichelte Linie markiert 600 Sekunden, die vorab festgelegte kleinste relevante Verschiebung.
- **F16** (critical, segment 80): “Oder einige Pools verschoben Zeitstempel, die meisten nicht” can be read as a statement of what some pools did. The English explicitly introduces a second hypothetical example.  
  Proposed fix: Oder nehmen wir an, dass einige Pools Zeitstempel verschoben, die meisten aber nicht.
- **F17** (major, segment 84): “Abstand bis zum letzten Block … Abstand nach diesem Block” leaves the two comparison points unspecified in German. The test uses the intervals immediately before and after the last block, not the time from the start of the period to that block.  
  Proposed fix: Für den Zeitstempeltest haben wir das Intervall vom vorletzten zum letzten Block des Zeitraums mit dem Intervall vom letzten Block zum ersten des nächsten Zeitraums verglichen.
- **F18** (major, segment 88): “mehrere, die sich gegenseitig aufheben” makes the pools themselves cancel out. It is their effects on the network-wide measure that can cancel.  
  Proposed fix: Die Handlungen eines einzelnen Pools, der allein vorgeht, wären ebenso wenig erkennbar wie die Handlungen mehrerer Pools, deren Effekte sich gegenseitig aufheben.
- **F19** (major, segment 94): “bei der zeitlichen Planung ihrer Blöcke” frames the research question as one about deliberate planning. The English asks whether the timing of blocks or timestamps differs by pool, without specifying planning as the mechanism.  
  Proposed fix: Unterscheiden sich einzelne Mining-Pools rund um die zweiwöchentliche Schwierigkeitsanpassung beim zeitlichen Ablauf der Blockerzeugung oder beim Setzen von Zeitstempeln auf eine Weise, die der Durchschnitt für das gesamte Netzwerk verdeckt?
- **F20** (major, segment 125): “denselben Richtwert” suggests the same numerical benchmark was obtained from both halves, but the values that follow differ. The same quantity was calculated using each half’s own spread.  
  Proposed fix: Die eingefrorene Analyse gibt dieselbe Kenngröße auch auf Grundlage der Streuung in der Bestätigungshälfte an: 3,4 % (0,033 in Logarithmen) und 80 s.
- **F21** (critical, segment 126): “weder angekündigt noch angewandt” narrows “no correction … was declared” to no advance announcement. The disclosure says no correction was stated or applied.  
  Proposed fix: Eine Korrektur für Mehrfachtests wurde weder angegeben noch angewandt.
- **F22** (major, segment 130): “was die Blockchain zeigt” is the first use of the term on this page but lacks the required gloss connecting it to Bitcoin’s public record.  
  Proposed fix: Eine Beobachtung zählt, was die Blockchain (Bitcoins öffentliches Register der Blöcke) zeigt
- **F23** (major, segment 134): “Offen” is not the glossary label for “Unresolved.” In the explanation, “ausgleichendes Verhalten” can also suggest that pools deliberately compensate for one another, rather than that the effects of their behavior offset one another.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">Befund 4</a> · Interpretation · <b>Nicht geklärt</b></span><br>Keine wirtschaftlich relevante, systematische Koordination rund um die Schwierigkeitsuhr; nicht geklärt ist, ob sich die Auswirkungen des Verhaltens einzelner Pools so ausgleichen, dass kleinere oder vereinzelte Effekte verdeckt bleiben.
- **F24** (major, segment 136): “Abstand bis zum letzten Block” can mean the interval from the start of the period rather than from the preceding block. The definition must identify the two adjacent intervals.  
  Proposed fix: <b>Zeitstempel-Verschiebung:</b> die Hälfte der Differenz zwischen dem Intervall vom vorletzten zum letzten Block des Zeitraums und dem Intervall vom letzten Block zum ersten des nächsten Zeitraums (das zweite Intervall wird auf die alte Schwierigkeit skaliert), sodass ein Zeitstempel, der eine spätere als die tatsächliche Zeit angibt, diesen Messwert erhöht.
- **F25** (critical, segment 142): “Höhe durch 2.016 teilbar, minus eins” can be read as saying the last block’s own height is divisible by 2,016. Its height is one below a multiple of 2,016.  
  Proposed fix: (dessen Blockhöhe um eins unter einem Vielfachen von 2.016 liegt)
- **F26** (major, segment 149): “in Bitcoin-Block 980.194 festgehalten” says the timestamp was recorded in the block, rather than that the block attests to it.  
  Proposed fix: Etwa 35 Minuten später wurde der Zeitstempel durch Bitcoin-Block 980.194 belegt.
- **F27** (critical, segment 199): “die Ergebnisse beider Tests in beiden Hälften” treats the exploratory values as results of formal tests, then says that the exploratory half is not a second test. The English distinguishes the tested results from what the exploratory values would be called under the same rules.  
  Proposed fix: <b>Exploration gegenüber Bestätigung:</b> In der Bestätigungshälfte lautete das Ergebnis bei beiden Tests „ausgeschlossen“. Die Werte der Explorationshälfte würden nach denselben Regeln ebenfalls so eingeordnet; diese Hälfte ist kein zweiter Test.
- **F28** (critical, segment 200): “der mittlere Überschuss … betrug … 5,1 % langsamer” makes it unclear what the percentage measures: an excess cannot itself be slower. The 5.1% describes how much longer the block sequence took on the last day on the H1 measure.  
  Proposed fix: Von 2018 bis 2021 (Blöcke 500.000 bis 699.999; die Jahresabschnitte sind durch die Blockhöhen 225.000, 500.000 und 700.000 abgegrenzt) dauerte die Blockfolge am letzten Tag in der getesteten Hälfte nach dem H1-Maß im Mittel 5,1 % länger (49 Zeiträume).
- **F29** (major, segment 215): “Großteil der Rechenleistung” suggests a large share rather than a majority. “würde diesen Angriff schließen” does not clearly express that the proposed change would prevent the attack.  
  Proposed fix: „mit der Mehrheit der Rechenleistung“ und „würde diesen Angriff verhindern“
- **F30** (critical, segment 265): “Oder einige Pools verschoben Zeitstempel, die meisten nicht” can be read as a claim about what some pools actually did. The English explicitly presents it as a hypothetical.  
  Proposed fix: Oder nehmen wir an, dass einige Pools Zeitstempel verschoben, die meisten aber nicht.
- **F31** (major, segment 266): “könnten beides hervorbringen” can imply that the software or pool conventions produce both changes together. The English says either change could arise on its own and raise the measure.  
  Proposed fix: Jede der beiden Abweichungen könnte durch die Mining-Software oder durch übliche Abläufe der Pools am Übergang zwischen zwei Zeiträumen entstehen.
- **F32** (critical, segment 268): “unterscheiden könnte” weakens “would tell these apart.” Conversely, “Absicht aber nicht belegen” can imply that the comparison would provide no evidence of intent, whereas the English says it would not prove intent.  
  Proposed fix: Unterscheiden ließen sich diese Möglichkeiten anhand der Blockzahlen und Zeitstempel je Pool rund um jede Anpassung, verglichen mit den Ankunftszeiten der Blöcke, die andere Knoten unabhängig aufgezeichnet haben. Das könnte Verhaltensweisen sichtbar machen, die der Mittelwert verbirgt; eine Absicht ließe sich damit aber nicht beweisen.
- **F33** (major, segment 276): “mehrere, die sich gegenseitig aufheben, würden nicht sichtbar werden” makes the pools themselves cancel out or go unseen. The limitation is that their actions may not be detectable when their effects offset one another.  
  Proposed fix: Die Handlungen eines einzelnen Pools, der allein vorgeht, wären ebenso wenig erkennbar wie die Handlungen mehrerer Pools, deren Effekte sich gegenseitig aufheben.
- **F34** (major, segment 284): “Coins” lacks the required first-use gloss. In the citation summary, readers could take it to mean whole bitcoins or different cryptocurrencies rather than separate pieces of bitcoin of any size.  
  Proposed fix: „die Strategie setze Coins (einzelne Stücke Bitcoin beliebiger Größe) Angriffen aus“
- **F35** (critical, segment 285): “vor Bitcoins Schwierigkeitsanpassungen” narrows “at Bitcoin’s difficulty resets” to strictly before the reset. The measures examine the boundary and also use the first block of the next period.  
  Proposed fix: „rund um Bitcoins Schwierigkeitsanpassungen“
- **F36** (major, segment 294): “Der Nachweis ist in Bitcoin-Block 980.194 festgehalten” implies that the proof itself is stored in the block. “die Bestätigungshälfte ausgeführt” also makes the data half, rather than the analysis, the thing that was run.  
  Proposed fix: <b>Protokoll:</b> <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">PF19</a> (SHA-256 <code>6e1fee56…1956</code>), eingefroren im Manifest <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">MANIFEST-2026-12-14-pf19.txt</a> (SHA-256 <code>4826cc57…d59d</code>) mit seinem <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/materials/#protocol">OpenTimestamps-Nachweis</a>, den synthetischen Tests und der Aufteilungsdatei. Bitcoin-Block 980.194 belegt den Zeitstempel, noch bevor die Analyse mit der Bestätigungshälfte ausgeführt wurde.
- **F37** (major, segment 310): “Externe KI-Prüfung, Methodik und Redaktion” reads like a list of three items rather than one external AI review covering both methods and editorial matters.  
  Proposed fix: Externe KI-Prüfung der Methodik und der redaktionellen Darstellung (KI-Prüfung, kein Peer-Review)

## Could not verify

- Whether the cited German page title and linked measure names match the canonical wording on their destination pages; those pages were not supplied.
- Whether “height” and “time” are literal dataset column names or descriptions of the columns; the dataset header was not supplied.
