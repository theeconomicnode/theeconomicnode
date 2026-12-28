# Translation review: /de/questions/multisig-by-coin-size/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ca64d7cb126d97a4d02a237fc2371953346186c40e257580f700704b2e69fb9a`; 11878 tokens in, 4225 out; about $0.03.

## Verdict

Only after the fixes below. The German description drops a limitation, and several passages blur the distinction between keys visible in a coin’s lock and keys needed to sign. The end of the description also needs to be checked against the complete English source.

## Findings

- **F1** (major, segment 1): The standalone title leaves «Multisig» unexplained and makes the coins the users of it («Nutzen größere Bitcoin-Coins …»), rather than asking what their locks show.  
  Proposed fix: Sind in den Sperren größerer Bitcoin-Coins häufiger mehrere digitale Schlüssel angegeben?
- **F2** (critical, segment 2): The German description omits «A newer kind of coin can hide this.» Without that limitation, readers may take the comparison of visible locks to cover all such locks.  
  Proposed fix: Nach dem ersten Satz ergänzen: Bei einer neueren Art von Bitcoin-Coins kann verborgen bleiben, dass ein Coin an mehrere Schlüssel gebunden ist.
- **F3** (major, segment 5): The heading leaves «Multisig» unexplained and says the coins «nutzen» it, rather than asking what their locks show.  
  Proposed fix: Sind in den Sperren größerer Bitcoin-Coins häufiger mehrere digitale Schlüssel angegeben?
- **F4** (major, segment 6): At its first use, «ausgegeben» is not glossed. A general reader can take it to mean paid to someone, whereas here it means moved on the blockchain.  
  Proposed fix: Ein Coin ist ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde. «Ausgegeben» heißt hier: auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung.
- **F5** (critical, segment 8): «In jedem Ausgeben mit einem Schlüssel» can mean that one key was used to sign, rather than that only one key was visible. «Der Abstand … würde sich … umkehren» also obscures that the point estimate would reverse the direction of the difference, not its magnitude.  
  Proposed fix: Wäre bei jedem Ausgeben, bei dem nur ein Schlüssel erkennbar war, durch einen neueren Coin-Typ eine solche Sperre verborgen geblieben, hätte die Punktschätzung für 2023 bis 2025 einen Unterschied in der entgegengesetzten Richtung ergeben.
- **F6** (critical, segment 10): «Sagt nichts über das Vermögen einer Person» claims that coin size conveys no information about wealth. The English says that the size of a coin is not a person’s wealth.  
  Proposed fix: Die Größe eines Coins ist nicht mit dem Vermögen einer Person gleichzusetzen.
- **F7** (major, segment 10): «Nur eine Unterschrift verlangen» refers to the number of signatures but leaves out the key distinction: only one of the several named keys may be needed to sign.  
  Proposed fix: Eine Sperre kann mehrere Schlüssel nennen, obwohl zum Signieren einer davon genügt.
- **F8** (major, segment 12): «Große Besitzer» does not say what is large and can suggest important owners. «Big holders» means holders with large Bitcoin holdings.  
  Proposed fix: Lesen Sie daraus nicht ab, dass Halter mit großen Bitcoin-Beständen sorgfältiger waren.
- **F9** (major, segment 12): «Ein datiertes Bild» sounds like a dated illustration and does not clearly limit the observation to the period studied.  
  Proposed fix: Für den untersuchten Zeitraum zeigt die Studie, welche Sperren Coins verschiedener Größe beim Ausgeben hatten.
- **F10** (major, segment 12): «Nach Bitcoin-Größe» does not clearly identify the grouping variable as the amount of bitcoin in each coin, as distinct from that coin’s dollar value.  
  Proposed fix: Das Muster hängt davon ab, ob die Coins nach ihrem Betrag in Bitcoin oder nach ihrem Dollarwert gruppiert werden.

## Could not verify

- Segment 2 ends mid-sentence in the supplied English («This counts»). The missing continuation is needed to check what was counted and to complete the German description.
