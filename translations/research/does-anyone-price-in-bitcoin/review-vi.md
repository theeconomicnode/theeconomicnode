# Translation review: /vi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `619806b0187a237ceb6193d92253ec5f4a618b803f933393f840937c15564b81`; 40705 tokens in, 10053 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs corrections to the standalone summary and chart text, the description of the pre-run code record, and several passages where the Vietnamese obscures what was measured or reviewed.

## Findings

- **F1** (major, segment 2): “Dữ liệu từ mọi khối kể từ 2010 kiểm định” makes the data the agent of the test. The standalone description should say that the predictions were tested using data from every block.  
  Proposed fix: Các số tiền bitcoin nhỏ hiện tròn khi tính bằng đô la hay khi tính bằng bitcoin? Các dự đoán được đóng băng trước khi mở dữ liệu và được kiểm định bằng dữ liệu từ mọi khối kể từ năm 2010.
- **F2** (major, segment 8): “thường xuyên hơn so với khi xét theo các đơn vị chính dùng để nhận diện” obscures the comparison in the standalone finding: it is between two rates of round amounts, not between two ways of examining the data.  
  Proposed fix: <b>Trong các số tiền nhỏ được ghi trên mạng Bitcoin, tỷ lệ tròn theo đô la hiện cao hơn tỷ lệ tròn theo các đơn vị tròn chính của bitcoin, chủ yếu vì số tiền tròn theo bitcoin đã trở nên hiếm hơn nhiều.</b>
- **F3** (major, segment 11): “Số tiền bitcoin tròn đã mờ dần” can suggest that the amounts became less distinctly round. The result is that round amounts occurred less often.  
  Proposed fix: <b>Số tiền tròn theo bitcoin đã trở nên ít gặp hơn:</b>
- **F4** (major, segment 13): “sự khác biệt về mức độ tròn của số tiền” describes a difference in how round individual amounts are. The percentages compare how often amounts qualify as round.  
  Proposed fix: Dữ liệu cho thấy sự khác biệt về tần suất xuất hiện của số tiền tròn, chứ không cho biết nguyên nhân: dữ liệu không phân biệt được các khoản tiết kiệm, thanh toán hay chuyển giữa các tài khoản.
- **F5** (major, segment 31): “các số tiền bitcoin tròn mờ dần” obscures the explanation for the crossover: the share of round-bitcoin amounts declined.  
  Proposed fix: Điều bất ngờ thứ hai: về dài hạn, đô la vươn lên dẫn đầu chủ yếu vì số tiền tròn theo bitcoin trở nên ít gặp hơn.
- **F6** (major, segment 39): “Tỷ lệ tròn theo đô la cao nhất” drops the distinction in “shows most”: the chart compares the rate at which dollar rounding was detected, not the underlying rate independently of detection.  
  Proposed fix: Tỷ lệ ghi nhận số tiền tròn theo đô la cao nhất vào những ngày ít biến động
- **F7** (major, segment 56): “kiểu hình theo quy mô số tiền” uses a term normally meaning “phenotype” and obscures the observed differences by amount size.  
  Proposed fix: Điều còn bỏ ngỏ là bước cố định giải thích được bao nhiêu trong mức giảm và trong sự khác biệt theo nhóm giá trị đầu ra, và liệu số tiền tròn 50 đô la là một mức giá hay là khoản tiền dùng để mua lượng bitcoin trị giá 50 đô la.
- **F8** (major, segment 67): “trừ đi tỷ lệ là bội số chính xác” can be read as saying the percentage itself is a multiple of 10,000 sats. It is the output amount that must be a multiple.  
  Proposed fix: Tỷ lệ đầu ra nhỏ (dưới 100 đô la) trong các giao dịch đơn giản có số tiền tròn theo đô la (đã trừ phần ngẫu nhiên), trừ đi tỷ lệ đầu ra trong cùng nhóm có số tiền là bội số chính xác của 10.000 sats; chênh lệch tính bằng điểm phần trăm, 2018–2026.
- **F9** (major, segment 93): “đếm số tiền và ngày tháng trên các đầu ra” reads as counting money and dates themselves. The disclosure is about tallying eligible outputs by amount and date and publishing only aggregates.  
  Proposed fix: Không. Chúng tôi thống kê các đầu ra đủ điều kiện theo số tiền và ngày, và chỉ công bố số liệu tổng hợp. Chúng tôi không xác định địa chỉ, cá nhân hay công ty nào.
- **F10** (major, segment 95): “định giá theo bên nào” can refer to the parties to a transaction. “Either way” refers to pricing in dollars or in bitcoin.  
  Proposed fix: Vì vậy, chúng tôi không xem đây là bằng chứng cho việc định giá bằng đô la hay bằng bitcoin.
- **F11** (major, segment 124): “lặp lại một phát hiện” can mean restating the finding. The condition for changing its status is that later evidence reproduces it, qualifies it, or contradicts it.  
  Proposed fix: Trạng thái chỉ thay đổi khi bằng chứng sau này tái lập được phát hiện, làm rõ điều kiện hoặc phạm vi áp dụng của phát hiện, hoặc mâu thuẫn với phát hiện đó; báo cáo này không bao giờ bị viết lại.
- **F12** (major, segment 153): “các lần rút ‘mua X đô la’” reads as buying US dollars. The example is a withdrawal associated with buying a specified dollar value of bitcoin.  
  Proposed fix: Các ví cho phép nhập số tiền bằng tiền pháp định và các lần rút theo lệnh “mua lượng bitcoin trị giá X đô la” tạo ra các đầu ra tròn theo đô la mà không phản ánh mức giá nào của hàng hóa hay dịch vụ.
- **F13** (major, segment 157): “các dải ngẫu nhiên” suggests the bands themselves are random. They are bands used to estimate the share expected by chance, as the translation correctly says in segment 162.  
  Proposed fix: theo thang logarit, các dải dùng để ước tính phần ngẫu nhiên rộng gấp 1,933 lần dải gần, không phải đúng 2 lần.
- **F14** (major, segment 159): “các dải ngẫu nhiên 3–5%” suggests randomly selected bands and does not say what the 3–5% distance is measured from.  
  Proposed fix: tỷ lệ ở các dải cách mốc đô la tròn 3–5%, dùng để ước tính phần ngẫu nhiên
- **F15** (critical, segment 245): “đã được chốt trong mã” says the choice was finalized in the code, but drops that it was committed before the run. The commit and log are the pre-run record for a choice not stated in the frozen text.  
  Proposed fix: Lựa chọn đó đã được ghi vào lịch sử phiên bản của mã và vào nhật ký trước lượt chạy, nhưng không có trong văn bản đã đóng băng.
- **F16** (major, segment 266): “Nghiên cứu trước gần nhất” can mean the most recent prior study. “Closest” here means most closely related.  
  Proposed fix: <b>Nghiên cứu trước đây có nội dung tương đồng nhất.</b>
- **F17** (major, segment 269): “kiểm tra ngày ít biến động đối với các dao động giá” can read as a check of price swings on calm days. The study repeats the comparison on calm days to check whether price swings account for the finding.  
  Proposed fix: và lặp lại phép so sánh vào những ngày ít biến động để kiểm tra ảnh hưởng của dao động giá.
- **F18** (major, segment 286): “Rà soát kỹ thuật các kết quả phân tích” narrows the audit label from a review of technical artefacts to a review of analysis results only.  
  Proposed fix: Rà soát các sản phẩm kỹ thuật
- **F19** (major, segment 302): “đợt rà soát kỹ thuật các kết quả phân tích” repeats the narrower label for the artefact review in the materials link.  
  Proposed fix: <b>Các đợt rà soát:</b> <a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">đợt rà soát các sản phẩm kỹ thuật, đội đỏ AI (25 phát hiện) và cả hai đợt rà soát AI bên ngoài</a>, không chỉnh sửa, kèm phản hồi của chúng tôi cho mọi phát hiện.

## Could not verify

- The supplied segments do not identify which charts are page-only and which are reused independently.
