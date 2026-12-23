# Translation review: /de/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1096ad27d85dab7e684388f6907e2209db1e7410372a3b53b08a54833353f226`; 17852 tokens in, 8027 out; about $0.12.

Segments reviewed this round: [2, 69, 78, 88, 98, 101, 105, 118, 121, 131, 151, 182, 192, 193, 195, 201, 206, 214, 222, 269, 270, 278, 296, 303, 333] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description omits what was measured, several passages change or specify a comparator that the English does not name, and the methods text does not clearly distinguish the age-only prediction from the observed rate.

## Findings

- **F1** (critical, segment 2): „Insgesamt wurde weniger ausgegeben“ drops what decreased: the amount of bitcoin spent, not the number of coins spent or the frequency with which they were spent.  
  Proposed fix: Insgesamt wurde ein geringerer Bitcoin-Betrag ausgegeben; wie viel das Alter erklärt, ist nicht geklärt.
- **F2** (major, segment 101): The German title in brackets replaces „2014–25“ with „im untersuchten Zeitraum“ and supplies an explicit comparator, „als kleine“, that the English title leaves unstated.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied geringer]
- **F3** (critical, segment 101): „Als früher“ makes the comparator explicitly historical. The English sentence says „at the same age“ without specifying the comparator there.  
  Proposed fix: und stellt fest, dass kleine Coins bei gleichem Alter häufiger ausgegeben wurden.
- **F4** (major, segment 105): The German title in brackets replaces „2014–25“ with „im untersuchten Zeitraum“ and adds „als kleine“, which is not stated in the English title.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied geringer]
- **F5** (critical, segment 118): „Mit den Basiszeitraum-Hazards (2013–16) H und der Altersmischung“ does not clearly identify the age mix as coming from the base period too. „Berechnete Umschlagsrate M“ also drops that M is a prediction for what would happen if only the age mix changed, not another observed rate.  
  Proposed fix: Ausgangspunkt sind die Hazardraten H und die Altersverteilung des Basiszeitraums (2013–16). Die beobachtete Umschlagsrate A jedes Quartals wird mit der Umschlagsrate M verglichen, die sich ergäbe, wenn sich nur die Altersverteilung änderte (Altersverteilung dieses Quartals × H), und mit der Umschlagsrate F bei fester Altersverteilung (Altersverteilung des Basiszeitraums × Hazardraten dieses Quartals);
- **F6** (critical, segment 118): „Zum höheren der Residuen der beiden anderen Größenklassen“ selects the comparator by residual value. The English names the larger of the other sizes, not the larger residual.  
  Proposed fix: Abstand zur größeren der beiden anderen Größenklassen +0,22 (+0,14 bis +0,33)
- **F7** (major, segment 118): „Ungeklärt“ is used in three places as the protocol outcome label „unresolved“. The fixed German label is „nicht geklärt“.  
  Proposed fix: Use „nicht geklärt“ for all three occurrences of „unresolved“ in this segment.
- **F8** (major, segment 121): „Ungeklärt“ does not match the glossary's fixed outcome label for „unresolved“. This is the passage that defines the labels used in the results.  
  Proposed fix: „gestützt“, „nicht geklärt“ und „nicht gestützt“
- **F9** (major, segment 121): „Das Tatsächliche minus die Alterung allein“ can be read as subtracting ageing itself. The residual subtracts the rate predicted from the age mix alone from the observed rate.  
  Proposed fix: Das „Residuum“ ist die beobachtete Umschlagsrate abzüglich der Rate, die bei einer Änderung allein der Altersverteilung zu erwarten wäre.
- **F10** (critical, segment 131): „Um +0,18 Mal je Output häufiger“ can be read as a relative multiplier rather than an absolute difference in annual rates. „Zum höheren der Residuen“ also selects a comparator by residual value, whereas the English names the larger of the two other size classes.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">Befund 1</a> · Beobachtung · <b>Gestützt</b></span><br>Bei Outputs unter 0,01 BTC lag die jährliche Rate, mit der sie ausgegeben wurden, 2023–25 höher als bei gleich alten Outputs in den Jahren 2013–16. Die Differenz betrug je Output und Jahr +0,18 (+0,10 bis +0,28); der Abstand zur größeren der beiden anderen Größenklassen betrug +0,22 (+0,14 bis +0,33).
- **F11** (major, segment 182): „Ihr Ergebnis“ says that the preview's result is retained. The English says that the output itself is kept in the materials, not just the result it yielded.  
  Proposed fix: Version 1 war die Vorschau auf Basis des ersten Laufs (Bin-Start-Proxy); sie wurde nie veröffentlicht. Der Text der Vorschau und die Ausgabe des ersten Laufs sind in den Materialien erhalten.
- **F12** (major, segment 192): „On-Chain-Aktivität“ and „On-Chain-Volumen“ leave the relationship to the blockchain in English jargon instead of using the fixed German term „auf der Blockchain“.  
  Proposed fix: Use „<b>Ökonomie der Aktivität auf der Blockchain.</b>“ and „etwa 90 % des Volumens auf der Blockchain“.
- **F13** (major, segment 195): „Den gesamten in einem Jahr bewegten Bitcoin durch den gesamten vorhandenen Bitcoin“ does not clearly name the two amounts in the ratio and reads as though Bitcoin itself were being divided.  
  Proposed fix: Bei diesem Maß wird der gesamte in einem Jahr bewegte Bitcoin-Betrag durch den insgesamt vorhandenen Bitcoin-Betrag geteilt. Diese Studie prüft diese Kennzahl nicht. Wir stellen eine engere Frage zum bereits vorhandenen Bitcoin-Bestand.
- **F14** (critical, segment 201): „Über der höheren Abweichung der beiden anderen Größenklassen“ makes +0,22 a comparison with whichever class has the higher deviation. The English refers back to the other sizes and does not say to select the comparator by deviation.  
  Proposed fix: (bei kleinen Coins lag der Wert pro Jahr um +0,22 über dem Wert der größeren der beiden anderen Größenklassen, Spanne +0,14 bis +0,33)
- **F15** (major, segment 269): „Anteil des Bitcoin in Coins“ does not clearly identify the denominator in a standalone chart title: the amount of bitcoin in the coins in that age group.  
  Proposed fix: Coins, die zuvor vier bis acht Jahre lang nicht ausgegeben worden waren: Anteil ihres Bitcoin-Betrags, der innerhalb eines Jahres ausgegeben wurde
- **F16** (major, segment 303): „Altern verlorene Coins“ makes the coins themselves age and can suggest physical ageing. The quantity that increases is their recorded age; no one has to decide to keep them.  
  Proposed fix: Zur Verlangsamung: Das erfasste Alter verlorener Coins steigt, ohne dass jemand darüber entscheidet.

## Could not verify

- Whether „Validierungsgrenzen“ and „What survives the alternatives“ match the headings readers see on the German page; the headings themselves were not supplied.
- Whether the chart in segments 270 and 278 has a tenfold step or an additive step of ten between gridlines. The German specifies a tenfold step; the English wording can be read either way, and the chart was not supplied.
- Whether the test protocol selects the comparator by coin size or by residual value. The findings for segments 118, 131 and 201 concern the wording of the supplied English, not an independent check of the calculation.
- Whether all required first-use glosses appear at the first occurrence on the full page; only the follow-up segments were supplied.
