# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b3f716fec72a878343d7cd514169c2eb7be91b60fff10a75ec524e25cba73d9f`; 29617 tokens in, 8511 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to preserve the historical scope of the headline, distinguish fee rates from total fees, and describe the uncertainty intervals and their reference quantities without adding statistical claims.

## Findings

- **F1** (critical, segment 1): “Khi khối bitcoin đến chậm hơn, phí cao hơn” reads as a general rule. The English headline reports what happened in the period studied.  
  Proposed fix: Trong giai đoạn nghiên cứu, phí cao hơn khi các khối bitcoin đến chậm hơn
- **F2** (critical, segment 4): “Khi khối bitcoin đến chậm hơn, phí cao hơn” again loses the historical scope of “came” and “were.”  
  Proposed fix: Trong giai đoạn nghiên cứu, phí cao hơn khi các khối bitcoin đến chậm hơn
- **F3** (critical, segment 54): “Khoảng tin cậy 95%” labels the ranges as confidence intervals. The English says only “95% intervals” and explains these ranges in terms of resampling the observed history.  
  Proposed fix: Replace “khoảng tin cậy 95%” with “các khoảng ước lượng 95%”.
- **F4** (critical, segment 58): “Khoảng tin cậy 95%” adds the confidence-interval label that the English leaves unstated.  
  Proposed fix: Replace “khoảng tin cậy 95%” with “các khoảng ước lượng 95%”.
- **F5** (critical, segment 71): “Khoảng tin cậy 95%” labels the plotted ranges as confidence intervals, whereas the English calls them “95% intervals.”  
  Proposed fix: Replace “khoảng tin cậy 95%” with “các khoảng ước lượng 95%”.
- **F6** (critical, segment 77): “Khoảng tin cậy 95%” again adds a statistical label absent from the English.  
  Proposed fix: Replace “khoảng tin cậy 95%” with “các khoảng ước lượng 95%”.
- **F7** (critical, segment 83): “Phản ứng của phí thông thường” can mean the response of ordinary fees. “Usual” modifies the response, which is the benchmark for the plotted changes.  
  Proposed fix: <b>Cách đọc:</b> mỗi chấm cho biết mức thay đổi so với phản ứng thường thấy của phí, kèm khoảng ước lượng tương ứng.
- **F8** (critical, segment 85): “Nó không cho thấy” says the analysis did not show that pools never hold back space. “It cannot show” states a limit on what the analysis can establish.  
  Proposed fix: Phân tích này không thể cho thấy rằng các pool không bao giờ giữ lại không gian khối; nếu chỉ một pool làm vậy, điều đó cũng không nhất thiết thể hiện trong các số liệu tổng hợp này.
- **F9** (major, segment 91): “Để mô tả phần bất định đó” says the scenarios describe the uncertainty. “We bound that uncertainty” says what the two scenarios are used to delimit, without claiming they bound true concentration.  
  Proposed fix: Thay vì đoán, chúng tôi dùng hai kịch bản gán khối, cận dưới và cận trên, để xác định phạm vi bất định do thiếu nhãn.
- **F10** (major, segment 95): “Thợ đào hoặc pool ... đánh vào các giao dịch rẻ nhất trước” can read as miners or pools targeting those transactions. The English describes which transactions would be affected first as a consequence of withholding space.  
  Proposed fix: Việc thợ đào hoặc pool giữ lại không gian khối cũng có thể làm phí tăng và ảnh hưởng trước tiên đến các giao dịch có tỷ lệ phí thấp nhất.
- **F11** (major, segment 98): “Mức độ chặt của thị trường” can suggest strict rules rather than scarce block space relative to demand. The English refers to the latter.  
  Proposed fix: Với những ai đang xem xét khả năng xử lý giao dịch của Bitcoin, đây là một thước đo mức độ eo hẹp của nguồn cung không gian khối so với nhu cầu trong những năm này: ngay cả những thay đổi nhỏ về nguồn cung cũng có tác động lớn.
- **F12** (critical, segment 104): “Không thể giảm thêm” makes further fee reductions sound impossible. The English asks about periods when the fee floor is binding; the study describes that floor as the lowest level wallets commonly pay, not an absolute minimum.  
  Proposed fix: Khi phí chạm mức sàn và mức sàn hạn chế khả năng giảm thêm, bao nhiêu không gian khối không được sử dụng, và ai trả cao hơn mức sàn?
- **F13** (critical, segment 107): “Mức phí” can mean the total fee rather than the fee rate. “Gần đây” can also refer to the present, whereas “had been coming slowly” refers to the preceding pace at the time of the historical observations.  
  Proposed fix: Trong những năm được nghiên cứu, tỷ lệ phí cao hơn khi nhịp tạo khối trước đó chậm, với mức tăng lớn nhất ở nhóm giao dịch có tỷ lệ phí thấp nhất.
- **F14** (critical, segment 146): “Không phải khoảng lấy mẫu tổng thể” can read as a statement about sampling intervals or sampling the entire population. The limitation is that the reported ranges do not represent uncertainty from sampling a population.  
  Proposed fix: Mọi chu kỳ đủ điều kiện đều được đưa vào, nên các khoảng này không phản ánh độ bất định do lấy mẫu từ một tổng thể.
- **F15** (critical, segment 152): “Độ dốc trung vị” can mean the median of several slope estimates. Here the denominator is the slope for the median fee rate, as specified in the methods.  
  Proposed fix: Độ dốc của nhóm chu kỳ đầy hơn trừ độ dốc của nhóm chu kỳ ít đầy hơn, tính theo tỷ lệ so với độ dốc ứng với tỷ lệ phí trung vị: -49% (-144% đến +14%).
- **F16** (critical, segment 153): “Cận dưới +44%” and “cận trên +28%” can be read as the endpoints of one interval. The numbers are estimates from two different concentration assignment scenarios, each with its own interval.  
  Proposed fix: Thay đổi của độ dốc khi độ tập trung tăng một khoảng tứ phân vị, tính theo tỷ lệ so với độ dốc: theo kịch bản cận dưới, +44% (-13% đến +148%); theo kịch bản cận trên, +28% (+12% đến +199%, ngược chiều với dự đoán của giả thuyết hạn chế không gian khối). Kết quả chung vẫn chưa phân định theo quy tắc đã định trước.
- **F17** (major, segment 161): “Bị mâu thuẫn” leaves it unclear what is contradicted. The threshold specifies when the result contradicts the hypothesis, not when the result is internally inconsistent.  
  Proposed fix: Giả thuyết được ủng hộ nếu cận trên &lt; 0; kết quả mâu thuẫn với giả thuyết nếu cận dưới &gt; 0.
- **F18** (critical, segment 172): “Các khoảng độ tập trung” can be read as intervals for concentration itself. The fixed-denominator caveat applies to the intervals for the estimated interaction with concentration.  
  Proposed fix: Các khoảng ước lượng cho tương tác với độ tập trung được tính với giả định độ dốc ở mẫu số là cố định.
- **F19** (critical, segment 182): “Các thẻ bị gắn nhầm” suggests accidental mislabelling only. “Mislabelled tags” includes incorrect labels whether accidental or deliberate. “Dưới cùng một quyền kiểm soát” also obscures that the same party may control multiple pools.  
  Proposed fix: Không kịch bản nào xử lý được trường hợp nhãn bị gán sai hoặc nhiều pool do cùng một bên kiểm soát.
- **F20** (major, segment 235): “Mức phí dự kiến sẽ cao hơn” turns the quoted advice to the reader into an impersonal forecast. “Đánh giá bên ngoài” also drops the distinction between an audit and a general assessment.  
  Proposed fix: &quot;Điều này có ý nghĩa gì với bạn&quot; nay mô tả mối liên hệ quan sát được trong những năm nghiên cứu, chứ không đưa ra dự báo: &quot;hãy dự tính mình sẽ trả nhiều hơn&quot; là cách nói quá mạnh về một mối liên hệ trong quá khứ. <span class="muted">Lý do: Cách diễn đạt dựa trên bằng chứng: mọi đoạn văn ngắn trích từ một nghiên cứu đều giữ nguyên các giới hạn của nghiên cứu đó (một cuộc kiểm toán bên ngoài đối với trang web, ngày 18 tháng 12 năm 2026).</span>
- **F21** (critical, segment 239): The quoted wording “khối đến chậm hơn, phí cao hơn” still reads as a general rule, obscuring the very change this revision-log entry documents.  
  Proposed fix: Tiêu đề nay nói điều đã xảy ra trong những năm được nghiên cứu (&quot;trong giai đoạn nghiên cứu, phí cao hơn khi các khối bitcoin đến chậm hơn&quot;) thay vì nêu một quy tắc chung.
- **F22** (major, segment 244): “Không ... dấu hiệu ... nào thay đổi” can refer to signals or indicators in the findings. “Mark” here means a plotted mark in the chart; the log is saying the graphics representing the data did not change.  
  Proposed fix: Không có con số, dấu biểu diễn dữ liệu hay phát hiện nào thay đổi, và mọi đầu ra đều được dựng lại giống hệt từng byte.

## Could not verify

- The chart images were not supplied, so I could not check text embedded in the images or verify the rendered axes and plotted marks against the supplied captions and alt text.
