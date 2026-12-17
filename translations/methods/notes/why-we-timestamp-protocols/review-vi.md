# Translation review: /vi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9d63d27d481dc4402cf62262d16bb55c56511fe23bd820febb02b6daf4952ead`; 9583 tokens in, 4702 out; about $0.03.

## Verdict

Only after the fixes below. The title and description should identify what the researchers timestamp, the limitations section should preserve the distinction between fixing a document version and verifying conduct, and the reference should give an unambiguous publication period.

## Findings

- **F1** (major, segment 1): “Vì sao đóng dấu thời gian kiểm định” drops “we” and “our” and can be read as referring to the time of testing rather than to the tests as the objects being timestamped.  
  Proposed fix: Vì sao chúng tôi đóng dấu thời gian cho các kiểm định trước khi xem kết quả
- **F2** (major, segment 2): “đóng dấu thời gian trên Bitcoin” leaves implicit that the tests are what get timestamped. “ta thiếu sót ở đâu” shifts from the authors’ own past shortcomings to an ambiguous or inclusive “we.”  
  Proposed fix: Vì sao chúng tôi ghi lại các kiểm định của từng nghiên cứu trước lần chạy xác nhận và đóng dấu thời gian cho các kiểm định đó trên Bitcoin, việc đó chứng minh được gì và chúng tôi đã có những thiếu sót nào.
- **F3** (major, segment 29): “xác nhận phiên bản tài liệu đã tồn tại” describes confirming existence but loses the point of “fixes the document”: the timestamp pins down a specific version of the document, not what the researchers did.  
  Proposed fix: Dấu thời gian cố định phiên bản của tài liệu, chứ không xác nhận chúng tôi đã làm gì.
- **F4** (major, segment 30): “giao thức cho kết quả mong muốn” introduces a desired outcome. “The one that worked” refers to the protocol that produced a result meeting its test criteria, without saying what result anyone wanted.  
  Proposed fix: Ai đó có thể đóng dấu thời gian cho nhiều giao thức và chỉ công bố giao thức cho kết quả đạt tiêu chí kiểm định.
- **F5** (major, segment 41): “tháng Giêng–tháng 2 năm 2000” can be read as starting in the first lunar month. The English gives the bulletin’s Gregorian January–February issue period.  
  Proposed fix: tháng 1–tháng 2 năm 2000

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not included in the supplied segments.
