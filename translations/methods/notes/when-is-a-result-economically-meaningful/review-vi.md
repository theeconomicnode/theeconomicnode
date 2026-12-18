# Translation review: /vi/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0765942410c148bff6ec99581dbce1453aa97c289de8956460fee42796da98de`; 8441 tokens in, 5845 out; about $0.04.

## Verdict

Only after the fixes below. The translation obscures what several ratios measure, how the uncertainty intervals were constructed, and which predictions or conclusions the tests support.

## Findings

- **F1** (major, segment 2): “Chúng tôi ấn định trước” drops the description’s promise to explain how the studies set these quantities, and “mức kiểm định phát hiện được” does not clearly identify what the test can detect.  
  Proposed fix: Vì sao một kết quả có thật về mặt thống kê vẫn chưa đủ: cách các nghiên cứu của chúng tôi ấn định hiệu ứng nhỏ nhất có ý nghĩa kinh tế và xác định mức hiệu ứng mà phép kiểm định có thể phát hiện, trước khi xem dữ liệu.
- **F2** (major, segment 5): Immediately after “có ý nghĩa thống kê,” “hiệu ứng nhỏ nhất có ý nghĩa” can be read as the smallest statistically significant effect. The English distinguishes the smallest effect that matters in practice from the smallest detectable effect.  
  Proposed fix: hiệu ứng nhỏ nhất có ý nghĩa kinh tế và hiệu ứng nhỏ nhất mà phép kiểm định có thể phát hiện.
- **F3** (major, segment 10): “Xác lập đáng kể những gì chúng ta chưa hiểu” is unclear: the result must help identify what remains unknown, not establish the unknown facts themselves.  
  Proposed fix: Nó phải đóng góp đáng kể vào việc nâng cao hiểu biết của chúng ta hoặc vào việc xác định những gì chúng ta chưa hiểu (<a href="/methods/">phương pháp của chúng tôi vận hành thế nào</a>).
- **F4** (major, segment 14): “Từng kết quả mà nó kiểm định” and “phụ thuộc vào thiết kế và kết quả” suggest that detectability depends on the result obtained. Here “outcome” means the quantity being tested, not the result of the test.  
  Proposed fix: Điều mà thiết kế này có thể phát hiện đối với từng đại lượng được kiểm định. Khả năng phát hiện phụ thuộc vào thiết kế và đại lượng được kiểm định, nên được nêu cho từng phép kiểm định
- **F5** (major, segment 15): “Rất dễ quyết định” means it is very easy to decide, losing the warning in “too easy” about choosing a threshold after seeing the answer.  
  Proposed fix: khi đã biết kết quả, chúng tôi rất dễ mắc sai lầm là coi độ lớn của hiệu ứng tình cờ tìm thấy là đúng bằng mức có ý nghĩa kinh tế.
- **F6** (major, segment 15): The citation “Does anyone price in bitcoin?” lacks the bracketed Vietnamese title required for citations of the project’s own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [Có ai định giá bằng bitcoin không?]</a>
- **F7** (major, segment 17): The cited study title “Big bitcoin coins move faster, but the gap has narrowed” lacks its required bracketed Vietnamese translation.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed [Các coin bitcoin lớn luân chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp]</a>
- **F8** (critical, segment 17): “Khoảng cách theo kích thước” can be read as a gap in coin sizes. The factor of 2 applies to the turnover gap across coin sizes and to the change in that gap between periods.  
  Proposed fix: Phép kiểm định theo giai đoạn của nghiên cứu ấn định ngưỡng có ý nghĩa kinh tế là <b>hệ số 2</b>, áp dụng cả cho chênh lệch về tốc độ luân chuyển giữa các mức kích thước coin lẫn cho sự thay đổi của chênh lệch đó giữa các giai đoạn.
- **F9** (critical, segment 19): “Tỷ lệ ước lượng giữa kích thước coin lớn nhất và nhỏ nhất” makes 54, 38 and 6,5 ratios of coin sizes rather than fitted turnover ratios across those sizes. “Chênh lệch là 8,3” also leaves the between-period comparison open to an additive reading, although 8,3 is a multiplicative factor.  
  Proposed fix: Tỷ số tốc độ luân chuyển giữa coin ở mức kích thước lớn nhất và coin ở mức kích thước nhỏ nhất, theo ước lượng của mô hình, là khoảng 54 trong giai đoạn 2014–19, 38 trong giai đoạn 2020–22 và 6,5 trong giai đoạn 2023–25. Phép kiểm định xem tỷ số ở giai đoạn có giá trị cao nhất có đạt ít nhất 2 lần tỷ số ở giai đoạn có giá trị thấp nhất hay không, dựa vào cận dưới của khoảng ước lượng. Tỷ số giữa hai giá trị đó là 8,3, với khoảng ước lượng từ 5,9 đến 11,3.
- **F10** (critical, segment 20): “Phép kiểm định được báo cáo là không được ủng hộ” says that the test itself was unsupported. The result did not support the prediction that turnover would fall by at least half.  
  Proposed fix: nhưng ngưỡng là 50%, nên kết quả được báo cáo là không ủng hộ dự đoán rằng tốc độ luân chuyển sẽ giảm ít nhất một nửa.
- **F11** (major, segment 22): “Kết quả null” does not use the fixed Vietnamese term for the result type.  
  Proposed fix: kết quả rỗng (null)
- **F12** (critical, segment 24): “Lấy mẫu lại theo tháng” can mean resampling within each month or on a monthly schedule. The English says the months themselves are the units resampled, which is essential to interpreting the intervals.  
  Proposed fix: Các khoảng ước lượng được tính bằng cách lấy mẫu lại với tháng là đơn vị lấy mẫu. Chúng cho biết một con số phụ thuộc đến mức nào vào những tháng cụ thể, chứ không phản ánh độ bất định do lấy mẫu từ tổng thể.
- **F13** (critical, segment 24): “Tỷ lệ kích thước khoảng từ 8 đến hơn 100” makes the numbers ratios of coin sizes, not turnover ratios across sizes. “Một kết quả thất bại” can also be read as a failed test procedure, rather than a result that did not meet the threshold.  
  Proposed fix: Giao thức của nghiên cứu ghi nhận rằng các hiệu ứng quan sát được trong giai đoạn khám phá (tỷ số tốc độ luân chuyển giữa các mức kích thước coin, từ khoảng 8 đến hơn 100) vượt xa hệ số 2, nên nếu kết quả kiểm định không đạt ngưỡng thì kết quả đó vẫn cung cấp thông tin.
- **F14** (major, segment 25): “Lượng tồn … bị chặn bởi các cận chứ không chính xác” suggests that the quantity itself is inaccurate, rather than known only within bounds. “Phép kiểm định … được quyết định bởi các cận” can also suggest that the bounds determined the choice of test rather than its outcome.  
  Proposed fix: Trong nghiên cứu đó, lượng bitcoin nằm trong các coin lớn nhất chỉ được biết trong phạm vi các cận, chứ không có con số chính xác. Vì vậy, kết quả của phép kiểm định được xác định dựa trên các cận đó
- **F15** (major, segment 27): “Chưa đủ thông tin để công bố” implies that there is not yet enough information available to publish. The English says that the result itself may not be informative enough to warrant publication.  
  Proposed fix: "Kết quả không đủ giá trị thông tin để công bố" cũng là một quyết định hợp lệ.
- **F16** (major, segment 29): “Người đọc hoàn toàn có thể ưa một ngưỡng khác” conveys that a different preference is possible, but omits the point that such a preference can be reasonable.  
  Proposed fix: và việc người đọc ưu tiên một ngưỡng khác cũng có thể là hợp lý.
- **F17** (major, segment 39): “Mục lục” denotes a table of contents. The label here refers to the publication index identified in the next segment.  
  Proposed fix: Danh mục ấn phẩm

## Could not verify

- The supplied text does not name the exact fitted turnover metric behind the ratios in segments 19 and 24.
