# Held clips: what failed editorial review, and why

Founder rule, December 12, 2026: clips that fail editorial review are kept, not deleted, so there is a record of what
failed and why. Nothing here is ever sent: the publisher reads only `distribution/queue/`, and each post file is renamed
`post.toml.held` so no tool picks it up. Each folder keeps the clip, its post file and the outside review that held it.

| Clip | Held | Why | Replaced by |
|---|---|---|---|
| `2026-12-10-does-anyone-price-in-bitcoin-video` (captioned video, Bluesky/X/YouTube) | Dec 10, 2026 (PR 65) | Critical scope findings: the trend caption, the study's plain-language finding sentence ("When people send small amounts of bitcoin, the amounts are now more often round in dollars ..."), read alone as a claim about what people send; it dropped the population (outputs under $100 in simple transactions), the chance correction and the two sat thresholds. | Remake, Dec 12, 2026: the short answer (scope, net of chance, both thresholds) over the size chart, then the long-run fading and "how amounts are written, not what anything is priced in" over the trend chart. |
| `2026-12-10-does-anyone-price-in-bitcoin-short-finding` (YouTube Short) | Dec 10, 2026 (PR 65) | Same finding sentence as the "Short answer", plus "Result: Confirmed" under the title "Does anyone price in bitcoin?", which could read as answering the pricing question. | Remake: the reader's question, the scoped short answer, the fading, and the not-a-price qualification. |
| `2026-12-10-does-anyone-price-in-bitcoin-short-limits` (YouTube Short) | Dec 10, 2026 (PR 65) | "At 1,000 sats, bitcoin rounding still leads; the dollar lead holds only at 10,000 sats" read as a general result, without its population or the chance correction. | Remake: limitation sentences from the page that stay accurate heard alone (pricing, change outputs, the fixed sat step, Lightning, small on-chain outputs only). |
