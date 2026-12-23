# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4c6ee9c04bae527fba3e4b19639045f06d2d285a265dc4acca64ecf294513f9f`; 16064 tokens in, 6195 out; about $0.05.

## Verdict

Only after the fixes below. The description weakens an explicit limitation, and several reading-path entries could mislead readers about which users are being compared, what was measured, or whether miners were tested for breaking rules rather than gaming them.

## Findings

- **F1** (critical, segment 2): „Was Studien ergaben und was sie nicht zeigen“ drops „our“ and turns what the studies cannot show into what they do not show. The standalone description also uses „ausgegeben“ without the required first-use gloss, inviting readers to take it to mean payment.  
  Proposed fix: Neu hier? Beginnen Sie mit einer einfachen Frage zum Thema Geld, etwa ob Bitcoin ausgegeben (also im Bitcoin-Netzwerk bewegt, nicht unbedingt als Zahlung) oder gespart wird. Lesen Sie, was unsere Studien ergeben haben und was sich mit ihnen nicht zeigen lässt.
- **F2** (major, segment 7): „Kleine Nutzer“ is a literal rendering that does not tell German readers that the question concerns people who use Bitcoin on a small scale.  
  Proposed fix: <a href="#fees">Sind die Gebühren für Nutzer fair, die Bitcoin in kleinem Umfang verwenden?</a>
- **F3** (critical, segment 19): „Wir sehen keine Menschen“ reports what is not seen rather than what cannot be observed. The gloss „nicht unbedingt bezahlt“ can also suggest that the Coins themselves are being paid for, rather than that moving them does not necessarily constitute a payment.  
  Proposed fix: Ist Bitcoin vor allem ein Zahlungsmittel oder ein Wertspeicher? Wir können keine Menschen beobachten, sondern nur Coins (einzelne Stücke Bitcoin): wie oft sie bewegt werden und wie groß sie sind. „Ausgegeben“ heißt hier: bewegt, nicht unbedingt als Zahlung. Das liefert Hinweise, aber nicht die ganze Antwort.
- **F4** (major, segment 38): „Runde US-Dollar-Beträge“ can be read as amounts denominated in dollars. The measured items are Bitcoin amounts whose converted values are round in US dollars.  
  Proposed fix: Von je 100 Bitcoin-Beträgen im Gegenwert von unter 10.000 US-Dollar ergeben bei der Umrechnung etwa 2,7 mehr einen runden US-Dollar-Betrag, als zufällig zu erwarten wäre. Dieser Überschuss betrifft vor allem Beträge im Gegenwert von unter 3.000 US-Dollar; Euro, Yuan, Yen und Pfund hinterlassen kaum oder keine Spur.
- **F5** (major, segment 42): „Kleine Nutzer“ leaves the comparison group unclear in German. The heading should identify small-scale Bitcoin users and match the links that point to it.  
  Proposed fix: Sind die Gebühren für Nutzer fair, die Bitcoin in kleinem Umfang verwenden?
- **F6** (major, segment 43): „Zahlen kleine Nutzer am Ende mehr als ihren Anteil?“ leaves both the group and the comparison unclear. The question is whether small-scale users pay disproportionately much, not whether they pay more than an assigned share.  
  Proposed fix: Zahlen Nutzer, die Bitcoin in kleinem Umfang verwenden, am Ende unverhältnismäßig viel?
- **F7** (major, segment 45): „Am günstigen Ende des Gebührenmarkts“ is an opaque calque in a standalone finding. It obscures which part of the market saw the largest rise.  
  Proposed fix: Von 2016 bis 2024 waren die Gebührensätze in Zeiten höher, in denen bei Bitcoin weniger Blöcke pro Tag entstanden. Am stärksten stiegen sie bei den günstigsten Transaktionen.
- **F8** (major, segment 54): „Verstößt jemand gegen die Regeln“ narrows the question to outright rule-breaking. In this reading path, „cheating Bitcoin’s rules“ is about gaming the rules to earn more, which need not involve a direct violation.  
  Proposed fix: [Trickst jemand die Regeln von Bitcoin aus, um mehr zu verdienen? Wir haben es geprüft]
- **F9** (major, segment 55): „Das Mining des nächsten Zeitraums erleichterten“ leaves the tested effect buried in jargon for a standalone German reader: whether miners jointly made it easier to produce blocks in the next period.  
  Proposed fix: In 235 Zweiwochenzeiträumen seit 2009 fanden wir keinen Hinweis darauf, dass Bitcoin-Miner gemeinsam die Erzeugung von Blöcken im nächsten Zeitraum erleichterten: Die Abstände zwischen den Blöcken wurden nicht nennenswert größer, und die aufgezeichneten Zeitangaben wurden kaum verschoben.
- **F10** (major, segment 60): „Kleine Nutzer“ repeats the unclear group label. The link text must match the corrected heading in segment 42.  
  Proposed fix: Ihr Befund und ihre Grenzen sind zusammengefasst unter <a href="#fees">Sind die Gebühren für Nutzer fair, die Bitcoin in kleinem Umfang verwenden?</a>.

## Could not verify

- Whether the rendered buttons use the German tooltip text supplied separately in segments 13–15; the title attributes shown in segment 12 are still in English.
- Whether the cited English titles and any reused German section labels match the exact wording on the linked study pages, which were not supplied.
