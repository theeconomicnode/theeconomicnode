# Translation review: /vi/work-with-us/sample-focused/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `680209ef9b6a6743d8ed13fdb67b499172bc9ab73f68fd159f19fa8ab85af26f`; 16286 tokens in, 10367 out; about $0.07.

## Verdict

Only after the fixes below. The translation needs to distinguish more clearly between when a block was created and the time recorded inside it, preserve the conditional wording, and make clear that the preset thresholds are about practical importance, not statistical significance.

## Findings

- **F1** (major, segment 1): On its own, “lần đặt lại độ khó” leaves a Vietnamese reader guessing what is being reset and what kind of mining the title refers to.  
  Proposed fix: Mẫu phân tích tập trung: Thợ đào Bitcoin và lần điều chỉnh lại độ khó đào
- **F2** (major, segment 2): “Khách hàng hỏi thợ đào có chậm lại” can read as the client asking the miners directly. “Lần đặt lại độ khó” is opaque on its own, and “nghiên cứu của chúng tôi” omits that the study was published.  
  Proposed fix: Báo cáo mẫu của gói phân tích tập trung: Khách hàng hỏi liệu các thợ đào Bitcoin có giảm tốc độ đào trước khi độ khó đào được điều chỉnh lại hay không và, nếu có, giảm bao nhiêu. Bằng chứng lấy từ nghiên cứu đã công bố của chính chúng tôi.
- **F3** (major, segment 4): “Một câu hỏi nghiên cứu được đặt hàng” makes the question itself sound like the item being purchased; the client commissions research to answer it.  
  Proposed fix: Phân tích tập trung · Báo cáo mẫu · Ví dụ về câu hỏi khách hàng đặt ra khi yêu cầu thực hiện nghiên cứu
- **F4** (major, segment 5): “Đặt hàng một câu hỏi nghiên cứu” makes the question rather than the research sound like the purchase. “Hợp đồng” narrows the fictional engagement to a contract, and the link text “các quy mô và cách một hợp đồng vận hành” obscures that the link explains the service sizes and how commissioning works.  
  Proposed fix: Một báo cáo mẫu của gói phân tích tập trung do The Economic Node thực hiện. Báo cáo cho thấy khách hàng nhận được gì khi đặt hàng nghiên cứu để trả lời một câu hỏi. Khách hàng và việc đặt hàng đều là giả định; nghiên cứu làm cơ sở cho báo cáo và các phát hiện của nghiên cứu đó đều có thật. <a href="/work-with-us/">Xem các gói công việc theo quy mô và quy trình đặt hàng nghiên cứu</a>.
- **F5** (major, segment 6): “Câu hỏi khách hàng đã đặt hàng” again says that the client ordered a question rather than work to answer it.  
  Proposed fix: Câu hỏi của khách hàng khi đặt hàng nghiên cứu
- **F6** (major, segment 7): “Thợ đào, với tư cách một ngành” is a literal construction that obscures the collective perspective: the apparent incentive applies to miners considered as an industry.  
  Proposed fix: Xét chung cả ngành, các thợ đào dường như có động cơ giảm tốc độ đào trước khi độ khó đào được điều chỉnh lại. Họ có làm vậy không, và nếu có thì chậm đi bao nhiêu?
- **F7** (major, segment 9): “Một khách hàng minh họa” does not clearly identify the client as fictional; it can suggest a real client whose case is being used as an example.  
  Proposed fix: The Economic Node soạn cho một khách hàng giả định · Ngày báo cáo: ngày 24 tháng 12 năm 2026
- **F8** (critical, segment 10): In “trích dẫn hoặc dùng kết quả công khai sớm hơn,” “công khai” can qualify only use, or even describe the result. The immediate-publication condition is an earlier public citation or public use.  
  Proposed fix: Nếu khách hàng công khai trích dẫn hoặc công khai sử dụng kết quả trước thời hạn đó, chúng tôi sẽ công bố ngay.
- **F9** (critical, segment 13): “Có ý nghĩa tính trung bình” can read as statistical significance or attach “on average” to what counts as meaningful, rather than to the network slowdown.  
  Proposed fix: <strong>Tính trung bình, không có mức giảm tốc nào đủ lớn để đáng kể về mặt thực tế.</strong>
- **F10** (critical, segment 14): “Thời gian ghi muộn hơn” can mean the act of recording happened later. The result concerns later time values written into blocks. “Có ý nghĩa” also risks making the practical threshold sound like a significance test.  
  Proposed fix: Tính trung bình trên toàn mạng lưới, chúng tôi không thấy dấu hiệu chậm lại hay dấu hiệu mốc thời gian ghi trong khối lệch về sau ở mức đủ lớn để đáng kể về mặt thực tế. Điều này không cho thấy chưa từng có thợ đào hay nhóm nào làm vậy.
- **F11** (major, segment 17): “Thời gian khối” can mean the time between blocks rather than the recorded times in the published table. “Một lần đọc chuỗi độc lập” is also an opaque description of the verification that was not performed.  
  Proposed fix: Các mốc thời gian ghi trong khối trả lời câu hỏi ở cấp toàn mạng lưới. Chúng không thể cho thấy bất kỳ thợ đào hay nhóm cụ thể nào đã làm gì. Khi chạy lại mã đã đóng băng trên các mốc thời gian đã công bố, chúng tôi thu được tệp khớp từng byte với tệp kết quả đã công bố. Trong báo cáo này, chúng tôi không đọc dữ liệu trực tiếp từ chuỗi khối để kiểm chứng độc lập.
- **F12** (critical, segment 18): “Ngày cuối trung bình chạy chậm hơn” obscures that 1,6% measures the average slowdown in block production. “Khối cuối ... được ghi muộn hơn” can make 74 seconds a delay in recording the block, while “khoảng cách” does not say that the neighboring gaps are time intervals. “Có ý nghĩa” can misstate the role of the preset thresholds.  
  Proposed fix: Trong 235 giai đoạn chúng tôi kiểm tra, nhịp tạo khối trong ngày cuối trung bình chậm hơn 1,6% so với năm ngày liền trước, sau khi trừ kết quả của phép so sánh tương ứng ở giữa giai đoạn. Mốc thời gian ghi trong khối cuối mỗi giai đoạn trung bình muộn hơn 74 giây so với mức dự kiến từ khoảng thời gian giữa khối đó và từng khối liền kề trước và sau, sau khi trừ giá trị trung bình của cùng thước đo ở các khối khác trong giai đoạn. Chúng tôi đã đặt trước 5% và 600 giây làm hai mức tác động nhỏ nhất được coi là đáng kể về mặt thực tế.
- **F13** (major, segment 19): In standalone alt text, “Nhịp ngày cuối” does not tell the reader what slowed, and “Thời gian ghi của khối cuối” can be read as when the block was recorded rather than the time written into it.  
  Proposed fix: Hai kết quả so với các ngưỡng đặt trước. Nhịp tạo khối Bitcoin trong ngày cuối: chậm hơn 1,6%, với khoảng từ −0,7% đến +3,9%, so với ngưỡng 5%. Mốc thời gian ghi trong khối cuối: muộn hơn 74 giây, với khoảng từ 18 đến 132 giây, so với ngưỡng 600 giây.
- **F14** (major, segment 20): “Nhịp ngày cuối” leaves the measured quantity unclear in a chart heading: it is the pace of Bitcoin block production, not the pace of the day.  
  Proposed fix: Nhịp tạo khối Bitcoin trong ngày cuối so với năm ngày liền trước
- **F15** (major, segment 23): “Độ dịch thời gian ghi” is opaque in a chart heading and can suggest a delay in recording the block, not a shift in the time value written into it.  
  Proposed fix: Mức lệch của mốc thời gian ghi trong khối Bitcoin cuối kỳ
- **F16** (critical, segment 29): “Tác động nhỏ nhất có ý nghĩa” can make the dashed line look like a statistical-significance cutoff. It marks the smallest effect deemed important in advance.  
  Proposed fix: Chấm: giá trị ước tính. Thanh: khoảng ước lượng. Đường nét đứt: mức tác động nhỏ nhất được coi là đáng kể về mặt thực tế, đặt trước. Các giá trị trung bình trên toàn mạng lưới.
- **F17** (critical, segment 31): “Làm cho” drops the conditional force of “would make,” and “thời gian ghi muộn hơn” can suggest later recording rather than a later time value inside a block.  
  Proposed fix: <strong>Câu hỏi.</strong> Các khối gần cuối mỗi giai đoạn hai tuần có cho thấy nhịp tạo khối chậm lại hoặc mốc thời gian ghi trong khối muộn hơn, ở mức mà nếu xảy ra thì sẽ làm giảm độ khó đào ở lần điều chỉnh tiếp theo, hay không? Nếu có, mức chênh lệch là bao nhiêu? Phép kiểm tra xét trung bình toàn mạng lưới, không xét riêng bất kỳ thợ đào nào.
- **F18** (critical, segment 34): “Khoảng cách vào khối cuối và khoảng cách ra khỏi nó” does not identify the two gaps as elapsed times. “Thời gian ghi” can also misidentify the quantity being shifted.  
  Proposed fix: <strong>Thước đo.</strong> Nhịp tạo khối trong ngày cuối (một ngày được tính là 144 khối) so với xu hướng của năm ngày liền trước, sau khi trừ kết quả của phép so sánh tương ứng ở giữa giai đoạn; và mức lệch, tính bằng giây, của mốc thời gian ghi trong khối cuối: lấy một nửa hiệu giữa khoảng thời gian từ khối liền trước đến khối cuối và khoảng thời gian từ khối cuối đến khối liền sau, rồi trừ giá trị trung bình của cùng đại lượng ở các khối khác trong giai đoạn.
- **F19** (critical, segment 36): “Trước khi dữ liệu được kiểm tra được chạy” obscures that the tests and thresholds were fixed before the analysis ran. “Có ý nghĩa” suggests statistical significance, and “600 giây ở thời gian ghi” does not clearly identify a shift in the recorded value.  
  Proposed fix: <strong>Đọc giao thức đã đóng băng</strong>, trong đó ấn định các phép kiểm tra và mức tác động nhỏ nhất được coi là đáng kể về mặt thực tế trước khi chạy các phép kiểm tra trên dữ liệu: nhịp tạo khối chậm hơn 5% vào ngày cuối, hoặc mốc thời gian ghi trong khối cuối lệch 600 giây.
- **F20** (major, segment 37): “Thời gian tiêu đề khối” is a calque that does not clearly identify the time values stored in block headers, one of the two inputs to the tests.  
  Proposed fix: Gói này chứa chiều cao khối và mốc thời gian ghi trong phần đầu mỗi khối, là hai cột duy nhất được dùng trong các phép kiểm tra; cả hai đều được lấy từ nút mạng của chúng tôi.
- **F21** (major, segment 39): “Nửa được khám phá trước” can mean the half that was discovered first. The distinction is that this half of the data was analyzed during exploration.  
  Proposed fix: <strong>Xem những gì các mức trung bình có thể che giấu</strong>: số liệu theo từng nhóm năm và nửa dữ liệu đã được phân tích thăm dò trước.
- **F22** (critical, segment 42): “Có ý nghĩa” can turn a finding about practical importance into one about statistical significance. “Ngày cuối chạy chậm hơn” also leaves unclear what was 1,6% slower.  
  Proposed fix: <strong>Không có mức giảm tốc nào đủ lớn để đáng kể về mặt thực tế.</strong> Nhịp tạo khối trong ngày cuối chậm hơn 1,6% so với năm ngày liền trước, sau khi trừ kết quả của phép so sánh tương ứng ở giữa giai đoạn, với khoảng từ −0,7% đến +3,9%. Mức 5% chúng tôi đặt trước nằm ngoài khoảng đó.
- **F23** (critical, segment 43): “Khối cuối ... được ghi muộn hơn” can make 74 seconds a delay in recording the last block rather than a shift in the value written into it. “Khoảng cách” obscures the time gaps, and “có ý nghĩa” can be mistaken for statistical significance.  
  Proposed fix: <strong>Mốc thời gian ghi trong khối không lệch ở mức đủ lớn để đáng kể về mặt thực tế.</strong> Tính trung bình, mốc thời gian ghi trong khối cuối mỗi giai đoạn muộn hơn dự kiến 74 giây. Mức dự kiến được tính từ khoảng thời gian giữa khối cuối và từng khối liền kề trước và sau, rồi trừ giá trị trung bình của cùng thước đo ở các khối khác trong giai đoạn. Khoảng ước lượng cho mức lệch là từ 18 đến 132 giây. Mức 600 giây chúng tôi đặt ra nằm xa ngoài khoảng đó.
- **F24** (major, segment 44): “Độ dịch thời gian ghi” again makes the chart’s subject unclear. “Theo năm” can also suggest separate annual estimates, although the chart shows groups of years.  
  Proposed fix: Mức lệch của mốc thời gian ghi trong khối Bitcoin cuối mỗi kỳ hai tuần, theo nhóm năm (giây)
- **F25** (major, segment 47): “Khám phá trước” makes the label sound like the data were found first, instead of identifying the half already used for exploratory analysis.  
  Proposed fix: Nửa dữ liệu còn lại (đã phân tích thăm dò trước)
- **F26** (major, segment 53): “Một nhóm năm trông chậm hơn” makes the years themselves sound slower, and “con số không có khoảng” obscures the limitation that no interval was calculated for the subgroup estimate.  
  Proposed fix: <strong>Trong một nhóm năm, nhịp tạo khối ngày cuối có vẻ chậm hơn.</strong> Từ năm 2018 đến năm 2021, theo cùng thước đo đã trừ phần chênh lệch tương ứng ở giữa kỳ, nhịp tạo khối vào ngày cuối chậm hơn 5,1% trong nửa dữ liệu được kiểm tra (49 giai đoạn) và 0,8% trong nửa còn lại. Chúng tôi không kiểm tra riêng nhóm năm đó, nên con số này không có khoảng ước lượng đi kèm và không phải là một phát hiện. Mức chậm hơn chỉ vượt ngưỡng 5% trong nửa dữ liệu được kiểm tra và chỉ ở một nhóm năm.
- **F27** (major, segment 56): “Bảng thời gian khối” could refer to a table of intervals between blocks rather than the published table of the time values written into blocks.  
  Proposed fix: Chúng tôi chạy lại tập lệnh đã đóng băng trên bảng đã công bố chứa các mốc thời gian ghi trong khối, chỉ dùng dữ liệu của những giai đoạn được đánh số chẵn.
- **F28** (critical, segment 57): “Mức chúng tôi đặt là có ý nghĩa” can misread the “loại trừ” outcome as a significance decision. The tests ruled out effects as large as the preset practical thresholds, not all effects.  
  Proposed fix: Cả hai phép kiểm tra đều cho kết quả “loại trừ”: tác động nhỏ hơn ngưỡng mà chúng tôi đặt ra để xác định mức nào là đáng kể về mặt thực tế.
- **F29** (critical, segment 58): “Không phải một lần dựng lại độc lập từ chuỗi” makes the limitation sound like a description of the published package rather than a statement about what the reviewers did not do.  
  Proposed fix: Chúng tôi chạy lại gói đã công bố chứ không dựng lại kết quả một cách độc lập từ dữ liệu trên chuỗi khối.
- **F30** (critical, segment 62): “Đặt trước đồng hồ” can mean presetting the clock or placing something in front of it. The limit is on how far ahead of the network clock the recorded time value can be.  
  Proposed fix: Thời gian chính xác. Mốc thời gian ghi trong một khối có thể chỉ giờ muộn hơn giờ mà đồng hồ của mạng lưới chỉ, với độ chênh tối đa khoảng hai giờ. Sai số ở đầu và cuối một ngày không nhất thiết triệt tiêu nhau.
- **F31** (critical, segment 63): “Sẽ kiểm tra thêm” turns a heading about a possible follow-up test into a future statement.  
  Proposed fix: 7. Cách kiểm tra thêm
- **F32** (major, segment 64): “Một mô hình ở cấp pool” reads as a model constructed at pool level, not a pattern observed in pool-level data. “Pool đào” also leaves the unit of analysis unexplained.  
  Proposed fix: Một phép kiểm tra được xác định trước, theo dõi từng nhóm đào (mining pool) qua cùng các giai đoạn. Phép kiểm tra này cần dữ liệu về nhóm nào đã đào từng khối; báo cáo này không dùng dữ liệu đó. Một nhóm đào không phải là một thợ đào riêng lẻ, nên nếu quan sát thấy một khuynh hướng ở cấp nhóm thì vẫn cần diễn giải thận trọng.
- **F33** (critical, segment 68): “Ghi sai ngày” narrows the stated limitation to incorrect calendar dates rather than incorrect recorded times. The final clause also leaves the hypothetical application of the proposed rule change implicit.  
  Proposed fix: Thay “ghi sai ngày các khối” bằng “ghi sai mốc thời gian trong các khối” và thay “hay liệu một thay đổi quy tắc được đề xuất có ngăn được nó không” bằng “hay liệu thay đổi quy tắc được đề xuất, nếu áp dụng, có ngăn được cuộc tấn công đó hay không”.
- **F34** (critical, segment 69): “Không hứa rằng điều gì đó là an toàn hay đúng” can sound like a disclaimer about some unspecified item. The English disclaims any assurance of safety or correctness.  
  Proposed fix: Báo cáo không bảo đảm bất cứ điều gì là an toàn hay chính xác.

## Could not verify

Nothing listed.
