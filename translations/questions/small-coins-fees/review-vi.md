# Translation review: /vi/questions/small-coins-fees/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `249a7e08a60f8ee88d6bf2a70724f58715aa4182c09676e7489e0e68b39b6209`; 11970 tokens in, 4726 out; about $0.04.

## Verdict

Only after the fixes below. The title and heading should ask what share of fees was allocated to the smallest bitcoin coins, not how much those coins contributed. The description needs its full English source before publication, and the cited study title must compare shares rather than fee amounts with coin values.

## Findings

- **F1** (major, segment 1): “Đóng góp bao nhiêu phí” can be read as asking how much the coins themselves paid. The English asks what share of all Bitcoin fees came from the smallest coins.  
  Proposed fix: Bao nhiêu phần trăm tổng phí giao dịch Bitcoin được phân bổ cho các coin bitcoin có giá trị thấp nhất?
- **F2** (critical, segment 2): In the standalone description, “khoảng 57% phí” leaves out what the percentage is a share of: all Bitcoin fees. “Tổng bitcoin” also leaves the comparison period implicit, whereas the English explicitly says “that year.”  
  Proposed fix: Năm 2025, các coin (những phần bitcoin riêng lẻ) có giá trị dưới 0,01 bitcoin được phân bổ khoảng 57% tổng phí giao dịch Bitcoin, dù chiếm chưa đến nửa phần trăm tổng lượng bitcoin trong năm đó.
- **F3** (critical, segment 2): “Điều đó cho thấy phí được gán ở đâu, không phải ai trả” supplies a full limitation where the available English stops at “That shows where”. The ending cannot be verified from the description as supplied.  
  Proposed fix: Restore the complete English sentence beginning “That shows where”, then translate it in full. Do not use the current Vietnamese ending as a substitute for the missing source.
- **F4** (major, segment 5): “Đóng góp bao nhiêu phí” can be read as asking how much the coins themselves paid, rather than what share of all Bitcoin fees was allocated to them.  
  Proposed fix: Bao nhiêu phần trăm tổng phí giao dịch Bitcoin được phân bổ cho các coin bitcoin có giá trị thấp nhất?
- **F5** (major, segment 6): At first use, “được chi tiêu” lacks the required gloss. In ordinary Vietnamese, it suggests spending on a purchase rather than moving bitcoin, which need not involve a payment.  
  Proposed fix: Coin là một phần bitcoin riêng lẻ đang chờ được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán cho ai).
- **F6** (major, segment 8): “Được chia cho các coin mà giao dịch của nó đã chi tiêu” obscures which transaction the fee belongs to and can sound like a distribution of fees to the coins. “Giá trị coin” can also be read as the currency’s price rather than the value of each separate coin used for the allocation.  
  Proposed fix: Mỗi khoản phí được phân bổ theo tỷ lệ giá trị của từng coin trong số các coin được chi tiêu trong giao dịch tương ứng.
- **F7** (major, segment 10): “Những người nắm giữ lớn” can describe the size or prominence of the holders rather than the amount of bitcoin they hold. “Tiền của ai đã trả” also makes the money the payer instead of asking whose funds were used.  
  Proposed fix: Các sàn giao dịch, dịch vụ thanh toán và những người nắm giữ nhiều bitcoin cũng chi tiêu các coin có giá trị dưới 0,01 bitcoin. Vì vậy, với bất kỳ khoản phí nào, nghiên cứu cũng không thể nói khoản phí đó được trả bằng tiền của ai.
- **F8** (major, segment 12): “Phí rơi vào đâu theo kích thước coin” suggests physical size or size in bytes, not value, and “những chủ sở hữu nhỏ” describes the owners rather than how much bitcoin they hold. “Cách đếm” also suggests counting items, obscuring the contrast between measuring fees when coins move and measuring the amount of bitcoin while coins remain unspent.  
  Proposed fix: Hãy hiểu kết quả này là cách phí được phân bổ theo giá trị coin, chứ không phải là kết luận rằng những người nắm giữ ít bitcoin trả nhiều phí hơn. Một phần chênh lệch có thể do cách tính: phí được tính khi coin được chi tiêu, còn lượng bitcoin được tính trong thời gian coin chưa được chi tiêu.
- **F9** (critical, segment 13): “Mang nhiều phí hơn hẳn giá trị của chúng” says the fees exceed the value of the coins themselves. The cited finding compares the coins’ share of total fees with their share of the total amount of bitcoin.  
  Proposed fix: [Trên mạng Bitcoin, tỷ trọng phí được phân bổ cho các coin bitcoin có giá trị nhỏ cao hơn nhiều so với tỷ trọng của các coin này trong tổng lượng bitcoin]

## Could not verify

- Segment 2: The source ends after “That shows where”, so the rest of the English description could not be checked.
- Segment 8: “Tested in advance” does not say what the testing preceded or whether the tests were performed beforehand or merely specified beforehand. The supplied text does not resolve that distinction.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation preserves the figures and qualifications, but the standalone description leaves “coin” unexplained, and the offer wording can mislead readers about who would do the analysis, what it promises, and what the link leads to.

- **F10** (major, segment 2): The standalone description uses “các coin dưới 0,01 bitcoin” without explaining that a coin is a separate piece of bitcoin. A reader who sees only the description could take “coin” to mean a currency or a whole bitcoin.  
  Proposed fix: Năm 2025, khoảng 57% tổng phí trên mạng Bitcoin được gán cho nhóm coin (những mẩu bitcoin riêng lẻ) có giá trị dưới 0,01 bitcoin, dù nhóm này chiếm chưa đến nửa phần trăm tổng lượng bitcoin trong năm đó.
- **F11** (major, segment 13): “Bạn có muốn kiểm tra” asks whether the reader wants to do the testing, whereas “Want this tested” asks whether they want it done. “Một cách cắt dữ liệu khác” is a literal rendering that obscures the option of testing a different selection of data.  
  Proposed fix: Bạn có muốn chúng tôi kiểm tra điều này cho một giai đoạn khác hoặc trên một phần dữ liệu được chọn theo cách khác không?
- **F12** (major, segment 14): “Các phân tích chỉ trả lời một câu hỏi” says each analysis answers one question. The English defines the scope—one question per analysis—without promising an answer.  
  Proposed fix: Chúng tôi thực hiện các phân tích trên chuỗi khối (blockchain) Bitcoin công khai, mỗi phân tích tập trung vào một câu hỏi. Phân tích tập trung gồm một câu hỏi và một phương pháp được nêu rõ, kèm một ghi chú phương pháp ngắn, dữ liệu và mã.
- **F13** (major, segment 15): “Xem các quy mô” does not tell Vietnamese readers what has different sizes. The link refers to the available scopes of commissioned analysis.  
  Proposed fix: <a href="/work-with-us/">Xem các lựa chọn về quy mô phân tích và các câu hỏi mẫu</a>
