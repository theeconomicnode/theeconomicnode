# Translation review: /vi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0959ec4273bb8d5cfec85c80674f3a68bf97395f4dc5ce7393ee8a7030a3327b`; 9582 tokens in, 3846 out; about $0.03.

## Verdict

Only after the fixes below. The title and description need to identify what is timestamped, the verification instructions need to specify the client, and the disclosure about selective publication needs to retain the scope of the English.

## Findings

- **F1** (major, segment 1): “Đóng dấu thời gian kiểm định” can be read as timestamping the time when testing occurred, rather than timestamping the tests themselves. The title also drops “we.”  
  Proposed fix: Vì sao chúng tôi đóng dấu thời gian cho các kiểm định trước khi xem kết quả
- **F2** (major, segment 2): “Ghi lại kiểm định từng nghiên cứu” can mean recording the testing of each study rather than writing down each study’s tests. “Đóng dấu thời gian trên Bitcoin” then leaves it unclear what is timestamped, and “chúng tôi thiếu sót ở đâu” does not clearly refer to shortcomings that have already occurred.  
  Proposed fix: Vì sao chúng tôi ghi lại các kiểm định của từng nghiên cứu trước lần chạy xác nhận và đóng dấu thời gian cho các kiểm định đó trên Bitcoin, việc này chứng minh được gì và chúng tôi đã có những thiếu sót nào.
- **F3** (major, segment 24): “Phần mềm OpenTimestamps” does not specify that the two commands are run with the client, as distinct from the calendar-server software discussed above.  
  Proposed fix: Để kiểm tra một bằng chứng, cần chạy hai lệnh bằng trình khách OpenTimestamps:
- **F4** (critical, segment 30): “Chỉ công bố giao thức cho kết quả đạt tiêu chí kiểm định” adds a requirement that the result meet test criteria. “Release only the one that worked” describes the broader risk of publishing only the protocol that produced a desired result.  
  Proposed fix: Ai đó có thể đóng dấu thời gian cho nhiều giao thức rồi chỉ công bố giao thức cho ra kết quả mong muốn.

## Could not verify

- The two commands referred to in segments 24–25 were not supplied, so their presence and exact wording in the translation could not be checked.
