# Translation review: /de/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `b8934c0d40e53f4c628ed84458470b67be33e0b6b5e75351b42cb468b463fea6`; 30981 tokens in, 8676 out; about $0.07.

## Verdict

Only after the fixes below. The search description drops a study limitation, and several standalone titles and labels obscure what was measured. The translation also needs to distinguish more clearly between measured timing differences and possible explanations for them.

## Findings

- **F1** (major, segment 1): “Bitcoins Anpassung lockt Miner” drops what Bitcoin adjusts and can sound as if the adjustment attracts miners to Bitcoin, rather than tempting miners to act on the rule.  
  Proposed fix: Bitcoins Anpassung der Mining-Schwierigkeit bringt Miner in Versuchung. Kein Hinweis, dass sie nachgaben
- **F2** (critical, segment 2): “Kleine Effekte bleiben möglich” omits that isolated effects also cannot be ruled out. “Zeitstempel später setzten” can mean entering timestamps at a later moment rather than assigning later times, and “die nächste Anpassung zu erleichtern” makes the adjustment itself sound easier.  
  Proposed fix: Kein Beleg dafür, dass Bitcoin-Miner von 2009 bis 2026 die Blockerzeugung verlangsamten oder spätere Zeiten in Blöcke eintrugen, um bei der nächsten Anpassung eine geringere Mining-Schwierigkeit zu erreichen; kleine oder vereinzelte Effekte lassen sich nicht ausschließen.
- **F3** (major, segment 8): “Die Blöcke wurden nicht nennenswert langsamer” blurs the measured change in how often blocks arrived. “Die aufgezeichneten Zeiten wurden kaum auf spätere Zeitpunkte gesetzt” reads as an assertion that someone deliberately set later times, although the study measured only a timing difference.  
  Proposed fix: <b>In 235 Zeiträumen von je zwei Wochen seit 2009 fanden wir keinen Hinweis darauf, dass Bitcoin-Miner gemeinsam das Mining im nächsten Zeitraum erleichterten: Die Blöcke kamen nicht nennenswert langsamer, und die aufgezeichneten Zeiten lagen nur geringfügig später als erwartet.</b>
- **F4** (major, segment 32): “Langsamerer letzter Tag” does not tell a German reader what was slower: the arrival of blocks, not the day itself.  
  Proposed fix: <tspan font-weight="650">Verlangsamung der Blockfolge am letzten Tag, in der getesteten Hälfte:</tspan> +1,6 % (−0,7 % bis +3,9 %)
- **F5** (major, segment 34): “Langsamerer letzter Tag, Explorationshälfte” obscures what was measured and uses an opaque label for the half investigated first.  
  Proposed fix: <tspan font-weight="650">Verlangsamung der Blockfolge am letzten Tag, in der zuerst untersuchten Hälfte:</tspan> −0,8 % (−3,0 % bis +1,5 %)
- **F6** (major, segment 38): “Langsamerer letzter Tag” does not identify the charted quantity: the change in how quickly blocks arrived on the last day.  
  Proposed fix: <tspan font-weight="650">Verlangsamung der Blockfolge am letzten Tag, in der getesteten Hälfte:</tspan> +1,6 % (−0,7 % bis +3,9 %)
- **F7** (major, segment 40): “Langsamerer letzter Tag, Explorationshälfte” obscures what was measured and uses an opaque label for the half investigated first.  
  Proposed fix: <tspan font-weight="650">Verlangsamung der Blockfolge am letzten Tag, in der zuerst untersuchten Hälfte:</tspan> −0,8 % (−3,0 % bis +1,5 %)
- **F8** (major, segment 49): “Langsamerer letzter Tag” names the day rather than the quantity measured: the slowdown in block arrivals.  
  Proposed fix: Verlangsamung der Blockfolge am letzten Tag
- **F9** (major, segment 55): The repeated label “Langsamerer letzter Tag” does not identify the block arrival rate as what was measured.  
  Proposed fix: Verlangsamung der Blockfolge am letzten Tag
- **F10** (major, segment 65): As a standalone chart title, “Keine nennenswerte Verlangsamung vor der Anpassung” leaves both what slowed and what was adjusted unspecified.  
  Proposed fix: Vor Bitcoins Schwierigkeitsanpassungen kamen die Blöcke nicht nennenswert langsamer
- **F11** (major, segment 85): “Der Uhrentest” is readily read in German as the name of a cognitive screening test, not a statistical test of Bitcoin block timestamps.  
  Proposed fix: Der Test der Blockzeitstempel ergab eine kleine Abweichung.
- **F12** (major, segment 122): “Oder einige Pools verschoben Zeitstempel, die meisten nicht” drops the second “suppose” and can read as a report of actual manipulation rather than a hypothetical example.  
  Proposed fix: Oder nehmen wir an, dass einige wenige Pools Zeitstempel verschoben, die meisten aber nicht.
- **F13** (major, segment 139): “Bei der zeitlichen Planung ihrer Blöcke” makes deliberate planning part of the question. The English asks about differences in block timing or assigned timestamps that the network-wide average could hide.  
  Proposed fix: Unterscheiden sich einzelne Mining-Pools rund um die alle zwei Wochen stattfindende Schwierigkeitsanpassung darin, wann sie Blöcke erzeugen oder welche Zeitstempel sie ihnen geben, ohne dass diese Unterschiede im Durchschnitt des gesamten Netzwerks sichtbar werden?
- **F14** (major, segment 143): “Lautet die weitere Frage, was Ökonomen ein Kollektivhandlungsproblem nennen” reads as a question about what economists call such a problem. The English introduces the collective-action problem itself as the broader economic question.  
  Proposed fix: Wenn Sie Bitcoin nicht nutzen, geht es hier um eine allgemeinere Frage, die Ökonomen als Problem kollektiven Handelns beschreiben: Eine Gruppe gewinnt, wenn sich alle ihre Mitglieder zurückhalten, aber jedes Mitglied gewinnt mehr, wenn es sich nicht zurückhält.
- **F15** (major, segment 172): “Denselben Richtwert” suggests that the confirmation-half calculation produced the same numerical benchmark. It produced different values for the same measure of detection capability.  
  Proposed fix: Die eingefrorene Analyse gibt außerdem die entsprechenden Nachweisgrenzen an, berechnet aus der Streuung in der Bestätigungshälfte selbst: 3,4 % (0,033 in Logarithmen) und 80 s.
- **F16** (major, segment 181): “Ausgleichendes Verhalten einzelner Pools” can suggest that pools act to compensate for one another. The unresolved possibility is that the effects of their actions cancel in the aggregate, whether or not anyone intended that.  
  Proposed fix: ob sich die Effekte des Verhaltens einzelner Pools gegenseitig aufheben und so kleinere oder vereinzelte Effekte verdecken, ist offen.
- **F17** (major, segment 237): “Betrug der mittlere Überschuss am letzten Tag … 5,1 % langsamer” attaches “slower” to the statistical excess rather than to the block sequence, obscuring what the subgroup estimate represents.  
  Proposed fix: entsprach der mittlere Überschuss am letzten Tag in der getesteten Hälfte einer um 5,1 % langsameren Blockfolge (49 Zeiträume).
- **F18** (major, segment 245): “Vor Bitcoins Schwierigkeitsanpassungen” narrows the comparison with prior work to events strictly before the reset. The English says “at” the resets, and the study also uses timing information across the boundary.  
  Proposed fix: bei Bitcoins Schwierigkeitsanpassungen

## Could not verify

- The supplied segments do not identify which charts are configured as page-only or show how their titles, captions, and labels are rendered together.
