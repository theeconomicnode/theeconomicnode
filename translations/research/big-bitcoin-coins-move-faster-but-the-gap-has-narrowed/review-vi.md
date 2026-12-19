# Translation review: /vi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c37f2d5cb433593192d86d448c5b62497a6832a2ee514eb9d602a939803f3346`; 39158 tokens in, 9853 out; about $0.09.

## Verdict

Only after the fixes below. The Vietnamese generally preserves the study’s findings and limitations, but several passages can mislead readers about what was measured, how a test was defined, or which data a figure refers to.

## Findings

- **F1** (major, segment 2): “Kích thước coin có dự đoán tần suất di chuyển?” drops “bitcoin” and does not clearly ask whether a coin’s size predicts how often that same coin moves. The description can be read apart from the page title.  
  Proposed fix: Kích thước của một coin bitcoin có giúp dự đoán tần suất di chuyển của coin đó không?
- **F2** (critical, segment 11): “Coin càng lớn càng được chi tiêu thường xuyên hơn” turns the comparative heading into a general rule that spending frequency increases at each step in size. The sentence gives a comparison between two bands, normalized by the amount held.  
  Proposed fix: <b>Coin lớn được chi tiêu thường xuyên hơn:</b>
- **F3** (major, segment 12): “Vẽ một đường qua cả tám nhóm kích thước” can suggest that the line passes through every observed point. The reported ratios come from fitting one line using all eight groups, not from joining the observed points.  
  Proposed fix: khi khớp một đường xu hướng với dữ liệu của cả tám nhóm kích thước
- **F4** (major, segment 18): “Chúng hình thành từ bất kỳ khoản tiền nào được gửi đi, cộng với tiền thừa” can be read as saying that a coin contains the amount sent plus the change. The preceding sentence identifies change as a separate new coin.  
  Proposed fix: Kích thước coin không cố định như mệnh giá tiền giấy: kích thước của các coin mới tùy thuộc vào số tiền gửi đi và số tiền thừa trả lại.
- **F5** (critical, segment 74): “Mỗi bước trên thang đo là một phép nhân: 1, 3, 10, 30, 100” makes the listed values sound like successive multipliers. They are tick values on a multiplicative scale.  
  Proposed fix: Các bước trên thang đo biểu thị mức tăng theo tỷ lệ; các mốc là 1, 3, 10, 30, 100.
- **F6** (critical, segment 78): After mentioning both size thresholds, “Những coin được chi tiêu” leaves the 0,7-day mean open to being read as a mean for all spent coins in the 100+ BTC band. It refers to the spent coins of 10.000 BTC or more.  
  Proposed fix: Những coin từ 10.000 BTC trở lên đã được chi tiêu có tuổi trung bình là 0,7 ngày, tính với trọng số như nhau cho mỗi coin, nên con số này không cho biết có bao nhiêu coin được chi tiêu trong vòng một ngày.
- **F7** (critical, segment 138): “Nâng tỷ lệ của các coin được chi tiêu lại nhanh” can mean an increase in the proportion of coins that are re-spent quickly. The source says that excluding their holdings from the denominator raises the measured turnover rate.  
  Proposed fix: Các coin được tạo ra và chi tiêu trong cùng một ngày làm tăng lượng bitcoin được chi tiêu nhưng không bao giờ được tính vào lượng nắm giữ cuối ngày, nên làm tăng vòng quay đo được đối với các coin được chi tiêu lại nhanh. Các coin bị mất hoặc lâu không di chuyển vẫn được tính vào lượng nắm giữ, nên làm giảm vòng quay.
- **F8** (major, segment 141): “Gộp nhiều khoản thanh toán vào một giao dịch” narrows “batching” to payments. The source does not assume that the transfers being batched are payments.  
  Proposed fix: việc gộp nhiều lần gửi vào cùng một giao dịch
- **F9** (major, segment 149): “Lượng bitcoin dồn vào … lại tăng” can be read as an increase in inflows. The question is why so much more bitcoin ended up held in those coin sizes after 2020.  
  Proposed fix: Vì sao sau năm 2020 lượng bitcoin được nắm giữ dưới dạng các coin từ 0,001 đến 1 BTC lại tăng nhiều đến vậy?
- **F10** (major, segment 163): “Tổng số hằng ngày” can imply that only counts are published. “Daily totals” covers aggregate values as well as counts; the disclosure is about the level of aggregation.  
  Proposed fix: Không. Chỉ công bố số liệu tổng hợp hằng ngày cho từng nhóm kích thước. Không địa chỉ, giao dịch hay người nắm giữ nào được xác định.
- **F11** (critical, segment 183): “Exp của 7 × độ dốc” leaves it unclear whether the slope is inside the exponent. The product of 7 and the slope is the entire argument of exp, as segment 231 also shows.  
  Proposed fix: (exp(7 × độ dốc của đường hồi quy ln vòng quay theo nhóm từ b1 đến b8))
- **F12** (major, segment 191): “Cho thấy cần giới hạn phạm vi của nó” narrows “qualifies a finding” to reducing its scope. Later evidence can also qualify a finding by adding a condition or caveat.  
  Proposed fix: Trạng thái chỉ thay đổi khi bằng chứng về sau tái lập một phát hiện, cho thấy cần bổ sung điều kiện hoặc lưu ý khi diễn giải phát hiện đó, hoặc mâu thuẫn với phát hiện đó; báo cáo này không bao giờ được viết lại.
- **F13** (critical, segment 228): “Cận dưới 95% của vòng quay b8 ÷ b1” does not clearly attach the bound to the ratio. The threshold applies to the lower bound of the b8-to-b1 turnover ratio, not to a bound on b8 turnover divided afterward by b1.  
  Proposed fix: H1 vòng quay tăng theo kích thước, 2014–2025: cận dưới 95% của tỷ số vòng quay b8 ÷ b1 ≥ 2 và Spearman ρ ≥ 0,7
- **F14** (critical, segment 243): “Được dùng đến 2025 … đến tháng 11 năm 2026” can sound like dates when the records were used. These are coverage cutoffs in the records, and the grid check includes the whole of November.  
  Proposed fix: các bản ghi của nhóm 10.000+ BTC bao quát các khối 0–979.718; dữ liệu được dùng đến hết năm 2025, riêng phép kiểm tra trên lưới dùng dữ liệu đến hết tháng 11 năm 2026.
- **F15** (major, segment 296): “Loại kết quả được cố định từ trước” can make the assigned outcome sound as though it was fixed in advance. What was set in advance was how to classify the outcome.  
  Proposed fix: Phân loại theo tiêu chí đặt trước: <b>xu hướng tuổi khi chi tiêu giảm theo kích thước vẫn còn sau khi điều chỉnh theo cấu trúc giao dịch</b>.
- **F16** (major, segment 365): “Mọi đoạn văn ngắn trích từ một nghiên cứu” can restrict the editorial rule to excerpts. “Every short text drawn from a study” also covers summaries and other wording based on the study.  
  Proposed fix: mọi đoạn văn ngắn được soạn dựa trên một nghiên cứu đều giữ nguyên các hạn chế mà nghiên cứu đó nêu
- **F17** (critical, segment 369): “Mốc cắt của nhóm năm 2026” can refer to a cohort formed in 2026. The cutoff is for the 2026 figures of the already-defined cohort of coins of 10.000 BTC or more.  
  Proposed fix: về mốc chốt số liệu năm 2026 của nhóm coin này
- **F18** (major, segment 374): “Dấu hiệu” can mean an empirical signal, not a mark plotted on the chart. “Đều được dựng lại” can also read as a report that the files were rebuilt, rather than a claim that the outputs are reproducible byte for byte.  
  Proposed fix: Không. Chỉ là tiêu đề, phụ đề, ghi chú và văn bản thay thế của biểu đồ; không có con số, ký hiệu biểu diễn dữ liệu hay phát hiện nào thay đổi, và mọi kết quả đầu ra đều có thể được tái tạo giống hệt đến từng byte.

## Could not verify

- Whether the descriptive link wording in segment 172 is the linked page’s official title, which would trigger the glossary rule to keep the English title and add the Vietnamese translation in brackets.
- Text embedded in chart images, or other page content not included in the supplied segments.
