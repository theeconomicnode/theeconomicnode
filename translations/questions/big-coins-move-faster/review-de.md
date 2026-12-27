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
