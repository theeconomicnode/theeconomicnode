# Translation review: /vi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d734878affeb95d1300ec43955598cdbf85d2129479fa9d38c118cab466ac76a`; 9377 tokens in, 2660 out; about $0.02.

## Verdict

Only after the fixes below. The title and description should state clearly that the authors timestamp the tests themselves, the verification instructions should specify the OpenTimestamps client, and the disclosure about selective publication should not add a formal pass condition.

## Findings

- **F1** (major, segment 1): “đóng dấu thời gian kiểm định” can be read as stamping the time of the test rather than timestamping the tests themselves. It also leaves out who does this.  
  Proposed fix: Vì sao chúng tôi đóng dấu thời gian cho các kiểm định trước khi xem kết quả
- **F2** (major, segment 2): “ghi lại kiểm định từng nghiên cứu” can be read as recording the testing of each study rather than writing down each study’s tests. “đóng dấu thời gian trên Bitcoin” then leaves unclear what is timestamped.  
  Proposed fix: Vì sao chúng tôi ghi lại các kiểm định của từng nghiên cứu trước lần chạy xác nhận và đóng dấu thời gian cho các kiểm định đó trên Bitcoin, việc đó chứng minh được gì và chúng tôi đã có những thiếu sót nào.
- **F3** (major, segment 24): “phần mềm OpenTimestamps” refers to OpenTimestamps software generally, rather than specifying the client used to run the two commands.  
  Proposed fix: Để kiểm tra một bằng chứng, cần chạy hai lệnh bằng phần mềm máy khách OpenTimestamps:
- **F4** (major, segment 30): “giao thức cho kết quả đạt tiêu chí kiểm định” narrows “the one that worked” to a protocol whose results formally met the test criteria. The English does not specify that condition.  
  Proposed fix: Ai đó có thể đóng dấu thời gian cho nhiều giao thức rồi chỉ công bố giao thức nào thành công.

## Could not verify

- The two OpenTimestamps command lines described in segments 24–25 were not included, so their preservation in the translation could not be checked.
