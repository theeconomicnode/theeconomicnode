# Translation review: /vi/questions/six-confirmations/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `063abb1f2f8a93780fb7e70f9ea8831deee475428bce6436d22dc2e9b9d00514`; 11871 tokens in, 4851 out; about $0.04.

## Verdict

Only after the fixes below and verification of the complete English description. The translation obscures what the blockchain cannot show, what the study compared, and when the difference had largely disappeared.

## Findings

- **F1** (critical, segment 2): “Không cho thấy ai đã chờ” can mean that the blockchain does not identify who waited. The English says it cannot show whether anyone waited at all.  
  Proposed fix: Chuỗi khối (blockchain) của Bitcoin không thể cho biết có ai đã chờ hay không.
- **F2** (critical, segment 2): “Nhiều coin bitcoin được chi tiêu hơn sau khoảng một giờ” omits both the starting point for the hour and the comparison. The standalone description also leaves “coin” and “chi tiêu” unexplained, so readers may think the study counted purchases. The proposed ending follows the parallel sentence in segment 8 and must be checked against the complete English description.  
  Proposed fix: Từ 2015 đến 2018, số coin (từng phần bitcoin riêng biệt) được chi tiêu (tức được chuyển đi, không nhất thiết là để thanh toán) vào khoảng một giờ (sáu đến bảy khối) sau khi xuất hiện trên chuỗi cao hơn số coin được chi tiêu ngay trước hoặc ngay sau mốc đó.
- **F3** (major, segment 6): “Đang chờ được chi tiêu” leaves “chi tiêu” in its everyday sense of spending money. This definition needs to make clear that an on-chain move is not necessarily a payment.  
  Proposed fix: Coin là một phần bitcoin riêng biệt chưa được chi tiêu (ở đây, chi tiêu nghĩa là được chuyển đi, không nhất thiết là để thanh toán).
- **F4** (critical, segment 8): “Không cho thấy” says what the blockchain does not show, but drops the English limitation that it cannot show whether anyone waited.  
  Proposed fix: Chuỗi khối không thể cho biết có ai đã chờ hay không.
- **F5** (critical, segment 8): In “sau khi chúng đến so với ngay trước hoặc ngay sau đó,” “chúng đến” leaves the point of arrival unclear, and “đó” can refer to arrival rather than the one-hour mark. The comparison is between counts of coins spent around that mark and counts just before or after it.  
  Proposed fix: Từ 2015 đến 2018, số coin được chi tiêu vào khoảng một giờ (sáu đến bảy khối) sau khi xuất hiện trên chuỗi cao hơn số coin được chi tiêu ngay trước hoặc ngay sau mốc đó.
- **F6** (critical, segment 8): “Đến 2022 đến 2025” does not clearly identify 2022 to 2025 as the later comparison period. “Mức tăng đó phần lớn đã mờ dần” can suggest that a rise over time was slowing, rather than that the excess at the one-hour mark had largely disappeared by that period.  
  Proposed fix: Đến giai đoạn 2022 đến 2025, phần lớn mức chênh lệch đó đã biến mất.
- **F7** (major, segment 12): “Một khoản thanh toán được coi là cuối cùng” can mean the last payment in a series. The English refers to when a payment is treated as final.  
  Proposed fix: Không có quy tắc nào của Bitcoin quy định khi nào một khoản thanh toán được coi là đã hoàn tất dứt điểm: mỗi dịch vụ tự chọn thời gian chờ.

## Could not verify

- The English description in segment 2 is cut off at “than just before o”. Verify the exact comparison ending and whether the translation’s final sentence, “Đếm coin, không đếm người,” has an English counterpart in the full description. If it does not, remove it.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description loses the starting point for the one-hour comparison, the body obscures the later period, and the offer changes who would do the testing and leaves the deliverables ambiguous.

- **F8** (critical, segment 2): “Sau khoảng một giờ” omits “after arriving,” so the description no longer says when the hour starts or what “ngay trước hoặc sau” is relative to. “Phần lớn đã mờ đi” also fails to name what faded: the excess in the number of coins, not the coins themselves.  
  Proposed fix: Trong giai đoạn 2015–2018, số coin (mẩu bitcoin riêng lẻ) được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) vào khoảng một giờ (sáu đến bảy khối) sau khi được ghi nhận trên chuỗi khối Bitcoin cao hơn so với ngay trước hoặc ngay sau mốc đó. Về sau, phần lớn mức chênh lệch này đã không còn.
- **F9** (major, segment 2): In the standalone description, “coin bitcoin được chi tiêu” leaves “coin” unexplained and can make readers think the study counted purchases rather than pieces of bitcoin moved on the blockchain.  
  Proposed fix: Use “coin (mẩu bitcoin riêng lẻ) được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán)”, as in the full correction above.
- **F10** (critical, segment 8): “Đến 2022 đến 2025” does not clearly identify 2022–2025 as the later period. “Mức tăng đó” also reads as an increase over time rather than the excess at about one hour compared with nearby times.  
  Proposed fix: Đến giai đoạn 2022–2025, phần lớn mức chênh lệch đó đã không còn.
- **F11** (major, segment 13): “Bạn có muốn kiểm tra điều này” asks whether the reader wants to run the test, rather than whether they want it tested. “Cách cắt dữ liệu” is a literal rendering that does not clearly convey a different way of selecting or grouping the data.  
  Proposed fix: Bạn có muốn chúng tôi kiểm tra điều này cho một giai đoạn khác hoặc với cách chọn hay phân nhóm dữ liệu khác không?
- **F12** (major, segment 14): “Các phân tích chỉ trả lời một câu hỏi trên chuỗi khối” suggests that each analysis delivers an answer and can attach “trên chuỗi khối” to the question. The English specifies one question per analysis and identifies the public Bitcoin blockchain as the data source.  
  Proposed fix: Chúng tôi thực hiện các phân tích dựa trên dữ liệu từ chuỗi khối (blockchain) Bitcoin công khai, mỗi phân tích xem xét một câu hỏi.
- **F13** (major, segment 14): “Kèm một ghi chú ngắn về phương pháp, dữ liệu và mã” can mean a single note about all three. The English promises three separate deliverables: a short methods note, the data, and the code.  
  Proposed fix: Phân tích tập trung gồm một câu hỏi và một phương pháp được nêu rõ. Khi bàn giao bản phân tích, chúng tôi gửi kèm một ghi chú phương pháp ngắn, đồng thời cung cấp dữ liệu và mã.
- **F14** (major, segment 15): “Xem các quy mô” leaves the reader guessing what is sized. In this offer, “the sizes” refers to the available analysis packages.  
  Proposed fix: <a href="/work-with-us/">Xem các gói phân tích và câu hỏi mẫu</a>

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description drops the event that starts the one-hour clock and does not say what mostly disappeared. The body needs a clearer comparison and later period, and the commissioned-research copy should distinguish what is tested from what is promised and delivered.

- **F15** (critical, segment 2): “Sau khoảng một giờ … so với ngay trước hoặc sau” omits “after arriving,” leaving the clock without a starting point and the comparison without a clear reference.  
  Proposed fix: Replace “hơn sau khoảng một giờ (sáu đến bảy khối) so với ngay trước hoặc sau” with “hơn vào khoảng một giờ (sáu đến bảy khối) kể từ khi xuất hiện trên chuỗi so với ngay trước hoặc ngay sau mốc đó”.
- **F16** (critical, segment 2): “Phần lớn đã hết” leaves out what mostly disappeared. A reader could take it to mean that most of the coins were gone, rather than most of the excess in the number of coins spent.  
  Proposed fix: Nhiều năm sau, phần lớn chênh lệch đó về số coin được chi tiêu đã không còn.
- **F17** (major, segment 2): In the standalone description, “coin bitcoin được chi tiêu” leaves readers to infer whether a coin means a whole bitcoin and whether spending means making a payment.  
  Proposed fix: At first use, write “coin bitcoin (mỗi coin là một phần bitcoin riêng lẻ)” and “được chi tiêu (tức là được di chuyển trên chuỗi, không nhất thiết là để thanh toán)”.
- **F18** (critical, segment 8): “Sau khi chúng đến so với ngay trước hoặc ngay sau đó” does not clearly distinguish when the coins first appeared on the blockchain from the one-hour mark. “Ngay trước hoặc ngay sau đó” can be read as referring to arrival rather than the one-hour mark.  
  Proposed fix: Từ năm 2015 đến năm 2018, số coin được chi tiêu vào khoảng một giờ (sáu đến bảy khối) sau khi xuất hiện trên chuỗi cao hơn số coin được chi tiêu ngay trước hoặc ngay sau mốc đó.
- **F19** (critical, segment 8): “Đến 2022 đến 2025” does not clearly identify 2022 to 2025 as the later period, and “mức thêm đó” does not clearly identify the excess in the coin count.  
  Proposed fix: Đến giai đoạn từ năm 2022 đến năm 2025, phần lớn chênh lệch đó về số coin được chi tiêu đã không còn.
- **F20** (major, segment 13): “Bạn có muốn kiểm tra điều này” asks whether the reader wants to perform the check. “Want this tested” asks whether the reader wants the check done for them.  
  Proposed fix: Bạn có muốn chúng tôi kiểm tra điều này cho một giai đoạn khác hoặc với một cách phân chia dữ liệu khác không?
- **F21** (major, segment 14): “Các phân tích chỉ trả lời một câu hỏi” describes the analysis as answering the question. “One-question analyses” limits each analysis to one question without promising a definite answer.  
  Proposed fix: Chúng tôi thực hiện các phân tích dựa trên chuỗi khối (blockchain) Bitcoin công khai, mỗi phân tích tập trung vào một câu hỏi.
- **F22** (major, segment 14): “Một ghi chú ngắn về phương pháp, dữ liệu và mã” can be read as one note about all three. The English lists the short methods note, data and code as separate deliverables.  
  Proposed fix: Phân tích tập trung xem xét một câu hỏi bằng một phương pháp được nêu rõ. Sản phẩm bàn giao gồm bản phân tích, một ghi chú phương pháp ngắn, dữ liệu và mã.
- **F23** (major, segment 15): “Các lựa chọn về phạm vi” can suggest choices about what a particular analysis covers. “The sizes” refers to the different sizes of commissioned work on offer, not the final scope agreed with the client.  
  Proposed fix: <a href="/work-with-us/">Xem các gói nghiên cứu theo quy mô và các câu hỏi mẫu</a>
