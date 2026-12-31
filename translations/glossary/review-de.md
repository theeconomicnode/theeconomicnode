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

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. Several segments misstate what is counted or compared, use language that suggests purchases or deliberate holding, or obscure a limitation of the measure. The linked study titles and inline code also need to follow the preservation rules.

- **F73** (major, segment 193): “Gebührenanteil zu Bestandsanteil, nach Coin-Größe” does not name Bitcoin or make clear that the heading describes a ratio of two shares.  
  Proposed fix: Gebührenanteil im Verhältnis zum Anteil am Bitcoin-Bestand, nach Coin-Wert<a class="perm" href="#fee-share-to-held-share-ratio" aria-label="Link to Fee share to held share, by coin size">#</a>
- **F74** (major, segment 194): The standalone link label “Link zu Gebührenanteil zu Bestandsanteil, nach Coin-Größe” leaves both the ratio and its Bitcoin subject unclear.  
  Proposed fix: Link zum Verhältnis von Gebührenanteil und Anteil am Bitcoin-Bestand, nach Coin-Wert
- **F75** (critical, segment 196): “Hält eine Gruppe von Coins” casts the coins as holders, “würde man erwarten” strengthens “might expect,” and “der Gebühren ausmacht” blurs the distinction between fees and the share attributed to the group.  
  Proposed fix: Wenn Coins einer Gruppe 1 von je 100 Bitcoin enthalten, könnte man erwarten, dass auf diese Gruppe auch 1 von je 100 gleich großen Teilen der gesamten Gebühren entfällt. Die Kennzahl gibt an, wie groß der tatsächliche Gebührenanteil im Verhältnis zum erwarteten Anteil war: 100 bedeutet das 100-Fache des erwarteten Anteils.
- **F76** (critical, segment 198): In “im Verhältnis zu ihrem Wert,” “ihrem” can refer to the transaction or fee rather than the individual coins. Their respective values determine how the fee is allocated. “Der gehaltene Wert wird ... gezählt” also obscures that the measurement is the value in the unspent stock, not a count.  
  Proposed fix: Für jedes Kalenderjahr: der Anteil der Transaktionsgebühren des Jahres, der Coins unter 0,01 Bitcoin zugeordnet wird, geteilt durch den Anteil dieser Coins am gesamten Bitcoin-Bestand. Die Gebühr jeder Transaktion wird auf die dabei ausgegebenen Coins aufgeteilt, und zwar im Verhältnis zu deren jeweiligem Wert. Der Wert im Bestand wird am Ende jedes Blocks erfasst und über das Jahr gemittelt.
- **F77** (major, segment 200): The inline formula was translated, including “zeitgewichteter Wert, der ... gehalten wird,” and is no longer the source expression. Inline code must remain unchanged.  
  Proposed fix: <code class="f">R = (fees assigned to coins under 0.01 BTC ÷ all fees) ÷ (time-weighted value held in coins under 0.01 BTC ÷ all value held)</code>
- **F78** (major, segment 202): “Die Bestandsseite zählt das Liegenlassen” implies a decision to leave coins untouched. The measure observes what remains in the stock, not what an owner chooses to do. “Inhaber” also loses the source's specific distinction from an owner.  
  Proposed fix: Ein Coin ist kein Eigentümer, und eine Gebühr gehört zu einer Transaktion. Auf der Gebührenseite geht es um das Ausgeben von Coins, auf der Bestandsseite um die Coins im Bestand. Das Verhältnis gibt daher nicht an, wie viel eine Person an Gebühren gezahlt hat.
- **F79** (critical, segment 204): “Weit mehr Gebühren als Wert” can be read as saying the fees exceed the coins' value. The finding compares their share of fees with their share of the Bitcoin stock. The citation also replaces the required English study title.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Auf kleine Bitcoin-Coins entfällt ein weit größerer Anteil an den Gebühren als am Bitcoin-Bestand.]
- **F80** (major, segment 312): “Anteil offengelegter Multisig-Sperren” can be read as a share of locks rather than a share of coins with that kind of revealed lock. The heading also leaves “Multisig” unexplained and does not name Bitcoin.  
  Proposed fix: Anteil der Bitcoin-Coins mit offengelegter Sperrregel für mehrere Schlüssel (Multisig), nach Coin-Wert<a class="perm" href="#revealed-multisig-share" aria-label="Link to Revealed multisig share, by coin size">#</a>
- **F81** (major, segment 313): “Link zu Anteil offengelegter Multisig-Sperren” carries the same ambiguity about what is counted into the standalone link label and omits Bitcoin.  
  Proposed fix: Link zum Anteil der Bitcoin-Coins mit offengelegter Sperrregel für mehrere Schlüssel (Multisig), nach Coin-Wert
- **F82** (major, segment 314): “Ausgaben” reads as expenditures rather than the on-chain act of spending coins and is prohibited by the German glossary.  
  Proposed fix: Ausgeben von Coins · Register <a href="/methods/measures/#revealed-multisig-share-by-coin-size">Version 1</a>, 29. Dezember 2026
- **F83** (major, segment 315): “Der Anteil, dessen Sperre mehrere Schlüssel nannte” grammatically gives the share a lock. The locks belong to the individual coins being counted.  
  Proposed fix: Unter den einzeln ausgegebenen Coins einer Größenklasse: der Anteil der Coins, deren Sperrregel mehrere Schlüssel nennt. Eine Sperrregel legt fest, welche Bedingung erfüllt sein muss, damit ein Coin ausgegeben werden kann.
- **F84** (critical, segment 317): “Einzel-Coin-Ausgaben” and “Jede Ausgabe zählt einmal” can be read as purchases or as things produced rather than events in which one coin was spent. This obscures the denominator and the counting unit.  
  Proposed fix: Für jeden Zeitraum und jede Größenklasse: Unter den Vorgängen, bei denen genau ein Coin ausgegeben wurde, der Anteil der Vorgänge, bei denen der eingefrorene Klassifikator der Studie die offengelegte Sperrregel als Multisig einstuft (2-von-2, 2-von-3 oder ein anderes m-von-n-Muster). Die Größenklassen richten sich nach dem Wert des Coins in Bitcoin: unter 0,01, 0,01 bis 0,1, 0,1 bis 1, 1 bis 10, 10 bis 100 und 100 oder mehr. Jeder solche Vorgang zählt einmal.
- **F85** (major, segment 319): The inline formula changes the identifiers “share” and “era” and uses “Einzel-Coin-Ausgaben,” which can be mistaken for expenditures. Inline code must remain unchanged.  
  Proposed fix: <code class="f">share(b, era) = single-coin spends in band b revealing multisig ÷ single-coin spends in band b</code>
- **F86** (critical, segment 321): “Multisig-Ausgaben verbergen” can be read as hiding purchases or hiding the spending event itself. The limitation is that a spend can be visible without revealing its multisig rule.  
  Proposed fix: Ausgewertet wird die festgeschriebene Sperrregel, nicht die Zahl der Schlüssel, mit denen tatsächlich signiert wurde. Taproot kann beim Ausgeben eines Coins die Multisig-Sperrregel verbergen, vor allem in den Jahren 2023 bis 2025. Ein einzelner Coin ist nicht mit einem Bestand gleichzusetzen, und sichtbar sind nur ausgegebene Coins.
- **F87** (major, segment 326): “Rund in einer Währung (abzüglich des Zufalls)” does not say what is round and suggests that chance itself is subtracted, rather than the number of matches expected by chance.  
  Proposed fix: Nahe an einem runden Betrag in einer Währung (abzüglich der durch Zufall erwarteten Treffer)<a class="perm" href="#round-in-currency-net" aria-label="Link to Round in a currency (net of chance)">#</a>
- **F88** (major, segment 327): “Link zu Rund in einer Währung (abzüglich des Zufalls)” repeats the unclear subject and subtraction in the standalone link label.  
  Proposed fix: Link zur Kennzahl für Werte nahe runden Beträgen in einer Währung (abzüglich der durch Zufall erwarteten Treffer)
- **F89** (major, segment 329): “Wie viele sind ... nahe an einem runden Betrag ... wert” leaves the main question hard to parse: it asks how many coins have a value close to a round amount in the specified currency.  
  Proposed fix: Wie viele von je 100 gezählten Coins haben in einer bestimmten Währung einen Wert nahe an einem runden Betrag (wie 500 oder 5.000), wenn man die Zahl abzieht, die allein durch Zufall zu erwarten wäre?
- **F90** (critical, segment 331): “Die wir zufällig erwarten würden” means that the expectation is accidental, not that the matches would arise by chance. The 1% condition must also clearly apply to each coin's value in the specified currency.  
  Proposed fix: Für eine Währung und Größenklassen: Man zählt die Coins, deren Wert in dieser Währung zum Tagespreis höchstens 1 % von einem runden Betrag (1, 2, 2,5 oder 5 × 10ⁿ Einheiten) abweicht, und zieht die allein durch Zufall erwartete Anzahl ab. Das Ergebnis wird als Anteil aller infrage kommenden Coins angegeben. Bei anderen Währungen als dem Dollar werden zuerst Coins beiseitegelassen, deren Wert nahe an einem runden Dollarbetrag oder an einem runden Vielfachen von 0,001 Bitcoin liegt.
- **F91** (major, segment 333): The inline formula replaces the source labels with expressions such as “runde Punkte” and “nutzbar nah,” which obscure the terms of the calculation. Inline code must remain unchanged.  
  Proposed fix: <code class="f">Σ over days and round points (near(±1%) − background(3–5% either side) × usable near ÷ background width) ÷ eligible outputs</code>
- **F92** (major, segment 335): “Coins, die wir erkannt hätten” makes the identification limitation sound hypothetical. “Dollar-Doppelgänger” and “Fenster jeder Währung” also obscure which coins are set aside and what the chance estimate adjusts for.  
  Proposed fix: Es geht um Coins, nicht um Zahlungen. Angegeben wird der Überschuss gegenüber der allein durch Zufall erwarteten Anzahl, nicht die Zahl einzeln identifizierter Coins. Werden Coins mit einem Wert nahe an einem runden Dollarbetrag beiseitegelassen, fällt ein Teil des betrachteten Wertebereichs der jeweiligen Währung weg. Die Schätzung der durch Zufall erwarteten Anzahl berücksichtigt das.
- **F93** (major, segment 393): “Beim Hinzufügen” does not say what the coins are added to, and “als sie enthalten” does not name the value being compared with the fee. The standalone heading also omits Bitcoin.  
  Proposed fix: Anteil der Bitcoin-Coins, bei denen die Gebühr für das Hinzufügen zu einer Transaktion höher ist als ihr Wert<a class="perm" href="#share-of-coins-costing-more-than-they-hold" aria-label="Link to Share of coins costing more to add than they hold">#</a>
- **F94** (major, segment 394): “Beim Hinzufügen mehr kosten, als sie enthalten” leaves the fee, the destination and the Bitcoin subject unclear in the standalone link label.  
  Proposed fix: Link zum Anteil der Bitcoin-Coins, bei denen die Gebühr für das Hinzufügen zu einer Transaktion höher ist als ihr Wert
- **F95** (critical, segment 396): “Outputs in einem Block” can restrict the sample to outputs in that block instead of the full unspent-output set at that block. “Neu über diese Linie fällt” does not say which side of the value-versus-fee condition a coin newly enters, and the two benchmark valuations are unclear. “Gebührensatz” also departs from “Gebührenrate” on this page.  
  Proposed fix: Für jeden Signaturtyp und jede Gebührenrate: der Anteil der Coins, deren Wert höchstens so hoch ist wie die Gebühr für das Hinzufügen eines Inputs dieses Typs zu einer Transaktion (Gebührenrate mal virtuelle Größe des Inputs). Grundlage ist der Bestand nicht ausgegebener Outputs zum Stand eines bestimmten Blocks; alle Coins werden dabei mit derselben festen Gebührenrate bewertet. Angegeben werden außerdem der Anteil am gesamten Bitcoin-Bestand, der auf diese Coins entfällt, und der Anteil der Coins, die diese Bedingung erst bei dieser Bewertung erfüllen, verglichen mit der Bewertung aller Coins als Taproot bzw. aller Coins nach ihrem jeweils aktuellen Typ.
- **F96** (critical, segment 398): As in segment 396, “in einem Block” can describe a block's own outputs rather than a snapshot of the full unspent set. “Neu über diese Linie fällt” obscures which coins newly meet the threshold and what valuations they are compared against.  
  Proposed fix: Für jeden Signaturtyp und jede Gebührenrate: der Anteil der Coins, deren Wert höchstens so hoch ist wie die Gebühr für das Hinzufügen eines Inputs dieses Typs zu einer Transaktion (Gebührenrate mal virtuelle Größe des Inputs). Grundlage ist der Bestand nicht ausgegebener Outputs zum Stand eines bestimmten Blocks; alle Coins werden dabei mit derselben festen Gebührenrate bewertet. Angegeben werden außerdem der Anteil am gesamten Bitcoin-Bestand, der auf diese Coins entfällt, und der Anteil der Coins, die diese Bedingung erst bei dieser Bewertung erfüllen, verglichen mit der Bewertung aller Coins als Taproot bzw. aller Coins nach ihrem jeweils aktuellen Typ.
- **F97** (major, segment 400): The inline formula replaces “share(scheme, fee rate)” with “Anteil(Schema, Gebührensatz)” and translates the rest of the expression. Inline code must remain unchanged.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F98** (critical, segment 402): “Ein fester Gebührenpreis” can mean a fixed total fee, not a fixed fee rate. “Entwurfsgrößen der Signaturen” obscures that the signature sizes come from drafts, and “Ausgabe-Layout” can mean the arrangement of outputs rather than the assumed structure of a transaction spending a coin.  
  Proposed fix: Die zusätzlichen Kosten für genau einen weiteren Input, nicht die Kosten dafür, einen Coin allein auszugeben; eine feste Gebührenrate; Signaturgrößen laut Entwurf und eine angenommene Struktur der Transaktion, in der ein Coin ausgegeben wird; ein Coin ist kein Eigentümer.
- **F99** (major, segment 404): The linked citation replaces the required English study title. “Winzige Coins” also invites a reading about physical size rather than very low Bitcoin value.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Wären die Kosten neuer Bitcoin-Signaturen höher als der Wert sehr kleiner Bitcoin-Coins?]
- **F100** (major, segment 410): “Unsere wichtigsten Zahlen ... nutzen diese” leaves the sample unclear: “diese” does not reliably connect the calculation to amounts created by transactions with one or two outputs.  
  Proposed fix: Eine Transaktion, die einen oder zwei Beträge erzeugt, also einzelne Bitcoin-Stücke, die sie weitersendet. Die Beträge aus solchen Transaktionen bilden die Grundlage für unsere Hauptauswertung zu runden Beträgen.
- **F101** (major, segment 419): “Bündelung” suggests deliberate batching rather than a measured concentration of coins being spent around six confirmations.  
  Proposed fix: Häufung beim Ausgeben von Bitcoin-Coins bei sechs Bestätigungen<a class="perm" href="#six-confirmation-bunching" aria-label="Link to Six-confirmation bunching">#</a>
- **F102** (major, segment 420): “Link zu Bündelung” carries the misleading suggestion of batching into the standalone link label.  
  Proposed fix: Link zur Häufung beim Ausgeben von Bitcoin-Coins bei sechs Bestätigungen
- **F103** (major, segment 421): “Ausgaben” suggests expenditures rather than coins being spent and is prohibited by the German glossary.  
  Proposed fix: Ausgeben von Coins · Register <a href="/methods/measures/#six-confirmation-bunching">Version 1</a>, 29. Dezember 2026
- **F104** (major, segment 422): “Die Alter auf beiden Seiten” obscures that the expected count comes from observations at the adjacent ages measured in blocks.  
  Proposed fix: Um wie viele Prozentpunkte häufiger Coins sechs oder sieben Blöcke nach ihrer Entstehung ausgegeben wurden, als anhand der Zahlen für die Blockabstände unmittelbar davor und danach zu erwarten war.
- **F105** (critical, segment 424): “Ausgaben im Alter” suggests that expenditures have ages; the ages are those of the coins when spent. “Placebo-Altern” obscures that 4, 9, 10 and 11 are comparison ages measured in blocks.  
  Proposed fix: Für jedes Jahr oder jeden Monat: der Überschuss der Zahl der Coins, die sechs oder sieben Blöcke nach ihrer Entstehung ausgegeben wurden, gegenüber der anhand der Zahlen für fünf und acht Blöcke erwarteten Zahl, abzüglich des entsprechenden Überschusses bei den Kontrollabständen von 4, 9, 10 und 11 Blöcken. Ein solcher Kontrollabstand dient als Placebo: Dort wird keine Häufung erwartet.
- **F106** (major, segment 426): “Mittelwert über k ... von” changes the inline code, which must remain unchanged even where it contains English words.  
  Proposed fix: <code class="f">W = 100 × [ (n6 + n7) ÷ (n5^(2/3) n8^(1/3) + n5^(1/3) n8^(2/3)) − 1 ] − mean over k in 4, 9, 10, 11 of 100 × [ n_k ÷ e_k − 1 ]</code>
- **F107** (critical, segment 428): “Ausgaben” suggests expenditure and “Bündelung” suggests batching, obscuring the distinction between observed spending and decisions. “3 bis 4 Punkte” leaves the unit unclear; it is percentage points for this measure.  
  Proposed fix: Erfasst wird das Ausgeben von Coins, nicht die Entscheidung dazu. Der Wert hängt von der Vergleichsbasis ab: Mit einer zweiten Vergleichsbasis liegt er in den Jahren 2022 bis 2025 um 3 bis 4 Prozentpunkte niedriger. Ein einzelner Akteur, der in großem Umfang automatisiert Coins ausgibt, kann eine Häufung verursachen. Der Wert eines Coins ist nicht der Wert einer Zahlung.
- **F108** (major, segment 452): The inline formula translates “round amount” and rewrites the separators in the fixed range notation. Inline code must remain unchanged.  
  Proposed fix: <code class="f">round amount × close_usd, binned &lt;3,000; 3,000–10,000; 10,000–30,000; ≥30,000 dollars</code>
- **F109** (major, segment 533): “Gebotene Raten” can be read as instalments, not fee rates. “Schwellen über den Blockplatz” obscures that the cutoffs are weighted by space occupied, not by the number or monetary value of transactions.  
  Proposed fix: Die Kennzahl zeigt die für Blockplatz gebotenen Gebührenraten, nicht die Gebühren, die einzelne Nutzer insgesamt zahlten. Die Schwellen für den günstigen und den teuren Bereich richten sich nach dem belegten Blockplatz: Eine Transaktion, die mehr Platz belegt, zählt stärker als eine, die weniger Platz belegt.

## Minimal-diff review, 2026-12-28

Segments [25, 26, 27, 28, 30, 43, 45, 69, 102, 146, 153, 154, 155, 156, 158, 162, 164, 168, 169, 171, 193, 194, 196, 198, 204, 207, 208, 224, 232, 233, 246, 247, 261, 262, 266, 275, 284, 303, 312, 313, 314, 315, 317, 321, 326, 327, 331, 335, 343, 357, 368, 369, 393, 394, 396, 398, 400, 402, 410, 412, 419, 421, 422, 424, 428, 435, 442, 471, 472, 473, 480, 485, 486, 487, 502, 517, 529, 539, 540, 541, 542, 544, 550] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The translation obscures several measurement definitions, drops the dates from the German version of a repeated study title, and translates an inline formula that must remain unchanged.

- **F110** (major, segment 25): “Rate für das Ausgeben” is unclear on its own: it does not tell German readers what is being spent or what the age adjustment applies to.  
  Proposed fix: Rate, mit der Bitcoin-Coins ausgegeben werden (altersstandardisiert)<a class="perm" href="#age-standardized-spending-rate" aria-label="Link to Age-standardized spending rate">#</a>
- **F111** (major, segment 26): “Link zur altersstandardisierten Rate für das Ausgeben” repeats the heading’s ambiguity about what is being spent.  
  Proposed fix: Link zum Eintrag „Rate, mit der Bitcoin-Coins ausgegeben werden (altersstandardisiert)“
- **F112** (major, segment 28): “wie oft” and “seltener” make this specifically a comparison of spending frequency. The English says “spending” and does not specify a count-based measure here.  
  Proposed fix: So lässt sich das Ausgeben von Coins über mehrere Jahre hinweg auf vergleichbarer Grundlage messen. Die Anteile älterer und jüngerer Coins bleiben dabei gleich, damit ein höherer Anteil älterer Coins nicht den Eindruck erweckt, dass weniger ausgegeben wurde.
- **F113** (major, segment 30): “wie oft Coins ausgegeben würden” again makes the counterfactual specifically about frequency. “Nur Alterung” also obscures what changes in that counterfactual: the distribution across age groups, not the rates within them.  
  Proposed fix: Wir teilen die Coins in Altersgruppen ein und verwenden 2013–16 als Basis. „Nur Änderung der Altersverteilung“ bezeichnet die Rate, mit der Coins ausgegeben würden, wenn jede Altersgruppe ihre Rate von 2013–16 beibehielte und sich nur die Altersverteilung änderte. „Feste Altersverteilung“ verwendet die tatsächlichen Raten bei der Altersverteilung von 2013–16. Was übrig bleibt, ist das Residuum.
- **F114** (major, segment 43): The relative pronoun “die” refers grammatically to “Coins.” The study used and replaced the dating method, not the coins.  
  Proposed fix: Ein vereinfachtes Verfahren zur Datierung von Coins, das wir in unserer Studie zum Ausgeben von Coins zunächst verwendeten und später ersetzten.
- **F115** (major, segment 102): “In diesen Jahren” leaves the dates in the English link rather than stating them in the German title. The German title also leaves “Coins” unidentified as Bitcoin coins.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins öfter ausgegeben als kleine, doch zuletzt war der Unterschied kleiner]
- **F116** (major, segment 146): “T2 und T5 bestehen” can read as saying the tests exist rather than that they pass. The criterion and its consequence also lose the quotation boundaries that identify them as wording from the protocol.  
  Proposed fix: Aus der Tabelle „How the result is classified“ [Wie das Ergebnis eingestuft wird] des Protokolls: „Confirmed, narrower“ [Bestätigt, enger] gilt, wenn „T2 und T5 bestanden sind; T3 nicht bestanden ist“. Die Folge lautet dort: „Der Vorsprung des Dollars besteht nur, wenn für runde Bitcoin-Beträge eine Schrittweite von mindestens 10.000 sats verwendet wird; das Ergebnis bei 1.000 sats steht neben der Überschrift. Der Befund zum Trend bleibt bestehen.“
- **F117** (major, segment 153): “Umschlag nach Anzahl der Coins je Größenband” can be read as a breakdown by coin count. The breakdown is by coin size; the turnover is calculated from counts, not Bitcoin amounts. The heading also needs to identify the coins as Bitcoin coins.  
  Proposed fix: Umschlag der Bitcoin-Coins je Größenklasse (nach Anzahl)<a class="perm" href="#count-turnover" aria-label="Link to Count turnover by size band">#</a>
- **F118** (major, segment 154): “nach Anzahl der Coins je Größenband” does not clearly distinguish how turnover is measured from how coins are grouped.  
  Proposed fix: Link zum Eintrag „Umschlag der Bitcoin-Coins je Größenklasse (nach Anzahl)“
- **F119** (critical, segment 158): “Coins, die an jedem Tag … vorhanden waren” can mean coins that were present throughout the year. The denominator is the average of the daily counts, whether or not the same coins were present on successive days. “Verbrauchte Coins” also departs from the fixed term “ausgegebene Coins” and can imply the Bitcoin value was consumed.  
  Proposed fix: Für jedes Jahr wird die Zahl der ausgegebenen Coins durch den Durchschnitt der täglichen Anzahlen nicht ausgegebener Coins in der Größenklasse geteilt. Die so berechneten Jahreswerte werden über die Jahre gemittelt.
- **F120** (major, segment 164): “In diesen Jahren” leaves the period unstated in German, and “Coins” does not identify Bitcoin in the cited title.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins öfter ausgegeben als kleine, doch zuletzt war der Unterschied kleiner]
- **F121** (major, segment 194): “Gebührenanteil zu Bestandsanteil” does not say what stock the denominator refers to. The heading specifies the Bitcoin stock.  
  Proposed fix: Link zum Eintrag „Gebührenanteil im Verhältnis zum Anteil am Bitcoin-Bestand, nach Coin-Wert“
- **F122** (major, segment 207): “Rate für das Ausgeben bei fester Altersmischung” does not make clear on its own that the measure concerns the age distribution of Bitcoin coins.  
  Proposed fix: Rate, mit der Bitcoin-Coins bei fester Altersverteilung ausgegeben werden<a class="perm" href="#fixed-mix-velocity" aria-label="Link to Fixed-mix velocity">#</a>
- **F123** (major, segment 208): “Rate für das Ausgeben bei fester Altersmischung” repeats the heading’s ambiguity about what is being spent and whose ages are held fixed.  
  Proposed fix: Link zum Eintrag „Rate, mit der Bitcoin-Coins bei fester Altersverteilung ausgegeben werden“
- **F124** (major, segment 232): “Zurücksetzen der Schwierigkeit” suggests a return to a previous or default setting. Here “reset” is Bitcoin’s periodic difficulty adjustment, which can go in either direction.  
  Proposed fix: Verlangsamung am letzten Tag vor der Schwierigkeitsanpassung<a class="perm" href="#last-day-slowdown" aria-label="Link to Last-day slowdown before a reset">#</a>
- **F125** (major, segment 233): “Zurücksetzen der Schwierigkeit” again implies a return to an earlier setting rather than a periodic adjustment.  
  Proposed fix: Link zum Eintrag „Verlangsamung am letzten Tag vor der Schwierigkeitsanpassung“
- **F126** (major, segment 246): “Zurücksetzen der Schwierigkeit” misidentifies the difficulty adjustment as a return to a previous or default setting.  
  Proposed fix: Verschiebung des letzten Zeitstempels vor der Schwierigkeitsanpassung<a class="perm" href="#timestamp-shift" aria-label="Link to Last-timestamp shift before a reset">#</a>
- **F127** (major, segment 247): “Zurücksetzen der Schwierigkeit” repeats the misleading name for the difficulty adjustment.  
  Proposed fix: Link zum Eintrag „Verschiebung des letzten Zeitstempels vor der Schwierigkeitsanpassung“
- **F128** (major, segment 261): “Nullwährungen” is an opaque label that can suggest currencies with no value. The English identifies them as placebo currencies constructed for comparison.  
  Proposed fix: Fiktive Vergleichswährungen mit proportionalem Wechselkurs (Placebo-Währungen)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F129** (major, segment 262): “Nullwährungen” obscures that the link points to an entry about constructed comparison currencies.  
  Proposed fix: Link zum Eintrag „Fiktive Vergleichswährungen mit proportionalem Wechselkurs (Placebo-Währungen)“
- **F130** (major, segment 266): “Nullwährungen” obscures the role of the 16 comparison currencies, and the German drops the quotation boundary around the wording attributed to the protocol.  
  Proposed fix: Aus dem Protokoll: „ihre 16 fiktiven Vergleichswährungen mit proportionalem Wechselkurs (der Wechselkurs der Währung × feste Konstanten, die so gewählt sind, dass keine runde Zahl auf einen Wert nahe einer anderen runden Zahl abgebildet wird)“. Der Überschuss an runden Beträgen für eine Währung wird mit dem nach demselben Verfahren ermittelten Überschuss für jede ihrer 16 Vergleichswährungen verglichen.
- **F131** (major, segment 284): The German title says “In diesen Jahren” instead of giving the period and does not identify the coins as Bitcoin coins.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins öfter ausgegeben als kleine, doch zuletzt war der Unterschied kleiner]
- **F132** (major, segment 312): “Anteil der Bitcoin-Coins mit …” reads as a share of all Bitcoin coins. The measure covers only coins spent on their own; “revealed” does not describe a check of the entire stock.  
  Proposed fix: Anteil mit offengelegter Sperrregel, die mehrere Schlüssel nennt (Multisig), unter einzeln ausgegebenen Bitcoin-Coins, nach Coin-Wert<a class="perm" href="#revealed-multisig-share" aria-label="Link to Revealed multisig share, by coin size">#</a>
- **F133** (major, segment 313): “Anteil der Bitcoin-Coins mit …” repeats the implication that the denominator is all Bitcoin coins rather than coins spent on their own.  
  Proposed fix: Link zum Eintrag „Anteil mit offengelegter Sperrregel, die mehrere Schlüssel nennt (Multisig), unter einzeln ausgegebenen Bitcoin-Coins, nach Coin-Wert“
- **F134** (major, segment 327): “Rund in einer Währung” does not make sense as a standalone German link label. It drops the heading’s explicit reference to a value near a round amount.  
  Proposed fix: Link zum Eintrag „Nahe an einem runden Betrag in einer Währung (abzüglich der durch Zufall erwarteten Treffer)“
- **F135** (major, segment 368): “Rund in Dollar” is an opaque calque. It does not tell a standalone reader that the measure concerns values near a round dollar amount.  
  Proposed fix: Nahe an einem runden Dollarbetrag (abzüglich der durch Zufall erwarteten Treffer)<a class="perm" href="#round-in-dollars" aria-label="Link to Round in dollars (net of chance)">#</a>
- **F136** (major, segment 369): “Rund in Dollar” carries the same ambiguity into the standalone link label.  
  Proposed fix: Link zum Eintrag „Nahe an einem runden Dollarbetrag (abzüglich der durch Zufall erwarteten Treffer)“
- **F137** (major, segment 394): “beim Hinzufügen” leaves out what the coins are added to, and “Coins” leaves out Bitcoin. The link label is less specific than the translated heading when read by itself.  
  Proposed fix: Link zum Eintrag „Anteil der Bitcoin-Coins, bei denen die Gebühr für das Hinzufügen zu einer Transaktion höher ist als ihr Wert“
- **F138** (major, segment 400): The inline formula has been translated, including the notation “share(scheme, fee rate)”. The entire inline code span must remain unchanged.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F139** (critical, segment 419): “bei sechs Bestätigungen” locates the measured concentration at exactly six confirmations. The definition covers spends six or seven blocks after creation.  
  Proposed fix: Häufung beim Ausgeben von Bitcoin-Coins rund um die sechste Bestätigung<a class="perm" href="#six-confirmation-bunching" aria-label="Link to Six-confirmation bunching">#</a>
- **F140** (major, segment 442): “In diesen Jahren” does not name the period in German, and the title does not identify the coins as Bitcoin coins.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins öfter ausgegeben als kleine, doch zuletzt war der Unterschied kleiner]
- **F141** (major, segment 471): “nach Anzahl der Coins” can read as grouping by coin count rather than measuring the rate by count. The standalone heading also leaves out Bitcoin.  
  Proposed fix: Rate, mit der bereits vorhandene Bitcoin-Coins ausgegeben werden (gemessen an der Anzahl)<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F142** (major, segment 472): “nach Anzahl der Coins” repeats the ambiguity about whether coin count is the basis for calculation or a way of grouping the results.  
  Proposed fix: Link zum Eintrag „Rate, mit der bereits vorhandene Bitcoin-Coins ausgegeben werden (gemessen an der Anzahl)“
- **F143** (major, segment 485): “nach Bitcoin-Betrag” can suggest a breakdown into amount bands. Here the Bitcoin amount is the basis for calculating the rate, in contrast with the count-based measure.  
  Proposed fix: Rate, mit der bereits vorhandene Bitcoin-Coins ausgegeben werden (gemessen am Bitcoin-Betrag)<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F144** (major, segment 486): “nach Bitcoin-Betrag” repeats the ambiguity about whether amounts are used to group coins or to calculate the rate.  
  Proposed fix: Link zum Eintrag „Rate, mit der bereits vorhandene Bitcoin-Coins ausgegeben werden (gemessen am Bitcoin-Betrag)“
- **F145** (major, segment 539): “nach Bitcoin-Betrag je Größenband” blurs two distinct things: coin size defines the groups, while the amount of Bitcoin is what the turnover calculation measures.  
  Proposed fix: Umschlag der Bitcoin-Coins je Größenklasse (berechnet anhand der Bitcoin-Beträge)<a class="perm" href="#value-turnover" aria-label="Link to Value turnover by size band">#</a>
- **F146** (major, segment 540): “nach Bitcoin-Betrag je Größenband” repeats the ambiguity between the grouping and the basis for calculating turnover.  
  Proposed fix: Link zum Eintrag „Umschlag der Bitcoin-Coins je Größenklasse (berechnet anhand der Bitcoin-Beträge)“
- **F147** (major, segment 542): “Das … ausgegebene Bitcoin” reads like a single bitcoin rather than the total amount of Bitcoin spent from the group. The numerator and denominator are both amounts, not coin counts.  
  Proposed fix: Der Bitcoin-Betrag, der in einem Jahr aus einer Größenklasse ausgegeben wird, geteilt durch den Bitcoin-Betrag im Bestand dieser Gruppe. Ein Wert von 10 bedeutet, dass das Zehnfache des Bestands ausgegeben wurde.
- **F148** (major, segment 550): “In diesen Jahren” leaves the dates unstated in German, and the cited title does not identify the coins as Bitcoin coins.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins öfter ausgegeben als kleine, doch zuletzt war der Unterschied kleiner]

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193, 326, 327, 331, 349] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The changed segments need to distinguish the two excess measures, identify which pairs the percentages refer to, preserve the limitation on inferring how people think, and keep the inline formula unchanged.

- **F149** (major, segment 180): “Überschuss wiederholter Beträge, die … ihren Dollarwert oder ihren Betrag in Bitcoin behalten” reads as one combined excess for amounts meeting either condition. The English names two separate excess measures.  
  Proposed fix: Wiederholte Bitcoin-Beträge bei Kursschwankungen: Überschuss über das Zufallsniveau, getrennt nach stabilem US-Dollar-Wert und stabilem Betrag in Bitcoin<a class="perm" href="#recurring-amount-dollar-excess" aria-label="Link to Dollar-kept and bitcoin-kept excess of repeated amounts through price swings">#</a>
- **F150** (major, segment 181): “Überschuss … ihren Dollarwert oder ihren Betrag in Bitcoin behalten” makes the accessible link label sound as though it points to one combined measure rather than two separate measures.  
  Proposed fix: Link zum Eintrag „Wiederholte Bitcoin-Beträge bei Kursschwankungen: Überschuss über das Zufallsniveau, getrennt nach stabilem US-Dollar-Wert und stabilem Betrag in Bitcoin“
- **F151** (critical, segment 185): In “vom Rest der Anteil, dessen USD-Wert innerhalb von 2 % blieb”, “dessen” assigns the USD value to the share itself rather than to the remaining output pairs. Both tolerances describe changes between the two outputs in a pair.  
  Proposed fix: Bitcoin-Seite: der Anteil dieser Paare, bei denen sich der Betrag in sats um höchstens 0,5 % änderte; Dollar-Seite: der Anteil der übrigen Paare, bei denen sich der Wert in US-Dollar um höchstens 2 % änderte.
- **F152** (critical, segment 185): “In Prozentpunkten der Schwankungspaare” can be read as referring to pairs of price swings. The reference is to pairs of counted outputs that meet the price-move threshold stated above.  
  Proposed fix: Die Differenz wird in Prozentpunkten angegeben und bezieht sich auf die Output-Paare, die die genannte Schwelle für die Kursänderung erfüllen.
- **F153** (major, segment 187): The inline code was changed: “share”, “mean_perm” and “price” were replaced with “Anteil”, “Perm.-Mittel” and “Preis”, and the numeric notation and parenthetical were also altered. The inline formula must be preserved verbatim.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F154** (critical, segment 189): “Ein erhaltener Dollarwert zeigt kein Denken in Dollar” can be read as saying that a received dollar value shows an absence of dollar thinking. The English says that an unchanged dollar value does not establish how anyone thinks.  
  Proposed fix: Aus einem gleichbleibenden Dollarwert lässt sich nicht schließen, dass jemand in Dollar denkt.
- **F155** (major, segment 326): In the standalone heading, “nach Coin-Wert” can mean by market value rather than by the amount in bitcoin. “Sperrregel für mehrere Schlüssel” also does not explain what the rule specifies: how many of the available keys are needed.  
  Proposed fix: Einzeln ausgegebene Bitcoin-Coins: Anteil mit offengelegter Regel dafür, wie viele von mehreren Schlüsseln zur Freigabe nötig sind (Multisig), nach Betrag in Bitcoin<a class="perm" href="#revealed-multisig-share" aria-label="Link to Revealed multisig share, by coin size">#</a>
- **F156** (major, segment 327): The accessible link label repeats the ambiguous “nach Coin-Wert” and the opaque “Sperrregel für mehrere Schlüssel”. It should identify the grouping by amount in bitcoin and explain what the revealed rule specifies.  
  Proposed fix: Link zum Eintrag „Einzeln ausgegebene Bitcoin-Coins: Anteil mit offengelegter Regel dafür, wie viele von mehreren Schlüsseln zur Freigabe nötig sind (Multisig), nach Betrag in Bitcoin“
- **F157** (critical, segment 349): “Erwartete Anzahl” makes the chance baseline an absolute count in both sentences. The English specifies a net excess over chance without specifying that the baseline is a count.  
  Proposed fix: Es geht um Coins, nicht um Zahlungen. Angegeben wird der Nettoüberschuss gegenüber dem, was durch Zufall zu erwarten wäre, nicht die Zahl der Coins, die wir identifiziert haben. Werden Coins mit einem Wert nahe an einem runden Dollarbetrag beiseitegelassen, fällt ein Teil des betrachteten Wertebereichs jeder Währung weg. Bei der Schätzung dessen, was durch Zufall zu erwarten wäre, wird dieser Wegfall berücksichtigt.
