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
