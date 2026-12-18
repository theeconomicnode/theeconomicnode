# Translation review: /vi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9672ec87ddc4e5547b8de17705574fd69d3db9f8561e61312b94906b9c670984`; 41154 tokens in, 11648 out; about $0.10.

## Verdict

Only after the fixes below. The translation changes some limits on what the study can establish, turns a statistically unresolved comparison into an assertion of equality, and blurs the distinction between observing round amounts and observing people round them.

## Findings

- **F1** (major, segment 12): “Các số tiền nhỏ hiện ở đâu” asks where the amounts are located. The heading introduces the 2025 comparison between rounding measures.  
  Proposed fix: <b>Tình hình ở nhóm số tiền nhỏ năm 2025:</b>
- **F2** (major, segment 35): “Phát hiện số tiền theo đô la” suggests detecting dollar-denominated amounts generally. This mechanism concerns detecting amounts that are round in dollars.  
  Proposed fix: <b>Nhận diện số tiền tròn theo đô la.</b>
- **F3** (critical, segment 37): “Sẽ giúp phân biệt” says the checks would help distinguish the mechanisms. The English says the two checks would distinguish them.  
  Proposed fix: Hai phép kiểm tra sau đây sẽ phân biệt được hai cơ chế này.
- **F4** (major, segment 58): “Thứ con người tiết kiệm” describes something people save, rather than something they save in. “Định giá hàng hóa” also narrows the final stage to goods.  
  Proposed fix: lập luận rằng tiền phát triển qua từng giai đoạn: trước hết người ta dùng nó để tích lũy, sau đó để chi tiêu, và chỉ sau đó mới dùng nó làm đơn vị định giá.
- **F5** (critical, segment 58): “Thước đo duy nhất này” presents the measure as the only one. “This one measure” instead limits the statement to what this particular measure shows.  
  Proposed fix: Điều chúng tôi có thể nói chỉ là thước đo này không cho thấy dấu hiệu nào cho thấy số tiền tròn theo bitcoin đang trở nên phổ biến hơn trong các đầu ra nhỏ trên chuỗi.
- **F6** (critical, segment 76): “Độ chính xác cao hơn” can suggest improved accuracy rather than finer decimal precision. “Là bằng chứng chống lại” makes the source’s directional inference (“pointed against”) more categorical.  
  Proposed fix: <b>Trước đây:</b> <a href="https://farside.co.uk/bitcoin-transaction-output-value-precision/">BitMEX Research</a> (2020) cho thấy số tiền bằng bitcoin được ghi với ngày càng nhiều chữ số thập phân, một xu hướng không ủng hộ nhận định rằng bitcoin đang trở thành đơn vị tính toán; còn một nghiên cứu năm 2024 về phân cụm địa chỉ giả định rằng người ta chọn số tiền bằng đô la.
- **F7** (major, segment 76): “Đo việc làm tròn” and “so sánh việc làm tròn” suggest observing a rounding operation. The comparison concerns how often the recorded amounts are round in each currency.  
  Proposed fix: Cả hai đều không đo tỷ lệ số tiền tròn theo đô la. Trong số các nghiên cứu chúng tôi đã đọc, không có nghiên cứu nào so sánh tỷ lệ tròn theo đô la với tỷ lệ tròn theo bitcoin trên cùng các đầu ra, theo nhóm quy mô và xuyên suốt toàn bộ lịch sử.
- **F8** (critical, segment 83): “Đó không phải là mức mà bất kỳ cửa hàng nào tính giá” can read as a claim that no shop charges those amounts. The English limits what the study observes; it makes no claim about what any shop charges.  
  Proposed fix: Nghiên cứu không cho biết các cửa hàng tính giá bao nhiêu, và cũng không nói gì về bitcoin với tư cách là một khoản đầu tư.
- **F9** (critical, segment 86): “Theo thước đo duy nhất này” implies there is only one measure. “Việc làm tròn” then presents an operation rather than the observed property of the amounts.  
  Proposed fix: Xét riêng theo thước đo này, sổ cái cho thấy ít dấu hiệu về điều đó trong các đầu ra nhỏ trên chuỗi. […] Việc các số tiền có tròn hay không cho thấy chúng được ghi như thế nào, chứ không cho biết ý định của người dùng.
- **F10** (major, segment 90): “Việc làm tròn bitcoin vẫn dẫn trước” makes a rounding operation the comparison winner. The result is that the share of amounts already round in bitcoin is higher at this step.  
  Proposed fix: Ở mức 1.000 sats, tỷ lệ số tiền tròn theo bitcoin vẫn cao hơn tỷ lệ số tiền tròn theo đô la.
- **F11** (critical, segment 106): “Kèm thông báo” can make a correction notice sound like an attachment to the weekly email sent only in weeks with new publications. The English promises a notice of any correction in addition to that schedule. “Nhân danh” also suggests acting in the project’s name rather than processing addresses solely on its behalf.  
  Proposed fix: Chúng tôi gửi một email mỗi tuần, nhưng chỉ trong những tuần có ấn phẩm mới. Ngoài ra, chúng tôi gửi thông báo về mỗi đính chính. Không có quảng cáo; bạn có thể hủy đăng ký bằng một cú nhấp. Chúng tôi không bao giờ bán địa chỉ email. Buttondown chỉ xử lý các địa chỉ này thay mặt chúng tôi để gửi thông tin cập nhật.
- **F12** (critical, segment 111): “(Loại trừ các đầu ra OP_RETURN và coinbase, vào những ngày có giá)” makes “on days with a price” appear to qualify the exclusions. It is an eligibility condition for every output counted.  
  Proposed fix: Dùng mọi khối từ 0 đến 979.414, chúng tôi xét các đầu ra từ 1.000 sats trở lên vào những ngày có giá, không tính các đầu ra OP_RETURN và coinbase, rồi phân loại chúng theo các tiêu chí tròn theo đô la hoặc tròn theo bitcoin.
- **F13** (major, segment 118): “Việc làm tròn bitcoin vẫn dẫn trước” describes an operation instead of the observed share that exceeds the dollar share.  
  Proposed fix: <b>Không đứng vững:</b> lợi thế của đô la ở mức 1.000 sats. Ở mức này, tỷ lệ tròn theo bitcoin vẫn cao hơn tỷ lệ tròn theo đô la.
- **F14** (critical, segment 120): “2023–24 ngang nhau” implies the shares were equal. Here “tied” is a statistical classification: the interval includes zero, so the study does not identify a leader.  
  Proposed fix: Khi chỉ tính các ngày ít biến động, đô la cũng dẫn trước trong giai đoạn 2020–22 ở nhóm giao dịch đơn giản, còn trong giai đoạn 2023–24 thì không xác định được bên nào dẫn trước.
- **F15** (major, segment 149): “Phía trên lưới” does not clearly distinguish amounts above the minimum 10,000-sat step from amounts that are on the grid and already meet the test.  
  Proposed fix: Với các đầu ra có số tiền trên ngưỡng 10.000 sats, việc số tiền đó có phải là bội số chính xác hay không phụ thuộc vào cách các số tiền phân bố, chứ không chỉ vào quy mô.
- **F16** (critical, segment 153): “Cách con người tính tiền” can mean how people calculate charges. The qualification is about the currency people use to reckon amounts, not how they bill others.  
  Proposed fix: Đó là lý do kết quả ở mức 1.000 sats được nêu bên cạnh con số chính, và cũng là lý do chúng tôi mô tả việc đô la dẫn trước là một xu hướng quan sát được, chứ không phải một kết luận chắc chắn về đơn vị tiền tệ mà người ta dùng để tính các khoản tiền.
- **F17** (critical, segment 155): “Không làm thay đổi phép thử” says the adjustment does not change the tests themselves. The sensitivity result is that it changes neither the test outcomes nor the ordering.  
  Proposed fix: Dùng tỷ lệ chính xác làm giảm tỷ lệ tròn theo đô la của mỗi năm khoảng 0,1 điểm phần trăm (2025: từ 3,94% xuống 3,82%), nhưng không làm thay đổi kết quả của bất kỳ phép thử nào hay thay đổi thứ tự.
- **F18** (major, segment 160): “Dải ngẫu nhiên” can mean randomly selected bands. These are fixed bands used to estimate the share expected by chance.  
  Proposed fix: Các dải dùng để ước tính phần ngẫu nhiên
- **F19** (critical, segment 194): “Dù vẫn còn một số” states that some amounts still fall outside the band; the English says some still can. The final rule also leaves the range’s referent unclear: “số năm nằm ngoài khoảng 0,8–1,25” is about the calm-day to all-days ratio for each year, not the years themselves.  
  Proposed fix: Vào những ngày như vậy, ít số tiền tròn theo đô la rơi ra ngoài dải ±1% của chúng tôi hơn, dù một số vẫn có thể rơi ra ngoài. […] Cột cuối cho biết tỷ số giữa tỷ lệ tròn theo bitcoin khi chỉ tính các ngày ít biến động và tỷ lệ tương ứng khi tính gộp mọi ngày. Cảnh báo về thành phần dữ liệu theo bản sửa đổi sẽ được kích hoạt nếu tỷ số này nằm ngoài khoảng 0,8–1,25 ở hơn một phần ba số năm. Không năm nào có tỷ số nằm ngoài khoảng đó.
- **F20** (major, segment 243): “Đô la dẫn trước ở mọi năm kể từ 2025” does not explicitly identify 2025 as the first year that satisfies the lasting-lead rule. “Những ngày đầu tiên … còn thưa” also makes the dates sound sparse rather than saying there were few trades on those days.  
  Proposed fix: Khi gộp mọi dạng giao dịch trừ giao dịch hợp nhất, 2025 là năm đầu tiên mà kể từ đó đô la dẫn trước ở mọi năm, cả khi tính gộp mọi ngày (3,66% so với 2,34%) lẫn khi chỉ tính các ngày ít biến động (4,74% so với 2,30%); cảnh báo về thành phần dữ liệu không được kích hoạt. […] Trong những ngày đầu tiên của chuỗi dữ liệu <a href="https://support.kraken.com/gb/articles/360047543791-downloadable-historical-market-data-time-and-sales-">Kraken</a> (tháng 10 năm 2013), số giao dịch còn ít; những ngày chỉ có một giao dịch được tính là ít biến động.
- **F21** (critical, segment 256): “Tính theo tỷ lệ trên 343 ngày” does not clearly say that the annual cap is prorated to the 343 days covered in 2026; it can read as a rate calculated over, or for more than, 343 days.  
  Proposed fix: Số lượng đầu ra nhỏ trong các giao dịch đơn giản trong giai đoạn 2022–26 bị giới hạn ở mức của năm 2022 (60,0 triệu mỗi năm; riêng năm 2026, mức trần được tính theo phần năm tương ứng với 343 ngày).
- **F22** (major, segment 261): “Rà soát các yếu tố nhiễu kỹ thuật” labels the review as an investigation of confounding factors. The English identifies a technical review of the analysis outputs, distinct from the subsequent AI red-team review.  
  Proposed fix: Một đợt rà soát kỹ thuật đã kiểm tra từng dòng kết quả phân tích. Sau đó, một đội đỏ AI (red team) riêng đã đối chiếu bản nháp của trang với giao thức, mã và kết quả phân tích.
- **F23** (critical, segment 264): “Nó cho rằng … đã làm tăng” presents the proposed cause more firmly than “it suggested.” “Việc làm tròn” also makes the unmeasured quantity sound like a rounding operation.  
  Proposed fix: Nghiên cứu gợi ý rằng việc ấn định các khoản thanh toán bằng tiền pháp định là nguyên nhân khiến số tiền được ghi với nhiều chữ số thập phân hơn, nhưng không đo tỷ lệ số tiền tròn theo tiền pháp định.
- **F24** (major, segment 267): “Đo việc làm tròn” misstates the methodological contribution as measuring the act of rounding. The study measures how often observed amounts are round.  
  Proposed fix: <b>Nghiên cứu này bổ sung gì.</b> Trong số các công trình chúng tôi đã đọc, không có công trình nào đo tỷ lệ số tiền tròn theo đô la và tỷ lệ số tiền tròn theo bitcoin trên cùng các đầu ra Bitcoin.
- **F25** (major, segment 273): “Thư mục các đợt rà soát” translates the name of the folder that readers are supposed to look for in the audit trail.  
  Proposed fix: Chúng tôi đã phản hồi các phát hiện của một đội đỏ AI (red team) và hai vòng rà soát AI bên ngoài (rà soát AI, không phải bình duyệt). Mọi phát hiện và phản hồi của chúng tôi đều nằm trong thư mục reviews.
- **F26** (major, segment 284): “Rà soát các yếu tố nhiễu kỹ thuật” mislabels the technical review of the analysis outputs as a review of confounding factors.  
  Proposed fix: Rà soát kỹ thuật các kết quả phân tích
- **F27** (major, segment 296): “Được lưu trữ trên trang này” says the materials are hosted on this page, even though the link points to a separate page on the same site.  
  Proposed fix: Mọi mục dưới đây đều có trong <a href="/research/does-anyone-price-in-bitcoin/materials/">bộ tài liệu của nghiên cứu</a>, được lưu trữ trên website này.
- **F28** (major, segment 300): “Đợt rà soát yếu tố nhiễu” gives the linked audit a different scope: it was a technical review of the analysis outputs, not a review limited to confounding factors.  
  Proposed fix: <b>Các đợt rà soát:</b> <a href="/research/does-anyone-price-in-bitcoin/materials/#reviews">đợt rà soát kỹ thuật các kết quả phân tích, đợt rà soát của đội đỏ AI (25 phát hiện) và cả hai đợt rà soát AI bên ngoài</a>, được giữ nguyên, kèm phản hồi của chúng tôi cho từng phát hiện.
- **F29** (major, segment 322): “Tài liệu nghiên cứu được lưu trữ trên trang này” changes site-level hosting to storage on the article page.  
  Proposed fix: tài liệu nghiên cứu được lưu trữ trên website này
- **F30** (major, segment 330): “Số tiền gửi nhỏ” and “số tiền gửi lớn” can mean small and large deposits. The quoted historical labels refer to amounts sent, not deposits.  
  Proposed fix: "đầu ra nhỏ" và "đầu ra lớn" nay ghi là "số tiền nhỏ được chuyển" và "số tiền lớn được chuyển"
- **F31** (major, segment 354): “Đặt mọi phát hiện cạnh” says the table places findings next to the alternatives, not that it evaluates the findings against them. “Mỗi nguồn đã đọc nay cũng nêu” can make it sound as though the cited sources themselves now comment on this study.  
  Proposed fix: Bảng "Điều gì đứng vững trước các phương án thay thế" trong "Phương pháp và kết quả đầy đủ" đối chiếu từng phát hiện với các phương án thay thế hợp lý. […] Phần trình bày về mỗi nguồn đã đọc nay cũng nêu kết quả của nghiên cứu này liên hệ thế nào với nguồn đó (kiểm tra phát hành 29, hiển thị trên chỉ mục nghiên cứu).
- **F32** (major, segment 365): “Ngay cả khi trang này không còn” refers only to the loss of this page. The archive disclosure covers the loss or unavailability of the entire site.  
  Proposed fix: Khi xuất bản, trang này cùng dữ liệu và mã nguồn của nó được lưu vào các kho lưu trữ công khai độc lập, để chúng vẫn có thể truy cập được ngay cả khi website này không còn hoạt động.

## Could not verify

- In segment 128, “first lead in 2025” could mean the first year of the lasting lead, as defined in segments 65 and 242, or the first lead of any kind. The latter reading conflicts with the earlier leads stated in segment 128 itself. The Vietnamese follows the literal wording; the intended scope of “first” needs source clarification.
