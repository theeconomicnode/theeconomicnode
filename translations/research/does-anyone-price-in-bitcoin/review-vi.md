# Translation review: /vi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `aff2b28f89e12777fb0981c19a664a2468ebe391b0d355646ad61c089eb5fa44`; 41265 tokens in, 11345 out; about $0.10.

## Verdict

Only after the fixes below. The most consequential issues concern what the reported proportions measure, when the second scan’s data were opened, and how the study describes its statistical limits and review process.

## Findings

- **F1** (major, segment 13): “Sự khác biệt về mức độ tròn của số tiền” suggests that the study measures how round individual amounts are. The comparison is between the shares that meet the rounding criteria.  
  Proposed fix: Dữ liệu cho thấy chênh lệch giữa hai tỷ lệ số tiền tròn, chứ không cho biết nguyên nhân: dữ liệu không phân biệt được tiền tiết kiệm, khoản thanh toán hay khoản chuyển giữa các tài khoản.
- **F2** (major, segment 27): “Một phần của mô hình này” can be read as part of a statistical model. The English refers to the pattern observed across size groups.  
  Proposed fix: Một phần của sự khác biệt quan sát được giữa các nhóm quy mô có thể bắt nguồn từ cách phép thử bitcoin hoạt động:
- **F3** (critical, segment 39): “Tỷ lệ tròn theo đô la cao nhất” drops the distinction in “shows most” between the rounding the test detects and the underlying frequency. That distinction is central to this chart.  
  Proposed fix: Tỷ lệ tròn theo đô la đo được cao nhất vào những ngày ít biến động
- **F4** (major, segment 56): “Kiểu hình theo quy mô số tiền” uses the Vietnamese term for a phenotype rather than describing how the measured rounding varies with amount size.  
  Proposed fix: Điều còn bỏ ngỏ là bước cố định giải thích được đến đâu mức giảm và sự khác biệt về tỷ lệ tròn giữa các nhóm quy mô, và liệu một số tiền tròn 50 đô la là một mức giá hay là khoản mua bitcoin trị giá 50 đô la.
- **F5** (critical, segment 59): “Để chứng minh điều đó” raises “Showing that” to proof. The English says off-chain evidence is needed even to show that goods or services are priced in either currency, not only to prove it.  
  Proposed fix: Để cho thấy điều đó, cần có bằng chứng ngoài chuỗi, chẳng hạn như bảng giá của người bán và các thiết lập mặc định của ví.
- **F6** (major, segment 76): “Được ghi với nhiều chữ số thập phân hơn” can describe adding trailing zeros. The cited result is about finer precision in the amounts themselves, not how many digits are displayed.  
  Proposed fix: cho thấy số tiền bitcoin ngày càng được ghi đến những hàng thập phân nhỏ hơn
- **F7** (critical, segment 83): “Hiếm khi tròn theo bitcoin, và ít hơn so với mười năm trước” leaves “ít hơn” open to an absolute-count reading. The English compares how often small amounts are round, not how many such amounts there are.  
  Proposed fix: Các số tiền nhỏ trên chuỗi hiếm khi tròn theo bitcoin, và tỷ lệ này thấp hơn so với mười năm trước.
- **F8** (major, segment 94): “Định giá theo bên nào” leaves the reader guessing what the two sides are. Here the conclusion is that the comparison provides no evidence of prices set in either currency.  
  Proposed fix: Vì vậy, chúng tôi không xem đây là bằng chứng cho thấy giá được đặt bằng bitcoin hay bằng đô la.
- **F9** (major, segment 111): “Kết quả của lượt quét thứ hai” blurs the distinction between the data produced by the second scan and the test results. What remained unopened at this point was the scan data.  
  Proposed fix: Các dự đoán được đóng băng và đóng dấu thời gian trước khi dữ liệu do lượt quét thứ hai tạo ra được mở, và được kiểm định trong một lượt chạy duy nhất.
- **F10** (major, segment 113): “Trước khi kết quả của lượt quét thứ hai được mở” can be read as referring to the results of the confirmation tests, rather than the data the second scan produced.  
  Proposed fix: trước khi dữ liệu do lượt quét thứ hai tạo ra được mở
- **F11** (major, segment 115): “Kết quả của lượt quét thứ hai” obscures the distinction between the second scan’s unopened data and the first scan’s exploratory results, which were already known.  
  Proposed fix: Chúng tôi đã ghi lại các dự đoán và đóng dấu thời gian cho chúng trên Bitcoin trước khi mở dữ liệu do lượt quét thứ hai tạo ra, rồi chạy các phép thử một lần.
- **F12** (critical, segment 116): “Đủ quan trọng về mặt thực tiễn” restricts “would matter” to practical importance, a qualification not in the English. “Nêu điều này” also makes it unclear that the later statement is to give both thresholds.  
  Proposed fix: nên giao thức không nêu mức hiệu ứng nhỏ nhất được coi là có ý nghĩa hoặc mức hiệu ứng nhỏ nhất mà phép thử có thể phát hiện. Trang phương pháp của chúng tôi nói rằng các nghiên cứu như vậy sẽ nêu hai ngưỡng này sau khi có kết quả;
- **F13** (critical, segment 117): “Tỷ lệ 1.000 sats giảm từ 2015–19 xuống 2022–26” makes the year ranges read like the values of the decline. They are the periods whose shares are compared.  
  Proposed fix: Tỷ lệ tròn theo 1.000 sats giảm khi so sánh giai đoạn 2015–19 với giai đoạn 2022–26. Mức giảm vẫn thấy được cả khi loại các tháng spam năm 2015 lẫn khi bắt đầu phép so sánh từ năm 2016.
- **F14** (major, segment 122): “Diễn giải đọc ra ý nghĩa của mô hình” implies interpretation of a model, not of an observed pattern. “Bằng chứng sau này lặp lại một phát hiện” can also mean merely restating it; a change of status requires replication, qualification or contrary evidence.  
  Proposed fix: và diễn giải giải thích ý nghĩa của kết quả quan sát được. Trạng thái chỉ thay đổi khi bằng chứng sau này tái lập phát hiện, cho thấy phát hiện cần được giới hạn hoặc điều chỉnh, hoặc mâu thuẫn với phát hiện đó; báo cáo này không bao giờ được viết lại.
- **F15** (major, segment 124): “Vẫn cao hơn ở mức mịn hơn này” leaves the comparison unclear: it can be read as saying the 5.6% is higher than the coarser bitcoin share. The finding is that bitcoin still leads dollars.  
  Proposed fix: Nếu tính cả các bội số của 1.000 sats, 5,6% số đầu ra đó tròn theo bitcoin. Ở mức chi tiết hơn này, tỷ lệ tròn theo bitcoin vẫn cao hơn tỷ lệ tròn theo đô la.
- **F16** (critical, segment 140): “Khớp theo thời gian khối” can refer to block duration or the time between blocks. The price series is matched using when each block occurred.  
  Proposed fix: giá được ghép với từng khối theo thời điểm ghi trên khối
- **F17** (major, segment 149): “Mô hình theo quy mô” can be read as a model fitted by size. The limitation concerns the observed differences across size groups.  
  Proposed fix: Bước cố định này, thay vì hành vi, có thể giải thích một phần sự khác biệt giữa các nhóm quy mô và một phần mức giảm.
- **F18** (major, segment 151): “Các lần rút ‘mua X đô la’” reads as withdrawals to buy dollars. The example concerns withdrawing bitcoin bought for a preset dollar amount.  
  Proposed fix: Các ví cho phép nhập số tiền bằng tiền pháp định và các khoản rút theo tùy chọn “mua lượng bitcoin trị giá X đô la”
- **F19** (major, segment 153): “Một mô hình đã đo được” sounds like a statistical model. The English contrasts a pattern seen in the measurements with a conclusion about the unit people use to count.  
  Proposed fix: và là lý do chúng tôi mô tả việc đô la dẫn trước là một kết quả quan sát được qua phép đo, chứ không phải một kết luận đã được xác lập về đơn vị tiền tệ mà người ta dùng để tính các khoản tiền.
- **F20** (major, segment 156): “Một chuỗi tính theo số đầu ra” does not clearly convey the weighting: each output contributes to the series, so repeated activity can dominate without representing more people or payments.  
  Proposed fix: Hoạt động tự động lặp lại có thể chi phối chuỗi số liệu khi mỗi đầu ra được tính với trọng số như nhau, và các ngày liền kề có liên hệ với nhau.
- **F21** (major, segment 164): “Trước khi kết quả của lượt quét thứ hai được mở” blurs the distinction between opening the scan data and first looking at the test results. The disclosure treats these as separate events.  
  Proposed fix: trước khi dữ liệu do lượt quét thứ hai tạo ra được mở
- **F22** (critical, segment 194): “Khoảng tin cậy 95%” gives the interval a more specific statistical label than the English, which calls it a 95% day-bootstrap interval and defines exactly how it is used.  
  Proposed fix: "Không xác định được bên dẫn trước" nghĩa là khoảng 95% của hiệu số, tính bằng bootstrap lấy mẫu lại theo ngày, chứa giá trị 0 (10.000 lượt lấy mẫu, seed cố định); điều đó không có nghĩa là hai tỷ lệ bằng nhau.
- **F23** (critical, segment 199): “Khoảng tin cậy 95%” again labels the reported interval as a confidence interval, whereas the source header says only “95% interval.”  
  Proposed fix: Khoảng 95%, đô la trừ bitcoin (điểm phần trăm)
- **F24** (major, segment 243): “Đã được chốt trong mã và ghi vào nhật ký” says the choice was fixed in the code, but loses the disclosure that it was committed to version control as well as logged before the run.  
  Proposed fix: Lựa chọn đó đã được ghi vào hệ thống quản lý phiên bản và vào nhật ký trước lượt chạy, nhưng không có trong văn bản đã đóng băng.
- **F25** (major, segment 261): “Rà soát các yếu tố nhiễu kỹ thuật” turns the review of technical research outputs into a review specifically of confounding factors. The sentence also omits that the AI red-team review was separate.  
  Proposed fix: Một đợt rà soát kỹ thuật đã kiểm tra từng dòng trong các kết quả phân tích. Sau đó, trong một đợt rà soát riêng, đội đỏ AI (red team) đối chiếu bản nháp của trang với giao thức, mã và các kết quả phân tích.
- **F26** (major, segment 326): “Các số tiền tròn theo biên độ giá” can mean amounts that are round relative to the price range. The chart instead groups observations by the day’s price range.  
  Proposed fix: biểu đồ về số tiền tròn, phân nhóm theo biên độ giá trong ngày của năm 2025, trong "Phản biện mạnh nhất"

## Could not verify

- Segment 128 says dollars “first lead” in 2025 and also says they were ahead on calm days in 2020–22. The translation preserves that tension; surrounding segments suggest that “first” means the start of the lasting lead.
- Segment 354 describes alternatives as both “already run” and “never tested.” Without the referenced table, the scope of “the ones never tested” cannot be resolved from the supplied text.
