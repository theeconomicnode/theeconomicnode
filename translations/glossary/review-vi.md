# Translation review: /vi/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `646522e66e7d479012c18485d4e94723d18d2e0d6e5f6782ccf43afaf81c18ec`; 23442 tokens in, 10763 out; about $0.08.

## Verdict

Only after the fixes below. The Vietnamese translation is not yet faithful enough to publish as a labelled translation: some entries blur what is measured, some statistical wording can be read as a stronger or different claim, and three formulas do not preserve the source’s inline code.

## Findings

- **F1** (major, segment 2): “Các số đo Bitcoin … chính xác cách chúng tôi đếm” reads as a description of measured values rather than an explanation of the measures and exactly how they are calculated.  
  Proposed fix: Giải thích bằng lời dễ hiểu các thước đo về Bitcoin và các thuật ngữ chính của chúng tôi: ý nghĩa của chúng, cụ thể chúng tôi tính các thước đo ra sao, những giới hạn của chúng và cách trích dẫn từng mục.
- **F2** (major, segment 5): “Các số đo … chính xác cách chúng tôi đếm” blurs the distinction between the measures being defined and the resulting numbers, and leaves what is counted unclear.  
  Proposed fix: Giải thích bằng lời dễ hiểu ý nghĩa của các thước đo và thuật ngữ chính của chúng tôi, cũng như cụ thể chúng tôi tính các thước đo ra sao. Có thể trích dẫn từng mục bằng liên kết của mục đó.
- **F3** (major, segment 6): “Cách diễn đạt của một số đo … bị sửa tại chỗ” makes the versioning rule sound as if it applies to measured values, rather than to the wording of a measure’s definition.  
  Proposed fix: Chúng tôi không bao giờ sửa trực tiếp cách diễn đạt của định nghĩa hiện có cho một thước đo. Nếu định nghĩa thay đổi, định nghĩa mới sẽ được ghi thành một phiên bản mới, có ghi ngày, trong <a href="/methods/measures/">sổ đăng ký các thước đo</a> của chúng tôi.
- **F4** (critical, segment 13): “Khoảng 95%” normally reads as “about 95%,” not as an interval at the 95% level.  
  Proposed fix: Khoảng ước lượng 95%<a class="perm" href="#interval-95" aria-label="Link to 95% interval">#</a>
- **F5** (critical, segment 14): “Khoảng 95%” in the link label can be read as “about 95%,” rather than as the name of the interval.  
  Proposed fix: Liên kết đến mục Khoảng ước lượng 95%
- **F6** (major, segment 29): “Giữ cố định tuổi của các coin” can sound as if each coin’s age is frozen, and “một đống coin cũ không trông như chi tiêu ít hơn” obscures the point: having more older coins should not make spending appear lower.  
  Proposed fix: Tốc độ chi tiêu được tính khi giữ cố định cơ cấu tuổi của các coin, để việc có nhiều coin lâu năm không tạo cảm giác rằng mức chi tiêu thấp hơn.
- **F7** (major, segment 31): “Chỉ-theo-tuổi” sounds like a rate calculated by age alone. The label denotes the spending that would result from a change in age composition alone, with each band’s baseline rate held fixed.  
  Proposed fix: Mức chi tiêu chỉ do thay đổi cơ cấu tuổi là mức chúng tôi sẽ thấy nếu mỗi dải tuổi giữ nguyên tốc độ chi tiêu của giai đoạn 2013–16 trong khi cơ cấu tuổi thay đổi.
- **F8** (major, segment 46): “2.015 khoảng cách” does not clearly identify the numerator as a count of gaps, and “từ dấu thời gian của khối đầu tiên đến khối cuối cùng” gives a timestamp as one endpoint and a block as the other.  
  Proposed fix: Với một chu kỳ độ khó đầy đủ gồm 2.016 khối: lấy số khoảng giữa các khối liên tiếp (2.015) chia cho số ngày giữa dấu thời gian của khối đầu tiên và dấu thời gian của khối cuối cùng.
- **F9** (critical, segment 61): “Logarit tự nhiên của mức cao nhất trong ngày chia cho mức thấp nhất trong ngày” can be read as dividing the logarithm of the high by the low. The threshold applies to the logarithm of the ratio.  
  Proposed fix: Một ngày theo UTC mà logarit tự nhiên của tỷ số giữa giá cao nhất và giá thấp nhất trong ngày (Kraken XBTUSD) không vượt quá 0,03, tức là giá biến động khoảng 3% hoặc ít hơn.
- **F10** (major, segment 70): The visible heading “Coin (output)” leaves the defining term untranslated instead of identifying the coin as a transaction output using the Vietnamese glossary term.  
  Proposed fix: Coin (đầu ra giao dịch)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F11** (major, segment 71): “Coin (output)” leaves the defining term untranslated in the standalone link label.  
  Proposed fix: Liên kết đến mục Coin (đầu ra giao dịch)
- **F12** (major, segment 75): “Chúng tôi dùng &quot;output&quot;” leaves the naming rule in English. In the Vietnamese text, the distinction readers need to follow is between “đầu ra” for what a transaction creates and “coin” for what is tracked until it is spent.  
  Proposed fix: Chúng tôi dùng &quot;đầu ra&quot; khi đếm những gì giao dịch tạo ra, và dùng &quot;coin&quot; khi theo dõi một đầu ra cho đến lúc nó được chi tiêu.
- **F13** (critical, segment 89): “100.000.000” and “10.000” change numeric notation inside inline code, which must be preserved verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F14** (critical, segment 101): The trailing “lấy trung bình qua các năm” can apply to the whole quotient. The formula specifies that averaging across years is part of constructing the denominator.  
  Proposed fix: Lấy số coin bị dùng hết tính theo năm chia cho số coin chưa tiêu bình quân mỗi ngày trong dải đó. Mẫu số được tính bằng cách lấy trung bình các mức bình quân ngày của từng năm.
- **F15** (major, segment 105): “Các đợt dust và spam làm nó dịch chuyển” leaves it unclear what moves. The limitation is that these waves change the turnover measure, not that they move an individual coin.  
  Proposed fix: Những đợt xuất hiện nhiều đầu ra có số tiền rất nhỏ (dust) và nhiều giao dịch spam làm thay đổi chỉ số này.
- **F16** (major, segment 114): “Lần đặt lại đọc thời gian” obscures how the reset works and can make “thời gian” sound like elapsed durations rather than the times recorded in the blocks.  
  Proposed fix: Việc đặt lại độ khó dựa vào các thời điểm mà thợ đào ghi trong các khối do họ tạo ra.
- **F17** (critical, segment 129): “Hiệu ứng nhỏ nhất có ý nghĩa” can be read as the smallest statistically significant effect. The English means the smallest effect large enough to matter, fixed before the confirming run.  
  Proposed fix: Các phép kiểm tra, định nghĩa và quy tắc đạt hay không đạt được ấn định trước lần chạy xác nhận, cùng với mức hiệu ứng nhỏ nhất đáng quan tâm. Khi có thể, bản ghi được đóng dấu thời gian trên Bitcoin.
- **F18** (major, segment 131): “Kết quả yếu hơn” can suggest a smaller measured effect. Prior exploration weakens the evidential strength of the result, not necessarily the effect size.  
  Proposed fix: Nếu dữ liệu đã được khám phá trước đó, nghiên cứu sẽ nêu rõ điều này, và kết quả có sức nặng bằng chứng thấp hơn.
- **F19** (major, segment 140): “Các khối ở ngày cuối … chậm hơn … so với những ngày trước đó” compares blocks with days without clearly stating that the comparison is between rates of block arrival.  
  Proposed fix: Trong ngày cuối của một chu kỳ độ khó, các khối xuất hiện chậm hơn bao nhiêu so với những ngày trước đó.
- **F20** (major, segment 142): “Trừ đi một đường thẳng” leaves the subtraction unclear: the formula subtracts the line’s value for the target day. “Kiểm tra so với ngẫu nhiên” also obscures why the same comparison is repeated mid-period.  
  Proposed fix: Lấy logarit tự nhiên của thời gian cần để tạo 144 khối cuối cùng, trừ đi giá trị dự đoán cho ngày cuối theo đường thẳng khớp với dữ liệu của năm ngày trước đó, rồi trừ tiếp mức chênh lệch tính tương tự cho một ngày giữa chu kỳ (để kiểm tra xem chênh lệch có thể chỉ do ngẫu nhiên hay không).
- **F21** (critical, segment 154): “Thời gian ghi … bị đẩy về phía trước … so với vị trí” can be read as a recording duration or as a shift toward an earlier time. The measure concerns how much later the recorded timestamp is than it otherwise would have been.  
  Proposed fix: Dấu thời gian của khối cuối cùng được dịch muộn hơn bao nhiêu so với thời điểm lẽ ra được ghi nếu không có sự dịch chuyển đó.
- **F22** (critical, segment 188): “1.000” changes the notation of the modulus operand inside inline code, which must be preserved verbatim.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F23** (critical, segment 202): “10.000” changes the notation of the modulus operand inside inline code, which must be preserved verbatim.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F24** (major, segment 214): “Tỷ lệ tìm thấy ở cách 3–5%, dùng để thay cho ngẫu nhiên” obscures both what the distance is measured from and what the subtraction estimates. Half the share in the band around the round points is the proxy for chance matches.  
  Proposed fix: Chúng tôi trừ đi một nửa tỷ lệ coin có giá trị cách các mốc tròn đó 3–5%, dùng phần bị trừ này để ước tính tỷ lệ trùng hợp do ngẫu nhiên.
- **F25** (major, segment 218): “Là coin, không phải khoản thanh toán” has no clear subject and can read as a description of the estimate itself. The limitation is about what is counted: coins, including change, rather than payments.  
  Proposed fix: Chúng tôi tính theo coin, không phải theo khoản thanh toán, nên phần tiền trả lại cũng được tính.
- **F26** (critical, segment 227): “Một phần trăm triệu” can be misread as a percentage expression rather than the fraction one hundred-millionth.  
  Proposed fix: Đơn vị nhỏ của bitcoin: chia một bitcoin thành một trăm triệu phần bằng nhau thì mỗi phần là một sat.
- **F27** (major, segment 237): “Output” does not use the fixed term “đầu ra,” and “giao dịch gộp” can be confused with a batch. In “các số về số tiền tròn chính,” “chính” can modify the round amounts instead of the reported figures.  
  Proposed fix: Một giao dịch có một hoặc hai đầu ra và không phải là giao dịch hợp nhất coin. Các số liệu chính của chúng tôi về số tiền tròn được tính từ các giao dịch loại này.
- **F28** (major, segment 239): “Output,” “giao dịch gộp” and “giao dịch lô” leave the counting unit and the distinction between consolidation and batching unclear.  
  Proposed fix: Có một hoặc hai đầu ra và không phải là giao dịch hợp nhất coin. Cấu trúc cho biết giao dịch được tạo như thế nào, chứ không cho biết mục đích của nó. Giao dịch theo lô có từ mười đầu ra trở lên và được báo cáo riêng.
- **F29** (critical, segment 258): “Hiệu ứng nhỏ nhất có ý nghĩa” can be mistaken for a statistical significance threshold. The heading names a threshold for what is large enough to matter.  
  Proposed fix: Mức hiệu ứng nhỏ nhất đáng quan tâm<a class="perm" href="#smallest-effect" aria-label="Link to Smallest effect that matters">#</a>
- **F30** (critical, segment 259): “Hiệu ứng nhỏ nhất có ý nghĩa” carries the same statistical-significance ambiguity in the standalone link label.  
  Proposed fix: Liên kết đến mục Mức hiệu ứng nhỏ nhất đáng quan tâm
- **F31** (major, segment 293): “Là coin, không phải con người” has no clear subject after the sentence about transfers between a person’s wallets. It needs to state explicitly that the measure tracks coins, not people.  
  Proposed fix: Chỉ số này theo dõi coin, không theo dõi người.
- **F32** (critical, segment 303): “Toàn bộ khoảng nằm dưới hiệu ứng nhỏ nhất có ý nghĩa” can make the rule for “ruled out” sound as if it uses a statistical significance threshold rather than the smallest effect that matters.  
  Proposed fix: Bị loại trừ: toàn bộ khoảng ước lượng nằm dưới mức hiệu ứng nhỏ nhất đáng quan tâm.
- **F33** (major, segment 311): “Mức phí điển hình” can mean the typical total fee. The heading names a fee rate per unit of block space.  
  Proposed fix: Mức phí điển hình trên mỗi byte ảo trong một chu kỳ<a class="perm" href="#fee-rate-percentile" aria-label="Link to Typical fee rate in a period">#</a>
- **F34** (major, segment 312): “Mức phí điển hình” in the link label likewise leaves the fee rate indistinguishable from a total fee.  
  Proposed fix: Liên kết đến mục Mức phí điển hình trên mỗi byte ảo trong một chu kỳ
- **F35** (major, segment 314): “Phần mười rẻ nhất … đã trả bao nhiêu” can be read as the total paid by a group. The entry describes what transactions paid per unit of block space.  
  Proposed fix: Trong một chu kỳ hai tuần, mức phí trả trên mỗi đơn vị không gian khối ở nhóm một phần mười số giao dịch có mức phí thấp nhất, ở giữa, hoặc ở nhóm một phần mười số giao dịch có mức phí cao nhất.
- **F36** (major, segment 316): “Giá trị ở giữa, trên các khối … của mức phí của mỗi khối tại phân vị đó” obscures the two steps: calculate the fee-rate percentile within each eligible block, then take the median across those blocks.  
  Proposed fix: Với một chu kỳ độ khó và một phân vị (thứ 10, 50 hoặc 90), lấy mức phí trên mỗi byte ảo tại phân vị đó trong từng khối có ít nhất hai giao dịch, rồi lấy trung vị của các giá trị này trong chu kỳ. Đơn vị của mức phí là sats trên mỗi byte ảo; byte ảo là đơn vị đo không gian khối.
- **F37** (major, segment 320): “Các phân vị đếm giao dịch, không đếm kích thước của chúng” does not clearly say that the percentiles use transaction counts without weighting transactions by size.  
  Proposed fix: Chỉ số cho biết mức phí trên mỗi đơn vị không gian khối, không phải tổng phí mà một người dùng đã trả. Các phân vị được tính theo số giao dịch, không gán trọng số theo kích thước giao dịch.
- **F38** (major, segment 335): “Một số dư làm việc … làm nó tăng lên” does not clearly identify an operational balance or say what increases. The limitation is that one owner repeatedly moving the bitcoin they use for routine operations raises measured turnover.  
  Proposed fix: Đây là vòng quay của coin, không phải của con người. Chỉ cần một chủ sở hữu chuyển số dư dùng cho hoạt động thường xuyên của mình nhiều lần là chỉ số vòng quay sẽ tăng.
- **F39** (major, segment 341): “Sổ đăng ký … các số đo” and “trang số đo” suggest an archive of measured values. The link is to a registry of measures with hashes and version histories.  
  Proposed fix: Sổ đăng ký đầy đủ các thước đo, kèm hash (mã băm) và lịch sử phiên bản, có trên <a href="/methods/measures/">trang về các thước đo</a> của chúng tôi.

## Could not verify

- Segments 214 and 216: The English shorthand does not explicitly group the coefficients before “× 10ⁿ,” and the supplied formula repeats that shorthand. The intended scope of the multiplier cannot be verified from the supplied text alone.
