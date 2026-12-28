# Translation review: /ko/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `246e45e14b8708d91f20c186f669bef69ec2e7ab26406fd2e8e438b86f8b8519`; 8047 tokens in, 1995 out; about $0.02.

## Verdict

Yes. The Korean translation is faithful enough to publish as a labelled translation. No critical or major discrepancies were found in the supplied segments.

## Findings

None.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not included in the supplied material, so their preservation could not be checked.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 12, 19, 24, 38, 39, 42, 45, 51, 52, 55, 60] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to make the title clear to general readers and preserve what the timestamp evidence shows, how readers can check it, and what was published alongside the first study.

- **F1** (major, segment 1): In the standalone title, “검정을 미리 고정” uses unexplained statistical jargon where “fix our tests” means deciding in advance what to test and how.  
  Proposed fix: 우리는 왜 결과를 보기 전에 무엇을 어떻게 검증할지 정해 둘까요?
- **F2** (major, segment 4): The repeated opening question, “검정을 미리 고정하는 이유,” has the same unexplained jargon as the title. Use the same plain wording in both places.  
  Proposed fix: 우리는 왜 결과를 보기 전에 무엇을 어떻게 검증할지 정해 둘까요?
- **F3** (critical, segment 5): “그 증명” can point back to “규칙을 바꾸지 않았음,” making the public record sound like direct proof that the rules did not change. “A proof of it” refers to the written plan.  
  Proposed fix: 먼저 계획을 적어 두고 그 계획에 대한 증명을 비트코인의 공개 기록에 저장합니다.
- **F4** (major, segment 6): “어느 쪽도 통제하지 않는 사람” can mean a person who controls neither side. The analogy requires the reverse: neither side controls the person stamping the date.  
  Proposed fix: 어느 쪽의 통제도 받지 않는 사람이 날짜 도장을 찍어 주는
- **F5** (major, segment 38): “비트코인으로 확인할 수 있습니다” says readers can check using Bitcoin but does not say what to check against. The English says readers can verify the published materials against Bitcoin’s record.  
  Proposed fix: 누구나 이 자료를 비트코인의 공개 기록과 대조해 확인할 수 있습니다.
- **F6** (major, segment 39): Without the required first-use gloss, “지출될까” in the cited title can be read as spending on purchases. Here “spent” means moved, not necessarily paid to anyone.  
  Proposed fix: If this is the first use on the page, add after the sentence citing the study: “제목에서 ‘지출’은 비트코인이 옮겨졌다는 뜻이며, 반드시 지불이 이루어졌다는 뜻은 아닙니다.”
- **F7** (major, segment 45): “계획과 그 계획이 언제 존재했는지에 대한 증명을 함께 발표한 첫 번째 연구” can mean that the plan and proof were published together, without saying that the study itself was published alongside them.  
  Proposed fix: 이 연구는 계획과 그 계획이 언제 존재했는지에 대한 증명과 함께 발표된 첫 번째 연구입니다.
- **F8** (major, segment 60): The bracketed Korean self-citation repeats “검정을 미리 고정” and would no longer match the page title once segment 1 is corrected.  
  Proposed fix: [우리는 왜 결과를 보기 전에 무엇을 어떻게 검증할지 정해 둘까요?]
