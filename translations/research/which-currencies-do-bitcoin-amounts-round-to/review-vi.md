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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 7, 8, 12, 15, 16, 24, 25, 27, 33, 39, 53, 66, 114, 310, 311, 312, 315, 334, 339, 368] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The Vietnamese needs to distinguish the number of round amounts from the excess above the comparison level, and the results from the exchange rates used to calculate them.

- **F8** (major, segment 2): The standalone description says “dồn vào mốc đô la tròn nhiều hơn hẳn euro, yên, bảng Anh hay nhân dân tệ,” comparing round dollar figures with currencies rather than with round figures in those currencies.  
  Proposed fix: Từ năm 2020 đến tháng 11 năm 2026, các khoản Bitcoin dưới 10.000 đô la tập trung ở các mốc đô la tròn nhiều hơn hẳn so với các mốc tròn theo euro, yên, bảng Anh hay nhân dân tệ. Không rõ ai chọn.
- **F9** (major, segment 6): “Cộng lại, những mốc tròn…” reads as if the round figures are being added together. The English is about a pattern that could emerge when millions of amounts are considered together.  
  Proposed fix: Khi xét chung hàng triệu khoản như vậy, các mốc tròn theo một loại tiền tệ, như 50 đô la hay 100 euro, có thể khiến các khoản tập trung ở đúng những mốc đó.
- **F10** (major, segment 6): “Nó thuộc loại tiền tệ nào” asks which currency the recorded amount belongs to. The question is which currency may have been used to set that Bitcoin amount.  
  Proposed fix: Chỉ nhìn một khoản riêng lẻ thì không thể biết khoản đó được ấn định theo đồng tiền nào.
- **F11** (major, segment 6): “Đếm những chỗ dồn lại” reads as counting the locations of the clusters, not counting the amounts that cluster at round figures.  
  Proposed fix: Nhưng bản ghi là công khai, nên ai cũng có thể đếm xem có bao nhiêu khoản tập trung ở các mốc tròn.
- **F12** (critical, segment 7): “Có khoảng 2,7 số nằm đúng ở mốc đô la tròn …, nhiều hơn mức suy ra” can make 2.7 sound like the total number of matches per 100. It is the number above the level inferred from nearby amounts.  
  Proposed fix: Chúng tôi thấy đô la nổi bật rõ rệt: cứ 100 khoản dưới 10.000 đô la, số khoản khớp mốc đô la tròn, như 50 đô la, cao hơn khoảng 2,7 khoản so với mức suy ra từ số khoản ở các giá trị ngay trên và ngay dưới mốc đó.
- **F13** (major, segment 7): “Đơn vị mà một số số tiền có thể đã được đặt ra” does not clearly say that the unit may have been used to set the amounts; “đặt ra” can instead suggest that the amounts were proposed.  
  Proposed fix: Đây là manh mối về đơn vị tiền tệ có thể đã được dùng để ấn định một số khoản, chứ không cho biết ai dùng Bitcoin hay họ sống ở đâu.
- **F14** (major, segment 12): “Rơi vào các mốc đô la tròn nhiều hơn các giá trị ngay lân cận” leaves the comparison between occurrences and numerical values, rather than between how often amounts matched the round figures and how often they matched nearby values.  
  Proposed fix: <b>Từ năm 2020 đến tháng 11 năm 2026, các khoản Bitcoin dưới 10.000 đô la khớp với các mốc đô la tròn thường xuyên hơn so với các giá trị ngay lân cận; mức vượt tương ứng ở các mốc tròn theo euro, yên, bảng Anh và nhân dân tệ thấp hơn nhiều.</b>
- **F15** (critical, segment 16): “Phần dồn vào … lớn gấp khoảng 13 lần” can be read as a ratio of all amounts at round dollar and euro figures. The ratio is between the excesses over the levels inferred from nearby values.  
  Proposed fix: Trong các khoản Bitcoin dưới 10.000 đô la từ năm 2023 đến tháng 11 năm 2026, mức vượt so với số khoản dự kiến từ các giá trị lân cận ở các mốc đô la tròn lớn gấp khoảng 13 lần mức vượt tương ứng ở các mốc euro tròn.
- **F16** (major, segment 24): “Nó đếm số tiền” can mean tallying how much money there is. The limitation is that the analysis counts individual amounts, not people.  
  Proposed fix: Nghiên cứu đếm số khoản, chứ không đếm số người, nên không cho biết đa số mọi người có dùng đô la hay không.
- **F17** (critical, segment 39): “Có khoảng 2,6 số nằm ở mốc đô la tròn nhiều hơn mức ngẫu nhiên” can make 2.6 sound like the total number at round dollar figures per 100, rather than the number above what chance would give.  
  Proposed fix: Cứ 100 khoản dưới 10.000 đô la, số khoản khớp mốc đô la tròn cao hơn khoảng 2,6 khoản so với mức dự kiến nếu chỉ do ngẫu nhiên.
- **F18** (critical, segment 39): “Mức 0,19 của euro … vượt cả 16 tỷ giá” compares the measured excess directly with exchange rates. It exceeded the results obtained using those rates.  
  Proposed fix: Mức 0,19 của euro tuy nhỏ nhưng cao hơn tất cả các kết quả tính theo 16 tỷ giá mà chúng tôi giả lập để kiểm tra. Mức 0,15 của nhân dân tệ thì không: 3 trong 16 tỷ giá giả lập tương ứng cho kết quả bằng hoặc cao hơn.
- **F19** (major, segment 53): “Các số tiền Bitcoin tròn” reads as amounts that are round in Bitcoin units. The comparison here concerns Bitcoin amounts that match round figures in the national currencies being examined.  
  Proposed fix: Khối lượng giao dịch (lượng một loại tiền được mua và bán) và các khoản Bitcoin có giá trị tròn khi quy đổi sang đồng tiền đang xét là hai thứ khác nhau, nên đây là thông tin nền, không phải một phép kiểm tra.
- **F20** (critical, segment 66): “Các số tiền đô la tròn dôi ra” makes the 97% sound like a share of excess dollar-denominated money. It is a share of the excess count of Bitcoin amounts matching round dollar figures. The 0.04 likewise refers to a share of the count within its size range.  
  Proposed fix: <b>Cách đọc:</b> mức vượt cao nhất ở nhóm dưới 3.000 đô la và gần bằng không ở nhóm từ 30.000 đô la trở lên. Trong số các khoản Bitcoin khớp mốc đô la tròn vượt mức dự kiến, 97% là các khoản dưới 3.000 đô la. Mức 0,04 ở nhóm từ 30.000 đô la trở lên là tỷ lệ tính trên số khoản trong nhóm đó, không phải số đếm các khoản lớn khớp mốc tròn.
- **F21** (major, segment 310): In the standalone chart title, “các số tiền tròn theo đô la … xuất hiện trong Bitcoin” sounds as though dollar amounts appear inside Bitcoin. The chart counts Bitcoin amounts that match round dollar figures.  
  Proposed fix: Năm nào số khoản Bitcoin khớp mốc đô la tròn, như 50 đô la, cũng cao hơn dự kiến
- **F22** (critical, segment 334): “Cao hơn cả 16 tỷ giá,” “không vượt được các tỷ giá,” and “thấp hơn các tỷ giá” compare the measured excesses with the exchange rates themselves, not with the results obtained using them.  
  Proposed fix: Để kiểm tra, mỗi đồng tiền được thử lại với 16 tỷ giá giả lập. Mức vượt của euro, 0,19 khoản trên mỗi 100 khoản, cao hơn kết quả thu được với từng tỷ giá trong số 16 tỷ giá giả lập của euro. Kết quả của nhân dân tệ và yên không vượt được toàn bộ các kết quả giả lập tương ứng, còn kết quả của bảng Anh thấp hơn các kết quả giả lập tương ứng.
- **F23** (critical, segment 339): “Cao hơn cả 16 tỷ giá,” “không vượt được các tỷ giá,” and “thấp hơn các tỷ giá” compare the measured excesses with the exchange rates themselves, not with the results obtained using them.  
  Proposed fix: Để kiểm tra, mỗi đồng tiền được thử lại với 16 tỷ giá giả lập. Mức vượt của euro, 0,19 khoản trên mỗi 100 khoản, cao hơn kết quả thu được với từng tỷ giá trong số 16 tỷ giá giả lập của euro. Kết quả của nhân dân tệ và yên không vượt được toàn bộ các kết quả giả lập tương ứng, còn kết quả của bảng Anh thấp hơn các kết quả giả lập tương ứng.
- **F24** (major, segment 368): “Những đơn vị quốc gia” can mean national organizations or administrative units. Here “national units” means national currencies that may have been used to set the amounts.  
  Proposed fix: Bản ghi công khai của Bitcoin cho phép chúng tôi tìm manh mối về những đồng tiền quốc gia có thể đã được dùng để ấn định một số khoản, mà không cần biết danh tính của ai.

## Minimal-diff review, 2026-12-29

Segments [103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 103 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2027-01-01

Segments [107, 380, 381] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Vietnamese title in segment 107 omits the study period, and segments 380–381 can be read as referring to software testing rather than the first run of the study’s check.

- **F25** (critical, segment 107): The bracketed Vietnamese title starts with “Các coin bitcoin lớn” and omits “In 2014–25.” The dates remain visible in the English link text, but the Vietnamese title does not state the period the finding covers.  
  Proposed fix: Replace only the bracketed title with “[Trong giai đoạn 2014–25, các coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp]”.
- **F26** (major, segment 380): “Lượt chạy kiểm thử đầu tiên” reads like a software test run. The label compares the timestamp with when the study’s check was first run.  
  Proposed fix: Dấu thời gian so với thời điểm chạy phép kiểm tra lần đầu
- **F27** (major, segment 381): “Trước lượt chạy kiểm thử đầu tiên” can imply that the timestamp predates software testing rather than the first run of the study’s check.  
  Proposed fix: Trước khi chạy phép kiểm tra lần đầu
