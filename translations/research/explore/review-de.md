# Translation review: /de/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `31e1ae680ed3bf9faae1485712ecdf31ef383486524c8e713f248399dd12089f`; 15579 tokens in, 9791 out; about $0.06.

## Verdict

Only after the fixes below. The German needs to distinguish fees attributed to coins from the cost of spending them, preserve what was compared in several findings, and make clear that repeated amounts to an address were not established to be payments.

## Findings

- **F1** (major, segment 24): “Verbindungen, die die Studien erklären” can mean either links that the studies explain or links that explain the studies. The English only means the former.  
  Proposed fix: Von den Studien erklärte Verbindungen
- **F2** (major, segment 26): “Aus der anderen Studie” identifies the source as the other study. “From that study” points to the study just indicated without specifying that it is the other one.  
  Proposed fix: Aus der betreffenden Studie:
- **F3** (major, segment 37): After “als ein runder Bitcoin-Betrag,” the phrase “bei einer Schrittgröße” can be read as applying only to the Bitcoin amount. The step size qualifies the comparison, and the direction of that comparison reverses at the finer step size.  
  Proposed fix: 2025 kamen bei einer bestimmten Schrittweite für runde Beträge runde Dollarbeträge häufiger vor als runde Bitcoin-Beträge. Bei einer feineren Schrittweite war es umgekehrt.
- **F4** (major, segment 39): The first use of “ausgegeben” has no gloss. A general reader can take it to mean paying for something, whereas the study counts bitcoin moved on the blockchain, not necessarily payments.  
  Proposed fix: Wird Bitcoin mehr oder weniger ausgegeben als früher? „Ausgegeben“ heißt hier: auf der Blockchain bewegt, nicht unbedingt als Zahlung.
- **F5** (major, segment 40): The first use of “kleine Coins” does not explain that a Coin is a separate piece of bitcoin, not a whole bitcoin or a different cryptocurrency.  
  Proposed fix: 2023–25 wurden kleine Bitcoin-Coins (einzelne Stücke Bitcoin) häufiger ausgegeben als gleich alte Coins in den Jahren 2013–16, während von der bereits vorhandenen Bitcoin-Menge weniger ausgegeben wurde; der Grund ist nicht geklärt.
- **F6** (critical, segment 42): The trailing “bei gleichem Bitcoin-Betrag” can be read as comparing individual coins of the same value. The English compares large and small coins on an equal-total-bitcoin basis.  
  Proposed fix: Zuletzt ist der Unterschied kleiner geworden. Über zwölf Jahre wurden große Bitcoin-Coins jedoch häufiger ausgegeben als kleine, wenn man beide Gruppen auf denselben Bitcoin-Gesamtbetrag bezieht.
- **F7** (major, segment 43): “Blockplatz” is opaque in a standalone heading and can suggest an individual slot. The English refers to the space in blocks.  
  Proposed fix: Gebühren und Platz in Bitcoin-Blöcken
- **F8** (major, segment 50): “Der Überschuss” does not say what was higher and can be read as a monetary surplus. The English compares how much more frequently round figures occurred than nearby figures.  
  Proposed fix: Bitcoin-Beträge unter 10.000 $ entsprachen von 2020 bis November 2026 häufiger runden Dollarbeträgen als benachbarten Beträgen. Bei runden Beträgen in Euro, Yen, Pfund und Yuan war diese Häufung gegenüber benachbarten Beträgen weit schwächer.
- **F9** (major, segment 57): “Trug Bitcoin in kleinen Stücken … Gebühren” suggests that the bitcoin itself bore or paid the fees. The question is about the share of fees attributed to those pieces.  
  Proposed fix: Entfiel auf kleine Bitcoin-Stücke ein überproportionaler Anteil der Gebühren?
- **F10** (major, segment 60): “Bei fast der Hälfte der Bitcoin-Coins die Gebühren … übersteigen” leaves unclear what would incur the fees. The finding concerns what it would cost to spend the coins with the new signature, not just how much in fees would be attributed to them.  
  Proposed fix: In einem Modell mit einem einzigen festen Gebührensatz würde das Ausgeben von fast der Hälfte der Bitcoin-Coins mit der neuen Signatur, die am wenigsten Platz im Block benötigt, jeweils mehr an Gebühren kosten, als der betreffende Coin enthält. Alle betroffenen Coins sind sehr klein.
- **F11** (critical, segment 62): “Wenn dieselbe Bitcoin-Adresse wiederholt Bitcoin erhielt” makes any repeated receipts at one address sound eligible. The English makes repeated amounts to the same address the subject of the finding.  
  Proposed fix: Wiederkehrende Beträge an dieselbe Bitcoin-Adresse behielten trotz Preisschwankungen 2024–26 häufiger ihren Dollarwert als 2011–15, ihren Bitcoin-Betrag dagegen seltener.
- **F12** (major, segment 63): “Welchen Anteil nehmen Bitcoin-Gebühren von kleinen Beträgen?” is a literal construction that obscures the question: what share of a small amount goes to fees?  
  Proposed fix: Welcher Anteil kleiner Beträge entfällt auf Bitcoin-Gebühren?
- **F13** (major, segment 64): “Kleine Bitcoin-Transaktionen … gaben … für Gebühren ab” makes the transactions sound like actors paying out part of their value. The finding compares the share of transaction value that went to fees.  
  Proposed fix: Von 2012 bis 2025 entfiel bei kleinen Bitcoin-Transaktionen ein weit größerer Anteil ihres Werts auf Gebühren als bei großen.
- **F14** (critical, segment 65): “Sie zeigt, dass” presents the comparison as something the study demonstrates rather than a finding it reports. “Zahlungen … abwanderten” also makes the payments sound like actors; the shift away from Bitcoin is an untested possible explanation.  
  Proposed fix: Die Gebührenstudie verwendet dieselben Größenklassen in Dollar, und zwar für ganze Transaktionen. Sie kommt zu dem Ergebnis, dass bei kleinen Transaktionen ein weit größerer Anteil ihres Werts auf Gebühren entfiel. Das ist für eine weitere mögliche Erklärung des Ergebnisses dieser Studie relevant: Kleine Zahlungen könnten bei steigenden Gebühren von Bitcoin auf andere Wege verlagert worden sein. Keine der beiden Studien prüft diese Erklärung.
- **F15** (major, segment 66): “Die kleinsten Coins” leaves the subject of the standalone question open to being read as small units of any cryptocurrency rather than small pieces of bitcoin.  
  Proposed fix: Werden die kleinsten Bitcoin-Coins in Zeiträumen mit niedrigeren Gebührensätzen häufiger bewegt?
- **F16** (critical, segment 69): “Ein zusätzliches Ausgeben” can mean one extra act of spending. “Extra spends” refers to more coins being spent than expected around that point.  
  Proposed fix: Bei Bitcoin wurden früher etwa eine Stunde oder sechs Blöcke nach dem Eintreffen von Coins mehr Coins ausgegeben als erwartet. Wenn es länger als eine Stunde dauert, bis sechs Blöcke hinzukommen, gibt es dann noch eine solche Häufung? Tritt sie nach sechs Blöcken, nach einer Stunde oder zu keinem der beiden Zeitpunkte auf?
- **F17** (major, segment 70): “Mit runden Dollarbeträgen entstanden” can suggest that dollar amounts were used to create the coins. The comparison is between the coins’ dollar values at creation. The standalone question also leaves “Coins” unqualified.  
  Proposed fix: Werden Bitcoin-Coins, deren Dollarwert bei ihrer Entstehung einem runden Betrag entsprach, früher ausgegeben als Bitcoin-Coins mit einem nicht runden Dollarwert bei ihrer Entstehung?
- **F18** (critical, segment 71): “Zeigt, dass” upgrades “finds” to a demonstration. “Tendenziell” correctly retains the qualification on the result itself and should stay.  
  Proposed fix: Jene Studie fragt, wann die Gebühren von Bitcoin höher sind, und kommt zu dem Ergebnis, dass sie tendenziell höher waren, wenn Blöcke seltener kamen. Diese Studie stellt eine andere Frage: Wie verteilen sich Gebühren auf Coins verschiedener Größe, wenn jede Gebühr nach Wert aufgeteilt wird?
- **F19** (critical, segment 72): “Fester Gebührenpreis” can mean a fixed fee amount rather than the fixed fee rate used in the model. “Leichteste neue Signatur” also leaves it unclear that “lightest” refers to the space the signature uses in a block.  
  Proposed fix: In einem Modell mit einem einzigen festen Gebührensatz würde das Ausgeben von fast der Hälfte der Bitcoin-Coins mit der neuen Signatur, die am wenigsten Platz im Block benötigt, jeweils mehr an Gebühren kosten, als der betreffende Coin enthält. Alle betroffenen Coins sind sehr klein. In den Jahren, die eine andere Studie untersuchte, wurde Coins unter 0,01 Bitcoin ein viel größerer Anteil der Gebühren zugeordnet, als ihrem Anteil am Bitcoin-Bestand entsprach. Dabei wurde jede Gebühr nach Wert aufgeteilt. Wie weit überschneiden sich die beiden Gruppen?
- **F20** (major, segment 73): “Die Coins” leaves the currency unnamed in the question. A reader seeing the question alone should not have to infer that it refers to pieces of bitcoin.  
  Proposed fix: Gehören die Bitcoin-Coins, die mit neuen Signaturen beim Hinzufügen zu einer Transaktion mehr kosten würden, als sie enthalten, zu den kleinen Bitcoin-Coins, die häufiger ausgegeben wurden als früher Coins desselben Alters?
- **F21** (critical, segment 75): “Jene Studie zeigt” presents a demonstrated result where the English reports what that study found. The following limitation that neither result confirms the other should remain unchanged.  
  Proposed fix: Jene Studie kommt zu dem Ergebnis, dass einzelne Beträge unter 10.000 $ häufiger runden Dollarbeträgen entsprachen als benachbarten Beträgen.
- **F22** (critical, segment 76): “Sie stellt nicht fest, dass …” can read as saying that the study did not state or identify something. The limitation is about what the analysis establishes: repeated amounts are not evidence sufficient to classify them as payments.  
  Proposed fix: Die erste Studie ließ offen, ob die Beträge wiederkehrender Zahlungen bei Preisänderungen in Dollar oder in Bitcoin gleich bleiben. Diese Studie greift die Frage indirekt auf, indem sie wiederholte Beträge an dieselbe Adresse untersucht. Sie belegt nicht, dass es sich dabei um Zahlungen handelte.
- **F23** (major, segment 79): “Transaktionen, die … für Gebühren abgeben” treats transactions as actors giving something up. The comparison is between shares of total transaction value that go to fees.  
  Proposed fix: Kommen runde Dollarbeträge in Transaktionen vor, bei denen ein größerer Anteil ihres Werts auf Gebühren entfällt als bei anderen Transaktionen mit demselben Gesamtwert?
- **F24** (major, segment 80): “Aktivität auf der Blockchain mit kleinen Dollarbeträgen” can suggest that dollars themselves move on the blockchain rather than that the amounts have low dollar values. “Zu jenem Zeitpunkt” also leaves the comparison point less clear than the English: the period when blocks arrived slowly and fees were higher.  
  Proposed fix: Wenn Bitcoin-Blöcke in größeren Abständen hinzukommen und die Gebühren höher sind, ist dann die Aktivität auf der Blockchain bei Beträgen mit geringem Dollarwert ein Jahr später niedriger als in dieser Phase?

## Could not verify

- Segment 56: The English “some may be hidden” does not explicitly name what may be hidden. The German takes it to mean some of the locks; the supplied material does not confirm that referent.
