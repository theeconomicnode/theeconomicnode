# Translation review: /vi/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cf70dff5e7ccc9f18bf9387aae2e34b4ccb6ba0468cfb1a06496ec0969d4193f`; 18700 tokens in, 8064 out; about $0.12.

Segments reviewed this round: [2, 23, 69, 79, 106, 118, 120, 126, 145, 164, 167, 184, 296, 297, 303, 312, 315, 329, 344, 370, 397, 403] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Vietnamese needs to distinguish more clearly between an excess count and the value of an individual amount, preserve the limits on what the study can infer, and restore the exact period in the cited title.

## Findings

- **F1** (major, segment 2): “Chủ yếu gợi ý mối liên hệ với đô la Mỹ” leaves a standalone reader with an unspecified link to the dollar. The English says that the round-amount evidence points mainly to the dollar as the currency in which the amounts are round.  
  Proposed fix: Trong khoảng một tỷ giao dịch Bitcoin từ năm 2020 đến năm 2026, các số tiền tròn khi quy đổi gợi ý rằng mẫu hình chủ yếu nằm ở đô la Mỹ; không phát hiện mẫu hình theo yên, bảng Anh hay nhân dân tệ.
- **F2** (critical, segment 23): “Không cho biết ai đó trước tiên đã tính một số tiền bằng đô la hay một loại tiền tệ khác” can be read as saying the record does not identify which currency someone used, while taking for granted that they first calculated the amount in another currency. The English says the record does not show whether they did so at all.  
  Proposed fix: Bản ghi không cho biết liệu có ai tính số tiền đó trước bằng đô la hoặc một loại tiền tệ khác hay không.
- **F3** (critical, segment 23): “Các khoản có giá trị tròn vượt mức kỳ vọng” can describe individual amounts whose values exceed an expectation. The finding concerns how many round amounts there were above the expected count.  
  Proposed fix: Đây là một manh mối: từ năm 2020 đến tháng 11 năm 2026, khi xét số khoản có giá trị tròn theo đô la, euro, yên, bảng Anh và nhân dân tệ, các khoản tròn theo đô la chiếm phần lớn phần chênh lệch giữa số đếm và số kỳ vọng.
- **F4** (major, segment 106): “Di chuyển sang địa chỉ khác” adds a requirement that the destination address be different. The English asks when a coin was spent, not where it went.  
  Proposed fix: được chi tiêu (tức là được di chuyển, không nhất thiết là trả cho ai)
- **F5** (critical, segment 106): “Trong giai đoạn nêu ở tiêu đề gốc” replaces 2014–25 with a reference to the English title. “Được chi tiêu nhiều hơn” can also be read as a larger amount of bitcoin being spent rather than large coins being spent more often.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp]
- **F6** (major, segment 118): In “các con số đô la, euro, yên, bảng Anh và nhân dân tệ tròn,” the placement of “tròn” obscures that the study counted amounts near round figures in each of the five currencies.  
  Proposed fix: Nói đơn giản: chúng tôi đếm số khoản Bitcoin có giá trị gần các mốc tròn khi quy đổi theo từng loại tiền tệ: đô la, euro, yên, bảng Anh và nhân dân tệ. Sau đó, chúng tôi trừ đi số khoản dự kiến nằm gần các mốc đó chỉ do ngẫu nhiên.
- **F7** (critical, segment 120): “Tỷ giá gần nhất” can mean the rate closest in time, including the next available rate. “Last rate carried over” specifies that the preceding available rate was used.  
  Proposed fix: (tỷ giá có trước đó được giữ nguyên trong suốt cuối tuần và ngày lễ)
- **F8** (major, segment 120): “Khoảng 95% từ …” can be read as “approximately 95%” rather than as the level of the reported statistical interval.  
  Proposed fix: In all four interval parentheticals, replace “khoảng 95% từ … đến …” with “khoảng ước lượng 95% từ … đến …”, keeping the endpoints unchanged.
- **F9** (major, segment 145): “Hai bên gần nhau nhưng không giống hệt” can imply that the numerator and denominator are numerically close. The comparison is between the ways amounts and outputs are assigned to size bins.  
  Proposed fix: (một dải có thể nằm vắt qua ranh giới giữa hai nhóm, nên cách xếp nhóm ở tử số và mẫu số gần giống nhau nhưng không hoàn toàn trùng khớp)
- **F10** (major, segment 145): “Bị loại khi tính độ rộng hữu dụng” limits the masking of the bands to the width calculation. The English says the bands themselves are masked accordingly.  
  Proposed fix: các vùng tương ứng cũng được loại khỏi các dải.
- **F11** (major, segment 164): “Các khoảng 95%” does not clearly identify 95% as the level of the resampling intervals.  
  Proposed fix: Các khoảng ước lượng 95% được tính bằng cách lấy mẫu lại có hoàn lại từ 83 tháng (10.000 lượt lấy mẫu).
- **F12** (major, segment 167): As a column label, “Khoảng 95%” reads as “approximately 95%,” not as a label for statistical intervals.  
  Proposed fix: Khoảng ước lượng 95%
- **F13** (major, segment 184): As a column label, “Khoảng 95%” reads as “approximately 95%,” not as a label for statistical intervals.  
  Proposed fix: Khoảng ước lượng 95%
- **F14** (major, segment 296): “Các khoảng 95%” does not clearly identify 95% as the level of the reported intervals.  
  Proposed fix: các khoảng ước lượng 95% được tính từ 2.000 lượt lấy mẫu các tháng đó.
- **F15** (major, segment 297): “Nhân dân tệ dưới 10.000 đô la … là 0,154 điểm” and “Bảng Anh dưới 10.000 đô la … là −0,095 điểm” attach the figures directly to the currencies rather than identifying them as excess estimates for the under-$10,000 group.  
  Proposed fix: Use “Trong giai đoạn 2023–26, ở nhóm dưới 10.000 đô la, phần vượt ước tính đối với nhân dân tệ là 0,154 điểm phần trăm, với khoảng từ 0,053 đến 0,264, nằm hoàn toàn trên mức không” and “Trong giai đoạn 2023–26, ở nhóm dưới 10.000 đô la, phần vượt ước tính đối với bảng Anh là −0,095 điểm phần trăm, với khoảng từ −0,169 đến −0,019, nằm hoàn toàn dưới mức không”.
- **F16** (major, segment 303): “Khoảng 95% từ −0,17 đến 0,03” can be read as an approximation rather than the level of the reported interval.  
  Proposed fix: (khoảng ước lượng 95% từ −0,17 đến 0,03)
- **F17** (critical, segment 303): “Phù hợp với việc … đến từ” can present the proposed source of the excess as a fact. The English treats it only as an explanation consistent with the exploratory result.  
  Proposed fix: Điều này phù hợp với cách giải thích rằng phần vượt nhỏ đối với các khoản lớn tròn theo đô la bắt nguồn từ những khoản tròn theo bitcoin, nhưng việc loại cả ngày không chứng minh được cách giải thích đó:
- **F18** (critical, segment 312): In the standalone alt text, “khoản vượt mức kỳ vọng” and “khoản vượt kỳ vọng” can describe individual amounts that exceeded an expected value. The chart compares counts of round amounts with expected counts.  
  Proposed fix: Biểu đồ theo năm về các số tiền Bitcoin dưới 10.000 đô la, từ năm 2020 đến tháng 11 năm 2026. Đường biểu diễn cho đô la nằm rõ rệt trên mốc không trong từng năm: cứ 100 khoản thì số khoản tròn theo đô la cao hơn số kỳ vọng từ 1,9 đến 3,2 khoản. Với euro, chênh lệch này luôn dưới 0,4 khoản trên mỗi trăm khoản; các điểm từ năm 2020 đến năm 2022 không đủ tin cậy.
- **F19** (critical, segment 315): In the standalone alt text, “khoản vượt mức kỳ vọng” and “khoản vượt kỳ vọng” can describe individual amounts that exceeded an expected value. The chart compares counts of round amounts with expected counts.  
  Proposed fix: Biểu đồ theo năm về các số tiền Bitcoin dưới 10.000 đô la, từ năm 2020 đến tháng 11 năm 2026. Đường biểu diễn cho đô la nằm rõ rệt trên mốc không trong từng năm: cứ 100 khoản thì số khoản tròn theo đô la cao hơn số kỳ vọng từ 1,9 đến 3,2 khoản. Với euro, chênh lệch này luôn dưới 0,4 khoản trên mỗi trăm khoản; các điểm từ năm 2020 đến năm 2022 không đủ tin cậy.
- **F20** (critical, segment 344): “Mức kỳ vọng do ngẫu nhiên đã được hiệu chuẩn” narrows the caveat to a calibrated expected value. The English says more broadly that the dots cannot be read as a calibrated measure of chance.  
  Proposed fix: Vì vậy, các chấm cho thấy kết quả khi dùng những tỷ giá đó, chứ không phải một thước đo đã được hiệu chuẩn về khả năng các kết quả ấy xuất hiện do ngẫu nhiên.
- **F21** (major, segment 403): “Theo thiết lập đã đóng băng” narrows “as frozen” to run settings. The surrounding protocol reference concerns the frozen specification, not just software settings.  
  Proposed fix: Lượt chạy xác nhận được thực hiện đúng một lần trên 99% dữ liệu nằm ngoài mẫu khám phá, theo nội dung đã đóng băng (hai điểm làm rõ về cách diễn đạt được ghi ở trên)

## Could not verify

- Whether the required first-use glosses appear at the first occurrence on the full page, since intervening segments were not supplied.
- Whether the quoted Vietnamese labels in segment 297 match the table labels exactly.
