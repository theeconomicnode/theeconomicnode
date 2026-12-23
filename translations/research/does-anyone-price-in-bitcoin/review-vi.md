# Translation review: /vi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8b1dbedf84db5db01ce7ffb07969abcecc68b6c70b9cd9c2cfd2d38024e90ace`; 29322 tokens in, 13264 out; about $0.19.

Segments reviewed this round: [2, 5, 8, 11, 12, 13, 14, 15, 20, 21, 22, 23, 24, 25, 29, 30, 31, 32, 33, 37, 40, 43, 44, 45, 50, 53, 55, 61, 63, 72, 74, 79, 82, 83, 87, 90, 95, 96, 98, 100, 101, 103, 104, 105, 107, 108, 129, 134, 135, 136, 137, 174, 181, 182, 183, 185, 187, 188, 191, 243, 244, 259, 266, 269, 274, 277, 278, 279, 281, 282, 284, 285, 287, 288, 290, 291, 296, 298, 299, 302, 303, 304, 305, 308, 338] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation sometimes narrows the study’s economic question to what people charge, obscures which measures are being compared, or changes how a methodological choice is described. Several chart texts also need clearer wording to work on their own.

## Findings

- **F1** (major, segment 2): In the standalone description, “Mọi khối từ 2010, được kiểm định bằng các dự đoán đã đóng băng” reads as though the blocks were tested using the predictions. It also leaves “khối” unexplained and uses “đóng băng” as unexplained research jargon.  
  Proposed fix: Các số tiền nhỏ bằng bitcoin hiện tròn khi tính bằng đô la hay khi tính bằng bitcoin? Nghiên cứu dùng toàn bộ các khối dữ liệu giao dịch Bitcoin từ năm 2010 để kiểm định các dự đoán đã được chốt trước khi mở dữ liệu.
- **F2** (major, segment 5): “Đơn vị mà người ta dùng để tính tiền” can mean the unit used to work out what to charge. The English asks how a currency becomes a unit in which people reckon monetary amounts more generally.  
  Proposed fix: Số tiền tròn chỉ là một manh mối, không phải bằng chứng, về một câu hỏi lâu nay trong kinh tế học: làm thế nào một loại tiền mới trở thành đơn vị mà người ta dùng để tính toán các khoản tiền.
- **F3** (critical, segment 8): “Không kém” leaves open a higher frequency for bitcoin rounding; “just as often” states a match.  
  Proposed fix: <b>Năm 2025, các coin bitcoin (tức từng phần bitcoin riêng biệt) có giá trị dưới 100 đô la thường có giá trị là số nguyên khi tính bằng đô la, và tỷ lệ tròn khi tính bằng bitcoin cũng ngang bằng.</b>
- **F4** (major, segment 14): “Thường xuyên hơn số tiền tròn” compares a frequency with an amount, obscuring the comparison between the shares of the same group of small coins.  
  Proposed fix: Với các coin bitcoin lớn, kết quả ngược lại. Trong các coin bitcoin nhỏ (dưới 100 đô la) năm 2025, tỷ lệ có giá trị tròn theo đô la cao hơn tỷ lệ có số tiền là bội số của bước bitcoin lớn, nhưng không cao hơn tỷ lệ tính theo bước bitcoin nhỏ.
- **F5** (major, segment 15): “Thường xuyên hơn số tiền tròn” again compares a frequency with an amount, and “ngang bằng” leaves the finer-step comparator implicit after that malformed comparison.  
  Proposed fix: Một manh mối, không phải bằng chứng. Trong các coin bitcoin nhỏ (dưới 100 đô la) năm 2025, tỷ lệ có giá trị tròn theo đô la cao hơn tỷ lệ có số tiền là bội số của bước bitcoin lớn. Tỷ lệ tính theo bước bitcoin nhỏ ngang với tỷ lệ tròn theo đô la.
- **F6** (major, segment 20): “Dùng để tính tiền” suggests calculating a charge rather than using a currency as a general unit of account.  
  Proposed fix: Nhìn từ bên ngoài Bitcoin, câu hỏi là làm thế nào một loại tiền mới trở thành đơn vị mà người ta dùng để tính toán các khoản tiền.
- **F7** (major, segment 21): “Không ai tính tiền bằng bitcoin” reads as a claim that nobody charges in bitcoin, rather than that nobody reckons amounts in bitcoin. “Việc đó” then makes it unclear that rounding is what cannot settle the claim.  
  Proposed fix: Nếu bạn nghe nói không ai dùng bitcoin làm đơn vị để tính toán các khoản tiền, thì việc các số tiền có tròn hay không cũng không thể phân định điều đó: ở bước bitcoin trị giá một đô la, số tiền tròn theo bitcoin vẫn nhiều hơn số tiền tròn theo đô la.
- **F8** (major, segment 23): The standalone chart text uses “bước bitcoin nhỏ hơn” without identifying the step or saying what it is smaller than. A reader cannot tell which amounts qualify.  
  Proposed fix: Tỷ lệ hằng năm các coin bitcoin nhỏ có số tiền là bội số của 0,00001 bitcoin, cùng tỷ lệ trung bình trong những năm đầu và những năm gần đây.
- **F9** (major, segment 30): “Phần lớn sự thay đổi … là phép tính số học” makes the observed change sound like a calculation. The English identifies which component accounts for most of the change, without explaining why that component moved.  
  Proposed fix: Điều bất ngờ thứ hai: xét về mặt số học, phần lớn mức thay đổi dài hạn của chênh lệch giữa hai tỷ lệ đến từ việc tỷ lệ tròn theo bitcoin giảm dần.
- **F10** (major, segment 31): “Bội số của bước bitcoin” leaves the standalone title dependent on knowing what a bitcoin step is.  
  Proposed fix: Trong các số tiền lớn, 10,9% là bội số của một lượng bitcoin trị giá mười đô la, còn 0,4% tròn khi tính bằng đô la
- **F11** (major, segment 32): “Bước bitcoin trị giá một đô la” is an unexplained label in the standalone chart text. The comparison is with multiples of a quantity of bitcoin worth one dollar.  
  Proposed fix: Tỷ lệ số tiền tròn theo đô la hoặc theo bitcoin trong năm 2025, theo nhóm giá trị. Trong nhóm số tiền lớn, 12,2% là bội số của một lượng bitcoin trị giá một đô la.
- **F12** (major, segment 33): “Mô hình này” suggests a model rather than an observed pattern across size groups, and “bước của nó” makes the step sound like a property of the amount rather than a rule of the test.  
  Proposed fix: Một phần khác biệt quan sát được giữa các nhóm có thể do cách thử độ tròn theo bitcoin: số tiền thấp hơn bước dùng trong phép thử không thể đạt tiêu chí, và tiêu chí này không khắt khe như nhau ở mọi nhóm giá trị.
- **F13** (major, segment 44): “Dùng các đơn vị bitcoin nhỏ để tính tiền” suggests people working out what to charge. The hypothesis concerns people who reckon amounts in small bitcoin units, regardless of how anything is priced.  
  Proposed fix: Những người dùng các đơn vị bitcoin nhỏ để tính toán các khoản tiền có thể đã chuyển các khoản thanh toán nhỏ sang đó khi phí tăng; nếu vậy, tỷ lệ đầu ra trên chuỗi có số tiền tròn theo bitcoin sẽ thấp hơn.
- **F14** (major, segment 45): “Một số 50 đô la tròn có thể là ai đó … hoặc một ví” equates a recorded amount with a person or wallet. These are possible explanations for the amount, not what the amount itself is.  
  Proposed fix: Một số tiền tròn 50 đô la có thể phản ánh việc ai đó mua một lượng bitcoin trị giá 50 đô la hoặc nhập số tiền bằng đô la trong ví, thay vì phản ánh một mức giá 50 đô la.
- **F15** (major, segment 53): “Việc một số tiền tròn” makes the conclusion about a single round amount. The English describes what the rounding measure as a whole can show, and contrasts it with what the study cannot infer.  
  Proposed fix: Việc xét độ tròn chỉ cho thấy các số tiền được ghi như thế nào, chứ không cho thấy người ta có ý định gì hay thứ gì được định giá theo đơn vị nào.
- **F16** (critical, segment 90): “Một nguồn giá” narrows “price input” to the provider of the prices. The disclosed change concerns the input data: the code used Kraken trade history rather than daily candles, without necessarily changing providers.  
  Proposed fix: Kiểm tra ngày ít biến động dùng một tập đối tượng, dữ liệu giá đầu vào và một quy tắc xác định thời điểm mà chúng tôi đã ấn định trong mã trước lượt chạy.
- **F17** (critical, segment 101): “Nguồn có thể tạo ra các đầu ra lớn” makes the hypothesis about what created the outputs, rather than what might explain why their amounts are round in bitcoin. “Dịch vụ lưu ký” also narrows custody to a service provider.  
  Proposed fix: Các giao dịch chuyển tiền liên quan đến lưu ký, sàn giao dịch và ngân quỹ là một số khả năng có thể giải thích vì sao số tiền của các đầu ra lớn tròn theo bitcoin; nghiên cứu này không xác định được khả năng nào, và độ tròn này không phải là bằng chứng về việc định giá.
- **F18** (major, segment 103): “Rơi vào số đếm bitcoin” can be read as contributing to a count of bitcoin rather than qualifying as an output whose amount is round in bitcoin.  
  Proposed fix: Tiền thừa có thể được tính vào nhóm đầu ra tròn theo bitcoin, có thể nằm gần một mức tròn theo đô la hoặc rơi vào dải dùng để ước tính mức nền, nên có thể làm thay đổi tỷ lệ tròn theo bitcoin hoặc tỷ lệ tròn theo đô la.
- **F19** (major, segment 104): “Dùng sats để tính tiền” suggests charging in sats. The English hypothesizes a change in where small payments happen among people who reckon amounts in sats; it does not say they set prices in sats.  
  Proposed fix: Những người dùng sats để tính toán các khoản tiền có thể đã chuyển các khoản thanh toán nhỏ sang đó khi phí tăng; nếu vậy, tỷ lệ đầu ra trên chuỗi có số tiền tròn theo bitcoin sẽ thấp hơn. Đây là một giả thuyết, không phải một phát hiện.
- **F20** (major, segment 105): “Một số tiền … có thể là ai đó … hoặc một ví” again equates the amount with a person or wallet rather than distinguishing the recorded amount from its possible explanations.  
  Proposed fix: Một số tiền tròn 50 đô la có thể phản ánh việc ai đó mua một lượng bitcoin trị giá 50 đô la hoặc nhập số tiền bằng đô la trong ví, thay vì phản ánh một mức giá 50 đô la.
- **F21** (major, segment 108): “Thời điểm phù hợp với các giao thức token” can sound as if the timing conforms to protocol rules. The English says the timing of the increase is consistent with token activity, without identifying token outputs.  
  Proposed fix: Thời điểm số đầu ra tăng phù hợp với thời điểm hoạt động của các giao thức token, nhưng dữ liệu này không cho phép xác định đầu ra nào liên quan đến các giao thức đó.
- **F22** (major, segment 134): “Phía trên lưới” reads like a position on a chart, obscuring the condition that the amount is above the minimum bitcoin step. “Mô hình theo quy mô” then recasts the observed size pattern as a model.  
  Proposed fix: Với số tiền cao hơn bước tối thiểu đó, việc số tiền có phải là bội số chính xác hay không phụ thuộc vào cách các số tiền phân bố, chứ không chỉ vào độ lớn của số tiền; vì vậy, đầu ra lớn không dễ đạt tiêu chí hơn chỉ vì có số tiền lớn. […] Một phần khác biệt quan sát được giữa các nhóm giá trị, cũng như một phần mức giảm, có thể do cách đo này chứ không phải do hành vi.
- **F23** (major, segment 135): “Làm phình phía bitcoin” and “tập hợp đô la hẹp” obscure what may have been inflated and what is narrow: the measured bitcoin-round share and the set of qualifying dollar values.  
  Proposed fix: Các đầu ra inscription có thể đã đẩy tỷ lệ tròn theo bitcoin lên trong năm 2023 (một giả thuyết, chưa được kiểm tra). Chỉ một số ít mức giá trị bằng đô la được tính là tròn (30, 40 và 75 đô la không được tính), trong khi mọi bội số của 10.000 sats đều được tính.
- **F24** (major, segment 136): “Đưa những người tính bằng sats ra khỏi chuỗi” sounds as though people were removed from the blockchain. The hypothesis is that they shifted their activity off-chain.  
  Proposed fix: Áp lực từ phí và Lightning có thể đã khiến những người dùng sats để tính toán các khoản tiền chuyển sang giao dịch ngoài chuỗi.
- **F25** (critical, segment 137): “Con số đô la” and “con số bitcoin” can refer to monetary amounts, but the comparison is between an adjusted share and an unadjusted share. The resulting lead of “0,03 điểm” is a difference in percentage points.  
  Proposed fix: Tỷ lệ tròn theo đô la đã được trừ phần dự kiến do ngẫu nhiên, còn tỷ lệ tròn theo bitcoin chưa được điều chỉnh. Phép hiệu chỉnh của giao thức theo giả định xác suất đồng đều đối với sats (trừ 0,01% ở mức 10.000 sats, 0,1% ở mức 1.000 sats) không đảo ngược kết quả nào, nhưng thu hẹp chênh lệch mà tỷ lệ tròn theo bitcoin ở bước 1.000 sats dẫn trước tỷ lệ tròn theo đô la trong năm 2026 xuống còn 0,03 điểm phần trăm, một mức mà chúng tôi không coi là có ý nghĩa thực tế.
- **F26** (major, segment 182): “Cạnh con số chính” changes the disclosure’s placement: the 1,000-sat result is stated next to the headline, not next to a number. The coordinated clauses also make it sound as though displaying that result is a condition for the measured dollar lead.  
  Proposed fix: Tỷ lệ tròn theo đô la chỉ dẫn trước khi độ tròn theo bitcoin được tính ở bước từ 10.000 sats trở lên; kết quả ở bước 1.000 sats được nêu ngay cạnh tiêu đề, và mức giảm vẫn đứng vững.
- **F27** (major, segment 185): “Chúng nằm ở đâu thì chưa biết” sounds like an unknown location. The uncertainty is where CoinJoin outputs fall in the measured comparisons.  
  Proposed fix: Các đầu ra CoinJoin là một giả thuyết nữa; chưa biết chúng rơi vào đâu trong các nhóm đang xét.
- **F28** (major, segment 188): The standalone chart text “số coin … nhiều hơn số coin … của bước bitcoin lớn hơn là bao nhiêu” makes it hard to identify which quantities are being compared and what the larger step is.  
  Proposed fix: Mỗi năm, tính trên 100 coin bitcoin nhỏ, số coin tròn theo đô la nhiều hơn bao nhiêu so với số coin có số tiền là bội số của 0,0001 bitcoin?
- **F29** (major, segment 243): “Thuật toán nào cho năm đảo vị trí vào mọi ngày” suggests a crossover evaluated separately on every day. “All-days” refers to pooling all days, in contrast to restricting the analysis to calm days.  
  Proposed fix: (T1–T6 không quy định thuật toán xác định năm đảo vị trí khi gộp tất cả các ngày, nên đây là quy tắc do chúng tôi đặt ra)
- **F30** (critical, segment 244): “Lựa chọn đó đã được cam kết” reads as a pledge. The English says the implementation choice was committed and logged before the run, a disclosure about its recorded provenance.  
  Proposed fix: Lựa chọn đó đã được lưu trong lịch sử phiên bản của mã và ghi nhật ký trước lượt chạy, nhưng không có trong văn bản đã đóng băng.
- **F31** (major, segment 244): “Một nguồn thay thế Bitstamp” can mean a source that would replace Bitstamp. Bitstamp is instead the permitted substitute for Kraken, and its use would have to be logged.  
  Proposed fix: Bản sửa đổi cũng quy định dùng dữ liệu nến ngày của Kraken (hoặc dữ liệu thay thế từ Bitstamp nếu việc thay thế được ghi nhật ký).
- **F32** (critical, segment 266): “Đo mức làm tròn” suggests measuring an act of rounding. The study measures how often the same recorded output amounts meet the two roundness criteria; it does not observe anyone rounding them.  
  Proposed fix: Trong các công trình chúng tôi đã đọc, không công trình nào đo trên cùng một tập đầu ra của Bitcoin xem số tiền tròn theo đô la và tròn theo bitcoin thường gặp đến mức nào.
- **F33** (major, segment 298): The repeated standalone title again leaves “bội số của bước bitcoin” unexplained.  
  Proposed fix: <b>Trong các số tiền lớn, 10,9% là bội số của một lượng bitcoin trị giá mười đô la, còn 0,4% tròn khi tính bằng đô la</b>
- **F34** (major, segment 299): “Một phần của mô hình này” suggests the chart shows a model. The English is referring to the observed differences across size groups.  
  Proposed fix: Một phần khác biệt quan sát được giữa các nhóm có thể do cách thử độ tròn theo bitcoin: đầu ra có số tiền thấp hơn bước dùng trong phép thử không thể đạt tiêu chí, và tiêu chí này không khắt khe như nhau ở mọi nhóm giá trị.
- **F35** (major, segment 303): “Phần lớn sự thay đổi … là phép tính số học” again describes the change as a calculation, rather than identifying which share accounts for most of the change in the gap.  
  Proposed fix: Điều bất ngờ thứ hai: xét về mặt số học, phần lớn mức thay đổi dài hạn của chênh lệch giữa hai tỷ lệ đến từ việc tỷ lệ tròn theo bitcoin giảm dần.
- **F36** (major, segment 304): “Dùng bitcoin để tính tiền” can imply calculating a price to charge. “Các số tiền bitcoin tròn” also blurs the distinction between being an amount of bitcoin and being round when measured in bitcoin.  
  Proposed fix: Việc xét độ tròn cũng không thể loại trừ khả năng người ta dùng bitcoin làm đơn vị để tính toán các khoản tiền: theo thước đo dùng bước nhỏ hơn là 1.000 sats, số tiền tròn theo bitcoin vẫn nhiều hơn số tiền tròn theo đô la.
- **F37** (major, segment 305): “Đơn vị mà người ta dùng để tính tiền” again narrows the economic question to calculating charges.  
  Proposed fix: Nhìn từ bên ngoài Bitcoin, câu hỏi là làm thế nào một loại tiền mới trở thành đơn vị mà người ta dùng để tính toán các khoản tiền.
- **F38** (major, segment 308): In “tỷ lệ tròn theo bitcoin chính,” “chính” appears to modify bitcoin rather than the measure. The qualification matters because the dollar lead does not hold against the finer bitcoin measure.  
  Proposed fix: <b>Hiện nay:</b> chúng tôi có thể nói rằng trong các đầu ra nhỏ trên chuỗi, tỷ lệ tròn theo đô la sau khi trừ phần dự kiến do ngẫu nhiên cao hơn tỷ lệ tròn theo bitcoin tính theo thước đo chính ở bước 10.000 sats.
- **F26@r1** (major, segment 52): “Đơn vị tính toán” can mean a unit for doing calculations. “Unit of account” here is the economic function of expressing prices and amounts in a common unit.  
  Proposed fix: Bitcoin có được dùng làm đơn vị hạch toán không?
- **F65@r1** (major, segment 263): “Vị thế đơn vị tính toán” misnames the economic function addressed in the cited conclusion.  
  Proposed fix: Nghiên cứu kết luận rằng việc bitcoin trở thành đơn vị hạch toán “vẫn phần nào chỉ là chuyện viển vông”.
- **F66@r1** (major, segment 265): “Đơn vị tính toán” describes a unit for calculation, rather than a unit of account.  
  Proposed fix: Use “lập luận dựa trên dữ liệu giá rằng bitcoin không đáp ứng được vai trò đơn vị hạch toán”.
- **F89@r1** (major, segment 307): “Đơn vị tính toán” again misnames the economic function at issue and breaks consistency with the FAQ and prior-work discussion.  
  Proposed fix: Use “một xu hướng không ủng hộ nhận định rằng bitcoin đang trở thành đơn vị hạch toán”.

## Could not verify

- The omitted segments prevent verification of the first use and gloss of each required loanword across the full page.
- The rendered charts and tables were not supplied, so the correspondence of line styles, bar colors and table labels to the translated references could not be checked.
- The target headings and full linked sections were not supplied, so the exact wording of cross-referenced headings could not be checked against their destinations.
