# Translation review: /vi/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7d41ad6928643078f2b10c13edde40fe7bf0adaaf92b52f1f819f43c4bab0e02`; 46243 tokens in, 14849 out; about $0.24.

## Verdict

Only after the fixes below. The Vietnamese description makes the dollar finding sound more definitive than it is, one translated citation drops its study period, and several passages obscure what was counted, what the estimates are compared with, or what the study cannot establish.

## Findings

- **F1** (major, segment 1): In the standalone title, “khớp số đô la tròn” is an awkward calque that leaves the reader to work out that the comparison is made after conversion to dollars.  
  Proposed fix: Khi quy đổi sang đô la, các số tiền Bitcoin có khớp với những mốc tròn như 50 đô la không?
- **F2** (critical, segment 2): “Gợi ý đơn vị tính là đô la Mỹ” suggests that the study identified the unit in which the amounts were set. The English reports a pattern that points mostly to the dollar, not a determination of the unit used. “Không thấy dấu hiệu ở” also leaves the three currencies’ undetected pattern unnamed.  
  Proposed fix: Trong khoảng một tỷ giao dịch Bitcoin từ năm 2020 đến năm 2026, các số tiền có giá trị tròn chủ yếu cho thấy dấu vết của đô la Mỹ; không phát hiện mẫu hình số tròn nào theo yên, bảng Anh hay nhân dân tệ.
- **F3** (major, segment 4): “Khớp số đô la tròn” obscures the comparison in the repeated headline.  
  Proposed fix: Khi quy đổi sang đô la, các số tiền Bitcoin có khớp với những mốc tròn như 50 đô la không?
- **F4** (major, segment 15): “Có một đỉnh nhỏ” introduces graph language into a standalone finding, and “các số tiền ngay bên cạnh” can mean neighboring records rather than amounts with nearby values.  
  Proposed fix: Từ năm 2020, các số tiền Bitcoin có giá trị tròn theo đô la, chẳng hạn 50 đô la, xuất hiện thường xuyên hơn các số tiền có giá trị sát những mốc tròn đó. Dữ liệu cho thấy các số tiền, chứ không cho biết ai đã chọn chúng.
- **F5** (major, segment 17): “Phần số tiền đô la tròn vượt thêm” is hard to parse as a count above expectation. It can be read as a statement about nearly all round-dollar amounts, rather than nearly all of the estimated excess.  
  Proposed fix: Gần như toàn bộ phần chênh giữa số khoản có giá trị tròn theo đô la quan sát được và số khoản kỳ vọng nằm ở nhóm dưới 3.000 đô la. Ở nhóm có giá trị rất lớn, phần chênh này hầu như không có.
- **F6** (major, segment 23): “Đơn vị mà người ta dùng để đếm” sounds like a unit for counting items, not a currency in which monetary values are worked out.  
  Proposed fix: Vì vậy, người ta dùng đơn vị tiền tệ nào để tính giá trị — một câu hỏi cơ bản về bất kỳ loại tiền nào — là điều chỉ có thể suy ra từ các manh mối.
- **F7** (critical, segment 24): “Nó không cho biết người dùng Bitcoin là người Mỹ” and “không cho biết một người đã chọn đô la” can be read as facts the record fails to disclose. The English says the evidence does not establish either proposition.  
  Proposed fix: Manh mối này không cho biết người dùng Bitcoin có phải là người Mỹ hay không, người ta nghĩ về số tiền bằng đơn vị nào, hay hàng hóa được định giá bằng đồng tiền nào. Nó thậm chí không cho biết có phải con người đã chọn đô la hay không: có thể một ứng dụng đã làm việc đó.
- **F8** (critical, segment 39): In “có nhiều hơn mức may rủi cho ra khoảng 2,6 số tiền rơi vào”, it is unclear whether 2.6 is the total or the excess. It is the excess per 100 amounts.  
  Proposed fix: Cứ 100 số tiền dưới 10.000 đô la thì số khoản rơi vào một mốc tròn theo đô la cao hơn mức kỳ vọng do ngẫu nhiên khoảng 2,6 khoản.
- **F9** (critical, segment 46): “Gồm 2020–22, không diễn giải được đối với euro” can attach the limitation to the pooled 0.22% rather than to the 2020–22 euro results included in that figure.  
  Proposed fix: 0,22% (gồm cả giai đoạn 2020–22, giai đoạn không thể diễn giải kết quả đối với euro)
- **F10** (major, segment 53): “Việc làm tròn” can mean the act of rounding. The comparison is with the observed pattern of round values, not with observed rounding decisions.  
  Proposed fix: Khối lượng giao dịch và mức độ tập trung của các số tiền Bitcoin quanh những mốc tròn là hai thước đo khác nhau, nên đây là thông tin để đối chiếu, không phải một phép kiểm tra.
- **F11** (major, segment 69): “Tỷ lệ vượt thêm ở các số tiền đô la tròn” can be read as a rate calculated among round amounts only, rather than the difference between the observed and expected shares.  
  Proposed fix: Tỷ lệ số tiền có giá trị tròn theo đô la cao hơn mức kỳ vọng bao nhiêu
- **F12** (major, segment 79): “Đếm những số” and “bao nhiêu số” can imply counting distinct numeric values. The method counts amount observations, including multiple observations of the same value.  
  Proposed fix: Chúng tôi quy đổi từng số tiền Bitcoin sang đô la theo giá đóng cửa của ngày hôm đó và đếm xem có bao nhiêu khoản nằm trong phạm vi 1% quanh 100 đô la. Sau đó, chúng tôi đếm các khoản có giá trị xa mốc đó hơn một chút để ước tính có bao nhiêu khoản sẽ nằm gần 100 đô la chỉ do ngẫu nhiên.
- **F13** (major, segment 89): “Các số tiền đô la tròn ... tăng lên” can mean the amounts themselves grow larger. The proposed question is about whether the number of round-dollar observations grows.  
  Proposed fix: Số khoản có giá trị tròn theo đô la có biến động theo tỷ giá đô la không, chẳng hạn có tăng khi đô la mạnh lên không?
- **F14** (critical, segment 106): The bracketed Vietnamese title replaces “In 2014–25” with “Trong giai đoạn trước”, dropping the cited study’s period. “Gần đây thì ít hơn” can also be read as an absolute decline in spending rather than a narrowing of the comparison.  
  Proposed fix: Replace the bracketed translation after the unchanged link with: [Trong giai đoạn 2014–25, các coin bitcoin có giá trị lớn được chi tiêu nhiều hơn, nhưng gần đây chênh lệch đã thu hẹp].
- **F15** (critical, segment 118): “Như đã chạy” does not clearly qualify the pass result. The English specifies that all three tests passed as actually run, before disclosing two differences from the protocol’s wording.  
  Proposed fix: Với cách thực hiện trong lần chạy này, cả ba phép kiểm tra đều đạt; hai điểm khác với cách diễn đạt của giao thức được ghi lại bên dưới, và các kết quả thứ cấp chỉ mang tính mô tả.
- **F16** (critical, segment 120): “Tử số được chia theo giá trị đô la ... và mẫu số được chia theo giá trị đô la” can be read as arithmetic division. The method assigns numerator and denominator contributions to size bins using different values.  
  Proposed fix: Các khoản đóng góp vào tử số được xếp nhóm theo giá trị tính bằng đô la của mốc tròn, còn các đầu ra dùng để tính mẫu số được xếp nhóm theo giá trị tính bằng đô la của chính từng đầu ra.
- **F17** (major, segment 120): “Khoảng 95% từ 2,57 đến 2,88” and “khoảng 95% từ 0,12 đến 0,27” can be read as “approximately 95%”. In each case 95% identifies the interval, not an approximate value.  
  Proposed fix: Use “khoảng tin cậy 95% từ 2,57 đến 2,88” and “khoảng tin cậy 95% từ 0,12 đến 0,27”.
- **F18** (major, segment 122): “Đô la dẫn đầu, tập trung ở các số tiền nhỏ” can make the dollar itself the thing concentrated in small amounts. “Không phải một gradient đều đặn” also obscures the concrete limitation on what H3 tests.  
  Proposed fix: Use “<b>Đã xác nhận: đô la dẫn đầu về phần vượt, và phần vượt của đô la tập trung ở các số tiền nhỏ.</b>” and end with “H3 chỉ so sánh nhóm có giá trị nhỏ nhất với nhóm có giá trị lớn nhất, chứ không kiểm tra xem phần vượt có thay đổi đều đặn theo mức giá trị hay không.”
- **F19** (major, segment 126): “Một phép đo đã được công bố trong ... trên cùng chuỗi khối” can mean the earlier study or measure was published on the blockchain. The English says the two measurements use the same chain.  
  Proposed fix: Phrase the H1 clause as “H1 đo lại mức phần vượt của đô la trên cùng chuỗi khối, bằng một bộ ước lượng được tinh chỉnh và dùng mọi đầu ra thay vì các giao dịch đơn giản. Phép đo trước đã được công bố trong” followed by the unchanged linked citation and bracketed title, then “; vì vậy đây là phép kiểm tra tính nhất quán, không phải bằng chứng mới.”
- **F20** (critical, segment 136): “Các số tiền đô la tròn phù hợp với các số tiền được đặt theo đô la” sounds like a comparison between two sets of amounts. The English says the observed pattern is consistent with an explanation, not that amounts set in dollars were separately observed.  
  Proposed fix: Việc các số tiền có giá trị tròn theo đô la phù hợp với cách giải thích rằng chúng được xác định bằng đô la; vẫn chưa xác định được liệu điều đó phản ánh đơn vị tính giá trị mà người ta dùng hay việc các ví và dịch vụ thanh toán mặc định dùng đô la.
- **F21** (major, segment 141): “Hướng ròng chưa được xác lập” is a literal calque that obscures the limitation: the exclusions can raise or lower the estimates, and the net direction is unknown.  
  Proposed fix: Với các loại tiền tệ khác, các đầu ra có giá trị tròn theo đô la bị loại khỏi số đếm nhưng vẫn được tính trong mẫu số. Việc này có thể làm ước lượng tăng hoặc giảm; chưa xác định được tác động tổng thể theo hướng nào.
- **F22** (critical, segment 145): “Chia cho tất cả các đầu ra đủ điều kiện” omits that the denominator is the number of eligible outputs. In the clean-pool definition, “nằm trong 5% của” can also be read as a share rather than a distance from a round amount, and “các dải được che” does not convey which regions are excluded from the calculation.  
  Proposed fix: In the excess definition use “chia cho tổng số đầu ra đủ điều kiện”. In the clean-pool definition use “với các loại tiền tệ không phải đô la, loại riêng các đầu ra có giá trị cách một mốc tròn theo đô la không quá 5% hoặc có giá trị là bội số của 0,001 BTC; các vùng tương ứng cũng bị loại khi tính độ rộng hữu dụng của các dải.”
- **F23** (critical, segment 145): In “các biểu đồ tần suất theo từng đầu ra vốn nằm lại trên máy của chúng tôi và chưa được chạy”, “chưa được chạy” can attach to the histograms instead of the recomputation. The source discloses that the side-by-side recomputation was not done.  
  Proposed fix: Phép tính lại để đối chiếu cần các biểu đồ tần suất theo từng đầu ra được lưu trên máy của chúng tôi; chúng tôi chưa thực hiện phép tính lại này.
- **F24** (critical, segment 157): “Những gì chúng tôi đã kiểm tra, trước khi xem” reads as saying the tests were conducted before the data were seen. The following paragraph makes clear that the tests were specified before looking and run afterward.  
  Proposed fix: Các phép kiểm tra được xác định trước khi xem dữ liệu
- **F25** (major, segment 158): “Phương pháp để lại ở đó tới 0,18 điểm phần trăm” does not say what the 0.18 measures. It is a spurious excess on synthetic data with no euro pricing, which is why the earlier period is not interpreted.  
  Proposed fix: Ngay từ trước, chúng tôi đã xác định rằng kết quả của euro trong giai đoạn 2020–22 không thể diễn giải được: trên dữ liệu mô phỏng không có định giá bằng euro, phương pháp vẫn cho ra phần vượt lên tới 0,18 điểm phần trăm trong giai đoạn đó.
- **F26** (critical, segment 159): “Giao thức ... không được sửa” can state a prohibition rather than disclose what actually happened. The English says the timestamped protocol was not edited and the notes were kept separately alongside it.  
  Proposed fix: <b>Các điểm làm rõ về giao thức, ghi lại sau lần chạy</b> (chúng tôi không chỉnh sửa giao thức đã đóng dấu thời gian mà lưu các ghi chú này bên cạnh giao thức trong tài liệu nghiên cứu):
- **F27** (major, segment 164): “Các khoảng là khoảng 95%” is ambiguous between an interval and the adverb “approximately”.  
  Proposed fix: Các khoảng tin cậy 95% được tính bằng cách lấy mẫu lại có hoàn lại từ 83 tháng (10.000 lượt lấy mẫu).
- **F28** (major, segment 167): The table heading “Khoảng 95%” reads as “approximately 95%” rather than naming a 95% interval.  
  Proposed fix: Khoảng tin cậy 95%
- **F29** (major, segment 170): “Phần vượt của đô la dưới 10.000 đô la” can attach the threshold to the excess rather than to the amounts being tested.  
  Proposed fix: H1: phần vượt theo đô la trong nhóm số tiền dưới 10.000 đô la có lớn hơn 0 không?
- **F30** (critical, segment 173): “Trừ tổng của euro, yên, bảng Anh và nhân dân tệ” does not name the quantities summed, and the final “dưới 10.000 đô la” can attach to that sum alone. H2 subtracts the other currencies’ excess estimates from the dollar excess, all within the same size range.  
  Proposed fix: H2: trong nhóm số tiền dưới 10.000 đô la, lấy phần vượt theo đô la trừ tổng các phần vượt theo euro, yên, bảng Anh và nhân dân tệ
- **F31** (major, segment 176): “Phần vượt của đô la dưới 3.000 đô la” and “phần vượt của đô la từ 30.000 đô la trở lên” can be read as dollar values of the excess rather than thresholds defining two groups of amounts.  
  Proposed fix: H3: phần vượt theo đô la trong nhóm số tiền dưới 3.000 đô la trừ phần vượt theo đô la trong nhóm số tiền từ 30.000 đô la trở lên
- **F32** (major, segment 184): The table heading “Khoảng 95%” reads as “approximately 95%” rather than naming a 95% interval.  
  Proposed fix: Khoảng tin cậy 95%
- **F33** (major, segment 296): “Các khoảng là khoảng 95%” does not clearly identify which interval the resampling produces.  
  Proposed fix: Các khoảng tin cậy 95% được tính từ 2.000 lượt lấy mẫu các tháng đó.
- **F34** (major, segment 297): “Khoảng của nó nằm trên không” is not a clear statement that the entire interval is above zero. “Có không thiên lệch ... hay không” also makes the distinction between stability and bias unnecessarily difficult to parse.  
  Proposed fix: Use “toàn bộ khoảng tin cậy của ô đó nằm trên 0” for the first condition. In the explanation use “khoảng tin cậy tính bằng cách lấy mẫu lại theo tháng cho biết kết quả ổn định đến đâu giữa các tháng, chứ không cho biết phương pháp có bị thiên lệch đối với loại tiền tệ đó hay không; các tỷ giá giả lập được dùng để kiểm tra điều này.”
- **F35** (major, segment 303): “Khoảng 95% từ −0,17 đến 0,03” can be read as “approximately 95%”, obscuring the uncertainty around the negative estimate.  
  Proposed fix: (khoảng tin cậy 95% từ −0,17 đến 0,03)
- **F36** (major, segment 311): The standalone subtitle “Tần suất số tiền ở con số đô la tròn so với các số tiền lân cận” compares a frequency to amounts rather than comparing frequencies, and does not clearly identify the neighboring values.  
  Proposed fix: Tần suất xuất hiện của các số tiền Bitcoin có giá trị tròn theo đô la so với tần suất ở các giá trị sát những mốc tròn đó, theo năm, 2020 đến 2026
- **F37** (critical, segment 312): “Luôn dưới 0,4 khoản” adds a count unit without its denominator. In standalone alt text, this can read as an absolute count rather than an excess per 100 amounts on the same scale as the dollar line.  
  Proposed fix: Đường tương ứng của euro luôn dưới mức 0,4 khoản vượt kỳ vọng trên mỗi 100 khoản; các điểm từ năm 2020 đến năm 2022 không đủ tin cậy.
- **F38** (critical, segment 315): The repeated alt text also gives “dưới 0,4 khoản” without the per-100 denominator, making the euro figure look like an absolute count.  
  Proposed fix: Đường tương ứng của euro luôn dưới mức 0,4 khoản vượt kỳ vọng trên mỗi 100 khoản; các điểm từ năm 2020 đến năm 2022 không đủ tin cậy.
- **F39** (major, segment 329): “Độ chính xác thập phân” can imply accuracy against a true value rather than the decimal precision of the recorded amounts. “So sánh việc làm tròn” can likewise imply that the earlier study observed rounding decisions, rather than comparing patterns in the amounts.  
  Proposed fix: After the unchanged BitMEX Research link, use “đã đo mức độ chi tiết theo chữ số thập phân của các số tiền bitcoin, chỉ xét theo đơn vị bitcoin.” Later use “Nghiên cứu trước của chúng tôi so sánh mức độ xuất hiện của các số tiền có giá trị tròn theo đô la và theo bitcoin.”
- **F40** (major, segment 330): “Tách từng loại tiền tệ khỏi các số tiền tròn theo đô la” describes separating currencies from amounts, rather than setting dollar-round amounts aside when measuring the other currencies.  
  Proposed fix: Nghiên cứu này bổ sung một phép kiểm tra như vậy cho giai đoạn 2020 đến 2026, trong đó các số tiền có giá trị tròn theo đô la được để riêng khi đo phần vượt theo các loại tiền tệ khác.
- **F41** (critical, segment 344): “Dải trải của các tỷ giá giả lập” makes the 0.15% estimate sound as though it is compared with exchange rates themselves. The comparison is with the excess estimates obtained using those rates.  
  Proposed fix: Mức 0,15% của nhân dân tệ nằm trong khoảng kết quả tính theo các tỷ giá giả lập tương ứng (ba tỷ giá cho kết quả ít nhất bằng mức này). Mức -0,01% của yên cũng nằm trong khoảng kết quả tương ứng, còn mức -0,09% của bảng Anh thấp hơn kết quả tính theo cả 16 tỷ giá giả lập tương ứng.
- **F42** (major, segment 368): “Người ta đếm bằng loại tiền nào” reads as a question about counting money, not about which currency people use as a unit for expressing value.  
  Proposed fix: Người ta dùng đồng tiền nào làm đơn vị tính giá trị? Đó là câu hỏi về đơn vị hạch toán, một vấn đề cốt lõi của kinh tế học tiền tệ.
- **F43** (major, segment 370): “Việc gộp lô” can mean combining batches rather than combining several transfers in one transaction. “Các thời kỳ của ví” can sound like stages in the life of an individual wallet, rather than periods in the evolution of wallet software.  
  Proposed fix: Use “việc gộp nhiều lượt chuyển vào cùng một giao dịch” for batching and “giữa các giai đoạn phát triển của phần mềm ví” for wallet eras.
- **F44** (major, segment 395): “Không kiểm tra nào có thể thay đổi kết quả nghiên cứu” can mean that no exploratory check can produce different numerical results. The English refers to the formal research outcome, which these checks cannot reclassify.  
  Proposed fix: Replace the clause after the unchanged link with “; không phép kiểm tra nào trong số này có thể thay đổi phân loại kết quả của nghiên cứu.”
- **F45** (major, segment 397): “Bằng chứng được xác thực trong khối Bitcoin” suggests that the proof itself was verified in the block. The source makes the narrower claim that the block attests to its timestamp.  
  Proposed fix: Dấu thời gian của bằng chứng này được neo vào khối Bitcoin 979.624, khoảng ba giờ trước lần chạy xác nhận duy nhất.
- **F46** (major, segment 403): “Như đã đóng băng” leaves it unclear what was frozen and whether the run followed the frozen setup. “Hai làm rõ” also obscures what was recorded.  
  Proposed fix: Lần xác nhận được chạy đúng một lần trên 99% dữ liệu nằm ngoài mẫu khám phá, theo mã và quy tắc đã đóng băng (hai điểm làm rõ về cách diễn đạt được ghi ở trên).

## Could not verify

- The exact base for “the protocol’s quarter” in segment 127 cannot be checked without the protocol. The Vietnamese retains the source’s unspecified one-quarter tolerance.
- The English alt text in segments 334 and 339 does not explicitly say which set of 16 comparison rates the 0.06 maximum refers to. Segments 344 and 351 indicate that it is the euro’s set; the chart itself was not supplied.
- The canonical Vietnamese titles and headings on linked pages were not supplied, so their exact agreement with the translations quoted here could not be checked.
