# Translation review: /vi/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ea5cacd97b59911014ef599e74f424c4dd04b8aa609236b816ca4ad580168f24`; 21596 tokens in, 11242 out; about $0.16.

Segments reviewed this round: [1, 2, 4, 15, 17, 23, 24, 39, 46, 53, 69, 79, 89, 106, 118, 120, 122, 126, 136, 141, 145, 157, 158, 159, 164, 167, 170, 173, 176, 184, 296, 297, 303, 311, 312, 315, 329, 330, 344, 368, 370, 395, 397, 403] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation drops the study period from a Vietnamese citation, blurs what several measures and limitations refer to, and repeatedly labels resampling intervals as confidence intervals where the English does not.

## Findings

- **F1** (major, segment 2): In the standalone description, “cho thấy dấu vết của đô la Mỹ” can sound like the transactions contain traces of actual dollars. The English says the pattern in round amounts points mostly to the dollar.  
  Proposed fix: Trong khoảng một tỷ giao dịch Bitcoin từ năm 2020 đến năm 2026, mẫu hình các số tiền tròn chủ yếu gợi ý mối liên hệ với đô la Mỹ; không phát hiện mẫu hình theo yên, bảng Anh hay nhân dân tệ.
- **F2** (major, segment 23): “các số tiền tròn vượt thêm, trong số đô la, euro, yên, bảng Anh và nhân dân tệ” obscures what is being compared. The finding concerns the excess count across the five currencies, not amounts that are themselves above a threshold.  
  Proposed fix: Đây là một manh mối: từ năm 2020 đến tháng 11 năm 2026, khi xét cả đô la, euro, yên, bảng Anh và nhân dân tệ, phần lớn số khoản có giá trị tròn vượt mức kỳ vọng là các khoản có giá trị tròn theo đô la.
- **F3** (major, segment 69): “Tỷ lệ số tiền” can be read as a share of the money by value. The label refers to the share of counted amounts above the expected share.  
  Proposed fix: Tỷ lệ các khoản có giá trị tròn theo đô la: phần vượt mức kỳ vọng
- **F4** (major, segment 79): In “để chúng không đơn giản thừa hưởng độ tròn của đô la,” “chúng” appears to refer to the amounts just set aside. The exclusion is meant to keep the other currencies’ results from simply reproducing dollar rounding.  
  Proposed fix: Với euro, yên, bảng Anh và nhân dân tệ, trước tiên chúng tôi để riêng những khoản cũng có giá trị tròn khi tính bằng đô la hoặc bitcoin, để kết quả của các đồng tiền này không đơn thuần phản ánh mẫu hình số tiền tròn theo đô la.
- **F5** (major, segment 106): “các coin ở các số tiền lẻ” can mean coins of small denominations. The comparison is with coins created at non-round dollar values, not with smaller coins.  
  Proposed fix: Các coin (mỗi coin là một phần bitcoin riêng lẻ) được tạo ra với giá trị tròn khi tính bằng đô la có được chi tiêu (di chuyển, không nhất thiết trả cho ai) sớm hơn các coin được tạo ra với giá trị không tròn khi tính bằng đô la không?
- **F6** (critical, segment 106): The Vietnamese citation title replaces “In 2014–25” with “Trong giai đoạn được nghiên cứu,” dropping the period from the translated claim.  
  Proposed fix: Replace the bracketed translation after the unchanged link with “[Trong giai đoạn 2014–25, các coin bitcoin có giá trị lớn được chi tiêu nhiều hơn, nhưng gần đây chênh lệch đã thu hẹp]”.
- **F7** (major, segment 118): “số mà riêng may rủi sẽ đặt ở đó” is a literal calque that obscures what was subtracted: the number of amounts expected near the round figures by chance alone.  
  Proposed fix: Nói đơn giản: chúng tôi đếm số khoản Bitcoin có giá trị gần các mốc tròn khi tính bằng đô la, euro, yên, bảng Anh và nhân dân tệ, rồi trừ đi số khoản dự kiến rơi gần các mốc đó chỉ do ngẫu nhiên.
- **F8** (critical, segment 120): “khoảng tin cậy 95%” labels the four reported intervals as confidence intervals. The English calls them “95% interval” without assigning that more specific statistical interpretation.  
  Proposed fix: Replace each “khoảng tin cậy 95%” with “khoảng 95%”; retain the endpoints.
- **F9** (critical, segment 126): “ở đó là các số tiền chính xác” suggests that the earlier amounts were measured accurately. The limitation is that the earlier measure counted exact matches, whereas this study uses a band and a baseline correction.  
  Proposed fix: Hai phép đo không hoàn toàn so sánh được (nghiên cứu này đếm các khoản trong một dải và hiệu chỉnh theo mức nền, còn nghiên cứu trước chỉ đếm các khoản khớp đúng mốc tròn), và nghiên cứu này không kiểm tra lại phép so sánh đó.
- **F10** (critical, segment 145): “Các dải phần trăm theo nghĩa đen sẽ làm” reads as a future change rather than the effect of a hypothetical alternative. Also, “được lưu trên máy của chúng tôi” does not preserve the disclosure that the histograms stay on that machine.  
  Proposed fix: Nếu dùng các dải theo đúng tỷ lệ phần trăm, các mép ngoài sẽ dịch chuyển nhiều nhất một phần tư phần trăm của R; để tính lại và đối chiếu hai cách, cần các biểu đồ tần suất theo từng đầu ra chỉ lưu trên máy của chúng tôi, và chúng tôi không thực hiện phép tính lại này.
- **F11** (critical, segment 164): “Các khoảng tin cậy 95%” adds the confidence-interval label to intervals the English describes by their resampling procedure.  
  Proposed fix: Các khoảng 95% được tính bằng cách lấy mẫu lại có hoàn lại từ 83 tháng (10.000 lượt lấy mẫu).
- **F12** (critical, segment 167): The column heading “Khoảng tin cậy 95%” assigns a more specific statistical label than “95% interval.”  
  Proposed fix: Khoảng 95%
- **F13** (critical, segment 184): The column heading “Khoảng tin cậy 95%” assigns a more specific statistical label than “95% interval.”  
  Proposed fix: Khoảng 95%
- **F14** (critical, segment 296): “các khoảng tin cậy 95%” upgrades the label on the descriptive resampling intervals. The English specifies their level and how they were produced, not that they are confidence intervals.  
  Proposed fix: các khoảng 95% được tính từ 2.000 lượt lấy mẫu các tháng đó
- **F15** (critical, segment 297): “khoảng tin cậy” changes the label of the interval used to classify a secondary result. The English calls it an interval and explicitly limits what the month-resampling interval tells the reader.  
  Proposed fix: Replace “toàn bộ khoảng tin cậy của ô đó” with “toàn bộ khoảng của ô đó” and “khoảng tin cậy tính bằng cách lấy mẫu lại theo tháng” with “khoảng tính bằng cách lấy mẫu lại theo tháng”.
- **F16** (critical, segment 303): “khoảng tin cậy 95%” gives the exploratory estimate a confidence-interval label absent from the English.  
  Proposed fix: (khoảng 95% từ −0,17 đến 0,03)
- **F17** (critical, segment 312): The English explicitly limits the 2020–22 reliability warning to the euro line with “its.” The standalone alt text says only “các điểm,” which can also be read as covering the dollar points.  
  Proposed fix: Đường tương ứng của euro luôn dưới mức 0,4 khoản vượt kỳ vọng trên mỗi trăm khoản; các điểm của euro từ năm 2020 đến năm 2022 không đủ tin cậy.
- **F18** (critical, segment 315): The English explicitly limits the 2020–22 reliability warning to the euro line with “its.” The standalone alt text says only “các điểm,” which can also be read as covering the dollar points.  
  Proposed fix: Đường tương ứng của euro luôn dưới mức 0,4 khoản vượt kỳ vọng trên mỗi trăm khoản; các điểm của euro từ năm 2020 đến năm 2022 không đủ tin cậy.
- **F19** (major, segment 329): “để gom cụm theo kinh nghiệm” suggests clustering based on the researchers’ experience. The English says that roundness on the scaled grid was itself used as a heuristic for clustering.  
  Proposed fix: Replace the wording after the Kappos link through the end of that sentence with “dùng các khoản có giá trị tròn trên một lưới được điều chỉnh theo thang khoảng một đô la làm dấu hiệu để gom cụm, mà không đo mức độ phổ biến của các khoản có giá trị tròn theo đô la.”
- **F20** (major, segment 344): “các số tròn của nó” can be read as round values of the exchange rate itself. “một mức may rủi đã hiệu chuẩn” also obscures the warning that the dots are comparison results, not a calibrated benchmark for chance.  
  Proposed fix: <b>Cách đọc:</b> một tỷ giá giả lập biến động đúng như tỷ giá thật, nhưng các mốc tròn sau khi quy đổi theo tỷ giá giả lập không có ý nghĩa. Vì vậy, các chấm cho thấy kết quả khi dùng những tỷ giá đó, chứ không phải mức kỳ vọng do ngẫu nhiên đã được hiệu chuẩn.
- **F21** (major, segment 370): “các giai đoạn phát triển của phần mềm ví” narrows “wallet eras” to stages of software development. The English refers more broadly to different periods for Bitcoin wallets and does not limit the untested possibility to the development process.  
  Proposed fix: Mức phí và cơ cấu giao dịch cũng có thể khác nhau qua các thời kỳ của ví Bitcoin; chúng tôi cũng không kiểm tra điều đó.
- **F22** (major, segment 397): “Dấu thời gian của bằng chứng này được neo vào khối” says that the proof’s own timestamp was anchored. The English says that the proof was attested in the block.  
  Proposed fix: Bằng chứng này được chứng thực trong khối Bitcoin 979.624, khoảng ba giờ trước lần chạy xác nhận duy nhất.
- **F23** (critical, segment 403): “theo mã và quy tắc đã đóng băng” narrows “as frozen” to code and rules. The English describes the confirmation run as following the frozen setup, subject to the two recorded wording clarifications.  
  Proposed fix: Phân tích xác nhận được chạy đúng một lần trên 99% dữ liệu nằm ngoài mẫu khám phá, theo giao thức đã đóng băng (hai điểm làm rõ về cách diễn đạt được ghi ở trên).

## Could not verify

- Segment 46: without the surrounding table, it is unclear whether “not readable for the euro” qualifies the 2020–22 period alone or the displayed 0.22% result that includes it.
- The excerpts do not establish where each glossary term first appears on the full page, so page-wide first-use glosses could not be verified.
