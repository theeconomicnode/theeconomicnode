# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fcfe4dfbb2f3412a7c78991bb5769edf4e1bc9cdcc5840b7e2498a9c5aae72df`; 25755 tokens in, 9930 out; about $0.15.

Segments reviewed this round: [2, 5, 13, 15, 16, 21, 22, 29, 35, 42, 45, 46, 47, 53, 58, 64, 69, 70, 83, 89, 92, 94, 96, 101, 105, 118, 120, 125, 131, 132, 133, 140, 143, 145, 146, 180, 184, 185, 187, 190, 194, 195, 196, 197, 198, 199, 201, 203, 232, 234, 237, 241, 246, 247, 252, 253, 266, 268, 270, 278, 286, 296, 299, 300, 302, 303, 304, 307, 310, 331, 352, 355] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. Several passages change what a number refers to, what a statistical check was meant to establish, or which part of the result remains unresolved.

## Findings

- **F1** (major, segment 2): In the standalone description, “Insgesamt weniger Bitcoin” omits what happened to the bitcoin. It can be read as saying there was less bitcoin in total, rather than that less was spent.  
  Proposed fix: Zuletzt wurden kleine Bitcoin-Coins häufiger ausgegeben als gleich alte Coins in den Jahren 2013–16. Insgesamt wurde weniger Bitcoin ausgegeben. Wie viel davon auf das Alter der Coins zurückgeht, ist nicht geklärt.
- **F2** (critical, segment 13): “Zwei Dritteln davon” points back to the explicitly historical “damals vorhandenen Bitcoin-Betrag.” The recent two-thirds figure is relative to the stock in the recent period, not the stock in 2016–17.  
  Proposed fix: Der pro Jahr ausgegebene Bitcoin-Betrag entsprach 2016–17 fast dem gesamten damals vorhandenen Bitcoin-Betrag. Zuletzt entsprach er etwa zwei Dritteln des jeweils vorhandenen Bitcoin-Betrags.
- **F3** (critical, segment 15): “Prüfung darauf, ob es bloß Zufall sein könnte” does not make clear what passing the check meant. The English says the check was designed to rule out chance and that the result cleared it only just.  
  Proposed fix: Der Befund zu kleinen Coins ist nur schwach gestützt: Er hat die Prüfung, mit der wir Zufall als Erklärung ausschließen wollten, nur knapp bestanden.
- **F4** (critical, segment 47): “Bereits vorhandenen Bitcoin-Bestand” drops “made in earlier years”; it can include bitcoin created earlier in the same year.  
  Proposed fix: Vom Bitcoin-Bestand aus früheren Jahren wurde zuletzt pro Jahr ein geringerer Anteil ausgegeben als 2016–17
- **F5** (major, segment 70): “Um beides auseinanderzuhalten” limits the follow-up to the two points in the preceding sentence. The English refers back to the alternative explanations, including those for the small-coin result, as the reference to transaction types makes clear.  
  Proposed fix: Um diese Erklärungen auseinanderzuhalten, müsste man untersuchen, bei welchen Arten von Transaktionen kleine Coins ausgegeben werden, und zusätzlich einen späteren Zeitraum auswerten, der hier nicht berücksichtigt wurde.
- **F6** (major, segment 101): “Diese Studie” can be read as the current study. The English explicitly attributes the first measure to the linked study and the age comparison to the current one.  
  Proposed fix: Die verlinkte Studie misst, wie stark Coins jeder Größe bewegt werden. Die vorliegende Studie trennt das Alter der bestehenden Coins davon, wie oft Coins eines bestimmten Alters ausgegeben werden. Ihr Befund: Kleine Coins werden im selben Alter häufiger ausgegeben als früher.
- **F7** (major, segment 118): “Reine Alterungsprognose” sounds like a forecast of how the stock will age. M is a predicted spending rate for the quarter using its observed age mix and the reference rates.  
  Proposed fix: einer allein aus der Altersmischung und den Referenz-Hazards berechneten Umschlagsrate M (Altersmischung dieses Quartals × H)
- **F8** (critical, segment 118): “Abstand zum höheren Residuum der beiden anderen Größen” selects the comparator by its residual. The English selects it by coin size.  
  Proposed fix: Abstand zum Residuum der größeren der beiden anderen Größenklassen +0,22 (+0,14 bis +0,33)
- **F9** (major, segment 120): “Korrekturverlauf” suggests a chronology of changes rather than the published record of the correction on exact quarter-start data that supersedes the first run.  
  Proposed fix: Ein eingefrorener Test (P016c), nicht blind. Die dokumentierte Korrektur auf Grundlage exakter Daten zum Quartalsbeginn ersetzt den ersten Lauf mit dem Bin-Start-Proxy. Sowohl der erste Lauf als auch die Korrektur sind veröffentlicht.
- **F10** (critical, segment 125): “Nicht zu jedem Quartalsbeginn … abgeglichen” can mean the check was done at some quarter starts but not others. The quarter start is the reference date for the stock and issuance figures; the check itself was done after publication.  
  Proposed fix: Vor der Veröffentlichung wurden die Bestandssummen zu Quartalsbeginn nicht mit der jeweils bis dahin erzeugten Bitcoin-Menge abgeglichen. Bei diesem Abgleich wurde nach der Veröffentlichung der Loader-Fehler aus dem Jahr 2009 entdeckt.
- **F11** (critical, segment 131): “Zum höheren Residuum der beiden anderen Größenklassen” assigns the +0,22 gap to whichever group had the higher residual, not to the larger of the two size classes as stated in the English.  
  Proposed fix: der Abstand zum Residuum der größeren der beiden anderen Größenklassen betrug +0,22 (+0,14 bis +0,33).
- **F12** (critical, segment 133): “Die Hypothese damit aber nicht widerlegt” substitutes a general statement about not disproving the hypothesis for the specific result that the interval neither meets nor rules out the threshold.  
  Proposed fix: Das Kriterium einer Untergrenze von mindestens 0,5 ist nicht erfüllt; das Intervall schließt Anteile von 0,5 oder mehr aber auch nicht aus. In 12 von 27 Spezifikationen liegt der geschätzte Anteil bei mindestens der Hälfte.
- **F13** (major, segment 180): “Schnell umlaufende Outputs” suggests that the same outputs circulate repeatedly. The relevant outputs were created just after a quarter began and then spent soon after.  
  Proposed fix: Mit dem Proxy des ersten Laufs ergaben sich für dieselben Zeiträume 1,85 und 1,06: Der Proxy verdoppelte das Niveau ungefähr, weil er Outputs mitzählte, die kurz nach Beginn des jeweiligen Quartals erzeugt und bald darauf ausgegeben wurden.
- **F14** (major, segment 185): “Externe KI-Methodenprüfung” can mean an external review of AI methods. The disclosure says the study’s methods were reviewed by AI.  
  Proposed fix: eine externe KI-Prüfung der Studienmethodik
- **F15** (major, segment 196): “Vollständig verbraucht” can suggest to a general reader that the bitcoin is destroyed. The English describes the original output being used in full by a later transaction.  
  Proposed fix: Jeder Coin entsteht in einer Transaktion und wird in einer späteren Transaktion als Ganzes ausgegeben.
- **F16** (critical, segment 197): “Im Wert eines Zehntels dieser Coins” and “im Wert von 40 % dieser Coins” do not clearly identify the denominator. The example uses fractions of the total bitcoin amount in the starting coins, not fractions of their number.  
  Proposed fix: Wird im Quartal zum Beispiel ein Zehntel des gesamten Bitcoin-Betrags dieser Coins ausgegeben, beträgt die Jahresrate 0,4. In diesem Tempo würden in einem Jahr 40 % dieses Bitcoin-Betrags ausgegeben.
- **F17** (critical, segment 201): “Über dem höheren Residuum der beiden anderen Gruppen” selects the comparator by the residual rather than by the size class named in the English.  
  Proposed fix: (bei kleinen Coins lag der Wert pro Jahr um +0,22 über dem Wert für die größere der beiden anderen Größenklassen, Spanne +0,14 bis +0,33)
- **F18** (critical, segment 237): “1 % bis 32 % unter diesem Wert” leaves it unclear whether the interval is relative to the 2016–17 rate or to the estimate just stated. Both ends of the interval are relative to the 2016–17 rate.  
  Proposed fix: Sie wäre etwa 18 % niedriger gewesen als in den Jahren 2016–17; die Spanne reicht von 1 % bis 32 % unter dem Niveau von 2016–17.
- **F19** (critical, segment 300): “Bereits vorhandenen Bitcoin-Bestand” drops “made in earlier years” in the standalone caption, widening the stated scope to potentially include bitcoin created earlier in the same year.  
  Proposed fix: <b>Vom Bitcoin-Bestand aus früheren Jahren wurde zuletzt pro Jahr ein geringerer Anteil ausgegeben als 2016–17.</b>
- **F20** (major, segment 302): “In Anteilen, die die Belege nicht klären” is attached so loosely that it can be read as referring to spending fractions within age groups. What remains unresolved is the split between the two explanations for the fall in the amount moved.  
  Proposed fix: Beim bewegten Bitcoin-Betrag sind die Ergebnisse sowohl mit einem älteren Coin-Bestand als auch damit vereinbar, dass in den einzelnen Altersgruppen ein geringerer Anteil des Bitcoin-Betrags ausgegeben wurde. Wie viel des Rückgangs auf welchen der beiden Faktoren zurückgeht, bleibt ungeklärt.
- **F21** (critical, segment 310): “Ohne dass sich klären ließ, wie groß er tatsächlich ist” turns the specific unresolved half-share result into a generic statement that the true share is unknown. The study could not settle whether the share reaches the half threshold.  
  Proposed fix: Ein erster Lauf deutete darauf hin, dass der Rückgang überwiegend auf ältere Coins zurückging. Als wir genau erfassten, welche Coins zu Beginn jedes Zeitraums existierten, sank der geschätzte Anteil auf etwa die Hälfte. Ob er mindestens die Hälfte erreicht, blieb ungeklärt.
- **F27@r1** (critical, segment 121): “überschreiten musste” defines a strict inequality, although the stated protocol rules allow equality at the threshold.  
  Proposed fix: Eine „Schwelle“ ist der Grenzwert, an dem das Intervall einer Schätzung nach der jeweiligen Testregel gemessen wurde.

## Could not verify

- The chart itself was not supplied. In segments 270, 278 and 286, “jumps by ten” could describe a tenfold step or an additive step; the explanation in segment 286 favors a tenfold step, but the axis labels would settle it.
- The residuals for both comparison classes were not supplied, so it is not possible to tell whether the larger size class also happened to have the higher residual in segments 118, 131 and 201.
- The destination heading for “Methods and full results” and the displayed title of the chart cited in segment 234 were not supplied, so their exact German wording could not be checked.
