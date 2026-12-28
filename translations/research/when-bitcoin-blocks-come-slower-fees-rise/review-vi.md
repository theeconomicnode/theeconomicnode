# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f5ec086e7e2b8d70c6f6c1b512594841354cb3da947d05c9d79d815ff51e46be`; 18405 tokens in, 9628 out; about $0.13.

Segments reviewed this round: [2, 14, 23, 25, 30, 35, 67, 81, 82, 87, 116, 132, 136, 139, 141, 146, 159, 197, 198, 217, 220, 235, 242, 248, 269, 271, 273, 275, 276] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description drops part of an unresolved question, two chart descriptions add a reference period not stated in their English source, and several passages blur the distinction between the fee paid and the fee per unit of block space.

## Findings

- **F1** (major, segment 2): “phí Bitcoin theo dung lượng” does not clearly say that the study measured fees per unit of block space. “nhất ở phần rẻ nhất” also leaves unclear what changed most.  
  Proposed fix: Trong giai đoạn 2016–2024, phí trên mỗi đơn vị dung lượng khối Bitcoin tăng khi các lô giao dịch (khối) được tạo chậm hơn và giảm khi chúng được tạo nhanh hơn. Mức thay đổi lớn nhất là ở phần dung lượng có phí thấp nhất.
- **F2** (critical, segment 2): “Khối đầy, thợ đào: chưa rõ” drops “big” and does not say what remains unresolved. The question is whether full blocks or large miners matter, not whether miners in general are relevant.  
  Proposed fix: Chưa xác định liệu các khối đầy hoặc các thợ đào lớn có ảnh hưởng đến mối liên hệ này hay không.
- **F3** (critical, segment 25): “so với giai đoạn liền trước” explicitly makes the preceding period the reference for the 10% comparison. This standalone English text does not name that reference, although segment 35 does.  
  Proposed fix: Replace “trong các giai đoạn hai tuần mà số khối mỗi ngày giảm 10% so với giai đoạn liền trước” with “trong các giai đoạn hai tuần có số khối mỗi ngày thấp hơn 10%”.
- **F4** (critical, segment 30): “so với giai đoạn liền trước” explicitly makes the preceding period the reference for the 10% comparison. This standalone English text does not name that reference, although segment 35 does.  
  Proposed fix: Replace “trong các giai đoạn hai tuần mà số khối mỗi ngày giảm 10% so với giai đoạn liền trước” with “trong các giai đoạn hai tuần có số khối mỗi ngày thấp hơn 10%”.
- **F5** (major, segment 35): “tỷ lệ phí điển hình” can read as a typical percentage charged, whereas the 36% figure concerns the fee per unit of block space.  
  Proposed fix: Replace “tỷ lệ phí điển hình cao hơn khoảng 36%” with “mức phí điển hình trên mỗi đơn vị dung lượng khối cao hơn khoảng 36%”.
- **F6** (major, segment 35): “khoảng ước lượng ở mức 95%” does not clearly tell the reader that 95% is the level of confidence in the range, as the English chart explanation does.  
  Proposed fix: Các đường mảnh biểu thị khoảng giá trị với độ tin cậy 95%.
- **F7** (major, segment 82): “tỷ lệ phí điển hình” can be read as a percentage charged. Both the dot counts and the separate orange-line estimate refer to the typical fee per unit of space.  
  Proposed fix: Replace “tỷ lệ phí điển hình tăng” with “mức phí điển hình trên mỗi đơn vị dung lượng khối tăng”.
- **F8** (major, segment 87): “tỷ lệ phí tăng, nhiều nhất ở đầu rẻ” can suggest a fee percentage and does not clearly identify the lowest-priced block space.  
  Proposed fix: khi các khối khan hiếm, phí trên mỗi đơn vị dung lượng tăng, mạnh nhất ở phần dung lượng có phí thấp nhất.
- **F9** (major, segment 87): “việc đặt giá” can mean setting the price rather than offering a bid for space. “hạn chế dung lượng dành cho giao dịch” also leaves open a change in available capacity rather than miners withholding space they could offer.  
  Proposed fix: Use “việc người gửi đề nghị mức phí” for “việc đặt giá” and “việc thợ đào hoặc nhóm khai thác (pool) giữ lại một phần dung lượng khối thay vì dùng cho giao dịch” for “việc thợ đào hoặc nhóm khai thác (pool) hạn chế dung lượng dành cho giao dịch”.
- **F10** (major, segment 132): “tỷ lệ phí” does not clearly identify the measured fee per unit of block space. In the outcome label, it can make the supported relationship sound like one involving a percentage charge.  
  Proposed fix: Replace “mối quan hệ giữa nguồn cung khối và tỷ lệ phí” with “mối quan hệ giữa nguồn cung khối và phí trên mỗi đơn vị dung lượng khối”.
- **F11** (major, segment 132): “bổ sung kết quả ... (H1b)” presents H1b as an additional result. The English uses it to qualify the relationship itself: the response was stronger at the low-fee end.  
  Proposed fix: câu về mức độ đầy của khối bị bỏ vì H2 không được ủng hộ. Kết luận nêu mối quan hệ và làm rõ rằng mức phản ứng mạnh hơn ở phân khúc phí thấp, theo kết quả đã được định trước và được dữ liệu ủng hộ (H1b).
- **F12** (major, segment 136): “chênh lệch giữa đầu rẻ và đầu đắt” does not identify what is subtracted or in which direction. “Cheap-minus-dear” is a signed contrast between the estimated responses.  
  Proposed fix: Replace “các khoảng của chênh lệch giữa đầu rẻ và đầu đắt” with “các khoảng ước lượng cho chênh lệch tính bằng mức phản ứng ở nhóm phí thấp trừ mức phản ứng ở nhóm phí cao”.
- **F13** (major, segment 139): “mức giá đưa ra” and “việc đặt giá” can be read as prices set by a seller. The proposed mechanism is senders bidding for block space, distinct from which transactions get selected.  
  Proposed fix: Việc các giao dịch có phí thấp hơn không được đưa vào các khối đã xác nhận có thể làm p10 của khối tăng ngay cả khi không ai thay đổi mức phí đã đề nghị. Vì vậy, cả việc đề nghị mức phí lẫn việc chọn giao dịch đưa vào khối đều là những cơ chế có thể xảy ra.
- **F14** (major, segment 141): “việc tăng phí” can mean any fee increase rather than fee-bumping on a transaction already submitted. “cơ cấu mức phí của các giao dịch được xác nhận” can also be read as the mix of total fees rather than fee rates.  
  Proposed fix: Use “việc tăng phí cho giao dịch đã gửi” and “sự phân bố mức phí trên mỗi đơn vị dung lượng của các giao dịch được xác nhận”.
- **F15** (major, segment 141): “lượng dữ liệu giao dịch có thể đưa vào một khối” restricts “how much a block holds” to data capacity. The English does not limit the claim to how much data could fit.  
  Proposed fix: Replace “hoặc lượng dữ liệu giao dịch có thể đưa vào một khối” with “hoặc lượng giao dịch mà một khối chứa”.
- **F16** (major, segment 197): “thay đổi năng lực” and “dịch chuyển dài hạn về năng lực” leave the reader to guess what capacity changed; in a mining discussion, this could be read as computing power. The English is referring to capacity for transactions.  
  Proposed fix: Use “cho mỗi 1% thay đổi về năng lực xử lý giao dịch” and “đó là một thay đổi dài hạn về năng lực xử lý giao dịch”.
- **F17** (major, segment 197): Both uses of “tỷ lệ phí” can be read as percentage charges. The median slope refers to a fee per unit of block space, and Brown, Chiu and Koeppl use a different per-unit fee measure, USD per KB.  
  Proposed fix: Use “Độ dốc 2,9 ứng với mức phí trung vị trên mỗi đơn vị dung lượng khối” and “ước tính mức phí hằng ngày trên mỗi đơn vị dung lượng theo mức tắc nghẽn, giá và mức áp dụng SegWit”.
- **F18** (major, segment 197): “mức tập trung của pool” can read as concentration within a pool. The cited finding concerns how concentrated mining is across pools.  
  Proposed fix: Replace “tăng theo mức tập trung của pool” with “tăng khi hoạt động khai thác tập trung hơn vào một số nhóm khai thác”.
- **F19** (major, segment 217): “tỷ lệ phí” suggests a percentage or ratio without naming the denominator. This passage introduces the term, and its units are sats per unit of block space, not a percentage.  
  Proposed fix: Dùng “<b>mức phí trên mỗi đơn vị dung lượng khối</b>” ở chỗ định nghĩa và “Vì vậy, mức phí trên mỗi đơn vị dung lượng khối là một mức giá” ở câu kế tiếp.
- **F20** (major, segment 235): “giao dịch đưa ra ít nhất” does not say what the transactions offer, and “làm tăng tỷ lệ phí của những giao dịch còn lại” can sound as though the remaining transactions individually pay more. The proposed mechanism is a change in which transactions get into a block, without anyone changing their bid.  
  Proposed fix: Một khả năng: khi dung lượng khối khan hiếm, những giao dịch đề nghị mức phí thấp nhất trên mỗi đơn vị dung lượng có thể là những giao dịch đầu tiên không được đưa vào khối. Khi đó, mức phí trên mỗi đơn vị dung lượng của nhóm giao dịch còn lại sẽ cao hơn, ngay cả khi không ai thay đổi mức phí đã đề nghị.
- **F21** (major, segment 235): “đánh vào các giao dịch rẻ nhất” suggests active targeting and does not clearly say that these are the lowest-fee transactions. The English describes which transactions would be affected first under the hypothetical.  
  Proposed fix: nếu thợ đào giữ lại một phần dung lượng khối, các giao dịch trả mức phí thấp nhất trên mỗi đơn vị dung lượng cũng sẽ chịu ảnh hưởng trước tiên.
- **F22** (major, segment 242): “khoảng ước lượng 95%” leaves a standalone reader to infer what 95% means. The English alt text says in plain terms that it is the level of confidence in the ranges.  
  Proposed fix: Các chấm biểu thị các giá trị ước lượng, kèm các khoảng giá trị với độ tin cậy 95%, trong giai đoạn 2016–2024.
- **F23** (major, segment 248): “khoảng ước lượng 95%” leaves a standalone reader to infer what 95% means. The English alt text says in plain terms that it is the level of confidence in the ranges.  
  Proposed fix: Các chấm biểu thị các giá trị ước lượng, kèm các khoảng giá trị với độ tin cậy 95%, trong giai đoạn 2016–2024.
- **F24** (major, segment 269): “tỷ lệ phí điển hình” followed by “phí điển hình” makes it sound as if the paragraph switches from a percentage charge to a total fee. Both refer to the same per-unit fee measure, and the uncertainty is in the estimated response.  
  Proposed fix: Trong hai năm 2025 và 2026, mức phí điển hình trên mỗi đơn vị dung lượng khối bằng mức thấp nhất trong dữ liệu (1 sat trên mỗi đơn vị dung lượng khối) ở 35 trong số 50 giai đoạn. Khi phí ở gần mức sàn đó, phản ứng ước tính của mức phí điển hình trước thay đổi về nhịp tạo khối gần bằng không, nhưng còn bất định (26 cặp giai đoạn; khoảng 0% cho mỗi 1% thay đổi, xấp xỉ từ −1 đến +1), và 24 trong số 26 cặp thuộc năm 2025.
- **F25** (major, segment 269): “mức sàn đã có tác dụng ràng buộc” does not say what would have been constrained. The limitation is that neither count shows the floor actually prevented fees from falling further.  
  Proposed fix: Không số đếm nào trong hai số đó cho thấy mức sàn thực sự ngăn phí giảm thêm.
- **F26** (major, segment 271): “tỷ lệ phí trung vị” can be read as a percentage charge on the vertical axis rather than the median fee per unit of block space.  
  Proposed fix: càng lên cao, mức phí trung vị trên mỗi đơn vị dung lượng khối càng tăng.
- **F27** (major, segment 271): “sau lần chạy đã đóng băng” can sound as if the run itself stalled or was stopped. The disclosure is that the counts were added after running the frozen analysis.  
  Proposed fix: Các số đếm thô được bổ sung sau khi chạy phân tích đã đóng băng, chỉ để mô tả dữ liệu chứ không phải để thực hiện các phép kiểm định mới.
- **F28** (major, segment 273): “tỷ lệ phí”, “đầu rẻ”, and “phản ứng của giá” obscure what was measured and what was not. In particular, “giá” can be read as the market price of bitcoin rather than the price of space in a block.  
  Proposed fix: Trong những năm này, nhịp tạo khối chậm lại vừa phải đi kèm với mức tăng lớn của phí trên mỗi đơn vị dung lượng khối. Mức tăng tính theo phần trăm lớn nhất ở phần dung lượng có phí thấp nhất. Điều đó phù hợp với tình trạng khan hiếm dung lượng khối, nhưng nghiên cứu chỉ cho thấy một mối liên hệ, chứ không chỉ ra nguyên nhân hay đo được giá chỗ trong khối phản ứng ra sao. Với những ai quan tâm đến năng lực xử lý giao dịch của Bitcoin, nghiên cứu mô tả cách nhịp tạo khối và phí trên mỗi đơn vị dung lượng khối cùng biến động; nghiên cứu không đo dung lượng khối thực tế được sử dụng hay cung cấp.
- **F29** (major, segment 275): “đánh vào các giao dịch rẻ nhất” suggests deliberate targeting of particular transactions. The hypothesis is that miners or pools might withhold capacity, with the lowest-fee transactions being the first affected.  
  Proposed fix: Nếu thợ đào hoặc nhóm khai thác giữ lại một phần dung lượng khối thay vì dùng cho giao dịch, phí cũng có thể tăng và các giao dịch trả mức phí thấp nhất trên mỗi đơn vị dung lượng có thể chịu ảnh hưởng trước tiên.

## Could not verify

- The supplied segments do not define the exact statistic named “relative-fullness” in segment 136, so its technical rendering could not be verified beyond the wording provided.
