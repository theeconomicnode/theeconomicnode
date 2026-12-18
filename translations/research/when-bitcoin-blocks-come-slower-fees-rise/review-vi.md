# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `76ff7208739b5276b00f209f0d48c88d2cb71a90a51282d75a10839fe53fecf3`; 28576 tokens in, 10162 out; about $0.08.

## Verdict

Only after the fixes below. The Vietnamese needs to distinguish more clearly between what the study could not establish and what it merely did not find, and to state several statistical comparisons and decision rules more precisely.

## Findings

- **F1** (major, segment 2): “Mức đầy, độ tập trung pool: chưa rõ” can be read as saying that fullness and pool concentration themselves are unknown. What remains unresolved is whether either makes the fee response stronger.  
  Proposed fix: Vẫn chưa xác định được liệu mức độ đầy của khối hay độ tập trung của các pool khai thác có làm phản ứng của phí mạnh hơn hay không.
- **F2** (major, segment 19): “Mỗi khối chứa một lượng giới hạn” does not identify what is limited. After “Để gửi bitcoin,” a reader could take it to mean that each block can carry only a limited amount of bitcoin, rather than that it has limited room for transactions.  
  Proposed fix: Mỗi khối chỉ có một lượng không gian nhất định dành cho giao dịch
- **F3** (major, segment 64): “Phải trả giá cao hơn” can mean having to pay more. “Have to bid up” refers specifically to raising the fee offered to get included, not to a payment already made.  
  Proposed fix: nên muốn được đưa vào khối, các giao dịch này phải đưa ra mức phí cao hơn.
- **F4** (critical, segment 85): “Nó không cho thấy rằng” says the analysis does not show this. “It cannot show” states a limit on what the analysis can establish.  
  Proposed fix: Phân tích này không thể chứng minh rằng các pool không bao giờ giữ lại không gian khối; nếu một pool riêng lẻ làm vậy, hành vi đó cũng không nhất thiết thể hiện trong các số liệu tổng hợp này.
- **F5** (critical, segment 96): “Cho kết quả đi ngược chiều” states the opposite-direction result more firmly than “pointed the other way,” which describes what the additional check indicated without treating it as conclusive.  
  Proposed fix: một phép kiểm tra bổ sung có tính đến yếu tố thời gian gợi ý chiều ngược với dự đoán của giả thuyết hạn chế không gian khối.
- **F6** (major, segment 98): “Mức độ chặt của thị trường” is a literal rendering of “how tight the market was” that can suggest strict market rules. Here, tightness is about how scarce block space was relative to demand.  
  Proposed fix: Với những ai đang xem xét năng lực xử lý giao dịch của Bitcoin, đây là thước đo cho thấy nguồn cung không gian khối eo hẹp đến mức nào so với nhu cầu trong những năm này: những thay đổi nhỏ về nguồn cung có tác động lớn.
- **F7** (critical, segment 104): “Không thể giảm thêm” turns an effective fee floor into an absolute claim that fees cannot go any lower. The English asks about times when the floor constrains fees.  
  Proposed fix: Khi mức sàn giới hạn mức phí trên thị trường, bao nhiêu không gian khối không được sử dụng, và ai trả phí cao hơn mức sàn?
- **F8** (critical, segment 120): In “với trình chạy riêng và các quy tắc đặt ra trước khi thấy các chu kỳ đó,” the timing condition reads as applying only to the rules. The commitment, made explicit in segment 140, also covers the runner.  
  Proposed fix: Phép kiểm định trên dữ liệu các chu kỳ của năm 2027 sẽ có trình chạy riêng và bộ quy tắc riêng, cả hai đều được ấn định trước khi xem dữ liệu của các chu kỳ đó. Phép kiểm định này sẽ được công bố dưới dạng một phiên bản mới có ghi ngày; phiên bản hiện tại vẫn được lưu lại.
- **F9** (major, segment 135): “Trung vị trên các khối của chu kỳ của phân vị thứ q” obscures the two aggregation steps: first calculate the fee-rate percentile within each block, then take the median across blocks in the period.  
  Proposed fix: tỷ lệ phí q của chu kỳ là trung vị, tính trên các khối trong chu kỳ, của các giá trị phân vị thứ q về tỷ lệ phí tính riêng cho từng khối (q = 10, 50, 90).
- **F10** (major, segment 137): “Thu hẹp kết luận về mối quan hệ và mức đầy” reads as narrowing a conclusion already about those topics. The rule narrows the scope to those two topics when H3 is unresolved, before H2 and H1b further qualify the conclusion.  
  Proposed fix: nếu H3 chưa giải quyết được thì thu hẹp phạm vi kết luận, chỉ còn xét mối quan hệ giữa nguồn cung khối và tỷ lệ phí cùng với mức độ đầy của khối; kết quả H2 và H1b tiếp tục giới hạn hoặc bổ sung kết luận
- **F11** (critical, segment 140): “Không thể chạy cửa sổ một năm như đã viết” leaves “như đã viết” dangling: it can read as “as stated,” rather than limiting the claim to what the script can do in its current form.  
  Proposed fix: ở dạng hiện tại, tập lệnh đã đóng băng không thể chạy phép kiểm định trên một cửa sổ dữ liệu dài một năm.
- **F12** (critical, segment 145): “Không kiểm soát được” suggests an inability to control for these influences. The English states what the model's price-return adjustment does not control for, without claiming that control is impossible.  
  Proposed fix: Mô hình tính đến lợi suất giá bitcoin của chu kỳ thứ hai, nhưng không kiểm soát nhu cầu giao dịch, độ biến động hay những thay đổi về chế độ thị trường.
- **F13** (critical, segment 146): “Không phải khoảng lấy mẫu tổng thể” can be read as a statement about the overall sample. The limitation is that the intervals do not represent uncertainty from sampling a population.  
  Proposed fix: mọi chu kỳ đủ điều kiện đều được đưa vào, nên các khoảng này không phản ánh sự bất định do lấy mẫu từ một tổng thể.
- **F14** (major, segment 146): “Các biến thể về độ dài khối” can be mistaken for variations in Bitcoin block length. The audit varied the length of the blocks used in the bootstrap resampling.  
  Proposed fix: Một cuộc kiểm toán chạy lại 2.000 lượt lấy mẫu lại và kiểm tra cả các biến thể về độ dài khối bootstrap lẫn các biến thể về mức đầy
- **F15** (critical, segment 152): “Chênh lệch giữa … và …” does not specify the subtraction order. “Fuller minus slacker” defines that order, which determines the sign of the reported estimate.  
  Proposed fix: Độ dốc của nhóm chu kỳ có tỷ lệ khối đầy cao hơn trừ độ dốc của nhóm có tỷ lệ khối đầy thấp hơn, tính theo tỷ lệ so với độ dốc ứng với tỷ lệ phí trung vị: -49% (-144% đến +14%).
- **F16** (major, segment 153): “Thay đổi của độ dốc trên khoảng tứ phân vị” can be read as variation somewhere within the range. The estimate is the change in slope for an increase in concentration of one interquartile range, expressed relative to the slope.  
  Proposed fix: Mức thay đổi của độ dốc khi độ tập trung tăng thêm một khoảng tứ phân vị, tính theo tỷ lệ so với độ dốc:
- **F17** (major, segment 161): “Bị mâu thuẫn” does not clearly identify the decision: the result contradicts the hypothesis, rather than the hypothesis being internally inconsistent.  
  Proposed fix: kết quả trái với giả thuyết nếu cận dưới &gt; 0
- **F18** (major, segment 174): “Năm đã căn giữa” reads like a formatting instruction. “Centered year” is a transformed year variable used in the interaction term.  
  Proposed fix: thêm tích tương tác giữa nguồn cung và biến năm đã được định tâm, vì độ tập trung tăng theo thời gian
- **F19** (critical, segment 182): “Không cách nào xử lý được” can be read as saying that no method can handle these cases. “Neither handles” limits that statement to the two assignment scenarios.  
  Proposed fix: và cả hai kịch bản đều không xử lý trường hợp thẻ bị gắn sai hoặc nhiều pool cùng chịu sự kiểm soát của một bên.
- **F20** (major, segment 185): “Đặt độ co giãn … ở khoảng” can sound as though Buterin set an assumed value. The English refers to an estimate obtained from the two natural experiments.  
  Proposed fix: và ước tính độ co giãn của nhu cầu giao dịch Bitcoin vào khoảng 0,4–0,7
- **F21** (major, segment 185): “Phản ứng giữa nguồn cung và phí” describes an unspecified relationship between two variables. The prediction is directional: fees respond more strongly to changes in supply at higher concentration.  
  Proposed fix: Chúng tôi kiểm định một dự đoán từ cơ chế của họ: phí phản ứng mạnh hơn trước thay đổi của nguồn cung khối khi độ tập trung cao hơn. Phép kiểm định chưa cho phép kết luận về dự đoán này.
- **F22** (major, segment 232): “Không có … kiểm tra … nào thay đổi” refers to checks in general. In this revision disclosure, “test” means the formal statistical test, which the page otherwise calls “phép kiểm định.”  
  Proposed fix: Không. Chỉ là cách diễn đạt của bài viết; không có con số, phép kiểm định, phát hiện hay kết luận nào thay đổi.

## Could not verify

- The actual scatterplot axes were not supplied. Segment 38 describes changes, whereas segment 44 names levels. Both translations follow their respective English segments; the intended labels cannot be verified from the text alone.
