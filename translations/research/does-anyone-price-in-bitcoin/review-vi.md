# Translation review: /vi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `49c7264e1e601136b2b2aa9e3252f4eebe701e4fbc19ce08096f94c9c52586fd`; 40565 tokens in, 10664 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs clearer wording for the main rounding comparison and several standalone chart texts, and it needs to preserve the strength and scope of the findings and disclosures.

## Findings

- **F1** (major, segment 2): “Mọi khối … được kiểm định bằng các dự đoán” reads as if the blocks were tested using the predictions. The blocks supplied the data used to test the predictions. The standalone description also leaves “khối” unanchored to Bitcoin.  
  Proposed fix: Các số tiền nhỏ bằng bitcoin hiện có giá trị tròn khi tính bằng đô la hay khi tính bằng bitcoin? Nghiên cứu dùng dữ liệu từ mọi khối Bitcoin kể từ năm 2010 để kiểm định các dự đoán đã được chốt trước khi mở dữ liệu.
- **F2** (major, segment 8): “Các đơn vị bitcoin tròn chính” sounds like a set of denominations that are themselves round. It does not tell a standalone reader that these units are used to decide whether an amount counts as round in bitcoin.  
  Proposed fix: <b>Các số tiền nhỏ ghi trên mạng Bitcoin nay có giá trị tròn theo đô la thường xuyên hơn so với khi xét theo các đơn vị chính dùng để nhận diện số tiền tròn theo bitcoin, chủ yếu vì số tiền tròn theo bitcoin đã hiếm đi nhiều.</b>
- **F3** (major, segment 16): “Đã mờ dần trong các đầu ra nhỏ” does not clearly say that round amounts became less common. In a standalone chart title, “đầu ra nhỏ” also leaves unclear what the outputs belong to and what is small about them.  
  Proposed fix: Trong các đầu ra có giá trị nhỏ của giao dịch Bitcoin, số tiền tròn theo bitcoin đã trở nên ít gặp hơn
- **F4** (major, segment 17): In “các đầu ra nhỏ … trong giao dịch đơn giản có số tiền tròn,” the phrase “có số tiền tròn” can modify the transactions rather than the outputs. The chart measures whether each output amount is round.  
  Proposed fix: Tỷ lệ đầu ra có số tiền tròn trong số các đầu ra giá trị nhỏ (dưới 100 đô la) của các giao dịch Bitcoin đơn giản, theo từng năm từ 2014 đến 2026 (năm 2026 tính đến ngày 9 tháng 12)
- **F5** (major, segment 18): In standalone alt text, “Tỷ lệ tròn theo 1.000 sats” and “Tỷ lệ tròn theo 10.000 sats” do not make clear what the percentages count or that the amounts are exact multiples, not amounts rounded to those increments.  
  Proposed fix: Biểu đồ đường dùng thang logarit, thể hiện tỷ lệ đầu ra giá trị nhỏ trong các giao dịch Bitcoin đơn giản có số tiền tròn. Tỷ lệ đầu ra có số tiền là bội số chính xác của 1.000 sats giảm từ 37% năm 2014 xuống 2,5% năm 2026. Tỷ lệ tương ứng với bội số của 10.000 sats giảm từ 31% xuống 0,9%. Tỷ lệ tròn theo đô la dao động từ 1,7% đến 5,1%, không có xu hướng rõ rệt. Tỷ lệ theo đô la vượt tỷ lệ theo bội số của 10.000 sats trong giai đoạn 2021–22, thấp hơn trong giai đoạn 2023–24 và lại cao hơn vào năm 2025 và 2026.
- **F6** (major, segment 25): “Các đầu ra nhỏ nghiêng về đô la” can read as a claim about which currency small outputs are denominated in, rather than which currency their amounts more often look round in.  
  Proposed fix: Trong giao dịch Bitcoin, đầu ra giá trị lớn tròn theo bitcoin nhiều hơn theo đô la; với đầu ra giá trị nhỏ, kết quả nghiêng về số tiền tròn theo đô la
- **F7** (major, segment 26): “Theo quy mô tính ở giá đóng cửa trong ngày” does not clearly convey that the groups are based on each output's value at the daily closing price.  
  Proposed fix: Tỷ lệ đầu ra có số tiền tròn theo từng loại tiền trong các giao dịch Bitcoin đơn giản năm 2025, phân nhóm theo giá trị đầu ra quy đổi theo giá đóng cửa từng ngày
- **F8** (critical, segment 37): “Hai kiểm tra sẽ phân biệt được” reads as an unconditional statement about what the checks will establish. “Would tell these apart” is conditional on carrying out both checks; the second was not possible with these data.  
  Proposed fix: Nếu thực hiện hai phép kiểm tra sau, chúng tôi sẽ phân biệt được hai khả năng này.
- **F9** (major, segment 73): “Thời điểm này phù hợp với các giao thức token” reads as if the timing complies with the protocols. The English says the timing fits a possible connection to token activity, which the data cannot identify.  
  Proposed fix: Thời điểm tăng phù hợp với giả thuyết rằng mức tăng có liên quan đến các giao thức token, nhưng dữ liệu này không cho phép xác định những đầu ra nào liên quan đến các giao thức đó.
- **F10** (critical, segment 83): “Gần như không ủng hộ” means almost no support, stronger than “gives that little support.” “Thước đo làm tròn” also suggests rounding the amounts rather than measuring how often they are already round.  
  Proposed fix: Nếu bạn nghe nói rằng giá hiện được định bằng bitcoin, kết quả đo tần suất xuất hiện của các số tiền tròn chỉ cung cấp ít bằng chứng ủng hộ nhận định đó.
- **F11** (major, segment 100): “Được xây dựng tiếp bởi” obscures that the linked study builds on this one. In the bracketed title, “làm tròn” introduces an act of rounding, whereas the question is which currencies the recorded amounts are already round in.  
  Proposed fix: <b>Nghiên cứu phát triển tiếp từ nghiên cứu này:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Which currencies do Bitcoin amounts round to?</a> [Các số tiền bitcoin có giá trị tròn khi tính bằng loại tiền tệ nào?].
- **F12** (major, segment 118): “Các nghiên cứu như vậy nêu điều này sau đó” can refer to reporting the omission rather than reporting both missing effect-size thresholds. The English says the thresholds themselves are to be stated later.  
  Proposed fix: Trang phương pháp của chúng tôi cho biết các nghiên cứu như vậy nêu hai ngưỡng này sau đó. Với nghiên cứu này, phần nêu hai ngưỡng vẫn chưa được viết và sẽ được bổ sung trong một phiên bản sau.
- **F13** (major, segment 121): “Phép thử bitcoin mịn hơn” uses a word for physical texture where the distinction is the smaller numerical step used to identify round bitcoin amounts.  
  Proposed fix: nhưng dự đoán theo phép thử nhận diện số tiền tròn theo bitcoin với bước nhỏ hơn (1.000 sats) không đứng vững
- **F14** (critical, segment 130): “Đô la dẫn trước lần đầu vào 2025” reads as the first-ever lead, although the same sentence reports earlier leads on calm days. The English “first lead” is ambiguous in isolation; segments 65 and 244 define 2025 as the start of the lasting lead.  
  Proposed fix: <span class="fmeta"><a href="#finding-I4">Phát hiện 6</a> · Suy luận · <b>Được ủng hộ</b></span><br>Tỷ lệ tròn theo đô la bắt đầu dẫn trước liên tục từ năm 2025, cả khi tính gộp mọi ngày lẫn khi chỉ tính những ngày ít biến động. Khi chỉ tính những ngày ít biến động, tỷ lệ này cũng đã dẫn trước trong giai đoạn 2020–22; trong giai đoạn 2023–24 thì không xác định được bên nào dẫn trước.
- **F15** (major, segment 131): “Các dự đoán đứng vững, hẹp hơn” leaves “hẹp hơn” unattached. The classification means that the predictions held only in a narrower form, not that the predictions themselves were narrowed.  
  Proposed fix: Kết quả nghiên cứu: các dự đoán đứng vững trong phạm vi hẹp hơn (loại "đã xác nhận, hẹp hơn" của giao thức; một kiểm tra định trước trên dữ liệu đã được khám phá trước đó).
- **F16** (major, segment 158): “Một chuỗi tính theo số đầu ra” can mean a series of output counts. “Output-weighted” specifies how observations contribute to the series, which explains why repeated automated activity can dominate it.  
  Proposed fix: Hoạt động tự động lặp lại có thể chi phối một chuỗi số liệu trong đó mỗi đầu ra có trọng số như nhau, và các ngày liền kề có liên hệ với nhau.
- **F17** (major, segment 196): “Hạt giống cố định” is a literal rendering that does not identify the fixed seed for the random-number generator used in the bootstrap.  
  Proposed fix: (10.000 lần lấy mẫu lại, với giá trị khởi tạo cố định cho bộ sinh số ngẫu nhiên)
- **F18** (major, segment 246): “Mức giảm nhạy với điều gì?” asks what the decline is sensitive to. The English heading asks how much the measured decline changes under the alternative checks.  
  Proposed fix: Mức giảm thay đổi đến đâu khi đổi cách kiểm tra?
- **F19** (major, segment 263): “Rà soát các yếu tố nhiễu kỹ thuật” says the review examined sources of interference or bias. The English describes a review of the technical artefacts, in which the analysis outputs were checked line by line.  
  Proposed fix: Trong đợt rà soát kỹ thuật, các tệp kết quả phân tích được kiểm tra từng dòng. Sau đó, một đội đỏ (red team) dùng AI đối chiếu bản nháp của trang với giao thức, mã nguồn và các tệp kết quả.
- **F20** (major, segment 268): “Các mức giá ghi nhận trên năm sàn giao dịch” can include completed trade prices. The cited comparison is specifically between price quotes.  
  Proposed fix: các mức giá chào trên năm sàn giao dịch tại những thời điểm cách nhau vài phút chênh nhau gần 7%
- **F21** (major, segment 281): “Các dự đoán đứng vững, hẹp hơn” does not clearly state that the support for the predictions was limited to a narrower form.  
  Proposed fix: Hoàn thành (ngày 10 tháng 12 năm 2026): các dự đoán đứng vững trong phạm vi hẹp hơn (loại "đã xác nhận, hẹp hơn" của giao thức)

## Could not verify

- Segment 130: whether the authors intended “first lead” as shorthand for “first lasting lead.” That reading is supported by segments 65 and 244, but is not explicit in the segment itself.
