# Translation review: /hi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d8790bf00c7b2b20c4bddfc04795ac72fa956e5f391d8dfb761006018586a216`; 8697 tokens in, 3311 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi should distinguish outputs classified as near a round dollar amount from outputs with exactly round dollar amounts, and make clear that the protocol’s first-lead rule concerns rounding shares, not the dollar’s value.

## Findings

- **F1** (critical, segment 19): “डॉलर में गोल राशि वाले आउटपुट” reads as outputs with exactly round dollar amounts. The calculation starts from outputs near a round dollar amount and then adjusts their share for chance.  
  Proposed fix: डॉलर में किसी गोल राशि के करीब आने वाले आउटपुट की हिस्सेदारी में से संयोग का असर घटाया जाता है: शुद्ध हिस्सेदारी <code>(usd_near − usd_bg / 2) / n</code> है, क्योंकि कुछ राशियाँ संयोग से डॉलर में किसी गोल राशि के करीब आ जाती हैं।
- **F2** (critical, segment 22): “डॉलर में गोल राशि वाले आउटपुट की हिस्सेदारी” makes the 3.9% finding sound like a share of outputs with exactly round dollar amounts, rather than a chance-adjusted share based on the study’s rounding classification.  
  Proposed fix: Replace “डॉलर में गोल राशि वाले आउटपुट की हिस्सेदारी संयोग का असर घटाने पर 3.9% थी” with “डॉलर में गोल माने गए आउटपुट की शुद्ध हिस्सेदारी (संयोग का असर घटाने पर) 3.9% थी”.
- **F3** (major, segment 36): “जिसमें डॉलर आगे निकलता है” leaves the comparison unclear in Hindi and can be read as a claim about the dollar’s value. In context, the rule identifies the first year when the dollar-rounding share exceeds the sats-rounding share.  
  Proposed fix: अध्ययन के अपने निर्णय-नियम, जैसे उस पहले वर्ष की पहचान करने का नियम जिसमें डॉलर में गोल माने गए आउटपुट की हिस्सेदारी sats में गोल माने गए आउटपुट की हिस्सेदारी से अधिक होती है, उसके प्रोटोकॉल में हैं।

## Could not verify

- The exact sats threshold used in the first-lead rule is not specified in the supplied segments.
