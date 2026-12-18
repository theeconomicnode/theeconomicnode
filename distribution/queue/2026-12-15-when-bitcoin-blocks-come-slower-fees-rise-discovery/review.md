# Outside review of 2026-12-15-when-bitcoin-blocks-come-slower-fees-rise-discovery

Outside AI review against the published source and the ten editorial rules; not peer review. gpt-6.2-sol, 2026-12-18, about $0.05.

No publication blocker. The figures and date range match the study, but the post should say what was compared and make clear that the result does not settle why fees were higher.

## Findings

- **F1** (major, rule 2, Bluesky, Nostr and X, part 1): “When bitcoin had 10% fewer blocks a day” gives the right measure but leaves the comparison unstated. The estimate compares one roughly two-week period with the next, not one day with the next, and allows for bitcoin price moves.  
  Fix: Add: “We compared each two-week period with the one before it, allowing for bitcoin price moves.”
- **F2** (major, rule 3, Bluesky, Nostr and X, part 2): “It can't rule out that mining pools sometimes leave block space unused on purpose” is supported, but it leaves the main limit implicit: the fee pattern itself does not tell us why fees were higher.  
  Fix: Before the existing caveat, add: “Ordinary competition fits the broad pattern, but our tests could not separate it from deliberate restriction.”
- **F3** (minor, rule 0, Bluesky, Nostr and X, between the evidence and caveat): The post goes from “how much the estimate depends on particular stretches of history” straight to the caveat without explaining why the comparison matters: fewer blocks mean less space arrives each day, even though each block can hold the same amount.  
  Fix: Add a short bridge before the caveat: “When fewer blocks arrive each day, there’s less room for transactions. The size limit of each block never changes.”
