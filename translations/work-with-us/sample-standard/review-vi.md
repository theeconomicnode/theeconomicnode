# Translation review: /vi/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `942295ef9cf909703467ee3c3824069ae201ee27bc22d501ab3f0276de378bf5`; 19189 tokens in, 12712 out; about $0.08.

## Verdict

Only after the fixes below. The translation needs to distinguish a locking mechanism from the cryptographic keys it lists, make clear that the main measure counts spends involving just one coin, and correct several statements about what the study and its evidence can establish.

## Findings

- **F1** (major, segment 1): “Điều tra tiêu chuẩn” reads as a standard procedure rather than the named service tier. “Coin bitcoin lớn” drops the comparison, and “khóa nhiều khóa” does not distinguish the locking mechanism from its keys in the standalone title.  
  Proposed fix: Mẫu báo cáo gói điều tra Tiêu chuẩn: coin chứa nhiều bitcoin hơn và cơ chế khóa ghi nhiều khóa mật mã
- **F2** (critical, segment 2): “Về chuỗi khối” omits that the blockchain is public. “Được khóa theo kích cỡ” can imply that size determines the lock rather than that the client wants to compare locks across sizes. “Điều tra tiêu chuẩn” also obscures the service tier.  
  Proposed fix: Báo cáo mẫu của gói điều tra Tiêu chuẩn: khách hàng hỏi các coin Bitcoin có kích cỡ khác nhau được khóa bằng những cơ chế nào. Bằng chứng đến từ nghiên cứu đã công bố của chính chúng tôi về chuỗi khối (blockchain) công khai.
- **F3** (major, segment 4): “Điều tra tiêu chuẩn” sounds like a generic standardized investigation rather than the name of a commissioned service tier.  
  Proposed fix: Gói điều tra Tiêu chuẩn · Báo cáo mẫu
- **F4** (major, segment 5): “Coin … dùng khóa nhiều khóa” makes the coins sound like users of keys and does not distinguish the lock from the keys it lists.  
  Proposed fix: Với các coin Bitcoin (từng phần bitcoin riêng lẻ) có kích cỡ lớn hơn, cơ chế khóa ghi nhiều khóa mật mã có phổ biến hơn không?
- **F5** (major, segment 7): “Hợp đồng” narrows the fictional engagement to a contract. “Con dấu chấp thuận” reads like a literal seal rather than a disclaimer that the research does not endorse anything.  
  Proposed fix: <strong>Bản mẫu này minh họa điều gì.</strong> Khách hàng và công việc được đặt hàng đều là hư cấu. Nghiên cứu và các phát hiện lấy từ nghiên cứu đã công bố của chúng tôi. Không có phân tích mới nào được thực hiện cho ví dụ này. Đây là nghiên cứu, không phải sự bảo chứng. Đây không phải là kiểm toán, chứng nhận hay xếp hạng, và không bảo đảm rằng bất cứ điều gì là an toàn hay đúng.
- **F6** (critical, segment 8): “Tổng tài sản” means total assets or wealth. The limitation concerns the total bitcoin held by an owner, not all of that owner's assets.  
  Proposed fix: Chuỗi khối (blockchain) ghi lại từng coin, nhưng không ghi ai sở hữu chúng hay tổng lượng bitcoin mỗi chủ sở hữu nắm giữ.
- **F7** (major, segment 10): “Khách hàng minh họa” does not clearly identify the client as hypothetical and can read as a customer who illustrates something.  
  Proposed fix: The Economic Node soạn cho một khách hàng giả định · Ngày báo cáo: ngày 24 tháng 12 năm 2026
- **F8** (major, segment 12): “Khóa nhiều khóa” obscures what was observed in both the headline finding and the size comparison.  
  Proposed fix: <strong>1. Cơ chế khóa ghi nhiều khóa mật mã được quan sát thấy thường xuyên hơn ở các coin cỡ trung bình.</strong> Trong cả ba giai đoạn được kiểm tra, cơ chế khóa như vậy được quan sát thấy thường xuyên hơn ở các coin từ 0,1 đến 1 bitcoin so với các coin dưới 0,01 bitcoin.
- **F9** (major, segment 13): “Che một số khóa nhiều khóa” does not make clear that a format can hide the presence of a multi-key locking mechanism, which is why the observed gap is not a measure of declining use.  
  Proposed fix: Các định dạng coin mới hơn có thể che khuất một số cơ chế khóa ghi nhiều khóa mật mã, nên không thể xem mức chênh lệch thu hẹp là kết quả đo được cho thấy các cơ chế khóa đó ít được sử dụng hơn.
- **F10** (major, segment 14): “Mô hình” suggests an analytical model rather than the observed pattern in the shares by coin size.  
  Proposed fix: <strong>3. Xu hướng quan sát được phụ thuộc vào cách đo kích cỡ coin.</strong>
- **F11** (major, segment 15): “Các lần chi tiêu một coin” can be read as spending a quantity of one coin rather than selecting spends in which just one coin was moved. “Khóa nhiều khóa” also obscures what the numerator counts.  
  Proposed fix: So sánh chính: tỷ lệ lượt chi tiêu có cơ chế khóa ghi nhiều khóa mật mã quan sát được, chỉ tính các lượt di chuyển đúng một coin. Coin nhỏ là dưới 0,01 bitcoin; coin cỡ trung bình là từ 0,1 đến 1 bitcoin.
- **F12** (critical, segment 19): “Điểm” on its own does not tell the reader that the gap between the two shares is in percentage points.  
  Proposed fix: Chênh lệch (điểm phần trăm)
- **F13** (major, segment 20): “Khóa nêu nhiều khóa” does not let a reader encountering the chart title on its own distinguish the mechanism from the keys it lists.  
  Proposed fix: Trên Bitcoin, cơ chế khóa ghi nhiều khóa mật mã được quan sát thấy thường xuyên hơn ở coin cỡ trung bình so với coin nhỏ trong cả ba giai đoạn
- **F14** (major, segment 21): “Có khóa nêu nhiều khóa” obscures what the chart counts out of every 100 coins.  
  Proposed fix: Trong mỗi 100 coin Bitcoin, có bao nhiêu coin có cơ chế khóa ghi nhiều khóa mật mã? So sánh coin nhỏ với coin cỡ trung bình
- **F15** (major, segment 22): In the standalone alt text, “được chi tiêu riêng lẻ” can be read as separately purchased or used for payment, and “khóa nhiều khóa” does not identify what was observed.  
  Proposed fix: Biểu đồ cột thể hiện tỷ lệ coin Bitcoin có cơ chế khóa ghi nhiều khóa mật mã quan sát được, chỉ tính những lượt chi tiêu di chuyển đúng một coin, không nhất thiết để thanh toán. Coin nhỏ, dưới 0,01 bitcoin: 5,0% từ năm 2017 đến năm 2019, 4,1% từ năm 2020 đến năm 2022 và 0,5% từ năm 2023 đến năm 2025. Coin cỡ trung bình, từ 0,1 đến 1 bitcoin: lần lượt là 21,0%, 23,7% và 11,1%. Từ năm 2023 đến năm 2025, một định dạng coin mới hơn có thể che khuất một số cơ chế khóa.
- **F16** (major, segment 26): “Khóa nêu nhiều khóa” obscures the finding, and “coin được chi tiêu riêng lẻ” can sound like a reference to purchases when the caption is reused without the article's gloss.  
  Proposed fix: Cơ chế khóa ghi nhiều khóa mật mã hiếm khi được quan sát thấy ở các coin Bitcoin nhỏ. Cơ chế này được quan sát thấy thường xuyên hơn ở coin cỡ trung bình từ năm 2017 đến năm 2025. Một định dạng mới hơn có thể che khuất một số cơ chế khóa trong giai đoạn 2023–25. Số liệu đếm coin, không đếm người hay đo tài sản. Chỉ tính các lượt chi tiêu di chuyển đúng một coin, không nhất thiết để thanh toán, đến ngày 17 tháng 12 năm 2025.
- **F17** (major, segment 29): “Coin … dùng những cách sắp xếp khóa” makes the coins sound like actors and leaves “khóa” open to a reading about physical locks rather than cryptographic key configurations.  
  Proposed fix: “Có phải các coin Bitcoin lớn hơn thường được khóa bằng những cấu hình khóa mật mã phức tạp hơn, và điều đó thay đổi thế nào theo thời gian?”
- **F18** (major, segment 31): “Các lần chi tiêu một coin cho thấy khóa nhiều khóa” does not clearly distinguish either the single-coin sample or the observed locking mechanism.  
  Proposed fix: Trong các lượt chỉ di chuyển một coin, tỷ lệ quan sát thấy cơ chế khóa ghi nhiều khóa mật mã khác nhau thế nào theo kích cỡ coin, và tỷ lệ đó thay đổi ra sao từ giai đoạn này sang giai đoạn khác?
- **F19** (major, segment 33): “Chuỗi khối … được đọc bởi nghiên cứu” makes the study itself the reader and obscures the distinction between the public data and the authors' published analysis.  
  Proposed fix: Dữ liệu trên chuỗi khối Bitcoin công khai mà chúng tôi đọc trong nghiên cứu đã công bố (ngày 22 tháng 12 năm 2026)
- **F20** (major, segment 39): “Khóa nhiều khóa (multisig)” leaves the main measure unclear: what is visible is a locking mechanism that lists several keys.  
  Proposed fix: Tỷ lệ các lượt chi tiêu đó có cơ chế khóa ghi nhiều khóa mật mã (multisig) quan sát được
- **F21** (major, segment 42): “Một khóa nêu nhiều khóa” obscures the operational definition. The quoted term should also match the wording of the client's question.  
  Proposed fix: Chúng tôi hiểu “cấu hình khóa mật mã phức tạp hơn” là cơ chế khóa có ghi nhiều khóa mật mã. Trong báo cáo này, “được bảo vệ” không hàm ý đánh giá cơ chế khóa an toàn đến mức nào.
- **F22** (major, segment 46): “Phân loại các lần chi tiêu một coin” can be read as classifying spends of an amount of one coin, rather than spends in which just one coin was moved.  
  Proposed fix: <strong>Quét chuỗi khối công khai và phân loại các lượt chi tiêu chỉ di chuyển một coin</strong> theo kích cỡ coin, giai đoạn và cơ chế khóa quan sát được ở từng lượt.
- **F23** (major, segment 47): “Che khóa nhiều khóa” does not make clear what Taproot can conceal from the measurement.  
  Proposed fix: và một định dạng mới hơn (Taproot) có thể che khuất cơ chế khóa ghi nhiều khóa mật mã.
- **F24** (major, segment 50): “Tỷ lệ khóa nhiều khóa” obscures what the higher share represents in the finding heading.  
  Proposed fix: Ở các coin Bitcoin cỡ trung bình, tỷ lệ quan sát thấy cơ chế khóa ghi nhiều khóa mật mã cao hơn
- **F25** (major, segment 51): “Cho thấy khóa nhiều khóa” does not identify the observation represented by the reported percentages.  
  Proposed fix: Trong giai đoạn 2017–19, cơ chế khóa ghi nhiều khóa mật mã được quan sát thấy ở 21,0% số coin từ 0,1 đến 1 bitcoin, so với 5,0% số coin dưới 0,01 bitcoin.
- **F26** (major, segment 52): The standalone label “tỷ lệ các lần chi tiêu một coin cho thấy khóa nhiều khóa” leaves both the single-coin denominator and the lock being counted unclear.  
  Proposed fix: Tỷ lệ quan sát thấy cơ chế khóa ghi nhiều khóa mật mã ở các lượt chỉ di chuyển một coin Bitcoin, theo kích cỡ coin và giai đoạn
- **F27** (major, segment 57): “Mô hình không tiếp tục” suggests that a model stopped applying, rather than that the observed pattern did not extend above one bitcoin.  
  Proposed fix: Xu hướng quan sát được không tiếp diễn ở các coin trên một bitcoin
- **F28** (major, segment 58): “Mô hình không tiếp tục rõ ràng” suggests a model rather than an observed pattern. “Tỷ lệ gần với các coin” also compares a share with coins rather than with their share.  
  Proposed fix: Xu hướng này không còn thể hiện rõ ở các coin trên 1 bitcoin. Tỷ lệ ở nhóm coin từ 1 đến 10 bitcoin gần với tỷ lệ ở nhóm coin cỡ trung bình, còn các nhóm coin lớn hơn nhìn chung có tỷ lệ thấp hơn.
- **F29** (critical, segment 60): “Một lần chi tiêu nhiều khóa … một lần chi tiêu một khóa” can imply that the keys were spent or that actual key use was observed. The distinction is between a locking mechanism with several keys and its appearing to have just one; that is why the shares are lower bounds.  
  Proposed fix: Chênh lệch giữa coin cỡ trung bình và coin nhỏ giảm từ 19,6 điểm phần trăm trong giai đoạn 2020–22 xuống 10,6 điểm phần trăm trong giai đoạn 2023–25, vì cả hai tỷ lệ đều giảm. Taproot, một định dạng coin mới hơn, có thể khiến một lượt chi tiêu có cơ chế khóa ghi nhiều khóa mật mã trông như chỉ có một khóa mật mã; vì vậy các tỷ lệ của giai đoạn 2023–25 là cận dưới. Không thể xem chênh lệch thu hẹp là kết quả đo được cho thấy việc sử dụng cơ chế khóa ghi nhiều khóa mật mã đã giảm.
- **F30** (major, segment 61): “Nhóm theo giá trị đô la cho thấy một mô hình liên quan nhưng khác” can be read as referring to a particular group and a model, rather than to the related but distinct pattern revealed by grouping the coins by dollar value.  
  Proposed fix: Phân nhóm theo giá trị tính bằng đô la cho thấy một xu hướng có liên hệ với xu hướng trên nhưng không trùng khớp
- **F31** (major, segment 62): “Vào ngày đó” points to no named day. In context, the dollar value used for grouping is the value on the day of the spend.  
  Proposed fix: Khi các coin được phân nhóm theo giá trị bằng đô la vào ngày chúng được chi tiêu, tỷ lệ cũng tăng theo giá trị coin.
- **F32** (major, segment 63): The standalone label leaves “vào ngày đó” without a referent, and “các lần chi tiêu một coin cho thấy khóa nhiều khóa” does not clearly identify the sample or the locking mechanism.  
  Proposed fix: Tỷ lệ quan sát thấy cơ chế khóa ghi nhiều khóa mật mã ở các lượt chỉ di chuyển một coin Bitcoin, theo giá trị bằng đô la của coin vào ngày diễn ra lượt chi tiêu
- **F33** (major, segment 71): “Khoảng tin cậy” specifies confidence intervals, while the English says only “intervals.”  
  Proposed fix: Chi tiết kỹ thuật: tỷ số, khoảng ước lượng và kịch bản giả định về Taproot
- **F34** (critical, segment 72): “Mức nhỏ nhất có ý nghĩa” can be read as a statistical significance criterion rather than a threshold for a difference large enough to matter. “Gấp 4,2 lần coin nhỏ” also leaves the quantity being compared implicit, and “khóa nhiều khóa” obscures the observation.  
  Proposed fix: <strong>Tỷ số.</strong> Tỷ lệ quan sát thấy cơ chế khóa ghi nhiều khóa mật mã ở nhóm coin cỡ trung bình gấp 4,2 lần tỷ lệ ở nhóm coin nhỏ trong giai đoạn 2017–19 (khoảng ước lượng 95%: 3,4 đến 5,0), gấp 5,8 lần trong giai đoạn 2020–22 (5,2 đến 6,3) và gấp 23,7 lần trong giai đoạn 2023–25 (20,0 đến 28,4). Nghiên cứu đã đặt trước ngưỡng 2: tỷ số phải ít nhất bằng 2 mới được coi là đủ lớn để đáng quan tâm. Tỷ số trong giai đoạn 2023–25 lớn chỉ vì tỷ lệ ở nhóm coin nhỏ giảm xuống 0,5%. Tỷ số lớn hơn trong giai đoạn đó không có nghĩa là xu hướng này thể hiện rõ hơn.
- **F35** (major, segment 73): “Khoảng tin cậy” adds an interval type the English does not specify, and “điểm” does not identify the unit of the gap.  
  Proposed fix: <strong>Khoảng ước lượng của mức chênh lệch.</strong> Mức chênh lệch là 16,0 điểm phần trăm trong giai đoạn 2017–19 (khoảng ước lượng 95%: 13,2 đến 18,5), 19,6 điểm phần trăm trong giai đoạn 2020–22 (18,8 đến 20,6) và 10,6 điểm phần trăm trong giai đoạn 2023–25 (9,6 đến 11,5).
- **F36** (critical, segment 75): “Con số cuối cùng đó, 0,30” points to the last value in the sequence, which is 0,79. The English explicitly attaches the interval to 0,30 for the largest size group in 2020–22.  
  Proposed fix: Với nhóm coin từ 100 bitcoin trở lên, tỷ số 0,30 của giai đoạn 2020–22 có khoảng ước lượng từ 0,21 đến 0,42.
- **F37** (critical, segment 76): “Chi tiêu một khóa … che một khóa nhiều khóa” obscures the counterfactual, and “coin nhỏ sẽ đạt 18,4%” does not identify the percentage as the group's share. “Mô hình vẫn giữ nguyên” also suggests the hypothetical results are unchanged, rather than that the pattern persists.  
  Proposed fix: <strong>Kịch bản giả định về Taproot.</strong> Đây là phép kiểm tra độ nhạy theo cận trên, không phải ước tính số cơ chế khóa đã bị che khuất, và không xác lập rằng xu hướng đã đảo chiều. Nếu mọi lượt chi tiêu Taproot trông như chỉ có một khóa mật mã trong giai đoạn 2023–25 đều che khuất một cơ chế khóa ghi nhiều khóa mật mã, thì tỷ lệ ở nhóm coin nhỏ sẽ là 18,4% và ở nhóm coin cỡ trung bình sẽ là 15,9%. Mức chênh lệch đó, −2,6 điểm phần trăm, có khoảng ước lượng từ −8,1 đến 2,4, bao gồm cả mức không chênh lệch. Vì vậy, kết quả của giai đoạn 2023–25 có thể phản ánh giới hạn của phép đo chứ không phải một thay đổi thực tế. Từ năm 2017 đến năm 2022, xu hướng đã quan sát vẫn xuất hiện trong kịch bản giả định này.
- **F38** (critical, segment 78): “Một coin không phải là tài sản của một người” says a coin is not someone's asset. The limitation is that one coin does not represent an owner's holdings. “Chi tiêu coin cho nhiều người” can also sound like paying those people rather than acting on their behalf.  
  Proposed fix: <strong>Quyền sở hữu và tổng lượng bitcoin nắm giữ.</strong> Một coin không đồng nghĩa với toàn bộ lượng bitcoin do một chủ sở hữu nắm giữ. Một chủ sở hữu có thể nắm giữ nhiều coin, và một sàn giao dịch hay dịch vụ ví có thể chi tiêu coin thay mặt nhiều người.
- **F39** (major, segment 79): “Khóa nhiều khóa” obscures the subject of the limitation. “Mô hình này” can suggest that services produce a model rather than that they could produce the observed pattern.  
  Proposed fix: <strong>Lý do sử dụng cơ chế khóa ghi nhiều khóa mật mã.</strong> Các dịch vụ và phần mềm ví có thể tạo ra xu hướng quan sát được mà không cần ai chọn cơ chế khóa nghiêm ngặt hơn cho những khoản bitcoin lớn hơn.
- **F40** (critical, segment 80): “Mẫu khóa được ghi khi một coin được chi tiêu” puts the timing on when the pattern is written rather than when the researchers read it. “Không đọc có bao nhiêu khóa đã ký” does not clearly distinguish what the study observes from the actual signing arrangement.  
  Proposed fix: <strong>Mức độ an toàn thực tế hoặc cách thức ký thực tế.</strong> Khi một coin được chi tiêu, chúng tôi đọc cấu hình được ghi trong cơ chế khóa; chúng tôi không đo có bao nhiêu khóa đã được dùng để ký hay cơ chế khóa an toàn đến mức nào.
- **F41** (critical, segment 81): “Các coin đã chi tiêu” makes the coins sound like the spenders. “Toàn bộ bitcoin hiện có” substitutes all bitcoin currently in existence for all bitcoin held.  
  Proposed fix: <strong>Các coin chưa từng được chi tiêu.</strong> Chỉ đếm những coin đã được chi tiêu, nên các tỷ lệ này không phải là tỷ lệ tính trên toàn bộ lượng bitcoin được nắm giữ.
- **F42** (major, segment 82): “Mẫu một-trong-nhiều” does not explain that one of several listed keys is sufficient. “Tập lệnh Taproot” departs from the fixed term “script,” and “một mẫu 1 trên 100 từ mỗi năm” can be read as one of 100 samples rather than a sampling fraction within each year.  
  Proposed fix: <strong>Ghi chú kỹ thuật.</strong> Bộ phân loại tính cả các mẫu chỉ yêu cầu một trong nhiều khóa mật mã vào loại cơ chế khóa ghi nhiều khóa mật mã, và bỏ sót một loại script Taproot. Nhóm trên 100 bitcoin có ít lượt chi tiêu, nên từng số liệu của nhóm này có ít trọng lượng. Phân tích khám phá dùng mẫu lấy theo tỷ lệ 1 trên 100 trong từng năm. Sau đó, các phép kiểm tra xác nhận được thực hiện trên 99 trên 100 còn lại. Đây là cách chia mẫu trong cùng giai đoạn, không phải xác thực trên một giai đoạn sau (nhóm bằng chứng C của nghiên cứu).
- **F43** (major, segment 84): “Mô hình về kích cỡ quan sát được” sounds like a model of coin size. The proposed work would examine how much of the observed pattern across sizes is associated with services.  
  Proposed fix: Một cuộc điều tra tiếp theo có thể xem xét xu hướng quan sát được theo kích cỡ coin có liên hệ đến mức nào với các sàn giao dịch và các dịch vụ khác nắm giữ coin cho nhiều người.
- **F44** (major, segment 87): “Không kích cỡ coin nào … được cho thấy mức tăng 50%” makes the pre-set criterion hard to parse and leaves the comparison between shares implicit.  
  Proposed fix: Tỷ lệ của nhóm coin cỡ trung bình phải ít nhất gấp đôi tỷ lệ của nhóm coin nhỏ, với các khoảng ước lượng nằm trên mức không chênh lệch; ở mọi nhóm kích cỡ trên 1 bitcoin, mức tăng so với tỷ lệ của nhóm coin cỡ trung bình phải dưới 50%.
- **F45** (major, segment 88): “Phần quét đã đóng băng” does not clearly convey that the scanning procedure was fixed. The wording also leaves it unclear whether the stated dates describe when the scan was run or which spends it covers.  
  Proposed fix: <strong>Quy trình quét đã được cố định.</strong> Quy trình quét cố định được dùng để đếm các lượt chi tiêu ghi trên chuỗi khối công khai từ ngày 1 tháng 1 năm 2013 đến ngày 17 tháng 12 năm 2025, rồi phân các lượt đó theo sáu nhóm kích cỡ coin và bốn giai đoạn.
- **F46** (major, segment 89): “Một mẫu 1 trên 100” can mean one of 100 samples, and “hạt giống riêng của giao thức” is a literal rendering that does not identify the run's random seed.  
  Proposed fix: <strong>Chia mẫu để phân tích khám phá.</strong> Phần dữ liệu chiếm 1 trên 100 được để riêng cho phân tích khám phá. Các phép kiểm tra được thực hiện trên 99 trên 100 còn lại, vốn được giữ riêng, và cả hai kết quả đều được báo cáo theo cùng một cách. Lần chạy được lặp lại một lần với giá trị khởi tạo ngẫu nhiên (seed) của chính giao thức, như mô tả bên dưới.
- **F47** (major, segment 93): “Các kết quả được báo cáo là lần chạy lại” equates the results with the run itself. “Hạt giống” also makes the recorded change to the random-seed setting unnecessarily obscure.  
  Proposed fix: Các kết quả được báo cáo lấy từ lần chạy lại của nghiên cứu, dùng giá trị khởi tạo ngẫu nhiên (seed) của chính giao thức. Lần chạy đầu dùng một giá trị khởi tạo hơi khác; nghiên cứu có ghi lại sai lệch này. Không nhãn nào và không ước tính điểm nào thay đổi giữa hai lần chạy.
- **F48** (critical, segment 94): “Không thể chạy lại các khoảng tin cậy” narrows the reproducibility limitation to confidence intervals, a type the English does not specify. It is the calculation of the intervals that cannot be repeated from the package alone.  
  Proposed fix: Số đếm theo từng ngày do quy trình quét tạo ra không được công bố, nên không thể tính lại các khoảng ước lượng chỉ từ gói dữ liệu. Với mã và một nút đầy đủ (full node), có thể lặp lại toàn bộ quy trình quét từ chuỗi khối.
- **F49** (critical, segment 97): In “trích dẫn hoặc dùng kết quả công khai sớm hơn,” “công khai” can modify “kết quả,” making the clause sound as though it concerns an already public result. Immediate publication is triggered by the client's public citation or public use before the six-month deadline.  
  Proposed fix: Nếu trước thời hạn đó khách hàng công khai trích dẫn hoặc công khai sử dụng kết quả, chúng tôi sẽ công bố kết quả ngay.
- **F50** (major, segment 98): “Cách một hợp đồng vận hành” suggests an explanation of how a legal contract works, rather than how a commissioned engagement is carried out.  
  Proposed fix: <a href="/work-with-us/">Xem các quy mô điều tra và quy trình thực hiện công việc đặt hàng</a>.

## Could not verify

- The supplied English does not specify the statistical type of the intervals, so the more specific Vietnamese label “khoảng tin cậy” cannot be verified from these segments.
