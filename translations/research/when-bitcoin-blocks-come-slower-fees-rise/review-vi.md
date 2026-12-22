# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `24e307596227644a261462bf256d81f44da4876ecc985747b66ea6e68f92fc67`; 42548 tokens in, 13304 out; about $0.11.

## Verdict

Only after the fixes below. The translation omits the faster-block result from the description, makes several exact percentage comparisons read as thresholds, and blurs the distinction between an unresolved result and evidence against an effect.

## Findings

- **F1** (critical, segment 2): “Tăng khi khối đến chậm hơn” omits the finding that fees fell when blocks came faster. The standalone description also drops the explanation that blocks are batches of transactions, and “Ảnh hưởng … chưa rõ” can presuppose that the two factors had an effect.  
  Proposed fix: Trong giai đoạn 2016–2024, phí trên mỗi đơn vị dung lượng khối của Bitcoin tăng khi các lô giao dịch (gọi là khối) được tạo ra chậm hơn và giảm khi chúng được tạo ra nhanh hơn. Mức biến động lớn nhất là ở phần dung lượng có phí thấp nhất. Chưa xác định được liệu việc khối đầy hay sự hiện diện của các thợ đào lớn có ảnh hưởng hay không.
- **F2** (major, segment 6): “Có những giai đoạn hai tuần tạo ra nhiều khối hơn” makes the periods, rather than Bitcoin, the things that produce blocks. The last sentence also obscures what becomes available each day.  
  Proposed fix: Trong một số giai đoạn hai tuần, Bitcoin tạo ra nhiều khối hơn; trong những giai đoạn khác, Bitcoin tạo ra ít khối hơn. Ít khối hơn nghĩa là mỗi ngày có ít chỗ hơn cho các giao dịch.
- **F3** (major, segment 10): “Các khối chậm hơn” can mean individual blocks were slower rather than less frequent. “Mức phí thấp nhất” can mean the absolute minimum, rather than fees at the low end of the market.  
  Proposed fix: <b>Từ năm 2016 đến năm 2024, khi so sánh các giai đoạn hai tuần, Bitcoin tạo khối chậm hơn thì phí cao hơn, và mức tăng lớn nhất là ở nhóm phí thấp nhất.</b>
- **F4** (critical, segment 14): “Đầu thấp … nằm trên không” does not clearly say that every interval’s lower endpoint is above zero. “Phần đắt nhất” also leaves the second tenth implicit.  
  Proposed fix: <b>Phí ở nhóm thấp tăng nhiều nhất:</b> cao hơn khoảng 79% ở một phần mười dung lượng khối có phí thấp nhất và 16% ở một phần mười có phí cao nhất. Ngay cả cận dưới của mỗi <a href="#evidence">khoảng</a> cũng là số dương.
- **F5** (major, segment 17): “Đầu rẻ … dịch chuyển” is a literal rendering that obscures what may have changed: fees at the low end.  
  Proposed fix: Phần dưới giải thích vì sao phí ở nhóm thấp có thể đã thay đổi nhiều nhất và dữ liệu không thể cho biết những gì.
- **F6** (major, segment 21): “Một dạng” and “đầu rẻ dịch chuyển nhiều nhất” obscure both what was observed and which fees changed most.  
  Proposed fix: Nếu bạn từng thắc mắc vì sao phí Bitcoin thay đổi, đây là một xu hướng quan sát được trong quá khứ, chứ không phải câu trả lời đầy đủ. Trong giai đoạn nghiên cứu từ năm 2016 đến năm 2024, tỷ lệ phí tăng ở những giai đoạn mà các khối được tạo ra chậm hơn so với giai đoạn liền trước, và tỷ lệ phí ở nhóm thấp thay đổi nhiều nhất. Xu hướng này không dự báo mức phí lần tới của bạn. Nó không cho thấy nguyên nhân và không nói lên ý định của bất kỳ thợ đào nào.
- **F7** (critical, segment 25): “Có ít hơn 10% số khối mỗi ngày” can mean fewer than 10% of the daily blocks, not a 10% decrease. “Đầu rẻ” and “đầu đắt” are also opaque in standalone alt text.  
  Proposed fix: Nguồn cung khối và mức phí trên mỗi đơn vị dung lượng khối của Bitcoin: biểu đồ cột cho thấy mức phí cao hơn bao nhiêu trong các giai đoạn hai tuần mà số khối mỗi ngày giảm 10%, từ năm 2016 đến năm 2024. Mỗi cột kèm khoảng ước lượng 95%: nhóm phí thấp +79% (46% đến 104%), mức phí điển hình ở giữa thị trường +36% (21% đến 46%), nhóm phí cao +16% (8% đến 24%).
- **F8** (major, segment 26): “Rẻ nhất 10%” leaves it unclear whether 10% is a share of block space or a difference in price.  
  Proposed fix: 10% dung lượng khối có tỷ lệ phí thấp nhất
- **F9** (major, segment 28): “Đắt nhất 10%” leaves it unclear whether 10% is a share of block space or a difference in price.  
  Proposed fix: 10% dung lượng khối có tỷ lệ phí cao nhất
- **F10** (critical, segment 30): “Có ít hơn 10% số khối mỗi ngày” can mean fewer than 10% of the daily blocks, not a 10% decrease. “Đầu rẻ” and “đầu đắt” are also opaque in standalone alt text.  
  Proposed fix: Nguồn cung khối và mức phí trên mỗi đơn vị dung lượng khối của Bitcoin: biểu đồ cột cho thấy mức phí cao hơn bao nhiêu trong các giai đoạn hai tuần mà số khối mỗi ngày giảm 10%, từ năm 2016 đến năm 2024. Mỗi cột kèm khoảng ước lượng 95%: nhóm phí thấp +79% (46% đến 104%), mức phí điển hình ở giữa thị trường +36% (21% đến 46%), nhóm phí cao +16% (8% đến 24%).
- **F11** (major, segment 31): “Rẻ nhất 10%” leaves it unclear whether 10% is a share of block space or a difference in price.  
  Proposed fix: 10% dung lượng khối có tỷ lệ phí thấp nhất
- **F12** (major, segment 33): “Đắt nhất 10%” leaves it unclear whether 10% is a share of block space or a difference in price.  
  Proposed fix: 10% dung lượng khối có tỷ lệ phí cao nhất
- **F13** (critical, segment 35): “Có ít hơn 10% số khối mỗi ngày so với giai đoạn liền trước” can mean less than 10% of the previous period’s count, rather than a 10% decrease.  
  Proposed fix: <b>Cách đọc:</b> trong các giai đoạn hai tuần mà số khối mỗi ngày giảm 10% so với giai đoạn liền trước, tỷ lệ phí điển hình cao hơn khoảng 36%. Tỷ lệ phí ở nhóm thấp cao hơn khoảng 79%, còn ở nhóm cao thì cao hơn khoảng 16%. Các con số là ước lượng từ mô hình sau khi tính đến biến động giá. Các đường mảnh biểu thị khoảng ước lượng 95%.
- **F14** (major, segment 48): “Đưa ra ít trên mỗi đơn vị chỗ” omits what transactions offer, and “Đầu rẻ dịch chuyển” obscures that it is the fee rate that rose.  
  Proposed fix: Thị trường phí không có một mức giá duy nhất. Một số giao dịch đưa ra mức phí thấp trên mỗi đơn vị dung lượng khối; số khác đưa ra mức phí cao. Tỷ lệ phí ở nhóm thấp tăng mạnh hơn hẳn: cao hơn khoảng 79% khi các khối được tạo ra chậm hơn 10%, so với khoảng 16% ở nhóm phí cao. Tỷ lệ phí ở nhóm thấp là ngưỡng phân định một phần mười dung lượng có phí thấp nhất trong mỗi khối, không phải mức trung bình của phần đó. Chúng tôi lấy giá trị điển hình của ngưỡng này trên các khối.
- **F15** (major, segment 50): “Dạng này” and “tác động đến đầu rẻ” obscure the contrast between the observed pattern and the hypothesis about low fees.  
  Proposed fix: Tuy nhiên, cần thận trọng. Xu hướng này không cho biết liệu cạnh tranh thông thường hay yếu tố khác đang tác động. Nếu thợ đào giữ lại chỗ trong khối, nhóm phí thấp cũng có thể bị ảnh hưởng trước tiên.
- **F16** (critical, segment 54): “Ít hơn 20%” can mean below 20%, not a decrease of 20% on the chart axis.  
  Proposed fix: giảm 20%
- **F17** (critical, segment 55): “Ít hơn 10%” can mean below 10%, not a decrease of 10% on the chart axis.  
  Proposed fix: giảm 10%
- **F18** (critical, segment 57): “Nhiều hơn 20%” can mean above 20%, not an increase of 20% on the chart axis.  
  Proposed fix: tăng 20%
- **F19** (major, segment 67): “Dạng trung bình” does not identify what the orange line shows, and “ngoài rìa … tại rìa” obscures that the three pairs are outside the plotted range and shown at its edge.  
  Proposed fix: Đường màu cam: xu hướng trung bình. 3 cặp nằm ngoài phạm vi hiển thị được vẽ ở mép biểu đồ.
- **F20** (critical, segment 69): “Ít hơn 20%” can mean below 20%, not a decrease of 20% on the chart axis.  
  Proposed fix: giảm 20%
- **F21** (critical, segment 71): “Nhiều hơn 20%” can mean above 20%, not an increase of 20% on the chart axis.  
  Proposed fix: tăng 20%
- **F22** (major, segment 81): “Dạng trung bình” does not identify the orange line as the average pattern.  
  Proposed fix: Đường màu cam: xu hướng trung bình. 3 cặp được vẽ ở mép biểu đồ.
- **F23** (critical, segment 82): “Cao hơn khoảng 36% khi có ít hơn 10% số khối mỗi ngày” can attach the modeled estimate to less than 10% of daily blocks rather than a 10% decrease.  
  Proposed fix: Đường màu cam biểu thị một ước lượng riêng, sau khi tính đến biến động giá: tỷ lệ phí điển hình cao hơn khoảng 36% khi số khối mỗi ngày giảm 10%.
- **F24** (major, segment 87): “Việc chọn ai được vào khối” suggests that people, rather than transactions, are selected for inclusion.  
  Proposed fix: Việc đặt mức phí, việc lựa chọn giao dịch để đưa vào khối và việc giữ lại chỗ đều là những cơ chế có thể xảy ra ở đây; không cơ chế nào được quan sát thấy.
- **F25** (critical, segment 88): “Mức giữa của các năm nghiên cứu” can refer to the middle year rather than the median share of full blocks. “Không phân định được cả hai” can mean the data did not distinguish the two predictions, rather than that neither question was settled.  
  Proposed fix: Tác động có mạnh hơn khi các khối đầy hơn không (tức khi tỷ lệ khối đầy cao hơn trung vị của tỷ lệ này trong giai đoạn nghiên cứu)? Tác động có mạnh hơn khi một vài pool khai thác lớn tìm ra phần lớn các khối không? Dữ liệu không cho phép kết luận về câu hỏi nào trong hai câu hỏi này.
- **F26** (critical, segment 110): “Việc hạn chế sẽ làm phí nhạy hơn” casts the conditional prediction as a future effect without stating the condition. “Phép kiểm định chưa giải quyết được dự đoán đó” obscures that the test result was unresolved.  
  Proposed fix: Không. Nghiên cứu cũng không cho thấy họ không làm vậy. Chúng tôi kiểm định dự đoán sau: nếu thợ đào hạn chế dung lượng khối, phí sẽ nhạy hơn với nhịp tạo khối khi hoạt động khai thác tập trung. Kết quả kiểm định vẫn chưa xác định, và nghiên cứu này không đo lường ý định của bất kỳ ai.
- **F27** (major, segment 112): “Chúng có thể có ít chỗ để phản ứng” sounds as though fees had little physical block space. The limitation is that fee rates near the floor may have had little scope to change.  
  Proposed fix: Tỷ lệ phí ở giữa thị trường phần lớn nằm ở mức sàn (mức thấp nhất thấy được trong dữ liệu), nên có thể khó thay đổi nhiều khi nguồn cung thay đổi.
- **F28** (critical, segment 129): “Bitcoin tạo ra ít hơn 10% số khối mỗi ngày” can mean Bitcoin produced less than 10% of the daily blocks. The estimate is for a 10% decrease in daily block production.  
  Proposed fix: từ năm 2016 đến năm 2024, khi số khối Bitcoin được tạo ra mỗi ngày giảm 10%,
- **F29** (major, segment 130): The formal outcome “unresolved” is rendered as “chưa giải quyết được” rather than the fixed “chưa xác định,” and the repeated “theo kịch bản theo kịch bản” obscures the two distinct concentration scenarios.  
  Proposed fix: H2 chênh lệch theo mức đầy, tính theo tỷ lệ của |độ dốc| -49% (-144% đến +14%): <b>chưa xác định</b>. H3 tương tác với độ tập trung khi HHI tăng một khoảng tứ phân vị, tính theo tỷ lệ của |độ dốc|: kịch bản cận dưới +44% (-13% đến +148%), chưa xác định; kịch bản cận trên +28% (+12% đến +199%), ngược chiều; kết quả chung <b>chưa xác định</b>.
- **F30** (major, segment 132): “Hỗn hợp” reads as a mixture rather than a result with some findings supported and others unresolved. “H3 chưa giải quyết được” does not use the fixed outcome label in the decision rule.  
  Proposed fix: Use “Kết quả không đồng nhất:” for “Hỗn hợp:”; “vẫn chưa xác định” for “vẫn chưa giải quyết được”; and “nếu H3 có kết quả chưa xác định” in the decision rule.
- **F31** (major, segment 133): The passage defines the official classes but calls “unresolved” “chưa giải quyết được,” departing from the glossary and making it harder to match the definition to the status labels.  
  Proposed fix: Các thuật ngữ chúng tôi dùng: “được ủng hộ”, “chưa xác định” và “không được ủng hộ” là các loại kết quả mà giao thức đã quy định trước khi chạy phép kiểm định.
- **F32** (critical, segment 136): “Không giữ lại dữ liệu” can mean data were not retained. The disclosure is that no data were set aside for independent confirmation.  
  Proposed fix: <b>Không phải phép kiểm định mù, không dùng dữ liệu dành riêng để xác nhận:</b>
- **F33** (critical, segment 139): “Rơi khỏi các khối đã xác nhận” suggests that transactions already in confirmed blocks were removed. The proposed mechanism is that lower-fee transactions are not included in those blocks in the first place.  
  Proposed fix: Việc các giao dịch có phí thấp hơn không được đưa vào những khối được xác nhận có thể làm p10 của khối tăng ngay cả khi không ai thay đổi mức phí đưa ra. Vì vậy, cả việc đặt mức phí lẫn việc lựa chọn giao dịch đều là những cơ chế có thể xảy ra.
- **F34** (major, segment 141): “Các tỷ lệ phí được xác nhận” makes fee rates the objects of confirmation. It is the transactions that are confirmed; their fee rates are what may change in composition.  
  Proposed fix: có thể làm thay đổi cơ cấu tỷ lệ phí của các giao dịch được xác nhận hoặc lượng dữ liệu mà một khối chứa được; một số yếu tố chủ yếu tác động đến nhóm phí thấp.
- **F35** (major, segment 143): “H2 chưa giải quyết được” does not use the fixed label for H2’s outcome and reads as though the hypothesis itself could not solve something.  
  Proposed fix: nhưng kết quả của H2 vẫn chưa xác định
- **F36** (major, segment 145): “Chuỗi” is left unexplained at its first use, so a general reader may not know which record the observation counts from.  
  Proposed fix: một quan sát đếm những gì được ghi trên chuỗi (tức chuỗi khối của Bitcoin)
- **F37** (major, segment 148): “Chưa phân định” is a different status label for “Unresolved” from both the glossary and other parts of the translation.  
  Proposed fix: <b>Chưa xác định</b>
- **F38** (major, segment 149): “Chưa phân định” is a different status label for “Unresolved” from both the glossary and other parts of the translation.  
  Proposed fix: Use <b>Chưa xác định</b> in the heading and “kết quả chung vẫn chưa xác định theo quy tắc đã định trước” at the end.
- **F39** (major, segment 185): The decision cell uses “chưa giải quyết được” instead of the fixed “unresolved” label.  
  Proposed fix: <b>chưa xác định</b>
- **F40** (major, segment 186): “Nhất quán” can be read as agreement between the two scenarios rather than compatibility with the restriction prediction. “Chưa giải quyết được” also departs from the outcome label used in the glossary.  
  Proposed fix: Năm loại kết quả loại trừ lẫn nhau cho mỗi kịch bản; kết quả chung chỉ là “phù hợp với dự đoán về việc hạn chế dung lượng” nếu ở cả hai kịch bản, tương tác đủ lớn và cùng chiều với dự đoán đó. Kết quả chỉ là “không được ủng hộ” nếu cả hai đều cho kết quả ngược chiều hoặc không có tương tác đủ lớn; các trường hợp còn lại là “chưa xác định”.
- **F41** (major, segment 187): “Chưa giải quyết được” does not match the fixed outcome label for the lower-bound scenario.  
  Proposed fix: Kịch bản cận dưới: +44% (-13% đến +148%), chưa xác định. Kịch bản cận trên: +28% (+12% đến +199%), ngược chiều.
- **F42** (major, segment 188): The decision cell uses “chưa giải quyết được” instead of the fixed “unresolved” label.  
  Proposed fix: <b>chưa xác định</b>
- **F43** (critical, segment 197): “Độ dốc trung vị 2,9” can mean the median of a set of slopes. The comparison is with the estimated slope for the median fee rate.  
  Proposed fix: Độ dốc 2,9 ứng với tỷ lệ phí trung vị trong nghiên cứu của chúng tôi lớn hơn khoảng đó
- **F44** (critical, segment 198): “Các cặp hai tuần” can make each pair sound two weeks long. “Dự đoán vận hành của việc hạn chế năng lực” also obscures that the study tested a specific prediction of the capacity-restriction hypothesis.  
  Proposed fix: Nghiên cứu này đo mối quan hệ giữa nguồn cung khối và phí ở ba điểm trên thị trường phí, dựa trên các cặp giai đoạn hai tuần đủ điều kiện từ năm 2016 đến năm 2024. Nghiên cứu cũng kiểm định một dự đoán cụ thể của giả thuyết hạn chế dung lượng khối: phản ứng của phí mạnh hơn khi hoạt động khai thác tập trung hơn. Kết quả theo hai kịch bản gán khối vẫn chưa xác định được điều đó.
- **F45** (critical, segment 205): “Ít hơn 10% số khối mỗi ngày” can mean less than 10% of the daily count rather than a 10% decline.  
  Proposed fix: Tỷ lệ phí khi số khối mỗi ngày giảm 10%
- **F46** (critical, segment 215): “Khi có ít hơn 10% số khối mỗi ngày” gives a different comparison from the one used in the formula: a 10% reduction in daily blocks.  
  Proposed fix: Cột cuối diễn giải độ dốc theo cách dùng trong bài: khi số khối mỗi ngày giảm 10%, tỷ lệ phí thay đổi 100 × (0,9<sup>b</sup> − 1) phần trăm.
- **F47** (major, segment 221): “Các giai đoạn hai tuần thực tế chạy cao hơn hẳn và thấp hơn hẳn” makes the periods themselves run above or below the target. The alt text should say that the daily block rate is what varies.  
  Proposed fix: Các quy tắc của Bitcoin đặt mục tiêu duy trì 144 khối (lô giao dịch) mỗi ngày. Đường biểu diễn cho thấy số khối mỗi ngày trong các giai đoạn hai tuần thực tế có lúc cao hơn hẳn, có lúc thấp hơn hẳn mức đó.
- **F48** (major, segment 223): “Các giai đoạn hai tuần thực tế chạy cao hơn hẳn và thấp hơn hẳn” makes the periods themselves run above or below the target. The alt text should say that the daily block rate is what varies.  
  Proposed fix: Các quy tắc của Bitcoin đặt mục tiêu duy trì 144 khối (lô giao dịch) mỗi ngày. Đường biểu diễn cho thấy số khối mỗi ngày trong các giai đoạn hai tuần thực tế có lúc cao hơn hẳn, có lúc thấp hơn hẳn mức đó.
- **F49** (critical, segment 231): “Ít hơn một phần mười số khối mỗi ngày” can mean fewer than one tenth of the usual daily blocks, rather than one tenth fewer.  
  Proposed fix: Tỷ lệ phí cao hơn khoảng một phần ba khi số khối mỗi ngày giảm một phần mười — đó là một mức tăng lớn.
- **F50** (critical, segment 234): “Chênh lệch … vẫn giữ nguyên” claims that the size of the gap stayed the same. The English says the gap persisted across the checks, not that it was unchanged in magnitude.  
  Proposed fix: Chênh lệch giữa nhóm phí thấp và nhóm phí cao vẫn xuất hiện trong từng kiểm tra bổ sung được liệt kê ở mục Các phân tích độ nhạy.
- **F51** (critical, segment 237): “26 cặp hai tuần” can read as 26 pairs that last two weeks each. Two weeks is the length of each period in the pair.  
  Proposed fix: Kiểm tra ngoài mẫu thực sự đầu tiên được lên kế hoạch cho năm 2027 và chưa được thực hiện. Một năm chỉ cho khoảng 26 cặp giai đoạn hai tuần, nên kiểm tra này có thể không cho kết luận dứt khoát.
- **F52** (major, segment 239): “Nếu có gì thì” is an opaque calque of “if anything,” obscuring that the point estimates lean toward a weaker response without settling the matter. The final bold status also departs from the glossary.  
  Proposed fix: Ở cả hai cách đo, các ước lượng đi ngược chiều với dự đoán về việc hạn chế dung lượng: nếu có khác biệt, các ước lượng nghiêng về phía phản ứng yếu hơn khi hoạt động khai thác tập trung hơn. Use <b>chưa xác định</b> for the final status.
- **F53** (critical, segment 240): “Không làm phí tăng nhiều hơn một cách rõ ràng” puts the negation on the fee increase and can read as a negative finding. The intended result is that a greater increase was not clear from the evidence.  
  Proposed fix: Chưa rõ phí Bitcoin có tăng nhiều hơn khi các khối đầy hơn hay không
- **F54** (critical, segment 241): “Không rõ ràng đi cùng với phí cao hơn” can read as a finding of no association rather than uncertainty about the association.  
  Proposed fix: Khối là các lô giao dịch của Bitcoin. Chưa rõ liệu các khối đầy hơn có đi kèm với phí cao hơn hay không.
- **F55** (critical, segment 242): “Phí không tăng nhiều hơn một cách rõ ràng” can read as evidence against a larger rise. Neither question was settled.  
  Proposed fix: Các điểm ước lượng kèm khoảng 95% cho giai đoạn 2016–2024: chưa rõ phí có tăng nhiều hơn khi các khối (lô giao dịch) đầy hơn hoặc khi một vài thợ đào lớn tạo ra phần lớn số khối hay không. Không khoảng nào cho phép kết luận dứt khoát.
- **F56** (critical, segment 248): “Phí không tăng nhiều hơn một cách rõ ràng” can read as evidence against a larger rise. Neither question was settled.  
  Proposed fix: Các điểm ước lượng kèm khoảng 95% cho giai đoạn 2016–2024: chưa rõ phí có tăng nhiều hơn khi các khối (lô giao dịch) đầy hơn hoặc khi một vài thợ đào lớn tạo ra phần lớn số khối hay không. Không khoảng nào cho phép kết luận dứt khoát.
- **F57** (major, segment 254): “Thước đo cao” and “thước đo thấp” do not identify the upper- and lower-bound scenarios, or make clear that the intervals are what lie to the right of or cross zero. “Cùng cho một kết quả” can also suggest numerically identical results.  
  Proposed fix: Với độ tập trung, quy tắc yêu cầu hai cách đo cho kết quả phù hợp với nhau, với tác động đủ lớn và đúng chiều dự đoán. Khoảng ước lượng của kịch bản cận trên nằm hoàn toàn bên phải số không (phản ứng yếu hơn, ngược với dự đoán về việc hạn chế dung lượng), còn khoảng của kịch bản cận dưới cắt qua số không. Vì vậy, câu hỏi này cũng vẫn bỏ ngỏ.
- **F58** (major, segment 274): “Việc chọn ai được vào khối” suggests selection of people. The mechanism concerns which transactions make it into a block.  
  Proposed fix: Việc đặt mức phí, việc lựa chọn giao dịch để đưa vào khối và việc giữ lại chỗ đều là những cơ chế có thể xảy ra ở đây; không cơ chế nào được quan sát thấy.
- **F59** (major, segment 276): “Hạng tử nguồn cung theo năm” can mean annual supply rather than an interaction between supply and year.  
  Proposed fix: Kết quả kiểm định về độ tập trung vẫn chưa xác định. Một kiểm tra bổ sung có thêm số hạng tương tác giữa nguồn cung và năm (không loại bỏ được các tác động theo thời gian) cho kết quả theo hướng ngược với dự đoán về việc hạn chế dung lượng khối.
- **F60** (major, segment 312): “H2, H3 chưa giải quyết được” does not match the fixed outcome label for the two hypotheses.  
  Proposed fix: Đã xong (13 tháng 12 năm 2026): H1 và H1b được ủng hộ; kết quả của H2 và H3 chưa xác định.

## Could not verify

- The rendered charts were not supplied, so I could not check how the labels appear on the axes or whether any text is clipped.
- The linked pages were not supplied, so I could not verify whether any descriptive link text is an official page title or whether cross-page section references match their destination headings exactly.
