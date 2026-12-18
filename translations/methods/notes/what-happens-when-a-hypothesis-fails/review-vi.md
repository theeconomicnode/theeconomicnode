# Translation review: /vi/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a78c184f0cb427b623dcd2acf692270fa660fda95dbb9910b9cae7bc4d5c9808`; 8140 tokens in, 7602 out; about $0.05.

## Verdict

Only after the fixes below. The translation drops part of the description, blurs the distinction between a prediction failing a test and being shown false, and does not clearly state how the two rounding comparisons are made.

## Findings

- **F1** (major, segment 2): “Cách chúng tôi xử lý” omits that the description concerns how the project's Bitcoin studies handle these predictions.  
  Proposed fix: Cách các nghiên cứu về Bitcoin của chúng tôi xử lý những dự đoán không đứng vững hoặc chỉ đứng vững trong phạm vi hẹp hơn:
- **F2** (major, segment 2): The sentence ends at “kết luận hẹp hơn,” omitting “and why they matter.” The same clause omits the fixed label “kết quả rỗng (null)” and renders narrower claims as conclusions.  
  Proposed fix: công bố các kết quả rỗng (null) và các nhận định có phạm vi hẹp hơn, cũng như lý do chúng quan trọng.
- **F3** (critical, segment 5): “Không tồn tại” can assert that the patterns do not exist at all. The English says they are not there in the Bitcoin data, or are not there in the expected form.  
  Proposed fix: Nhiều mẫu hình mà chúng tôi kỳ vọng tìm thấy không xuất hiện trong dữ liệu Bitcoin, hoặc không xuất hiện dưới dạng chúng tôi kỳ vọng.
- **F4** (critical, segment 5): “Một dự đoán sai” presents a prediction that fails a test as false. The English makes the more general point that a failed prediction can be informative.  
  Proposed fix: một dự đoán không đứng vững qua kiểm định cho biết điều mà một dự đoán được xác nhận không thể cho biết.
- **F5** (major, segment 16): “Big bitcoin coins move faster, but the gap has narrowed” is a cited title from the project's own site and lacks the required Vietnamese translation in square brackets.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [Các coin bitcoin có lượng BTC lớn luân chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp]
- **F6** (major, segment 17): In “không được ủng hộ, theo chiều ngược lại,” the direction is attached to the lack of support. It is the observed results that went in the direction opposite to the predictions.  
  Proposed fix: Cả hai giả thuyết đều được báo cáo là không được ủng hộ: kết quả đi theo chiều ngược với dự đoán.
- **F7** (major, segment 20): “Does anyone price in bitcoin?” is a cited title from the project's own site and lacks the required Vietnamese translation in square brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Có ai đặt giá bằng bitcoin không?]
- **F8** (critical, segment 20): “Xét theo các bội số” can read as restricting the comparison to outputs with those amounts, rather than using the multiples to define which amounts count as round in bitcoin. “Bitcoin vẫn dẫn đầu” then leaves unclear what is more common. “Các khoản nhỏ” and “output nhỏ” also omit the fixed terms for amount and transaction output.  
  Proposed fix: đặt câu hỏi liệu hiện nay, trong các số tiền nhỏ trên chuỗi, số tròn theo đô la có phổ biến hơn số tròn theo bitcoin hay không. Câu trả lời phụ thuộc vào cách định nghĩa “số tròn theo bitcoin”. Khi lấy các bội số chính xác của 10.000 sats làm tiêu chí xác định số tròn theo bitcoin, số tiền tròn theo đô la phổ biến hơn trong các đầu ra (output) có số tiền nhỏ vào năm 2025. Khi dùng các bội số của 1.000 sats, tức một thước đo độ tròn theo bitcoin có bước nhỏ hơn, số tiền tròn theo bitcoin vẫn phổ biến hơn.
- **F9** (major, segment 21): “Chỉ đưa ra phép so sánh thứ nhất làm tiêu đề” says the comparison itself could have been used as the headline. The English says the study could have foregrounded that comparison alone, which would have made for a cleaner headline.  
  Proposed fix: Nghiên cứu đã có thể chỉ nêu bật phép so sánh thứ nhất ngay từ đầu; cách đó cho tiêu đề gọn hơn.
- **F10** (major, segment 21): “Điều kiện đi kèm” suggests a separate condition rather than a qualification that limits the claim's scope. “Thước đo bitcoin mịn hơn” does not clearly convey the smaller rounding increment, and “kết luận” replaces the claim being made.  
  Proposed fix: Thay vào đó, loại kết quả của nghiên cứu là “đã xác nhận, hẹp hơn”, và câu duy nhất nêu phát hiện cũng nói rõ giới hạn này: “Theo một thước đo độ tròn theo bitcoin có bước nhỏ hơn, số tiền tròn theo bitcoin vẫn phổ biến hơn.” Bằng chứng ủng hộ nhận định có phạm vi hẹp hơn, nên chúng tôi công bố nhận định đó.
- **F11** (major, segment 24): “Tập lệnh phân tích” translates “script,” which the fixed glossary requires to remain unchanged.  
  Proposed fix: script phân tích
- **F12** (major, segment 25): “Không đi tìm ... cho đến khi có một phép kiểm định đạt” can mean that the search is deferred until a test passes. The rule forbids searching through alternative data slices to obtain a passing result.  
  Proposed fix: Sau khi một phép kiểm định không đạt, chúng tôi không thử hết năm, kích cỡ hay tập con này đến năm, kích cỡ hay tập con khác chỉ để tìm một trường hợp đạt tiêu chí.
- **F13** (major, segment 26): “Gọi một phép kiểm định yếu là kết quả rỗng” conflates the test with its result and omits “(null)” from the fixed result label.  
  Proposed fix: <b>Gọi kết quả của một phép kiểm định yếu là kết quả rỗng (null).</b>
- **F14** (major, segment 28): “Một phát hiện chỉ là lần thử duy nhất được trình bày” equates the finding with the attempt. The English contrasts a finding that survived multiple attempts with one for which readers are shown only one attempt.  
  Proposed fix: Người đọc không thể phân biệt một phát hiện đã đứng vững qua nhiều lần thử với một phát hiện mà họ chỉ được xem một lần thử.
- **F15** (major, segment 28): “Các dự đoán mà chúng đã kiểm định” makes the results the things that tested the predictions. The disclosure is about publishing the predictions that were tested alongside the resulting findings.  
  Proposed fix: Công bố các kết quả không đạt và các kết quả có phạm vi hẹp hơn, cùng những dự đoán tương ứng đã được kiểm định,
- **F16** (critical, segment 29): “Một giả thuyết sai” asserts that the hypothesis is false, whereas the general point concerns a hypothesis that fails a test. The next sentence separately says that the specific opening prediction was wrong.  
  Proposed fix: Một giả thuyết không đứng vững qua kiểm định không có nghĩa là cả nghiên cứu thất bại.
- **F17** (critical, segment 31): “Một giả thuyết sai” narrows the scope of the note to hypotheses known to be false. The English covers reporting hypotheses that fail within a study.  
  Proposed fix: Ghi chú này mô tả cách chúng tôi báo cáo trong nghiên cứu về những giả thuyết không đứng vững qua kiểm định.
- **F18** (major, segment 44): The recommended citation omits the required Vietnamese title in square brackets and leaves the publication type “Methods note” untranslated.  
  Proposed fix: The Economic Node (2026). What we do when a prediction turns out wrong [Chúng tôi làm gì khi một dự đoán hóa ra sai]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/what-happens-when-a-hypothesis-fails/

## Could not verify

Nothing listed.
