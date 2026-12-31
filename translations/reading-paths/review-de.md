# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `494b42339a05bfdd5bd89473b1ecee7cc7aa2f12e792be1945d65fae172d4e20`; 16390 tokens in, 6580 out; about $0.10.

## Verdict

Publish as a labelled translation only after the fixes below. The German drops or weakens limitations, omits parts of two study titles, and obscures what was measured in the block-timing studies.

## Findings

- **F1** (critical, segment 2): “Was Studien ergaben und was sie nicht zeigen” drops “our” and changes what the studies cannot show into what they do not show. The standalone description also leaves “ausgegeben” open to being read as payment.  
  Proposed fix: Neu hier? Beginnen Sie mit einer einfachen Frage zu Geld, etwa ob Bitcoin ausgegeben (also bewegt, nicht unbedingt für eine Zahlung) oder gespart wird. Lesen Sie, was unsere Studien ergeben haben und was sie nicht zeigen können.
- **F2** (major, segment 8): At the first visible use of “ausgegeben,” the required gloss is missing. Readers can take the question to be about payments rather than movement on the blockchain.  
  Proposed fix: <a href="#spent">Wird Bitcoin ausgegeben oder gespart?</a> („Ausgegeben“ heißt hier: auf der Blockchain bewegt, nicht unbedingt für eine Zahlung.)
- **F3** (critical, segment 19): “Wir sehen keine Menschen” says that the researchers do not see people, rather than that the data does not let them observe people. The English states a limit of the evidence.  
  Proposed fix: Wir können keine Menschen beobachten, sondern nur Coins (einzelne Stücke Bitcoin): wie oft sie bewegt werden und wie groß sie sind.
- **F4** (critical, segment 24): The German title omits “In 2014–25” and leaves “Coins” unqualified. “Zuletzt aber weniger deutlich” can also suggest weaker evidence rather than a smaller difference in how often the coins were spent.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben als kleine; zuletzt war der Unterschied geringer]
- **F5** (major, segment 37): The German title omits “like $50,” the concrete example that shows a general reader what a round dollar figure means.  
  Proposed fix: [Entsprechen Bitcoin-Beträge runden Dollarbeträgen, etwa 50 US-Dollar?]
- **F6** (major, segment 38): “Den Beträgen daneben” does not clearly identify the comparison as amounts just above or below the round dollar figures. It can sound like a reference to entries placed beside them in a table.  
  Proposed fix: Seit 2020 entsprechen Bitcoin-Beträge unter 10.000 US-Dollar häufiger runden Dollarbeträgen als Beträgen knapp darüber oder darunter. Runden Beträgen in Euro, Yen, Pfund und Yuan entsprechen sie weit seltener.
- **F7** (critical, segment 45): “Langsamere Blöcke” can mean that individual blocks took longer to process. The finding concerns the time between successive blocks.  
  Proposed fix: Von 2016 bis 2024 gingen größere Abstände zwischen Bitcoin-Blöcken mit höheren Gebühren einher; die niedrigsten Gebühren stiegen am stärksten.
- **F8** (critical, segment 54): “Könnten gemeinsam bremsen” frames the possibility as present and leaves unclear what the miners could slow down. The English asks whether they used a capability they had during the period studied to slow Bitcoin down.  
  Proposed fix: [Bitcoins Miner hatten die Möglichkeit, das Netzwerk gemeinsam zu verlangsamen. Haben sie das getan?]
- **F9** (major, segment 55): “Blockzeiten” can be read as the times recorded on blocks, obscuring the distinction between the two measurements in the result.  
  Proposed fix: In 235 Zweiwochenzeiträumen des Bitcoin-Netzwerks zeigte der netzwerkweite Durchschnitt weder bei den Abständen zwischen den Blöcken noch bei den auf den Blöcken vermerkten Zeitangaben ein Muster, das stark genug war, um ins Gewicht zu fallen.
- **F10** (major, segment 56): “Die Regel zu manipulieren, die alle zwei Wochen zurücksetzt, wie schwer das Mining ist” can imply that miners changed the rule itself and that difficulty returned to an earlier setting. The English describes testing whether miners worked together to exploit the rule that sets the difficulty anew.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie prüft, ob Miner zusammenarbeiteten, um die Regel auszunutzen, nach der alle zwei Wochen neu festgelegt wird, wie schwierig das Mining ist.
- **F11** (critical, segment 57): “Einzelne Miner oder Gruppen von Minern … nicht ausschließen” can sound like an inability to exclude those miners from the sample. The limitation is that the study cannot rule out action by one miner or one group acting on its own.  
  Proposed fix: <b>Was die Studie nicht zeigt:</b> Sie kann nicht ausschließen, dass ein einzelner Miner oder eine einzelne Gruppe von Minern allein handelte. Ebenso wenig kann sie Effekte ausschließen, die kleiner sind als der Schwellenwert, den wir vorab als relevant festgelegt haben.

## Could not verify

- Whether the localized strings in segments 13–15 are inserted into the button title attributes in segment 12 on the rendered German page.
- Whether the cited titles and their bracketed German translations match the titles on the linked study pages.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. Several changed segments obscure what was measured or compared, and the wording about rules overstates their possible influence.

- **F12** (critical, segment 15): “Bestimmen” asks whether rewards and rules determine what happens. “Shape” asks whether they influence it.  
  Proposed fix: Beeinflussen Belohnungen und Regeln, was im Bitcoin-Netzwerk geschieht?
- **F13** (major, segment 21): Read on its own, “bei einer Schrittgröße und seltener bei einer feineren” does not tell a general reader that the steps are the distances between amounts counted as round.  
  Proposed fix: 2025 kamen runde US-Dollar-Beträge bei größeren Abständen zwischen den als rund gezählten Werten häufiger vor als runde Bitcoin-Beträge; bei kleineren Abständen war es umgekehrt.
- **F14** (critical, segment 33): “Eine Sperre mit mehreren Schlüsseln” describes how the lock works, not what the study could see: a lock that explicitly names several keys. “Einige” can also be read as referring to the tiny coins rather than the locks.  
  Proposed fix: Bei Bitcoin zeigten einzeln ausgegebene Coins mittlerer Größe in den Jahren 2017–25 mehr als viermal so oft wie winzige Coins eine Sperre, die mehrere Schlüssel ausdrücklich aufführte. Manche solcher Sperren könnten verborgen sein.
- **F15** (major, segment 42): “Der Überschuss” can sound like a surplus of money. The comparison is about how much more often round figures occurred than nearby amounts, not how much money there was.  
  Proposed fix: Von 2020 bis November 2026 kamen bei Bitcoin-Beträgen unter 10.000 US-Dollar runde US-Dollar-Werte häufiger vor als benachbarte Werte. Bei runden Werten in Euro, Yen, Pfund und Yuan war dieser Häufigkeitsunterschied weit geringer.
- **F16** (major, segment 50): “Am günstigen Ende” is a literal rendering that does not clearly identify which values rose most in percentage terms: the low fee rates.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie zeigt, dass die Gebührensätze von 2016 bis 2024 in zweiwöchigen Zeiträumen tendenziell höher lagen, wenn die Blöcke langsamer kamen als im jeweils vorangegangenen Zeitraum. Bei niedrigen Gebührensätzen war der prozentuale Anstieg am größten.
- **F17** (critical, segment 56): “Anstieg” suggests an increase over time rather than an excess over the expected number of coins. “Bis 2025 war … übrig” can also be read as a state lasting until 2025, rather than as the result observed by 2025.  
  Proposed fix: Bei Bitcoin wurden in den vier Jahren ab 2015 etwa eine Stunde nach ihrem Eintreffen mehr Coins ausgegeben als erwartet; 2025 war von dieser Häufung nur noch ein kleiner Teil übrig.
- **F18** (critical, segment 59): “Tragen … weit mehr Gebühren als Wert” can mean that the fees exceed what the coins are worth. The finding compares the share of fees with the share of the Bitcoin stock. The linked study title also omits the required English original.  
  Proposed fix: <span class="badge b-study">Studie</span> <span class="muted">24. Dezember 2026</span>
<a class="pt" href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Kleine Bitcoin-Coins: ein weit größerer Anteil an den Gebühren als am Bitcoin-Bestand]
- **F19** (critical, segment 60): “In fünf geprüften Jahren 2018–25” can read as if 2018–25 were itself the five-year period. The study tested five years within that wider range.  
  Proposed fix: Bei Bitcoin war in fünf untersuchten Jahren im Zeitraum 2018–25 der Anteil der Gebühren, der Coins mit weniger als 0,01 Bitcoin zugeordnet wurde, etwa 60- bis 140-mal so groß wie der Anteil dieser Coins am Bitcoin-Bestand.
- **F20** (major, segment 61): “Mehr als ihr Anteil an den Gebühren” asks whether the coins’ share of the fees exceeds that same share. The benchmark is their share of the Bitcoin stock.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie prüft diese Frage: Entfällt auf Coins mit weniger als 0,01 Bitcoin ein größerer Anteil an den Gebühren als am Bitcoin-Bestand?
- **F21** (major, segment 63): The link gives only “Würden neue Bitcoin-Signaturen …” and omits the exact English title required when citing one of the project’s own pages.  
  Proposed fix: <span class="badge b-study">Studie</span> <span class="muted">26. Dezember 2026</span>
<a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Würden neue Bitcoin-Signaturen mehr kosten als der Bitcoin-Betrag in winzigen Coins?]
- **F22** (major, segment 64): “Gebührenpreis” can suggest a flat total fee rather than a fixed fee rate, and “leichteste” can mean easiest rather than the signature that takes up the least space. Both matter to understanding the model on its own.  
  Proposed fix: In einem Modell mit einem einzigen festen Gebührensatz würden mit der neuen Signatur, die am wenigsten Platz im Block benötigt, bei fast der Hälfte der Bitcoin-Coins die Gebühren den jeweiligen Bitcoin-Betrag übersteigen. Alle betroffenen Coins sind sehr klein.
- **F23** (critical, segment 67): “Bestimmen” asks whether rewards and rules determine what happens, a stronger claim than the influence conveyed by “shape.”  
  Proposed fix: Beeinflussen Belohnungen und Regeln, was im Bitcoin-Netzwerk geschieht?

## Minimal-diff review, 2026-12-28

Segments [15, 33, 42, 50, 56, 57, 59, 60, 61, 63, 64, 67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The German should preserve the timing of the decline, make clear that the signature cost is compared with the amount in each coin, and avoid implying that rewards and rules determine what happens on Bitcoin.

- **F24** (critical, segment 56): “2025 war” places the observation in 2025, but “by 2025” marks the point by which the excess had already shrunk.  
  Proposed fix: Bis 2025 war von diesem Überschuss nur noch ein kleiner Teil übrig.
- **F25** (major, segment 63): “der Bitcoin-Betrag in winzigen Coins” can read as the combined amount in all tiny coins. The question compares the cost with the amount in each coin.  
  Proposed fix: [Würden neue Bitcoin-Signaturen mehr kosten als der Betrag in einem einzelnen winzigen Bitcoin-Coin?]
- **F26** (critical, segment 67): “Bestimmen” implies that rewards and rules determine what happens, which is stronger than “shape.” The identical English question in segment 15 uses the faithful “Beeinflussen.”  
  Proposed fix: Beeinflussen Belohnungen und Regeln, was im Bitcoin-Netzwerk geschieht?

## Minimal-diff review, 2026-12-28

Segments [15, 21, 24, 29, 33, 42, 49, 50, 56, 57, 59, 60, 61, 63, 64, 65, 66, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The German title for the spending study needs its own date range, and several summaries need clearer wording about what was compared, when it was measured, or which fees were counted.

- **F27** (major, segment 21): The placement of “bei einer Schrittgröße” makes it sound as though the step size applies only to the Bitcoin amounts. The English compares both currencies at each step size, with the result reversing at the finer one.  
  Proposed fix: 2025 kamen bei einem bestimmten Abstand zwischen den als rund geltenden Beträgen runde Dollarbeträge häufiger vor als runde Bitcoin-Beträge. Bei einem kleineren Abstand war es umgekehrt.
- **F28** (critical, segment 24): “Über den genannten Zeitraum” replaces “In 2014–25” with a reference outside the German title. A reader seeing the German title on its own cannot tell which years the finding covers.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, zuletzt war der Unterschied aber geringer]
- **F29** (major, segment 49): “seine Bündel von Transaktionen langsamer hinzufügte” can be read as taking longer to process each batch. The comparison is about how far apart new batches arrived.  
  Proposed fix: Von 2016 bis 2024 lagen die Gebühren tendenziell höher, wenn im Bitcoin-Netzwerk neue Gruppen von Transaktionen in größeren Abständen hinzukamen. Bei niedrigen Gebühren war der prozentuale Anstieg am größten.
- **F30** (major, segment 50): “die Blöcke langsamer kamen” leaves the comparison less clear than the approved wording “in größeren Abständen aufeinanderfolgten”: what changed from one two-week period to the next was the spacing between blocks.  
  Proposed fix: wenn die Blöcke in größeren Abständen aufeinanderfolgten als im jeweils vorangegangenen Zeitraum
- **F31** (critical, segment 56): “2025 war …” gives a state in 2025 but does not explicitly preserve “by 2025,” which marks the endpoint by which the earlier excess had largely faded.  
  Proposed fix: bis 2025 war diese Häufung auf einen kleinen Rest zurückgegangen.
- **F32** (major, segment 59): “Anteil an den Gebühren” drops the explicit scope of “On Bitcoin.” In the standalone title, “Bitcoin-Coins” identifies the coins, but does not tell readers whether the fees are network fees or other charges associated with bitcoin.  
  Proposed fix: [Kleine Bitcoin-Coins: ein weit größerer Anteil an den Netzwerkgebühren als am Bitcoin-Bestand]
- **F33** (major, segment 61): The question beginning “Entfällt auf Coins” omits “On Bitcoin.” The cutoff in Bitcoin identifies the size of the coins, not which fees the study counts.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie prüft diese Frage: Entfällt auf Coins mit weniger als 0,01 Bitcoin ein größerer Anteil an den Netzwerkgebühren als am Bitcoin-Bestand?
- **F34** (major, segment 63): “der Bitcoin-Betrag in winzigen Coins” can sound like the combined amount in many coins. The comparison is with the amount in an individual coin.  
  Proposed fix: [Würden neue Bitcoin-Signaturen mehr kosten, als ein winziger Bitcoin-Coin enthält?]

## Minimal-diff review, 2026-12-29

Segments [36, 37, 38, 39] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The German should make clear that the receipts recur, not that their amounts are already identical, and should preserve the scope of the study question and the meaning of its limitation.

- **F35** (major, segment 37): “Wiederholte Beträge” reads as amounts that were already identical. What recurred was receipt at the same address; whether the amounts matched in dollars or in bitcoin was the comparison.  
  Proposed fix: Wenn dieselbe Bitcoin-Adresse wiederholt Bitcoin erhielt, stimmte der Dollarwert der Beträge trotz Preisschwankungen 2024–26 häufiger überein als 2011–15, der Betrag in Bitcoin dagegen seltener.
- **F36** (major, segment 38): “Stark schwankt” restricts the question to large price swings, which the English does not specify. “Wiederholte Bitcoin-Beträge” also makes it sound as though the amounts in bitcoin already match, although that is one of the possibilities being tested.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie prüft diese Frage: Wenn der Bitcoin-Preis schwankt, bleibt bei wiederholten Übertragungen von Bitcoin dann der Dollarwert oder der Betrag in Bitcoin gleich?
- **F37** (major, segment 39): “Ein erhaltener Dollarwert” can mean a dollar value that was received, especially after a reference to an address receiving bitcoin. The limitation concerns a dollar value that stayed the same.  
  Proposed fix: <b>Was die Studie nicht zeigt:</b> Dass der Dollarwert gleich bleibt, zeigt nicht, dass jemand in Dollar denkt.
