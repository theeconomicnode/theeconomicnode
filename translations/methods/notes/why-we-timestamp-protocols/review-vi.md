# Translation review: /vi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3ed46616393a728ea961c940f8a18aa3799c130c86e1aa260870dbcf2f234588`; 16576 tokens in, 5799 out; about $0.09.

## Verdict

Only after the fixes below. The Vietnamese description can be read as saying the Bitcoin timestamps were made before the confirming runs, which obscures the exception disclosed in the note. The titles and the disclosure about the public protocol ledger also need clarification before publication.

## Findings

- **F1** (major, segment 1): In the standalone title, “cố định các kiểm định” sounds like keeping technical tests unchanged rather than deciding in advance how the results will be tested.  
  Proposed fix: Vì sao chúng tôi ấn định cách kiểm tra trước khi thấy kết quả?
- **F2** (critical, segment 2): Putting “trước lần chạy xác nhận” after “đóng dấu thời gian chúng trên Bitcoin” makes the deadline apply to the timestamp as well as to writing down the tests. That reading conflicts with the late timestamps disclosed in segment 39. Also, “kiểm định từng nghiên cứu” can mean testing each study rather than recording each study’s tests, and “lần chạy xác nhận” is unclear in a standalone description.  
  Proposed fix: Vì sao chúng tôi ghi lại cách kiểm tra của mỗi nghiên cứu trước khi thực hiện bước kiểm tra để xác nhận kết quả, vì sao chúng tôi đóng dấu thời gian cho bản ghi đó trên Bitcoin, việc đó chứng minh được gì và chúng tôi đã không đáp ứng yêu cầu ở những điểm nào.
- **F3** (major, segment 4): The repeated title uses “cố định các kiểm định,” which obscures that the note is about deciding how to test the results before seeing them.  
  Proposed fix: Vì sao chúng tôi ấn định cách kiểm tra trước khi thấy kết quả?
- **F4** (major, segment 22): The first use of the noun “hash” omits the glossary’s “mã băm” and does not explicitly connect the term to the digital fingerprint introduced in the heading.  
  Proposed fix: <b>Dấu vân tay.</b> Tệp giao thức được băm bằng SHA-256 để tạo ra một hash (mã băm). Chỉ thay đổi một ký tự cũng làm hash thay đổi hoàn toàn, và hash không tiết lộ gì về nội dung.
- **F5** (major, segment 32): “Chỉ công bố giao thức nào thành công” can suggest that the protocol itself ran successfully. The limitation is that someone could timestamp several protocols and disclose only the one that yielded the desired result.  
  Proposed fix: Ai đó có thể đóng dấu thời gian cho nhiều giao thức rồi chỉ công bố bản cho kết quả như mong muốn.
- **F6** (major, segment 39): In the translated study title, “Bitcoin được chi tiêu” can be read as bitcoin being used for purchases. This is the page’s first use of “chi tiêu” in the technical sense, and the required gloss is missing.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [So với trước đây, bitcoin được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) nhiều hơn hay ít hơn?]
- **F7** (major, segment 39): “Sổ cái giao thức công khai” drops “our.” In a passage that also discusses Bitcoin’s public record, this blurs the distinction between the project’s own public ledger and the Bitcoin record used for timestamping.  
  Proposed fix: Ngày 13 tháng 12, chúng tôi đã đưa mọi giao thức đã đóng băng vào sổ cái công khai mà chúng tôi dùng để ghi các giao thức, kèm các ngày thực tế của từng giao thức và thông tin cho biết dấu thời gian có trước hay sau lần chạy; không ngày nào bị thay đổi.
- **F8** (major, segment 60): The bracketed title repeats “cố định các kiểm định.” Use the corrected Vietnamese page title in the citation and leave the English title unchanged.  
  Proposed fix: Why do we fix our tests before we see the results? [Vì sao chúng tôi ấn định cách kiểm tra trước khi thấy kết quả?].

## Could not verify

- The two OpenTimestamps commands introduced in segment 26 were not supplied, so their text could not be checked.
- Segment 11 does not establish whether “output size” means the amount of bitcoin in an output or the output’s serialized size. The Vietnamese “độ lớn của đầu ra” leaves the same distinction open.

## Minimal-diff review, 2026-12-28

Segments [2, 19, 39, 42] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs to distinguish writing down the planned tests from running them and make clear that the shortcomings were the authors’ own. The update should identify whose public protocol ledger it was and, if this is the first use on the page, explain what “chi tiêu” means in the cited title.

- **F9** (major, segment 2): “ghi kiểm định mỗi nghiên cứu trước lần chạy xác nhận” does not clearly say that the authors write down which tests each study will use. “Lần chạy xác nhận” also reads as unexplained workflow jargon in a standalone description.  
  Proposed fix: Vì sao chúng tôi ghi rõ các kiểm định sẽ dùng trong mỗi nghiên cứu trước khi thực hiện lượt phân tích để xác nhận các quan sát ban đầu, và vì sao chúng tôi đóng dấu thời gian cho bản ghi đó trên Bitcoin
- **F10** (critical, segment 2): “điều đó chứng minh gì và thiếu sót ở đâu” can read as asking where timestamping falls short. The English says the authors themselves fell short.  
  Proposed fix: dấu thời gian đó chứng minh được gì và chúng tôi đã có những thiếu sót nào.
- **F11** (major, segment 39): “sổ cái giao thức công khai” omits “our.” The English distinguishes the authors’ own public record of protocols and dates from the timestamp evidence recorded on Bitcoin.  
  Proposed fix: vào sổ cái giao thức công khai của chúng tôi
- **F12** (major, segment 39): “Bitcoin được chi tiêu” can be read as spending on purchases. If this is the first use of “chi tiêu” on the page, it needs the glossary’s explanation that it means movement, not necessarily payment.  
  Proposed fix: If this is the first use, add after the bracketed title: (ở đây, “chi tiêu” nghĩa là bitcoin được di chuyển, không nhất thiết là được dùng để thanh toán)
