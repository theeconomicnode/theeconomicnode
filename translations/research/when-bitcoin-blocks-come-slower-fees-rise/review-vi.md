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

## Minimal-diff review, 2026-12-28

Segments [2, 3, 10, 13, 14, 15, 17, 21, 23, 24, 26, 27, 28, 31, 32, 33, 35, 38, 40, 44, 48, 53, 68, 79, 87, 117, 118, 119, 120, 121, 122, 123, 124, 125, 133, 143, 166, 174, 214, 230, 232, 239, 241, 243, 249, 250, 251, 257, 278, 283, 284] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. In the changed segments, some translations alter what was measured or compared, and several chart labels and alt texts are unclear when read on their own.

- **F30** (major, segment 2): In the standalone description, “khối ra chậm hơn” is an opaque shorthand for Bitcoin blocks being produced more slowly.  
  Proposed fix: Từ 2016 đến 2024, phí Bitcoin có xu hướng cao hơn khi các khối giao dịch được tạo chậm hơn, và các mức phí thấp tăng nhiều nhất tính theo phần trăm. Chưa xác định được liệu các khối đầy hay các nhóm thợ đào lớn có ảnh hưởng hay không.
- **F31** (critical, segment 14): “Ở đầu đắt là 16%” can read as a fee level of 16%, rather than a fee that was 16% higher. “Đầu rẻ” and “đầu đắt” also obscure which fee levels are being compared.  
  Proposed fix: <b>Tính theo phần trăm, các mức phí thấp tăng nhiều nhất.</b> Khi số khối mỗi ngày ít hơn một phần mười, mức phí ở ngưỡng thấp cao hơn khoảng 79%; ở ngưỡng cao, chênh lệch là 16%.
- **F32** (critical, segment 15): “Nhiều khối hơn đến từ một vài nhóm thợ đào lớn” can mean a larger absolute number of blocks, rather than a larger share of the blocks from those groups.  
  Proposed fix: Hay khi một vài nhóm thợ đào lớn tạo ra tỷ trọng cao hơn trong tổng số khối?
- **F33** (major, segment 17): “Phí ở đầu rẻ” is an opaque calque in a signpost that has not yet explained the fee range.  
  Proposed fix: Bên dưới: vì sao các mức phí thấp có thể đã thay đổi nhiều nhất tính theo phần trăm, và những gì dữ liệu không thể cho biết.
- **F34** (major, segment 21): “Đầu rẻ thay đổi nhiều nhất” makes an undefined ‘end’ the thing that changed, rather than identifying the low fee rates.  
  Proposed fix: và tính theo phần trăm, các tỷ lệ phí thấp thay đổi nhiều nhất.
- **F35** (major, segment 23): “Mức phí ở giữa của Bitcoin” does not clearly identify the typical fee in the standalone chart title.  
  Proposed fix: Mức phí điển hình của Bitcoin cao hơn khoảng 36% khi số lô giao dịch mỗi ngày ít hơn 10%
- **F36** (major, segment 26): “Đầu rẻ” is an opaque chart label and does not name the low fee cutoff.  
  Proposed fix: Ngưỡng phí thấp (mốc 10%)
- **F37** (major, segment 28): “Đầu đắt” is an opaque chart label and does not name the high fee cutoff.  
  Proposed fix: Ngưỡng phí cao (mốc 90%)
- **F38** (major, segment 31): “Đầu rẻ” is an opaque chart label and does not name the low fee cutoff.  
  Proposed fix: Ngưỡng phí thấp (mốc 10%)
- **F39** (major, segment 33): “Đầu đắt” is an opaque chart label and does not name the high fee cutoff.  
  Proposed fix: Ngưỡng phí cao (mốc 90%)
- **F40** (major, segment 35): “Một phần mười rẻ nhất ... của dung lượng một khối” makes block space itself sound cheap or expensive, rather than explaining that the cutoffs are set by the fee rates of the transactions using that space.  
  Proposed fix: Ở ngưỡng phí thấp, tỷ lệ phí cao hơn khoảng 79%; ở ngưỡng phí cao, cao hơn khoảng 16%. Hai ngưỡng này là các tỷ lệ phí phân định hai phần dung lượng khối: phần do các giao dịch có tỷ lệ phí thấp nhất sử dụng và phần do các giao dịch có tỷ lệ phí cao nhất sử dụng, mỗi phần chiếm một phần mười dung lượng khối.
- **F41** (major, segment 40): “Đầu rẻ” is an opaque chart label and does not name the low fee cutoff.  
  Proposed fix: Ngưỡng phí thấp (mốc 10%)
- **F42** (major, segment 44): “Đầu đắt” is an opaque chart label and does not name the high fee cutoff.  
  Proposed fix: Ngưỡng phí cao (mốc 90%)
- **F43** (major, segment 48): “Thị trường phí không phải một mức giá duy nhất” equates a market with a price, and “mỗi đơn vị chỗ” does not clearly identify what the fee is priced per unit of.  
  Proposed fix: Không có một mức giá duy nhất trên thị trường phí. Một số giao dịch đề nghị mức phí thấp trên mỗi đơn vị dung lượng khối; số khác đề nghị mức phí cao.
- **F44** (major, segment 48): “Một phần mười rẻ nhất của dung lượng một khối ... lấy giá trị điển hình qua các khối” obscures what is ranked and what is summarized: the cutoff is found within each block, then the typical cutoff across blocks is used.  
  Proposed fix: Ngưỡng phí thấp ở đây là tỷ lệ phí phân định phần dung lượng khối mà các giao dịch có tỷ lệ phí thấp nhất sử dụng, chiếm một phần mười dung lượng khối. Đây là một ngưỡng, không phải mức trung bình; chúng tôi lấy giá trị điển hình của ngưỡng này trên các khối.
- **F45** (major, segment 53): In the alt text, “trên mỗi đơn vị không gian” does not anchor the unit to block space, and “các chu kỳ càng chậm” leaves unclear what slows down.  
  Proposed fix: Trong số 124 chu kỳ hai tuần từ 2016 đến 2024 mà Bitcoin tạo ít khối (lô giao dịch) hơn mỗi ngày, có 78 chu kỳ mà mức phí điển hình trên mỗi đơn vị dung lượng khối tăng. Chấm càng về bên phải thì nhịp tạo khối trong chu kỳ đó càng chậm.
- **F46** (major, segment 68): In the alt text, “trên mỗi đơn vị không gian” does not anchor the unit to block space, and “các chu kỳ càng chậm” leaves unclear what slows down.  
  Proposed fix: Trong số 124 chu kỳ hai tuần từ 2016 đến 2024 mà Bitcoin tạo ít khối (lô giao dịch) hơn mỗi ngày, có 78 chu kỳ mà mức phí điển hình trên mỗi đơn vị dung lượng khối tăng. Chấm càng về bên phải thì nhịp tạo khối trong chu kỳ đó càng chậm.
- **F47** (major, segment 87): “Việc đặt giá” can mean setting a price, rather than bidding by offering a fee for space in a block.  
  Proposed fix: Việc đề nghị mức phí để có chỗ trong khối, việc chọn giao dịch nào được đưa vào khối và việc giữ lại chỗ trong khối đều là những cơ chế có thể xảy ra ở đây; không cơ chế nào được quan sát thấy.
- **F48** (critical, segment 120): “Coin nhỏ gánh phí nhiều hơn hẳn so với giá trị” can say that small coins incur fees exceeding their own value. The cited finding compares their share of fees with their share of value.  
  Proposed fix: [Trên Bitcoin, tỷ trọng phí của các coin nhỏ cao hơn nhiều so với tỷ trọng giá trị của chúng]
- **F49** (critical, segment 124): “Mức phí ở gần thấp nhất” substitutes the fee amount for the fee rate that defines the comparison.  
  Proposed fix: Trong giai đoạn 2023–25, khi tỷ lệ phí gần mức thấp nhất, các coin nhỏ nhất có di chuyển thường xuyên hơn so với lúc phí cao hơn không?
- **F50** (critical, segment 124): The bracketed Vietnamese title omits “In 2014–25,” even though the dates remain in the English link. “Được chi tiêu nhiều hơn” can also read as a greater amount spent, rather than more frequent movement.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch về tần suất đã thu hẹp]
- **F51** (critical, segment 125): “Các coin dưới 0,01 BTC” and “tuổi của coin” replace transaction outputs with coins. “Mức phí thấp nhất” also replaces the fee rate with the fee amount, changing which periods qualify.  
  Proposed fix: Sau khi tính đến tuổi của các đầu ra (output), những đầu ra dưới 0,01 BTC có được chi tiêu thường xuyên hơn trong các chu kỳ hai tuần có tỷ lệ phí thấp nhất không?
- **F52** (major, segment 230): “144 khối ... ổn định” attaches stability to the blocks rather than the production pace, and “các chu kỳ ... chạy cao hơn nhiều và thấp hơn nhiều” does not tell a standalone reader what the line measures.  
  Proposed fix: Các quy tắc của Bitcoin đặt mục tiêu duy trì nhịp tạo 144 khối (lô giao dịch) mỗi ngày. Đường trên biểu đồ cho thấy trong các chu kỳ hai tuần từ 2016 đến 2024, số khối thực tế mỗi ngày có lúc cao hơn nhiều, có lúc thấp hơn nhiều so với mục tiêu đó.
- **F53** (major, segment 232): “144 khối ... ổn định” attaches stability to the blocks rather than the production pace, and “các chu kỳ ... chạy cao hơn nhiều và thấp hơn nhiều” does not tell a standalone reader what the line measures.  
  Proposed fix: Các quy tắc của Bitcoin đặt mục tiêu duy trì nhịp tạo 144 khối (lô giao dịch) mỗi ngày. Đường trên biểu đồ cho thấy trong các chu kỳ hai tuần từ 2016 đến 2024, số khối thực tế mỗi ngày có lúc cao hơn nhiều, có lúc thấp hơn nhiều so với mục tiêu đó.
- **F54** (major, segment 241): “Đầu rẻ thay đổi nhiều nhất” leaves the subject of the heading unclear: the thing that changed was the low fee rate.  
  Proposed fix: Các tỷ lệ phí thấp thay đổi nhiều nhất tính theo phần trăm
- **F55** (critical, segment 249): “Các nhóm khai thác (pool) lớn chiếm tỷ trọng khối lớn hơn” changes the title’s comparison from bigger mining groups to a larger block share for groups already described as large.  
  Proposed fix: Không thấy rõ phí Bitcoin tăng nhiều hơn khi các khối đầy hơn hoặc khi các nhóm khai thác lớn hơn
- **F56** (critical, segment 251): “Tạo ra nhiều khối hơn trong số đó” can be read as a higher block count rather than a higher share of blocks. In this standalone alt text, “Bitcoin chạy chậm” also leaves the reader to guess what slowed down.  
  Proposed fix: Các chấm kèm khoảng giá trị mà dữ liệu chưa loại trừ, từ 2016 đến 2024: khi Bitcoin tạo khối chậm, không thấy rõ phí tăng nhiều hơn nếu các khối (lô giao dịch) đầy hơn hoặc nếu một vài nhóm khai thác lớn tạo ra tỷ trọng cao hơn trong tổng số khối.
- **F57** (critical, segment 257): “Tạo ra nhiều khối hơn trong số đó” can be read as a higher block count rather than a higher share of blocks. In this standalone alt text, “Bitcoin chạy chậm” also leaves the reader to guess what slowed down.  
  Proposed fix: Các chấm kèm khoảng giá trị mà dữ liệu chưa loại trừ, từ 2016 đến 2024: khi Bitcoin tạo khối chậm, không thấy rõ phí tăng nhiều hơn nếu các khối (lô giao dịch) đầy hơn hoặc nếu một vài nhóm khai thác lớn tạo ra tỷ trọng cao hơn trong tổng số khối.
- **F58** (major, segment 278): “Tỷ lệ phí ở đầu rẻ bằng không” drops the distinction between the recorded measure and an unqualified claim that the fee rate was zero. “Mức sàn đã có tác dụng ràng buộc” also obscures the limitation: the counts do not show that a floor prevented rates from going lower.  
  Proposed fix: Phần lớn các cặp của năm 2026 bị loại vì tỷ lệ phí ở ngưỡng thấp được ghi nhận là bằng không trong một hoặc cả hai giai đoạn. Không con số nào trong hai con số này cho thấy mức sàn đã ngăn tỷ lệ phí xuống thấp hơn.
- **F59** (major, segment 283): “Việc đặt giá” can mean setting a price, rather than bidding by offering a fee for space in a block.  
  Proposed fix: Việc đề nghị mức phí để có chỗ trong khối, việc chọn giao dịch nào được đưa vào khối và việc giữ lại chỗ trong khối đều là những cơ chế có thể xảy ra ở đây; không cơ chế nào được quan sát thấy.
- **F60** (major, segment 284): “Đánh vào các giao dịch rẻ nhất” suggests deliberately targeting those transactions. The English describes which transactions could be affected first, not which ones miners would intend to target. Bare “pool” also breaks with the established “nhóm khai thác.”  
  Proposed fix: Nếu thợ đào hoặc nhóm khai thác giữ lại chỗ trong khối, điều đó cũng có thể làm phí tăng và ảnh hưởng trước hết đến các giao dịch có mức phí thấp nhất.

## Minimal-diff review, 2027-01-01

Segments [121, 125, 294, 295] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The Vietnamese rendering of the linked study title in segment 125 needs to retain the period covered by the finding.

- **F61** (critical, segment 125): The Vietnamese title starts with “Các coin bitcoin lớn” and omits “In 2014–25.” The dates are still visible in the English link, but the Vietnamese rendering does not state the period the finding covers.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin bitcoin lớn được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp]
