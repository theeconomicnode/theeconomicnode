# Translation review: /de/work-with-us/sample-complex/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d0dd59f9938188d45081b59ef96f56dc185bb8a70dc197f89cb2e7dcd6d37c39`; 23847 tokens in, 9886 out; about $0.07.

## Verdict

Only after the fixes below. The German text changes some of the comparisons, obscures several limits on what was measured or reproduced, and makes the chart’s pooled estimate sound like a sum.

## Findings

- **F1** (major, segment 1): In the standalone title, “runde Beträge in Bitcoin” suggests that the amounts are round when expressed in BTC. The English title does not specify that unit for roundness.  
  Proposed fix: Runde Beträge bei Bitcoin: Beispielbericht einer komplexen Untersuchung
- **F2** (major, segment 2): “Beispiel einer Komplexen Untersuchung” presents the investigation itself as the sample. The English description identifies the page as a sample report.  
  Proposed fix: Ein Beispielbericht für eine komplexe Untersuchung: Ein Kunde fragt, ob Bitcoin-Beträge runden Dollarwerten entsprechen. Grundlage ist unsere eigene veröffentlichte Studie.
- **F3** (major, segment 4): “Eine beauftragte Forschungsfrage” makes the question itself sound like the commissioned deliverable. The commission is to investigate the question.  
  Proposed fix: Komplexe Untersuchung · Beispielbericht · Eine Beispielfrage für einen Forschungsauftrag
- **F4** (major, segment 5): “Umfang und Ablauf eines Auftrags” drops the link’s reference to the different sizes of engagement.  
  Proposed fix: <a href="/work-with-us/">Auftragsgrößen und Ablauf eines Auftrags ansehen</a>.
- **F5** (major, segment 6): “Die Frage, die ein Kunde beauftragt hat” says the client commissioned a question rather than commissioning work to answer it.  
  Proposed fix: Die Frage, die ein Kunde untersuchen ließ
- **F6** (critical, segment 10): “Uns die Veröffentlichung untersagen” says the client could not forbid publication. The English says the client could not stop publication, whether by forbidding it or otherwise.  
  Proposed fix: oder die Veröffentlichung verhindern.
- **F7** (critical, segment 14): “Deutlich häufiger als runde Werte in Euro, Yen, Pfund oder Yuan” compares raw frequencies across currencies. The English compares how much more common round values were than their neighboring amounts.  
  Proposed fix: Bei Bitcoin-Beträgen unter 10.000 $ waren runde Dollarwerte von 2020 bis November 2026 häufiger als benachbarte Beträge. Dieser Unterschied war bei Dollarwerten deutlich größer als bei runden Werten in Euro, Yen, Pfund oder Yuan.
- **F8** (critical, segment 14): “Kein Beleg dafür” says the pattern is not evidence of dollar pricing. The English says it is not proof of dollar pricing.  
  Proposed fix: Das ist ein Muster in den Beträgen, kein Beweis dafür, dass irgendetwas in Dollar bepreist wurde.
- **F9** (critical, segment 14): “Das Ergebnis … wiederholt eine frühere Studie” suggests the earlier study itself was repeated. The English says the result repeats an earlier finding on the same blockchain, which is why it is not new evidence.  
  Proposed fix: Das Ergebnis für Beträge unter 10.000 $ entspricht dem Ergebnis einer früheren Studie von uns auf derselben Blockchain. Es ist daher eine Konsistenzprüfung und kein neuer Beleg.
- **F10** (critical, segment 17): “Alle 11 veröffentlichten Tabellen, Diagramme und die Ergebnisdatei” can be read as 11 tables plus the other files. As segment 142 makes clear, 11 is the total file count.  
  Proposed fix: Bei der erneuten Ausführung des eingefrorenen Codes mit den veröffentlichten Tageszählungen wurden alle 11 veröffentlichten Dateien – Tabellen, Diagramme und die Ergebnisdatei – Byte für Byte reproduziert.
- **F11** (major, segment 18): “Mit einer beiseitegelegten Entdeckungsstichprobe” does not clearly tell readers that the sample used for exploration was excluded from this measurement.  
  Proposed fix: Die veröffentlichte Studie hat dies anhand der infrage kommenden Outputs von etwa 99 % der Transaktionen im Untersuchungszeitraum (2.526 Tage) gemessen. Die Stichprobe für die explorative Auswertung blieb dabei unberücksichtigt.
- **F12** (major, segment 18): “Unter den lesbaren Zellen” suggests that some table entries were physically illegible. The restriction is to results that can be interpreted.  
  Proposed fix: Im Vergleich mit den erfundenen Wechselkursen hob sich unter den interpretierbaren Ergebnissen nur der Euro im Zeitraum von 2023 bis November 2026 ab, und zwar knapp.
- **F13** (major, segment 20): The standalone alt text opens with “Dollar-Überschuss,” which does not tell a general reader what was counted and can sound like a surplus of dollars.  
  Proposed fix: Wie viel häufiger Bitcoin-Beträge nahe an runden Dollarwerten lagen als erwartet, nach Betragsgröße, 2020 bis November 2026, in Prozent der infrage kommenden Outputs (Beträge, die Bitcoin-Transaktionen erzeugen).
- **F14** (critical, segment 20): “Die Summe unter 10.000 $” labels 2,72 as a sum. It is the estimate for all amounts under the threshold taken together, not the sum of the estimates for the separate bands.  
  Proposed fix: Für alle Beträge unter 10.000 $ zusammengenommen beträgt der Schätzwert 2,72; das Intervall reicht von 2,57 bis 2,88.
- **F15** (major, segment 27): “Dollar-Überschuss nach Betragsgröße” does not identify the measured pattern when the caption is read on its own.  
  Proposed fix: Wie viel häufiger Bitcoin-Beträge nahe an runden Dollarwerten lagen als erwartet, nach Betragsgröße, in Prozent der infrage kommenden Outputs (Beträge, die Bitcoin-Transaktionen erzeugen; null bedeutet kein Muster).
- **F16** (critical, segment 27): “95-%-Intervall der Summe unter 10.000 $” misidentifies the quantity shown by the shading. The interval is for the pooled estimate, not a sum.  
  Proposed fix: Der schattierte Streifen zeigt das 95-%-Intervall für den Schätzwert über alle Beträge unter 10.000 $ hinweg.
- **F17** (major, segment 32): The cited study title appears only in English. The glossary requires the exact English title followed by the German title in square brackets. “Die öffentliche Blockchain, gelesen von … [der] Studie” also obscures that the authors analyzed the blockchain for the cited study.  
  Proposed fix: <strong>Beleg.</strong> Die öffentliche Blockchain, die wir für unsere am 19. Dezember 2026 veröffentlichte Studie „Do Bitcoin amounts match round dollar figures, like $50?“ [Entsprechen Bitcoin-Beträge runden Dollarwerten wie 50 $?] ausgewertet haben, samt dem eingefrorenen Protokoll, dem Code und den Daten dieser Studie. In einem echten Auftrag vereinbaren wir den Umfang mit dem Kunden und bestimmen, was sich anhand öffentlicher Daten feststellen lässt.
- **F18** (critical, segment 34): “Outputs … abzüglich der Zahl … geteilt durch alle … Outputs” does not clearly identify the two counts being subtracted or say that the division applies to their difference. That can change how readers reconstruct the metric.  
  Proposed fix: <strong>Messgröße.</strong> Der Überschussanteil in Prozentpunkten: Gezählt werden die Outputs, deren Betrag zum Tagesschlusskurs höchstens 1 % von einem runden Betrag (dem 1-, 2-, 2,5- oder 5-Fachen einer Zehnerpotenz) abweicht. Davon wird die Anzahl abgezogen, die anhand der Bereiche in 3 % bis 5 % Abstand zu erwarten ist. Die Differenz wird durch die Anzahl aller infrage kommenden Outputs geteilt. Angegeben wird der Wert für Beträge unter 10.000 $ sowie nach Betragsgröße.
- **F19** (major, segment 48): “Spitzenergebnis” sounds like praise for an exceptional result. The English refers to the highest category in the study’s decision rule.  
  Proposed fix: die Entscheidungsregel: Bestehen alle drei Tests, gilt die höchste Ergebniskategorie der Studie; bestehen nur H1 und H2, gilt eine engere; besteht nur H1, ergibt sich ein Teilergebnis; scheitert H1, liegt keines dieser Ergebnisse vor.
- **F20** (major, segment 56): The eligibility threshold uses “sats” without the glossary’s required first-use definition, leaving a general reader without the unit.  
  Proposed fix: Berücksichtigt wurden Outputs von mindestens 1.000 sats (ein sat ist ein Hundertmillionstel eines Bitcoins), sofern es sich nicht um OP_RETURN-Outputs (Daten) handelte.
- **F21** (major, segment 58): “1-zu-100-Entdeckungsstichprobe” is opaque about what was set aside and why. This was the one-in-a-hundred sample for exploratory work.  
  Proposed fix: Für die explorative Auswertung wurde eine Stichprobe von 1 von 100 Transaktionen (10.059.755 Transaktionen) beiseitegelegt. 995.869.608 Transaktionen wurden ausgelesen.
- **F22** (critical, segment 62): “EZB-Referenzkurse” omits that the reference rates are euro rates.  
  Proposed fix: Täglicher US-Dollar-Schlusskurs von Bitview und Euro-Referenzkurse der EZB, wobei der letzte Kurs über Wochenenden und Feiertage fortgeschrieben wird.
- **F23** (critical, segment 72): “Der Euro … wird berichtet, aber nicht gelesen” makes the limitation sound like a failure to read the data. The results are reported but deliberately not interpreted because of the known artefact.  
  Proposed fix: Die Ergebnisse für den Euro von 2020 bis 2022 werden angegeben, aber nicht interpretiert, weil die Methode dort ein bekanntes Artefakt hinterlässt.
- **F24** (major, segment 74): “Histogramme je Output” suggests a separate histogram for each individual output rather than histograms at the individual-output level.  
  Proposed fix: Histogramme auf Ebene einzelner Outputs sowie die Preis- und Kursdateien in der verwendeten Form.
- **F25** (critical, segment 94): “Es liegt nicht an einem Jahr” suggests a claim about what caused the pattern. The English says that the pattern was not confined to one year.  
  Proposed fix: <strong>Das Muster beschränkt sich nicht auf ein einzelnes Jahr.</strong>
- **F26** (critical, segment 97): In “und sie mindestens 0,1 Punkte beträgt,” the feminine pronoun refers to the cell or signature, not the masculine “Schätzwert.” It is the estimate that must meet the threshold.  
  Proposed fix: Ein sekundäres Ergebnis zählt nur dann als Signatur, wenn sein Intervall über null liegt und sein Schätzwert sowohl über den Schätzwerten aller 16 Placebos liegt als auch mindestens 0,1 Prozentpunkte beträgt.
- **F27** (critical, segment 102): “Placebos, die gleich groß sind” counts exact ties only. The decision rule in segment 97 makes clear that placebos with estimates at least as large are counted.  
  Proposed fix: Placebos mit mindestens gleich hohem Schätzwert
- **F28** (critical, segment 107): “Nicht gelesen” suggests that the observations were not read. This is a result label indicating that the reported estimate was not interpreted.  
  Proposed fix: nicht interpretiert
- **F29** (major, segment 119): “Obergrenze über der Untergrenze” can be read as comparing the two ends of the same interval. The comparison is between the interval’s upper bound and the minimum required for a signature.  
  Proposed fix: keine erkannt (Intervallobergrenze über dem Mindestwert für eine Signatur)
- **F30** (major, segment 131): “Obergrenze über der Untergrenze” can be read as comparing the two ends of the same interval. The comparison is between the interval’s upper bound and the minimum required for a signature.  
  Proposed fix: keine erkannt (Intervallobergrenze über dem Mindestwert für eine Signatur)
- **F31** (major, segment 136): “Die Studie berichtet diese Zellen als beschreibend, ohne Korrektur über sie hinweg” obscures the statistical limitation: these are descriptive results without adjustment for the multiple comparisons.  
  Proposed fix: Die Studie gibt diese Werte rein deskriptiv an, ohne Korrektur für die Mehrfachvergleiche.
- **F32** (critical, segment 137): “3 seiner 16 Placebos sind ebenso groß” presents the three placebos as ties. The comparison counts any placebo estimate at least as large as the yuan estimate.  
  Proposed fix: Das Intervall für den Yuan liegt über null, aber 3 seiner 16 Placebos erreichen oder übertreffen den Schätzwert für den Yuan. Deshalb lautet die Einordnung „keine erkannt“.
- **F33** (critical, segment 138): “Nur an Werktagen (1.804 Tage)” can include Saturdays in German. The check used weekdays, Monday through Friday.  
  Proposed fix: Beschränkt auf Montag bis Freitag (1.804 Tage) liegen die Schätzwerte für H1 bei 2,54, für H2 bei 2,31 und für H3 bei 2,58 Prozentpunkten; alle drei Tests werden weiterhin bestanden.
- **F34** (major, segment 138): “Bitcoin-runden Beträgen” is an opaque calque. The proposed explanation depends on the amounts being round in BTC rather than in dollars.  
  Proposed fix: Nach Einschätzung der Studie ist das mit der Erklärung vereinbar, dass der kleine Überschuss bei großen Beträgen auf Beträge zurückgeht, die in BTC rund sind. Das Weglassen ganzer Tage klärt die Frage jedoch nicht.
- **F35** (critical, segment 145): “Werktage” can include Saturday, and “Alle drei Tests werden weiterhin bestanden, nur an Werktagen und mit …” can imply that the tests pass only under those conditions or that the two checks were combined. The English reports that the tests still pass in each check.  
  Proposed fix: Das Protokoll sah keine Wochenendtage vor, doch der Lauf nutzte alle 2.526 Tage; eine Prüfung mit Daten nur von Montag bis Freitag steht in Abschnitt 4. … Alle drei Tests werden weiterhin bestanden, sowohl bei der Beschränkung auf Montag bis Freitag als auch bei der Prüfung mit Blöcken aufeinanderfolgender Monate.
- **F36** (major, segment 145): “Bänder mit wörtlichen Prozentwerten” can sound like a distinction about how the percentages are written. The limitation concerns using direct percentage distances instead of logarithmic distances.  
  Proposed fix: Die Bandgrenzen wurden nicht mit direkten prozentualen Abständen zum runden Betrag neu berechnet; laut Studie würden sich die äußeren Grenzen dadurch um höchstens ein Viertelprozent des runden Betrags verschieben.
- **F37** (major, segment 154): “Den Schwankungen des Wechselkurses” drops the reference to the dollar, leaving it unclear which exchange rate the proposed follow-up would track.  
  Proposed fix: ob runde Dollarbeträge den Wechselkursschwankungen des Dollars folgen
- **F38** (critical, segment 158): “Gleichmäßig verteilt” implies a uniform distribution, a stronger assumption than a locally smooth distribution. “Verzerrt” also suggests statistical bias, whereas the English only says the estimate would be off.  
  Proposed fix: Das Zufallsniveau wird aus Beträgen unmittelbar neben jeder runden Zahl geschätzt. Dabei wird vorausgesetzt, dass die Verteilung der Beträge auf dieser Skala keine abrupten Sprünge aufweist. Trifft diese Annahme nicht zu, wäre der geschätzte Überschuss unzutreffend.

## Could not verify

- The official German title of the study cited in segment 32 was not supplied; the bracketed wording is a proposed translation.
