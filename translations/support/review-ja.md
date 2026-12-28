# Translation review: /ja/support/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `096629e7aae0ccbe4cf633c6fc7f0e39883496457739e710ce995ec358a84d6b`; 12637 tokens in, 1781 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows what contributions support, adds a fixed-amount condition to monthly giving, and leaves the on-chain payment option unexplained.

## Findings

- **F1** (major, segment 4): 「研究の公開を支える」 says contributions support making the research public. The English says they support the publication itself, not just the release of its research.  
  Proposed fix: ご支援はこの媒体を支えるものであり、ここで公表する研究の知見に影響することはありません。
- **F2** (major, segment 6): 「定額」 adds a fixed-amount condition. The English specifies that contributions recur monthly, not that the amount is fixed.  
  Proposed fix: 毎月継続して支援するか、1回だけ支払うかをお選びください。
- **F3** (major, segment 12): 「オンチェーン」 is left unexplained at first use. A reader unfamiliar with Bitcoin cannot tell what distinguishes this option from Lightning.  
  Proposed fix: ビットコイン <span>— オンチェーン（ブロックチェーンに直接記録される送金）</span>

## Could not verify

- Whether the Lightning gloss in segment 2 is visible on the page or appears only in metadata. If it is metadata-only, the first visible use in segment 16 also needs a gloss.

## Minimal-diff review, 2026-12-28

Segments [6] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 6 is faithful enough to publish as a labelled translation.

None.
