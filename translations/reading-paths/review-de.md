# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `b8304b229feca11d4b8a6abae3193673814e4085cc7747bbaf05a6bfd4133fc3`; 13756 tokens in, 6363 out; about $0.05.

## Verdict

Only after the fixes below. The main issues are wording that can make readers mistake the time between Bitcoin blocks for their transmission speed, wording that obscures what the dollar-roundness result counts, and a description of the mining adjustment that implies a fixed calendar schedule.

## Findings

- **F1** (major, segment 5): „sie zu umgehen“ means bypassing the rules. The English asks whether miners stretch the rules to their advantage, not necessarily whether they bypass them.  
  Proposed fix: Halten sich Miner an die Regeln, wenn es sich lohnen würde, sie zu ihren Gunsten zurechtzubiegen?
- **F2** (major, segment 21): „Große Bitcoin-Coins bewegen sich schneller“ can read as a claim about how quickly individual transfers go through. The finding is about how often Bitcoin held in larger units moves compared with Bitcoin held in smaller units.  
  Proposed fix: [Bitcoin in großen Einheiten wird häufiger bewegt als Bitcoin in kleinen, doch der Unterschied ist kleiner geworden]
- **F3** (critical, segment 39): „2,7 runde US-Dollar-Beträge mehr“ makes the excess sound like a count of US-dollar amounts. It counts Bitcoin amounts whose value is round when expressed in US dollars.  
  Proposed fix: Je 100 Bitcoin-Beträge unter 10.000 US-Dollar sind etwa 2,7 Beträge mehr in US-Dollar rund, als durch Zufall zu erwarten wäre. Dieser Überschuss entfällt vor allem auf Beträge unter 3.000 US-Dollar; Euro, Yuan, Yen und Pfund hinterlassen kaum oder keine Spur.
- **F4** (major, segment 44): „mehr als ihren Anteil“ sounds as though users have an assigned share of a bill and might pay more than that. The English asks whether the fees they bear are disproportionate.  
  Proposed fix: Zahlen kleine Nutzer am Ende einen unverhältnismäßig hohen Anteil der Gebühren?
- **F5** (major, segment 45): In the standalone title, „Blöcke langsamer kamen“ can mean that blocks took longer to reach users, rather than that more time passed between successive blocks.  
  Proposed fix: [Bei größeren Abständen zwischen Bitcoin-Blöcken waren die Gebühren höher]
- **F6** (critical, segment 46): „die Blöcke 10 % langsamer eintrafen“ can attach the 10% comparison to transmission speed. It refers to how quickly blocks followed one another.  
  Proposed fix: Von 2016 bis 2024 lag der typische Gebührensatz etwa 36 % höher, wenn die Bitcoin-Blöcke 10 % langsamer aufeinanderfolgten. Bei den günstigsten Transaktionen war der Anstieg am stärksten.
- **F7** (major, segment 47): „Blöcke langsamer als üblich kamen“ leaves open whether the study measured block transmission. The comparison is with the usual time between blocks.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie zeigt, dass die Gebührensätze stiegen, wenn zwischen den Blöcken mehr Zeit verging als üblich. Am stärksten stiegen sie bei den günstigsten Transaktionen.
- **F8** (major, segment 50): „Jede Ausgabe zahlt eine Gebühr“ makes the spending event the payer and leaves „Ausgabe“ open to being read as issuance rather than spending coins.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie zeigt, wie oft kleine Coins ausgegeben werden. Beim Ausgeben von Coins fällt jedes Mal eine Gebühr an, doch diese Studie misst keine Gebühren.
- **F9** (major, segment 54): „ihren Spielraum auszunutzen“ can mean simply exercising discretion that the rules explicitly allow. The English question is about miners bending the rules to their advantage.  
  Proposed fix: Wenn die Regeln einen Anreiz bieten, sie zu eigenen Gunsten zurechtzubiegen, tun Miner das dann?
- **F10** (critical, segment 57): „die alle zwei Wochen erfolgende Anpassung“ describes the adjustment as occurring on a fixed two-week calendar schedule. The English identifies the adjustment between mining periods described as two-week periods.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie prüft, ob Miner zusammenarbeiteten, um die Anpassung der Mining-Schwierigkeit zwischen den Zweiwochenzeiträumen zu manipulieren.
- **F11** (major, segment 59): In the standalone title, „Blöcke langsamer kamen“ can mean that blocks took longer to reach users, rather than that more time passed between successive blocks.  
  Proposed fix: [Bei größeren Abständen zwischen Bitcoin-Blöcken waren die Gebühren höher]
- **F12** (major, segment 60): „Blockzeiten“ can mean recorded timestamps, while „Blöcke langsamer eintrafen“ can suggest transmission delays. The English is about the time between successive blocks and its relationship to fee rates.  
  Proposed fix: <b>Warum sie in diesem Pfad steht:</b> Sie betrachtet aus Sicht der Nutzer, wie viel Zeit zwischen den Blöcken verging: Bei größeren Abständen zwischen den Blöcken waren die Gebührensätze höher.

## Could not verify

- Whether the rendered page uses the translated tooltips from segments 9–11 in place of the English title attributes shown in segment 8.
- Segment 46 does not specify whether „10% slower“ was calculated from elapsed time between blocks or from blocks per unit of time; the proposed wording does not choose between those definitions.
