# Translation review: /vi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2651936f96e66816833af04fa5849beeaf8dc2035cc8d6a7e90deba8f66a84e3`; 16184 tokens in, 7532 out; about $0.11.

Segments reviewed this round: [21, 31, 32, 45, 90, 101, 104, 105, 134, 136, 182, 185, 244, 266, 298, 299, 304] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Vietnamese can be published as a labelled translation once it preserves the distinction between recorded amounts and shop prices, keeps the $50 examples conditional, and states the sustained crossover and chart comparisons unambiguously.

## Findings

- **F1** (critical, segment 21): “Kết quả này không cho biết cửa hàng nào tính giá bao nhiêu” says the result cannot identify what individual shops charge. The English makes a different distinction: what the study shows is how amounts are recorded, not what shops charge.  
  Proposed fix: Đây không phải là số liệu về mức giá mà các cửa hàng áp dụng.
- **F2** (critical, segment 45): “Chứ không phải một mức giá 50 đô la” can be read as ruling out a $50 price. In English, the purchase and wallet-entry examples are possible alternatives to a price, not grounds for excluding one.  
  Proposed fix: Một số tiền tròn 50 đô la có thể xuất phát từ việc ai đó mua một lượng bitcoin trị giá 50 đô la hoặc từ một ví cho phép nhập số tiền bằng đô la, chứ không nhất thiết là một mức giá 50 đô la.
- **F3** (major, segment 101): “Không khả năng nào được xác định ở đây” leaves unclear what was not identified, since the sentence has just identified several possibilities. The English says none of the possible movements was identified as an actual source of the rounding.  
  Proposed fix: Các hoạt động chuyển bitcoin liên quan đến lưu ký, sàn giao dịch và ngân quỹ nằm trong số những nguồn có thể tạo ra các đầu ra lớn có số tiền tròn theo bitcoin; phân tích này không xác định được nguồn nào trong số đó, và việc các số tiền này tròn theo bitcoin không phải là bằng chứng về việc định giá.
- **F4** (critical, segment 105): “Chứ không phải một mức giá 50 đô la” can make the exclusion of a price sound definite. The English gives possible non-price explanations for the recorded amount.  
  Proposed fix: Một số tiền tròn 50 đô la có thể xuất phát từ việc ai đó mua một lượng bitcoin trị giá 50 đô la hoặc từ một ví cho phép nhập số tiền bằng đô la, chứ không nhất thiết là một mức giá 50 đô la.
- **F5** (major, segment 182): “Ngay cạnh kết quả tiêu đề” adds a result in the headline and leaves the placement of the 1,000-sat disclosure unclear. The English locates it next to the headline.  
  Proposed fix: Kết quả ở bước 1.000 sats được nêu ngay cạnh tiêu đề.
- **F6** (major, segment 185): “Từ lúc ví lấy giá” makes the start of the lag the moment the wallet retrieves a price. The English refers to the wallet’s price, without specifying a retrieval event.  
  Proposed fix: Độ trễ giữa thời điểm của mức giá mà ví sử dụng và thời điểm giao dịch được đưa vào khối.
- **F7** (major, segment 185): “Trong các nhóm đang xét” narrows “where they fall is unknown” to membership in defined groups. The English leaves open where CoinJoin outputs fall in the comparison.  
  Proposed fix: Các đầu ra CoinJoin là một giả thuyết nữa; chưa biết các đầu ra này nằm ở đâu trong phép so sánh.
- **F8** (critical, segment 244): “Bắt đầu dẫn trước trong mọi năm sau từ 2025” can read as a lead that starts afresh in later years or as a claim only about years after 2025. The finding is that 2025 is the first year from which the lead holds in every year, including 2025.  
  Proposed fix: Khi gộp mọi dạng giao dịch trừ giao dịch hợp nhất, 2025 là năm đầu tiên mà từ đó đô la dẫn trước trong từng năm, kể cả năm 2025, cả khi tính trên tất cả các ngày (3,66% so với 2,34%) lẫn khi chỉ tính các ngày ít biến động (4,74% so với 2,30%); không có cảnh báo nào về cơ cấu mẫu được kích hoạt.
- **F9** (major, segment 266): “Một kiểm tra ngày ít biến động đối với biến động giá” obscures the purpose of the check. The English says the study rechecks the result on calm days as a check against price swings, not that it tests for volatility on those days.  
  Proposed fix: Và kiểm tra lại kết quả trên những ngày giá ít biến động để xem kết quả có đứng vững khi hạn chế ảnh hưởng của các đợt biến động giá hay không.
- **F10** (major, segment 266): “Sự thay đổi số học dài hạn” reads as if the arithmetic itself changed. The English says that, as a matter of arithmetic, the falling prevalence of round-bitcoin amounts accounts for most of the long-run change.  
  Proposed fix: Xét về mặt số học, phần lớn thay đổi dài hạn đến từ việc tỷ lệ số tiền tròn theo bitcoin giảm, điều mà <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> đã thấy khi xét phía bitcoin.
- **F11** (major, segment 299): “Mỗi nhóm là một nhóm quy mô” and “đô la mới vượt thước đo 10.000 sats” do not tell a standalone reader what each group contains or which two shares are being compared. The dollar-round share, not the dollar itself, exceeds the bitcoin-round share at the 10,000-sat step.  
  Proposed fix: <b>Cách đọc:</b> mỗi cụm cột tương ứng với một khoảng số tiền của đầu ra. Cột xanh dương biểu thị tỷ lệ số tiền tròn theo đô la. Cột cam đậm biểu thị tỷ lệ số tiền là bội số của 10.000 sats, còn cột cam nhạt tính thêm cả các bội số của 1.000 sats. Chỉ trong nhóm đầu ra dưới 100 đô la thì tỷ lệ tròn theo đô la mới cao hơn tỷ lệ tròn theo bitcoin ở bước 10.000 sats. Một phần của khác biệt này có thể do cách phép thử bitcoin hoạt động: đầu ra có số tiền thấp hơn bước dùng trong phép thử không thể đạt tiêu chí, và phép thử không khắt khe như nhau ở mọi mức số tiền (xem <a href="#comparability">Có thể so sánh hai thước đo không?</a>).
- **F12** (critical, segment 304): “Kết quả này không cho biết cửa hàng nào tính giá bao nhiêu” recasts the closing limitation as an inability to identify individual shop prices. The English distinguishes what the study measures—how amounts are written on the chain—from the prices shops charge.  
  Proposed fix: Đây không phải là số liệu về mức giá mà các cửa hàng áp dụng.
- **F2@r3** (major, segment 23): The added parenthesis “mịn hơn bước bitcoin lớn” introduces two unexplained labels in a standalone chart text. It makes the reader work out what a “smoother” bitcoin step is instead of explaining which coins are counted.  
  Proposed fix: Tỷ lệ hằng năm của các coin bitcoin nhỏ có số tiền bằng bội số của một lượng bitcoin nhỏ cố định, cùng các mức trung bình cho những năm đầu và những năm gần đây
- **F14@r3** (major, segment 188): “Tròn theo bước bitcoin lớn” does not explain the second count in this standalone chart text. A reader may take “lớn” to describe the amounts rather than the increment used to classify them.  
  Proposed fix: Mỗi năm, trong mỗi 100 coin bitcoin nhỏ, số coin có giá trị tròn theo đô la nhiều hơn bao nhiêu so với số coin có giá trị bằng bội số của một lượng bitcoin cố định tương đối lớn?
- **F26@r1@r2@r3** (major, segment 52): “Đơn vị tính toán” can mean a unit for doing calculations. “Unit of account” here is the economic function of expressing prices and amounts in a common unit.  
  Proposed fix: Bitcoin có được dùng làm đơn vị hạch toán không?
- **F65@r1@r2@r3** (major, segment 263): “Vị thế đơn vị tính toán” misnames the economic function addressed in the cited conclusion.  
  Proposed fix: Nghiên cứu kết luận rằng việc bitcoin trở thành đơn vị hạch toán “vẫn phần nào chỉ là chuyện viển vông”.
- **F66@r1@r2@r3** (major, segment 265): “Đơn vị tính toán” describes a unit for calculation, rather than a unit of account.  
  Proposed fix: Use “lập luận dựa trên dữ liệu giá rằng bitcoin không đáp ứng được vai trò đơn vị hạch toán”.
- **F89@r1@r2@r3** (major, segment 307): “Đơn vị tính toán” again misnames the economic function at issue and breaks consistency with the FAQ and prior-work discussion.  
  Proposed fix: Use “một xu hướng không ủng hộ nhận định rằng bitcoin đang trở thành đơn vị hạch toán”.

## Could not verify

- Whether the required first-use glosses appear at the first occurrence of each term on the complete page.
- Whether the quoted label in segment 244 matches the Vietnamese table and whether the link text in segment 299 matches the destination heading; neither the table nor that heading was supplied.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 8, 11, 12, 13, 14, 15, 21, 23, 25, 31, 32, 33, 43, 74, 76, 77, 83, 100, 103, 137, 141, 152, 180, 181, 187, 188, 253, 255, 257, 262, 266, 269, 297, 298, 307] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. The description drops the fact that the predictions were tested, some chart text obscures what was counted, and the discussion of prior research weakens evidence against a claim into a lack of support for it.

- **F19** (critical, segment 2): “Các khối đến ngày 9 tháng 12 năm 2026; dự đoán được chốt…” gives the cutoff and the timing of the predictions but omits that the predictions were tested on data from those blocks.  
  Proposed fix: Các số tiền nhỏ ghi bằng bitcoin tròn theo đô la hay theo bitcoin? Nghiên cứu dùng dữ liệu từ các khối đến ngày 9 tháng 12 năm 2026 để kiểm tra các dự đoán đã được chốt trước khi mở kết quả lượt quét thứ hai.
- **F20** (major, segment 8): “Ở một cỡ bước” and “ở một bước mịn hơn” are opaque in a standalone finding. They do not make clear that the bitcoin comparison uses multiples of two different units.  
  Proposed fix: <b>Năm 2025, số tiền tròn theo đô la thường gặp hơn số tiền là bội số của một đơn vị tính bằng bitcoin, nhưng ít gặp hơn số tiền là bội số của một đơn vị nhỏ hơn tính bằng bitcoin.</b>
- **F21** (major, segment 11): “Tỷ lệ tròn theo bước bitcoin lớn” and “tỷ lệ tròn theo bước bitcoin nhỏ” leave the two rates unexplained: each is the share of amounts that are multiples of the corresponding unit.  
  Proposed fix: Các số tiền nhỏ (dưới 100 đô la) năm 2025 thường tròn theo đô la. Tỷ lệ tròn theo đô la cao hơn tỷ lệ số tiền là bội số của đơn vị lớn tính bằng bitcoin, nhưng thấp hơn tỷ lệ số tiền là bội số của đơn vị nhỏ hơn.
- **F22** (major, segment 12): “Bước bitcoin nhỏ xuất hiện thường xuyên hơn cả hai” makes the step size itself sound like an observation. What occurs more often is an amount that is a multiple of that step. The first comparison has the same problem.  
  Proposed fix: Trong nhóm số tiền nhỏ năm ngoái, số tiền tròn theo đô la xuất hiện với tần suất khoảng gấp đôi tần suất của số tiền là bội số của đơn vị lớn tính bằng bitcoin. Số tiền là bội số của đơn vị nhỏ hơn tính bằng bitcoin xuất hiện thường xuyên hơn cả hai nhóm trên.
- **F23** (major, segment 13): “Ở bước lớn, đô la vượt bitcoin” does not identify what is being compared and can read as a comparison of the currencies’ values rather than of rounding rates.  
  Proposed fix: Năm 2025, tỷ lệ tròn theo đô la cao hơn tỷ lệ số tiền là bội số của đơn vị lớn tính bằng bitcoin. Khi dùng đơn vị nhỏ hơn, 5,6% số tiền nhỏ tròn theo bitcoin; tỷ lệ tròn theo đô la không vượt mức đó.
- **F24** (major, segment 14): “Thắng áp đảo” frames the large-amount result as a contest without naming the rate being compared, and “tròn theo bước bitcoin lớn” leaves the small-amount comparison unexplained.  
  Proposed fix: Với số tiền lớn thì ngược lại: số tiền tròn theo bitcoin thường gặp hơn nhiều so với số tiền tròn theo đô la. Năm 2025, trong nhóm số tiền nhỏ (dưới 100 đô la), số tiền tròn theo đô la thường gặp hơn số tiền là bội số của đơn vị lớn tính bằng bitcoin, nhưng không thường gặp hơn số tiền là bội số của đơn vị nhỏ hơn.
- **F25** (major, segment 15): “Các đơn vị tròn chính của bitcoin” makes it sound as if the units themselves are rounded, rather than referring to the principal round-value marks an amount can match.  
  Proposed fix: Một manh mối, không phải bằng chứng. Năm 2025, số tiền nhỏ tròn theo đô la thường gặp hơn số tiền nhỏ khớp với các mốc tròn chính tính bằng bitcoin.
- **F26** (major, segment 21): “Một số 50 đô la tròn” is hard to parse as a single example amount, and “một mặc định của ví” obscures that the amount itself could be the wallet’s default.  
  Proposed fix: Nghiên cứu cho thấy các số tiền được ghi lại dưới dạng nào: một số tiền tròn như 50 đô la có thể là một mức giá, một lần mua lượng bitcoin trị giá 50 đô la, tiền thừa hoặc số tiền mặc định của ví.
- **F27** (critical, segment 25): “Số tiền tròn đến 0,0001 bitcoin … và 0,00001 bitcoin” reads as amounts rounded to those precisions. The lines represent shares of recorded amounts that are already exact multiples of the respective units.  
  Proposed fix: <b>Cách đọc:</b> cả hai đường màu cam đều kết thúc ở mức thấp hơn nhiều so với lúc đầu: đường nét liền biểu thị tỷ lệ số tiền là bội số của 0,0001 bitcoin, còn đường nét đứt biểu thị tỷ lệ số tiền là bội số của 0,00001 bitcoin. Hai đơn vị này lần lượt tương đương khoảng 10 đô la và 1 đô la khi một bitcoin có giá 100.000 đô la. Năm 2025, đường màu xanh dương, biểu thị tỷ lệ tròn theo đô la (3,9%), nằm trên đường cam nét liền (2,0%) và dưới đường cam nét đứt (5,6%). Các mức 21,5% và 6,7% là trung bình của các tỷ lệ hằng năm trên đường nét đứt. Dữ liệu năm 2026 chỉ bao phủ một phần của năm.
- **F28** (major, segment 31): The standalone title “10,9% tròn theo bước bitcoin lớn” does not explain the bitcoin criterion. The two uses of “lớn” can blur the distinction between the size of the amounts and the unit used to test them.  
  Proposed fix: Trong nhóm số tiền lớn, 10,9% là bội số của đơn vị lớn hơn dùng để xét độ tròn theo bitcoin, còn 0,4% tròn theo đô la
- **F29** (major, segment 32): “Theo quy mô” does not say what is grouped by size. In a standalone chart title it can be read as transaction size rather than the size of each amount.  
  Proposed fix: Tỷ lệ số tiền tròn theo đô la và tỷ lệ tròn theo bitcoin trong năm 2025, theo từng nhóm số tiền lớn hay nhỏ
- **F30** (major, segment 33): “Thanh nhạt hơn là bội số của 0,00001” describes the bar itself as a multiple, instead of identifying the amounts represented by that bar. “Một phần khác biệt quan sát được giữa các nhóm” also restricts “part of the pattern” to between-group differences.  
  Proposed fix: <b>Cách đọc:</b> trong mỗi nhóm số tiền, hãy so sánh thanh xanh dương (tỷ lệ tròn theo đô la) với các thanh màu cam (tỷ lệ số tiền là bội số của 0,0001 bitcoin, một đơn vị tương đương khoảng 10 đô la khi một bitcoin có giá 100.000 đô la; thanh cam nhạt hơn biểu thị tỷ lệ số tiền là bội số của 0,00001 bitcoin). Tỷ lệ tròn theo đô la chỉ cao hơn trong nhóm dưới 100 đô la, và chỉ cao hơn thanh cam liền màu. Một phần kết quả quan sát được có thể do cách xét độ tròn theo bitcoin: số tiền thấp hơn đơn vị dùng trong phép thử không thể đạt tiêu chí, và tiêu chí không khắt khe như nhau ở mọi nhóm số tiền.
- **F31** (major, segment 83): “Cổng kiểm tra” does not convey T1’s role as an audit gate, and “không xét đạt hay không đạt” says how T4 was evaluated rather than how it was reported.  
  Proposed fix: T1 là bước rà soát dùng để xác định có đủ điều kiện đi tiếp hay không; T4 được báo cáo mà không ghi là đạt hay không đạt.
- **F32** (major, segment 83): “A2 không được đưa vào bảng đó” says A2 is physically absent from the table. The English says A2 is not used to determine the protocol’s outcome.  
  Proposed fix: Bảng kết quả của giao thức xác định kết quả dựa trên T2, T3 và T5; A2 không được dùng để xác định kết quả đó.
- **F33** (major, segment 83): “Các tỷ lệ theo năm là số đếm” makes the yearly shares sound like raw counts. They are proportions calculated using counts over all eligible outputs.  
  Proposed fix: Các tỷ lệ hằng năm được tính từ số đếm trên toàn bộ đầu ra đủ điều kiện, nên không kèm khoảng bất định do lấy mẫu; chỉ phép so sánh dựa trên các ngày ít biến động có khoảng ước lượng.
- **F34** (major, segment 141): “Một lớp cấu trúc” can read as a layer of the transaction rather than a classification by structure. The final sentence also repeats “giao dịch dạng gộp” for actual batches, and “bộ xử lý thanh toán” can suggest a device rather than a service provider.  
  Proposed fix: Dạng giao dịch là cách phân loại theo cấu trúc, không phải nhãn cho biết đó có phải là khoản thanh toán hay ai đã gửi. Một giao dịch đơn giản có thể là một khoản thanh toán, một lần rút tiền hoặc một lần chuyển cho chính mình, và có thể bao gồm một đầu ra tiền thừa. Các đầu ra trong giao dịch có dạng gộp (từ mười đầu ra trở lên) được báo cáo riêng trong <a href="#evidence">Phương pháp và kết quả đầy đủ</a>. Các giao dịch gộp có thể do bất kỳ sàn giao dịch, đơn vị xử lý thanh toán hay dịch vụ lưu ký nào tạo ra.
- **F35** (major, segment 180): “Năm đảo vị trí vào những ngày ít biến động” does not say what crosses over and can suggest that the switch occurred on particular days, rather than that the year is estimated using only calm days.  
  Proposed fix: Năm hai tỷ lệ đổi thứ hạng khi chỉ xét các ngày ít biến động, theo cách triển khai của chúng tôi (một biến thể của A2, không phải cách làm được nêu trong bản sửa đổi; biên độ giá trong ngày không quá khoảng 3%)
- **F36** (major, segment 187): “Tròn theo bước lớn hơn của bitcoin” leaves the bitcoin test unexplained in the standalone title.  
  Proposed fix: Năm 2025, số tiền nhỏ tròn theo đô la thường gặp hơn số tiền nhỏ là bội số của đơn vị lớn hơn tính bằng bitcoin
- **F37** (major, segment 188): “Giá trị đô la tròn trịa” and “tròn theo bước bitcoin lớn” obscure the standalone chart’s comparison: the difference between two counts per 100 small amounts.  
  Proposed fix: Mỗi năm, trong mỗi 100 số tiền nhỏ, số trường hợp tròn theo đô la nhiều hơn số trường hợp là bội số của đơn vị lớn hơn tính bằng bitcoin bao nhiêu?
- **F38** (major, segment 262): “Giai đoạn lịch sử có giá của Bitcoin” can mean the period when bitcoin had a price, rather than the period for which prices are available to the analysis. “Các nghiên cứu” also narrows “the work we read” to studies.  
  Proposed fix: Trong số các công trình chúng tôi đã đọc, không có công trình nào đếm song song các trường hợp tròn theo đô la và các trường hợp tròn theo bitcoin trên cùng các đầu ra trên chuỗi, theo từng nhóm số tiền, trong suốt giai đoạn có dữ liệu giá bitcoin (tháng 8 năm 2010 đến tháng 12 năm 2026).
- **F39** (major, segment 266): “Có giá từ tháng 8 năm 2010” can imply that bitcoin did not have a price before then. “Một kiểm tra ngày ít biến động đối với biến động giá” does not explain that the analysis checks the result on calm days to see whether it is sensitive to price swings.  
  Proposed fix: Chúng tôi thực hiện phép đo này trên mọi khối đến tháng 12 năm 2026 (dữ liệu giá bắt đầu từ tháng 8 năm 2010), sau khi trừ phần dự kiến do ngẫu nhiên khỏi tỷ lệ tròn theo đô la và chia kết quả theo dạng giao dịch và nhóm số tiền. Các dự đoán được ấn định và đóng dấu thời gian trước lượt chạy xác nhận. Chúng tôi cũng kiểm tra riêng các ngày ít biến động để xem kết quả có nhạy với biến động giá hay không.
- **F40** (critical, segment 269): “Một phần trăm triệu” can be parsed as a percentage because “một phần trăm” also means one percent. The definition elsewhere on the page explicitly identifies one hundred million as the denominator.  
  Proposed fix: (một sat bằng một phần trong một trăm triệu phần bằng nhau của một bitcoin)
- **F41** (critical, segment 297): “Các đầu ra là bội số” applies the numerical test to the outputs rather than to the amounts they record. “Đếm thêm cả” can also suggest that the dashed series adds a second count to the solid series, rather than applying the finer criterion to the amounts.  
  Proposed fix: <b>Cách đọc:</b> đường cam nét liền đếm các đầu ra có số tiền là bội số chính xác của 10.000 sats (0,0001 BTC). Đường cam nét đứt tính cả những đầu ra có số tiền là bội số của 1.000 sats. Đường xanh dương đếm các đầu ra có giá trị quy đổi theo giá bitcoin của ngày đó lệch không quá 1% so với một mốc đô la tròn, rồi trừ số đầu ra dự kiến rơi vào khoảng đó do ngẫu nhiên.
- **F42** (major, segment 297): “Phía bitcoin” does not name the affected measurement in this standalone caption, and “các coin nhỏ” leaves readers without the required explanation of what a coin means here.  
  Proposed fix: Số liệu về độ tròn theo bitcoin trong năm 2023 có thể đã chịu ảnh hưởng của các đầu ra <dfn>inscription</dfn> (các coin nhỏ, tức những phần bitcoin riêng lẻ có số tiền nhỏ, mang dữ liệu được ghi vào Bitcoin, chẳng hạn như hình ảnh). Dữ liệu này không thể kiểm định giả thuyết đó, và ở đây chúng tôi không thể tách riêng các đầu ra này.
- **F43** (major, segment 298): The standalone title “10,9% tròn theo bước bitcoin lớn” does not explain the criterion behind that share or clearly distinguish it from the size of the amounts.  
  Proposed fix: <b>Trong nhóm số tiền lớn, 10,9% là bội số của đơn vị lớn hơn dùng để xét độ tròn theo bitcoin, còn 0,4% tròn theo đô la</b>
- **F44** (critical, segment 307): “Nhiều chữ số thập phân hơn” can mean a change in how numbers are displayed, rather than amounts being recorded at finer numerical increments. “Không ủng hộ” weakens “pointed against” from evidence against the interpretation to an absence of support.  
  Proposed fix: <b>Trước đây:</b> <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX Research</a> (2020) cho thấy các số tiền tính bằng bitcoin được ghi theo những nấc giá trị ngày càng nhỏ. Đây là một dấu hiệu đi ngược với nhận định rằng bitcoin đang trở thành đơn vị dùng để tính và biểu thị giá trị. Một nghiên cứu năm 2024 về phân cụm địa chỉ giả định rằng người ta chọn số tiền theo đơn vị đô la.
- **F45** (major, segment 307): “Giai đoạn lịch sử có giá của Bitcoin” can suggest the period when bitcoin had any price, rather than the period covered by the price data.  
  Proposed fix: Trong số các nghiên cứu chúng tôi đã đọc, không có nghiên cứu nào so sánh tỷ lệ số tiền tròn theo đô la và theo bitcoin trên cùng các đầu ra, theo từng nhóm số tiền, trong suốt giai đoạn có dữ liệu giá bitcoin (tháng 8 năm 2010 đến tháng 12 năm 2026).

## Minimal-diff review, 2026-12-29

Segments [67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 67 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2027-01-01

Segments [50, 66] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. Segment 66 needs to distinguish whole transactions from all transactions, state the fee finding as a proportion, and make clear which possible explanation neither study tested.

- **F46** (major, segment 66): “Cho toàn bộ giao dịch” can mean “for all transactions.” The English says the dollar ranges were applied to each transaction as a whole, not to its individual outputs.  
  Proposed fix: Nghiên cứu về phí dùng cùng các khoảng giá trị tính bằng đô la, nhưng áp dụng các khoảng đó cho tổng giá trị của từng giao dịch.
- **F47** (critical, segment 66): “Mất một phần giá trị lớn hơn nhiều cho phí” can be read as a larger absolute fee. The finding is that fees took a much larger proportion of the value of small transactions.  
  Proposed fix: Nghiên cứu đó cho thấy phí chiếm tỷ lệ lớn hơn nhiều trong giá trị của các giao dịch nhỏ.
- **F48** (major, segment 66): “Rời khỏi Bitcoin” can imply that small payments stopped using bitcoin altogether, rather than moving off the Bitcoin blockchain. The trailing “mà cả hai nghiên cứu đều không kiểm tra” also leaves it unclear whether neither study tested that possible shift or whether neither examined the rise in fees.  
  Proposed fix: Phát hiện này có liên quan đến một cách giải thích khả dĩ khác cho kết quả của nghiên cứu này: khi phí tăng, các khoản thanh toán nhỏ có thể đã được chuyển ra ngoài chuỗi Bitcoin. Không nghiên cứu nào trong hai nghiên cứu kiểm tra giả thuyết này.
