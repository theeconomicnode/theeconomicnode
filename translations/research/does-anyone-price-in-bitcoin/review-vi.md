# Translation review: /vi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `26736359a2bc37ac0c011a97f2022700dbd99e430aa168342503e9e48e618479`; 40663 tokens in, 15756 out; about $0.12.

## Verdict

Only after the fixes below. The Vietnamese sometimes describes an act of rounding where the English reports amounts that are already round. It also obscures which outputs were counted, whether the all-days results pool days or apply to each day, and what the calm-day table means by a tie. Those distinctions affect how readers interpret the findings and their limitations.

## Findings

- **F1** (critical, segment 11): “Một phần trăm triệu bitcoin” can be read as one percent of a million bitcoin. “Dao động trong khoảng … mỗi năm” can also suggest that the rate moved by that much each year, rather than that the yearly rates lay in that range.  
  Proposed fix: Use “một sat bằng một phần trong một trăm triệu phần bằng nhau của một bitcoin” and “Tỷ lệ hằng năm tròn theo đô la nằm trong khoảng từ 1,7% đến 5,1%, trung bình cao hơn một chút so với giai đoạn 2015–19.”
- **F2** (critical, segment 12): “Tính xuống đến 1.000 sats” can be read as lowering a minimum amount, rather than counting exact multiples at a finer step.  
  Proposed fix: “Nếu tính cả các bội số của 1.000 sats, 5,6% tròn theo bitcoin.”
- **F3** (critical, segment 13): “Sự khác biệt về cách làm tròn” says the data show a difference in how amounts are rounded. The finding is about how often the recorded amounts are round, not how they were set.  
  Proposed fix: “Dữ liệu cho thấy sự khác biệt về tỷ lệ số tiền tròn, chứ không cho biết vì sao có sự khác biệt đó: dữ liệu không phân biệt được khoản tiết kiệm, khoản thanh toán hay khoản chuyển giữa các tài khoản.”
- **F4** (critical, segment 23): “Một phần trăm triệu bitcoin” makes the sat unit ambiguous, and the formal definition of “đầu ra” omits the glossary’s English equivalent.  
  Proposed fix: “...với mỗi <dfn>đầu ra</dfn> (output, tức một đồng coin do giao dịch tạo ra), chúng tôi xét xem số tiền của đầu ra đó tròn theo loại tiền nào. Số tiền bitcoin được tính bằng <dfn>sats</dfn>: một sat bằng một phần trong một trăm triệu phần bằng nhau của một bitcoin.”
- **F5** (major, segment 27): “Màu cam đậm” identifies the bar by darkness, whereas “solid orange” identifies it by its solid fill.  
  Proposed fix: “Cột tô liền màu cam biểu thị tỷ lệ tròn theo 10.000 sats, còn cột nhạt hơn tính cả các bội số của 1.000 sats.”
- **F6** (critical, segment 31): “Điểm” leaves the unit of the changes in shares unstated, especially the bare “0,7”. “Con người tính tiền theo loại tiền nào” can also mean what currency people charge in, which is not what “which money people count in” says.  
  Proposed fix: “Giữa giai đoạn 2015–19 và 2022–26, tỷ lệ tròn theo 10.000 sats giảm khoảng 13 điểm phần trăm, còn tỷ lệ tròn theo đô la tăng chưa đến 1 điểm phần trăm. Thay đổi cuối cùng, từ 2024 sang 2025, đến từ cả hai phía: tỷ lệ theo đô la tăng 2,3 điểm phần trăm, còn tỷ lệ theo bitcoin giảm 0,7 điểm phần trăm.” Use “về loại tiền mà người ta lấy làm đơn vị để tính” in the closing sentence.
- **F7** (critical, segment 33): “Bằng chứng cho thấy rằng” is more assertive than “the evidence suggests”, and “nhiều hơn thước đo” compares amounts with a measure rather than with the amounts counted by that measure.  
  Proposed fix: “Bằng chứng gợi ý rằng, trong các đầu ra nhỏ trên chuỗi, số tiền tròn theo bitcoin đã trở nên hiếm, và số tiền tròn theo đô la nay nhiều hơn số tiền tròn theo bitcoin tính theo thước đo chính.”
- **F8** (major, segment 34): “Đang trôi đi vì những lý do cơ học” does not make clear that the measured shares may be changing because of how the tests work, rather than because of behavior.  
  Proposed fix: “Nhưng hai thước đo có thể đang thay đổi do cách đo, chứ không phải do hành vi. Hai cơ chế sau là quan trọng nhất.”
- **F9** (critical, segment 35): “Mức này” can refer to the degree of rounding or the amount missed, whereas “it changes from year to year” refers to volatility. “Che đi việc làm tròn” also makes the object being missed sound like an action.  
  Proposed fix: “Vì vậy, biến động giá khiến một số số tiền tròn theo đô la không được phát hiện, và mức độ biến động giá thay đổi theo từng năm.”
- **F10** (critical, segment 39): “Việc làm tròn theo đô la thể hiện rõ nhất” can be read as evidence that people round amounts in dollars on calm days. The chart reports the observed share of amounts that are round.  
  Proposed fix: “Tỷ lệ tròn theo đô la cao nhất vào những ngày ít biến động”
- **F11** (major, segment 40): “Theo mức giá di chuyển giữa đỉnh và đáy” does not clearly identify the grouping variable as the gap between the daily high and low.  
  Proposed fix: “Tỷ lệ đầu ra nhỏ (dưới 100 đô la) trong các giao dịch đơn giản có số tiền tròn theo từng loại tiền, năm 2025, phân theo mức chênh lệch giữa giá cao nhất và thấp nhất trong ngày”
- **F12** (major, segment 56): “Mua 50 đô la bitcoin” does not clearly say that 50 dollars is the value of the bitcoin purchased.  
  Proposed fix: “Điều còn bỏ ngỏ là bước cố định giải thích được bao nhiêu phần của mức giảm và của sự khác biệt theo quy mô số tiền, và liệu một số tiền tròn 50 đô la là một mức giá hay là khoản tiền dùng để mua một lượng bitcoin trị giá 50 đô la.”
- **F13** (critical, segment 58): “Loại tiền mà ai đó nghĩ đến” means the currency someone thinks about, not the currency they use as a mental unit. “Việc làm tròn” also suggests that the study observes an action rather than roundness.  
  Proposed fix: “Cách giải thích đó là một ý tưởng mà nghiên cứu này không thể kiểm định: việc số tiền có tròn hay không không cho biết mức giá, loại tiền mà người ta lấy làm đơn vị tính trong đầu, hay giai đoạn phát triển của tiền tệ.”
- **F14** (critical, segment 61): “Có thể làm dịch chuyển cả hai tỷ lệ” says change outputs could move both shares. “Could shift either share” identifies either share as potentially affected without saying both would move.  
  Proposed fix: “Tiền thừa có thể được tính vào nhóm tròn theo bitcoin, nằm gần một mức đô la tròn hoặc rơi vào dải nền, nên có thể ảnh hưởng đến tỷ lệ theo bitcoin hoặc tỷ lệ theo đô la. Dữ liệu này không tách riêng được các đầu ra tiền thừa.”
- **F15** (critical, segment 62): “Làm giảm việc làm tròn bitcoin trên chuỗi” implies a reduction in the act of rounding. The hypothesis is that shifting small payments off-chain would lower the observed on-chain share.  
  Proposed fix: “Những người tính bằng sats có thể đã chuyển các khoản thanh toán nhỏ của mình sang đó khi phí tăng; nếu vậy, tỷ lệ số tiền tròn theo bitcoin trên chuỗi sẽ giảm.”
- **F16** (critical, segment 63): “Mua 50 đô la bitcoin” obscures the value of the bitcoin bought, and “cả hai tỷ lệ” changes “either share” to both shares.  
  Proposed fix: “Một số tiền tròn 50 đô la có thể là khoản tiền dùng để mua một lượng bitcoin trị giá 50 đô la, hoặc là số tiền được nhập bằng đô la trong ví, chứ không phải một mức giá 50 đô la. Các quy ước của dịch vụ có thể làm thay đổi tỷ lệ theo đô la hoặc tỷ lệ theo bitcoin mà không có bất kỳ thay đổi nào trong cách định giá: các khoản rút tiền và chi trả của sàn giao dịch, cài đặt mặc định của ví, việc khấu trừ phí và việc chọn coin.”
- **F17** (major, segment 64): “Phần hiệu chỉnh ngẫu nhiên” can mean an adjustment that is itself random. The correction is for overlap expected by chance.  
  Proposed fix: “Chúng tôi không có bằng chứng cho biết phép hiệu chỉnh để loại phần trùng hợp do ngẫu nhiên có bù trừ được hiện tượng này hay không.”
- **F18** (critical, segment 66): “Dẫn trước trong mọi ngày” says dollars lead on each individual day. The chart compares annual shares pooled over all days with annual shares pooled over calm days.  
  Proposed fix: “Từ năm 2025, đô la dẫn trước cả khi tính gộp mọi ngày lẫn khi chỉ tính các ngày ít biến động”
- **F19** (critical, segment 70): “Có nhiều đầu ra nhỏ hơn” can mean there are more smaller outputs, rather than that more of the small outputs meet one criterion. The bars extend left or right; they are not tilted (“nghiêng”).  
  Proposed fix: <b>Cách đọc biểu đồ:</b> cột kéo sang phải nghĩa là số đầu ra nhỏ tròn theo đô la nhiều hơn số đầu ra nhỏ là bội số chính xác của 10.000 sats; cột kéo sang trái nghĩa là ngược lại.
- **F20** (critical, segment 73): “Mọi đầu ra vượt mức năm 2022” can refer to the value of each output. The check concerns excess output counts and assumes none of those excess outputs were round in bitcoin.  
  Proposed fix: “Nếu giả định rằng không đầu ra nào trong phần số lượng tăng thêm so với mức năm 2022 có số tiền tròn theo bitcoin, mức giảm vẫn đứng vững: 21,5% trong giai đoạn 2015–19 so với 8,7% trong giai đoạn 2022–26.”
- **F21** (critical, segment 76): “Đi ngược lại việc bitcoin trở thành” can imply that finer precision impeded bitcoin’s becoming a unit of account. The English says the observation was evidence pointing against that interpretation.  
  Proposed fix: “...cho thấy số tiền bitcoin ngày càng được ghi với độ chính xác cao hơn, một dấu hiệu không ủng hộ nhận định rằng bitcoin đang trở thành đơn vị tính toán...”
- **F22** (critical, segment 77): “Tỷ lệ tròn theo bitcoin chính” makes it unclear what “chính” modifies. “Việc làm tròn bitcoin mờ dần” can suggest a change in how people set amounts, rather than a decline in the observed share.  
  Proposed fix: “<b>Bây giờ:</b> chúng tôi có thể nói rằng, trong các đầu ra nhỏ trên chuỗi, tỷ lệ tròn theo đô la sau khi trừ phần dự kiến do ngẫu nhiên cao hơn tỷ lệ tròn theo bitcoin tính theo thước đo chính. Trong mười năm, phần lớn thay đổi của chênh lệch này là do số tiền tròn theo bitcoin trở nên ít gặp hơn; thay đổi cuối cùng từ 2024 sang 2025 đến từ cả hai phía.”
- **F23** (major, segment 80): “Phép thử làm tròn bitcoin” sounds like a test that rounds amounts. The question is whether a test for detecting round amounts gives the same result when it scales with amount.  
  Proposed fix: “Nếu dùng một phép thử nhận diện số tiền tròn theo bitcoin có tiêu chí thay đổi theo quy mô số tiền, liệu kết quả có tương tự không?”
- **F24** (critical, segment 86): “Đầu ra đơn giản nhỏ” attaches a transaction class to the output itself. “Các số tiền 1.000 sats” can mean only amounts of exactly 1.000 sats, whereas 5,6% includes all exact multiples at that step.  
  Proposed fix: “Năm 2025, 2,0% đầu ra nhỏ trong các giao dịch đơn giản tròn theo 10.000 sats, so với 3,9% tròn theo đô la. Nếu tính cả các bội số của 1.000 sats, tỷ lệ tròn theo bitcoin đạt 5,6%, giảm từ khoảng 21% trong giai đoạn 2015–19.”
- **F25** (critical, segment 88): In “1, 2, 2,5 hoặc 5 × 10ⁿ”, commas serve as both list separators and the decimal marker, and the multiplier can appear to apply only to 5.  
  Proposed fix: Use “một mức đô la tròn, tính bằng cách nhân một trong các hệ số 1; 2; 2,5; hoặc 5 với 10ⁿ”.
- **F26** (major, segment 94): “Đầu ra đơn giản lớn” assigns simplicity to the output, although the class belongs to the transaction. “Rơi xuống dưới lưới” obscures the fact that the comparison is with the minimum step of 10.000 sats.  
  Proposed fix: Use “Khoảng 11% đầu ra lớn trong các giao dịch đơn giản” and “Các đầu ra nhỏ có thể có số tiền dưới ngưỡng 10.000 sats, còn các đầu ra lớn thì không bao giờ thấp hơn ngưỡng đó.”
- **F27** (critical, segment 96): “Một lượt chạy mã được ấn định từ trước” can attach “được ấn định” to the run. The disclosure is that the code was fixed in advance.  
  Proposed fix: “Các con số đã công bố lấy từ một lượt chạy duy nhất, dùng mã đã được ấn định từ trước và dữ liệu đến hết ngày 9 tháng 12 năm 2026.”
- **F28** (critical, segment 111): “Các đầu ra của lượt quét thứ hai được mở” conflates the scan results with Bitcoin transaction outputs. The formula “1, 2, 2,5 hoặc 5 × 10ⁿ” also leaves the list and multiplier ambiguous.  
  Proposed fix: Use “trước khi mở kết quả của lượt quét thứ hai” and “nằm trong phạm vi ±1% quanh một mức giá trị bằng USD tính bằng cách nhân một trong các hệ số 1; 2; 2,5; hoặc 5 với 10ⁿ, theo giá đóng cửa hằng ngày”.
- **F29** (critical, segment 113): “Các đầu ra của lượt quét thứ hai được mở” confuses the results not yet opened with the blockchain outputs being studied, a key distinction in the disclosure about prior exploration.  
  Proposed fix: “Các dự đoán được ấn định và đóng dấu thời gian trên Bitcoin trước khi mở kết quả của lượt quét thứ hai, nhưng lượt quét đầu tiên đã khám phá cùng chuỗi khối đó, nên đây không phải là xác nhận bằng dữ liệu giữ lại.”
- **F30** (major, segment 114): “Full node” is left in English instead of using the glossary’s Vietnamese term in the data-source disclosure.  
  Proposed fix: “Dữ liệu từ nút đầy đủ (full node) của chính chúng tôi”
- **F31** (critical, segment 115): “Các đầu ra của lượt quét thứ hai được mở” misidentifies what the researchers had not yet opened when they timestamped the predictions.  
  Proposed fix: “Chúng tôi đã ghi lại các dự đoán và đóng dấu thời gian cho chúng trên Bitcoin trước khi mở kết quả của lượt quét thứ hai, rồi chạy các phép thử một lần.”
- **F32** (critical, segment 116): “Hiệu ứng nhỏ nhất có ý nghĩa” can mean the smallest statistically significant effect. The English distinguishes the smallest effect that would matter from the smallest effect the test could detect.  
  Proposed fix: “...nên giao thức không nêu mức hiệu ứng nhỏ nhất đủ quan trọng về mặt thực tiễn, cũng không nêu mức hiệu ứng nhỏ nhất mà phép thử có thể phát hiện.”
- **F33** (critical, segment 119): “Phép thử bitcoin mịn hơn thì không” makes it sound as though the test itself failed. What did not hold was the prediction of a dollar lead at the finer level.  
  Proposed fix: “Bảng kết quả của giao thức dùng nhãn này khi mốc đô la vượt lên theo thước đo chính và mức giảm đều đứng vững, nhưng dự đoán về lợi thế của đô la không đứng vững khi dùng thước đo bitcoin có bước nhỏ hơn.”
- **F34** (critical, segment 120): “2023–24 ngang nhau” implies equality. The defined status means the interval includes zero, not that the shares are equal.  
  Proposed fix: “Khi chỉ tính những ngày ít biến động, đô la cũng dẫn trước trong giai đoạn 2020–22 ở nhóm giao dịch đơn giản, còn trong 2023–24 thì không xác định được bên nào dẫn trước.”
- **F35** (critical, segment 122): “Bác bỏ” is stronger than “contradicts”: later evidence can contradict a finding without conclusively refuting it. “Hạn chế” also does not convey that evidence qualifies a finding by adding conditions or narrowing its scope.  
  Proposed fix: “Trạng thái chỉ thay đổi khi bằng chứng về sau tái lập một phát hiện, làm rõ các điều kiện hoặc phạm vi áp dụng của phát hiện đó, hoặc mâu thuẫn với nó; báo cáo này không bao giờ được viết lại.”
- **F36** (critical, segment 124): “Tính xuống đến 1.000 sats” sounds like an amount cutoff, and “việc làm tròn bitcoin vẫn dẫn trước” replaces a comparison of observed shares with an apparent rounding action.  
  Proposed fix: “Nếu tính cả các bội số của 1.000 sats, 5,6% số đầu ra đó tròn theo bitcoin, nên tỷ lệ tròn theo bitcoin vẫn cao hơn ở mức có bước nhỏ hơn này.”
- **F37** (major, segment 125): “Các đầu ra đơn giản nhỏ” makes “simple” a property of the output, rather than the defined transaction class.  
  Proposed fix: “Tỷ lệ đầu ra nhỏ trong các giao dịch đơn giản có số tiền tròn theo 1.000 sats trung bình là 21,5% trong giai đoạn 2015–19 và 6,7% trong giai đoạn 2022–26.”
- **F38** (critical, segment 128): “Trong mọi ngày” implies a day-by-day result, and “2023–24 ngang nhau” implies equal shares rather than an unresolved comparison.  
  Proposed fix: “Đô la dẫn trước lần đầu vào năm 2025, cả khi tính gộp mọi ngày lẫn khi chỉ tính các ngày ít biến động; khi chỉ tính các ngày ít biến động, đô la cũng từng dẫn trước trong giai đoạn 2020–22, còn trong 2023–24 thì không xác định được bên nào dẫn trước.”
- **F39** (critical, segment 129): “So với việc làm tròn 10.000 sats” can mean comparing with an act of rounding or with amounts rounded to exactly 10.000 sats. The result compares the dollar share with shares measured on two bitcoin grids.  
  Proposed fix: “Tỷ lệ tròn theo đô la cao hơn tỷ lệ tròn theo bitcoin tính ở bước 10.000 sats, nhưng không cao hơn tỷ lệ tính ở bước 1.000 sats.”
- **F40** (critical, segment 131): “Việc làm tròn bitcoin” implies an action, while “các chuyển động lưu ký, sàn giao dịch và ngân quỹ” does not clearly describe transfers of funds. The interpretation is that the observed roundness is consistent with those possible types of transfers.  
  Proposed fix: “Việc số tiền ở các đầu ra lớn tròn theo bitcoin phù hợp với khả năng đó là các khoản chuyển tiền liên quan đến lưu ký, sàn giao dịch hoặc ngân quỹ. Đây không phải là bằng chứng về định giá; dữ liệu không phân biệt được các khả năng này.”
- **F41** (critical, segment 142): “1, 2, 2,5 hoặc 5 × 10ⁿ” leaves the coefficients and the scope of the multiplier ambiguous in the formal measure definition.  
  Proposed fix: “Nằm trong phạm vi ±1% (đối xứng theo logarit) quanh một mức đô la tròn tính bằng cách nhân một trong các hệ số 1; 2; 2,5; hoặc 5 với 10ⁿ, từ 0,50 đô la trở lên.”
- **F42** (major, segment 150): “Được kiểm định vào những ngày ít biến động” can describe when the test was run, not which days’ data were used.  
  Proposed fix: “Biến động giá khiến một số số tiền tròn theo đô la không được phát hiện (điều này được kiểm định bằng dữ liệu của những ngày ít biến động).”
- **F43** (major, segment 151): “Các ví nhập số tiền” makes the wallet the party entering the amount, and “không có giá nào cả” can imply no price was involved in a bitcoin purchase. The point is that the round output need not reflect a price for goods or services.  
  Proposed fix: “Các ví cho phép nhập số tiền bằng tiền pháp định và các khoản rút theo lựa chọn ‘mua X đô la’ tạo ra các đầu ra tròn theo đô la mà không phản ánh mức giá nào của hàng hóa hay dịch vụ.”
- **F44** (critical, segment 152): “Các số tiền 1.000 sats” suggests only amounts of exactly 1.000 sats. “0,03 điểm” leaves out the unit of the margin, and “điều chỉnh ngẫu nhiên đồng đều” makes the adjustment itself sound random.  
  Proposed fix: “Phép hiệu chỉnh theo giả định ngẫu nhiên phân bố đều của giao thức đối với sats (trừ 0,01% ở mức 10.000 sats và 0,1% ở mức 1.000 sats) không đảo ngược kết quả nào, nhưng thu hẹp chênh lệch năm 2026 giữa tỷ lệ tròn theo bitcoin ở mức 1.000 sats và tỷ lệ tròn theo đô la xuống còn 0,03 điểm phần trăm.”
- **F45** (critical, segment 155): “Mua hàng” narrows “purchase” to buying goods, excluding a bitcoin purchase. “Hiệu chỉnh ngẫu nhiên” sounds like a random adjustment, and “0,1 điểm” does not identify the change as percentage points.  
  Proposed fix: Use “(thanh toán, tiền thừa, khoản mua, tự chuyển, token)”, “phép hiệu chỉnh để loại phần dự kiến do ngẫu nhiên”, and “Dùng tỷ lệ chính xác làm giảm tỷ lệ tròn theo đô la của mỗi năm khoảng 0,1 điểm phần trăm (năm 2025: từ 3,94% xuống 3,82%) mà không làm thay đổi kết quả phép thử nào hay thứ tự dẫn trước.”
- **F46** (major, segment 156): “Các khoảng của kiểm tra ngày ít biến động lấy mẫu lại theo ngày” says the intervals perform the resampling, obscuring how they are calculated.  
  Proposed fix: “Các khoảng ước lượng của phép kiểm tra ngày ít biến động được tính bằng cách lấy mẫu lại theo ngày. Các khoảng này không bao quát sai số do nguồn giá, thời điểm lấy giá hoặc cách đặc tả phép thử.”
- **F47** (critical, segment 164): “Trước khi các đầu ra của lượt quét thứ hai được mở” confuses the objects studied with the scan results whose opening is relevant to the timestamp disclosure.  
  Proposed fix: “Trước khi mở kết quả của lượt quét thứ hai”
- **F48** (major, segment 172): “Các đầu ra đơn giản nhỏ” assigns the shape class to the outputs, and “bitcoin 10.000 sats” does not say what the test compares.  
  Proposed fix: “Đầu ra nhỏ trong các giao dịch đơn giản: tỷ lệ tròn theo đô la cao hơn tỷ lệ tròn theo bitcoin ở mức 10.000 sats vào năm 2025 và 2026”
- **F49** (major, segment 178): “Các đầu ra nhỏ, dạng gộp so với dạng đơn giản” can be read as two forms of output. The comparison is between outputs in two transaction-shape classes.  
  Proposed fix: “Đầu ra nhỏ trong giao dịch dạng gộp so với đầu ra nhỏ trong giao dịch đơn giản (chỉ báo cáo kết quả, không xếp loại đạt hay không đạt)”
- **F50** (major, segment 187): “Các đầu ra đơn giản lớn” assigns simplicity to the output rather than the transaction.  
  Proposed fix: “Đầu ra lớn trong các giao dịch đơn giản: tỷ lệ tròn theo bitcoin cao hơn tỷ lệ tròn theo đô la”
- **F51** (critical, segment 190): “Biên độ trong ngày trong khoảng 3%” can be read as selecting days with a range of approximately 3%, rather than applying an approximate upper bound.  
  Proposed fix: “Năm đô la vượt lên không đổi khi chỉ tính các ngày ít biến động (biên độ giá trong ngày không quá khoảng 3%)”
- **F52** (critical, segment 191): “2025 trong mọi ngày” can signal that the result holds on each day individually, rather than pooled over all days.  
  Proposed fix: “Loại C1: 2025 khi tính gộp mọi ngày, khi chỉ tính ngày ít biến động và khi chỉ tính ngày rất ít biến động”
- **F53** (critical, segment 192): “Việc làm tròn bitcoin được tính ở mức 10.000 sats trở lên” can be read as retaining all outputs worth at least 10.000 sats. The number refers to the step in the roundness test.  
  Proposed fix: “Lợi thế của đô la chỉ đứng vững khi dùng bước từ 10.000 sats trở lên để xác định số tiền tròn theo bitcoin...”
- **F54** (critical, segment 194): “Chênh nhau trong khoảng 3%” obscures the approximate upper bound; “năm Kraken đầu tiên có đủ dữ liệu” implies complete data even though dates are missing; “ngang nhau” implies equality; and “28 điểm” omits the unit.  
  Proposed fix: Use “chênh nhau không quá khoảng 3%”; “từ năm dương lịch trọn vẹn đầu tiên trong chuỗi dữ liệu Kraken (2014; tệp Kraken thiếu mười ngày của năm này. Năm 2014 bitcoin dẫn trước khoảng 28 điểm phần trăm, nên điều đó không thể ảnh hưởng đến năm đô la vượt lên)”; and “‘Không xác định được bên dẫn trước’ nghĩa là khoảng 95% của hiệu số, tính bằng bootstrap theo ngày, chứa 0 (10.000 lần lấy mẫu, với giá trị seed cố định); điều đó không có nghĩa là hai tỷ lệ bằng nhau.” Refer to “đầu ra nhỏ trong giao dịch đơn giản” in the table description.
- **F55** (critical, segment 199): “Khoảng 95%” can mean “approximately 95%”, and “điểm” does not give the unit of the difference between the shares.  
  Proposed fix: “Khoảng tin cậy 95% cho hiệu số giữa tỷ lệ theo đô la và tỷ lệ theo bitcoin (đô la trừ bitcoin, tính bằng điểm phần trăm)”
- **F56** (critical, segment 231): “Ngang nhau” implies equal shares. This status means the interval for the difference includes zero.  
  Proposed fix: “Không xác định được bên dẫn trước”
- **F57** (critical, segment 234): “Ngang nhau” implies equal shares. This status means the interval for the difference includes zero.  
  Proposed fix: “Không xác định được bên dẫn trước”
- **F58** (critical, segment 242): “Trong mọi ngày” suggests an individual-day claim; “trong khoảng 2%” obscures the upper bound for very calm days; and “hai năm ngang nhau” suggests identical shares.  
  Proposed fix: “Theo quy tắc đã đóng băng, năm bắt đầu chuỗi năm đô la luôn dẫn trước là 2025 khi chỉ tính các ngày ít biến động, cũng như khi tính gộp mọi ngày (loại C1 trong bản sửa đổi). Kết quả cũng là 2025 khi chỉ tính các ngày rất ít biến động (biên độ không quá 2%); với nhóm ngày này, năm 2021 có quá ít ngày để đánh giá, còn năm 2023 đô la dẫn trước.” In the comparison that follows, use “khi tính gộp mọi ngày” and “hai năm không xác định được bên dẫn trước, 2023–24”.
- **F59** (critical, segment 243): “Mọi dạng giao dịch gộp lại” can be mistaken for the batch-shaped class. “Đã được cam kết” does not convey that the code choice was committed before the run. “Lần đầu ở mọi năm sau” obscures the dating rule, and “trong mọi ngày” suggests an individual-day result.  
  Proposed fix: “Bản sửa đổi xác định tập hợp dùng cho phép kiểm tra ngày ít biến động là các đầu ra dưới 100 đô la, tính chung cho mọi dạng giao dịch; việc tách theo dạng giao dịch chỉ là phân tích thứ cấp. Mã của chúng tôi lấy giao dịch đơn giản làm nhóm chính. Lựa chọn đó đã được lưu trong lịch sử phiên bản của mã và ghi vào nhật ký trước lượt chạy, nhưng không có trong văn bản đã đóng băng.” For the reported result, use “Với mọi dạng giao dịch trừ giao dịch hợp nhất, năm bắt đầu chuỗi năm đô la luôn dẫn trước là 2025, cả khi tính gộp mọi ngày (3,66% so với 2,34%) lẫn khi chỉ tính ngày ít biến động (4,74% so với 2,30%), và không có cảnh báo nào về cơ cấu hoạt động được kích hoạt.” Use “khi tính gộp mọi ngày” also in the sentence about point estimates.
- **F60** (critical, segment 256): “Đầu ra đơn giản nhỏ” assigns the transaction class to outputs, and “mọi đầu ra vượt mức đó” could be read as exceeding a value cutoff. The adjustment caps output counts and assumes the excess outputs are not round in bitcoin.  
  Proposed fix: “Số lượng đầu ra nhỏ trong các giao dịch đơn giản ở giai đoạn 2022–26 được giới hạn ở mức năm 2022 (60,0 triệu mỗi năm, quy đổi theo tỷ lệ cho 343 ngày của năm 2026). Giả định rằng không đầu ra nào trong phần số lượng vượt giới hạn đó có số tiền tròn theo bitcoin. Cách này làm giảm mẫu số của các năm gần đây, nên tỷ lệ của các năm đó tăng lên.”
- **F61** (critical, segment 259): “Không mang việc làm tròn bitcoin nào” blurs the assumption about which outputs are counted as round. “Không … đề cập đến bước sat cố định” says the checks do not mention the issue rather than that they do not test its effect.  
  Proposed fix: “Hàng về token giả định rằng không đầu ra nào trong phần tăng thêm của số lượng đầu ra nhỏ kể từ năm 2022 có số tiền tròn theo bitcoin.” Use “Không phép kiểm tra nào trong số này đánh giá ảnh hưởng của bước sat cố định.”
- **F62** (major, segment 261): In the review description, “xem các đầu ra từng dòng một” and “so với … các đầu ra” can be read as reviewing individual blockchain outputs rather than the analysis outputs.  
  Proposed fix: Use “kiểm tra từng dòng trong kết quả phân tích” and “đối chiếu bản nháp của trang với giao thức, mã và kết quả phân tích”.
- **F63** (critical, segment 264): “Ghi đến từng satoshi đầy đủ” can refer to any amount expressed in whole sats, rather than to amounts reported to the finest satoshi digit. That distinction defines the quoted share.  
  Proposed fix: “Tỷ lệ đầu ra có số tiền được ghi đến chữ số hàng satoshi tăng từ khoảng 40% năm 2012 lên hơn 70% trong những năm gần đây (60,1% tính trên mọi năm).” Render the later conclusion as “vị thế đơn vị tính toán ‘vẫn phần nào chỉ là chuyện viển vông’.”
- **F64** (major, segment 265): The central assumption is left untranslated, and “một lưới satoshi được điều chỉnh theo quy mô để bằng khoảng 1 đô la” can imply that the entire grid is worth about one dollar. The dollar value refers to the grid step.  
  Proposed fix: “...xuất phát từ giả định rằng ‘người dùng thường lấy đô la làm đơn vị tính trong đầu’: một trong các quy tắc của họ nhận diện khoản thanh toán trong một giao dịch bằng cách chọn đầu ra có số tiền tròn trên một lưới tính bằng satoshi, với bước lưới tương đương khoảng 1 đô la theo giá ngày hôm đó.”
- **F65** (major, segment 266): “Bài thảo luận của NBER” does not preserve the publication type “NBER working paper”. “Các báo giá trên năm sàn cách nhau vài phút” also leaves it unclear that the quotes, not the exchanges, are separated in time.  
  Proposed fix: Use “bản thảo nghiên cứu của NBER (working paper)” for both citations, and “các mức giá ghi nhận trên năm sàn giao dịch tại những thời điểm cách nhau vài phút chênh nhau gần 7%”.
- **F66** (critical, segment 267): “Trong mọi ngày” makes the main result sound like a lead on every individual day, and “vào 2025 và 2026 cho đến nay” does not clearly attach the partial-period qualifier to 2026 alone.  
  Proposed fix: “Trong các đầu ra nhỏ của giao dịch đơn giản, tỷ lệ tròn theo đô la sau khi trừ phần dự kiến do ngẫu nhiên cao hơn tỷ lệ ở mức 10.000 sats trong năm 2025 và phần đã quan sát của năm 2026, cả khi tính gộp mọi ngày lẫn khi chỉ tính các ngày ít biến động; tỷ lệ theo đô la không cao hơn tỷ lệ ở mức 1.000 sats.”
- **F67** (major, segment 290): “Người phản biện và chỉnh sửa” coordinates a person with an activity and can sound as if a reviewer edited the study directly. The parenthesis labels the round’s functions.  
  Proposed fix: “Rà soát AI bên ngoài, vòng 2 (phản biện và biên tập)”
- **F68** (major, segment 297): “Đầu ra đã đóng băng của kiểm tra” can be mistaken for a transaction output. The materials include the frozen result of the calm-day check.  
  Proposed fix: “...và kết quả đã đóng băng của phép kiểm tra ngày ít biến động.”
- **F69** (major, segment 298): “Một kiểm tra sửa đổi” sounds like a check that was modified, not a check specified in an amendment.  
  Proposed fix: “Mọi con số trên trang này đều gắn với một phép thử đã đóng băng, một phép kiểm tra theo bản sửa đổi hoặc một phép tính thăm dò có ghi rõ tính chất đó.”
- **F70** (critical, segment 334): “Chưa xác nhận” implies confirmation might still be pending. The quoted former label is “Not confirmed”, not “Not yet confirmed”. “Sau sự việc” also obscures that the promised effect-size statement is retrospective, after the results.  
  Proposed fix: Use “‘Đã xác nhận’ và ‘Không được xác nhận’ trong danh sách kết quả trở thành ‘Đứng vững’ và ‘Không đứng vững’”; and “phần trình bày về quy mô hiệu ứng sau khi có kết quả, như đã hứa trên trang phương pháp của chúng tôi, vẫn chưa được bổ sung (phiên bản 1.1)”.
- **F71** (major, segment 338): “Stablecoin tròn theo đô la” attaches roundness to the stablecoin instead of to the amounts studied. “Công bố các nghiên cứu không có được” says to publish inaccessible work rather than disclose which work was unavailable.  
  Proposed fix: Use “bài báo về hiện tượng số tiền tròn theo đô la ở stablecoin (Applied Economics Letters, 2026)” and “nêu rõ những công trình không tiếp cận được”.
- **F72** (critical, segment 339): “Không quan sát được giá cả” says prices could not be observed. The revision log says no prices were observed in the study.  
  Proposed fix: “Các nguồn mới phù hợp với các lưu ý hiện có (một đầu ra không phải là một khoản thanh toán; nghiên cứu này không quan sát thấy mức giá nào).”
- **F73** (major, segment 342): “Phần nêu sau sự việc” sounds like a statement following an incident and does not identify the promised retrospective effect-size statement.  
  Proposed fix: “Ghi chú về quy mô hiệu ứng từng nói rằng phần trình bày bổ sung sau khi có kết quả dự kiến sẽ xuất hiện trong phiên bản 1.1. Phiên bản 1.1 chỉ bổ sung tài liệu tham khảo, nên ghi chú nay nói rằng phần trình bày đó sẽ được bổ sung trong một phiên bản sau.”
- **F74** (major, segment 355): “Các đầu ra của nó” can refer to blockchain outputs. The revision log is pointing readers to the published analysis outputs accompanying the page.  
  Proposed fix: “Bảng chỉ trình bày lại các kết quả đã công bố trên trang này hoặc trong các tệp kết quả đi kèm.”

## Could not verify

- Segment 128 says “first lead in 2025” but also reports earlier calm-day leads; segments 65 and 242 distinguish the lasting lead from earlier leads. The proposed wording preserves “first” rather than silently choosing which meaning was intended.
- Segment 354 describes alternatives as already run and also includes alternatives that were never tested. The segments do not establish how the table distinguishes those groups.
- The supplied material does not include the rendered charts or linked files, so the actual bar styling in segment 27 and the exact scope of the review labelled “technical-artefact review” could not be checked against those materials.
