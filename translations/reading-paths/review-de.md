# Translation review: /de/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `dff97b307d32d5a3de510dd4dab7e67ab6a8da23b20c61566c900859fb809156`; 13726 tokens in, 4524 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the limits of what the studies can show, clarify what two findings measure, and correct several labels and questions that are unclear in German.

## Findings

- **F1** (critical, segment 2): “was unsere Studien fanden und was nicht” reads as what the studies found and did not find. The English instead distinguishes what they found from what they cannot show.  
  Proposed fix: Neu hier? Beginnen Sie mit einer einfachen Frage über Geld, etwa ob Bitcoin ausgegeben oder gespart wird, und erfahren Sie, was unsere Studien ergeben haben und was sie nicht zeigen können.
- **F2** (major, segment 8): “Was die Chain zeigt” uses unexplained English jargon for the public Bitcoin record. A reader new to Bitcoin may not know what the topic label refers to.  
  Proposed fix: Replace only the visible label “Was die Chain zeigt” with “Was das öffentliche Register von Bitcoin zeigt”.
- **F3** (major, segment 11): “Halten die Regeln” can sound like a question about whether the rules remain valid, rather than whether they are followed when breaking them pays.  
  Proposed fix: Werden die Regeln auch dann eingehalten, wenn es sich lohnt, sie zu brechen?
- **F4** (critical, segment 26): “in geringerem Umfang ausgegeben” suggests a smaller volume of bitcoin spent. The comparison is about how often existing bitcoin is spent overall.  
  Proposed fix: Kleine Bitcoin-Coins werden häufiger ausgegeben als früher Coins desselben Alters, während Bitcoin insgesamt seltener ausgegeben wird. Inwieweit das allein auf ältere Coins zurückgeht, ist ungeklärt.
- **F5** (major, segment 38): “Auf welche Währungen runden Bitcoin-Beträge?” makes it sound as though the amounts are being rounded to a currency. The question is which currencies yield round numbers when the amounts are expressed in them.  
  Proposed fix: Replace the bracketed translation only with “[In welchen Währungen ergeben Bitcoin-Beträge runde Zahlen?]”.
- **F6** (critical, segment 39): “2,7 von 100 … sind über den Zufall hinaus in US-Dollar rund” does not clearly identify 2.7 per 100 as the excess over the number expected by chance, rather than a share of individual amounts identified as non-random.  
  Proposed fix: Bei Bitcoin-Beträgen unter 10.000 US-Dollar gibt es je 100 Beträge etwa 2,7 runde US-Dollar-Beträge mehr, als durch Zufall zu erwarten wären. Dieser Überschuss entfällt überwiegend auf Beträge unter 3.000 US-Dollar; Euro, Yuan, Yen und Pfund hinterlassen kaum oder keine Spur.
- **F7** (major, segment 52): “Halten die Regeln” can sound like a question about whether the rules remain valid, rather than whether they are followed when breaking them pays.  
  Proposed fix: Werden die Regeln auch dann eingehalten, wenn es sich lohnt, sie zu brechen?
- **F8** (critical, segment 56): “Die Blöcke wurden nicht nennenswert langsamer” describes the blocks themselves as not getting slower, rather than saying that the intervals between blocks did not meaningfully lengthen.  
  Proposed fix: Die Abstände zwischen den Blöcken wurden nicht nennenswert größer, und die aufgezeichneten Zeitangaben wurden kaum verschoben.
- **F9** (critical, segment 58): “ein einzelner Miner oder Pool allein manipuliert hat” preserves the single actor but not the qualification that the manipulation may have been isolated. The second sentence also leaves “ausschließen” implicit, obscuring the separate limitation about effects below the preset thresholds.  
  Proposed fix: <b>Was sie nicht zeigt:</b> Sie kann weder vereinzelte Manipulationen durch einen einzelnen Miner oder Pool noch Effekte unterhalb der vorab festgelegten Schwellen ausschließen.

## Could not verify

- Whether the German tooltip strings in segments 9–11 replace the English title attributes shown in segment 8 when the page is rendered.
