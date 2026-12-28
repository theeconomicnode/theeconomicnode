# Translation review: /de/questions/bitcoin-spent-less/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2bb5f6a3014f2e67a144efc57c34141d0535ddae7c886d60a46ce8b373327b90`; 11839 tokens in, 3132 out; about $0.03.

## Verdict

Die deutsche Fassung ist erst nach den folgenden Korrekturen und dem Abgleich mit der vollständigen englischen Beschreibung als gekennzeichnete Übersetzung veröffentlichungsreif.

## Findings

- **F1** (critical, segment 2): Die deutsche Beschreibung endet nach „2013 bis 2016“ und lässt damit den sichtbaren zweiten Befund aus: „But each year a smaller share of all existing bitcoin was …“. So fehlt der Gegensatz zwischen der etwas häufigeren Bewegung kleiner Coins und dem jährlich kleineren Anteil am gesamten vorhandenen Bitcoin-Bestand.  
  Proposed fix: Nach dem ersten Satz ergänzen: „Doch jedes Jahr wurde ein kleinerer Anteil des gesamten vorhandenen Bitcoin-Bestands …“ Den Satz erst nach Abgleich mit der vollständigen englischen Beschreibung abschließen.
- **F2** (major, segment 2): In der alleinstehenden Beschreibung kann „ausgegeben“ als Zahlung für einen Kauf verstanden werden. Erfasst wird aber die Bewegung der Coins, unabhängig davon, ob damit jemand bezahlt wurde.  
  Proposed fix: „wurden zuletzt etwas häufiger ausgegeben“ durch „wurden zuletzt etwas häufiger ausgegeben (also weiterbewegt, nicht unbedingt als Zahlung)“ ersetzen.
- **F3** (major, segment 6): „ausgegeben zu werden“ verwendet den Begriff im sichtbaren Seitentext, ohne ihn bei der Einführung zu erklären. Dass auch Bewegungen ohne Zahlung zählen, wird erst in Segment 10 deutlich.  
  Proposed fix: „Ein Coin ist ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde. ‚Ausgegeben‘ bedeutet hier: weiterbewegt, nicht unbedingt als Zahlung.“
- **F4** (critical, segment 8): „ein knappes Ergebnis“ erweckt den Eindruck, das Ergebnis habe eine Schwelle nur knapp erreicht. „A narrow result“ schränkt dagegen die Reichweite des Befunds ein.  
  Proposed fix: „ein knappes Ergebnis“ durch „ein Befund mit begrenzter Reichweite“ ersetzen.
- **F5** (critical, segment 12): „nicht als Hinweis auf weniger Menschen“ geht über „not as fewer people using Bitcoin“ hinaus: Es verwirft bereits die Lesart als Indiz, während das Englische die gemessene Bewegung des Bestands von einer Aussage über die Zahl der Nutzenden abgrenzt.  
  Proposed fix: „Lesen Sie das als Maß dafür, wie viel vom vorhandenen Bitcoin-Bestand jedes Jahr bewegt wurde, nicht als Aussage darüber, dass weniger Menschen Bitcoin nutzten.“

## Could not verify

- Segment 2: Die englische Beschreibung bricht nach „was“ ab. Der genaue Wortlaut und etwaige weitere Angaben im zweiten Satz lassen sich daher nicht prüfen.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description can be read as referring to coin issuance, and the offer text needs clearer wording for the analysis options and turnaround.

- **F6** (major, segment 2): In the standalone description, „Bitcoin-Coins wurden … ausgegeben“ can mean that coins were issued. The English refers to existing coins being moved, not necessarily used for payments.  
  Proposed fix: Kleine Bitcoin-Coins wurden in jüngerer Zeit etwas häufiger ausgegeben (auf der Blockchain bewegt) als gleich alte kleine Coins im Zeitraum von 2013 bis 2016.
- **F7** (major, segment 13): „Mit einem anderen Datenschnitt“ can suggest using a snapshot from another date rather than selecting a different portion of the data. The English offers this as an alternative to changing the period.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder mit einer anderen Auswahl der Daten prüfen lassen?
- **F8** (major, segment 14): „Auf der öffentlichen Bitcoin-Blockchain“ can make it sound as though the analyses are executed on-chain rather than carried out using public blockchain data.  
  Proposed fix: Wir führen anhand von Daten aus der öffentlichen Bitcoin-Blockchain Analysen zu jeweils einer Frage durch.
- **F9** (critical, segment 15): „2 bis 3 Werktage“ can include Saturdays in German, changing which days count toward the stated turnaround of 2 to 3 business days.  
  Proposed fix: Eine fokussierte Analyse beginnt bei 1.000 US-Dollar und dauert in der Regel 2 bis 3 Geschäftstage.
- **F10** (major, segment 15): „Umfang und endgültige Gebühr“ applies „endgültig“ only to the fee, whereas the English says that the final scope is also agreed in writing.  
  Proposed fix: Der endgültige Leistungsumfang und die endgültige Gebühr werden schriftlich vereinbart.
- **F11** (major, segment 15): „Größen“ does not tell German readers that the link shows the available scopes of commissioned work.  
  Proposed fix: <a href="/work-with-us/">Verfügbare Leistungsumfänge und Beispielfragen ansehen</a>
