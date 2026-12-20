# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `ec6b1456baf2e2536f784f83218108316d8d2f5f8fbec533cb1a106513627abe`; 32082 tokens in, 10565 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish the historical association from a general rule, identify what the fee and chart figures measure, and preserve the scope of the uncertainty and fee-floor limitations.

## Findings

- **F1** (critical, segment 1): “Khi khối bitcoin đến chậm hơn, phí cao hơn” reads as a general rule when the title appears on its own. The English reports what was observed.  
  Proposed fix: Phí ghi nhận cao hơn khi tốc độ tạo khối Bitcoin thấp hơn
- **F2** (major, segment 2): “Mức đầy, độ tập trung pool” does not tell a reader seeing the description on its own what is full or what activity is concentrated. “Pool” is unexplained mining jargon.  
  Proposed fix: Từ năm 2016 đến năm 2024, tỷ lệ phí Bitcoin (phí trên mỗi đơn vị dung lượng khối) tăng khi số khối được tạo mỗi ngày giảm và giảm khi số khối tăng. Tỷ lệ phí thay đổi nhiều nhất ở phân khúc phí thấp. Vai trò của mức độ đầy của khối và của việc khai thác tập trung vào một số ít nhóm vẫn chưa rõ.
- **F3** (critical, segment 4): “Khi khối bitcoin đến chậm hơn, phí cao hơn” can be read as a general rule, rather than the historical finding expressed by “came” and “were.”  
  Proposed fix: Phí ghi nhận cao hơn khi tốc độ tạo khối Bitcoin thấp hơn
- **F4** (major, segment 8): In a standalone finding, “các khối” does not identify what was counted, and “tỷ lệ phí” can be read as a percentage rather than a price per unit of block space.  
  Proposed fix: <b>Từ năm 2016 đến năm 2024, khi số khối Bitcoin được tạo mỗi ngày thấp hơn 10%, mức phí điển hình trên mỗi đơn vị dung lượng khối cao hơn khoảng 36%. Mức phí trên mỗi đơn vị dung lượng thay đổi nhiều nhất ở nhóm giao dịch có tỷ lệ phí thấp nhất.</b>
- **F5** (major, segment 12): “Ở đầu rẻ của thị trường” and “ở đầu đắt” are literal calques that do not clearly label the low and high ends of the fee-rate distribution.  
  Proposed fix: <b>Tỷ lệ phí thay đổi nhiều nhất ở nhóm giao dịch có tỷ lệ phí thấp nhất:</b> cao hơn khoảng 79% ở phân khúc phí thấp (<dfn>khoảng ước lượng 95%</dfn>: 46% đến 104%) và cao hơn khoảng 16% ở phân khúc phí cao (<dfn>khoảng ước lượng 95%</dfn>: 8% đến 24%).
- **F6** (major, segment 13): “Pool khai thác” leaves a general reader with an unexplained English term in a reusable summary bullet.  
  Proposed fix: Replace “một vài pool khai thác lớn” with “một vài nhóm khai thác lớn (mining pools)”.
- **F7** (major, segment 14): “Từng pool riêng lẻ giữ lại không gian khối” is opaque without the surrounding discussion. The limitation concerns whether an individual mining group might withhold room for transactions.  
  Proposed fix: <b>Hành vi, không phải ý định:</b> nghiên cứu này không thể cho biết bất kỳ thợ đào nào có ý định gì, và không loại trừ khả năng một nhóm khai thác riêng lẻ giữ lại chỗ dành cho giao dịch trong các khối Bitcoin.
- **F8** (major, segment 21): “Nguồn cung khối” leaves the chart title without a plain identification of what varies: the rate at which Bitcoin blocks are produced.  
  Proposed fix: Số khối Bitcoin được tạo mỗi ngày dao động qua các chu kỳ
- **F9** (major, segment 22): “Chu kỳ độ khó hai tuần” does not tell a cold reader that each period falls between mining-difficulty adjustments.  
  Proposed fix: Số khối Bitcoin mỗi ngày trong từng chu kỳ hai tuần giữa các lần điều chỉnh độ khó khai thác, 2016–2024
- **F10** (major, segment 23): “Các chu kỳ dao động” makes the periods themselves the thing that varies. The range is for blocks per day, and “mục tiêu 144” leaves its unit implicit.  
  Proposed fix: Nguồn cung khối Bitcoin và tỷ lệ phí: biểu đồ đường cho thấy số khối mỗi ngày trong từng chu kỳ hai tuần giữa các lần điều chỉnh độ khó khai thác, từ năm 2016 đến năm 2024, so với mục tiêu 144 khối mỗi ngày; số khối mỗi ngày dao động từ khoảng 104 đến 175 tùy chu kỳ.
- **F11** (major, segment 25): “Các chu kỳ dao động” makes the periods themselves the thing that varies. The range is for blocks per day, and “mục tiêu 144” leaves its unit implicit.  
  Proposed fix: Nguồn cung khối Bitcoin và tỷ lệ phí: biểu đồ đường cho thấy số khối mỗi ngày trong từng chu kỳ hai tuần giữa các lần điều chỉnh độ khó khai thác, từ năm 2016 đến năm 2024, so với mục tiêu 144 khối mỗi ngày; số khối mỗi ngày dao động từ khoảng 104 đến 175 tùy chu kỳ.
- **F12** (major, segment 32): “Khối chậm hơn” can refer to the speed of individual blocks rather than how frequently blocks were produced. The chart title also leaves Bitcoin unnamed.  
  Proposed fix: Khi tốc độ tạo khối Bitcoin thấp hơn, phí ghi nhận cao hơn
- **F13** (major, segment 34): “Chu kỳ độ khó” leaves the comparison periods unexplained, and “các điểm dốc lên” does not clearly describe the upward trend across the points.  
  Proposed fix: Nguồn cung khối Bitcoin và tỷ lệ phí: biểu đồ phân tán của 241 cặp chu kỳ điều chỉnh độ khó khai thác liền kề, từ năm 2016 đến năm 2024. Trục ngang biểu thị thay đổi về số khối mỗi ngày: càng sang phải, số khối mỗi ngày càng ít, tức khối đến chậm hơn. Trục dọc biểu thị thay đổi của tỷ lệ phí trung vị. Các điểm có xu hướng đi lên về phía phải: khi khối đến chậm hơn, tỷ lệ phí trung vị tăng.
- **F14** (major, segment 36): “Khối nhanh hơn” describes the blocks as faster, rather than their rate of arrival.  
  Proposed fix: ← Các khối đến nhanh hơn
- **F15** (major, segment 37): “Khối chậm hơn” describes the blocks as slower, rather than their rate of arrival.  
  Proposed fix: Các khối đến chậm hơn →
- **F16** (major, segment 40): “Chu kỳ độ khó” leaves the comparison periods unexplained, and “các điểm dốc lên” does not clearly describe the upward trend across the points.  
  Proposed fix: Nguồn cung khối Bitcoin và tỷ lệ phí: biểu đồ phân tán của 241 cặp chu kỳ điều chỉnh độ khó khai thác liền kề, từ năm 2016 đến năm 2024. Trục ngang biểu thị thay đổi về số khối mỗi ngày: càng sang phải, số khối mỗi ngày càng ít, tức khối đến chậm hơn. Trục dọc biểu thị thay đổi của tỷ lệ phí trung vị. Các điểm có xu hướng đi lên về phía phải: khi khối đến chậm hơn, tỷ lệ phí trung vị tăng.
- **F17** (major, segment 42): “Khối nhanh hơn” describes the blocks as faster, rather than their rate of arrival.  
  Proposed fix: ← Các khối đến nhanh hơn
- **F18** (major, segment 43): “Khối chậm hơn” describes the blocks as slower, rather than their rate of arrival.  
  Proposed fix: Các khối đến chậm hơn →
- **F19** (major, segment 52): “Đầu rẻ của thị trường phí tăng nhiều nhất” can mean that the low-fee segment itself grew. The chart shows that its fee rates rose the most.  
  Proposed fix: Tỷ lệ phí Bitcoin ở phân khúc phí thấp tăng nhiều nhất
- **F20** (critical, segment 54): “Khoảng tin cậy 95%” gives the ranges a statistical designation that the English “95% intervals” avoids. “Một phần mười rẻ nhất” and “một phần mười đắt nhất” also leave the reader guessing what is divided into tenths.  
  Proposed fix: Nguồn cung khối Bitcoin và tỷ lệ phí: biểu đồ chấm kèm các khoảng ước lượng 95%, cho biết tỷ lệ phí cao hơn bao nhiêu khi số khối mỗi ngày thấp hơn 10%: một phần mười dung lượng khối có tỷ lệ phí thấp nhất +79% (46% đến 104%), trung vị +36% (21% đến 46%), một phần mười dung lượng khối có tỷ lệ phí cao nhất +16% (8% đến 24%).
- **F21** (major, segment 55): “Một phần mười rẻ nhất” does not identify the denominator. The group is a tenth of block space, not a tenth of transactions by count.  
  Proposed fix: Một phần mười dung lượng khối có tỷ lệ phí thấp nhất
- **F22** (major, segment 57): “Một phần mười đắt nhất” does not identify the denominator. The group is a tenth of block space, not a tenth of transactions by count.  
  Proposed fix: Một phần mười dung lượng khối có tỷ lệ phí cao nhất
- **F23** (critical, segment 58): “Khoảng tin cậy 95%” gives the ranges a statistical designation that the English “95% intervals” avoids. “Một phần mười rẻ nhất” and “một phần mười đắt nhất” also leave the reader guessing what is divided into tenths.  
  Proposed fix: Nguồn cung khối Bitcoin và tỷ lệ phí: biểu đồ chấm kèm các khoảng ước lượng 95%, cho biết tỷ lệ phí cao hơn bao nhiêu khi số khối mỗi ngày thấp hơn 10%: một phần mười dung lượng khối có tỷ lệ phí thấp nhất +79% (46% đến 104%), trung vị +36% (21% đến 46%), một phần mười dung lượng khối có tỷ lệ phí cao nhất +16% (8% đến 24%).
- **F24** (major, segment 59): “Một phần mười rẻ nhất” does not identify the denominator. The group is a tenth of block space, not a tenth of transactions by count.  
  Proposed fix: Một phần mười dung lượng khối có tỷ lệ phí thấp nhất
- **F25** (major, segment 61): “Một phần mười đắt nhất” does not identify the denominator. The group is a tenth of block space, not a tenth of transactions by count.  
  Proposed fix: Một phần mười dung lượng khối có tỷ lệ phí cao nhất
- **F26** (critical, segment 71): “Khoảng tin cậy 95%” adds a statistical designation not stated in the English. In standalone alt text, “cận dưới và cận trên của độ tập trung” can also be mistaken for bounds on true concentration rather than the two assignment scenarios.  
  Proposed fix: Nguồn cung khối Bitcoin và tỷ lệ phí: biểu đồ chấm kèm các khoảng ước lượng 95%, biểu thị mức thay đổi của phản ứng của phí so với phản ứng thông thường, với vùng tô bóng từ -25% đến +25%. Biểu đồ cho thấy kết quả khi khối đầy hơn và kết quả theo hai kịch bản đo độ tập trung khai thác (thấp và cao). Các khoảng này chưa đủ để kết luận về cả hai câu hỏi.
- **F27** (critical, segment 77): “Khoảng tin cậy 95%” adds a statistical designation not stated in the English. In standalone alt text, “cận dưới và cận trên của độ tập trung” can also be mistaken for bounds on true concentration rather than the two assignment scenarios.  
  Proposed fix: Nguồn cung khối Bitcoin và tỷ lệ phí: biểu đồ chấm kèm các khoảng ước lượng 95%, biểu thị mức thay đổi của phản ứng của phí so với phản ứng thông thường, với vùng tô bóng từ -25% đến +25%. Biểu đồ cho thấy kết quả khi khối đầy hơn và kết quả theo hai kịch bản đo độ tập trung khai thác (thấp và cao). Các khoảng này chưa đủ để kết luận về cả hai câu hỏi.
- **F28** (critical, segment 85): “Nó không cho thấy rằng” says what the analysis did not show, but omits the explicit limitation in “It cannot show.”  
  Proposed fix: Nghiên cứu này không thể cho thấy rằng các nhóm khai thác không bao giờ giữ lại dung lượng khối; nếu chỉ một nhóm làm vậy, điều đó cũng không nhất thiết thể hiện trong các số liệu tổng hợp này.
- **F29** (major, segment 91): “Dùng các kịch bản … để mô tả phần bất định” says the scenarios describe uncertainty, but does not say how: they show how the concentration measure varies under alternative assignments rather than guessing who mined the unlabelled blocks.  
  Proposed fix: Thay vì đoán, chúng tôi dùng hai kịch bản gán khối để cho thấy độ tập trung đo được có thể dao động ra sao giữa hai kịch bản.
- **F30** (major, segment 96): “Mức tập trung của pool” can be read as a property of an individual pool. The test concerns how much mining activity is concentrated among pools.  
  Proposed fix: Replace “liệu hiệu ứng có lớn hơn khi mức tập trung của pool cao hơn hay không” with “liệu tác động có mạnh hơn khi hoạt động khai thác tập trung hơn vào một số ít nhóm hay không”.
- **F31** (major, segment 101): “Dự đoán có thể kiểm chứng” drops that the prediction was operationalized for the test, and “độ tập trung của pool” can suggest a property of an individual pool rather than concentration across pools.  
  Proposed fix: Replace the final clause beginning “và kiểm định” with “và dùng hai kịch bản gán khối cho thợ đào để kiểm định một dự đoán cụ thể của giả thuyết hạn chế dung lượng khối: phản ứng mạnh hơn khi hoạt động khai thác tập trung hơn vào một số ít nhóm. Kết quả chưa đủ để kết luận về câu hỏi đó.”
- **F32** (critical, segment 104): “Và không thể giảm thêm” adds an absolute claim that fees cannot fall further. The English asks what happens when the effective fee floor is binding, without asserting that lower fees are impossible.  
  Proposed fix: Khi mức sàn phí có tác dụng, bao nhiêu dung lượng khối không được sử dụng, và ai trả phí cao hơn mức sàn?
- **F33** (critical, segment 107): “Mức phí” can refer to the total fee rather than the fee rate. “Gần đây” also introduces a reference to recent time that is not in the English; the comparison is within the years studied.  
  Proposed fix: Trong những năm được nghiên cứu, tỷ lệ phí cao hơn khi các khối được tạo ra chậm hơn; chênh lệch lớn nhất ở nhóm giao dịch có tỷ lệ phí thấp nhất.
- **F34** (major, segment 136): “Độ tập trung của pool khai thác” can be read as concentration within a pool, not the concentration of mining activity across pools.  
  Proposed fix: Replace “độ tập trung của pool khai thác” with “mức độ tập trung hoạt động khai thác vào một số ít nhóm”.
- **F35** (critical, segment 145): “Khoảng lấy mẫu tổng thể” is an opaque calque that obscures the limitation that these are not intervals from sampling a population. “Độ dài khối” can also be mistaken for Bitcoin block length rather than the length of resampling blocks.  
  Proposed fix: Replace “chúng không phải khoảng lấy mẫu tổng thể” with “đây không phải là các khoảng ước lượng dựa trên việc lấy mẫu từ một tổng thể”; replace “các biến thể về độ dài khối và mức đầy” with “các biến thể về độ dài đoạn lấy mẫu lại và cách xác định khối đầy”.
- **F36** (critical, segment 151): “Độ dốc trung vị” reads as the median of a set of slopes. The denominator is the slope for the median fee rate.  
  Proposed fix: Replace “tính theo tỷ lệ so với độ dốc trung vị” with “tính theo tỷ lệ so với độ dốc ứng với tỷ lệ phí trung vị”.
- **F37** (major, segment 152): “Cận dưới +44% … cận trên +28%” can be read as two bounds on the same slope change. They are separate estimates under the two concentration assignment scenarios.  
  Proposed fix: Theo kịch bản cận dưới của độ tập trung: +44% (-13% đến +148%); theo kịch bản cận trên: +28% (+12% đến +199%, ngược chiều với dự đoán của giả thuyết hạn chế dung lượng khối); nhìn chung chưa phân định theo quy tắc đã định trước.
- **F38** (major, segment 166): “Âm = dự đoán về việc hạn chế” does not clearly say that a negative estimate is in the direction predicted by the restriction hypothesis, not itself a prediction that restriction occurs.  
  Proposed fix: Replace “(âm = dự đoán về việc hạn chế)” with “(giá trị âm là cùng chiều với dự đoán của giả thuyết hạn chế dung lượng khối)”.
- **F39** (major, segment 173): “Năm đã căn giữa” reads like a formatting operation and does not identify the centered year variable in the interaction.  
  Proposed fix: Replace “thêm nguồn cung × năm đã căn giữa” with “thêm tương tác nguồn cung × biến năm đã được định tâm”.
- **F40** (major, segment 184): “Tăng theo độ tập trung của pool” can be read as a result about concentration within a pool. The cited result is about concentration of mining among pools.  
  Proposed fix: Replace “tăng theo độ tập trung của pool” with “tăng khi hoạt động khai thác tập trung hơn vào một số ít nhóm”.
- **F41** (major, segment 185): “Dự đoán có thể kiểm chứng” drops that the prediction was operationalized for the test, and “độ tập trung của pool” can suggest a property of an individual pool rather than concentration across pools.  
  Proposed fix: Replace the final clause beginning “và kiểm định” with “và dùng hai kịch bản gán khối cho thợ đào để kiểm định một dự đoán cụ thể của giả thuyết hạn chế dung lượng khối: phản ứng mạnh hơn khi hoạt động khai thác tập trung hơn vào một số ít nhóm. Kết quả chưa đủ để kết luận về câu hỏi đó.”

## Could not verify

- The segments do not identify which charts are marked page-only, so the standalone review could not apply that exemption.
