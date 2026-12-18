# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2a73224df6e250cc40eee4a642ad47b047d87fc1319b339623c7f692eeab039b`; 27188 tokens in, 12761 out; about $0.09.

## Verdict

Nur nach den unten genannten Korrekturen als gekennzeichnete Übersetzung veröffentlichen. Die wichtigsten Änderungen betreffen die Aussagekraft der Befunde, die Zuordnung der Datenhälften und die Definition der Messgrößen. Die unter „could_not_verify“ genannten Passagen sind von diesem Urteil ausgenommen.

## Findings

- **F1** (major, segment 1): „Anpassung lockt Miner“ lässt offen, was angepasst wird und dass es um Bitcoin geht. „Lockt Miner“ klingt zudem so, als würde die Anpassung Miner anziehen, statt ihnen einen Anreiz zu geben, sie zu beeinflussen.  
  Proposed fix: Bitcoins Schwierigkeitsanpassung bietet Minern einen Anreiz, sie zu beeinflussen. Kein Hinweis, dass sie es tun
- **F2** (critical, segment 2): „Die nächste Anpassung zu erleichtern“ macht die Anpassung selbst leichter statt das Mining nach der Anpassung. „Effekte möglich“ ersetzt außerdem die ausdrückliche Aussage darüber, was die Studie nicht ausschließen kann.  
  Proposed fix: Für 2009 bis 2026 gibt es keinen Beleg dafür, dass Bitcoin-Miner langsamer arbeiten oder die Uhr verstellen, um die Mining-Schwierigkeit bei der nächsten Anpassung zu senken. Kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (major, segment 4): „Lockt Miner“ beschreibt eher, dass die Regel Miner anzieht. Gemeint ist der Anreiz für Miner, die Anpassung zu beeinflussen.  
  Proposed fix: Bitcoins Schwierigkeitsanpassung bietet Minern einen Anreiz, sie zu beeinflussen. Kein Hinweis, dass sie es tun
- **F4** (major, segment 5): „Wie lange die letzten zwei Wochen gedauert haben“ klingt im Deutschen nach einer festen Zeitspanne. Gemeint ist die tatsächliche Dauer des nur ungefähr zweiwöchigen Anpassungszeitraums.  
  Proposed fix: Etwa alle zwei Wochen macht Bitcoin diese Arbeit leichter oder schwerer, je nachdem, wie lange der vorige Anpassungszeitraum tatsächlich gedauert hat.
- **F5** (major, segment 8): „Blöcke wurden vor Anpassungen nicht nennenswert langsamer“ schreibt die Verlangsamung den Blöcken selbst zu. Gemessen wurde, wie schnell die Blöcke aufeinanderfolgten.  
  Proposed fix: Vor den Anpassungen folgten die Blöcke nicht nennenswert langsamer aufeinander
- **F6** (critical, segment 27): In „ein um 5 % langsamerer letzter Tag als der Trend, der … die nächste Schwierigkeit … senken würde“ kann sich „der“ auf den Trend beziehen. Die Senkung um etwa 0,36 % wäre die Folge der angenommenen Verlangsamung am letzten Tag. „Vorgeschoben“ lässt zudem offen, ob der Zeitstempel früher oder später liegt.  
  Proposed fix: Für die Verlangsamung: Die Blöcke kommen am letzten Tag 5 % langsamer als nach dem Trend zu erwarten. Unter sonst gleichen Bedingungen würde das die Schwierigkeit bei der nächsten Anpassung um etwa 0,36 % senken (5 % eines von vierzehn Tagen). Für die Uhr: ein Zeitstempel, der im Mittel um 600 Sekunden später liegt als erwartet; das entspricht dem üblichen Abstand zwischen zwei Blöcken.
- **F7** (major, segment 30): „Letzter Zeitstempel vorgeschoben“ kann als Vorverlegung gelesen werden. Der positive Wert von +74 s steht dafür, dass der Zeitstempel später liegt, nicht früher.  
  Proposed fix: Abweichung des letzten Zeitstempels (positiv = später): +74 s (+18 bis +132 s)
- **F8** (major, segment 33): „Vorgeschoben“ kann bei einer Zeitangabe als Vorverlegung verstanden werden und damit die Richtung des positiven Werts umkehren.  
  Proposed fix: <tspan font-weight="650">Abweichung des letzten Zeitstempels (positiv = später), Bestätigung:</tspan> +74 s (+18 bis +132 s)
- **F9** (major, segment 35): „Letzter Zeitstempel vorgeschoben“ benennt keine eindeutige Vorzeichenkonvention. Der negative Wert bedeutet hier, dass der Zeitstempel früher statt später liegt.  
  Proposed fix: <tspan font-weight="650">Abweichung des letzten Zeitstempels (positiv = später), Explorationshälfte:</tspan> −48 s (−103 bis +5 s)
- **F10** (major, segment 36): „Letzter Zeitstempel vorgeschoben“ kann als Vorverlegung gelesen werden. Der positive Wert von +74 s steht dafür, dass der Zeitstempel später liegt, nicht früher.  
  Proposed fix: Abweichung des letzten Zeitstempels (positiv = später): +74 s (+18 bis +132 s)
- **F11** (major, segment 39): „Vorgeschoben“ kann bei einer Zeitangabe als Vorverlegung verstanden werden und damit die Richtung des positiven Werts umkehren.  
  Proposed fix: <tspan font-weight="650">Abweichung des letzten Zeitstempels (positiv = später), Bestätigung:</tspan> +74 s (+18 bis +132 s)
- **F12** (major, segment 41): „Letzter Zeitstempel vorgeschoben“ benennt keine eindeutige Vorzeichenkonvention. Der negative Wert bedeutet hier, dass der Zeitstempel früher statt später liegt.  
  Proposed fix: <tspan font-weight="650">Abweichung des letzten Zeitstempels (positiv = später), Explorationshälfte:</tspan> −48 s (−103 bis +5 s)
- **F13** (major, segment 52): „Vorgeschoben“ kann eine Vorverlegung bezeichnen. Die Tabellenzeile misst eine Abweichung, bei der positive Werte für spätere Zeitstempel stehen.  
  Proposed fix: Abweichung des letzten Zeitstempels (Sekunden; positiv = später)
- **F14** (major, segment 58): „Vorgeschoben“ kann eine Vorverlegung bezeichnen. Die Tabellenzeile misst eine Abweichung mit derselben Vorzeichenkonvention wie in der Bestätigungshälfte.  
  Proposed fix: Abweichung des letzten Zeitstempels (Sekunden; positiv = später)
- **F15** (critical, segment 64): „Innerhalb von etwa 1,5 % des Trends“ kann wie ein Anteil am Trendwert gelesen werden. Die Angabe bezeichnet die maximale ungefähre Abweichung vom Trend in beide Richtungen.  
  Proposed fix: Jeder Tageswert weicht um höchstens etwa 1,5 % vom Trend des Zeitraums ab.
- **F16** (critical, segment 79): „Das Wachstum der Rechenleistung … berücksichtigt“ setzt ein Wachstum als gegeben voraus. Die Gerade lässt laut Englisch lediglich zu, dass die Rechenleistung im Laufe des Zeitraums zunimmt.  
  Proposed fix: (mit der ein möglicher Anstieg der Rechenleistung während des Zeitraums berücksichtigt werden kann)
- **F17** (critical, segment 86): „Sie zeigen also keine jüngste Änderung“ kann als Befund gelesen werden, dass sich das Verhalten nicht geändert hat. Gemeint ist nur, dass diese Zahlen keine solche Änderung erkennen lassen.  
  Proposed fix: Aus diesen Zahlen lässt sich daher keine Verhaltensänderung der Miner in jüngerer Zeit ablesen.
- **F18** (critical, segment 111): „Die frühere Hälfte“ bezeichnet im Deutschen eine chronologisch frühere Datenhälfte. Gemeint ist die zuerst explorativ untersuchte Hälfte; die beiden Hälften bestehen aus abwechselnden Zeiträumen.  
  Proposed fix: Die Epochen wurden vorab beschrieben, aber nicht einzeln getestet. In der zuerst explorativ untersuchten Hälfte ergaben sich andere Werte für die Epochen.
- **F19** (critical, segment 120): „Über 470 Zeiträume“ kann als „mehr als 470“ gelesen werden. „Innerhalb von 2 % seines Trends“ macht zudem nicht klar, dass die 2 % eine Abweichung vom Trend bezeichnen.  
  Proposed fix: Doch für die 470 Zeiträume seit Dezember 2009 lag die mittlere Abweichung vom jeweiligen Trend am letzten Tag vor der Anpassung in beiden Datenhälften innerhalb von ±2 % (−0,8 % in der einen, +1,6 % in der anderen).
- **F20** (major, segment 123): Bei „Abstand zum letzten Block“ und „Abstand von ihm weg“ bleiben die Bezugspunkte unklar. Der englische Satz unterscheidet das Intervall vor dem letzten Block vom Intervall danach.  
  Proposed fix: Ein größerer Zeitabstand vom vorletzten zum letzten Block oder ein kleinerer Zeitabstand vom letzten zum darauffolgenden Block erhöht den Messwert. Beides könnte auf Mining-Software oder auf Konventionen der Pools beim Übergang zwischen zwei Zeiträumen zurückgehen.
- **F21** (major, segment 125): „Was beides unterscheiden könnte“ legt genau zwei Möglichkeiten fest, obwohl zuvor mehrere Erklärungen genannt werden. „Das könnte Verhalten finden“ macht zudem unklar, was die vorgeschlagene Auswertung leisten könnte.  
  Proposed fix: Um diese Möglichkeiten auseinanderzuhalten, könnte man Blockzahlen und Zeitstempel für jeden Pool rund um jede Anpassung mit den Ankunftszeiten der Blöcke vergleichen, die andere Nodes unabhängig aufgezeichnet haben. So ließen sich möglicherweise Verhaltensweisen erkennen, die im Mittelwert verborgen bleiben; eine Absicht ließe sich damit aber nicht nachweisen.
- **F22** (critical, segment 132): „Schließen wir die Rechenleistung aus den Blockzeiten“ kann so gelesen werden, als werde die Rechenleistung aus den Daten ausgeschlossen. Tatsächlich wird aus den Blockzeiten auf die Rechenleistung geschlossen, statt sie direkt zu beobachten.  
  Proposed fix: Blöcke treffen zu zufälligen Zeitpunkten ein. Deshalb schließen wir aus den Blockzeiten auf die Rechenleistung, statt sie direkt zu beobachten.
- **F23** (major, segment 134): „Die Bereiche behandeln jeden Zeitraum als unabhängig“ lässt offen, welche Bereiche gemeint sind und wo die Unabhängigkeit vorausgesetzt wird. Gemeint ist die Berechnung der Unsicherheitsintervalle.  
  Proposed fix: Bei der Berechnung der Intervalle wird jeder Zeitraum als unabhängig behandelt. Wenn die Werte benachbarter Zeiträume gemeinsam schwanken, ist die tatsächliche Unsicherheit etwas größer.
- **F24** (major, segment 136): „Zeitabfolge“ bezeichnet die Reihenfolge von Ereignissen. Hier geht es darum, wann Blöcke eintreffen beziehungsweise welche Zeiten für sie erfasst werden, nicht um ihre Reihenfolge.  
  Proposed fix: Dort waren die Blockzeiten die Ursache. Hier lautete die Frage, ob Miner die Blockzeiten selbst beeinflussen.
- **F25** (major, segment 158): „Jeder Befund … erneut durchgeführt“ behandelt den Befund als Vorgang. Wiederholt wird die Analyse, nicht der daraus hervorgegangene Befund.  
  Proposed fix: <a href="/methods/">Unsere Methoden: wie wir jeden Befund testen, die zugehörige Analyse erneut ausführen und den Befund prüfen.</a>
- **F26** (major, segment 168): „Aufteilung vor jedem Blick“ kann eine wiederholte Aufteilung vor jeder Sichtung bezeichnen. Beschrieben wird die einmalige Aufteilung vor der ersten Sichtung.  
  Proposed fix: Aufteilung vor der ersten Sichtung der Daten:
- **F27** (critical, segment 168): „Minus einer an die Fenster 9 bis 13 angepassten Geraden bei Fenster 14“ lässt offen, ob Fenster 14 in die Anpassung eingeht, und benennt den abzuziehenden Wert nicht eindeutig. Abgezogen wird der für Fenster 14 geschätzte Wert, nicht die Gerade selbst.  
  Proposed fix: Endüberschuss = ln der Dauer des letzten Fensters abzüglich des Werts, den die an die Fenster 9 bis 13 angepasste Gerade für Fenster 14 ergibt
- **F28** (critical, segment 168): „Näherungswert“ kann S als ungefähre Schätzung einer tatsächlichen Uhrenänderung erscheinen lassen. Das Englische kennzeichnet S als indirekte Kenngröße, nicht als Messung einer Änderung der Uhr.  
  Proposed fix: S ist eine indirekte Kenngröße in Sekunden, keine Messung einer Änderung der Uhr.
- **F29** (major, segment 168): „Erreichte die Begrenzung“ kann bedeuten, dass ein Wert genau auf einer Grenze lag. Gemeint ist, ob die Begrenzungsregel angewandt werden musste.  
  Proposed fix: Bei keinem Bestätigungszeitraum griff die Begrenzung auf ¼–4 (bei einem Explorationszeitraum griff sie).
- **F30** (critical, segment 168): „10.000 Ziehungen“ kann einzelne Ziehungen von Zeiträumen meinen. Die Zahl bezeichnet vollständige Bootstrap-Stichproben.  
  Proposed fix: 95-%-Intervalle per Perzentil-Bootstrap über Zeiträume (10.000 Bootstrap-Stichproben, Seed 19)
- **F31** (critical, segment 172): „Mindestens der Schwelle entspricht“ verbindet eine Untergrenze mit einem Verb, das Gleichheit ausdrückt. Die Entscheidungsregel erfasst ausdrücklich auch Schätzungen oberhalb der Schwelle.  
  Proposed fix: gestützt, wenn die Schätzung die Schwelle erreicht oder überschreitet und die untere 95-%-Grenze über 0 liegt
- **F32** (critical, segment 173): „Denselben Wert“ bedeutet, dass beide Hälften denselben Zahlenwert ergeben. Gemeint ist derselbe Richtwert, berechnet aus der jeweiligen Streuung, mit unterschiedlichen Zahlenwerten.  
  Proposed fix: Die eingefrorene Analyse gibt auch an, wie hoch dieser Richtwert auf Grundlage der Streuung in der Bestätigungshälfte ausfällt: 3,4 % (0,033 auf der logarithmischen Skala) und 80 s.
- **F33** (critical, segment 176): „Prozent der Zeit“ klingt nach einem Anteil an der Gesamtdauer statt nach einer prozentualen Abweichung der Dauer. „Logarithmisches Verhältnis“ benennt zudem nicht eindeutig den Logarithmus eines Verhältnisses.  
  Proposed fix: <b>Einheiten:</b> H1 ist der Logarithmus eines Verhältnisses von Zeitdauern (die Seite rechnet ihn in eine prozentuale Abweichung der Dauer um: Die Obergrenze 0,0386 entspricht 3,94 %); H2 wird in Sekunden angegeben.
- **F34** (critical, segment 184): „Ein später als die wahre Zeit geschriebener Zeitstempel“ kann heißen, dass der Schreibvorgang später stattfindet. Entscheidend ist, welche Zeit der Zeitstempel angibt. „Abstand von ihm weg“ benennt außerdem das zweite Intervall nicht eindeutig.  
  Proposed fix: <b>Zeitstempel-Verschiebung:</b> die Hälfte der Differenz zwischen dem Zeitabstand vom vorletzten zum letzten Block und dem Zeitabstand vom letzten zum darauffolgenden Block, wobei der zweite Abstand auf die alte Schwierigkeit skaliert wird. Ein Zeitstempel, der eine spätere als die tatsächliche Zeit angibt, erhöht diesen Messwert.
- **F35** (major, segment 185): „Was wir getestet haben, bevor wir hinsahen“ klingt so, als sei der Test vor der Sichtung bereits durchgeführt worden. Vor der Sichtung der Bestätigungsdaten wurde festgelegt, was getestet werden sollte.  
  Proposed fix: Was wir vor der Sichtung der Bestätigungsdaten für den Test festlegten
- **F36** (major, segment 190): „Bestätigt in Bitcoin-Block“ benennt nicht klar, was bestätigt wurde. Der Block belegt den Zeitstempel des Manifests; er bestätigt kein Studienergebnis.  
  Proposed fix: <b>14. Dezember, 21:38:</b> Der Zeitstempel des Manifests wurde eingereicht; <b>22:13:</b> Der Zeitstempel wurde in Bitcoin-Block 980.194 belegt.
- **F37** (major, segment 191): „Durch ein Tor, das zuerst die Bestätigung prüft“ macht weder die vorgeschaltete Prüfung noch ihren Gegenstand verständlich. Geprüft wurde der Nachweis der Zeitstempelung.  
  Proposed fix: <b>15. Dezember, 00:24:28:</b> Erster Ausführungsversuch mit der geraden Hälfte, mit vorgeschalteter Prüfung des Zeitstempelnachweises. Der Versuch brach ab, bevor Ausgaben geschrieben wurden (der Ausgabeordner fehlte).
- **F38** (critical, segment 238): „Höhenbereiche bei 225.000, 500.000 und 700.000“ lässt nicht erkennen, dass diese Blockhöhen die Epochen voneinander abgrenzen. „Bestätigendes Ergebnis“ kann außerdem bedeuten, dass das Ergebnis eine Hypothese stützt; gemeint ist ein Ergebnis aus dem vorab festgelegten Bestätigungstest.  
  Proposed fix: Für 2018 bis 2021 (Blöcke 500.000 bis 699.999; die Epochen sind durch die Blockhöhen 225.000, 500.000 und 700.000 voneinander abgegrenzt) betrug die mittlere Verlangsamung am letzten Tag in der getesteten Hälfte 5,1 % (49 Zeiträume). Das ist ein deskriptiver Mittelwert für eine Teilgruppe, ohne Intervall und ohne Test, und kein Ergebnis eines Bestätigungstests. Das Protokoll sieht nur einen Test der gemeinsamen Schätzung über alle Zeiträume der Bestätigungshälfte vor. In der explorativ untersuchten Hälfte lag der Wert für dieselbe Epoche bei 0,8 %. Die Werte einzelner Epochen unterliegen stärkeren Zufallsschwankungen; das Ergebnis der Bestätigungsanalyse stammt aus dem Test über alle Zeiträume der Bestätigungshälfte.
- **F39** (major, segment 240): „Abstand zum letzten Block“ und „Abstand von ihm weg“ benennen nicht eindeutig das jeweils andere Ende der beiden Intervalle.  
  Proposed fix: Ein größerer Zeitabstand vom vorletzten zum letzten Block oder ein kleinerer Zeitabstand vom letzten zum darauffolgenden Block erhöht den Messwert, auch wenn sich an der Uhr nichts ändert.
- **F40** (major, segment 242): „Nach der Bestätigung“ kann hier fälschlich als Bestätigung des Studienergebnisses verstanden werden. Gemeint ist der vorherige Nachweis der Zeitstempelung.  
  Proposed fix: (00:24:28 UTC, 15. Dezember 2026, nachdem der Zeitstempel am 14. Dezember um 22:13 UTC belegt worden war)
- **F41** (major, segment 251): „Vor jedem Blick“ kann eine wiederholte Aufteilung nahelegen; „ungerade Zeiträume explorieren, gerade bestätigen“ macht die Zeiträume selbst zu Handelnden. Der Eintrag dokumentiert die einmalige vorab erfolgte Zuordnung.  
  Proposed fix: Daten vor der ersten Sichtung in zwei Hälften aufgeteilt (ungerade Zeiträume zur Exploration, gerade zur Bestätigung)
- **F42** (major, segment 256): „Bestätigt in Block 980.194“ lässt den Gegenstand der Bestätigung offen. Belegt wurde der Zeitstempel des Manifests.  
  Proposed fix: Erledigt (14. Dezember 2026; Zeitstempel in Block 980.194 belegt)
- **F43** (major, segment 265): „Externe KI-Prüfung, Methoden und Redaktion“ kann als Aufzählung dreier unabhängiger Punkte gelesen werden. Methodik und Redaktion bezeichnen die beiden Bereiche der externen KI-Prüfung.  
  Proposed fix: Externe KI-Prüfung (methodisch und redaktionell)
- **F44** (major, segment 266): „Methoden und Redaktion, mit unseren Antworten“ benennt nicht, dass die Antworten zu den methodischen und redaktionellen Prüfungen gehören; „Redaktion“ kann als beteiligte Stelle gelesen werden.  
  Proposed fix: Erledigt (15. Dezember 2026): methodische und redaktionelle Prüfung, mit unseren Antworten
- **F45** (major, segment 275): „Aufgelistet bei jeder Studie“ verlegt die Auflistung zu den einzelnen Studien. Auf der verlinkten Seite stehen die gemeinsamen Definitionen jeweils zusammen mit allen Studien, die sie verwenden.  
  Proposed fix: Auf unserer <a href="/methods/measures/">Seite zu den Maßen</a> finden Sie die gemeinsamen Definitionen, jeweils mit einer Liste aller Studien, die sie verwenden.

## Could not verify

- Die Passagen in Segment 25 und 26, die die praktische Ausnutzung der Zeitstempelregel beschreiben, wurden nicht im Detail auf Übersetzungstreue geprüft.
