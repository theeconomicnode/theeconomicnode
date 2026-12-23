# Translation review: /vi/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `eb40b1f4c8c70a38bb1a0bd446b8d36e2ca6309edfb6d47940dae1ad5e107b1a`; 16580 tokens in, 5961 out; about $0.09.

Segments reviewed this round: [2, 23, 106, 118, 120, 145, 164, 167, 184, 296, 297, 303, 312, 315, 344, 403] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Vietnamese needs to distinguish the excess count from the total count, preserve the scope of the spending definition, and clarify several references that affect how readers interpret the findings.

## Findings

- **F1** (major, segment 2): In the standalone description, “mẫu hình chủ yếu nằm ở đô la Mỹ” does not clearly say that the pattern concerns whether Bitcoin amounts were round when expressed in US dollars.  
  Proposed fix: Trong khoảng một tỷ giao dịch Bitcoin từ năm 2020 đến năm 2026, dấu hiệu về các số tiền có giá trị tròn chủ yếu xuất hiện khi quy đổi sang đô la Mỹ; không phát hiện mẫu hình tương tự khi quy đổi sang yên, bảng Anh hay nhân dân tệ.
- **F2** (critical, segment 23): “Các khoản tròn theo đô la chiếm phần lớn phần chênh lệch” makes the full count of dollar-round amounts sound like the numerator. The English says that the dollar excess above the expected count made up most of the combined excess.  
  Proposed fix: Đây là một manh mối: từ năm 2020 đến tháng 11 năm 2026, phần vượt mức kỳ vọng về số khoản tròn theo đô la chiếm phần lớn tổng phần vượt mức kỳ vọng khi xét cả đô la, euro, yên, bảng Anh và nhân dân tệ.
- **F3** (critical, segment 106): “Di chuyển sang địa chỉ khác” adds a different-address requirement to the definition of spending. The English does not exclude a spend that sends bitcoin back to the same address.  
  Proposed fix: được chi tiêu (được di chuyển trên chuỗi, không nhất thiết là thanh toán cho ai)
- **F4** (major, segment 106): “Trong giai đoạn nêu trong tiêu đề” makes Vietnamese readers recover the study period from the English link text instead of giving the period in the translated title.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn, nhưng gần đây mức chênh lệch nhỏ hơn]
- **F5** (major, segment 120): “Giá đóng cửa USD” can be read as the closing price of the US dollar rather than Bitcoin’s closing price in USD. “Tỷ giá có trước đó” also leaves unspecified that the rate carried forward was the most recent one.  
  Proposed fix: Quy đổi theo giá đóng cửa hằng ngày của bitcoin tính bằng USD (<a href="https://bitview.space">Bitview</a>) và <a href="https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html">tỷ giá tham chiếu của ECB</a> (dùng tỷ giá gần nhất có trước đó cho các ngày cuối tuần và ngày lễ).
- **F6** (major, segment 303): “Theo số lượng trong 20 số tiền bitcoin phổ biến … rơi vào các số tiền đô la tròn” obscures what the daily score counts: how many of the 20 selected Bitcoin amounts were round in dollars at that day’s close.  
  Proposed fix: Chúng tôi chấm điểm từng ngày bằng cách đếm xem có bao nhiêu trong số 20 số tiền thường gặp tính bằng bitcoin (như 0,01 hoặc 0,05 BTC) có giá trị tròn khi quy đổi sang đô la theo giá đóng cửa của ngày đó (quy tắc và danh sách ngày nằm trong tài liệu).
- **F7** (critical, segment 344): “Khả năng các kết quả ấy xuất hiện do ngẫu nhiên” points back to the results produced by the invented rates, making the limitation sound like a statement about the probability of those particular results. The English says the dots are not a calibrated benchmark for chance.  
  Proposed fix: <b>Cách đọc:</b> tỷ giá giả lập biến động giống hệt tỷ giá thật, nhưng các mốc tròn theo tỷ giá giả lập không mang ý nghĩa gì. Vì vậy, các chấm cho thấy kết quả thu được khi dùng những tỷ giá đó, chứ không phải một mốc đã được hiệu chuẩn để đánh giá kết quả do ngẫu nhiên.

## Could not verify

- Whether glossary terms are glossed at their first occurrence on the full page, because only follow-up segments were supplied.
- Whether “Cách đọc”, “không phát hiện” and “Cận trên cao hơn ngưỡng sàn” match the labels displayed in the referenced table.
