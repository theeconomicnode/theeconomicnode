# Translation review: /de/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cd188243a5c95871192e0831da4e6d78e7d0860606c1d5a661af1aad0145e30d`; 15811 tokens in, 7275 out; about $0.10.

Segments reviewed this round: [2, 79, 106, 120, 127, 139, 145, 155, 299, 370, 373] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to make the counting window, the creation-time comparison and the statistical comparisons unambiguous, and restore the date range in the translated study title.

## Findings

- **F1** (critical, segment 79): „In einem Bereich von 1 % zu beiden Seiten von 100 $“ can be read as a band 1% wide in total. The English counts amounts up to 1% away from $100 on either side.  
  Proposed fix: Wir haben jeden Bitcoin-Betrag zum Schlusskurs des jeweiligen Tages in Dollar umgerechnet und gezählt, wie viele Beträge höchstens 1 % von 100 $ entfernt lagen.
- **F2** (critical, segment 106): Only the round-dollar group is explicitly classified „bei ihrer Entstehung“. For the comparison group, „deren Wert in Dollar unrund ist“ leaves open whether the value is measured at creation or later.  
  Proposed fix: Werden Coins (einzelne Stücke Bitcoin), deren Wert bei ihrer Entstehung einem runden Dollarbetrag entsprach, nach kürzerer Zeit ausgegeben (das heißt: auf der Blockchain bewegt, nicht unbedingt als Zahlung) als Coins, deren Wert bei ihrer Entstehung einem unrunden Dollarbetrag entsprach?
- **F3** (critical, segment 106): „Im im Titel genannten Zeitraum“ replaces the actual date range in the German title with a reference to the English title.  
  Proposed fix: <span class="muted">Zusammen mit <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner].</span>
- **F4** (major, segment 120): „Erwartete Nahzahl = Hintergrund × nutzbares Breitenverhältnis“ does not clearly identify either quantity as a count of outputs. In particular, „Hintergrund“ could refer to the bands themselves rather than the count in them.  
  Proposed fix: erwartete Anzahl im Nahband = Anzahl in den Hintergrundbändern × Verhältnis der nutzbaren Breiten
- **F5** (major, segment 120): „Jede Währung … gegen 16 konstruierte Vergleichskurse“ sounds like a comparison with the exchange rates themselves. The matched-rate nulls are benchmarks calculated using those rates.  
  Proposed fix: Sekundär, deskriptiv (je 2.000 Ziehungen): Für jede Währung wurde der Überschuss nach Zeitraum (2020–22, 2023–26) und Betragsgröße mit den Überschüssen verglichen, die sich bei 16 künstlichen Wechselkursen mit demselben Verlauf wie der tatsächliche Kurs ergeben; dabei galt eine Untergrenze von 0,1 Prozentpunkten.
- **F6** (critical, segment 120): „Die Kriterien erfüllt … keine andere Zelle erfüllt sie“ turns a singular reference into a claim about multiple criteria. The explicit antecedent of “it” is the 0.1-percentage-point floor.  
  Proposed fix: Diese Untergrenze erreicht der Euro bei Beträgen unter 10 Tsd. $ in 2023–26 (0,19 Prozentpunkte, 95-%-Intervall 0,12 bis 0,27); keine andere Zelle erreicht sie.
- **F7** (major, segment 145): „Wörtliche Prozentbänder“ does not tell German readers what the alternative calculation would change. The contrast is between boundaries at the stated percentage distances and the log-symmetric boundaries actually used.  
  Proposed fix: Bänder, deren Grenzen genau den angegebenen prozentualen Abständen entsprechen, würden die äußeren Ränder um höchstens ein Viertelprozent von R verschieben;
- **F8** (critical, segment 155): „In einem Bereich von 1 % zu beiden Seiten“ can again be read as a total width of 1%, rather than counting amounts up to 1% away on either side.  
  Proposed fix: Dann haben wir gezählt, wie viele Beträge höchstens 1 % von einer runden Zahl wie 20, 50, 100 oder 250 entfernt lagen.
- **F9** (major, segment 155): „Setzen dessen runde Zahlen … an andere Stellen“ makes the round numbers sound like properties of the exchange rate itself. Then „der Euro … übertrifft … alle sechzehn“ sounds as though the euro is being compared directly with the rates, rather than its excess being compared with the excesses calculated using them.  
  Proposed fix: Dann haben wir für jede dieser Währungen den Überschuss mit den Überschüssen verglichen, die sich bei sechzehn künstlichen Wechselkursen ergeben. Diese folgen genau demselben Verlauf wie der tatsächliche Kurs, aber bei ihnen fallen andere Beträge auf runde Zahlen. Von den untersuchten Kombinationen aus Währung, Betragsgröße und Zeitraum liegt nur der Euro-Überschuss bei Beträgen unter 10.000 $ in den Jahren 2023 bis 2026 über allen sechzehn Vergleichswerten und über der Untergrenze von 0,1 Prozentpunkten, und das nur wenig.
- **F10** (major, segment 373): „Aber nur knapp“ can suggest that the result barely passed a test. “But only slightly” describes how little the euro result stood out from the results obtained with the invented rates.  
  Proposed fix: In diesen Daten hob sich das Euro-Ergebnis für 2023 bis 2026 tatsächlich von den Ergebnissen der künstlichen Vergleichskurse ab, allerdings nur geringfügig.

## Could not verify

- Whether the required first-use glosses are in the right places on the full page; only selected segments were supplied.
- Whether the authors intended “it” in segment 120 as shorthand for the full secondary rule rather than the explicitly named floor.
