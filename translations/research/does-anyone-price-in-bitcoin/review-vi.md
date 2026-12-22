# Translation review: /vi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a726eca9136eb0cf3eebc1083e5b895addd90ad7b08484d6a7f2de6c233eef2f`; 51364 tokens in, 17483 out; about $0.14.

## Verdict

Only after the fixes below. The Vietnamese is not yet faithful enough to publish as a labelled translation: several standalone texts obscure what was counted or which bitcoin step was used, and some passages change the scope or certainty of the findings and limitations.

## Findings

- **F1** (major, segment 2): In the standalone description, “Số tiền bitcoin nhỏ nay tròn” does not clearly say that the same amounts are assessed in two units. “Dữ liệu … kiểm định” makes the data the agent and leaves the testing sequence unclear.  
  Proposed fix: Các số tiền nhỏ bằng bitcoin hiện có giá trị tròn khi tính bằng đô la hay khi tính bằng bitcoin? Nghiên cứu dùng dữ liệu từ mọi khối Bitcoin kể từ năm 2010 để kiểm định các dự đoán đã được chốt trước khi mở dữ liệu.
- **F2** (major, segment 5): “Trông khó nhớ” substitutes difficulty remembering the number for its untidy appearance. “Đơn vị mà mọi người dùng để đếm” suggests counting objects rather than using a monetary unit to express amounts.  
  Proposed fix: Use “Theo một tỷ giá minh họa, số tiền đó tương đương một con số không tròn khi tính bằng bitcoin, chẳng hạn 0,00052381 bitcoin.” End with “Số tiền tròn chỉ là một manh mối, không phải bằng chứng, để tìm hiểu một câu hỏi lâu nay trong kinh tế học: làm thế nào một loại tiền mới trở thành đơn vị mà người ta dùng để tính các khoản tiền.”
- **F3** (major, segment 8): “Các coin bitcoin nhỏ” is the first use of “coin” and leaves the standalone finding open to being read as a count of whole bitcoins or a reference to different currencies.  
  Proposed fix: <b>Năm 2025, các coin bitcoin (tức từng phần bitcoin riêng biệt) trị giá dưới 100 đô la thường có giá trị bằng một số nguyên đô la, và cũng thường có số tiền tròn khi tính bằng bitcoin không kém.</b>
- **F4** (major, segment 11): “Điều đó vượt các bước bitcoin thô, nhưng các bước bitcoin mịn cũng làm tốt không kém” compares a rate with steps themselves and does not explain what “thô” and “mịn” mean.  
  Proposed fix: Năm 2025, các coin bitcoin trị giá dưới 100 đô la thường có giá trị tròn khi tính bằng đô la. Tỷ lệ này cao hơn tỷ lệ coin có số tiền là bội số của bước lớn hơn tính bằng bitcoin, nhưng ngang với tỷ lệ tính theo bước nhỏ hơn.
- **F5** (major, segment 12): “Xuất hiện … so với một bước bitcoin thô” compares the frequency of an observation with the size of a step, and “một bước bitcoin mịn thì không kém” leaves the comparison implicit.  
  Proposed fix: Trong số các coin bitcoin nhỏ năm ngoái, tỷ lệ có giá trị tròn theo đô la cao gấp khoảng hai lần tỷ lệ có số tiền là bội số của bước lớn hơn tính bằng bitcoin. Tỷ lệ tính theo bước bitcoin nhỏ hơn không thấp hơn tỷ lệ theo đô la.
- **F6** (critical, segment 13): “Bitcoin tròn đến mức một đô la, ở 5,6%” can make one dollar sound like the value of the amounts themselves. The 5.6% is the share of small amounts that are multiples of a bitcoin step worth one dollar.  
  Proposed fix: Năm 2025, tỷ lệ tròn theo đô la cao hơn tỷ lệ tròn theo bitcoin khi dùng bước tính bằng bitcoin tương đương mười đô la. Khi dùng bước tính bằng bitcoin tương đương một đô la, 5,6% số tiền nhỏ là bội số của bước đó; tỷ lệ tròn theo đô la không cao hơn mức này.
- **F7** (major, segment 14): “Giá trị đô la tròn trịa nhiều hơn so với các bước bitcoin thô … các bước mịn” obscures that the comparison is between frequencies under two different step sizes.  
  Proposed fix: Kết quả với các coin bitcoin lớn thì ngược lại. Năm 2025, trong số các coin bitcoin trị giá dưới 100 đô la, giá trị tròn theo đô la xuất hiện thường xuyên hơn số tiền là bội số của bước lớn hơn tính bằng bitcoin, nhưng không thường xuyên hơn khi dùng bước bitcoin nhỏ hơn.
- **F8** (major, segment 15): “Các bước bitcoin mịn thì ngang bằng” leaves unclear what is equal. The English compares the frequency of dollar-round values with the frequency of bitcoin-round values at the finer step.  
  Proposed fix: Một manh mối, không phải bằng chứng. Năm 2025, trong số các coin bitcoin trị giá dưới 100 đô la, tỷ lệ có giá trị tròn theo đô la cao hơn tỷ lệ có số tiền là bội số của bước lớn hơn tính bằng bitcoin. Khi dùng bước bitcoin nhỏ hơn, hai tỷ lệ ngang nhau.
- **F9** (major, segment 20): “Đơn vị mà mọi người dùng để đếm” reads as a unit for counting objects rather than a monetary unit people use to express amounts.  
  Proposed fix: Nhìn từ bên ngoài Bitcoin, câu hỏi là làm thế nào một loại tiền mới trở thành đơn vị mà người ta dùng để tính các khoản tiền.
- **F10** (critical, segment 21): “Việc làm tròn” suggests an act of rounding, and “Đó không phải mức giá mà bất kỳ cửa hàng nào tính” can read as ruling out an actual shop price. The limitation is that observed roundness cannot identify prices. “Ở bước một đô la” also fails to say the step is in bitcoin.  
  Proposed fix: Vì vậy, nếu bạn nghe nói giá cả nay được ấn định bằng bitcoin, việc các số tiền có giá trị tròn không thể xác nhận điều đó. Nếu bạn nghe nói không ai dùng bitcoin làm đơn vị để tính các khoản tiền, dấu hiệu này cũng không đủ để kết luận: khi dùng bước tính bằng bitcoin tương đương một đô la, số tiền tròn theo bitcoin vẫn nhiều hơn số tiền tròn theo đô la. Kết quả này không cho biết cửa hàng nào tính giá bao nhiêu.
- **F11** (critical, segment 22): “Số tiền bitcoin tròn đã giảm … trong các số tiền nhỏ” can say that the amounts themselves fell. The percentages refer to the share of small amounts.  
  Proposed fix: Tỷ lệ số tiền nhỏ tròn khi tính bằng bitcoin giảm từ 21,5% xuống 6,7%
- **F12** (major, segment 23): In the standalone chart subtitle, “khớp với bước bitcoin mịn” does not tell readers what qualifies or what makes the step finer.  
  Proposed fix: Tỷ lệ coin bitcoin nhỏ có số tiền là bội số của bước nhỏ hơn tính bằng bitcoin, theo từng năm, cùng mức trung bình của những năm đầu và những năm gần đây
- **F13** (critical, segment 24): “Tròn đến 0,00001 bitcoin giảm” and “Tròn đến 0,0001 bitcoin giảm” can be read as amounts being rounded to those values. The chart shows shares of amounts that are multiples of the specified steps.  
  Proposed fix: Biểu đồ đường, thang logarit. Tỷ lệ số tiền là bội số của 0,00001 bitcoin giảm từ 37% năm 2014 xuống 2,5% năm 2026. Tỷ lệ số tiền là bội số của 0,0001 bitcoin giảm từ 31% xuống 0,9%. Tỷ lệ tròn theo đô la dao động từ 1,7% đến 5,1%, không có xu hướng rõ ràng. Tỷ lệ này vượt đường ứng với bước 0,0001 bitcoin trong 2021–22, thấp hơn trong 2023–24, rồi lại cao hơn trong năm 2025 và 2026.
- **F14** (critical, segment 25): “Các số tiền bitcoin tròn đến khoảng 10 đô la … và khoảng 1 đô la” makes the dollar figures sound like the values of the amounts rather than the values of the bitcoin steps used to classify them.  
  Proposed fix: <b>Cách đọc:</b> cả hai đường màu cam đều kết thúc ở mức thấp hơn nhiều so với lúc bắt đầu: chúng biểu thị tỷ lệ số tiền là bội số của bước tính bằng bitcoin tương đương khoảng 10 đô la (nét liền) hoặc khoảng 1 đô la (nét đứt).
- **F15** (major, segment 29): At first use, “<dfn>đầu ra</dfn> … là một coin” omits the glossary’s English gloss for the technical term. “Phép thử thô hơn” and “phép thử mịn hơn” also obscure that the difference is the size of the step, not the quality of the test.  
  Proposed fix: Khi dùng bước lớn hơn, tức xét các bội số của 0,0001 bitcoin, tỷ lệ theo đô la cao hơn trong nhóm <dfn>đầu ra</dfn> nhỏ (output, tức một coin do giao dịch tạo ra). Khi dùng bước nhỏ hơn, tức xét các bội số của 0,00001 bitcoin, tỷ lệ theo bitcoin cao hơn.
- **F16** (critical, segment 30): “Các số tiền bitcoin tròn mờ dần” obscures the finding that their share fell. “Đô la tăng … bitcoin giảm” makes the currencies, rather than the shares, the quantities that changed.  
  Proposed fix: Điều bất ngờ thứ hai: về dài hạn, xét về mặt số học, phần lớn thay đổi trong chênh lệch giữa hai tỷ lệ đến từ việc tỷ lệ tròn theo bitcoin giảm. Khi so sánh 2015–19 với 2022–26 (lấy trung bình các tỷ lệ hằng năm), tỷ lệ ở phép thử dùng bước bitcoin lớn hơn giảm khoảng 13 điểm phần trăm, còn tỷ lệ theo đô la tăng chưa đến 1 điểm phần trăm. Từ 2024 sang 2025, cả hai tỷ lệ đều thay đổi: tỷ lệ theo đô la tăng 2,3 điểm phần trăm, còn tỷ lệ theo bitcoin giảm 0,7 điểm phần trăm. Mức tăng của tỷ lệ theo đô la chiếm khoảng ba phần tư thay đổi trong chênh lệch ở bước cuối này.
- **F17** (major, segment 31): “Bước bitcoin mười đô la” is opaque in the standalone chart title and can be read as the value of the amounts instead of the value of the bitcoin increment.  
  Proposed fix: Trong các số tiền lớn, 10,9% là bội số của bước tính bằng bitcoin tương đương khoảng mười đô la, còn 0,4% tròn theo đô la
- **F18** (critical, segment 32): “Bước một đô la ở mức 12,2%” does not identify the step as a bitcoin step and can assign the 12.2% to the dollar series.  
  Proposed fix: Tỷ lệ số tiền tròn theo đô la hoặc theo bitcoin năm 2025, theo nhóm giá trị. Trong nhóm số tiền lớn, 12,2% là bội số của bước tính bằng bitcoin tương đương khoảng một đô la.
- **F19** (major, segment 33): “Tròn đến 0,0001 bitcoin” can mean rounded to that amount rather than an exact multiple; “cam nét liền” describes a line style even though the plotted comparison is between bars.  
  Proposed fix: <b>Cách đọc:</b> trong mỗi nhóm giá trị, hãy so sánh cột xanh dương (tròn theo đô la) với các cột cam (bội số của 0,0001 bitcoin, bước tương đương khoảng 10 đô la; cột nhạt hơn dùng bước 0,00001 bitcoin). Tỷ lệ tròn theo đô la chỉ cao hơn ở nhóm dưới 100 đô la, và chỉ cao hơn cột cam đậm.
- **F20** (major, segment 37): “Đang trôi đi vì những lý do cơ học” is a literal rendering that obscures the counterargument: the measured shares could change because of how the test works, without a change in behavior.  
  Proposed fix: Hai thước đo có thể đang thay đổi do chính cách đo, chứ không phải do hành vi. … Vì cách đặt bước cố định này, phép thử trở nên khắt khe hơn đối với các số tiền nhỏ.
- **F21** (critical, segment 40): “Giao dịch … không phải một số tiền được tạo từ ba đầu vào” compares a transaction with an amount instead of clearly excluding a transaction shape.  
  Proposed fix: Giao dịch đơn giản là giao dịch tạo một hoặc hai số tiền, trừ trường hợp một số tiền được tạo từ ba đầu vào trở lên.
- **F22** (major, segment 43): “Các đồng coin” introduces “đồng,” which suggests units of currency rather than separate pieces of bitcoin. This is precisely the distinction the limitation is meant to convey.  
  Proposed fix: Chúng tôi đếm các coin do giao dịch tạo ra, kể cả phần tiền thừa trả lại cho người gửi. Dữ liệu này không cho phép tách riêng phần tiền thừa.
- **F23** (critical, segment 44): “Những người đếm bằng …” is unclear about the monetary unit, and “giảm mức làm tròn bitcoin” can mean less active rounding or less rounding precision. The hypothesis concerns a lower share of on-chain outputs with round bitcoin amounts.  
  Proposed fix: Những người dùng các đơn vị bitcoin nhỏ để tính các khoản tiền có thể đã chuyển các khoản thanh toán nhỏ sang đó khi phí tăng. Nếu vậy, tỷ lệ đầu ra trên chuỗi có số tiền tròn theo bitcoin sẽ giảm.
- **F24** (major, segment 45): “Mua 50 đô la bitcoin” does not clearly say that bitcoin is what is bought and that 50 dollars is its value.  
  Proposed fix: Một số tiền tròn 50 đô la có thể xuất phát từ việc mua một lượng bitcoin trị giá 50 đô la hoặc từ một ví cho nhập số tiền bằng đô la, chứ không nhất thiết là mức giá 50 đô la.
- **F25** (major, segment 50): “Được giữ cố định” suggests that someone deliberately keeps the amount fixed. The question asks whether recurring payment amounts stay fixed in either unit.  
  Proposed fix: Số tiền của các khoản thanh toán định kỳ có không đổi khi tính bằng đô la hay khi tính bằng bitcoin?
- **F26** (major, segment 52): “Đơn vị tính toán” can mean a unit for doing calculations. “Unit of account” here is the economic function of expressing prices and amounts in a common unit.  
  Proposed fix: Bitcoin có được dùng làm đơn vị hạch toán không?
- **F27** (critical, segment 53): “Đầu ra đơn giản nhỏ” assigns the structural classification to the output rather than to its transaction. “Tròn đến 0,0001 bitcoin” can mean rounding to that value, and “việc làm tròn” blurs the distinction between observed roundness and an action.  
  Proposed fix: Chỉ dựa vào thước đo này thì chúng tôi không thể nói. Năm 2025, trong các đầu ra nhỏ của giao dịch đơn giản, 2,0% có số tiền là bội số của 0,0001 bitcoin, so với 3,9% tròn theo đô la. Nếu tính cả các bội số của 0,00001 bitcoin, tỷ lệ tròn theo bitcoin đạt 5,6%, giảm từ mức trung bình hằng năm khoảng 21% trong 2015–19. Việc số tiền tròn theo đơn vị nào chỉ cho thấy cách số tiền được ghi, không cho thấy ý định của người dùng hay hàng hóa hoặc dịch vụ được định giá theo đơn vị nào.
- **F28** (critical, segment 55): “1, 2, 2,5 hoặc 5 × 10ⁿ đô la” can be read as applying the power of ten only to 5. The definition in segment 120 gives its scope: it applies to each coefficient.  
  Proposed fix: Use “một mức đô la tròn tính bằng cách nhân một trong các hệ số 1; 2; 2,5 hoặc 5 với 10ⁿ” for the target figures.
- **F29** (critical, segment 61): “Các đầu ra đơn giản lớn là bội số” assigns the structural classification to the output and makes the outputs themselves multiples. “Rơi xuống dưới lưới” also obscures the eligibility issue: an amount can be smaller than the minimum step.  
  Proposed fix: Khoảng 11% đầu ra lớn trong các giao dịch đơn giản có số tiền là bội số chính xác của 0,0001 bitcoin, chẳng hạn 0,25 hoặc 1,5 bitcoin, so với 0,4% tròn theo đô la. … Số tiền của đầu ra nhỏ có thể thấp hơn bước 0,0001 bitcoin, còn số tiền của đầu ra lớn thì không bao giờ thấp hơn bước này.
- **F30** (critical, segment 63): “Mọi thay đổi sẽ được công bố” leaves the contingency implicit and can sound like a future revision is expected after the answer “Không.” The English says what would happen if there were a change.  
  Proposed fix: Nếu có thay đổi, chúng tôi sẽ công bố một phiên bản mới có ghi ngày và giữ lại bản gốc.
- **F31** (major, segment 72): “Một câu trả lời” omits that the emailed answer is one sentence long.  
  Proposed fix: Mỗi nghiên cứu mới qua email: một câu hỏi, một câu trả lời gói gọn trong một câu và một biểu đồ.
- **F32** (major, segment 74): “Vào các sáng thứ Hai” adds a morning delivery time. The English specifies Mondays, not a time of day.  
  Proposed fix: Một email ngắn vào thứ Hai, chỉ trong những tuần có nghiên cứu mới.
- **F33** (critical, segment 79): “Các đầu ra của lượt quét thứ hai” conflates the results produced by a scan with transaction outputs. The dollar-target formula also allows “× 10ⁿ” to be read as applying only to 5.  
  Proposed fix: Use “Các dự đoán được đóng băng và đóng dấu thời gian trước khi mở kết quả của lượt quét thứ hai, rồi được kiểm định trong một lượt chạy duy nhất.” For the dollar targets, use “một mức đô la tròn tính bằng cách nhân một trong các hệ số 1; 2; 2,5 hoặc 5 với 10ⁿ”.
- **F34** (major, segment 79): The first uses of “sats” and “coinbase” are unglossed, so the minimum size and the excluded output type are not clear to readers entering at the technical summary.  
  Proposed fix: Dùng mọi khối từ 0 đến 979.414, chúng tôi phân loại các đầu ra từ 1.000 sats trở lên (một sat là một phần trăm triệu của một bitcoin) vào những ngày có giá, sau khi loại các đầu ra OP_RETURN và các đầu ra coinbase (đầu ra của giao dịch trả thưởng cho thợ đào khối), để xác định chúng tròn theo đô la hay theo bitcoin.
- **F35** (critical, segment 82): “Các đầu ra … trừ đi tỷ lệ” subtracts a share from outputs rather than subtracting one share from another.  
  Proposed fix: “Tròn theo đô la” luôn là tỷ lệ ròng: tỷ lệ đầu ra có số tiền nằm gần một mức đô la tròn, trừ đi tỷ lệ dự kiến rơi vào vùng đó do ngẫu nhiên.
- **F36** (major, segment 83): “Hai kiểm tra sửa đổi” can mean two checks that were revised rather than two checks specified in the amendment. “Khoảng lấy mẫu … có khoảng” does not distinguish an uncertainty interval from a sampling window.  
  Proposed fix: Use “hai phép kiểm tra theo bản sửa đổi (A1, A2)” and “Các tỷ lệ theo năm được tính trên tất cả các đầu ra đủ điều kiện nên không kèm khoảng bất định do lấy mẫu; chỉ phép so sánh trên các ngày ít biến động có khoảng ước lượng.”
- **F37** (critical, segment 87): “Không phải spam đã được xác định” can be read as a finding that the excluded records were not identified spam. The exclusion was by date, without identifying and removing spam outputs as such.  
  Proposed fix: Kể cả khi loại trừ giai đoạn từ tháng bảy đến tháng 9 năm 2015 (loại theo lịch, không dựa trên việc nhận diện các đầu ra spam) và khi phép so sánh bắt đầu từ năm 2016.
- **F38** (critical, segment 90): “Với mọi dạng giao dịch trừ giao dịch hợp nhất” can report a separate result for each shape, whereas the second population pools the non-consolidation shapes. “2023–24 là hòa” can assert equal shares rather than an inconclusive comparison.  
  Proposed fix: Cùng một năm đảo vị trí, 2025, được ghi nhận cho nhóm chính (giao dịch đơn giản) và cho nhóm gộp tất cả các dạng giao dịch trừ giao dịch hợp nhất. Khi chỉ xét các ngày ít biến động, tỷ lệ theo đô la cũng cao hơn trong 2020–22 ở nhóm giao dịch đơn giản, còn trong 2023–24 thì không xác định được bên dẫn trước.
- **F39** (critical, segment 95): “Các đầu ra đơn giản nhỏ tròn đến 1.000 sats” can describe an output class and an amount rounded to 1,000 sats. The finding is about small outputs in simple transactions whose amounts are exact multiples of that step.  
  Proposed fix: Trong các đầu ra nhỏ của giao dịch đơn giản, tỷ lệ có số tiền là bội số của 1.000 sats, tính trung bình các tỷ lệ hằng năm, là 21,5% trong 2015–19 và 6,7% trong 2022–26 (năm 2026 chưa đủ năm).
- **F40** (critical, segment 96): “Không phải spam đã được xác định” can describe what the records were, rather than how the exclusion was defined.  
  Proposed fix: Mức giảm vẫn còn khi loại trừ giai đoạn từ tháng bảy đến tháng 9 năm 2015 (loại theo lịch, không dựa trên việc nhận diện các đầu ra spam) và khi phép so sánh bắt đầu từ năm 2016.
- **F41** (critical, segment 98): “Cả vào mọi ngày lẫn vào những ngày ít biến động” can assert that dollars led on each individual day. The finding compares annual results for two sets of days.  
  Proposed fix: Trong các năm quan sát được, năm bắt đầu chuỗi năm mà tỷ lệ theo đô la cao hơn là 2025, dù tính trên tất cả các ngày hay chỉ trên các ngày ít biến động (theo quy tắc xác định thời điểm mà chúng tôi đã triển khai); khi chỉ xét các ngày ít biến động, tỷ lệ theo đô la cũng cao hơn trong 2020–22, còn trong 2023–24 thì hai tỷ lệ quá sát nhau để kết luận.
- **F42** (major, segment 100): “Bước bitcoin mười đô la” and then “các bước một đô la” do not clearly identify the two increments as amounts in bitcoin, making the second comparison easy to mistake for a change to the dollar test.  
  Proposed fix: Năm 2025, khi dùng bước tính bằng bitcoin tương đương khoảng mười đô la, đầu ra nhỏ trên chuỗi có số tiền tròn theo đô la thường xuyên hơn tròn theo bitcoin; khi dùng bước tính bằng bitcoin tương đương khoảng một đô la, tỷ lệ tròn theo bitcoin cao hơn.
- **F43** (major, segment 101): “Kho quỹ doanh nghiệp” adds a corporate restriction to “treasury.” “Nguồn … của mức làm tròn” also suggests a rounding operation rather than a possible source of the observed pattern.  
  Proposed fix: Các giao dịch chuyển tiền liên quan đến hoạt động lưu ký, sàn giao dịch hoặc quản lý ngân quỹ là một số nguồn có thể tạo ra các đầu ra lớn có số tiền tròn theo bitcoin. Nghiên cứu này không xác định được nguồn nào, và đây không phải bằng chứng về việc định giá.
- **F44** (major, segment 103): “Các đồng coin” suggests whole units of currency in a limitation that distinguishes discrete transaction outputs from payments.  
  Proposed fix: Chúng tôi đếm các coin do giao dịch tạo ra, kể cả các đầu ra tiền thừa.
- **F45** (critical, segment 104): “Đếm bằng sats” can mean counting individual sats, and “giảm mức làm tròn bitcoin” suggests less rounding or less precision rather than a lower observed share.  
  Proposed fix: Những người dùng sats làm đơn vị để tính các khoản tiền có thể đã chuyển các khoản thanh toán nhỏ sang đó khi phí tăng. Nếu vậy, tỷ lệ đầu ra trên chuỗi có số tiền tròn theo bitcoin sẽ giảm. Đây là một giả thuyết, không phải một phát hiện.
- **F46** (major, segment 105): “Chọn đồng coin” can be read as selecting a currency. “Coin selection” here means choosing which pieces of bitcoin to use.  
  Proposed fix: Use “khấu trừ phí và lựa chọn các coin sẽ dùng trong giao dịch”.
- **F47** (critical, segment 107): “Vào mọi ngày, đô la dẫn trước trong mọi năm” can claim a lead on each day. The lead is measured by year from the series that includes all days.  
  Proposed fix: Khi tính trên tất cả các ngày, tỷ lệ theo đô la cao hơn trong từng năm kể từ 2025 (năm 2026 chưa đủ năm), và cũng cao hơn trong 2021 và 2022.
- **F48** (critical, segment 108): “Mọi đầu ra vượt mức năm 2022” can suggest an amount threshold for an individual output. The assumption concerns the excess number of small outputs relative to the 2022 count.  
  Proposed fix: Nếu giả định rằng toàn bộ số đầu ra nhỏ tăng thêm so với số lượng của năm 2022 đều có số tiền không tròn theo bitcoin, mức giảm vẫn còn: 21,5% trong 2015–19 so với 8,7% trong 2022–26.
- **F49** (major, segment 129): The added gloss “đầu ra tạo ra phần thưởng khối” says the outputs create the block reward, rather than identifying them as outputs of the transaction that pays the reward.  
  Proposed fix: Các đầu ra coinbase (đầu ra của giao dịch trả thưởng cho thợ đào khối).
- **F50** (critical, segment 134): “Nhiều đầu ra nhỏ hơn rơi xuống dưới lưới đó” can mean that smaller outputs fell below the grid. The point is that the number of small outputs below the fixed step increased.  
  Proposed fix: Các đầu ra dưới 10.000 sats (khoảng 10 đô la khi giá bitcoin là 100.000 đô la) hoàn toàn không thể đạt tiêu chí này. Khi giá tăng, số đầu ra nhỏ có số tiền thấp hơn bước đó cũng tăng.
- **F51** (major, segment 135): “Đối với phía đô la” drops the direction of “Against the dollar side,” obscuring the contrast with the following list of factors that favor the dollar measure.  
  Proposed fix: <b>Các yếu tố bất lợi cho tỷ lệ tròn theo đô la:</b>
- **F52** (major, segment 136): “Các lần rút ‘mua X đô la’” can mean buying dollars. The convention is to enter a dollar-denominated amount when buying bitcoin that is withdrawn.  
  Proposed fix: Các ví cho phép nhập số tiền bằng tiền pháp định và các khoản rút bitcoin theo yêu cầu “mua lượng bitcoin trị giá X đô la” tạo ra các đầu ra tròn theo đô la mà không phản ánh mức giá nào của hàng hóa hay dịch vụ.
- **F53** (critical, segment 137): “Phép điều chỉnh ngẫu nhiên đồng đều” can sound like a randomized operation rather than a correction under a uniform-chance assumption. “Các số tiền 1.000 sats” refers to amounts of exactly 1,000 sats rather than to the share at that step.  
  Proposed fix: Phép hiệu chỉnh của giao thức theo giả định xác suất đồng đều đối với sats (trừ 0,01% ở bước 10.000 sats và 0,1% ở bước 1.000 sats) không đảo ngược kết quả nào, nhưng trong năm 2026, nó thu hẹp chênh lệch giữa tỷ lệ tròn theo bitcoin ở bước 1.000 sats và tỷ lệ tròn theo đô la xuống còn 0,03 điểm phần trăm, mức mà chúng tôi không coi là có ý nghĩa thực tế.
- **F54** (major, segment 174): “Và từ 2016” does not say what begins in 2016, and “không phải spam đã được xác định” can be read as a statement about the excluded records rather than the exclusion rule.  
  Proposed fix: T5 vẫn đứng vững khi loại giai đoạn từ tháng bảy đến tháng 9 năm 2015 (loại theo lịch, không dựa trên việc nhận diện các đầu ra spam) và khi bắt đầu phép so sánh từ năm 2016.
- **F55** (critical, segment 181): “2025 vào mọi ngày” can be read as a result for each day individually, rather than the same crossover year in three analyses.  
  Proposed fix: Loại C1 (theo cách đã triển khai): năm đảo vị trí là 2025 khi tính trên tất cả các ngày, khi chỉ tính các ngày ít biến động và khi chỉ tính các ngày rất ít biến động.
- **F56** (critical, segment 182): “Tính ở 10.000 sats trở lên” can be read as imposing a minimum output amount rather than specifying the rounding step. “Mức thô” also obscures which calculations do not determine the outcome class.  
  Proposed fix: Mức dẫn trước của đô la chỉ đứng vững khi dùng bước tính theo bitcoin từ 10.000 sats trở lên; kết quả ở bước 1.000 sats được nêu cạnh kết quả chính, và mức giảm vẫn còn. … Phép tính theo bước bitcoin lớn hơn và các phép tính bổ sung khác trên trang này mang tính mô tả hoặc thăm dò, không dùng để xác định loại kết quả.
- **F57** (critical, segment 183): “Các ngày trong khoảng 3%” drops the explicit approximation and does not say what quantity the cutoff applies to. That cutoff distinguishes the two reported estimates.  
  Proposed fix: Hai số dùng ngưỡng khác nhau: 5,5% là cho những ngày có biên độ giá dưới 2% (5,470%), còn 4,965% là cho những ngày có biên độ giá không quá khoảng 3%, ngưỡng mà bản sửa đổi đã ấn định.
- **F58** (major, segment 185): “Rà soát các yếu tố kỹ thuật … các đầu ra” can be read as reviewing individual transaction outputs rather than the technical artefacts and results. “Phân tầng theo ngày” can likewise suggest one stratum per day rather than grouping days by volatility.  
  Proposed fix: Use “Một đợt rà soát các sản phẩm kỹ thuật đã kiểm tra từng dòng kết quả. Sau đó, một đội đỏ (red team) AI riêng đối chiếu bản thảo của trang với giao thức, mã và kết quả phân tích.” Later, use “Việc chia các ngày theo mức biến động không xác định được biến động giá giải thích được bao nhiêu phần của tỷ lệ đó.”
- **F59** (major, segment 187): “Các khoản tiền nhỏ” removes “payments,” a different category from amounts or outputs. The English title explicitly uses “payments,” even though the chart text describes coins.  
  Proposed fix: Năm 2025, các khoản thanh toán nhỏ có số tiền tròn theo đô la thường xuyên hơn tròn theo bitcoin
- **F60** (major, segment 188): “So với bước bitcoin thô” compares a count to an increment, rather than comparing two counts per 100 small coins.  
  Proposed fix: Theo từng năm, trong mỗi 100 coin bitcoin nhỏ, số coin có giá trị tròn theo đô la nhiều hơn bao nhiêu so với số coin có số tiền là bội số của bước lớn hơn tính bằng bitcoin?
- **F61** (critical, segment 191): “Bitcoin dẫn trước vào mọi ngày” can claim a lead on every individual day. The 1,000-sat result uses the pooled all-days data. The English-only title also fails to point clearly to the translated chart.  
  Proposed fix: Ở bước 1.000 sats, tỷ lệ tròn theo bitcoin cao hơn trong năm 2025 khi tính trên tất cả các ngày (chưa kiểm tra riêng trên các ngày ít biến động). Trước 2018, mức dẫn trước của bitcoin lớn hơn nhiều: xem biểu đồ “Tỷ lệ số tiền nhỏ tròn khi tính bằng bitcoin giảm từ 21,5% xuống 6,7%” trong bài viết.
- **F62** (critical, segment 243): “Vào mọi ngày” can assert a daily lead; “đến hết năm quan sát cuối cùng” implies that all of 2026 was observed; and “hai năm hòa” can imply equal shares rather than insufficient evidence to distinguish them.  
  Proposed fix: Use “Năm bắt đầu chuỗi năm mà tỷ lệ theo đô la cao hơn là 2025 khi chỉ xét các ngày ít biến động, cũng như khi tính trên tất cả các ngày (loại C1 trong bảng của bản sửa đổi). ‘Kéo dài’ chỉ có nghĩa là mức dẫn trước duy trì đến hết thời gian quan sát, tức ngày 8 tháng 12 năm 2026; kết quả không nói gì về các năm sau.” For the 2020 comparison, use “Khi chỉ xét các ngày ít biến động, tỷ lệ theo đô la cao hơn trong năm 2020; khi tính trên tất cả các ngày, tỷ lệ theo bitcoin cao hơn.” Replace “hai năm hòa” with “hai năm chưa xác định được bên dẫn trước”.
- **F63** (critical, segment 244): “Cả vào mọi ngày lẫn vào những ngày ít biến động” can report day-by-day results instead of pooled annual comparisons. “Trong bảng, ‘hòa’” also points to a label that does not appear in the Vietnamese table.  
  Proposed fix: Use “Trong nhóm gộp mọi dạng giao dịch trừ giao dịch hợp nhất, 2025 là năm bắt đầu chuỗi năm mà tỷ lệ theo đô la cao hơn, cả khi tính trên tất cả các ngày (3,66% so với 2,34%) lẫn khi chỉ tính các ngày ít biến động (4,74% so với 2,30%).” For the rule and label, use “Năm đảo vị trí khi tính trên tất cả các ngày được xác định bằng ước lượng điểm; khi chỉ xét các ngày ít biến động, năm đó được xác định bằng kết quả phân loại theo bootstrap. Trong bảng, ‘không xác định được bên dẫn trước’ nghĩa là chưa kết luận được theo quy tắc bootstrap, không phải hai tỷ lệ bằng nhau.”
- **F64** (major, segment 259): “Phòng trường hợp … đã làm nhóm đơn giản vơi đi” makes the pooling sound like a precaution against a past event and weakens “emptied” to “depleted.” It is a check prompted by a possible explanation.  
  Proposed fix: Gộp mọi dạng giao dịch trừ giao dịch hợp nhất để xét khả năng việc các sàn chuyển sang giao dịch gộp đã làm trống nhóm giao dịch đơn giản.
- **F65** (major, segment 263): “Vị thế đơn vị tính toán” misnames the economic function addressed in the cited conclusion.  
  Proposed fix: Nghiên cứu kết luận rằng việc bitcoin trở thành đơn vị hạch toán “vẫn phần nào chỉ là chuyện viển vông”.
- **F66** (major, segment 265): “Đơn vị tính toán” describes a unit for calculation, rather than a unit of account.  
  Proposed fix: Use “lập luận dựa trên dữ liệu giá rằng bitcoin không đáp ứng được vai trò đơn vị hạch toán”.
- **F67** (critical, segment 266): “Vào mọi ngày” can claim a lead on every individual day. “Các số tiền bitcoin tròn mờ dần” also obscures that the long-run change was chiefly a falling share, not a change in the amounts themselves.  
  Proposed fix: Trong các đầu ra nhỏ của giao dịch đơn giản, tỷ lệ tròn theo đô la sau khi trừ phần dự kiến do ngẫu nhiên cao hơn tỷ lệ ở bước 10.000 sats trong năm 2025 và phần đã quan sát của năm 2026, cả khi tính trên tất cả các ngày lẫn khi chỉ tính các ngày ít biến động (phép kiểm tra ngày ít biến động chỉ dùng bước lớn hơn), nhưng không cao hơn tỷ lệ ở bước 1.000 sats.
- **F68** (major, segment 266): “Các số tiền bitcoin tròn mờ dần” does not communicate that the share of amounts round in bitcoin fell.  
  Proposed fix: Xét về mặt số học, phần lớn thay đổi dài hạn đến từ việc tỷ lệ số tiền tròn theo bitcoin giảm, một xu hướng mà <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX</a> đã ghi nhận từ phía bitcoin.
- **F69** (major, segment 269): “Các số tiền bitcoin tròn đã mờ dần” obscures a decline in frequency, and “giao dịch trả ra” can suggest payments instead of amounts created by transactions.  
  Proposed fix: Use “<b>Số tiền tròn theo bitcoin ít gặp hơn:</b>” and “Ở đây, số tiền nhỏ là số tiền dưới 100 đô la trong giao dịch đơn giản (giao dịch tạo một hoặc hai số tiền).”
- **F70** (major, segment 274): “Khắt khe hơn một cách cơ học” is a literal rendering that obscures the limitation: increasing strictness follows from the fixed-step design.  
  Proposed fix: Vì bước được giữ cố định, phép thử trở nên khắt khe hơn đối với các số tiền nhỏ khi giá bitcoin tăng.
- **F71** (critical, segment 277): “Các số tiền nhỏ tròn theo đô la ở mức 5,5%” can be read as a degree of roundness. The percentages are shares of small amounts on the specified days.  
  Proposed fix: Tỷ lệ số tiền nhỏ tròn theo đô la là 5,5% vào những ngày ít biến động và 1,2% vào những ngày biến động mạnh nhất
- **F72** (major, segment 278): “Mức giá dịch chuyển trong ngày” can be read as the net price change, rather than the range between the intraday high and low used to group the days.  
  Proposed fix: Tỷ lệ số tiền dưới 100 đô la có giá trị tròn trong năm 2025, phân theo biên độ giá bitcoin trong ngày
- **F73** (major, segment 279): “Giá di chuyển dưới 2%” can indicate a net move instead of the intraday price range.  
  Proposed fix: <b>Biên độ giá trong ngày dưới 2% (những ngày ít biến động nhất)</b>
- **F74** (critical, segment 281): “Đến 0,0001 bitcoin” reads as an upper bound, not as the increment whose exact multiples are counted.  
  Proposed fix: <i style="width:19.2%;background:var(--btc)"></i><span>Bội số của 0,0001 bitcoin: 1,9%</span>
- **F75** (major, segment 282): “Giá di chuyển từ 2% đến 4%” can indicate a net move instead of the intraday price range.  
  Proposed fix: <b>Biên độ giá trong ngày từ 2% đến 4%</b>
- **F76** (critical, segment 284): “Đến 0,0001 bitcoin” reads as an upper bound, not as the increment whose exact multiples are counted.  
  Proposed fix: <i style="width:21.5%;background:var(--btc)"></i><span>Bội số của 0,0001 bitcoin: 2,1%</span>
- **F77** (major, segment 285): “Giá di chuyển từ 4% đến 8%” can indicate a net move instead of the intraday price range.  
  Proposed fix: <b>Biên độ giá trong ngày từ 4% đến 8%</b>
- **F78** (critical, segment 287): “Đến 0,0001 bitcoin” reads as an upper bound, not as the increment whose exact multiples are counted.  
  Proposed fix: <i style="width:21.8%;background:var(--btc)"></i><span>Bội số của 0,0001 bitcoin: 2,1%</span>
- **F79** (major, segment 288): “Giá di chuyển trên 8%” can indicate a net move instead of the intraday price range.  
  Proposed fix: <b>Biên độ giá trong ngày trên 8% (những ngày biến động mạnh nhất)</b>
- **F80** (critical, segment 290): “Đến 0,0001 bitcoin” reads as an upper bound, not as the increment whose exact multiples are counted.  
  Proposed fix: <i style="width:28.6%;background:var(--btc)"></i><span>Bội số của 0,0001 bitcoin: 2,8%</span>
- **F81** (major, segment 291): “Các số tiền đô la bị bỏ sót” can suggest known dollar-denominated amounts. The check concerns whether price swings make the method miss amounts with round dollar values.  
  Proposed fix: Điều đó phù hợp với khả năng phép đo bỏ sót các số tiền tròn theo đô la khi giá dao động, nhưng phép kiểm tra này không thể tách tác động đó khỏi sự khác biệt về cơ cấu hoạt động: các cột cam cũng cao hơn đôi chút.
- **F82** (critical, segment 296): “Các số tiền bitcoin tròn đã giảm … trong các số tiền nhỏ” can say the amounts fell rather than their share.  
  Proposed fix: <b>Tỷ lệ số tiền nhỏ tròn khi tính bằng bitcoin giảm từ 21,5% xuống 6,7%</b>
- **F83** (major, segment 298): “Bước bitcoin mười đô la” can be mistaken for the value of the amounts rather than that of the bitcoin increment.  
  Proposed fix: <b>Trong các số tiền lớn, 10,9% là bội số của bước tính bằng bitcoin tương đương khoảng mười đô la, còn 0,4% tròn theo đô la</b>
- **F84** (critical, segment 299): “Màu cam nét liền là tròn đến 10.000 sats” describes a line rather than a bar and can mean rounded to exactly 10,000 sats rather than testing for multiples of that step.  
  Proposed fix: Cột xanh dương biểu thị tỷ lệ tròn theo đô la. Cột cam đậm biểu thị tỷ lệ có số tiền là bội số của 10.000 sats, còn cột cam nhạt tính cả các bội số của 1.000 sats.
- **F85** (critical, segment 302): “Để chứng minh điều đó” adds a proof standard where the English says “Showing that.”  
  Proposed fix: Để cho thấy điều đó, cần có bằng chứng ngoài chuỗi, chẳng hạn bảng giá của người bán và cài đặt mặc định của ví.
- **F86** (critical, segment 303): “Các số tiền bitcoin tròn mờ dần” obscures the falling share. “Đô la tăng 2,3 điểm, bitcoin giảm 0,7” can refer to currencies moving, rather than to their measured shares moving in percentage points.  
  Proposed fix: Điều bất ngờ thứ hai: về dài hạn, xét về mặt số học, phần lớn thay đổi trong chênh lệch giữa hai tỷ lệ đến từ việc tỷ lệ tròn theo bitcoin giảm. Khi so sánh 2015–19 với 2022–26 (lấy trung bình các tỷ lệ hằng năm), tỷ lệ ở bước 10.000 sats giảm khoảng 13 điểm phần trăm, còn tỷ lệ theo đô la tăng chưa đến 1 điểm phần trăm. Từ 2024 sang 2025, cả hai tỷ lệ đều thay đổi: tỷ lệ theo đô la tăng 2,3 điểm phần trăm, còn tỷ lệ theo bitcoin giảm 0,7 điểm phần trăm.
- **F87** (critical, segment 304): “Ít hơn” can refer to fewer outputs rather than a lower frequency, “mọi người đếm bằng bitcoin” implies literal counting, and “Đó không phải mức giá mà bất kỳ cửa hàng nào tính” can rule out a shop price rather than state that the study cannot observe prices.  
  Proposed fix: Use “Ở bước 10.000 sats, các số tiền nhỏ trên chuỗi hiếm khi tròn theo bitcoin, và tỷ lệ này thấp hơn so với mười năm trước. Tuy vậy, việc các số tiền có giá trị tròn không thể xác nhận rằng giá cả được ấn định bằng bitcoin. Dấu hiệu này cũng không loại trừ khả năng có người dùng bitcoin làm đơn vị để tính các khoản tiền: theo thước đo dùng bước nhỏ hơn là 1.000 sats, số tiền tròn theo bitcoin vẫn nhiều hơn số tiền tròn theo đô la.” End with “Kết quả này không cho biết cửa hàng nào tính giá bao nhiêu.”
- **F88** (major, segment 305): “Đơn vị mà mọi người dùng để đếm” obscures the monetary question, and “sổ ghi” drops the fixed term for “ledger.”  
  Proposed fix: Use “Nhìn từ bên ngoài Bitcoin, câu hỏi là làm thế nào một loại tiền mới trở thành đơn vị mà người ta dùng để tính các khoản tiền.” Later, use “Nghiên cứu này lần theo một dấu vết của quá trình đó trên chính sổ cái của Bitcoin.”
- **F89** (major, segment 307): “Đơn vị tính toán” again misnames the economic function at issue and breaks consistency with the FAQ and prior-work discussion.  
  Proposed fix: Use “một xu hướng không ủng hộ nhận định rằng bitcoin đang trở thành đơn vị hạch toán”.
- **F90** (critical, segment 308): “Không bên nào xác định” suggests that neither currency or party identified the cause. The limitation applies to neither of the two comparisons. “Mức làm tròn bitcoin mờ dần” also obscures the decline in the measured share.  
  Proposed fix: Trong mười năm, xét về mặt số học, phần lớn thay đổi trong chênh lệch đến từ việc tỷ lệ số tiền tròn theo bitcoin giảm; từ 2024 sang 2025, cả hai tỷ lệ đều thay đổi. Không phép so sánh nào trong hai phép này cho biết vì sao các tỷ lệ thay đổi.
- **F91** (major, segment 338): “Một đội đỏ AI và hai vòng rà soát … đã được trả lời” makes the team and the review rounds themselves the objects of an answer, obscuring the disclosure that the authors responded to the findings.  
  Proposed fix: Chúng tôi đã phản hồi các phát hiện của một đội đỏ (red team) AI và hai vòng rà soát AI bên ngoài (rà soát AI, không phải bình duyệt). Mọi phát hiện và phản hồi của chúng tôi đều có trong thư mục reviews.

## Could not verify

- The rendered charts, embeds and linked pages were not supplied, so chart layout and the official Vietnamese title of the related study in segment 66 could not be checked.
- Segment 187 explicitly says “payments,” while the adjacent chart text describes coins or outputs. The supplied material does not establish whether that change in population label is intentional; the proposed fix preserves the English label.
- In segment 260, “all shapes” could be read literally or as shorthand for the pooled group excluding consolidations described in segment 259. The supplied wording does not independently resolve the label.
