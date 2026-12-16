# Translation review: /zh/research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `4bcc33f543e262b45a0277348db6e3da3d247c453a7312128a701416bf73b87d`; 3960 tokens in, 2435 out; about $0.02.

## Verdict

Only after the fix below. The translation needs to make clear that a Bitcoin timestamp qualifies as evidence only if it was made before the run.

## Findings

- **F1** (critical, segment 18): In “若有，则为运行前在比特币上加盖的时间戳”, “若有” does not clearly say what must exist. The English specifies that a Bitcoin timestamp made before the run is used if available; a timestamp made after the run does not replace the internal record.  
  Proposed fix: 若有在运行前通过比特币加盖的时间戳，则以该时间戳为证；否则以我们的内部记录为证。研究会说明采用的是哪一种证据。

## Could not verify

Nothing listed.
