# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `da12ab427796dc08861cccb0457b3fd4019b5f54414eb525b501c883c6268640`; 27815 tokens in, 13563 out; about $0.10.

## Verdict

Only after the fixes below. The translation changes several statistical qualifications and decision rules, obscures what some estimates measure, and misstates parts of the study’s limitations. These issues affect the summary, chart labels, and technical results.

## Findings

- **F1** (major, segment 2): “mạnh nhất ở đầu rẻ” does not tell readers that fee rates changed most at the low-fee end of the market.  
  Proposed fix: Từ năm 2016 đến năm 2024, tỷ lệ phí Bitcoin tăng khi các khối đến chậm hơn và giảm khi các khối đến nhanh hơn; mức thay đổi lớn nhất là ở nhóm có tỷ lệ phí thấp. Mức đầy của khối và độ tập trung của các pool khai thác: chưa có kết luận.
- **F2** (major, segment 5): “nhịp này lệch dần” implies a gradual departure from the target; the English describes a pace that varies as miners join or switch off.  
  Proposed fix: nhưng tốc độ tạo khối dao động khi thợ đào tham gia hoặc ngừng hoạt động
- **F3** (major, segment 8): “các giao dịch rẻ nhất thay đổi nhiều nhất” makes the transactions themselves, rather than their fee rates, the thing that changed.  
  Proposed fix: <b>Từ năm 2016 đến năm 2024, khi các khối đến chậm hơn 10%, tỷ lệ phí điển hình cao hơn khoảng 36%, và tỷ lệ phí thay đổi nhiều nhất ở nhóm giao dịch có tỷ lệ phí thấp nhất.</b>
- **F4** (critical, segment 11): “ít hơn 10% mỗi ngày” can mean less than 10% per day rather than 10% fewer blocks. “khoảng 95%” can mean approximately 95%, rather than naming the interval.  
  Proposed fix: <b>Khối đến chậm hơn, phí cao hơn:</b> Bitcoin đặt mục tiêu 144 khối mỗi ngày, nhưng tốc độ tạo khối dao động khi công suất khai thác thay đổi. Khi các khối đến chậm hơn 10% (số khối mỗi ngày giảm 10%), tỷ lệ phí điển hình cao hơn khoảng 36% (<dfn>khoảng ước lượng 95%</dfn>: 21% đến 46%), sau khi tính đến biến động giá bitcoin.
- **F5** (critical, segment 12): “Giao dịch rẻ nhất biến động nhiều nhất” obscures that the percentages describe fee-rate changes. Both instances of “khoảng 95%” can be read as approximately 95% instead of an interval label.  
  Proposed fix: <b>Tỷ lệ phí thay đổi nhiều nhất ở nhóm giao dịch có tỷ lệ phí thấp nhất:</b> cao hơn khoảng 79% ở phân khúc có tỷ lệ phí thấp (<dfn>khoảng ước lượng 95%</dfn>: 46% đến 104%) và cao hơn khoảng 16% ở phân khúc có tỷ lệ phí cao (<dfn>khoảng ước lượng 95%</dfn>: 8% đến 24%).
- **F6** (critical, segment 19): “trả phí cao nhất cho phần không gian mà chúng dùng” can refer to the highest total fee rather than the highest fee per unit of space. “một phần một trăm triệu bitcoin” does not clearly identify one bitcoin as the whole being divided.  
  Proposed fix: Mỗi khối chỉ có chỗ cho một lượng giao dịch giới hạn, và thợ đào chủ yếu chọn các giao dịch trả phí cao nhất trên mỗi đơn vị không gian mà giao dịch sử dụng. Mức phí trên mỗi đơn vị đó là <b>tỷ lệ phí</b> (đo bằng sats trên mỗi đơn vị không gian khối; một sat bằng một phần một trăm triệu của một bitcoin).
- **F7** (major, segment 21): “lệch dần” suggests a progressive drift rather than variation from one period to the next.  
  Proposed fix: Nguồn cung khối dao động từ chu kỳ này sang chu kỳ khác
- **F8** (major, segment 28): “full node” leaves the data-source label unexplained in Vietnamese instead of using the fixed glossary term.  
  Proposed fix: từ nút đầy đủ (full node) của chính chúng tôi
- **F9** (major, segment 39): “mối quan hệ được khớp” does not clearly describe the orange line as the fitted relationship.  
  Proposed fix: Đường màu cam: đường biểu diễn mối quan hệ ước lượng từ dữ liệu. 3 cặp nằm ngoài phạm vi hiển thị được vẽ ở mép biểu đồ.
- **F10** (major, segment 45): “mối quan hệ được khớp” does not clearly describe the orange line as the fitted relationship.  
  Proposed fix: Đường màu cam: đường biểu diễn mối quan hệ ước lượng từ dữ liệu. 3 cặp nằm ngoài phạm vi hiển thị được vẽ ở mép biểu đồ.
- **F11** (major, segment 46): “mối quan hệ được khớp” obscures that the line is the fitted estimate after accounting for price.  
  Proposed fix: Đường thẳng biểu diễn mối quan hệ ước lượng từ dữ liệu sau khi tính đến giá bitcoin.
- **F12** (major, segment 47): “full node” leaves the data-source label unexplained in Vietnamese instead of using the fixed glossary term.  
  Proposed fix: từ nút đầy đủ (full node) của chính chúng tôi
- **F13** (major, segment 49): “Giao dịch rẻ nhất biến động nhiều nhất” suggests that the transactions, rather than their fee rates, varied most.  
  Proposed fix: Tỷ lệ phí thay đổi nhiều nhất ở nhóm giao dịch có tỷ lệ phí thấp nhất
- **F14** (critical, segment 50): “tỷ lệ phí mà một phần mười rẻ nhất của không gian mỗi khối trả” says that the space pays the fee. The tenth is a share of block space, not a share of the transactions.  
  Proposed fix: Chúng tôi đo phản ứng ở ba điểm: nhóm có tỷ lệ phí thấp (tỷ lệ phí được trả cho một phần mười không gian có tỷ lệ phí thấp nhất trong mỗi khối), điểm giữa và nhóm có tỷ lệ phí cao (tỷ lệ phí được trả cho một phần mười không gian có tỷ lệ phí cao nhất).
- **F15** (critical, segment 51): “Khoảng cách … vẫn giữ nguyên” claims that the size of the gap stayed unchanged. The English says only that the gap held across the different test runs.  
  Proposed fix: Chênh lệch giữa nhóm có tỷ lệ phí thấp và nhóm có tỷ lệ phí cao vẫn xuất hiện trong mọi cách chúng tôi thực hiện phép kiểm định.
- **F16** (critical, segment 54): “với khoảng 95% về phản ứng” can be read as approximately 95% of the response, rather than an interval for each estimate.  
  Proposed fix: Biểu đồ chấm thể hiện phản ứng của tỷ lệ phí khi số khối mỗi ngày tăng thêm 1%, kèm khoảng ước lượng 95% cho từng điểm: một phần mười có tỷ lệ phí thấp nhất -5,5%, trung vị -2,9%, một phần mười có tỷ lệ phí cao nhất -1,4%.
- **F17** (critical, segment 58): “với khoảng 95% về phản ứng” can be read as approximately 95% of the response, rather than an interval for each estimate.  
  Proposed fix: Biểu đồ chấm thể hiện phản ứng của tỷ lệ phí khi số khối mỗi ngày tăng thêm 1%, kèm khoảng ước lượng 95% cho từng điểm: một phần mười có tỷ lệ phí thấp nhất -5,5%, trung vị -2,9%, một phần mười có tỷ lệ phí cao nhất -1,4%.
- **F18** (major, segment 63): “full node” leaves the data-source label unexplained in Vietnamese instead of using the fixed glossary term.  
  Proposed fix: từ nút đầy đủ (full node) của chính chúng tôi
- **F19** (major, segment 64): “mô hình này” can be read as a statistical or theoretical model. The English is referring to the observed pattern.  
  Proposed fix: Nhưng dạng biến động quan sát được này không cho ta biết liệu đó là do cạnh tranh thông thường hay do yếu tố khác:
- **F20** (critical, segment 67): “tác động phải mạnh hơn” presents the predicted strengthening as a requirement rather than an expected result under the stated explanation.  
  Proposed fix: Nếu phí tăng chỉ vì không gian khan hiếm, ta sẽ kỳ vọng tác động mạnh hơn khi các khối vốn đã đầy.
- **F21** (critical, segment 68): “tác động phải mạnh hơn” makes the prediction sound necessary. “dự đoán về việc hạn chế” obscures that the direction is predicted by the restriction hypothesis.  
  Proposed fix: Nếu thợ đào giữ lại không gian để nâng phí, việc đó sẽ dễ hơn khi một vài pool khai thác lớn tìm ra phần lớn các khối, nên theo giả thuyết này, tác động được kỳ vọng sẽ mạnh hơn khi hoạt động khai thác tập trung hơn. […] Với cả hai cách đo, các ước lượng đều đi ngược chiều mà giả thuyết hạn chế không gian dự đoán: nếu có khác biệt thì phản ứng yếu hơn khi hoạt động khai thác tập trung hơn.
- **F22** (critical, segment 71): “với khoảng 95%” is ambiguous between an interval and an approximation. “cận dưới độ tập trung và cận trên độ tập trung” can be read as bounds on true concentration, whereas these are the names of two assignment scenarios.  
  Proposed fix: Biểu đồ chấm kèm khoảng ước lượng 95%, với các giá trị tính theo tỷ lệ so với phản ứng thông thường của phí và vùng tô bóng từ -25% đến +25%: khối đầy hơn, độ tập trung theo kịch bản cận dưới và theo kịch bản cận trên. Không khoảng nào đủ để kết luận về câu hỏi tương ứng.
- **F23** (critical, segment 74): “Độ tập trung (thấp)” labels a low-concentration group rather than the lower-bound assignment scenario.  
  Proposed fix: Độ tập trung (kịch bản cận dưới)
- **F24** (critical, segment 75): “Độ tập trung (cao)” labels a high-concentration group rather than the upper-bound assignment scenario.  
  Proposed fix: Độ tập trung (kịch bản cận trên)
- **F25** (critical, segment 77): “với khoảng 95%” is ambiguous between an interval and an approximation. “cận dưới độ tập trung và cận trên độ tập trung” can be read as bounds on true concentration, whereas these are the names of two assignment scenarios.  
  Proposed fix: Biểu đồ chấm kèm khoảng ước lượng 95%, với các giá trị tính theo tỷ lệ so với phản ứng thông thường của phí và vùng tô bóng từ -25% đến +25%: khối đầy hơn, độ tập trung theo kịch bản cận dưới và theo kịch bản cận trên. Không khoảng nào đủ để kết luận về câu hỏi tương ứng.
- **F26** (critical, segment 80): “Độ tập trung (thấp)” labels a low-concentration group rather than the lower-bound assignment scenario.  
  Proposed fix: Độ tập trung (kịch bản cận dưới)
- **F27** (critical, segment 81): “Độ tập trung (cao)” labels a high-concentration group rather than the upper-bound assignment scenario.  
  Proposed fix: Độ tập trung (kịch bản cận trên)
- **F28** (critical, segment 83): “bao gồm số không” allows an interval that merely touches zero; both intervals in question cross it. “cách đo cao” and “cách đo thấp” do not identify the two assignment scenarios, and it is the interval for the upper-bound scenario—not the measurement method—that lies wholly to the right.  
  Proposed fix: Với mức đầy của khối, khoảng ước lượng trải sang cả hai phía của số không, nên câu hỏi vẫn bỏ ngỏ. Với độ tập trung, quy tắc của chúng tôi yêu cầu kết quả theo hai cách đo phải đồng thuận: khoảng ước lượng theo kịch bản cận trên nằm hoàn toàn bên phải số không (phản ứng yếu hơn, ngược chiều mà giả thuyết hạn chế không gian dự đoán), nhưng khoảng ước lượng theo kịch bản cận dưới trải sang cả hai phía của số không, nên câu hỏi này cũng vẫn bỏ ngỏ.
- **F29** (major, segment 84): “full node” leaves the data-source label unexplained in Vietnamese instead of using the fixed glossary term.  
  Proposed fix: từ nút đầy đủ (full node) của chính chúng tôi
- **F30** (major, segment 88): “blockchain” drops the Vietnamese term required by the glossary in a heading introducing the limits of the data.  
  Proposed fix: Những điều chuỗi khối (blockchain) không cho ta biết
- **F31** (major, segment 91): “giới hạn mức bất định” suggests that the researchers reduce the uncertainty, rather than using scenarios to characterize it without guessing.  
  Proposed fix: Thay vì đoán, chúng tôi dùng các kịch bản cận dưới và cận trên để mô tả phần bất định đó.
- **F32** (major, segment 92): “bài kiểm tra mù” sounds like an exam, and “khám phá chính những năm này” does not clearly say that the same data were explored before the test was finalized.  
  Proposed fix: <b>Không phải phép kiểm định mù.</b> Chúng tôi đã khám phá dữ liệu của chính những năm này trước khi chốt phép kiểm định. Phép kiểm định duy nhất trên dữ liệu chưa ai xem sẽ dùng dữ liệu từ các chu kỳ của năm 2027.
- **F33** (critical, segment 96): “chưa kiểm tra” suggests the study has not yet tested this, rather than stating that this study did not test it. “cho kết quả ngược với giả thuyết” reads as a result against the hypothesis rather than a check that pointed in the opposite direction.  
  Proposed fix: Để phân biệt các cách giải thích này, cần hai loại bằng chứng: phí có tăng khi các khối vẫn còn chỗ trống dù có giao dịch đang chờ hay không — điều mà nghiên cứu này không kiểm định — và tác động có mạnh hơn khi hoạt động khai thác tập trung hơn vào một số pool hay không. Phép kiểm định về độ tập trung chưa cho kết luận; một kiểm tra bổ sung có tính đến yếu tố thời gian cho thấy xu hướng ngược chiều mà giả thuyết hạn chế không gian dự đoán.
- **F34** (major, segment 98): “năng lực của Bitcoin” does not clearly refer to transaction capacity, and “phù hợp với mô hình tổng quát” can be read as fitting a formal model rather than being consistent with the observed pattern.  
  Proposed fix: Với những ai quan tâm đến khả năng xử lý giao dịch của Bitcoin, đây là thước đo mức độ khan hiếm không gian khối trong những năm này: những thay đổi nhỏ về nguồn cung có tác động lớn. Bằng chứng không cho biết vì sao: cạnh tranh thông thường phù hợp với diễn biến chung quan sát được, nhưng các phép kiểm định của chúng tôi không thể phân biệt cách giải thích này với việc cố ý hạn chế không gian khối.
- **F35** (major, segment 101): “dự đoán có thể vận hành” does not convey a prediction that can be tested from an observable implication. “hai kịch bản gán nhãn” implies two ways of labelling blocks, rather than two ways of assigning blocks to miners for the concentration measure.  
  Proposed fix: Nghiên cứu này đo mối quan hệ giữa nguồn cung và phí qua mọi chu kỳ hai tuần từ năm 2016 đến năm 2024, tại ba điểm của thị trường phí, và kiểm định một dự đoán có thể kiểm chứng của giả thuyết hạn chế không gian khối: phản ứng mạnh hơn khi hoạt động khai thác tập trung hơn vào một số pool. Phép kiểm định dùng hai kịch bản quy các khối về thợ đào và chưa cho kết luận về câu hỏi này.
- **F36** (major, segment 104): “có hiệu lực” suggests a rule in force; “binds” means the floor actually constrains fees.  
  Proposed fix: Khi mức sàn giới hạn mức phí có thể giảm, bao nhiêu không gian khối không được sử dụng, và ai trả cao hơn mức sàn?
- **F37** (major, segment 105): “sau khi đã tính đến thời gian trôi qua” reads as waiting for time to pass rather than accounting for time in the analysis.  
  Proposed fix: Sau khi tính đến yếu tố thời gian, phí có tăng trong khi các khối vẫn còn chỗ trống không?
- **F38** (critical, segment 107): “các khối đang đến chậm” shifts the condition from recently observed slow block arrivals to what is happening at the moment of sending.  
  Proposed fix: Nếu bạn gửi bitcoin sau một thời gian các khối đến chậm, bạn nên dự kiến sẽ trả nhiều hơn, nhất là nếu bạn thường trả mức tối thiểu.
- **F39** (major, segment 131): “bài viết ở trên tự đứng vững” reads as a claim that the article is defensible, rather than that it can be read without the specialist section.  
  Proposed fix: Dành cho chuyên gia; có thể đọc bài viết ở trên mà không cần đọc phần này.
- **F40** (critical, segment 135): “2.015 khoảng cách ÷ khoảng thời gian của dấu thời gian” does not identify the intervals counted or the timestamp span used. “log lợi suất giá BTC” can be read as taking the log of a price return. “độ dốc trung vị” can be read as a median of slopes, and “ngưỡng cận trên” obscures which quantity must be below the threshold.  
  Proposed fix: nguồn cung = 2.015 khoảng giữa các khối liên tiếp ÷ thời gian từ dấu thời gian của khối đầu đến dấu thời gian của khối cuối, tính bằng ngày (khối mỗi ngày); […] c·(lợi suất log của giá BTC) […] H1: độ dốc ứng với tỷ lệ phí trung vị là -2,89 (khoảng ước lượng 95%: -3,62 đến -1,82; tiêu chí: cận trên &lt; −0,5): <b>được ủng hộ</b>. […] 2025–26 (mức sàn phí, mô tả, 26 cặp): độ dốc ứng với tỷ lệ phí trung vị là +0,00.
- **F41** (critical, segment 137): “H2 và H1b điều chỉnh nó” and “được điều chỉnh bởi kết quả” suggest that these tests adjust the estimated relationship. The English is describing how the pre-set rule limits what the authors can conclude.  
  Proposed fix: Theo quy tắc diễn giải đã đặt trước (nếu H3 chưa cho kết luận thì thu hẹp phạm vi kết luận về mối quan hệ và mức đầy; H2 và H1b quy định những điểm có thể nêu kèm), câu về mức đầy được bỏ vì H2 không được ủng hộ. Kết luận nêu mối quan hệ và nêu rõ rằng phản ứng mạnh hơn ở phân khúc có tỷ lệ phí thấp, theo kết quả kiểm định H1b đã định trước và được dữ liệu ủng hộ. Mức đầy không được báo cáo như một phát hiện.
- **F42** (major, segment 138): “full node” leaves the data-source label unexplained in Vietnamese instead of using the fixed glossary term.  
  Proposed fix: Dữ liệu từ nút đầy đủ (full node) của chính chúng tôi
- **F43** (critical, segment 140): “không giữ lại” does not say that no data were set aside for confirmation. “các khoảng rẻ-trừ-đắt và mức đầy tương đối” leaves it unclear whether both contrasts received intervals, and “mẫu đủ điều kiện tối thiểu” obscures the minimum sample-size requirement.  
  Proposed fix: Đổi tiêu đề thành <b>Không kiểm định mù, không có dữ liệu giữ lại để xác nhận:</b>. Dùng “các khoảng ước lượng cho chênh lệch giữa phân khúc phí thấp và phí cao cũng như cho chênh lệch tương đối theo mức đầy”; dùng “cỡ mẫu đủ điều kiện tối thiểu” trong câu về phép kiểm tra năm 2027.
- **F44** (major, segment 141): “các ngưỡng đáng kể” can mean the thresholds themselves are large. These are thresholds for what counts as economically material, set after seeing the exploration.  
  Proposed fix: Các ngưỡng để xác định mức tác động đủ lớn về mặt kinh tế (−0,5 cho H1; 25% của độ dốc cho H2 và H3) được đặt sau khi đã xem kết quả của các phiên khám phá 1–3.
- **F45** (critical, segment 143): “rơi khỏi các khối đã xác nhận” suggests transactions were removed after confirmation. The stated mechanism is that lower-fee transactions may not be selected for inclusion in the first place.  
  Proposed fix: Việc các giao dịch có tỷ lệ phí thấp hơn không được đưa vào các khối đã xác nhận có thể làm tăng p10 của khối ngay cả khi không ai thay đổi mức phí chào trả. Vì vậy, cả việc chào phí lẫn việc chọn giao dịch đều có thể tạo ra kết quả này.
- **F46** (critical, segment 144): “độ dốc trung vị” can mean the median of a set of slopes rather than the slope for the median fee rate, changing the denominator being described.  
  Proposed fix: H2 và H3 được biểu thị theo tỷ lệ so với độ dốc ứng với tỷ lệ phí trung vị.
- **F47** (critical, segment 145): “các tỷ lệ phí đã xác nhận” makes the rates themselves the object of confirmation, and “một số chủ yếu ở đầu rẻ” leaves unclear that some of the listed mechanisms act mostly at the low-fee end.  
  Proposed fix: Các yếu tố này có thể làm thay đổi cơ cấu tỷ lệ phí của các giao dịch được xác nhận hoặc lượng giao dịch mà một khối có thể chứa; một số yếu tố chủ yếu tác động ở phân khúc có tỷ lệ phí thấp.
- **F48** (critical, segment 146): “các khối khoảng 16 tuần” can be mistaken for Bitcoin blocks rather than stretches of data used in resampling. “không sửa cho việc chọn” obscures the limitation of the resampling, and “không có lớp nào thay đổi” can mean the classes themselves were unchanged rather than the assigned results.  
  Proposed fix: <b>Cách đọc các khoảng ước lượng:</b> chúng cho thấy các ước lượng phụ thuộc đến mức nào vào các đoạn dữ liệu lịch sử cụ thể (mỗi đoạn dùng để lấy mẫu lại dài khoảng 16 tuần). Vì mọi chu kỳ đủ điều kiện đều được đưa vào, đây không phải là các khoảng ước lượng dựa trên việc lấy mẫu từ một tổng thể. Việc lấy mẫu lại cũng không khắc phục được ảnh hưởng của việc chọn mô hình và các ngưỡng sau khi khám phá chính dữ liệu này. Một cuộc kiểm toán chạy lại 2.000 lượt lấy mẫu lại, cùng các biến thể về độ dài đoạn lấy mẫu và định nghĩa mức đầy, không phát hiện lượt nào không xác định hoặc thiếu hạng. Vì vậy, quy tắc 2,5% về các lượt lấy mẫu không xác định không được kích hoạt và không có kết quả nào đổi phân loại.
- **F49** (major, segment 147): “đầy hơn … lỏng hơn” does not clearly identify groups of periods by block fullness, and “định nghĩa 3.990.000 WU” leaves the quantity being redefined unstated.  
  Proposed fix: các ước lượng điểm (nhóm chu kỳ có tỷ lệ khối đầy cao hơn: -3,39; nhóm có tỷ lệ thấp hơn: -1,98) […] nhưng H2 vẫn chưa cho kết luận, và khi dùng ngưỡng 3.990.000 WU để xác định khối đầy thì dấu đảo ngược (+31%, -16% đến +114%).
- **F50** (major, segment 149): “điều chỉnh … một phát hiện” suggests that later evidence edits the finding, while the English says that later evidence can qualify its scope or strength. “ý nghĩa của mô hình” also substitutes a model for an observed pattern.  
  Proposed fix: diễn giải nêu ý nghĩa của mẫu hình quan sát được. Trạng thái chỉ thay đổi khi bằng chứng về sau tái lập phát hiện, làm rõ phạm vi hoặc mức độ chắc chắn của phát hiện, hoặc mâu thuẫn với phát hiện; báo cáo này không bao giờ bị viết lại.
- **F51** (critical, segment 152): “Độ dốc của các chu kỳ đầy hơn trừ các chu kỳ lỏng hơn” reads as subtracting the second set of periods rather than its slope. “độ dốc trung vị” can be read as the median of slopes.  
  Proposed fix: Chênh lệch giữa độ dốc của nhóm chu kỳ có tỷ lệ khối đầy cao hơn và độ dốc của nhóm có tỷ lệ thấp hơn, tính theo tỷ lệ so với độ dốc ứng với tỷ lệ phí trung vị: -49% (-144% đến +14%).
- **F52** (critical, segment 156): “Ước lượng (khoảng 95%)” can read as saying that the estimate is approximately 95%. The parenthetical labels the accompanying interval.  
  Proposed fix: Ước lượng (kèm khoảng ước lượng 95%)
- **F53** (critical, segment 164): “tỷ lệ khối đầy trung vị của cửa sổ (≥ 3.998.000 WU)” can attach the WU threshold to the median share rather than to the weight of an individual block. “lỏng hơn” does not identify the lower-fullness group.  
  Proposed fix: H2: [độ dốc của nhóm có tỷ lệ khối đầy cao hơn − độ dốc của nhóm có tỷ lệ thấp hơn] tính theo tỷ lệ so với trị tuyệt đối của độ dốc ứng với tỷ lệ phí trung vị. Chia nhóm tại trung vị của tỷ lệ khối đầy trong cửa sổ kiểm định; một khối được tính là đầy nếu trọng lượng ≥ 3.998.000 WU. Được ủng hộ nếu cận trên ≤ −25%; các phân loại khác được nêu trong giao thức.
- **F54** (critical, segment 167): “cả hai đều là chiều hạn chế đáng kể” makes materiality sound like a property of the restriction itself rather than of the estimated interaction. “nhất quán” can be read as agreement between the scenarios rather than consistency with the restriction prediction.  
  Proposed fix: H3: thay đổi của độ dốc trên khoảng tứ phân vị HHI, tính theo tỷ lệ của |độ dốc|, cho từng kịch bản cận của độ tập trung (giá trị âm là chiều mà giả thuyết hạn chế không gian dự đoán). Có năm phân loại loại trừ lẫn nhau cho mỗi kịch bản. Kết quả chung chỉ được xếp là "phù hợp" nếu cả hai đều cho thấy tương tác đủ lớn theo chiều dự đoán; chỉ xếp là "không được ủng hộ" nếu kết quả ở cả hai kịch bản đều thuộc diện ngược chiều dự đoán hoặc không có tương tác đủ lớn; các trường hợp còn lại chưa cho kết luận.
- **F55** (critical, segment 172): “(tuyệt đối)” can suggest an absolute value despite the negative endpoint. “mẫu số của độ dốc” says the slope has a fixed denominator, whereas the slope itself is the denominator held fixed. “Khoảng chuẩn HC1” does not clearly identify the normal approximation.  
  Proposed fix: <b>Các khoảng ước lượng theo phân phối chuẩn với sai số chuẩn HC1:</b> độ dốc ứng với tỷ lệ phí trung vị từ -3,56 đến -2,22; chênh lệch độ dốc giữa hai nhóm mức đầy từ -2,82 đến 0,01 (tính trực tiếp theo đơn vị độ dốc, không quy thành tỷ lệ); độ tập trung từ -6% đến +93% (kịch bản cận dưới), từ +9% đến +47% (kịch bản cận trên). Khi tính các khoảng cho độ tập trung, độ dốc dùng làm mẫu số được coi là cố định.
- **F56** (critical, segment 175): “tỷ lệ mức đầy -29% đến -68%” labels the negative estimates as a block-fullness share, rather than the normalized difference in slopes between the two fullness groups.  
  Proposed fix: <b>Bỏ từng năm một (2016–2024):</b> độ dốc ứng với tỷ lệ phí trung vị: -2,41 đến -3,11; độ dốc ở phân khúc phí thấp trừ độ dốc ở phân khúc phí cao: -3,55 đến -4,41; chênh lệch độ dốc giữa hai nhóm mức đầy, tính theo tỷ lệ so với trị tuyệt đối của độ dốc ứng với tỷ lệ phí trung vị: -29% đến -68%; độ tập trung (cả hai kịch bản cận): +17% đến +119%.
- **F57** (major, segment 176): “Các ước lượng tương tác không có thông tin” suggests that the estimates are absent. They exist but are uninformative in this period.  
  Proposed fix: Các ước lượng tương tác ở đây không cho biết được nhiều (độ tập trung gần như không đổi).
- **F58** (critical, segment 180): “phân vị phí” can refer to total fees rather than fee rates. “biến đồng biến” suggests variables that move in the same direction rather than covariates, and “một chu kỳ đúng bằng tỷ lệ” compares a period to a share.  
  Proposed fix: Các cặp thiếu lợi suất giá hoặc có phân vị tỷ lệ phí bằng không bị loại. Lợi suất giá và các hiệp biến được lấy từ chu kỳ thứ hai. Nếu tỷ lệ khối đầy của một chu kỳ đúng bằng trung vị, chu kỳ đó được xếp vào nhóm có tỷ lệ khối đầy thấp hơn.
- **F59** (major, segment 181): “phép chia đầy hơn/lỏng hơn” does not clearly say that periods are grouped by their share of full blocks.  
  Proposed fix: Ngưỡng chia các chu kỳ thành hai nhóm có tỷ lệ khối đầy cao hơn và thấp hơn được cố định tại trung vị của cửa sổ kiểm định (0,095).
- **F60** (major, segment 183): “trọng lượng khối đã dùng mỗi ngày như một thước đo nguồn cung” can be read as saying that total block weight was used as the measure. The excluded measure is the block weight actually used per day, which is demand-driven.  
  Proposed fix: <b>Loại khỏi phần diễn giải:</b> thước đo nguồn cung dựa trên trọng lượng khối thực tế được sử dụng mỗi ngày (do nhu cầu chi phối nên không cho biết được nguồn cung). Thước đo này đã được ghi nhận trong giai đoạn khám phá.
- **F61** (critical, segment 185): “Độ dốc trung vị 2,9” can be read as the median of multiple slopes rather than the slope for the median fee rate.  
  Proposed fix: Độ dốc 2,9 ứng với tỷ lệ phí trung vị trong nghiên cứu của chúng tôi (tương đương độ co giãn khoảng 0,35) lớn hơn khoảng đó.
- **F62** (major, segment 186): “dự đoán có thể vận hành” does not convey a prediction that can be tested from an observable implication. “hai kịch bản gán nhãn” implies relabelling rather than two ways of assigning blocks to miners for the concentration measure.  
  Proposed fix: Nghiên cứu này đo mối quan hệ giữa nguồn cung và phí qua mọi chu kỳ hai tuần từ năm 2016 đến năm 2024, tại ba điểm của thị trường phí, và kiểm định một dự đoán có thể kiểm chứng của giả thuyết hạn chế không gian khối: phản ứng mạnh hơn khi hoạt động khai thác tập trung hơn vào một số pool. Phép kiểm định dùng hai kịch bản quy các khối về thợ đào và chưa cho kết luận về câu hỏi này.
- **F63** (major, segment 193): “hạn chế năng lực” can refer to restricting miners’ capability rather than restricting the block space made available.  
  Proposed fix: Kiểm tra các nghiên cứu trước: giai đoạn A khi bắt đầu, giai đoạn B về việc hạn chế không gian khối trước khi đóng băng giao thức
- **F64** (major, segment 205): “các phân vị phí” can be read as percentiles of total fees, misidentifying the columns in the published data table.  
  Proposed fix: các phân vị tỷ lệ phí
- **F65** (major, segment 206): “</a> chạy lại phép kiểm định” can make the action apply to all three linked scripts. In the English, the rebuild script is the one that reruns the test and checks reproduction.  
  Proposed fix: <b>Mã (MIT):</b> <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/materials/#code">tập lệnh kiểm định đã đóng băng, tập lệnh vẽ biểu đồ và một tập lệnh dựng lại</a>. Tập lệnh dựng lại chạy lại phép kiểm định từ bảng chu kỳ và kiểm tra xem kết quả có khớp với kết quả đã công bố hay không.
- **F66** (major, segment 234): “vẫn còn” promises continued existence rather than continued access. “khi trang web này không còn” is narrower than the site becoming unavailable.  
  Proposed fix: Khi xuất bản, trang này cùng dữ liệu và mã được lưu vào các kho lưu trữ công cộng độc lập, để người đọc vẫn có thể truy cập ngay cả khi không còn truy cập được trang web này.

## Could not verify

- Segment 90: The English does not explicitly identify both referents of “both.” The Vietnamese preserves that ambiguity.
- Segments 38 and 44: The English axis descriptions differ on whether the axes show changes or levels. Each translation follows its corresponding source segment; the rendered charts were not supplied to establish which labels are intended.
