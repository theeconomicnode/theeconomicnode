# Translation review: /de/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6b1cc61625a8b3a966a47b97038b8ea92e2588d7a755730f68f9f1296e006ac2`; 38085 tokens in, 13580 out; about $0.21.

## Verdict

Nur nach den unten genannten Korrekturen als gekennzeichnete Übersetzung veröffentlichen. In mehreren Studienverweisen fehlt der konkrete Untersuchungszeitraum. Einzelne Definitionen lassen eine andere Zählregel oder eine stärkere Aussage über die Beweislage vermuten. Außerdem muss die Übersetzung das Ausgeben von Coins durchgängig von Zahlungen und Ausgaben im alltäglichen Sinn unterscheiden.

## Findings

- **F1** (major, segment 25): „Ausgabenrate“ bezeichnet im Deutschen eine Rate für Geldausgaben. Gemessen wird das Ausgeben von Coins, nicht die Höhe von Zahlungen.  
  Proposed fix: Altersstandardisierte Rate für das Ausgeben<a class="perm" href="#age-standardized-spending-rate" aria-label="Link to Age-standardized spending rate">#</a>
- **F2** (major, segment 26): „Ausgabenrate“ übernimmt die irreführende Bezeichnung im Linktext.  
  Proposed fix: Link zur altersstandardisierten Rate für das Ausgeben
- **F3** (major, segment 27): „Ausgaben“ benennt hier keine Kategorie von Geldausgaben. Sie muss wie der Filter in Segment 8 „Ausgeben“ heißen.  
  Proposed fix: Ausgeben · Register <a href="/methods/measures/#age-standardised-velocity">Version 1</a>, 13. Dezember 2026
- **F4** (major, segment 28): „Ausgaben“ und „weniger Ausgaben“ lassen an Zahlungen denken. Bei der ersten Verwendung wird zudem weder erklärt, was ein Coin ist, noch was „ausgegeben“ in diesen Messungen bedeutet.  
  Proposed fix: So lässt sich über mehrere Jahre hinweg sinnvoll vergleichen, wie oft Bitcoin-Coins ausgegeben wurden. Ein Coin ist ein einzelner Bitcoin-Betrag beliebiger Größe. „Ausgegeben“ heißt hier: auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung. Die Anteile älterer und jüngerer Coins bleiben für den Vergleich gleich, damit mehr ältere Coins nicht den Eindruck erwecken, dass Coins seltener ausgegeben wurden.
- **F5** (major, segment 30): „Nur Alterung“ klingt nach einem Vorgang, den die Studie direkt beobachtet. Gemeint ist ein Rechenszenario, in dem sich nur die Altersverteilung ändert. „Ausgaben“ lässt außerdem an Zahlungen denken.  
  Proposed fix: Wir teilen die Coins in Altersgruppen ein und verwenden 2013–16 als Basiszeitraum. „Nur veränderte Altersverteilung“ gibt an, wie oft Coins ausgegeben würden, wenn sich die Altersverteilung änderte, die Rate jeder Altersgruppe aber auf dem Stand von 2013–16 bliebe. „Feste Altersverteilung“ kombiniert die tatsächlich gemessenen Raten mit der Altersverteilung von 2013–16. Was übrig bleibt, ist das Residuum.
- **F6** (major, segment 40): „Bin-Start-Näherung“ lässt den englischen Fachbegriff „bin“ unübersetzt und sagt deutschen Lesern nicht, worauf sich die Näherung bezieht.  
  Proposed fix: Näherungsweise Datierung nach Beginn des Blockintervalls<a class="perm" href="#bin-start-proxy" aria-label="Link to Bin-start proxy">#</a>
- **F7** (major, segment 41): „Bin-Start-Näherung“ ist auch im zugänglichen Linktext durch die verständliche Bezeichnung zu ersetzen.  
  Proposed fix: Link zur näherungsweisen Datierung nach Beginn des Blockintervalls
- **F8** (major, segment 43): „Eine Abkürzung zur Datierung“ kann in einem Glossar als abgekürzte Schreibweise verstanden werden. Gemeint ist ein vereinfachtes Verfahren.  
  Proposed fix: Ein vereinfachtes Verfahren zur Datierung von Coins, das wir in unserer Studie zum Ausgeben zunächst verwendet und dann ersetzt haben.
- **F9** (major, segment 45): „Teilt … jedes Intervall genau am Beginn jedes Quartals“ legt nahe, dass jedes Intervall an jedem Quartalsbeginn geteilt wird. Gemeint ist die Teilung dort, wo ein Quartalsbeginn in ein Intervall fällt.  
  Proposed fix: Die veröffentlichte Fassung teilt stattdessen jedes Intervall, das einen Quartalsbeginn überspannt, genau an dieser Grenze.
- **F10** (major, segment 69): „Difficulty-Periode“ bleibt unübersetzt, und „geteilt durch die Tage“ lässt offen, ob Kalendertage gezählt werden. Der Nenner ist die zwischen den Zeitstempeln verstrichene Zeit in Tagen.  
  Proposed fix: Für eine vollständige Schwierigkeitsperiode von 2.016 Blöcken: 2.015 Abstände zwischen aufeinanderfolgenden Blöcken, geteilt durch die zwischen dem ersten und dem letzten Blockzeitstempel verstrichene Zeit in Tagen.
- **F11** (critical, segment 102): „In diesen Jahren“ ersetzt den eigenständig verständlichen Zeitraum „2014–25“ durch einen Verweis ohne Bezugspunkt. „Zuletzt aber weniger“ sagt zudem nicht klar, dass der Unterschied kleiner wurde.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner.]
- **F12** (major, segment 110): „Jahr des Überkreuzens“ benennt den Führungswechsel nicht verständlich. „Darf genannt werden, an ruhigen Tagen bestätigt“ lässt zudem offen, ob der Zusatz zur Bestätigung Teil der Regel für die Veröffentlichung ist.  
  Proposed fix: Aus der „Regel für die Seite“ der Protokolländerung: „C1: Y_calm entspricht Y_frozen“ bedeutet: „Das Jahr des Führungswechsels darf mit dem Zusatz ‚an ruhigen Tagen bestätigt‘ genannt werden.“ Y_frozen ist das Jahr des Führungswechsels, das die eingefrorenen Tests ausweisen; Y_calm ist das erste Jahr, ab dem der Dollar an ruhigen Tagen in jedem späteren Jahr vorn liegt. Die übrigen Klassen sind C2 (an ruhigen Tagen früher), C3 (später oder an ruhigen Tagen kein Führungswechsel) und C4 (nicht bestimmbar).
- **F13** (major, segment 115): „Coin (Output)“ nennt Bitcoin nicht. Als Stichwort kann „Coin“ so auch als allgemeiner Kryptowährungsbegriff gelesen werden.  
  Proposed fix: Bitcoin-Coin (Output)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F14** (major, segment 116): „Link zu Coin (Output)“ muss auf das eindeutige deutsche Stichwort verweisen.  
  Proposed fix: Link zu „Bitcoin-Coin (Output)“
- **F15** (major, segment 120): Die Ausschlussgrenze „1.000 sats“ verwendet die Einheit hier zum ersten Mal, erklärt sie aber erst weiter unten auf der Seite.  
  Proposed fix: Coins unter 1.000 sats sind in unseren Studien ausgeschlossen. Ein sat ist ein Hundertmillionstel eines Bitcoin.
- **F16** (major, segment 127): „Größenklasse eines Coins (Dollar)“ benennt weder Bitcoin ausdrücklich noch den US-Dollar als Bewertungswährung.  
  Proposed fix: Größenklasse eines Bitcoin-Coins (in US-Dollar)<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F17** (major, segment 128): „Größenklasse eines Coins (Dollar)“ übernimmt die unklare Bezeichnung im Linktext.  
  Proposed fix: Link zur Größenklasse eines Bitcoin-Coins (in US-Dollar)
- **F18** (major, segment 134): „100.000.000“ und „10.000“ ändern die Zahlenschreibweise innerhalb des unverändert zu übernehmenden Inline-Codes.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F19** (critical, segment 146): „Wenn die Rundung bei Bitcoin ab 10.000 sats gezählt wird“ kann als Mindestbetrag der berücksichtigten Coins verstanden werden. Die Einschränkung des Befunds betrifft die Schrittweite, nach der Beträge als rund gelten.  
  Proposed fix: „Der Vorsprung des Dollars bleibt nur bestehen, wenn für runde Bitcoin-Beträge eine Schrittweite von mindestens 10.000 sats verwendet wird; das Ergebnis für die Schrittweite von 1.000 sats steht neben der Überschrift. Der Trend bleibt bestehen.“
- **F20** (major, segment 148): „Liest die Seite die Klasse als … Prüfung“ vermischt die Ergebnisklasse mit der Prüfung. Die Einschränkung betrifft die Einordnung des Ergebnisses und damit den Status der Evidenz.  
  Proposed fix: In dieser Studie waren die Daten bereits untersucht worden. Die Seite ordnet das Ergebnis deshalb einer vorab festgelegten Prüfung an bereits untersuchten Daten zu, nicht einer Bestätigung mit zurückgehaltenen Daten.
- **F21** (major, segment 153): „Anzahl-Umschlag“ lässt offen, was gezählt wird. Das deutsche Stichwort muss den Umschlag nach Coin-Anzahl vom Umschlag nach Bitcoin-Menge unterscheiden.  
  Proposed fix: Umschlag nach Anzahl der Bitcoin-Coins je Größenband<a class="perm" href="#count-turnover" aria-label="Link to Count turnover by size band">#</a>
- **F22** (major, segment 154): „Anzahl-Umschlag“ lässt die Zähleinheit auch im Linktext offen.  
  Proposed fix: Link zum Umschlag nach Anzahl der Bitcoin-Coins je Größenband
- **F23** (major, segment 155): „Ausgaben“ bezeichnet hier fälschlich Geldausgaben statt des Vorgangs des Ausgebens von Coins.  
  Proposed fix: Ausgeben · Register <a href="/methods/measures/#count-turnover-by-band">Version 1</a>, 11. Dezember 2026
- **F24** (major, segment 156): „Wie viele die Gruppe hält“ lässt die Größenklasse wie einen Halter erscheinen. Verglichen werden zwei Anzahlen von Coins derselben Größenklasse.  
  Proposed fix: Wie viele Coins einer Größengruppe in einem Jahr ausgegeben werden, verglichen mit der Anzahl der Coins im Bestand dieser Gruppe.
- **F25** (major, segment 158): „Die das Band an jedem Tag hielt“ schreibt einer Größenklasse das Halten zu. „Gemittelt über die Jahre“ lässt zudem offen, ob es sich auf den Bestand im Nenner oder auf den gesamten Quotienten bezieht.  
  Proposed fix: Die Zahl der pro Jahr verbrauchten Coins wird durch den mittleren täglichen Bestand an nicht ausgegebenen Coins im Größenband geteilt. Für den Nenner wird der tägliche Bestand erst je Jahr und dann über die Jahre gemittelt.
- **F26** (major, segment 162): „Wellen von Dust und Spam bewegen die Zahl“ lässt „Dust“ unerklärt und kann „die Zahl“ auf die zuvor erwähnte Anzahl der Coins statt auf die Umschlagsrate beziehen.  
  Proposed fix: Jeder Coin zählt einmal, unabhängig von seinem Wert. Häufungen von Kleinstbeträgen (Dust) und Spam verändern die Umschlagsrate.
- **F27** (critical, segment 164): „In diesen Jahren“ lässt den Zeitraum 2014–25 weg. „Zuletzt aber weniger“ macht den kleiner gewordenen Unterschied nicht klar.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner.]
- **F28** (major, segment 168): „Difficulty-Periode und Difficulty-Uhr“ setzt englischen Mining-Jargon voraus, wo die Vorlage einen Zeitraum und den Takt der Schwierigkeitsanpassung benennt.  
  Proposed fix: Schwierigkeitsperiode und Takt der Schwierigkeitsanpassung<a class="perm" href="#difficulty-period" aria-label="Link to Difficulty period and difficulty clock">#</a>
- **F29** (major, segment 169): „Difficulty-Periode und Difficulty-Uhr“ übernimmt den unübersetzten Fachjargon im Linktext.  
  Proposed fix: Link zur Schwierigkeitsperiode und zum Takt der Schwierigkeitsanpassung
- **F30** (major, segment 171): „Difficulty-Uhr“ benennt den gerade erklärten Anpassungstakt nicht verständlich und stimmt nach Korrektur nicht mit dem Stichwort überein.  
  Proposed fix: Etwa alle zwei Wochen (2.016 Blöcke) macht Bitcoin das Hinzufügen von Blöcken schwerer oder leichter. Maßgeblich sind die Zeitstempel der Blöcke. Wir nennen das den Takt der Schwierigkeitsanpassung.
- **F31** (major, segment 193): „Fixed-Mix-Geschwindigkeit“ kann als Dauer oder Geschwindigkeit von Transaktionen gelesen werden. Die Messgröße beschreibt, wie oft Coins bei einer festgehaltenen Altersverteilung ausgegeben würden.  
  Proposed fix: Rate für das Ausgeben bei fester Altersverteilung<a class="perm" href="#fixed-mix-velocity" aria-label="Link to Fixed-mix velocity">#</a>
- **F32** (major, segment 194): „Fixed-Mix-Geschwindigkeit“ bezeichnet auch im Linktext die falsche Art von Geschwindigkeit.  
  Proposed fix: Link zur Rate für das Ausgeben bei fester Altersverteilung
- **F33** (major, segment 198): „Fixed-Mix“, „nur Alterung“ und „Ausgaberate“ verdecken, welche Altersverteilung beziehungsweise welche Raten in den Rechnungen konstant bleiben. „Ausgaberate“ kann außerdem als Rate von Geldausgaben gelesen werden.  
  Proposed fix: Aus dem Protokoll: „Feste Altersverteilung F (Altersverteilung im Basiszeitraum × Hazards dieses Quartals)“, neben „tatsächlicher Wert A“ und „nur veränderte Altersverteilung M (Altersverteilung dieses Quartals × H)“, mit „Hazards H und Altersverteilung aus dem Basiszeitraum“. Ein Hazard ist die Rate, mit der Coins einer Altersgruppe ausgegeben werden.
- **F34** (critical, segment 210): „Bis zu diesem Datum bestand“ kann heißen, dass der Plan bis dahin fortbestand. Der Zeitstempel zeigt, dass er spätestens zu diesem Datum bereits existierte.  
  Proposed fix: Wo möglich, halten wir zusätzlich einen Nachweis des Plans im öffentlichen Hauptbuch von Bitcoin fest. Dieser Zeitstempel zeigt, dass der Plan spätestens zu diesem Datum bereits vorlag.
- **F35** (major, segment 218): „Vor einem Reset“ kann einen Neustart oder ein Zurücksetzen des Netzwerks meinen. Hier geht es um die Anpassung der Mining-Schwierigkeit.  
  Proposed fix: Verlangsamung am letzten Tag vor der Anpassung der Mining-Schwierigkeit<a class="perm" href="#last-day-slowdown" aria-label="Link to Last-day slowdown before a reset">#</a>
- **F36** (major, segment 219): „Vor einem Reset“ lässt den Bezug auf die Mining-Schwierigkeit auch im Linktext offen.  
  Proposed fix: Link zur Verlangsamung am letzten Tag vor der Anpassung der Mining-Schwierigkeit
- **F37** (major, segment 232): „Vor einem Reset“ kann als Zurücksetzen des Netzwerks statt als Anpassung der Mining-Schwierigkeit verstanden werden.  
  Proposed fix: Verschiebung des letzten Zeitstempels vor der Anpassung der Mining-Schwierigkeit<a class="perm" href="#timestamp-shift" aria-label="Link to Last-timestamp shift before a reset">#</a>
- **F38** (major, segment 233): „Vor einem Reset“ lässt den Bezug auf die Mining-Schwierigkeit auch im Linktext offen.  
  Proposed fix: Link zur Verschiebung des letzten Zeitstempels vor der Anpassung der Mining-Schwierigkeit
- **F39** (critical, segment 247): „Mit gleichem Kurs“ behauptet gleiche Kurswerte. Die Vergleichskurse sind proportional zum realen Kurs, weil sie mit festen Faktoren daraus berechnet werden.  
  Proposed fix: Vergleichswährungen mit proportionalem Wechselkurs (Placebo-Währungen)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F40** (critical, segment 248): „Mit gleichem Kurs“ wiederholt die falsche Aussage über die Kurswerte im Linktext.  
  Proposed fix: Link zu Vergleichswährungen mit proportionalem Wechselkurs (Placebo-Währungen)
- **F41** (critical, segment 252): „Mit gleichem Kurs“ widerspricht der Multiplikation mit festen Faktoren. „Keine runde Zahl nahe an eine andere fällt“ verschweigt außerdem, dass es um die Abbildung auf einen Wert nahe einer anderen runden Zahl geht.  
  Proposed fix: Aus dem Protokoll: „Ihre 16 Vergleichswährungen mit proportionalem Wechselkurs (der eigene Kurs der Währung × feste Faktoren, die so gewählt sind, dass keine runde Zahl auf einen Wert nahe einer anderen runden Zahl abgebildet wird)“. Der Überschuss an runden Beträgen einer Währung wird mit derselben Messgröße für jede ihrer 16 Vergleichswährungen verglichen.
- **F42** (major, segment 261): „Ausgaben“ lässt hier an Zahlungen denken und stimmt nicht mit dem Filter „Ausgeben“ überein.  
  Proposed fix: Ausgeben · Register <a href="/methods/measures/#age-at-spending">Version 1</a>, 11. Dezember 2026
- **F43** (critical, segment 270): „In diesen Jahren“ lässt den Zeitraum 2014–25 weg. „Zuletzt aber weniger“ macht den kleiner gewordenen Unterschied nicht klar.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner.]
- **F44** (critical, segment 289): „Vor dem Durchlauf festgelegt“ gibt nicht wieder, dass der Plan vor dem Durchlauf verbindlich eingefroren wurde. Das ist hier die entscheidende Absicherung gegen nachträgliche Änderungen.  
  Proposed fix: Die Bezeichnung für das Ergebnis einer Studie stammt aus dem Plan, der vor dem Durchlauf eingefroren wurde.
- **F45** (major, segment 291): „Methods and full results“ bleibt als englischer Navigationsverweis stehen. Leser müssen die genannte Zeile unter der tatsächlichen Abschnittsüberschrift der deutschen Studienseite finden können.  
  Proposed fix: Ersetzen Sie „Methods and full results“ durch die exakte deutsche Überschrift des Zielabschnitts, unverändert von der Studienseite übernommen.
- **F46** (major, segment 301): „Eine ganze Zahl von Tausendern von sats“ verschleiert die einfache Zählregel: Der Betrag muss ein ganzzahliges Vielfaches von tausend sats sein.  
  Proposed fix: Der Anteil der Coins, deren Betrag ein ganzzahliges Vielfaches von tausend sats ist. Ein sat ist ein Hundertmillionstel eines Bitcoin.
- **F47** (major, segment 305): „1.000“ ändert die Zahlenschreibweise innerhalb des unverändert zu übernehmenden Inline-Codes.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F48** (critical, segment 315): „Mit einem glatten Betrag von 10.000 sats“ kann als genau 10.000 sats gelesen werden. Gemeint sind alle ganzzahligen Vielfachen, wie die Beispiele zeigen.  
  Proposed fix: Der Anteil der Coins, deren Betrag ein ganzzahliges Vielfaches von 10.000 sats ist, etwa genau 50.000 oder 120.000 sats. Ein sat ist ein Hundertmillionstel eines Bitcoin.
- **F49** (major, segment 319): „10.000“ ändert die Zahlenschreibweise innerhalb des unverändert zu übernehmenden Inline-Codes.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F50** (major, segment 326): „Abzüglich Zufall“ lässt offen, was abgezogen wird. Die Messgröße zieht einen geschätzten Zufallsanteil ab, nicht den Zufall selbst.  
  Proposed fix: Rund in US-Dollar (um den geschätzten Zufallsanteil bereinigt)<a class="perm" href="#round-in-dollars" aria-label="Link to Round in dollars (net of chance)">#</a>
- **F51** (major, segment 327): „Abzüglich Zufall“ übernimmt die unklare Bezeichnung der bereinigten Messgröße im Linktext.  
  Proposed fix: Link zu „Rund in US-Dollar (um den geschätzten Zufallsanteil bereinigt)“
- **F52** (critical, segment 331): Das nachgestellte „ab $0,50“ lässt offen, ob es die runden Referenzbeträge oder den gemessenen Coin-Wert einschränkt. „Der 3–5 % entfernt gefunden wird“ nennt auch den Bezugspunkt des Zufallsvergleichs nicht.  
  Proposed fix: Ein Coin zählt als rund, wenn sein Wert zum Schlusskurs des Tages höchstens 1 % von einem der Referenzbeträge abweicht. Diese Beträge sind 1, 2, 2,5 oder 5, jeweils multipliziert mit 10ⁿ US-Dollar, beginnend bei 0,50 US-Dollar. Als Schätzung für den Zufallsanteil ziehen wir die Hälfte des Anteils der Coins ab, deren Wert 3–5 % von einem solchen Referenzbetrag entfernt liegt. Coins unter 0,50 US-Dollar bleiben in der Gesamtzahl, werden aber nie als rund gezählt.
- **F53** (major, segment 354): „Unsere wichtigsten Zahlen zu runden Beträgen verwenden diese“ lässt offen, ob „diese“ die Beträge, die Outputs oder die einfachen Transaktionen meint. Die Vorlage benennt die verwendete Transaktionsgruppe.  
  Proposed fix: Eine Transaktion mit einem oder zwei Outputs, also einem oder zwei im Bitcoin-Netzwerk erfassten Beträgen. Für unsere wichtigsten Zahlen zu runden Beträgen verwenden wir diese Transaktionen.
- **F54** (major, segment 356): „Batches“ lässt den Begriff für die gesondert ausgewiesene Gruppe von Transaktionen unübersetzt.  
  Proposed fix: Sammeltransaktionen haben zehn oder mehr Outputs und werden gesondert ausgewiesen.
- **F55** (major, segment 365): „Ausgaben“ bezeichnet Geldausgaben statt des Ausgebens von Coins.  
  Proposed fix: Ausgeben · Im Studientext definiert
- **F56** (critical, segment 372): „In diesen Jahren“ lässt den Zeitraum 2014–25 weg. „Zuletzt aber weniger“ macht den kleiner gewordenen Unterschied nicht klar.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner.]
- **F57** (major, segment 387): „Ausgabenrate“ suggeriert Geldausgaben, und „Coin-Anzahl“ nennt im Stichwort nicht Bitcoin. Die Messgröße zählt vorhandene Bitcoin-Coins, die ausgegeben wurden.  
  Proposed fix: Rate, mit der vorhandene Bitcoin-Coins ausgegeben werden (nach Anzahl)<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F58** (major, segment 388): „Ausgabenrate nach Coin-Anzahl“ übernimmt die irreführende Bezeichnung im Linktext.  
  Proposed fix: Link zu „Rate, mit der vorhandene Bitcoin-Coins ausgegeben werden (nach Anzahl)“
- **F59** (major, segment 389): „Ausgaben“ bezeichnet Geldausgaben statt des Ausgebens von Coins.  
  Proposed fix: Ausgeben · Register <a href="/methods/measures/#count-velocity-existing-stock">Version 1</a>, 13. Dezember 2026
- **F60** (major, segment 396): „Anfangs-Coin“ bezeichnet den Bestand zu Quartalsbeginn nicht klar, und „keine wiederholten Ausgaben“ kann als Ausschluss wiederholter Zahlungen gelesen werden.  
  Proposed fix: Jeder Coin kann nur einmal ausgegeben werden. Die Rate bezieht sich daher auf die zu Quartalsbeginn vorhandenen Coins; mehrmaliges Ausgeben wird nicht gezählt. Coins, die im selben Quartal erzeugt und ausgegeben wurden, bleiben unberücksichtigt.
- **F61** (major, segment 401): „Ausgabenrate nach Coin-Wert“ kann eine in Geld bewertete Ausgabenrate meinen. Gewichtet wird nach der Bitcoin-Menge in den vorhandenen Coins, nicht nach ihrem Dollarwert.  
  Proposed fix: Rate, mit der vorhandene Bitcoin-Coins ausgegeben werden (nach Bitcoin-Menge)<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F62** (major, segment 402): „Ausgabenrate nach Coin-Wert“ lässt auch im Linktext eine Gewichtung nach Dollarwert vermuten.  
  Proposed fix: Link zu „Rate, mit der vorhandene Bitcoin-Coins ausgegeben werden (nach Bitcoin-Menge)“
- **F63** (major, segment 403): „Ausgaben“ bezeichnet Geldausgaben statt des Ausgebens von Coins.  
  Proposed fix: Ausgeben · Register <a href="/methods/measures/#value-velocity-existing-stock">Version 1</a>, 13. Dezember 2026
- **F64** (critical, segment 418): „Nicht feststellbar“ kann grundsätzliche Unfeststellbarkeit bedeuten; die Vorlage sagt nur, dass der Test keine Entscheidung erlaubte. „Zu klein, um zu zählen“ klingt nach Ausschluss aus einer Zählung statt nach einem Effekt unterhalb der Relevanzschwelle.  
  Proposed fix: Einfache Bezeichnungen für ein Testergebnis: Es hat unseren Test bestanden, der Test ließ keine eindeutige Aussage zu, oder der Effekt war zu klein, um relevant zu sein.
- **F65** (major, segment 433): „Der Zeitpunkt im Hauptbuch“ klingt nach einem einzelnen Zeitpunkt, obwohl „timing“ die erfassten Zeitangaben im Allgemeinen meint. „Preisbildung“ kann Marktpreisbildung statt Preissetzung bezeichnen.  
  Proposed fix: Was die im Hauptbuch erfassten Coins, Beträge und Zeitangaben über Sparen, Ausgeben und Preissetzung zeigen können.
- **F66** (major, segment 445): „Difficulty-Periode“ lässt den Bezug zur Mining-Schwierigkeit unübersetzt und verwendet nicht das deutsche Stichwort der Glossardefinition.  
  Proposed fix: Für eine Schwierigkeitsperiode und ein Perzentil (10., 50. oder 90.): Wir bestimmen für jeden Block der Periode mit mindestens zwei Transaktionen die Gebührenrate bei diesem Perzentil und bilden dann den Median dieser Werte. Gebührenraten werden in sats pro virtuellem Byte angegeben, einer Einheit für den Platz im Block.
- **F67** (major, segment 455): „Wert-Umschlag“ lässt einen in Dollar bewerteten Umsatz vermuten. Die Messgröße ist ein Verhältnis von Bitcoin-Mengen desselben Größenbands.  
  Proposed fix: Umschlag nach Bitcoin-Menge je Größenband<a class="perm" href="#value-turnover" aria-label="Link to Value turnover by size band">#</a>
- **F68** (major, segment 456): „Wert-Umschlag“ lässt die Maßeinheit auch im Linktext offen.  
  Proposed fix: Link zum Umschlag nach Bitcoin-Menge je Größenband
- **F69** (major, segment 457): „Ausgaben“ bezeichnet Geldausgaben statt des Ausgebens von Coins.  
  Proposed fix: Ausgeben · Register <a href="/methods/measures/#value-turnover-by-band">Version 1</a>, 11. Dezember 2026
- **F70** (major, segment 458): „Das Bitcoin, das sie hält“ und „dass sie … ausgegeben hat“ machen eine Größenklasse zum Halter und Handelnden. Die Messung vergleicht eine ausgegebene Bitcoin-Menge mit der Bitcoin-Menge im Bestand.  
  Proposed fix: Die Bitcoin-Menge, die in einem Jahr aus Coins eines Größenbands ausgegeben wird, geteilt durch die Bitcoin-Menge im Bestand desselben Bands. Ein Wert von 10 bedeutet, dass die ausgegebene Menge das Zehnfache des Bestands beträgt.
- **F71** (major, segment 460): „Vom Band gehaltenen sats“ und „das Band … ausgegeben hat“ lassen das Größenband wie einen Halter handeln. Es dient nur zur Einteilung der gemessenen Coins.  
  Proposed fix: Für ein Größenband teilen wir die in einem Jahr ausgegebenen sats durch den durchschnittlichen täglichen Bestand in sats. Ein Umschlag von 10 bedeutet, dass die ausgegebene Menge das Zehnfache des durchschnittlichen Bestands beträgt. Das bedeutet nicht, dass sich jeder Coin zehnmal bewegt hat.
- **F72** (critical, segment 466): „In diesen Jahren“ lässt den Zeitraum 2014–25 weg. „Zuletzt aber weniger“ macht den kleiner gewordenen Unterschied nicht klar.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner.]

## Could not verify

- Die exakten deutschen Abschnittsüberschriften und Ergebnisbezeichnungen auf den referenzierten Studien- und Protokollseiten sind nicht mitgeliefert.
- Ob der A–Z-Sprungindex auf der veröffentlichten deutschen Seite nach den deutschen Stichwörtern aufgebaut wird, lässt sich aus den Segmenten nicht prüfen. Die gelieferten Buchstabengruppen folgen der englischen Sortierung.
