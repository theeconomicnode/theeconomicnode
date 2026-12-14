# Translation review: /ja/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `020b719bfc098261bc0d9a21adb431a5fc2c154a31da12edb6b6a19479f45e90`; 6610 tokens in, 2759 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to make clear that a linked image shows the version currently published and that roundness in bitcoin units is a measurement, not evidence of how prices were set.

## Findings

- **F1** (major, segment 30): 「私たちが公開したとおりに表示されます」 can be read as saying that the image stays as it was when first published. The English contrasts a live image served by the site with a downloaded or versioned copy that cannot change.  
  Proposed fix: URL でリンクした画像は私たちのサイトから配信されるため、その時点で公開している版が表示されます。
- **F2** (critical, segment 32): 「ビットコイン建てで切りのよい金額」 can imply that the amounts were actually denominated in bitcoin. “Bitcoin-round amounts” classifies amounts by whether they are round when expressed in bitcoin units; it does not establish how prices were set.  
  Proposed fix: 「ビットコイン建てで切りのよい金額」を「ビットコイン単位で表すと切りのよい金額」に置き換えてください。

## Could not verify

- Segment 32 does not specify whether “falling” refers to the count or the share of outputs with bitcoin-round amounts. The chart was not supplied.
