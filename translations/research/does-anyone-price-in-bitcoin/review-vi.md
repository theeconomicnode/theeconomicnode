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
