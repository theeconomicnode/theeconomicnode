# Translation review: /vi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9a827f22e9e153571ca03d740404017914bed0371bf0fcad10311cd06e83f7f4`; 9374 tokens in, 3302 out; about $0.03.

## Verdict

Only after the fixes below. The title and description need to distinguish when the tests were written down, when they were timestamped, and when the results were examined.

## Findings

- **F1** (major, segment 1): “Trước kết quả” drops “looking at.” It can be read as saying the timestamp predates the results themselves, rather than the authors’ examination of them.  
  Proposed fix: Vì sao chúng tôi đóng dấu thời gian cho các kiểm định trước khi xem kết quả
- **F2** (critical, segment 2): Placing “trước lần chạy xác nhận” after “đóng dấu thời gian chúng trên Bitcoin” makes it sound as though the Bitcoin timestamp is always made before the run. The English attaches that timing to writing down the tests; segment 37 discloses that some timestamps were made after the run.  
  Proposed fix: Vì sao chúng tôi ghi lại các kiểm định của mỗi nghiên cứu trước lần chạy xác nhận và đóng dấu thời gian cho các kiểm định đó trên Bitcoin, việc đó chứng minh được gì, và chúng tôi đã có những thiếu sót nào.

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not included, so their preservation could not be checked.
