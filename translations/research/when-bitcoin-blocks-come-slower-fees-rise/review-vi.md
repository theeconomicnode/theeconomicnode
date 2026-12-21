# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `14f74983b88e862338eb5b65f46a80bf64bef0f4904519be580ee9d24c660558`; 40609 tokens in, 14599 out; about $0.11.

## Verdict

Only after the fixes below. Several chart texts and table headings can be read as referring to less than 10% of the original block count, rather than a 10% reduction. The translation also needs to distinguish fee rates from total fees in standalone texts and preserve the scope of the study’s unresolved results and validation limits.

## Findings

- **F1** (major, segment 1): “Bitcoin đôi khi chạy chậm” can read as a software slowdown or slow transaction processing. The title needs to make clear that the question is about the pace of block production.  
  Proposed fix: Có những lúc Bitcoin tạo khối chậm hơn. Khi đó phí có tăng không?
- **F2** (major, segment 2): “Mức tập trung khai thác” drops the reference to mining pools. In this standalone description, “tỷ lệ phí” also does not tell readers that the measured price is per unit of block space.  
  Proposed fix: Từ năm 2016 đến năm 2024, mức phí trên mỗi đơn vị dung lượng khối của Bitcoin tăng khi khối được tạo chậm hơn và giảm khi khối được tạo nhanh hơn. Mức thay đổi lớn nhất nằm ở nhóm phí thấp. Chưa xác định liệu độ đầy của khối hay mức độ tập trung khai thác vào một vài nhóm thợ đào có làm thay đổi phản ứng đó hay không.
- **F3** (major, segment 4): “Bitcoin đôi khi chạy chậm” can read as a software slowdown or slow transaction processing rather than slower block production.  
  Proposed fix: Có những lúc Bitcoin tạo khối chậm hơn. Khi đó phí có tăng không?
- **F4** (major, segment 5): “Một chuyến phà dự định chạy một số chuyến” makes a single crossing, rather than the ferry, the thing that makes multiple trips.  
  Proposed fix: Hãy hình dung một chiếc phà chạy theo lịch với số chuyến cố định mỗi ngày, nhưng không phải ngày nào cũng chạy đủ chuyến.
- **F5** (major, segment 6): “Có những giai đoạn hai tuần tạo ra nhiều khối hơn” makes the periods the producers of blocks. “Ít chỗ hơn xuất hiện” obscures that fewer blocks provide less room for transactions.  
  Proposed fix: Trong một số giai đoạn hai tuần, Bitcoin tạo ra nhiều khối hơn; trong những giai đoạn khác, Bitcoin tạo ra ít khối hơn. Ít khối hơn nghĩa là mỗi ngày có ít chỗ hơn cho giao dịch.
- **F6** (major, segment 10): “Đầu rẻ của thị trường phí tăng nhiều nhất” is an opaque calque and does not say what increased. The standalone finding needs to identify a price per unit of block space, not a fee total or percentage.  
  Proposed fix: <b>Từ năm 2016 đến năm 2024, mức phí trên mỗi đơn vị dung lượng khối cao hơn trong những giai đoạn Bitcoin tạo ra ít khối hơn mỗi ngày. Mức tăng lớn nhất nằm ở nhóm có mức phí thấp.</b>
- **F7** (major, segment 14): “Các tỷ lệ rẻ nhất” does not clearly identify fee rates. “Một phần mười chỗ rẻ nhất” can be read as a tenth of the cheapest space rather than the cheapest tenth of all the space in each block.  
  Proposed fix: <b>Các mức phí thấp nhất trên mỗi đơn vị dung lượng khối tăng nhiều nhất.</b> Từ năm 2016 đến năm 2024, khi nhịp tạo khối chậm hơn 10%, mức phí trên mỗi đơn vị dung lượng ở một phần mười dung lượng có mức phí thấp nhất của mỗi khối cao hơn khoảng 79%. Ở một phần mười dung lượng có mức phí cao nhất, mức tăng là khoảng 16%.
- **F8** (major, segment 15): “Hai điều chúng tôi không giải quyết được” sounds like two practical problems the researchers could not solve. The limitation concerns two empirical questions the data did not answer.  
  Proposed fix: Đổi tiêu đề thành <b>Hai câu hỏi chúng tôi chưa trả lời được.</b> và câu cuối thành “Dữ liệu không cho phép xác định câu trả lời cho cả hai câu hỏi này.”
- **F9** (major, segment 18): “Đầu rẻ tăng” leaves it unclear what increased. The proposed explanation concerns fee rates at the low end.  
  Proposed fix: Phần dưới trình bày một lý do có thể giải thích vì sao mức phí trên mỗi đơn vị dung lượng tăng nhiều nhất ở nhóm phí thấp, và vì sao dữ liệu chưa cho phép phân biệt cạnh tranh thông thường với việc thợ đào giữ lại chỗ.
- **F10** (major, segment 22): “Một dạng quan sát” makes the 2016–2024 pattern sound like a type of observation, and “đầu rẻ thay đổi” does not identify what changed.  
  Proposed fix: Trong những năm chúng tôi nghiên cứu, mức phí trên mỗi đơn vị dung lượng khối cao hơn vào những lúc nhịp tạo khối trước đó chậm, và nhóm mức phí thấp thay đổi nhiều nhất. Đó là quy luật quan sát được trong giai đoạn từ năm 2016 đến năm 2024.
- **F11** (critical, segment 24): “Có ít hơn 10% số khối mỗi ngày” can mean that fewer than 10% of the daily blocks remained. The comparison is a 10% decrease in blocks per day.  
  Proposed fix: Khi số khối Bitcoin mỗi ngày giảm 10%, mức phí điển hình trên mỗi đơn vị dung lượng khối cao hơn khoảng 36%
- **F12** (critical, segment 25): “Có ít hơn 10% số khối mỗi ngày so với giai đoạn liền trước” can mean a daily count below 10% of the previous period’s count.  
  Proposed fix: Mức phí trên mỗi đơn vị dung lượng khối Bitcoin cao hơn bao nhiêu trong những giai đoạn hai tuần có số khối mỗi ngày giảm 10% so với giai đoạn liền trước, 2016–2024
- **F13** (critical, segment 26): “Có ít hơn 10% số khối mỗi ngày” can mean below 10% of the baseline. The standalone labels “đầu rẻ” and “đầu đắt” do not identify the low and high fee-rate groups.  
  Proposed fix: Nguồn cung khối Bitcoin và mức phí trên mỗi đơn vị dung lượng khối: biểu đồ cột cho thấy mức phí cao hơn bao nhiêu trong các giai đoạn hai tuần có số khối mỗi ngày giảm 10%, từ năm 2016 đến năm 2024. Mỗi cột có một khoảng ước lượng 95%: nhóm phí thấp +79% (46% đến 104%), nhóm giữa, tức mức phí điển hình, +36% (21% đến 46%), nhóm phí cao +16% (8% đến 24%).
- **F14** (major, segment 27): “Đầu rẻ” is not a clear Vietnamese chart label for the low end of the fee-rate distribution.  
  Proposed fix: Nhóm mức phí thấp
- **F15** (major, segment 29): “Đầu đắt” is not a clear Vietnamese chart label for the high end of the fee-rate distribution.  
  Proposed fix: Nhóm mức phí cao
- **F16** (major, segment 30): “Khoảng mà dữ liệu để ngỏ (95%)” is a calque that makes it hard to tell what the thin lines represent.  
  Proposed fix: Các cột bắt đầu từ số không. Các đường mảnh thể hiện khoảng ước lượng 95%.
- **F17** (critical, segment 31): “Có ít hơn 10% số khối mỗi ngày” can mean below 10% of the baseline. The standalone labels “đầu rẻ” and “đầu đắt” do not identify the low and high fee-rate groups.  
  Proposed fix: Nguồn cung khối Bitcoin và mức phí trên mỗi đơn vị dung lượng khối: biểu đồ cột cho thấy mức phí cao hơn bao nhiêu trong các giai đoạn hai tuần có số khối mỗi ngày giảm 10%, từ năm 2016 đến năm 2024. Mỗi cột có một khoảng ước lượng 95%: nhóm phí thấp +79% (46% đến 104%), nhóm giữa, tức mức phí điển hình, +36% (21% đến 46%), nhóm phí cao +16% (8% đến 24%).
- **F18** (major, segment 32): “Đầu rẻ” is not a clear Vietnamese chart label for the low end of the fee-rate distribution.  
  Proposed fix: Nhóm mức phí thấp
- **F19** (major, segment 34): “Đầu đắt” is not a clear Vietnamese chart label for the high end of the fee-rate distribution.  
  Proposed fix: Nhóm mức phí cao
- **F20** (major, segment 35): “Khoảng để ngỏ (95%)” does not clearly label the thin lines as uncertainty intervals around the estimates.  
  Proposed fix: Các đường mảnh: khoảng ước lượng 95%.
- **F21** (critical, segment 36): “Có ít hơn 10% số khối mỗi ngày” can mean below 10% of the previous daily count. “Đầu rẻ” and “đầu đắt” also obscure which estimates apply to low and high fee rates.  
  Proposed fix: <b>Cách đọc:</b> trong những giai đoạn hai tuần có số khối mỗi ngày giảm 10% so với giai đoạn liền trước, mức phí điển hình trên mỗi đơn vị dung lượng khối cao hơn khoảng 36%. Mức tăng là khoảng 79% ở nhóm phí thấp và khoảng 16% ở nhóm phí cao. Các đường mảnh thể hiện khoảng ước lượng của từng con số.
- **F22** (major, segment 40): The standalone table heading “Khoảng 95%” can mean “about 95%” rather than a 95% interval.  
  Proposed fix: Khoảng ước lượng 95%
- **F23** (major, segment 49): “Điểm một phần mười rẻ nhất” does not clearly identify a cutoff in the distribution of fee rates by block space. It can be read as a rate for the whole cheapest tenth.  
  Proposed fix: Nhóm phí thấp thay đổi nhiều hơn hẳn: mức phí trên mỗi đơn vị dung lượng cao hơn khoảng 79% khi nhịp tạo khối chậm hơn 10%, so với khoảng 16% ở nhóm phí cao. Mức phí đại diện cho nhóm phí thấp được lấy tại ranh giới của một phần mười dung lượng có mức phí thấp nhất trong mỗi khối.
- **F24** (critical, segment 50): “Có thể phải nâng giá” adds possible necessity to a hypothesis that some senders may raise their bids. “Dù thế nào” also makes the higher bidders’ counterfactual broader than the English.  
  Proposed fix: Một lý do khả dĩ: khi chỗ trong khối khan hiếm, các giao dịch đặt mức phí thấp nhất có thể là những giao dịch đầu tiên bị loại, nên người gửi có thể đưa ra mức phí cao hơn. Giao dịch của những người đã đặt mức phí cao hơn có thể vẫn được đưa vào khối mà không cần tăng mức phí. Chúng tôi không kiểm định điều đó.
- **F25** (major, segment 54): “Các điểm dốc lên về bên phải” assigns a slope to individual points rather than describing the overall pattern of the scatter.  
  Proposed fix: Thay “các điểm dốc lên về bên phải” bằng “đám điểm có xu hướng đi lên về phía bên phải”.
- **F26** (critical, segment 55): “Ít hơn 20%” can label everything below 20%, rather than the tick for a 20% decrease from the previous period.  
  Proposed fix: Giảm 20%
- **F27** (critical, segment 56): “Ít hơn 10%” can mean below 10%, rather than a 10% decrease.  
  Proposed fix: Giảm 10%
- **F28** (critical, segment 58): “Nhiều hơn 20%” can mean above 20%, rather than a 20% increase.  
  Proposed fix: Tăng 20%
- **F29** (major, segment 68): “Dạng trung bình” does not identify the orange line as the average trend. “Ngoài rìa ... tại rìa” does not clearly explain that three off-scale pairs are plotted at the edge.  
  Proposed fix: Đường màu cam: xu hướng trung bình. 3 cặp nằm ngoài phạm vi hiển thị được vẽ ở mép biểu đồ.
- **F30** (major, segment 69): “Các điểm dốc lên về bên phải” assigns a slope to individual points rather than describing the overall pattern of the scatter.  
  Proposed fix: Thay “các điểm dốc lên về bên phải” bằng “đám điểm có xu hướng đi lên về phía bên phải”.
- **F31** (critical, segment 70): “Ít hơn 20%” can mean below 20%, rather than a 20% decrease.  
  Proposed fix: Giảm 20%
- **F32** (critical, segment 72): “Nhiều hơn 20%” can mean above 20%, rather than a 20% increase.  
  Proposed fix: Tăng 20%
- **F33** (major, segment 82): “Dạng trung bình” does not tell the reader that the line shows the average trend across the plotted pairs.  
  Proposed fix: Đường màu cam: xu hướng trung bình. 3 cặp được vẽ ở mép biểu đồ.
- **F34** (critical, segment 83): “Có ít hơn 10% số khối mỗi ngày” can mean below 10% of the previous count. “Dạng trung bình” obscures what the fitted line shows.  
  Proposed fix: Đường màu cam thể hiện xu hướng trung bình sau khi tính đến biến động giá: mức phí điển hình cao hơn khoảng 36% khi số khối mỗi ngày giảm 10%.
- **F35** (major, segment 85): “Tỷ lệ phí ở một phần mười rẻ nhất ... ở một phần mười đắt nhất” can be read as rates for whole groups. The file contains changes at the percentile cutoffs.  
  Proposed fix: Sau liên kết, dùng “: với mỗi cặp giai đoạn, tệp ghi mức thay đổi của số khối mỗi ngày và của tỷ lệ phí tại ranh giới của một phần mười dung lượng có mức phí thấp nhất, tại trung vị và tại ranh giới của một phần mười dung lượng có mức phí cao nhất, đều tính theo log.”
- **F36** (major, segment 88): “Pool” is introduced without saying it is a group of miners, which obscures the alternative explanation for a general reader. “Nối hai thứ này với nhau” leaves it unclear what relationship the common influence could produce.  
  Proposed fix: Dùng “Việc thợ đào hoặc nhóm thợ đào (pool) giữ lại chỗ trong khối cũng có thể làm phí tăng và tác động trước tiên đến các giao dịch có mức phí thấp nhất. Một yếu tố tác động đồng thời đến hoạt động khai thác và nhu cầu giao dịch, chẳng hạn một đợt hoạt động tăng vọt khi giá biến động, cũng có thể tạo ra mối liên hệ giữa nhịp tạo khối và phí.”
- **F37** (major, segment 103): “Khi mức sàn phí có tác dụng” could mean whenever the floor has any effect. “Binds” is the narrower condition that the floor is actually limiting how low fees can go.  
  Proposed fix: Khi mức sàn không cho phí giảm thêm, bao nhiêu dung lượng khối không được sử dụng, và ai trả cao hơn mức sàn?
- **F38** (major, segment 107): The first use of “sats” leaves the unit undefined. The required gloss appears only later, in segment 210.  
  Proposed fix: Khoản phí mà một giao dịch đề nghị cho mỗi đơn vị dung lượng khối mà giao dịch đó sử dụng, tính bằng sats trên mỗi byte ảo (một sat là một phần trăm triệu của một bitcoin). Một giao dịch lớn hơn trả tổng cộng nhiều hơn với cùng một tỷ lệ phí.
- **F39** (critical, segment 111): “Việc hạn chế sẽ làm phí nhạy hơn” uses a future construction without the explicit condition required for the prediction. “Phép kiểm định chưa giải quyết được dự đoán” also fails to state the unresolved result clearly.  
  Proposed fix: Không. Điều này cũng không cho thấy họ không làm vậy. Chúng tôi kiểm định dự đoán sau: nếu thợ đào hạn chế chỗ trong khối, thì phí sẽ nhạy hơn với thay đổi về nguồn cung khối khi hoạt động khai thác tập trung hơn. Kết quả kiểm định vẫn chưa xác định được liệu dự đoán đó có đúng hay không, và không có gì ở đây đo lường ý định của bất kỳ ai.
- **F40** (major, segment 117): “Bộ chạy riêng” is an opaque calque in the FAQ. The disclosure is that the 2027 test will have its own script and rules, set before those periods are examined.  
  Proposed fix: Phép kiểm định trên các chu kỳ của năm 2027 sẽ có tập lệnh riêng và các quy tắc được ấn định trước khi những chu kỳ đó được xem xét. Kết quả sẽ được công bố dưới dạng một phiên bản mới có ghi ngày, còn phiên bản này vẫn được giữ lại.
- **F41** (critical, segment 130): “Tạo ra ít hơn 10% số khối mỗi ngày” can mean production below 10% of the baseline. “Khoảng 95% từ 21% đến 46%” can also be read as “about 95%,” rather than the level of the interval.  
  Proposed fix: <b>Phát hiện, nêu chính xác:</b> từ năm 2016 đến năm 2024, khi số khối Bitcoin được tạo ra mỗi ngày giảm 10%, tỷ lệ phí điển hình (trung vị) cao hơn khoảng 36% (khoảng ước lượng 95%: 21% đến 46%), cao hơn khoảng 79% tại mốc phân vị của một phần mười dung lượng có mức phí thấp nhất (46% đến 104%) và cao hơn khoảng 16% tại mốc phân vị của một phần mười dung lượng có mức phí cao nhất (8% đến 24%), sau khi tính đến biến động giá bitcoin.
- **F42** (major, segment 131): “Chưa giải quyết được” is used as the H2 and H3 result class instead of the glossary’s “chưa xác định,” making these decisions inconsistent with the fixed terminology. The duplicated “theo kịch bản” also obscures the two H3 entries.  
  Proposed fix: Dùng “<b>chưa xác định</b>” cho nhãn H2. Viết phần kết quả H3 là “kịch bản cận dưới: +44% (-13% đến +148%), chưa xác định; kịch bản cận trên: +28% (+12% đến +199%), ngược chiều; kết quả chung: <b>chưa xác định</b>.”
- **F43** (critical, segment 133): “Thu hẹp kết luận về mối quan hệ và mức đầy” can mean narrowing claims about those two topics rather than restricting the conclusion to those topics at that stage of the rule. “Bổ sung kết quả” understates that H1b qualifies the relationship reported in the conclusion. “Chưa giải quyết được” also departs from the fixed status wording.  
  Proposed fix: Dùng “vẫn chưa xác định” trong phần in đậm. Thay đoạn áp dụng quy tắc bằng “Theo quy tắc diễn giải đã ấn định trước (nếu H3 chưa xác định, chỉ xét mối quan hệ và mức đầy trong kết luận, rồi điều chỉnh kết luận theo H2 và H1b), nhận định về mức đầy bị bỏ vì H2 không được ủng hộ. Kết luận giữ lại mối quan hệ và nêu rõ rằng phản ứng mạnh hơn ở nhóm phí thấp, theo kết quả H1b đã định trước và được ủng hộ. Mức đầy không được báo cáo như một phát hiện.”
- **F44** (major, segment 134): The definition of the protocol’s formal classes names “chưa giải quyết được” instead of the fixed Vietnamese label for “unresolved.”  
  Proposed fix: Dùng “chưa xác định” trong danh sách các lớp kết quả.
- **F45** (critical, segment 137): “Không có dữ liệu giữ lại để xác nhận” says there was no held-out data, rather than saying that this run was not a confirmation on held-out data. “Trình chạy một năm” can also suggest a program that runs for a year rather than a script for a one-year data window.  
  Proposed fix: Dùng tiêu đề <b>Không kiểm định mù, không phải xác nhận bằng dữ liệu giữ lại:</b> và thay “Trình chạy một năm” bằng “Tập lệnh kiểm định dành cho dữ liệu của một năm”.
- **F46** (critical, segment 138): “Đã xem các phiên 1–3” does not clearly disclose that the exploration results were already known when the thresholds were set. “Điều sẽ làm thay đổi” presents the criterion as a future event rather than a hypothetical change in interpretation.  
  Proposed fix: <b>Các ngưỡng đặt sau khi khám phá:</b> các ngưỡng xác định mức tác động đủ lớn về mặt kinh tế (−0,5 cho H1; 25% của độ dốc cho H2 và H3) được đặt sau khi chúng tôi đã xem kết quả của các phiên 1–3. Các ngưỡng dựa trên mức tác động đủ để làm thay đổi cách diễn giải về mặt kinh tế, nhưng không được ấn định một cách mù.
- **F47** (major, segment 139): “Được đánh giá bằng khoảng 95% riêng của nó” can read as each hypothesis being judged on about 95% of something. The limitation concerns separate, non-simultaneous statistical intervals.  
  Proposed fix: <b>Không điều chỉnh cho đa kiểm định:</b> mỗi giả thuyết được đánh giá theo khoảng ước lượng 95% riêng. Các khoảng này không bảo đảm mức 95% đồng thời cho tất cả các phát hiện.
- **F48** (major, segment 142): “Việc gộp giao dịch của sàn” can mean grouping already distinct transactions. Exchange batching here means combining payouts into a single transaction, not grouping transactions as blocks do.  
  Proposed fix: Thay “việc gộp giao dịch của sàn” bằng “việc các sàn gộp nhiều khoản thanh toán vào cùng một giao dịch”.
- **F49** (major, segment 146): “Những gì chuỗi cho thấy” introduces the bare term “chuỗi” before it has been glossed. A general reader may not know which record an observation counts from.  
  Proposed fix: Thay “quan sát đếm những gì chuỗi cho thấy” bằng “quan sát là việc đếm những gì được ghi trên chuỗi khối Bitcoin (blockchain)”.
- **F50** (major, segment 149): “Chưa phân định” makes the same formal status look different from the status elsewhere on the page and does not use the glossary term.  
  Proposed fix: <b>Chưa xác định</b>
- **F51** (major, segment 150): “Chưa phân định” uses a different label for the same formal status, both in the header and in the application of the decision rule.  
  Proposed fix: Dùng <b>Chưa xác định</b> trong tiêu đề và “kết quả chung là chưa xác định theo quy tắc đã định trước” ở cuối câu.
- **F52** (major, segment 161): “Bị mâu thuẫn” is a calque that leaves unclear what contradicts what in the decision rule.  
  Proposed fix: H1b: độ dốc tại p10 trừ độ dốc tại p90. Kết quả ủng hộ giả thuyết nếu cận trên &lt; 0 và đi ngược giả thuyết nếu cận dưới &gt; 0
- **F53** (major, segment 166): “Chưa giải quyết được” is not the fixed label for the unresolved H2 decision.  
  Proposed fix: <b>chưa xác định</b>
- **F54** (major, segment 167): “Nhất quán” can suggest agreement between the two estimates, whereas this decision class means agreement with the restriction prediction. The fallback class also uses the wrong fixed label.  
  Proposed fix: Năm lớp loại trừ lẫn nhau cho mỗi kịch bản; kết quả chung chỉ là “phù hợp với dự đoán về hạn chế không gian” nếu cả hai kịch bản đều cho tương tác đủ lớn về mặt kinh tế và cùng chiều với dự đoán đó; chỉ là “không được ủng hộ” nếu cả hai đều thuộc diện ngược chiều hoặc không có tương tác đủ lớn về mặt kinh tế; các trường hợp khác là “chưa xác định”.
- **F55** (major, segment 168): “Chưa giải quyết được” is not the fixed label for the lower-bound result.  
  Proposed fix: Kịch bản cận dưới: +44% (-13% đến +148%), chưa xác định. Kịch bản cận trên: +28% (+12% đến +199%), ngược chiều
- **F56** (major, segment 169): “Chưa giải quyết được” is not the fixed label for the unresolved H3 decision.  
  Proposed fix: <b>chưa xác định</b>
- **F57** (critical, segment 176): “Có ít hơn 10% số khối mỗi ngày” can mean below 10% of the daily block count, giving the table the wrong comparison.  
  Proposed fix: Tỷ lệ phí khi số khối mỗi ngày giảm 10%
- **F58** (critical, segment 186): “Có ít hơn 10% số khối mỗi ngày” can mean below 10% of the daily count. The formula applies to a reduction of 10%, not a reduction to below 10%.  
  Proposed fix: Cột cuối chuyển độ dốc sang cách diễn đạt trong bài: khi số khối mỗi ngày giảm 10%, tỷ lệ phí thay đổi 100 × (0,9<sup>b</sup> − 1) phần trăm.
- **F59** (critical, segment 199): “Mỗi khối ... là một thợ đào riêng” states an identity rather than an assignment assumption. The distinction matters because the two scenarios do not identify the miners or give bounds on true concentration.  
  Proposed fix: Kịch bản cận dưới: gán mỗi khối không có thẻ hoặc có thẻ không khớp cho một thợ đào riêng. Kịch bản cận trên: gán tất cả các khối đó cho cùng một thợ đào riêng. Đây là các kịch bản gán có điều kiện, không phải các cận của độ tập trung thực: nếu gán các khối không có thẻ cho pool lớn nhất đã biết thì chỉ số sẽ cao hơn.
- **F60** (critical, segment 200): “Không cho biết gì về nguồn cung” makes a categorical claim that the measure contains no information about supply. The English says it was not informative as a supply measure for this interpretation because it is driven by demand.  
  Proposed fix: <b>Không dùng để diễn giải:</b> chỉ số tổng trọng lượng khối đã sử dụng mỗi ngày, được ghi lại trong giai đoạn khám phá. Chỉ số này không hữu ích trong vai trò thước đo nguồn cung vì chịu sự chi phối của nhu cầu.
- **F61** (major, segment 208): “Mà bất kỳ trình khám phá khối nào cũng hiển thị” can attach to the elapsed days or the computed rate. The explorer shows the timestamps used as inputs.  
  Proposed fix: <b>Một cách kiểm tra bạn có thể làm mà không cần tệp của chúng tôi:</b> lấy 2.015 chia cho số ngày giữa hai dấu thời gian của khối đầu và khối cuối trong chu kỳ để tính số khối mỗi ngày. Bất kỳ trình khám phá khối nào cũng hiển thị hai dấu thời gian đó.
- **F62** (major, segment 226): “Đầu rẻ” and “đầu đắt” are opaque names for two of the three measurement points. The comparison is by price per unit of space, not by the total fee of a transaction.  
  Proposed fix: Chúng tôi đo phản ứng tại ba điểm: nhóm phí thấp (tỷ lệ phí của một phần mười dung lượng có mức phí thấp nhất trong mỗi khối), nhóm giữa và nhóm phí cao (tỷ lệ phí của một phần mười dung lượng có mức phí cao nhất).
- **F63** (major, segment 227): “Đầu rẻ biến động” can suggest that the low end was more volatile rather than that the fee rate at that end increased more in the comparison. The low and high ends are also left as calques.  
  Proposed fix: Mức phí trên mỗi đơn vị dung lượng tăng nhiều hơn hẳn ở nhóm phí thấp. Khi nhịp tạo khối chậm hơn 10%, mức phí ở nhóm thấp cao hơn khoảng 79% (khoảng ước lượng 46% đến 104%); ở nhóm giữa khoảng 36%; ở nhóm cao khoảng 16% (khoảng ước lượng 8% đến 24%). Chênh lệch giữa nhóm phí thấp và nhóm phí cao vẫn xuất hiện trong mọi cách chúng tôi chạy phép kiểm định.
- **F64** (major, segment 228): “Các giao dịch ... bị đẩy ra, nên chúng phải trả giá cao hơn” can read as transactions already included being removed and then paying a higher fee. The mechanism described is exclusion during selection followed by a higher bid to get in.  
  Proposed fix: Khi chỗ trong khối khan hiếm, các giao dịch có mức phí thấp nhất là những giao dịch đầu tiên không được chọn, nên người gửi phải đưa ra mức phí cao hơn để giao dịch được đưa vào khối. Những giao dịch vốn đã trả mức phí cao thì vẫn được đưa vào.
- **F65** (critical, segment 232): “Nếu có gì thì” is an opaque literal translation of “if anything” and makes the qualification of the weaker-response estimate hard to recover. The final result should use the fixed unresolved label.  
  Proposed fix: Dùng “Theo cả hai cách đo, các ước lượng đều đi ngược chiều dự đoán về hạn chế không gian: nếu có xu hướng nào, thì đó là phản ứng yếu hơn khi hoạt động khai thác tập trung hơn.” Kết thúc bằng “Câu trả lời chung, theo quy tắc chúng tôi đặt ra trước khi chạy phép kiểm định, là <b>chưa xác định</b>.”
- **F66** (major, segment 233): “Tác động lên phí bitcoin chưa được giải quyết” can read as a fee problem that has not been fixed, not an unanswered question about how fees respond.  
  Proposed fix: Chưa rõ khối đầy hơn hay khai thác tập trung hơn có làm thay đổi phản ứng của phí Bitcoin hay không
- **F67** (major, segment 247): “Phản ứng của phí thông thường” can mean the response of ordinary fees. “Usual” qualifies the baseline response, not a category of fees.  
  Proposed fix: Thay câu đầu bằng “<b>Cách đọc:</b> mỗi chấm cho biết mức phản ứng thông thường của phí thay đổi bao nhiêu, kèm khoảng ước lượng tương ứng.”
- **F68** (major, segment 251): The standalone table heading “Khoảng 95%” can mean “about 95%” rather than a 95% interval.  
  Proposed fix: Khoảng ước lượng 95%
- **F69** (major, segment 262): “Kết quả phẳng” is an opaque calque in the main limitation. It refers to the estimated fee response being near zero, not to fees being proven unresponsive.  
  Proposed fix: Kết quả này không cho thấy rằng phí không thể phản ứng, cũng không cho thấy rằng mức sàn là nguyên nhân khiến mức phản ứng ước lượng gần bằng không.
- **F70** (major, segment 264): “Khối chậm hơn” does not clearly refer to the pace of block production. “Từ trái sang phải, các khối đến chậm hơn ... so với giai đoạn liền trước” can also be read as saying every point represents a slowdown, rather than that movement to the right represents slower production.  
  Proposed fix: <b>Nhịp tạo khối chậm hơn, phí cao hơn.</b> Mỗi chấm là một cặp giai đoạn liên tiếp. Trục ngang thể hiện thay đổi về số khối mỗi ngày so với giai đoạn liền trước; càng về bên phải thì nhịp tạo khối tương đối càng chậm. Càng lên cao thì tỷ lệ phí trung vị tăng càng nhiều. Các chấm có xu hướng đi lên từ trái sang phải: nhịp tạo khối chậm hơn đi cùng phí cao hơn. Đường thẳng biểu diễn mối quan hệ ước lượng sau khi tính đến giá bitcoin.
- **F71** (major, segment 268): “Nối hai thứ này với nhau” obscures the competing explanation: a common influence could account for the observed link between block production and fees. “Giá dao động mạnh” adds a strength qualifier to the price movement.  
  Proposed fix: Một yếu tố tác động đồng thời đến hoạt động khai thác và nhu cầu giao dịch, chẳng hạn một đợt hoạt động tăng vọt khi giá biến động, cũng có thể tạo ra mối liên hệ giữa nhịp tạo khối và phí.
- **F72** (major, segment 276): “Khám phá ban đầu” can read as an early discovery, rather than an exploratory analysis. That distinction matters because neither proposed answer survived as an established finding.  
  Proposed fix: Phân tích khám phá ban đầu gợi ý câu trả lời cho các câu hỏi về mức đầy và độ tập trung, nhưng phép kiểm định cuối cùng không xác lập được câu trả lời nào.
- **F73** (major, segment 279): “Tập trung hơn vào một số ít pool” adds a small-number condition to the tested prediction, which is about higher measured pool concentration. “Kết quả để câu hỏi đó chưa được giải quyết” also obscures the unresolved outcome.  
  Proposed fix: Nghiên cứu này đo mối quan hệ giữa nguồn cung và phí trên mọi chu kỳ hai tuần từ năm 2016 đến năm 2024, tại ba điểm của thị trường phí. Nghiên cứu cũng kiểm định một dự đoán có thể đo lường của giả thuyết hạn chế không gian khối: phản ứng mạnh hơn khi mức độ tập trung khai thác theo pool cao hơn. Phép kiểm định dùng hai kịch bản gán khối và câu hỏi đó vẫn chưa xác định được câu trả lời.
- **F74** (major, segment 297): “Chưa giải quyết được” does not use the fixed label for the H2 and H3 decisions summarized in the review timeline.  
  Proposed fix: Đã xong (13 tháng 12 năm 2026): H1, H1b được ủng hộ; H2, H3 chưa xác định

## Could not verify

- Which charts are marked page-only, and how chart text and accessibility labels appear when rendered or reused outside the page.
- Exact heading and title matches on other pages not included in the supplied segments.
