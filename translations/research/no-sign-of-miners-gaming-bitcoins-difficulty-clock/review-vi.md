# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `71d37dc359f52a032ccdf3bd7c5f45e1e2a09e12848b0d008b839408129b5c11`; 28886 tokens in, 9143 out; about $0.07.

## Verdict

Only after the fixes below. The Vietnamese title and description misidentify parts of the mechanism, one passage makes the two-hour limit ambiguous, and several passages blur the distinction between a measured shift, a practically meaningful effect, and evidence of manipulation.

## Findings

- **F1** (major, segment 1): “Độ khó của Bitcoin” makes difficulty itself the source of the incentive, rather than the difficulty reset. “Chưa thấy họ hành động” also drops the distinction between seeing no sign of an action and not seeing the action itself.  
  Proposed fix: Cơ chế điều chỉnh độ khó của Bitcoin tạo động cơ để thợ đào can thiệp. Không có dấu hiệu họ làm vậy
- **F2** (major, segment 2): “Ghi thời gian muộn” can mean delaying the act of recording, and “để lần điều chỉnh độ khó sau dễ hơn” makes the adjustment itself easier rather than the mining that follows it.  
  Proposed fix: Từ năm 2009 đến năm 2026, không có bằng chứng cho thấy thợ đào Bitcoin giảm nhịp khai thác hay dịch dấu thời gian để việc khai thác dễ hơn sau lần điều chỉnh độ khó kế tiếp; không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (critical, segment 11): “Không có sự chậm lại đáng kể” can be read as a claim about statistical significance. “Meaningful” here refers to the pre-set threshold for practical importance.  
  Proposed fix: <b>Các khối không chậm lại đến mức có ý nghĩa thực tiễn trước lần điều chỉnh độ khó:</b>
- **F4** (critical, segment 12): “Thời điểm mà chúng tôi ước tính lẽ ra nó được ghi” refers to when the timestamp would have been recorded. The 74 seconds compare timestamp values, not the times at which they were written.  
  Proposed fix: Dấu thời gian cuối cùng của chu kỳ, tính trung bình, muộn hơn 74 giây so với giá trị ước tính nếu không có sự dịch chuyển, tức khoảng một phần tám ngưỡng 600 giây.
- **F5** (critical, segment 26): “Muộn hơn hai giờ” can mean more than two hours late. The English says that a shift of two hours would still be allowed, not that shifts exceeding two hours would be allowed.  
  Proposed fix: Việc dịch dấu thời gian của một khối thêm đúng hai giờ vẫn được phép theo quy tắc thông thường.
- **F6** (major, segment 42): “Kết quả của một phép kiểm tra được xếp loại là ‘bị loại trừ’” makes the result itself sound like what was excluded. “Ruled out” is the classification the test returns for the specified effect.  
  Proposed fix: Phép kiểm tra cho kết quả "bị loại trừ" khi toàn bộ khoảng 95% nằm về bên trái đường đứt nét.
- **F7** (critical, segment 62): “Không có sự chậm lại đáng kể” can be read as no statistically significant slowdown. The heading is about ruling out a slowdown large enough to matter in practice.  
  Proposed fix: Các khối không chậm lại đến mức có ý nghĩa thực tiễn trước lần điều chỉnh độ khó
- **F8** (critical, segment 65): “Không có sự chậm lại đáng kể” does not distinguish the pre-set practical threshold from statistical significance.  
  Proposed fix: Các khối không chậm lại đến mức có ý nghĩa thực tiễn trước lần điều chỉnh độ khó
- **F9** (major, segment 79): “Tính đến việc sức mạnh tính toán tăng lên” presents growth in computing power as a fact. The fitted line allows for the possibility of growth; this sentence does not establish that growth occurred.  
  Proposed fix: (đường này tính đến khả năng sức mạnh tính toán tăng trong chu kỳ)
- **F10** (major, segment 84): “Một cú đẩy nhỏ vào đồng hồ” reads like a physical or deliberate action on a clock. The heading introduces a small measured shift in the timestamp, whose cause is unknown.  
  Proposed fix: Dấu thời gian cuối dịch nhẹ về phía muộn hơn
- **F11** (critical, segment 86): “Không qua kiểm định thống kê” can be read as failing a statistical test. These descriptive figures were not tested at all.  
  Proposed fix: Các con số này mô tả dữ liệu, nhưng chúng tôi không kiểm định chúng; các thời kỳ cũng chỉ tương ứng gần đúng với những năm nêu trên.
- **F12** (major, segment 128): “Bằng chứng chống lại sự phối hợp” can read as opposition to the practice of coordination. The results are evidence against the hypothesis that meaningful, systematic coordination occurred.  
  Proposed fix: Các kết quả là bằng chứng đi ngược lại giả thuyết rằng có sự phối hợp có hệ thống quanh đồng hồ độ khó ở mức có ý nghĩa thực tiễn.
- **F13** (major, segment 139): “Chọn thời điểm tạo khối hoặc ghi dấu thời gian” can mean choosing when to record a timestamp, rather than choosing the time value recorded in the block.  
  Proposed fix: Quanh mỗi lần điều chỉnh độ khó hai tuần một lần, liệu từng pool khai thác có chọn thời điểm tạo khối hoặc giá trị dấu thời gian theo những cách mà mức trung bình toàn mạng không cho thấy?
- **F14** (critical, segment 140): “Về phía sau” is ambiguous and can indicate a backward shift. The observed shift is toward a later timestamp.  
  Proposed fix: Điều gì làm dấu thời gian cuối của chu kỳ dịch nhẹ về phía muộn hơn: phần mềm khai thác, đồng hồ của pool hay một yếu tố khác?
- **F15** (major, segment 142): “Tận dụng quy tắc đó để thu lợi” broadens the finding to benefiting from the rule, including through ordinary use. “Bent it their way” is about altering how the rule works to their advantage.  
  Proposed fix: Xét trên mức trung bình, nghiên cứu này không thấy dấu hiệu nào cho thấy thợ đào đã tác động vào cách quy tắc vận hành để có lợi cho mình ở mức có ý nghĩa kinh tế.
- **F16** (critical, segment 147): “Không thấy mức đẩy trung bình nào có ý nghĩa” can be read as saying that no statistically significant shift was found. The measured average shift was below the practical threshold, but its confirmation interval excluded zero.  
  Proposed fix: Chúng tôi xem xét hành vi thông thường trong suốt lịch sử Bitcoin và không thấy mức dịch dấu thời gian trung bình nào đủ lớn để có ý nghĩa thực tiễn.
- **F17** (critical, segment 168): “Không điều chỉnh tỷ lệ” can mean keeping the ratio unchanged while still applying it. The comparison quantity in D2 is unscaled: the ratio is not applied to it.  
  Proposed fix: D2 = S trừ đi giá trị trung bình của cùng đại lượng, tính trên các khối 1 đến h−2 của chu kỳ mà không áp dụng hệ số tỷ lệ.
- **F18** (critical, segment 168): “Cả hai sẽ được đọc là bị loại trừ” can sound like a forthcoming formal classification. “Would read” is conditional: this is what the exploration figures would yield under the same rules, not a second confirmation.  
  Proposed fix: Khám phá: H1 −0,0080, H2 −48 giây; nếu áp dụng cùng quy tắc phân loại, cả hai sẽ cho kết quả "bị loại trừ".
- **F19** (major, segment 170): “Bằng chứng chống lại tác động trung bình” sounds like opposition to the effect. The protocol treats the data as evidence against the specified average effect, not merely as an absence of detection.  
  Proposed fix: Theo giao thức, đây là bằng chứng đi ngược lại giả thuyết về tác động trung bình đã nêu, chứ không chỉ là "chưa phát hiện được tác động", vì mỗi phép kiểm tra có thể phát hiện các tác động nhỏ hơn nhiều so với mức đó.
- **F20** (major, segment 178): “Làm rõ giới hạn áp dụng” limits “qualifies” to clarifying where a finding applies. Later evidence can also qualify a finding by requiring additional caveats without changing its scope.  
  Proposed fix: Trạng thái chỉ thay đổi khi bằng chứng sau này tái lập một phát hiện, cho thấy cần bổ sung điều kiện hoặc lưu ý khi diễn giải phát hiện đó, hoặc mâu thuẫn với phát hiện đó; báo cáo này không bao giờ được viết lại.
- **F21** (major, segment 181): “Bằng chứng chống lại các tác động” obscures the distinction between evidence against the hypothesized effects and opposition to those effects.  
  Proposed fix: (bằng chứng đi ngược lại giả thuyết về các tác động trung bình có ý nghĩa về mặt kinh tế đã nêu).
- **F22** (major, segment 185): “Đã kiểm tra, trước khi xem” can make readers think the tests were run before the data were examined. The English heading is elliptical; the chronology below makes clear that the tests were set before the confirmation results were examined.  
  Proposed fix: Các phép kiểm tra được định trước khi xem kết quả trên dữ liệu xác nhận
- **F23** (major, segment 186): “Được xử lý theo quy trình rút gọn” says a shortened procedure was used. “Fast-tracked” says the question was expedited, without saying that any steps were dropped.  
  Proposed fix: Câu hỏi được đưa vào hồ sơ ngày 14 tháng 12 năm 2026 và được ưu tiên xử lý nhanh. Theo thứ tự (mọi giờ đều theo UTC):
- **F24** (major, segment 245): “Được ghi ngày sớm hơn” suggests a comparison of calendar dates. The proposed rule limits the difference between two block timestamps.  
  Proposed fix: giới hạn mức chênh lệch cho phép khi dấu thời gian của khối đầu tiên trong một chu kỳ sớm hơn dấu thời gian của khối cuối cùng trong chu kỳ trước
- **F25** (major, segment 271): “Các bài kiểm thử tổng hợp” can mean aggregate or combined tests. “Synthetic tests” refers to tests using constructed inputs, not a combination of test results.  
  Proposed fix: các bài kiểm thử dùng dữ liệu giả lập
- **F26** (major, segment 291): “Lợi ích kinh tế mà quy tắc này tạo ra cho thợ đào nếu họ cùng giảm nhịp khai thác” narrows the revision-log entry to the benefit of collective slowdown. The English refers to the incentive more generally; the new opening also describes the timestamp lever and the private cost of switching off.  
  Proposed fix: phần mở đầu mới giải thích động cơ khiến thợ đào có thể muốn can thiệp

## Could not verify

- Live-page rendering, linked materials, and any content not included in the supplied segments.
