# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `29b6bffed3e239955ae01c59a054d70fc82c1e78b0c4b1a419c7855960bcb9c5`; 20176 tokens in, 9964 out; about $0.14.

Segments reviewed this round: [2, 8, 12, 16, 17, 23, 25, 46, 48, 49, 50, 61, 72, 81, 85, 91, 95, 101, 103, 121, 136, 141, 144, 152, 157, 163, 208, 209, 226, 228, 229, 230, 236, 246, 268, 271, 273, 274, 276, 279, 283, 284, 311] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Nur nach den unten genannten Korrekturen als gekennzeichnete Übersetzung veröffentlichen. An mehreren Stellen kann der deutsche Text so gelesen werden, als schließe die Studie mehr aus, als sie tatsächlich untersucht hat. Außerdem sind einige Diagrammtexte und Angaben zur Bestätigungsprüfung missverständlich.

## Findings

- **F1** (major, segment 2): „Miner“, „bremsten“ und „die nächste Anpassung“ lassen in der eigenständig verwendeten Beschreibung offen, dass es um Bitcoin, die langsamere Erzeugung von Blöcken und die Anpassung der Mining-Schwierigkeit geht.  
  Proposed fix: Keine Hinweise darauf, dass Bitcoin-Miner von 2009 bis 2026 die Blockerzeugung verlangsamten oder spätere Zeitstempel setzten, um bei der nächsten Anpassung eine geringere Mining-Schwierigkeit zu erreichen
- **F2** (critical, segment 2): „kleine oder vereinzelte Effekte möglich“ nennt eine Möglichkeit, gibt aber die Grenze der Untersuchung nicht ausdrücklich wieder: Diese Effekte lassen sich nicht ausschließen.  
  Proposed fix: kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (critical, segment 23): In „keine Verlangsamung und keine Verschiebung der Zeitstempel, die groß genug wäre“ kann sich der Relativsatz nur auf die Verschiebung beziehen. Dann scheint die Studie jede Verlangsamung auszuschließen. Zudem bezeichnet „Verschiebung“ keine Richtung, während „timestamp push“ hier spätere Zeitstempel meint.  
  Proposed fix: Im Mittel über das gesamte Netzwerk fanden wir weder eine Verlangsamung noch eine Verschiebung der Zeitstempel hin zu späteren Zeiten in einem Ausmaß, das ins Gewicht fiele.
- **F4** (major, segment 25): „Transaktionsstapel kamen … langsamer“ ist als eigenständiger Diagrammtitel unklar: Leser können darunter eine langsamere Abwicklung einzelner Transaktionen verstehen, statt längerer Abstände zwischen Bitcoin-Blöcken.  
  Proposed fix: Am letzten von 14 Tagen waren die Abstände zwischen Bitcoin-Blöcken (Paketen von Transaktionen) 1,4 % größer als üblich
- **F5** (major, segment 46): „den letzten Tag tendenziell anheben“ lässt den Messwert aus. Ansteigen würde der Wert für diesen Tag, nicht der Tag selbst.  
  Proposed fix: Eine Verlangsamung vor der Anpassung würde den Messwert für den letzten Tag tendenziell erhöhen, auch wenn die Gerade einen Teil eines solchen Anstiegs aufnimmt.
- **F6** (critical, segment 72): „sie wurde nicht allein getestet“ kann sich auf die Säule, die Gruppe von Jahren oder die getestete Hälfte beziehen. Nicht separat getestet wurde die jeweilige Gruppe von Jahren.  
  Proposed fix: Jede Säule zeigt den Mittelwert für eine Gruppe von Jahren in der getesteten Hälfte. Die jeweilige Gruppe wurde nicht separat getestet, und die andere Hälfte ergab andere Werte (−12 Sekunden für 2022–26).
- **F7** (major, segment 91): „Die Zeit eines Blocks darf … vorauslaufen“ kann wie eine Aussage darüber gelesen werden, wann ein Block tatsächlich entsteht. Die Regel betrifft die Zeitangabe, die in den Block eingetragen werden darf.  
  Proposed fix: Der Zeitstempel eines Blocks darf bis zu etwa zwei Stunden nach der von der Netzwerkuhr angezeigten Zeit liegen. Er kann auch davor liegen.
- **F8** (major, segment 95): „wann ihre Blöcke entstehen“ fragt nur nach beobachteten Unterschieden im Zeitpunkt. „Do individual mining pools time their blocks“ fragt dagegen auch danach, ob die Pools selbst zeitlich unterschiedlich vorgehen.  
  Proposed fix: Gehen einzelne Mining-Pools rund um die zweiwöchentliche Anpassung bei der zeitlichen Abstimmung ihrer Blöcke oder beim Setzen ihrer Zeitstempel unterschiedlich vor, ohne dass diese Unterschiede im Mittel über das gesamte Netzwerk sichtbar werden?
- **F9** (critical, segment 101): „Rechenleistung zu verhindern; der die Schwierigkeit … senken könnte“ trennt den Relativsatz von seinem Bezug. Die mögliche Senkung der Schwierigkeit ist eine Folge des Angriffs, nicht des Vorschlags.  
  Proposed fix: <a href="https://bips.dev/54">BIP 54</a> soll den Time-Warp-Angriff durch Miner mit der Mehrheit der Rechenleistung verhindern. Dieser Angriff könnte die Schwierigkeit über viele Zeiträume hinweg senken. Die Studie testet weder diesen Angriff noch, ob der Vorschlag wirken würde.
- **F10** (major, segment 103): In „wäre eine neue Version, wobei diese erhalten bleibt“ verweist „diese“ dem Satzbau nach auf die neue Version. Erhalten bleiben soll die vorliegende Version.  
  Proposed fix: Ein späterer Durchlauf mit neueren Blöcken würde gesondert als datierte Aktualisierung veröffentlicht. Bei einem geänderten Ergebnis gäbe es eine neue Version; die vorliegende Version bliebe erhalten.
- **F11** (major, segment 121): „Das eingefrorene Protokoll datiert … Kim und Seo auf 2024“ bezieht die Datierung auf die Autoren statt auf ihre zitierte Arbeit.  
  Proposed fix: Das eingefrorene Protokoll gibt außerdem für die Arbeit von <a href="https://arxiv.org/abs/2606.03153">Kim und Seo</a> das Jahr 2024 an; die Arbeit erschien 2026 (<i>Quantitative Finance</i> 26(2), 213–233).
- **F12** (major, segment 136): „ausgleichendes Verhalten“ kann ein absichtliches Gegensteuern nahelegen. Gemeint sind gegenläufige Verhaltensweisen, deren Effekte sich im Mittel abschwächen können, ohne dass dies beabsichtigt sein muss.  
  Proposed fix: ob gegenläufiges Verhalten einzelner Pools kleinere oder vereinzelte Effekte verdeckt, ist nicht geklärt.
- **F13** (major, segment 141): „Die Zeit eines Blocks darf … vorauslaufen“ kann wie eine Aussage darüber gelesen werden, wann ein Block tatsächlich entsteht. Die Regel betrifft die Zeitangabe, die in den Block eingetragen werden darf.  
  Proposed fix: Der Zeitstempel eines Blocks darf bis zu etwa zwei Stunden nach der von der Netzwerkuhr angezeigten Zeit liegen. Er kann auch davor liegen.
- **F14** (critical, segment 152): „Welche Tests wir durchgeführt haben, bevor wir hinsahen“ besagt, dass die Tests vor der Datensichtung durchgeführt wurden. Gemeint ist, dass vor der Auswertung der Bestätigungsdaten feststand, was getestet werden sollte.  
  Proposed fix: Was wir vor der Auswertung der Bestätigungsdaten für die Tests festgelegt haben
- **F15** (critical, segment 208): „für den letzten Tag … eine Verlangsamung um 5,1 %“ lässt die 5,1 % wie einen unmittelbar gemessenen Geschwindigkeitsunterschied erscheinen. Der englische Text bezieht sie auf den mittleren Überschuss am letzten Tag nach dem H1-Maß.  
  Proposed fix: In den Jahren 2018 bis 2021 (Blöcke 500.000 bis 699.999; die Epochen sind durch die Blockhöhen 225.000, 500.000 und 700.000 voneinander abgegrenzt) entsprach der nach H1 gemessene Überschuss am letzten Tag in der getesteten Hälfte im Mittel einer Verlangsamung um 5,1 % (49 Zeiträume).
- **F16** (critical, segment 208): „bestätigendes Ergebnis“ bezeichnet ein Ergebnis, das etwas bestätigt. „Confirmatory result“ bezeichnet hier dagegen ein Ergebnis der Bestätigungsprüfung, unabhängig davon, wie der Test ausfiel.  
  Proposed fix: „kein Ergebnis der Bestätigungsprüfung“ statt „kein bestätigendes Ergebnis“; „Das Ergebnis der Bestätigungsprüfung stammt aus dem gemeinsamen Test über alle Zeiträume der getesteten Hälfte“ statt „der gepoolte Test ist das bestätigende Ergebnis“.
- **F17** (major, segment 208): „Vergleiche … nach Explorationshälfte und nach den letzten 12 Blöcken“ klingt nach einer Aufschlüsselung oder einem Vergleich, der erst nach diesen Blöcken stattfindet. Gemeint sind der Vergleich mit der Explorationshälfte und der Vergleich für die letzten 12 Blöcke.  
  Proposed fix: Die Vergleiche nach Epoche, mit der Explorationshälfte und für die letzten 12 Blöcke sind hier rein deskriptiv und keine Robustheitstests.
- **F18** (major, segment 226): „die Daten … niedrig halten“ kann die Datenmenge meinen; „Vorrücken eines Blocks“ klingt nach einer Verschiebung des tatsächlichen Blockzeitpunkts. Beide Aussagen betreffen die eingetragenen Zeitstempel.  
  Proposed fix: „die Zeitstempel während eines Zeitraums niedrig halten“ statt „die Daten während eines Zeitraums niedrig halten“; „Den Zeitstempel eines einzelnen Blocks wie bisher um zwei Stunden auf eine spätere Zeit zu setzen, bliebe erlaubt“ statt „Ein gewöhnliches Vorrücken eines Blocks um zwei Stunden bliebe weiterhin erlaubt“.
- **F19** (major, segment 228): „Verlangsamung der Blöcke“ lässt offen, ob einzelne Blöcke langsamer verarbeitet wurden. „Verschiebung der eingetragenen Zeiten“ lässt zudem die Richtung der Abweichung weg.  
  Proposed fix: Bitcoin: Die Blöcke folgten langsamer aufeinander und ihre Zeitstempel lagen später als erwartet – beides blieb weit unter der jeweiligen Schwelle
- **F20** (major, segment 230): „Anteil an seiner eigenen Ziellinie“ erklärt die Bezugsgröße nicht. „Langsamere Blöcke erreichten 32 %“ kann daher als Verlangsamung um 32 % gelesen werden. Beide Prozentangaben beziehen sich auf den jeweiligen Schwellenwert.  
  Proposed fix: Jeder Balken zeigt, welchen Anteil seines eigenen Schwellenwerts der Messwert erreichte. Die gestrichelte Linie bei 100 % markiert den jeweils vorab als bedeutsam festgelegten Wert. Die Verlangsamung der Blockfolge erreichte 32 % ihrer Schwelle, die Abweichung hin zu späteren Zeitstempeln 12 % ihrer Schwelle. Die zugrunde liegenden Messgrößen haben unterschiedliche Einheiten; die beiden Anteile sind daher nicht miteinander vergleichbar.
- **F21** (major, segment 236): „Anteil an seiner eigenen Ziellinie“ erklärt die Bezugsgröße nicht. „Langsamere Blöcke erreichten 32 %“ kann daher als Verlangsamung um 32 % gelesen werden. Beide Prozentangaben beziehen sich auf den jeweiligen Schwellenwert.  
  Proposed fix: Jeder Balken zeigt, welchen Anteil seines eigenen Schwellenwerts der Messwert erreichte. Die gestrichelte Linie bei 100 % markiert den jeweils vorab als bedeutsam festgelegten Wert. Die Verlangsamung der Blockfolge erreichte 32 % ihrer Schwelle, die Abweichung hin zu späteren Zeitstempeln 12 % ihrer Schwelle. Die zugrunde liegenden Messgrößen haben unterschiedliche Einheiten; die beiden Anteile sind daher nicht miteinander vergleichbar.
- **F22** (major, segment 268): „den letzten Tag tendenziell anheben“ lässt den Messwert aus. Zudem kann „einen Teil eines Anstiegs nur am Ende aufnimmt“ heißen, dass die Gerade den Anstieg nur am Ende aufnimmt. Gemeint ist ein Anstieg, der auf das Ende beschränkt ist.  
  Proposed fix: Eine Verlangsamung vor der Anpassung würde den Messwert für den letzten Tag tendenziell erhöhen. Da die Gerade diesen Tag einschließt, nimmt sie jedoch einen Teil eines auf das Ende beschränkten Anstiegs auf. Ein Anstieg, der sich über frühere Tage verteilt, könnte vom Trend aufgenommen werden.
- **F23** (critical, segment 273): In „die der letzte Tag selbst nach oben zieht (+1,4 %)“ kann sich +1,4 % darauf beziehen, um wie viel der Tag die Gerade nach oben zieht. Der Wert ist aber die gemessene Abweichung des letzten Tages von dieser Geraden.  
  Proposed fix: Hier liegt der Messwert für den letzten Tag um +1,4 % gegenüber der Geraden durch alle vierzehn Tage höher. Der letzte Tag selbst zieht diese Gerade nach oben. Im Test wird der letzte Tag dagegen mit dem Trend der fünf vorherigen Tage verglichen; nach Abzug desselben Maßes aus der Mitte des Zeitraums ergibt sich +1,6 %.
- **F24** (major, segment 273): „Der letzte Tag läuft in den ersten Block des nächsten Zeitraums hinein“ verschleiert, was mitgemessen wird: der Abstand bis zum ersten Block des nächsten Zeitraums.  
  Proposed fix: Die Messung für den letzten Tag schließt den Abstand bis zum ersten Block des nächsten Zeitraums ein.
- **F25** (major, segment 274): „Die Epochen sind beschreibend“ schreibt den Zeitabschnitten statt den Ergebnissen einen beschreibenden Charakter zu. So bleibt unklar, welche Werte nur der Beschreibung dienen.  
  Proposed fix: Die Werte für die einzelnen Epochen dienen nur der Beschreibung. Die Epochen wurden nicht separat getestet, und die zuerst explorierte Hälfte ergab andere Werte für die Epochen.
- **F26** (critical, segment 283): „keine netzwerkweite mittlere Verlangsamung und keine Verschiebung der Zeitstempel, die groß genug wäre“ kann bedeuten, dass die Studie jede Verlangsamung ausschließt und nur Zeitstempelverschiebungen nach ihrer Größe beurteilt. Der Zusatz gilt für beide Messgrößen.  
  Proposed fix: Im Mittel über das gesamte Netzwerk fand die Studie weder eine Verlangsamung noch eine Verschiebung der Zeitstempel hin zu späteren Zeiten in einem Ausmaß, das ins Gewicht fiele.
- **F27** (critical, segment 284): „keine Verlangsamung und keine Verschiebung, die groß genug wäre“ kann als Ausschluss jeder Verlangsamung gelesen werden. Außerdem bleibt bei „Verschiebung“ offen, dass es um später gesetzte Zeitstempel geht.  
  Proposed fix: In den getesteten Zeiträumen fanden wir im Mittel über das gesamte Netzwerk weder eine Verlangsamung noch eine Verschiebung der Zeitstempel hin zu späteren Zeiten in einem Ausmaß, das ins Gewicht fiele.
- **F28** (critical, segment 311): „bevor die Bestätigungshälfte ausgeführt wurde“ macht die Datenhälfte selbst zum Gegenstand der Ausführung. Die zeitliche Zusicherung lautet, dass der Nachweis bereits im Block verankert war, bevor die Tests mit dieser Datenhälfte durchgeführt wurden.  
  Proposed fix: Der Nachweis wurde in Bitcoin-Block 980.194 verankert, bevor die Tests mit der für die Bestätigung vorgesehenen Datenhälfte durchgeführt wurden.
- **F1@r1** (major, segment 1): “Gemeinsam bremsen” leaves the object unstated. In the standalone title, it is unclear whether the miners would slow their own operations or slow Bitcoin down.  
  Proposed fix: Bitcoins Miner könnten gemeinsam das Bitcoin-Netzwerk verlangsamen. Haben sie das getan?

## Could not verify

- Aus den als „text“ gekennzeichneten Ausschnitten geht nicht durchgehend hervor, welche Diagrammtexte eigenständig weiterverwendet werden und welche nur auf der Studienseite stehen.
