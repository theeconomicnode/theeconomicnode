# Translation review: /vi/work-with-us/sample-complex/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6e885a5772e3138c132c71d2b0d894c34334d89de5d715750c271bb641e9fa21`; 24561 tokens in, 12915 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs corrections to the main cross-currency comparison, several statistical labels and number references, and the wording of what was and was not reproduced.

## Findings

- **F1** (major, segment 5): “Báo cáo khách hàng” can mean a report about the client, and “hợp đồng” reduces the fictional research engagement to a contract. On first use, “phân tích chuỗi” also leaves unclear what was not analyzed.  
  Proposed fix: Báo cáo minh họa cấu trúc và mức độ chi tiết kỹ thuật của một báo cáo dành cho khách hàng, dựa trên một nghiên cứu đã công bố và gói tài liệu của nghiên cứu đó. Khách hàng và công việc được đặt hàng đều là giả định; không có phân tích mới nào về chuỗi khối (blockchain) Bitcoin được đặt hàng hoặc thực hiện cho báo cáo mẫu này. <a href="/work-with-us/">Xem các quy mô nghiên cứu và cách chúng tôi thực hiện công việc được đặt hàng</a>.
- **F2** (critical, segment 7): In “các giá trị đô la tròn hơn là với”, “tròn hơn” can attach to the dollar values. The question compares how closely Bitcoin amounts match round values, not how round the values are.  
  Proposed fix: Số tiền Bitcoin có khớp sát hơn với các mức tròn tính bằng đô la Mỹ so với các mức tròn tính bằng những đồng tiền khác không?
- **F3** (major, segment 9): “Khách hàng minh họa” does not clearly identify a fictional client used in the example.  
  Proposed fix: The Economic Node soạn cho một khách hàng giả định · Ngày báo cáo: ngày 24 tháng 12 năm 2026
- **F4** (critical, segment 10): In “trích dẫn hoặc dùng kết quả công khai sớm hơn”, “công khai” can describe the result rather than the client's citation or use. Public citation or use is what triggers immediate publication.  
  Proposed fix: Nếu trước thời hạn đó khách hàng công khai trích dẫn hoặc sử dụng kết quả, chúng tôi sẽ công bố kết quả ngay.
- **F5** (critical, segment 14): “Phổ biến hơn nhiều so với các số euro, yên, bảng Anh hay nhân dân tệ tròn” reads as a comparison of raw frequencies. The comparison is between each currency's excess over nearby amounts.  
  Proposed fix: Đối với các số tiền Bitcoin dưới $10.000, từ năm 2020 đến tháng 11 năm 2026, các mức tròn tính bằng đô la Mỹ xuất hiện thường xuyên hơn các mức lân cận. Chênh lệch này lớn hơn nhiều so với chênh lệch đo theo cùng cách đối với euro, yên, bảng Anh và nhân dân tệ.
- **F6** (major, segment 14): “Một mô hình nhỏ riêng” and “một mô hình trong các số tiền” sound like statistical models rather than observed concentrations near round values. “Mức vượt gần bằng không” then leaves the reader to infer what was measured.  
  Proposed fix: Riêng với euro, có một mức tập trung nhẹ quanh các mức tròn, nhưng chỉ từ năm 2023 đến tháng 11 năm 2026. Với các đồng tiền còn lại, chúng tôi không phát hiện sự tập trung như vậy. Đây là một đặc điểm quan sát được trong các số tiền, không phải bằng chứng cho thấy có thứ gì được định giá bằng đô la Mỹ. Từ $30.000 trở lên, phần vượt so với mức dự kiến gần bằng không.
- **F7** (critical, segment 14): “Kết quả … lặp lại một nghiên cứu trước” suggests the earlier study itself was rerun. The under-$10,000 result repeats an earlier finding on the same chain.  
  Proposed fix: Kết quả đối với các số tiền dưới $10.000 trùng với kết quả của một nghiên cứu trước của chúng tôi trên cùng chuỗi, nên đây là phép kiểm tra tính nhất quán, không phải bằng chứng mới.
- **F8** (critical, segment 17): “Cả 11 bảng, biểu đồ đã công bố và tệp kết quả” can be read as 11 tables, or as 11 tables and charts plus the results file. The 11 include the tables, the charts and the results file.  
  Proposed fix: Khi chạy lại mã đã đóng băng trên các số đếm theo ngày đã công bố, chúng tôi thu được đủ 11 tệp, gồm các bảng, các biểu đồ và tệp kết quả; từng tệp đều khớp với bản đã công bố đến từng byte.
- **F9** (critical, segment 17): “Phần đọc chính chuỗi khối” can mean a primary stage of reading, rather than reading data directly from the blockchain. The latter is the step the report did not repeat.  
  Proposed fix: Chúng tôi không đọc lại dữ liệu trực tiếp từ chuỗi khối.
- **F10** (critical, segment 18): “Các số tiền cách 3% đến 5% dự đoán” does not clearly identify the comparison band or what it predicts. “Khoảng 95%” can also be read as “approximately 95%” rather than an uncertainty interval.  
  Proposed fix: Với các số tiền dưới $10.000, số quan sát nằm trong phạm vi 1% quanh một mức tròn tính bằng đô la Mỹ nhiều hơn khoảng 2,72 trên mỗi 100 số tiền so với mức dự kiến dựa trên số quan sát cách mức tròn đó từ 3% đến 5% (khoảng ước lượng 95%: từ 2,57 đến 2,88).
- **F11** (major, segment 18): “Tỷ giá bịa ra” suggests fabrication rather than deliberately constructed comparisons; “ô có thể đọc được” suggests legibility rather than results that can be interpreted; and “biên độ nhỏ” suggests a range of variation rather than a small margin.  
  Proposed fix: Áp dụng cùng thước đo cho euro, yên, bảng Anh và nhân dân tệ cho thấy mức vượt rất nhỏ hoặc không có mức vượt. Khi so với các tỷ giá đối chứng được tạo ra, trong số các ô kết quả có thể diễn giải, chỉ euro từ năm 2023 đến tháng 11 năm 2026 nổi bật, và cũng chỉ nhỉnh hơn một chút.
- **F12** (major, segment 20): As standalone alt text, “Mức vượt của đô la” could describe the currency's performance. It does not tell readers that the chart shows an excess of Bitcoin outputs near round dollar values, relative to what was expected.  
  Proposed fix: Mức vượt so với dự kiến của số đầu ra Bitcoin đủ điều kiện có giá trị gần các mức tròn tính bằng đô la Mỹ, theo từng khoảng số tiền, từ năm 2020 đến tháng 11 năm 2026. Đơn vị: phần trăm số đầu ra đủ điều kiện.
- **F13** (critical, segment 20): “Tổng dưới $10.000” makes 2,72 sound like a sum of the individual bands, rather than a single estimate for all amounts below the threshold.  
  Proposed fix: Tính chung cho các số tiền dưới $10.000, mức vượt là 2,72, với khoảng ước lượng từ 2,57 đến 2,88.
- **F14** (critical, segment 21): “Tổng” labels 2,72 as a sum rather than a pooled estimate for amounts below $10,000.  
  Proposed fix: Tính chung cho các số tiền dưới $10.000: 2,72 (2,57 đến 2,88)
- **F15** (major, segment 27): The standalone caption's “Mức vượt của đô la” and “không có mô hình” do not identify the observed pattern and can suggest currency performance or a statistical model.  
  Proposed fix: Mức vượt so với dự kiến của số đầu ra Bitcoin có giá trị gần các mức tròn tính bằng đô la Mỹ, theo từng khoảng số tiền, tính bằng phần trăm số đầu ra đủ điều kiện (mức vượt bằng không nghĩa là không thấy sự tập trung quanh các mức tròn).
- **F16** (critical, segment 27): “Khoảng 95% của tổng dưới $10.000” can mean approximately 95% of a total. The shaded strip represents a 95% interval around the pooled estimate, and no such intervals are reported for individual bands.  
  Proposed fix: Dải tô bóng biểu thị khoảng ước lượng 95% cho kết quả tính chung của các số tiền dưới $10.000. Báo cáo không nêu khoảng ước lượng cho từng nhóm số tiền, nên mỗi nhóm chỉ được thể hiện bằng một giá trị ước tính.
- **F17** (critical, segment 31): “Các giá trị đô la tròn hơn là với” lets readers attach “hơn” to the roundness of the amounts rather than the closeness of the match.  
  Proposed fix: <strong>Câu hỏi.</strong> Số tiền Bitcoin có khớp sát hơn với các mức tròn tính bằng đô la Mỹ so với các mức tròn tính bằng những đồng tiền khác không? Chúng tôi hiểu câu hỏi như sau: các số tiền Bitcoin có rơi vào một mức tròn tính bằng đô la Mỹ thường xuyên hơn các mức lân cận không, và điều đó có đúng với các mức tròn tính bằng euro, yên, bảng Anh và nhân dân tệ không?
- **F18** (major, segment 32): The bracketed Vietnamese title omits “like $50?”, part of the cited study's title.  
  Proposed fix: “Do Bitcoin amounts match round dollar figures, like $50?” [Số tiền Bitcoin có khớp với các mức tròn tính bằng đô la Mỹ, chẳng hạn $50, không?]
- **F19** (critical, segment 34): In “trừ đi số … dự đoán, chia cho tất cả đầu ra”, the division can be read as applying only to the expected count. The numerator is the observed count minus the expected count.  
  Proposed fix: <strong>Thước đo.</strong> Tỷ lệ vượt mức dự kiến, tính bằng điểm phần trăm: theo giá đóng cửa của ngày, lấy số đầu ra nằm trong phạm vi 1% quanh một mức tròn (1, 2, 2,5 hoặc 5 lần một lũy thừa của mười), trừ số đầu ra dự kiến mà phép tính dựa trên các dải cách mức tròn từ 3% đến 5% cho ra, rồi chia phần chênh lệch đó cho tổng số đầu ra đủ điều kiện. Báo cáo nêu kết quả tính chung cho các số tiền dưới $10.000 và kết quả theo từng khoảng số tiền.
- **F20** (critical, segment 35): “Do đô la dẫn dắt” can attribute the pattern causally to the dollar. The outcome label describes where the pattern is strongest.  
  Proposed fix: “đã xác nhận: nổi trội ở đô la Mỹ, tập trung ở các số tiền nhỏ”
- **F21** (major, segment 38): “Xem qua” suggests skimming the log, whereas “went through” says the log was reviewed.  
  Proposed fix: <strong>Rà soát nhật ký làm sạch dữ liệu</strong> (bên dưới): dữ liệu nào được giữ lại, dữ liệu nào được tách riêng và dữ liệu nào chưa từng được đụng tới.
- **F22** (major, segment 44): The bracketed title uses “được làm tròn”, which suggests someone or something rounded the amounts. The title asks which currencies the amounts line up with at round values.  
  Proposed fix: P006 (“Which currencies do Bitcoin amounts round to?” [Khi quy đổi, số tiền Bitcoin rơi vào các mức tròn của những đồng tiền nào?])
- **F23** (major, segment 47): “Tỷ giá bịa ra” suggests fabricated data, not constructed comparison rates. The cutoff “0,1 điểm” also leaves the scale unclear in Vietnamese.  
  Proposed fix: 16 tỷ giá đối chứng được tạo ra cho mỗi đồng tiền để so sánh, và ngưỡng tối thiểu 0,1 điểm phần trăm để một kết quả thứ cấp có thể được gọi là dấu hiệu đặc trưng;
- **F24** (critical, segment 48): “H1 không đạt thì không có kết quả nào” can imply that the tests produce no results at all. It is the decision rule that assigns none of the listed outcomes.  
  Proposed fix: Nếu H1 không đạt thì không xếp vào mức kết quả nào nêu trên.
- **F25** (critical, segment 62): “Giá đóng cửa hằng ngày của đô la Mỹ” makes the dollar itself the asset whose closing price was measured. Bitview supplies the Bitcoin closing price in US dollars.  
  Proposed fix: Giá đóng cửa hằng ngày của Bitcoin tính bằng đô la Mỹ từ Bitview và tỷ giá tham chiếu euro của ECB; vào cuối tuần và ngày lễ, dùng tỷ giá gần nhất đã có.
- **F26** (critical, segment 66): “Các đầu ra … và các bội số” lists outputs and abstract multiples as separate excluded objects. The second exclusion is for outputs whose amounts are multiples of 0,001 BTC. “Các dải nền được che” can also suggest a visual change rather than a matching exclusion from the calculation.  
  Proposed fix: Không đưa vào số đếm các đầu ra có giá trị cách một mức tròn tính bằng đô la Mỹ không quá 5% hoặc có số tiền là bội số của 0,001 BTC. Các phần tương ứng của dải nền cũng được loại khỏi phép tính. Phép tính cho đô la Mỹ dùng tất cả đầu ra đủ điều kiện.
- **F27** (major, segment 70): “Việc gộp lô” can mean merging batches of data. Here batching means grouping multiple payments in one transaction.  
  Proposed fix: Nghiên cứu không tách riêng các sàn giao dịch, dịch vụ thanh toán hay các trường hợp gộp nhiều khoản thanh toán vào một giao dịch (batching).
- **F28** (critical, segment 72): “Không được đọc” suggests that the data or calculation was not read. The result is reported but deliberately not interpreted because of a known artefact.  
  Proposed fix: Kết quả đối với euro từ năm 2020 đến 2022 được báo cáo nhưng không được diễn giải, vì có một hiệu ứng đã biết do chính phương pháp tạo ra ở giai đoạn này.
- **F29** (critical, segment 75): “Lệch theo cả hai hướng” suggests an effect in both directions. The estimates could move in either direction, and the direction of the net effect is not established.  
  Proposed fix: Việc loại các đầu ra khỏi số đếm nhưng vẫn giữ chúng trong mẫu số có thể làm ước tính đối với các đồng tiền khác tăng hoặc giảm; chưa xác định được tác động ròng theo hướng nào.
- **F30** (major, segment 77): “Mô hình của đô la đứng vững” can be read as validating a dollar model. The statement is about the observed concentration near round dollar values.  
  Proposed fix: <strong>Xu hướng tập trung quanh các mức tròn tính bằng đô la Mỹ đứng vững đối với các số tiền dưới $10.000.</strong>
- **F31** (critical, segment 81): “Khoảng 95%” can be read as “approximately 95%.” This column contains the endpoints of a 95% uncertainty interval.  
  Proposed fix: Khoảng ước lượng 95%
- **F32** (critical, segment 86): “Đô la trừ bốn đồng còn lại” reads as subtracting currencies. H2 subtracts the sum of the other four excess estimates, retaining their signs.  
  Proposed fix: H2: mức vượt của đô la Mỹ trừ tổng có dấu của các mức vượt ở bốn đồng tiền còn lại, đối với số tiền dưới $10.000
- **F33** (critical, segment 89): “Đô la dưới $3.000 trừ từ $30.000 trở lên” does not clearly name the quantities on either side of the subtraction. Both are dollar excess estimates, for different size ranges.  
  Proposed fix: H3: mức vượt của đô la Mỹ đối với số tiền dưới $3.000 trừ mức vượt của đô la Mỹ đối với số tiền từ $30.000 trở lên
- **F34** (critical, segment 93): “Số đếm thực trừ số đếm kỳ vọng của đô la” omits what is counted in the near band. “Số tiền đô la tròn dư” can mean surplus dollar funds rather than extra observations, obscuring the denominator of the 97%.  
  Proposed fix: Đối với đô la Mỹ, số quan sát gần các mức tròn trừ số quan sát dự kiến là 55,4 triệu ở nhóm số tiền nhỏ nhất và khoảng 1,7 triệu ở ba nhóm còn lại cộng lại. Vì vậy, khoảng 97% số quan sát vượt mức dự kiến quanh các mức tròn tính bằng đô la Mỹ thuộc nhóm dưới $3.000. Tỷ lệ 97% này tính trên phần số quan sát vượt mức dự kiến, không phải trên tất cả các số tiền Bitcoin.
- **F35** (critical, segment 97): “Tỷ giá bịa ra” suggests fabricated evidence. “Ước tính của nó nằm trên cả 16 placebo” can be read as comparing an excess estimate to exchange rates rather than to the excess estimates obtained using those rates; “0,1 điểm” does not make the scale clear.  
  Proposed fix: Ở đây, một placebo là một tỷ giá đối chứng được tạo ra bằng cách nhân tỷ giá thực hằng ngày của đồng tiền với một hằng số cố định. Vì vậy, tỷ giá đối chứng biến động y hệt tỷ giá thực, nhưng các mức tròn theo tỷ giá đối chứng không có ý nghĩa. Mỗi đồng tiền ngoài đô la Mỹ được so sánh với 16 tỷ giá đối chứng như vậy. Một ô kết quả thứ cấp chỉ được tính là dấu hiệu đặc trưng nếu toàn bộ khoảng ước lượng nằm trên mức không, mức vượt ước tính cao hơn cả 16 mức vượt ước tính theo các tỷ giá đối chứng và đạt ít nhất 0,1 điểm phần trăm. Số tiền dưới $10.000:
- **F36** (critical, segment 101): “Khoảng 95%” can be read as an approximate percentage rather than the interval reported in the column.  
  Proposed fix: Khoảng ước lượng 95%
- **F37** (critical, segment 102): “Placebo lớn bằng” does not identify what is compared and can imply that only equal results count. The column counts placebo estimates at least as large as the real-currency estimate.  
  Proposed fix: Số đối chứng có mức vượt ước tính bằng hoặc lớn hơn mức của đồng tiền thực
- **F38** (critical, segment 107): “Không đọc” suggests the result was not read. It was reported but not interpreted, as explained in the data-cleaning log.  
  Proposed fix: không diễn giải
- **F39** (major, segment 136): “Đô la trong cùng các ô là” does not say that 2,960 and 2,568 are excess estimates. “Không hiệu chỉnh giữa chúng” also leaves the statistical qualification unclear.  
  Proposed fix: Để so sánh, mức vượt ước tính của đô la Mỹ trong các ô tương ứng là 2,960 (2020 đến 2022) và 2,568 (2023 đến 2026). Nghiên cứu chỉ trình bày các ô này với mục đích mô tả, không áp dụng hiệu chỉnh thống kê chung cho các ô đó.
- **F40** (critical, segment 137): “3 trong 16 placebo của nó lớn bằng” does not identify the compared estimates and can imply exactly equal results. The point values for the euro cutoff are also left as bare “điểm”.  
  Proposed fix: Toàn bộ khoảng ước lượng của nhân dân tệ nằm trên mức không, nhưng 3 trong 16 tỷ giá đối chứng cho mức vượt ước tính bằng hoặc lớn hơn mức của nhân dân tệ, nên kết quả được diễn giải là không phát hiện dấu hiệu đặc trưng. Toàn bộ khoảng ước lượng của bảng Anh nằm dưới mức không; nghiên cứu không diễn giải kết quả này. Với euro từ năm 2023 đến 2026, ở các số tiền từ $10.000 trở lên, mức vượt ước tính 0,099 điểm phần trăm cao hơn các mức ước tính đối chứng nhưng thấp hơn một chút so với ngưỡng 0,1 điểm phần trăm, nên không được tính là bằng chứng ủng hộ sự hiện diện của dấu hiệu đặc trưng.
- **F41** (critical, segment 138): “Chỉ tính các ngày trong tuần” can include any day of the week. The 1,804-day check explicitly excludes weekends.  
  Proposed fix: Chỉ tính các ngày từ thứ Hai đến thứ Sáu (1.804 ngày)
- **F42** (critical, segment 138): “Phù hợp với việc mức vượt nhỏ … đến từ” can present the proposed source of the excess as a fact. “Không giải quyết được điều đó” does not clearly say that omitting whole days fails to settle the explanation.  
  Proposed fix: Nghiên cứu cho rằng kết quả này phù hợp với giả thuyết rằng mức vượt nhỏ ở các số tiền lớn bắt nguồn từ các số tiền tròn tính theo bitcoin, nhưng việc loại bỏ trọn những ngày đó không đủ để phân định giả thuyết này.
- **F43** (major, segment 139): In the quoted finding, “rơi vào … nhiều hơn vào các số tiền bên cạnh” reads as a literal spatial comparison. The comparison is with the occurrence of nearby numerical values.  
  Proposed fix: “Với các số tiền Bitcoin dưới $10.000 kể từ năm 2020, các mức tròn tính bằng đô la Mỹ xuất hiện thường xuyên hơn các mức lân cận; các mức tròn tính bằng euro, yên, bảng Anh và nhân dân tệ ít phổ biến hơn nhiều.”
- **F44** (critical, segment 144): “Sẽ là một lần trích xuất mới” can read as a future action. The English explains what a rerun would constitute if performed and explicitly says it was not performed for this sample.  
  Proposed fix: Nếu chạy lại bước đọc dữ liệu đó, cần có một nút đầy đủ (full node) và các tệp giá và tỷ giá do người chạy cung cấp. Khi đó, kết quả sẽ là một lần trích xuất mới, không phải một bản tái tạo chính xác. Chúng tôi không thực hiện bước này cho báo cáo mẫu.
- **F45** (critical, segment 145): “Chỉ tính ngày trong tuần” does not unambiguously exclude weekends, which is what distinguishes the check from the run that used all 2,526 days.  
  Proposed fix: Dùng “chỉ tính các ngày từ thứ Hai đến thứ Sáu” ở cả hai chỗ nói về phép kiểm tra này.
- **F46** (critical, segment 145): “Các dải theo phần trăm nguyên văn” is unclear, and the bare “sẽ dịch chuyển” turns a bound on a hypothetical recomputation into a future statement.  
  Proposed fix: Các dải tính trực tiếp theo tỷ lệ phần trăm không được tính lại. Theo nghiên cứu, nếu dùng các dải đó, các mép ngoài sẽ dịch chuyển không quá một phần tư phần trăm của số tiền tròn.
- **F47** (critical, segment 149): “Mô hình nhỏ hơn” can mean a smaller statistical model, and “0,2 đến 0,3 điểm” does not clearly identify the scale of the pattern that could be missed.  
  Proposed fix: Liệu yên, bảng Anh hay nhân dân tệ có cho thấy mức tập trung yếu hơn quanh các mức tròn hay không. Mức vượt dưới khoảng 0,2 đến 0,3 điểm phần trăm có thể bị bỏ sót, nên “không phát hiện” không có nghĩa là “không có”.
- **F48** (critical, segment 152): “Điều gì sẽ kiểm tra thêm” reads as a future action and does not clearly ask what could be done to test the result further.  
  Proposed fix: 7. Có thể kiểm tra thêm bằng cách nào?
- **F49** (critical, segment 154): “Một bước nhỏ hơn cũng sẽ hữu ích” reads as an unconditional future claim, and “bao nhiêu đến từ” leaves unclear what contribution is to be measured.  
  Proposed fix: Nếu chỉ xét câu hỏi trong báo cáo này, một bước nhỏ hơn cũng sẽ hữu ích. Chính nghiên cứu nêu hai câu hỏi cần kiểm tra tiếp: các số tiền có giá trị tròn tính bằng đô la Mỹ có biến động theo tỷ giá đô la Mỹ hay không, và các dịch vụ thanh toán chuyển đổi hóa đơn bằng đô la Mỹ đóng góp bao nhiêu vào hiện tượng này.
- **F50** (major, segment 158): “Mức ngẫu nhiên” can mean that the level itself is random. The English refers to the level expected by chance, estimated using amounts immediately next to each round value.  
  Proposed fix: Mức dự kiến nếu chỉ do ngẫu nhiên được ước tính từ các số tiền sát mỗi mức tròn. Cách làm này giả định rằng ở thang đo đó, số tiền phân bố trơn. Nếu giả định này không đúng, ước tính phần vượt sẽ bị lệch.

## Could not verify

- The official Vietnamese name of the Complex investigation tier on the linked Work With Us page and the exact published Vietnamese title of the cited study were not supplied separately.
