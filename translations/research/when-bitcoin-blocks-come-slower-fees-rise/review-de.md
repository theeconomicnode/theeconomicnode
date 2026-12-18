# Translation review: /de/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1b721d5beff8eb505f287b76063f06d72ce61d4d8e602f28083631def7c80d6a`; 26793 tokens in, 11384 out; about $0.08.

## Verdict

Nur nach den unten genannten Korrekturen als gekennzeichnete Übersetzung veröffentlichen. Mehrere Stellen verändern die statistische Aussage oder ihre Grenzen: Die Richtung eines Zusammenhangs kann als umgekehrt gelesen werden, ein beschreibendes Ergebnis klingt kausal, und einzelne Entscheidungsregeln und Bezugsgrößen sind nicht eindeutig wiedergegeben.

## Findings

- **F1** (major, segment 8): „Die günstigsten Transaktionen bewegten sich am stärksten“ lässt offen, was sich änderte. Gemeint sind die Gebührensätze, nicht die Transaktionen selbst.  
  Proposed fix: <b>Von 2016 bis 2024 lag der typische Gebührensatz etwa 36 % höher, wenn Blöcke 10 % langsamer kamen. Bei den günstigsten Transaktionen änderte sich der Gebührensatz am stärksten.</b>
- **F2** (major, segment 11): „Lag der typische Gebührensatz bei etwa 36 % höher“ vermischt einen Wert von 36 % mit einem Anstieg um 36 %.  
  Proposed fix: lag der typische Gebührensatz um etwa 36 % höher
- **F3** (major, segment 15): „Abschnitte der Geschichte … neu gezogen“ macht nicht deutlich, dass wiederholt Stichproben aus den historischen Daten gezogen werden.  
  Proposed fix: Diese Intervalle zeigen, wie stark sich jede Schätzung verändert, wenn verschiedene Zeitabschnitte aus den Daten von 2016 bis 2024 für wiederholte Stichprobenziehungen verwendet werden.
- **F4** (critical, segment 19): „Für den genutzten Platz die höchste Gebühr“ kann als höchste Gesamtgebühr gelesen werden. Das Auswahlkriterium ist die Gebühr je Einheit des beanspruchten Platzes. Außerdem ist „sats“ unverändert zu übernehmen.  
  Proposed fix: Jeder Block bietet nur begrenzt Platz, und Miner nehmen überwiegend die Transaktionen auf, die je Einheit des von ihnen beanspruchten Blockplatzes am meisten zahlen, also den höchsten <b>Gebührensatz</b> (gemessen in sats pro Einheit Blockplatz; ein sat ist ein Hundertmillionstel eines Bitcoins).
- **F5** (critical, segment 31): „Bleibt der Zusammenhang weiterhin deutlich“ sagt, dass der Zusammenhang erkennbar bleibt. „Still leaves a strong relationship“ sagt, dass er auch nach dem Ausschluss eines Jahres stark bleibt.  
  Proposed fix: Lässt man eines der Jahre von 2016 bis 2024 weg, bleibt der Zusammenhang stark, unabhängig davon, welches Jahr man weglässt.
- **F6** (major, segment 39): „Der angepasste Zusammenhang“ lässt offen, dass die Linie die anhand der Daten geschätzte Beziehung darstellt.  
  Proposed fix: Orange Linie: der anhand der Daten geschätzte Zusammenhang.
- **F7** (major, segment 45): „Der angepasste Zusammenhang“ lässt offen, dass die Linie die anhand der Daten geschätzte Beziehung darstellt.  
  Proposed fix: Orange Linie: der anhand der Daten geschätzte Zusammenhang.
- **F8** (major, segment 46): „Von links nach rechts kamen die Blöcke schneller als in der Vorperiode“ kann so gelesen werden, als zeigten auch Punkte links eine Beschleunigung. Die Achsen zeigen Veränderungen gegenüber der Vorperiode. „Angepasste Zusammenhang“ benennt die geschätzte Beziehung nicht klar.  
  Proposed fix: <b>So lesen Sie das Diagramm:</b> Jeder Punkt steht für ein Paar aufeinanderfolgender Perioden. Nach rechts nimmt die Veränderung des Blocktempos gegenüber der Vorperiode zu, nach oben die Veränderung des Median-Gebührensatzes. Die Punkte verteilen sich von links oben nach rechts unten: Langsamere Blöcke gingen mit höheren Gebühren einher. Die Linie zeigt den unter Berücksichtigung des Bitcoin-Preises geschätzten Zusammenhang.
- **F9** (major, segment 64): „Wer bereits viel zahlte“ wechselt von Transaktionen zu Personen. „Those“ bezieht sich hier auf die zuvor genannten Transaktionen.  
  Proposed fix: Transaktionen, die bereits hohe Gebührensätze boten, wurden ohnehin aufgenommen.
- **F10** (major, segment 66): „An derselben Geschichte“, „an ungesehenen Daten“ und „wird 2027 verwenden“ geben den Unterschied zwischen der erneuten Prüfung derselben Daten und dem geplanten Test mit neuen Daten nicht klar wieder.  
  Proposed fix: Im endgültigen Durchlauf wurden die Regeln anhand derselben historischen Daten geprüft; es war kein unabhängiger Test mit zuvor nicht eingesehenen Daten. Für die erste echte Prüfung mit Daten außerhalb der bisherigen Stichprobe werden Daten aus dem Jahr 2027 verwendet.
- **F11** (critical, segment 68): „Die Reaktion war, wenn überhaupt, schwächer“ kann die Existenz der Gebührenreaktion selbst infrage stellen. Der Vorbehalt bezieht sich darauf, ob sich die Reaktion mit der Konzentration änderte.  
  Proposed fix: In beiden Fällen wiesen die Schätzungen in die entgegengesetzte Richtung zur Vorhersage der Verknappungshypothese: Wenn die Schätzungen überhaupt auf einen Unterschied hindeuteten, dann auf eine schwächere Reaktion bei stärker konzentriertem Mining.
- **F12** (major, segment 74): „Konzentration (niedrig)“ klingt nach einer Gruppe mit tatsächlich niedriger Konzentration. Gemeint ist das untere der beiden Zuordnungsszenarien.  
  Proposed fix: Konzentration (untere Grenze)
- **F13** (major, segment 75): „Konzentration (hoch)“ klingt nach einer Gruppe mit tatsächlich hoher Konzentration. Gemeint ist das obere der beiden Zuordnungsszenarien.  
  Proposed fix: Konzentration (obere Grenze)
- **F14** (major, segment 80): „Konzentration (niedrig)“ klingt nach einer Gruppe mit tatsächlich niedriger Konzentration. Gemeint ist das untere der beiden Zuordnungsszenarien.  
  Proposed fix: Konzentration (untere Grenze)
- **F15** (major, segment 81): „Konzentration (hoch)“ klingt nach einer Gruppe mit tatsächlich hoher Konzentration. Gemeint ist das obere der beiden Zuordnungsszenarien.  
  Proposed fix: Konzentration (obere Grenze)
- **F16** (critical, segment 83): „Die hohe Messung liegt vollständig rechts von null“ und „die niedrige Messung schneidet … die Null“ benennen weder die beiden Zuordnungsszenarien noch die Intervalle klar. Für die Entscheidung ist die Lage der Intervalle maßgeblich, nicht die Lage der Punktschätzungen.  
  Proposed fix: Bei der Konzentration verlangte unsere Regel, dass beide Messvarianten übereinstimmen: Das Intervall für die obere Konzentrationsgrenze liegt vollständig rechts von null (eine schwächere Reaktion, also das Gegenteil dessen, was die Verknappungshypothese vorhersagt). Das Intervall für die untere Konzentrationsgrenze schließt dagegen null ein. Deshalb bleibt auch diese Frage offen.
- **F17** (critical, segment 87): „Da die Preise an diese Untergrenze gebunden waren“ macht die Untergrenze zur Ursache der fehlenden klaren Reaktion. Genau diese Kausalaussage schließt der englische Absatz aus.  
  Proposed fix: Die Preise verharrten an dieser Untergrenze. Die Mediangebühr zeigte keine klare Reaktion auf das Blocktempo (26 Periodenpaare; eine Reaktion von etwa 0 % je 1 % Veränderung des Blocktempos).
- **F18** (critical, segment 90): „Das Tempo der Blöcke bestimmt das Mining“ wird in der üblichen Lesart als Umkehrung des Zusammenhangs verstanden: Im Englischen bestimmt das Mining das Blocktempo.  
  Proposed fix: Das Blocktempo wird durch das Mining bestimmt, das seinerseits auf den Bitcoin-Preis reagiert.
- **F19** (major, segment 92): „Der einzige Test … wird aus den Zeiträumen des Jahres 2027 kommen“ übernimmt die englische Konstruktion wörtlich und lässt den Bezug zwischen den Perioden, den Daten und dem Test undeutlich.  
  Proposed fix: Der einzige Test mit Daten, die noch niemand gesehen hat, wird die Daten der Schwierigkeitsperioden von 2027 verwenden.
- **F20** (major, segment 96): „Unser Test der Konzentration blieb unklar“ kann heißen, dass der Test selbst unklar war. „In die entgegengesetzte Richtung einer Beschränkung“ lässt zudem den entscheidenden Bezug zur Vorhersage der Verknappungshypothese weg.  
  Proposed fix: Der Test zur Konzentration lieferte kein eindeutiges Ergebnis. Eine zusätzliche Prüfung, die den Zeitverlauf berücksichtigte, deutete in die entgegengesetzte Richtung zur Vorhersage der Verknappungshypothese.
- **F21** (major, segment 103): „Auch in den Perioden von 2027“ lässt „Tested on“ aus. Gefragt wird ausdrücklich, ob sich der Befund in einem Test mit diesen neuen Daten wieder zeigt.  
  Proposed fix: Zeigt sich auch in einem Test mit den noch von niemandem eingesehenen Daten der Perioden von 2027, dass die Gebühren steigen, wenn Blöcke langsamer kommen?
- **F22** (major, segment 107): „Während Blöcke langsam kommen“ ersetzt das zuvor beobachtete langsamere Blocktempo durch eine gleichzeitig und fortlaufend geltende Bedingung.  
  Proposed fix: Wenn Sie Bitcoin senden und die Blöcke zuletzt langsam eingetroffen sind, rechnen Sie mit höheren Gebühren, besonders wenn Sie üblicherweise das Minimum zahlen.
- **F23** (major, segment 135): „Über das Blockgewicht … bildet“ erklärt die Gewichtung nicht klar. „Eine Analyse an derselben Geschichte“ verschleiert die Wiederverwendung der Explorationsdaten, und „2.000 Ziehungen, Perzentil“ lässt offen, worauf sich „Perzentil“ bezieht.  
  Proposed fix: Die betreffenden Formulierungen: „Gebührensatz-Perzentile aus getblockstats, die Bitcoin Core nach Blockgewicht und ohne die Coinbase-Transaktion berechnet“; „Das Protokoll P020 für die Analyse derselben historischen Daten wurde nach drei Explorationssitzungen mit diesen Daten eingefroren und legt vier Hypothesen mit Entscheidungsregeln fest“; „Die Intervalle werden mit der Perzentilmethode aus einem zirkulären Moving-Block-Bootstrap berechnet (Bootstrap-Blöcke aus 8 Paaren, 2.000 Wiederholungsstichproben).“
- **F24** (major, segment 137): „Analyse an derselben Geschichte“ benennt die Wiederverwendung der Daten nicht verständlich. „Eingeschränkt durch … das Ergebnis am günstigen Ende“ kann so gelesen werden, als gelte der Hauptbefund nur dort. H1b präzisiert, wo der allgemein beobachtete Zusammenhang stärker ist.  
  Proposed fix: Eine eingefrorene Analyse derselben historischen Daten (P020), weder blind noch eine Bestätigung mit zurückgehaltenen Daten: Jeder Block war bereits in der Exploration untersucht worden. Nach der vorab festgelegten Auslegungsregel (H3 ungeklärt: die Aussage auf den Zusammenhang und den Füllgrad eingrenzen; H2 und H1b präzisieren sie) entfällt der Satz zum Füllgrad, weil H2 nicht gestützt ist. Als Schlussfolgerung bleibt der Zusammenhang, ergänzt um das gestützte Ergebnis der vorab festgelegten Prüfung zum günstigen Marktsegment (H1b). Der Füllgrad wird nicht als Befund berichtet.
- **F25** (major, segment 140): „Nicht blind, nicht zurückgehalten“ kann sich auf die Prüfung oder ihre Veröffentlichung beziehen statt auf die Daten. „Prüfungen an untersuchten Daten“ macht nicht ausdrücklich klar, dass die Daten schon vor Festlegung der Prüfungen untersucht waren.  
  Proposed fix: Die Überschrift lautet <b>Nicht blind, ohne zurückgehaltene Daten:</b>. Der spätere Satz lautet: „Das sind vorab festgelegte Prüfungen an bereits untersuchten Daten, keine Bestätigung mit zurückgehaltenen Daten.“
- **F26** (major, segment 141): „Nachdem die Sitzungen 1–3 gesehen worden waren“ klingt, als seien die Sitzungen beobachtet worden. Für die Offenlegung ist entscheidend, dass die Ergebnisse der Exploration bereits eingesehen worden waren.  
  Proposed fix: Die Relevanzschwellen (−0,5 für H1; 25 % der Steigung für H2 und H3) wurden festgelegt, nachdem die Ergebnisse der Explorationssitzungen 1–3 bereits eingesehen worden waren.
- **F27** (critical, segment 143): „Aus bestätigten Blöcken herausfallen“ kann nach einer nachträglichen Entfernung aus bereits bestätigten Blöcken klingen. Der gemeinte Auswahleffekt entsteht, wenn günstigere Transaktionen gar nicht erst aufgenommen werden.  
  Proposed fix: Wenn Transaktionen mit niedrigeren Gebührensätzen nicht mehr in bestätigte Blöcke aufgenommen werden, kann das p10 des Blocks steigen, auch wenn niemand sein Gebot ändert. Sowohl Gebotsänderungen als auch die Auswahl der aufgenommenen Transaktionen sind also mögliche Mechanismen.
- **F28** (major, segment 145): „Batching von Börsen“ benennt nicht, was gebündelt wird. „Bestätigte Gebührensätze“ kann nach validierten Sätzen klingen; bestätigt werden die Transaktionen.  
  Proposed fix: „Batching von Börsen und Dienstnachfrage“ durch „die Bündelung von Transaktionen durch Börsen und die Nachfrage nach Dienstleistungen“ ersetzen; „die Mischung der bestätigten Gebührensätze“ durch „die Verteilung der Gebührensätze bestätigter Transaktionen“ ersetzen.
- **F29** (critical, segment 146): „Keine Stichproben-Intervalle einer Grundgesamtheit“ gibt die Einschränkung nicht verständlich wieder: Die Intervalle messen nicht die Unsicherheit, die aus der Stichprobenziehung aus einer Grundgesamtheit entsteht.  
  Proposed fix: Da alle zulässigen Perioden einbezogen sind, bilden die Intervalle nicht die Unsicherheit ab, die bei einer Stichprobenziehung aus einer Grundgesamtheit entsteht.
- **F30** (major, segment 149): „Die Chain“ verwendet für die Blockchain einen nicht eingeführten englischen Ausdruck, obwohl an dieser Stelle die Art des Befunds für Leser erklärt wird.  
  Proposed fix: Eine Beobachtung zählt, was auf der Blockchain zu sehen ist
- **F31** (critical, segment 152): „Steigung der volleren minus lockereren Perioden“ lässt offen, ob zwei Steigungen subtrahiert werden oder ob sich eine Steigung auf eine Differenz von Perioden bezieht.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">N1</a> · Klassifikation · <b>Ungeklärt</b></span><br>Steigung für Perioden mit höherem Anteil voller Blöcke minus Steigung für Perioden mit niedrigerem Anteil, als Anteil der Median-Steigung: -49 % (-144 % bis +14 %).
- **F32** (critical, segment 161): „Widerlegt“ ist stärker als „contradicted“: Die Daten widersprechen der Hypothese nach der festgelegten Regel; das ist keine definitive Widerlegung.  
  Proposed fix: H1b: Steigung bei p10 minus Steigung bei p90. Gestützt, wenn die obere Intervallgrenze &lt; 0 ist; Widerspruch zur Hypothese, wenn die untere Intervallgrenze &gt; 0 ist.
- **F33** (critical, segment 164): „Geteilt beim Median des Anteils voller Blöcke im Fenster (≥ 3.998.000 WU)“ kann die Gewichtsschwelle dem Median des Anteils zuordnen. Sie definiert volle Blöcke; der Median des Anteils teilt die Perioden in zwei Gruppen.  
  Proposed fix: H2: Steigung für Perioden mit höherem Anteil voller Blöcke minus Steigung für Perioden mit niedrigerem Anteil, als Anteil von |Median-Steigung|. Die Perioden werden am Median des Anteils voller Blöcke im Testfenster aufgeteilt; als voll gilt ein Block mit einem Gewicht von ≥ 3.998.000 WU. Gestützt, wenn die obere Intervallgrenze ≤ −25 % ist; weitere Klassen im Protokoll.
- **F34** (critical, segment 167): In „wenn beide entgegengesetzt sind oder keine relevante Interaktion vorliegt“ kann „keine relevante Interaktion“ als eigenständige Bedingung gelesen werden. Die Entscheidung muss in beiden Zuordnungsszenarien auf der jeweiligen Klassifikation beruhen.  
  Proposed fix: Insgesamt „konsistent“ nur, wenn beide Zuordnungsszenarien einen relevanten Effekt in der von der Verknappungshypothese vorhergesagten Richtung zeigen; „nicht gestützt“ nur, wenn für beide gilt: entgegengesetzte Richtung oder keine relevante Interaktion; sonst ungeklärt.
- **F35** (critical, segment 172): „Nenner der Steigung“ bezeichnet den Nenner bei der Berechnung einer Steigung. Gemeint ist die Steigung, die bei der Berechnung des Konzentrationseffekts als Nenner dient.  
  Proposed fix: Bei den Konzentrationsintervallen wird die als Nenner verwendete Steigung als fest behandelt.
- **F36** (major, segment 174): „Periodenbereinigte Konzentration“ kann als Bereinigung nach Schwierigkeitsperioden gelesen werden. Die zusätzliche Modellvariable erfasst den Zeitverlauf anhand des zentrierten Jahres.  
  Proposed fix: <b>Konzentrationsanalyse mit Berücksichtigung des Zeitverlaufs</b>
- **F37** (critical, segment 175): „Füllgrad-Anteil“ kann als Anteil voller Blöcke gelesen werden. Die negativen Prozentwerte bezeichnen hier die auf den Betrag der Median-Steigung bezogene Differenz der Steigungen.  
  Proposed fix: Füllgrad-Differenz als Anteil von |Median-Steigung|: -29 % bis -68 %
- **F38** (critical, segment 179): „Gebührensatz beim … Perzentil des Blockgewichts“ kann als Perzentil einer Verteilung von Blockgewichten gelesen werden. Innerhalb jedes Blocks werden die Perzentile der Gebührensätze nach Gewicht bestimmt.  
  Proposed fix: <b>Gebührensatz:</b> Gebührensatz-Perzentile aus getblockstats (Bitcoin Core: nach Gewicht berechnetes 10., 50. und 90. Perzentil der Gebührensätze innerhalb des Blocks, ohne Coinbase-Transaktion, in sat/vB);
- **F39** (major, segment 180): „Gebühren-Perzentil“ kann als Perzentil der absoluten Gebühren gelesen werden. Die Ausschlussregel bezieht sich auf Gebührensätze.  
  Proposed fix: Paare mit fehlender Preisrendite oder mit einem Gebührensatz-Perzentil von null werden ausgeschlossen.
- **F40** (critical, segment 182): „Vor jedem Gebührenergebnis festgeschrieben“ kann heißen, dass die Liste jeweils vor einem einzelnen Ergebnis festgeschrieben wurde. Der englische Text sagt, dass der Commit vor dem ersten Ergebnis zur Gebührenanalyse erfolgte.  
  Proposed fix: Die von den Pools selbst geschriebenen Coinbase-Tags wurden mit einer Pool-Liste abgeglichen, die per Commit festgeschrieben wurde, bevor irgendein Ergebnis der Gebührenanalyse vorlag.
- **F41** (major, segment 185): „Schätzen tägliche Gebührensätze gegen Überlastung, Preis und SegWit-Verbreitung“ klingt nach einem Vergleich dieser Größen, nicht nach einem Modell, das den Gebührensatz in Abhängigkeit von ihnen schätzt.  
  Proposed fix: schätzen für 2016–2021 die täglichen Gebührensätze in Abhängigkeit von Überlastung, Preis und SegWit-Verbreitung
- **F42** (major, segment 193): „Frühere Forschungsprüfungen“ bezeichnet frühere Prüfungen. „Prior research checks“ bezeichnet hier die Prüfung früherer Forschungsarbeiten.  
  Proposed fix: Prüfung früherer Forschungsarbeiten: Stufe A zu Beginn, Stufe B zur Kapazitätsverknappung vor dem Einfrieren
- **F43** (major, segment 205): „Gebühren-Perzentile“ kann als Perzentile der absoluten Gebühren gelesen werden. Die Periodentabelle enthält laut Definition Perzentile der Gebührensätze.  
  Proposed fix: Gebührensatz-Perzentile
- **F44** (major, segment 211): „Aufgeführt bei jeder Studie … auf unserer Seite der Maße“ legt nahe, dass die Definitionen bei den einzelnen Studien stehen. Auf der Seite der Messgrößen ist vielmehr zu jeder Definition verzeichnet, welche Studien sie verwenden.  
  Proposed fix: Auf unserer <a href="/methods/measures/">Seite zu den Messgrößen</a> stehen die gemeinsamen Definitionen, jeweils mit allen Studien, die sie verwenden.
- **F45** (major, segment 227): „Leselevel“ bezeichnet ein Schwierigkeits- oder Kompetenzniveau. Der englische Text nennt eine redaktionelle Vorgabe zur Erklärung von Fachbegriffen.  
  Proposed fix: <span class="muted">Grund: Redaktionelle Vorgabe zur Lesbarkeit: Jeder Fachbegriff im Artikel wird dort erklärt, wo er zum ersten Mal vorkommt (Gründer, 16. Dezember 2026).</span>

## Could not verify

- Die tatsächlich gerenderten Achsenbeschriftungen liegen nicht vor. Im englischen Text nennt Segment 38 Veränderungen, Segment 44 dagegen die Größen ohne diesen Zusatz; die Übersetzung übernimmt diesen Unterschied.
- Aus Linktexten und URLs allein lässt sich nicht sicher feststellen, welche internen Links offizielle Seitentitel zitieren und damit unter die Vorgabe zum englischen Originaltitel fallen.
