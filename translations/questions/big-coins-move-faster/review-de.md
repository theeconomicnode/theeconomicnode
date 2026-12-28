# Translation review: /de/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4d8620839d999ccefeb8f40f2b2a8e3d6c585f62036ae28a476f67ecee4b409c`; 11759 tokens in, 3350 out; about $0.03.

## Verdict

Only after the fixes below. The German needs to state what the 100 Bitcoin threshold applies to, make the basis of the 39-fold comparison clear, and preserve the distinction between movement on the blockchain and spending by holders. The description’s final claim also needs to be checked against the complete English source.

## Findings

- **F1** (critical, segment 2): “Coins ab 100” does not say that the threshold is 100 Bitcoin in each individual Coin; it can be read as a count of Coins. The standalone description also leaves “ausgegeben” open to being read as a payment.  
  Proposed fix: Über zwölf Jahre hinweg wurde Bitcoin in einzelnen Bitcoin-Stücken (Coins) mit jeweils mindestens 100 Bitcoin etwa 39-mal so oft ausgegeben (auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung) wie Bitcoin in den kleinsten Coins. Der Abstand ist zuletzt geschrumpft.
- **F2** (critical, segment 2): The German ends at “Der Abstand ist zuletzt geschrumpft.” The English continues with “Big coins still”, so a qualification to the finding is missing, but the supplied source cuts off before stating it in full.  
  Proposed fix: Restore the final sentence from the complete English description. If it matches segment 8, append: „Große Bitcoin-Coins bewegten sich weiterhin schneller.“
- **F3** (major, segment 6): At the first use in the body, “ausgegeben zu werden” can be read as being used to pay someone. The required gloss distinguishing movement on the blockchain from payment is missing.  
  Proposed fix: Ein Coin ist ein einzelnes, noch nicht ausgegebenes Stück Bitcoin. „Ausgegeben“ heißt hier: auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung.
- **F4** (major, segment 8): The ungrammatical “bei gleicher Bitcoin-Betrag” obscures what is being held equal. The 39-fold comparison is for the same amount of Bitcoin in each size group, not for individual Coins of the same value.  
  Proposed fix: Auf denselben Bitcoin-Betrag je Größenklasse gerechnet, wurden große Coins (100 Bitcoin oder mehr) über zwölf Jahre hinweg etwa 39-mal so oft ausgegeben wie die kleinsten Coins.
- **F5** (major, segment 12): “große Besitzer ausgeben” neither identifies people who hold large amounts of Bitcoin nor says what they are spending. This blurs the distinction between movement of large Coins and spending by those holders.  
  Proposed fix: Dass sich große Coins bewegen, ist nicht damit gleichzusetzen, dass Halter großer Bitcoin-Bestände Bitcoin ausgeben.
- **F6** (critical, segment 13): The bracketed German title drops “2014–25”. Its “zuletzt aber weniger” can also mean that large Coins were spent less often in absolute terms, rather than that the difference narrowed.  
  Proposed fix: Replace only the bracketed translation with: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, zuletzt war der Abstand aber kleiner]

## Could not verify

- Segment 2: The English description ends mid-sentence at “Big coins still”, so its exact final claim cannot be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description needs to make clear what is counted as spending, and the revised text needs to preserve the turnaround unit and the years in the cited study title.

- **F7** (major, segment 2): Read on its own, “Coins ab 100 Bitcoin” does not explain that Coins are separate pieces of bitcoin, and “ausgegeben” can be read as referring only to payments rather than to movements on the Blockchain.  
  Proposed fix: Über zwölf Jahre wurde Bitcoin in Coins (einzelnen Stücken Bitcoin) von mindestens 100 Bitcoin etwa 39-mal so oft ausgegeben (auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung) wie Bitcoin in den kleinsten Coins.
- **F8** (major, segment 13): “Mit einem anderen Datenschnitt” can be read as referring to a different data cutoff date. The English offers a different selection of the data as an alternative to a different time period.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder anhand einer anderen Auswahl aus den Daten prüfen lassen?
- **F9** (major, segment 14): “Auf der öffentlichen Bitcoin-Blockchain durch” can imply that the analyses are performed on-chain. The public Blockchain is the data source, not where the analysis runs.  
  Proposed fix: Wir führen anhand von Daten der öffentlichen Bitcoin-Blockchain Analysen zu jeweils einer Frage durch.
- **F10** (critical, segment 15): “2 bis 3 Werktage” can include Saturdays, changing the unit of the stated turnaround from business days.  
  Proposed fix: Eine fokussierte Analyse beginnt bei 1.000 US-Dollar und dauert in der Regel 2 bis 3 Geschäftstage.
- **F11** (major, segment 15): “Größen” does not tell German readers that the link shows the available scopes of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Leistungsumfänge und Beispielfragen ansehen</a>
- **F12** (critical, segment 16): “Über den genannten Zeitraum” omits the explicit 2014–25 period from the German title and makes readers recover it from the English link.  
  Proposed fix: Geschrieben auf Grundlage der Studie <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins öfter ausgegeben, zuletzt war der Unterschied aber geringer], 14. Dezember 2026.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Publish only after the fixes below. The German needs to make the twelve-year period and the basis of the 39-fold comparison unambiguous, distinguish moving bitcoin from making a payment, and preserve the offer terms and the study period in the translated citation.

- **F13** (critical, segment 2): „Über zwölf Jahre“ can mean more than twelve years. The English gives twelve years as the length of the study period.  
  Proposed fix: Über zwölf Jahre hinweg
- **F14** (critical, segment 2): „Coins ab 100 Bitcoin bei gleichen Beträgen“ does not clearly distinguish the threshold per coin from the equal total amount of bitcoin used for the comparison. „Ab 100 Bitcoin“ can also read as a price rather than the amount in each coin.  
  Proposed fix: Bitcoin-Coins mit jeweils mindestens 100 Bitcoin, bezogen auf denselben Gesamtbetrag in Bitcoin,
- **F15** (major, segment 2): On its own, the description leaves „Coins“ unexplained and lets „ausgegeben“ read as money spent on purchases. The count is of moves on the Blockchain, not necessarily payments.  
  Proposed fix: Use „Bitcoin-Coins (einzelne Stücke Bitcoin)“ at first mention and „ausgegeben (auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung)“ for „ausgegeben“.
- **F16** (major, segment 8): „Darauf wartet, ausgegeben zu werden“ leaves readers with the ordinary payment sense of „ausgegeben“, although the study also counts moves that are not payments.  
  Proposed fix: Ein Coin ist hier ein einzelnes Stück Bitcoin, das noch nicht ausgegeben wurde. „Ausgegeben“ heißt hier: auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung.
- **F17** (critical, segment 8): „Über zwölf Jahre“ can mean more than twelve years, and „bei gleichem Bitcoin-Betrag“ does not make clear that the comparison uses the same total amount of bitcoin, not coins of the same size.  
  Proposed fix: Über zwölf Jahre hinweg wurden große Coins (100 Bitcoin oder mehr je Coin), bezogen auf denselben Gesamtbetrag in Bitcoin, etwa 39-mal so oft ausgegeben wie die kleinsten untersuchten Coins.
- **F18** (major, segment 13): „Mit einer anderen Aufteilung der Daten“ suggests only regrouping the data. A „different cut“ can also mean selecting a different subset.  
  Proposed fix: Möchten Sie das für einen anderen Zeitraum oder anhand einer anderen Auswahl oder Gruppierung der Daten prüfen lassen?
- **F19** (critical, segment 15): „Werktage“ can include Saturdays in German, changing the delivery period stated as „business days“.  
  Proposed fix: dauert in der Regel 2 bis 3 Geschäftstage
- **F20** (major, segment 15): In „Umfang und endgültige Gebühr“, „endgültige“ modifies only the fee. The English explicitly says that the final scope is agreed in writing.  
  Proposed fix: Der endgültige Leistungsumfang und die Gebühr werden schriftlich vereinbart.
- **F21** (critical, segment 16): The bracketed German study title omits „In 2014–25“. Keeping those years in the English link text does not preserve the study period in the German title.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins öfter ausgegeben; zuletzt war der Unterschied aber geringer]
