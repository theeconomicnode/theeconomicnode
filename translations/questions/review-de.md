# Translation review: /de/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6f891bce132abc9c9a890409c32631316a24e370a32a620b7d1fe1538b2ec8e7`; 14020 tokens in, 8074 out; about $0.05.

## Verdict

Only after the fixes below. The German translation leaves some measurements and limitations open to misreading, and several questions do not preserve the English meaning clearly enough to stand on their own.

## Findings

- **F1** (major, segment 8): “Preisen Menschen … in BTC oder Dollar?” can read as “Do people praise …?” rather than asking which unit they use to set prices.  
  Proposed fix: <a href="/questions/priced-in-bitcoin/">Setzen Menschen, die Bitcoin nutzen, ihre Preise in BTC oder in Dollar fest?</a>
- **F2** (major, segment 12): At its first use on the page, “ausgegeben” has no gloss. On its own, the question reads as being about purchases rather than bitcoin moving on the blockchain.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">Wird Bitcoin weniger ausgegeben (auf der Blockchain weiterbewegt, nicht unbedingt als Zahlung) als früher?</a>
- **F3** (major, segment 13): “Kleine Coins” is the first use of “Coins” on the page but does not explain that these are separate pieces of bitcoin, not currencies or whole bitcoin units. “Des gesamten vorhandenen Bitcoin” also leaves the denominator unclear: it is the total amount of bitcoin in existence, not a count of coins.  
  Proposed fix: Kleine Coins (einzelne Stücke von Bitcoin) wurden zuletzt etwas häufiger ausgegeben als gleich alte kleine Coins in den Jahren 2013 bis 2016. Pro Jahr wurde jedoch ein kleinerer Anteil der insgesamt vorhandenen Bitcoin-Menge ausgegeben als 2016 bis 2017.
- **F4** (critical, segment 17): “Coins ab 100” does not say that 100 is the amount of bitcoin in each qualifying coin. “Über zwölf Jahre” can also be read as “more than twelve years,” rather than a period of twelve years.  
  Proposed fix: Über einen Zeitraum von zwölf Jahren wurde Bitcoin in Coins mit mindestens 100 BTC etwa 39-mal so oft ausgegeben wie Bitcoin in den kleinsten Coins. Der Abstand ist zuletzt kleiner geworden. Große Coins bewegten sich weiterhin schneller.
- **F5** (major, segment 21): “Je Platzeinheit” does not identify the space being measured: the fee is per unit of space taken up in a Bitcoin block, not per transaction or per block.  
  Proposed fix: Von 2016 bis 2024 war die typische Gebühr pro Einheit des belegten Platzes im Block höher, wenn Bitcoin weniger Blöcke (Bündel von Transaktionen) erzeugte. Warum, konnten wir nicht klären.
- **F6** (critical, segment 25): “Über 235 Perioden fanden wir im Durchschnitt keine Verlangsamung” leaves it unclear whether 235 is the exact count and makes “im Durchschnitt” sound as though it qualifies how often the researchers found a slowdown. The finding concerns the average size of the slowdown across exactly 235 periods.  
  Proposed fix: Bei der Auswertung von 235 solchen Zeiträumen fanden wir keine Verlangsamung, die im Durchschnitt groß genug gewesen wäre, um ins Gewicht zu fallen.
- **F7** (critical, segment 29): “Das ließ meist nach” says that the pattern usually weakened. The English says that the pattern largely faded, which is about the extent of the change, not how often it occurred.  
  Proposed fix: Diese Häufung ging später weitgehend zurück.
- **F8** (critical, segment 33): “2,7 von je 100 mehr runde Dollarbeträge” obscures that 2.7 is the excess count per 100 amounts, not the total count of round-dollar amounts. “Nahe gelegene Beträge” also fails to make clear that the comparison is with values numerically close to the round dollar amounts.  
  Proposed fix: Von 2020 bis November 2026 gab es bei Bitcoin-Beträgen unter 10.000 US-Dollar je 100 Beträge etwa 2,7 runde Dollarbeträge mehr, als anhand der Häufigkeit von Beträgen knapp unter oder über den runden Dollarwerten zu erwarten gewesen wären. Bei Euro, Yen, Pfund und Yuan war dieser Unterschied deutlich kleiner. Das ist keine Rangfolge der Nutzung.
- **F9** (major, segment 36): “Nutzen größere Bitcoin-Coins häufiger Multisig?” leaves the key term unexplained in a standalone question and makes the coins sound like users rather than the things subject to a multiple-key requirement.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">Sind bei größeren Bitcoin-Coins häufiger mehrere Schlüssel nötig, um sie freizugeben?</a>
- **F10** (critical, segment 37): “Es zeigt keine Sicherheit” can be read as a negative result about security. The English says the measurement does not tell the reader how secure the coins are.  
  Proposed fix: Daraus lässt sich nicht ablesen, wie sicher die Coins sind.
- **F11** (major, segment 41): “Des gesamten Bitcoin” does not clearly name the total bitcoin supply as the denominator. “Wo Gebühren zugeordnet wurden” also obscures the distinction between the coins to which fees were assigned and the people who paid them.  
  Proposed fix: 2025 wurden Coins unter 0,01 Bitcoin etwa 57 % der Bitcoin-Gebühren zugeordnet, obwohl diese Coins in jenem Jahr weniger als ein halbes Prozent der insgesamt vorhandenen Bitcoin-Menge ausmachten. Das zeigt, welchen Coins die Gebühren zugeordnet wurden, nicht, wer sie zahlte.
- **F12** (major, segment 45): “Der günstigste Zeitpunkt” can mean the most convenient or opportune time. The English asks specifically when sending bitcoin costs the least.  
  Proposed fix: <span>Wann kostet es am wenigsten, Bitcoin zu senden?</span><span class="qst qst-in-progress">Test läuft</span>
- **F13** (major, segment 47): “Wenn sich ein altes Bitcoin-Wallet bewegt” sounds as if the wallet itself moves. The question is about whether moving bitcoin out of an old wallet indicates a sale.  
  Proposed fix: <span>Bedeutet ein Transfer aus einem alten Bitcoin-Wallet, dass jemand verkauft?</span><span class="qst qst-in-progress">Test läuft</span>
- **F14** (major, segment 48): “Nach dem Halving” leaves a standalone German question dependent on an untranslated Bitcoin term without saying what is halved.  
  Proposed fix: <span>Können Gebühren nach der Halbierung der Menge an neu ausgegebenem Bitcoin pro Block die Sicherheit von Bitcoin finanzieren?</span><span class="qst qst-planned">Geplant</span>
- **F15** (major, segment 50): “Steigt der Bitcoin-Preis, und …” can ask about a current price rise and joins the two questions with “and.” The English asks about a future rise and uses “or.”  
  Proposed fix: <span>Wird der Bitcoin-Preis steigen, oder ist Bitcoin eine gute Geldanlage?</span><span class="qst qst-out-of-scope">Das untersuchen wir nicht</span>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation needs to preserve the security limitation, make the fee model and its per-coin comparison unambiguous, and clarify two standalone questions.

- **F16** (major, segment 37): “Eine Sperre, die mehrere Schlüssel nennt” can sound as though the coins were blocked. The study counted visible conditions for spending that listed several keys.  
  Proposed fix: Von 2017 bis 2025 war bei mittelgroßen Bitcoin-Coins mehr als viermal so häufig wie bei winzigen Coins eine Bedingung für das Ausgeben zu sehen, in der mehrere Schlüssel angegeben waren.
- **F17** (critical, segment 37): “Es zeigt nicht, wie sicher die Coins sind” narrows the limitation to the degree of safety. The English says the count does not show safety at all.  
  Proposed fix: Aus dieser Zählung lässt sich nichts über die Sicherheit der Coins ableiten.
- **F18** (major, segment 44): “Quantenupgrade” is opaque in a standalone question and can suggest that Bitcoin would adopt quantum technology. In context, the upgrade is meant to protect against attacks using quantum computers.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">Würde eine Umstellung zum Schutz vor Angriffen mit Quantencomputern das Ausgeben kleiner Bitcoin-Coins zu teuer machen?</a>
- **F19** (critical, segment 45): “Mit festem Gebührenpreis” can imply a flat fee. The model holds the fee rate fixed, not the total fee for spending a coin.  
  Proposed fix: In einem Modell mit festem Gebührensatz
- **F20** (critical, segment 45): In “die leichteste … fast die Hälfte der Bitcoin-Coins, alle winzig, mehr an Gebühren kostet, als sie enthält,” “die leichteste” does not make clear that the draft takes up the least space, and the singular “sie” can refer to the entire half. The comparison is between each affected coin’s spending fee and the amount it contains; only the coins in that group are all tiny.  
  Proposed fix: führt der Entwurf mit dem geringsten Platzbedarf dazu, dass bei fast der Hälfte aller Bitcoin-Coins – durchweg Coins mit sehr kleinen Beträgen – die Gebühren für das Ausgeben höher sind als der jeweils im Coin enthaltene Bitcoin-Betrag.
- **F21** (major, segment 55): “Lassen Fed-Zinssenkungen den Bitcoin steigen?” can read as a question about what Fed rate cuts generally do, rather than the forward-looking question in the English.  
  Proposed fix: <span>Werden Zinssenkungen der US-Notenbank Fed den Bitcoin-Kurs nach oben treiben?</span><span class="qst qst-out-of-scope">Das untersuchen wir nicht</span>
