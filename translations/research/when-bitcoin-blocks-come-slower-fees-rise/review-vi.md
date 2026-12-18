# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `33e1ca2690b1f804ae276502d9bec48bc898b05b0f757ed01698d3f0ae733779`; 28405 tokens in, 11041 out; about $0.08.

## Verdict

Only after the fixes below. The Vietnamese needs to distinguish the concentration scenarios from statistical interval bounds, preserve the limits on what the tests establish, and clarify several labels and disclosures before it is published as a labelled translation.

## Findings

- **F1** (major, segment 2): In “giảm khi nhanh hơn, nhiều nhất ở đầu rẻ,” the final phrase can read as qualifying only the decrease. The English describes the strongest response overall, at the low-fee end.  
  Proposed fix: Từ năm 2016 đến năm 2024, tỷ lệ phí Bitcoin tăng khi các khối xuất hiện chậm hơn và giảm khi chúng xuất hiện nhanh hơn. Tỷ lệ phí thay đổi nhiều nhất ở phân khúc phí thấp. Vai trò của mức độ đầy của khối và độ tập trung của các pool khai thác vẫn chưa được xác định.
- **F2** (major, segment 32): “Khối nhanh hơn” describes the blocks themselves as faster. The chart is about how fast new blocks arrive.  
  Proposed fix: Khối xuất hiện nhanh hơn, phí thấp hơn
- **F3** (major, segment 36): “Khối chậm hơn” does not identify the arrival rate as the quantity changing on the chart.  
  Proposed fix: Khối xuất hiện chậm hơn
- **F4** (major, segment 37): “Khối nhanh hơn” does not identify the arrival rate as the quantity changing on the chart.  
  Proposed fix: Khối xuất hiện nhanh hơn
- **F5** (major, segment 42): “Khối chậm hơn” does not identify the arrival rate as the quantity changing on the chart.  
  Proposed fix: Khối xuất hiện chậm hơn
- **F6** (major, segment 43): “Khối nhanh hơn” does not identify the arrival rate as the quantity changing on the chart.  
  Proposed fix: Khối xuất hiện nhanh hơn
- **F7** (major, segment 66): “Cùng một mô hình tổng quát” says the two mechanisms can produce the same model. The English says they can produce the same broad pattern in the data.  
  Proposed fix: Cạnh tranh thông thường và việc thợ đào cố ý hạn chế không gian khối có thể tạo ra cùng một dạng biến động xét trên tổng thể.
- **F8** (critical, segment 68): “Nếu có khác biệt thì phản ứng yếu hơn” asserts which way any real difference would go. “If anything” only describes the tendency of the estimates; a stronger response is not ruled out.  
  Proposed fix: Với cả hai cách đo, các ước lượng đều đi ngược chiều dự đoán của giả thuyết hạn chế không gian khối: chúng nghiêng về khả năng phản ứng yếu hơn khi hoạt động khai thác tập trung hơn.
- **F9** (major, segment 72): In a chart with 95% intervals, “quá nhỏ để đáng kể” can be read as a claim about statistical significance. The shaded zone marks a threshold for economic importance.  
  Proposed fix: quá nhỏ để có ý nghĩa về mặt kinh tế (±25%)
- **F10** (major, segment 78): In a chart with 95% intervals, “quá nhỏ để đáng kể” can be read as a claim about statistical significance. The shaded zone marks a threshold for economic importance.  
  Proposed fix: quá nhỏ để có ý nghĩa về mặt kinh tế (±25%)
- **F11** (major, segment 83): “Mức chúng tôi cho là quá nhỏ để đáng kể” leaves the substantive criterion unclear in a paragraph about whether intervals cross zero. The shaded zone is not a statistical-significance threshold.  
  Proposed fix: Vùng tô bóng, từ −25% đến +25%, biểu thị những thay đổi mà chúng tôi đánh giá là quá nhỏ để có ý nghĩa về mặt kinh tế.
- **F12** (critical, segment 85): “Không thể chứng minh” says the study cannot prove that pools never withhold space. The English makes the stronger limitation that the study cannot show this at all.  
  Proposed fix: Nghiên cứu này không cho thấy rằng các pool không bao giờ giữ lại không gian khối; nếu chỉ một pool làm vậy, điều đó cũng không nhất thiết thể hiện trong các số liệu tổng hợp này.
- **F13** (major, segment 104): “Mức sàn giới hạn mức phí có thể giảm” does not clearly convey the condition that the floor is binding: fees are already at the floor and cannot fall further.  
  Proposed fix: Khi phí đã chạm sàn và không thể giảm thêm, bao nhiêu không gian khối không được sử dụng, và ai trả phí cao hơn mức sàn?
- **F14** (major, segment 107): “Sau một thời gian các khối đến chậm” can mean after the slowdown has ended. “Hãy chuẩn bị” also turns an expectation about the fee into an instruction to prepare.  
  Proposed fix: Nếu bạn gửi bitcoin vào lúc các khối gần đây xuất hiện chậm, mức phí dự kiến sẽ cao hơn, nhất là nếu bạn thường trả mức tối thiểu.
- **F15** (critical, segment 114): “Phép kiểm định dự đoán rằng … chưa giải quyết được” can read as though the test itself predicts the effect. The stronger response under concentration is the prediction being tested, and the test left it unresolved.  
  Proposed fix: Chúng tôi đã kiểm định dự đoán rằng việc hạn chế không gian khối sẽ khiến phí nhạy hơn khi hoạt động khai thác tập trung. Phép kiểm định không xác định được liệu dự đoán đó có đúng hay không, và nghiên cứu này không đo lường ý định của bất kỳ ai.
- **F16** (major, segment 120): “Phiên bản này được giữ nguyên” can promise that the current version will never be edited. The English promises to retain this version when the new one is published; it is the test that will not change.  
  Proposed fix: Một phép kiểm định trên các chu kỳ của năm 2027, với trình chạy riêng và các quy tắc được đặt ra trước khi xem dữ liệu của các chu kỳ đó, sẽ được công bố dưới dạng một phiên bản mới có ghi ngày. Phiên bản hiện tại vẫn được lưu lại.
- **F17** (major, segment 130): “Kèm thông báo” can imply that correction notices are attached to the weekly email and sent only in weeks with a new publication. The English promises notice of corrections in addition to the weekly schedule.  
  Proposed fix: Mỗi tuần một email, chỉ gửi vào những tuần có ấn phẩm mới. Ngoài ra, chúng tôi gửi thông báo về mọi đính chính.
- **F18** (critical, segment 135): “Cận dưới +44% … cận trên +28%” makes the two point estimates look like numerical bounds on the same effect. They are estimates from two different assignments of unidentified blocks, each with its own interval.  
  Proposed fix: H3 tương tác của độ tập trung (thay đổi của độ dốc khi HHI tăng một khoảng tứ phân vị), tính theo tỷ lệ so với |độ dốc|: theo kịch bản cận dưới, +44% (-13% đến +148%), chưa giải quyết được; theo kịch bản cận trên, +28% (+12% đến +199%), ngược chiều dự đoán; kết quả chung là <b>chưa giải quyết được</b>.
- **F19** (major, segment 137): “H2 và H1b quy định những điểm có thể nêu kèm” makes the hypotheses sound like additional reporting rules. The pre-set rule governs how the results of H2 and H1b qualify the conclusion. “Điểm giới hạn” then makes the supported low-fee result sound like a limitation.  
  Proposed fix: Theo quy tắc diễn giải đã đặt ra từ trước (nếu H3 chưa giải quyết được thì chỉ xét mối quan hệ và mức đầy; kết quả H2 và H1b xác định cách giới hạn hoặc bổ sung kết luận), câu về mức đầy được bỏ vì H2 không được ủng hộ. Kết luận nêu mối quan hệ và bổ sung kết quả đã định trước, được ủng hộ, rằng phản ứng mạnh hơn ở phân khúc phí thấp (H1b).
- **F20** (major, segment 140): “Phép chia mức đầy cố định” obscures that the split is a fixed division into groups by fullness. “Chênh lệch giữa phân khúc phí thấp và phí cao” can be read as the difference in fee levels, rather than the difference in their estimated responses.  
  Proposed fix: Những nội dung mới trong lần chạy này gồm các khoảng bootstrap, cách chia nhóm theo mức đầy đã ấn định, các khoảng ước lượng cho chênh lệch độ dốc giữa phân khúc phí thấp và phân khúc phí cao và cho chênh lệch tương đối theo mức đầy, cùng các phân tích độ nhạy.
- **F21** (major, segment 143): “Trên một cơ sở thấp hơn” is unclear immediately after a reference to the log scale: it can suggest a different logarithm base. The English means a larger percentage change from a lower starting fee rate.  
  Proposed fix: H1b so sánh p10 với p90 trên cùng thang log và cùng các cặp, nên có thể so sánh các độ dốc theo tỷ lệ. Mức thay đổi tính theo phần trăm lớn hơn, nếu xuất phát từ tỷ lệ phí thấp hơn, không nhất thiết tương ứng với mức thay đổi lớn hơn tính bằng sat/vB hay với mức thay đổi lớn hơn về tổng phí.
- **F22** (critical, segment 144): “Tăng cường đáng kể” can be read as statistically significant strengthening. The one-sided rule concerns strengthening of the fee response by an economically meaningful amount.  
  Proposed fix: Quy tắc của H2 là một phía: chỉ xét liệu phản ứng của phí có mạnh lên đủ mức để có ý nghĩa về mặt kinh tế khi các khối đầy hơn hay không.
- **F23** (major, segment 149): “Lặp lại phát hiện” can mean restating it, rather than replicating the result with later evidence. “Làm rõ phạm vi hoặc mức độ chắc chắn” can mean simply clarifying the wording, rather than qualifying the finding.  
  Proposed fix: Trạng thái chỉ thay đổi khi bằng chứng về sau tái lập được phát hiện, cho thấy cần giới hạn hoặc bổ sung điều kiện cho phát hiện, hoặc mâu thuẫn với phát hiện; báo cáo này không bao giờ bị viết lại.
- **F24** (critical, segment 153): “Cận dưới +44% … cận trên +28%” can be read as endpoints of one interval or effect. These are separate estimates from the two assignment scenarios.  
  Proposed fix: Thay đổi của độ dốc khi độ tập trung tăng một khoảng tứ phân vị, tính theo tỷ lệ so với độ dốc: theo kịch bản cận dưới, +44% (-13% đến +148%); theo kịch bản cận trên, +28% (+12% đến +199%, ngược chiều dự đoán của giả thuyết hạn chế không gian khối). Theo quy tắc đã đặt ra từ trước, kết quả chung là chưa giải quyết được.
- **F25** (critical, segment 167): “Cả hai ước lượng tương tác đều theo chiều hạn chế và đáng kể” recasts a rule based on the two scenario classifications as a rule about the point estimates. “Đáng kể” also risks substituting statistical significance for economic materiality.  
  Proposed fix: H3: thay đổi của độ dốc khi HHI tăng một khoảng tứ phân vị, tính theo tỷ lệ so với |độ dốc|, cho từng kịch bản cận của độ tập trung (giá trị âm là chiều dự đoán của giả thuyết hạn chế không gian khối). Mỗi kịch bản có năm loại kết quả loại trừ lẫn nhau. Kết quả chung chỉ được xếp là "phù hợp" nếu cả hai kịch bản đều được xếp vào loại có tương tác đủ lớn về mặt kinh tế và cùng chiều dự đoán; chỉ xếp là "không được ủng hộ" nếu cả hai đều thuộc diện ngược chiều hoặc không có tương tác đủ lớn về mặt kinh tế; các trường hợp còn lại là chưa giải quyết được.
- **F26** (critical, segment 168): “Cận dưới +44% … Cận trên +28%” labels the numbers as if they were bounds on the same estimate. Each is a point estimate for a different assignment scenario.  
  Proposed fix: Kịch bản cận dưới: +44% (-13% đến +148%), chưa giải quyết được. Kịch bản cận trên: +28% (+12% đến +199%), ngược chiều dự đoán.
- **F27** (critical, segment 172): “Độ tập trung -6% đến +93% (cận dưới), +9% đến +47% (cận trên)” reads as intervals for concentration itself. They are intervals for the concentration interaction under two assignments.  
  Proposed fix: tương tác với độ tập trung: -6% đến +93% theo kịch bản cận dưới, +9% đến +47% theo kịch bản cận trên; khi tính các khoảng này, độ dốc ở mẫu số được coi là cố định.
- **F28** (critical, segment 173): “Không có khác biệt đáng kể” can mean no statistically significant difference. The quoted class is defined by economic materiality, not by significance or proof of no difference.  
  Proposed fix: loại kết quả "không có khác biệt đủ lớn để có ý nghĩa về mặt kinh tế"
- **F29** (critical, segment 174): “Cận dưới +102% … cận trên +31%” can be read as bounds on one effect. These are separate interaction estimates under the two assignment scenarios.  
  Proposed fix: <b>Độ tập trung sau khi điều chỉnh theo thời kỳ</b> (thêm nguồn cung × năm đã căn giữa, vì độ tập trung tăng theo thời gian): theo kịch bản cận dưới, +102% (+16% đến +293%); theo kịch bản cận trên, +31% (+8% đến +198%).
- **F30** (critical, segment 175): “Độ tập trung (cả hai cận) +17% đến +119%” makes the range look like a change in mining concentration. It is a range of concentration-interaction estimates across the sensitivity runs.  
  Proposed fix: tương tác với độ tập trung (xét cả hai kịch bản cận) +17% đến +119%.
- **F31** (critical, segment 176): “Không cho biết được nhiều” suggests the interaction estimates provide some usable information. The English says they are uninformative here.  
  Proposed fix: Các ước lượng tương tác ở đây không cung cấp thông tin hữu ích (độ tập trung gần như không đổi).
- **F32** (major, segment 193): “Kiểm tra nghiên cứu trước đó” sounds like checking a single earlier study. This audit-trail entry refers to checking the prior literature in two stages.  
  Proposed fix: Đối chiếu với các nghiên cứu trước đây: giai đoạn A khi bắt đầu nghiên cứu, giai đoạn B về việc hạn chế không gian khối trước khi đóng băng giao thức.
- **F33** (critical, segment 195): “Mọi khối đến 979.892” does not identify 979.892 as a block height and may be read as a count of blocks collected.  
  Proposed fix: Thống kê theo từng khối được thu thập trên nút của chính chúng tôi bằng mã thu thập đã đóng băng (mọi khối cho đến chiều cao khối 979.892).

## Could not verify

- Segment 90: the English does not explicitly identify both quantities referred to by “both.” The Vietnamese leaves the same referent unspecified.
- Segment 167: the English does not specify unambiguously whether one opposite-direction classification and one no-material-interaction classification together qualify as “not supported.” The fix preserves that ambiguity rather than choosing a rule.
- The supplied text does not establish whether the link wording in segments 124, 212 and 213 is a formal title or a descriptive label, or whether the guide named in segment 231 has a formal title. That distinction determines whether the glossary's English-title-plus-bracketed-translation rule applies.
