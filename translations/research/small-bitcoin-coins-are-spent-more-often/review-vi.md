# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `89eda190aed2a8136e8489b9ba6cba3bb797c7537c4d819396b203614eec70a1`; 39542 tokens in, 16886 out; about $0.12.

## Verdict

Only after the fixes below. The Vietnamese text changes or obscures several findings and methodological details, notably which larger-coin result is used for comparison, whether rates are based on coin counts or bitcoin amounts, and what the validation did and did not establish.

## Findings

- **F1** (major, segment 1): “bitcoin nói chung ít hơn” drops “moves” and can read as saying that there is less bitcoin.  
  Proposed fix: Coin bitcoin nhỏ di chuyển nhiều hơn; bitcoin nói chung di chuyển ít hơn
- **F2** (critical, segment 2): “được chi tiêu nhiều hơn” can mean a greater amount was spent rather than more frequent spending. “phần do coin già đi” also drops the restriction to what aging alone explains.  
  Proposed fix: Coin bitcoin nhỏ (dưới 0,01 BTC) được chi tiêu thường xuyên hơn so với coin cùng tuổi trong giai đoạn 2013–16. Bitcoin nói chung được chi tiêu ít hơn; chưa xác định được bao nhiêu phần của mức giảm đó chỉ do coin già đi.
- **F3** (major, segment 4): “bitcoin nói chung ít hơn” drops the movement comparison and can be read as a statement about the amount of bitcoin in existence.  
  Proposed fix: Coin bitcoin nhỏ di chuyển nhiều hơn; bitcoin nói chung di chuyển ít hơn
- **F4** (major, segment 19): “được chi tiêu nhiều hơn hay ít hơn” leaves the first question open to an amount-based reading. “câu hỏi thứ hai có thể làm mọi thứ chậm lại” makes the question, rather than the aging of the stock, the cause of the slowdown.  
  Proposed fix: Thứ nhất: coin ở một độ tuổi nhất định được chi tiêu thường xuyên hơn hay ít thường xuyên hơn trước? Thứ hai: cơ cấu độ tuổi của lượng coin hiện có có dịch chuyển về phía các coin lâu năm hơn không? Coin lâu năm ít được chi tiêu hơn, nên sự già đi của lượng coin hiện có có thể làm chậm mức luân chuyển ngay cả khi câu trả lời cho câu hỏi thứ nhất là &quot;không đổi&quot;.
- **F5** (critical, segment 20): “một phần mười số coin đó” and “40% số coin ấy” make the examples sound like shares of the number of coins. Both fractions refer to the total bitcoin amount in those coins.  
  Proposed fix: Ví dụ, nếu lượng bitcoin được chi tiêu trong quý bằng một phần mười tổng lượng bitcoin trong các coin đó, thì tỷ lệ quy đổi theo năm là 0,4. Với nhịp độ đó, lượng bitcoin được chi tiêu trong một năm sẽ bằng 40% tổng lượng bitcoin trong các coin đó.
- **F6** (major, segment 26): “phần dư số lần” does not identify what is counted or what the residual is relative to. In the chart description, it can be read as an unexplained total count.  
  Proposed fix: Biểu đồ đường theo nhóm giá trị coin, 2014 đến 2026, thể hiện chênh lệch giữa số lần chi tiêu hằng năm trên mỗi coin và mức dự đoán theo độ tuổi: với coin dưới 0,01 BTC, chênh lệch dương từ năm 2018 và vào khoảng +0,18 trong giai đoạn 2023–25; với coin lớn hơn, chênh lệch gần bằng không hoặc âm.
- **F7** (major, segment 31): “phần dư số lần” leaves the chart’s measure unidentified: it is a spending-frequency residual per coin, not a residual in the total number of coins or spends.  
  Proposed fix: Biểu đồ đường theo nhóm giá trị coin, 2014 đến 2026, thể hiện chênh lệch giữa số lần chi tiêu hằng năm trên mỗi coin và mức dự đoán theo độ tuổi: với coin dưới 0,01 BTC, chênh lệch dương từ năm 2018 và vào khoảng +0,18 trong giai đoạn 2023–25; với coin lớn hơn, chênh lệch gần bằng không hoặc âm.
- **F8** (critical, segment 38): “so với nhóm lớn hơn trong hai nhóm còn lại” assigns +0,22 to a comparison with the larger coin-size class. The test uses the larger of the two residuals, regardless of coin size. “các lần chạy bốn quý” also obscures that four quarters is the block length used to estimate the interval, not the length of the analysis.  
  Proposed fix: Use “(phần dư của nhóm coin nhỏ cao hơn phần dư lớn hơn trong hai nhóm còn lại +0,22 lần chi tiêu mỗi năm trên mỗi coin, với khoảng ước lượng từ +0,14 đến +0,33)”. Replace the sensitivity sentence with “Nếu chúng tôi dùng các khối gồm bốn quý thay vì hai quý để tính khoảng ước lượng, cận dưới sẽ là 0,042 và kết quả sẽ chưa ngã ngũ.”
- **F9** (critical, segment 40): “tổng của tất cả các coin đó” leaves the denominator open to a coin-count reading. The comparison is to the total bitcoin amount in the existing coins.  
  Proposed fix: Trong giai đoạn 2016–17, lượng bitcoin được chi tiêu mỗi năm từ các coin đã tồn tại xấp xỉ tổng lượng bitcoin trong tất cả các coin đó (0,99 lần). Trong giai đoạn 2023–25, tỷ lệ này vào khoảng hai phần ba (0,63 lần).
- **F10** (critical, segment 63): “tính theo tỷ lệ so với các coin đó” does not say that the denominator is the amount of bitcoin in those coins, rather than the number of coins.  
  Proposed fix: Lượng bitcoin được chi tiêu mỗi năm từ các coin hiện có, tính theo tỷ lệ trên tổng lượng bitcoin trong các coin đó, 2012 đến 2026
- **F11** (major, segment 64): In “vận tốc theo giá trị thực tế,” “thực tế” can modify “giá trị.” It is the velocity that is observed, in contrast with the two modeled lines.  
  Proposed fix: vận tốc chi tiêu quan sát được, tính theo giá trị của các coin hiện có, giảm từ khoảng 0,99 (2016–17) xuống 0,63 (2023–25)
- **F12** (major, segment 69): “vận tốc theo giá trị thực tế” can be read as velocity measured using actual value rather than the observed value-based velocity.  
  Proposed fix: vận tốc chi tiêu quan sát được, tính theo giá trị của các coin hiện có, giảm từ khoảng 0,99 (2016–17) xuống 0,63 (2023–25)
- **F13** (major, segment 74): “những gì các coin cũ hơn sẽ tạo ra” does not identify the modeled spending rate and can suggest coin creation. “giữ nguyên cơ cấu độ tuổi của coin trong giai đoạn 2013–16” can mean holding the mix constant during that period, rather than using that period’s mix as the fixed reference.  
  Proposed fix: Đường nét đứt màu xanh là phép so sánh thứ nhất, chỉ tính tác động của việc coin già đi: đó là tỷ lệ chi tiêu dự đoán nếu coin ở mỗi độ tuổi vẫn được chi tiêu thường xuyên như trong giai đoạn 2013–16. Đường màu đen là phép so sánh thứ hai, giữ nguyên cơ cấu độ tuổi: cơ cấu độ tuổi được giữ ở mức của giai đoạn 2013–16, còn tỷ lệ chi tiêu ở mỗi độ tuổi có thể thay đổi.
- **F14** (critical, segment 78): “từ thấp hơn 1% đến 32%” can be read as giving a lower endpoint of less than 1%. Both endpoints are reductions from the 2016–17 level: 1% lower and 32% lower.  
  Proposed fix: Mức chi tiêu sẽ thấp hơn khoảng 18% so với giai đoạn 2016–17, với mức giảm ước tính từ 1% đến 32%.
- **F15** (critical, segment 82): “mức chậm lại là lượng bitcoin được chi tiêu” equates the slowdown with the level rather than the fall in that rate. “so với các coin đó” also leaves the denominator open to a coin-count reading.  
  Proposed fix: trong đó mức chậm lại là mức giảm của tỷ lệ giữa lượng bitcoin được chi tiêu hằng năm từ các coin hiện có và tổng lượng bitcoin trong các coin đó
- **F16** (critical, segment 87): “khoảng tin cậy 95%” adds a statistical designation absent from “95% interval.” The study says these intervals show sensitivity to the quarters included, not population sampling.  
  Proposed fix: Chấm: ba giai đoạn cơ sở. Vùng tô bóng: khoảng ước lượng 95% theo định nghĩa chính.
- **F17** (critical, segment 88): “mức chậm lại là lượng bitcoin được chi tiêu” gives the level, not its fall. The rate’s denominator is the bitcoin in the existing coins, not the coins themselves as a count.  
  Proposed fix: trong đó mức chậm lại là mức giảm của tỷ lệ giữa lượng bitcoin được chi tiêu hằng năm từ các coin hiện có và tổng lượng bitcoin trong các coin đó
- **F18** (critical, segment 93): “khoảng tin cậy 95%” labels the interval a confidence interval, whereas the English says only “95% interval” and elsewhere limits its interpretation.  
  Proposed fix: Chấm: ba giai đoạn cơ sở. Vùng tô bóng: khoảng ước lượng 95% theo định nghĩa chính.
- **F19** (major, segment 94): “ba kích thước coin tối thiểu, hầu như không khác nhau” makes it sound as though the minimum sizes themselves are nearly identical. The point is that the results barely change across the minima, as the grid explanation makes clear.  
  Proposed fix: mỗi chấm là một lần chạy (kết hợp ba giai đoạn cơ sở khác nhau với ba ngưỡng giá trị tối thiểu của coin; thay đổi ngưỡng tối thiểu hầu như không làm thay đổi kết quả)
- **F20** (critical, segment 100): “được chi tiêu từ năm 2009” can include spends from 2009 onward, not just spends made in 2009. “352.633 bitcoin không còn tồn tại, nhiều hơn…” also makes 352.633 bitcoin, rather than each inflated starting total, sound larger than cumulative issuance.  
  Proposed fix: Các coin đã được chi tiêu trong năm 2009 chưa bao giờ bị loại khỏi số liệu tổng hợp đầu quý. Vì vậy, từ năm 2010 trở đi, mỗi tổng đầu quý đều tính cả 352.633 bitcoin không còn tồn tại và vượt tổng lượng bitcoin đã được tạo ra tính đến thời điểm đó.
- **F21** (critical, segment 124): “cho thấy phần lớn” strengthens “suggests most” into a claim that the cited research shows this.  
  Proposed fix: Các nghiên cứu truy vết coin đến các sàn giao dịch gợi ý rằng phần lớn lượng bitcoin luân chuyển trên chuỗi thuộc loại này:
- **F22** (major, segment 125): “không cho thấy ai đã nắm giữ trong bao lâu” can be read as a claim about both who held bitcoin and for how long. This sentence is specifically about the inability to infer holding duration.  
  Proposed fix: và chuỗi khối không cho biết bất kỳ ai đã nắm giữ bitcoin trong bao lâu.
- **F23** (critical, segment 136): “một nửa chưa xác định” attaches the uncertainty to the fraction without making clear that about half is the estimate and the conclusion is unresolved.  
  Proposed fix: Lần chạy đầu tiên cho thấy mức chậm lại chủ yếu do coin già đi; khi xác định chính xác những coin nào đã tồn tại vào đầu mỗi quý, ước lượng giảm xuống còn khoảng một nửa và kết quả trở thành chưa xác định.
- **F24** (critical, segment 139): “các điều kiện về phí có làm thay đổi thời điểm chúng di chuyển không” asks whether fees cause a change in when coins move. The English asks whether fee conditions change when the coins move, without positing a causal direction.  
  Proposed fix: Những loại giao dịch nào chi tiêu các coin nhỏ thường xuyên hơn trước, và các điều kiện về phí có thay đổi khi những coin đó di chuyển không?
- **F25** (major, segment 141): “giai đoạn mà chưa ai thấy” literally refers to nobody having seen a period. The research distinction is that nobody has seen the data for that period.  
  Proposed fix: Khi kiểm tra bằng dữ liệu của nửa đầu năm 2027, tức dữ liệu chưa ai xem, liệu riêng việc coin già đi có giải thích ít nhất một nửa mức chậm lại không?
- **F26** (major, segment 149): “không còn” adds a premise that people previously held bitcoin longer and no longer do. The English asks whether the study rules out longer holding, without that premise.  
  Proposed fix: Điều này có nghĩa là mọi người không nắm giữ bitcoin lâu hơn trước hay không?
- **F27** (major, segment 173): “kèm thông báo” can make correction notices sound like enclosures in the weekly publication email. The English promises notice of any correction in addition to emails in publication weeks.  
  Proposed fix: Mỗi tuần một email, chỉ vào những tuần có ấn phẩm mới; ngoài ra, chúng tôi gửi thông báo mỗi khi có hiệu chỉnh.
- **F28** (major, segment 174): “bài viết ở trên tự đứng vững được” suggests the article’s claims can defend themselves. “Stands on its own” means readers need not read the specialist section to understand the article.  
  Proposed fix: Dành cho chuyên gia; có thể đọc riêng bài viết ở trên mà không cần đọc phần này.
- **F29** (critical, segment 178): “÷ giá trị đó” can refer back to the value spent rather than the starting stock’s value. “cỡ lớn hơn trong hai cỡ còn lại” picks the larger size class rather than the larger residual. “dữ liệu thời điểm bắt đầu quý” also makes the correction sound like a correction to the dates instead of to which outputs were counted at those dates.  
  Proposed fix: Use “4 × lượng bitcoin được chi tiêu trong quý từ các đầu ra có sẵn vào đầu quý ÷ tổng lượng bitcoin trong các đầu ra có sẵn vào đầu quý”; “chênh lệch so với phần dư lớn hơn trong hai nhóm còn lại +0,22 (+0,14 đến +0,33)”; and “Cùng đoạn mã đã đóng băng được chạy lại trên dữ liệu đã hiệu chỉnh về các đầu ra có sẵn vào đầu mỗi quý.”
- **F30** (major, segment 180): “dữ liệu chính xác về thời điểm bắt đầu quý” suggests the correction determined the exact times at which quarters began. It determined which outputs were already present at those times.  
  Proposed fix: lần chạy đầu tiên dùng cách xấp xỉ theo mốc đầu khoảng 1.000 khối và được thay thế bằng một bản ghi hiệu chỉnh dựa trên dữ liệu xác định các đầu ra có sẵn theo đúng mốc đầu quý; cả hai đều được công bố.
- **F31** (critical, segment 183): “2.776 khóa khác nhau” reads as 2.776 distinct keys, not 2.776 keys for which the comparison found discrepancies. “lỗi trình nạp năm 2009” can date the error to 2009 rather than identify it as an error involving spends made in that year.  
  Proposed fix: Use “và có 2.776 khóa cho kết quả không khớp giữa hai bên (trường <code>validation_ok</code> của lần quét đếm các khác biệt; đó không phải là dấu hiệu đã vượt qua kiểm tra)” and “phép kiểm tra đó, thực hiện sau khi công bố, phát hiện lỗi trình nạp không trừ các khoản chi tiêu trong năm 2009.”
- **F32** (major, segment 188): “một phân loại sắp xếp kết quả” can mean ordering the results, rather than assigning them to categories. “đọc ý nghĩa của xu hướng” narrows a pattern to a directional trend.  
  Proposed fix: phân loại là xếp kết quả vào các nhóm theo quy tắc đặt ra trước; suy luận là dùng kiểm định thống kê để đi xa hơn dữ liệu đã đếm; và diễn giải là nêu ý nghĩa của mẫu hình quan sát được.
- **F33** (critical, segment 189): “chênh lệch so với cỡ lớn hơn trong hai cỡ còn lại” ties +0,22 to the largest coin-size class. The comparator is the larger of the two other classes’ residuals.  
  Proposed fix: chênh lệch so với phần dư lớn hơn trong hai nhóm giá trị còn lại là +0,22 (+0,14 đến +0,33).
- **F34** (major, segment 196): “Thời điểm bắt đầu quý chính xác” labels the column as exact quarter-start times, not results based on the outputs already present at the exact quarter cutoffs.  
  Proposed fix: Đầu ra có sẵn theo đúng mốc đầu quý (phiên bản này)
- **F35** (major, segment 204): “phần dư số lần” does not identify the rate or its reference in the formal H3 rule, leaving the unit of 0,05 unclear.  
  Proposed fix: H3: (a) chênh lệch giữa số lần chi tiêu hằng năm trên mỗi đầu ra trong giai đoạn 2023–25 và mức dự đoán theo độ tuổi ≥ 0,05;
- **F36** (major, segment 207): “thời điểm bắt đầu quý chính xác” again suggests that the table is about precisely dating quarter starts, rather than applying the exact start-of-quarter cutoff to the stock.  
  Proposed fix: Vận tốc chi tiêu theo giá trị cho từng giai đoạn (tính trên các đầu ra có sẵn theo đúng mốc đầu quý)
- **F37** (critical, segment 215): “thời gian phơi nhiễm” does not identify the observation time used to annualize spending. “có thể cao hơn tới khoảng 1%” leaves out that the reported rate may be too high, not that the underlying spending rate may be higher.  
  Proposed fix: Dòng năm 2026 được hiệu chỉnh trong phiên bản 2.1: các khoản chi tiêu của quý cuối được tính đến khối 979.718 (ngày 11 tháng 12), còn khoảng thời gian dùng để quy đổi tỷ lệ theo năm nay kết thúc lúc 01:44 UTC ngày 11 tháng 12, thời điểm của khối liền trước gần nhất mà chúng tôi xác minh được. Khối 979.718 xuất hiện muộn hơn trong ngày đó, nên tỷ lệ báo cáo cho quý cuối có thể cao hơn mức đúng tới khoảng 1%. Kết quả đã đóng băng, dùng ngày 6 tháng 12 làm mốc kết thúc khoảng thời gian quy đổi, cho 0,66, 0,63, 0,92 và +0,04;
- **F38** (critical, segment 217): “quý đầu tách riêng” can mean that the first calendar quarter is analyzed separately. The specification separates outputs in the first three months of their age.  
  Proposed fix: Dải độ tuổi {tách riêng nhóm đầu ra chưa đủ ba tháng tuổi (cách nhóm chính: dưới 3 tháng, 3–12 tháng, 1–2, 2–4, 4–8, 8+ năm);
- **F39** (major, segment 220): “ngăn con tạo ra đầu ra” says that the sub-bin creates the output. The age uses the start of the sub-bin that contains the block in which the output was created.  
  Proposed fix: <b>Tuổi:</b> đo vào đầu mỗi quý, tính từ mốc đầu của khoảng con chứa khối mà đầu ra được tạo trong đó (mỗi khoảng 1.000 khối được chia tại các mốc đầu quý); mỗi năm được tính là 365,25 ngày.
- **F40** (critical, segment 221): “dải trẻ hơn kế tiếp (8+ năm trong giai đoạn cơ sở chính)” can identify 8+ years as the band supplying the hazard. In the primary base it is the low-stock band that borrows the hazard.  
  Proposed fix: Dải nào chứa dưới 0,5% lượng tồn của giai đoạn cơ sở sẽ dùng hazard của dải liền kề trẻ hơn. Trong giai đoạn cơ sở chính, dải phải dùng hazard của dải trẻ hơn là dải 8+ năm.
- **F41** (major, segment 222): “quy đổi nó theo thời gian của ngăn” can refer to the duration of the last bin. December 6 is the end cutoff used when annualizing the last quarter’s rate.  
  Proposed fix: <b>Quý cuối:</b> bài kiểm tra đã đóng băng dùng mốc thời gian của khoảng 1.000 khối cuối cùng (ngày 6 tháng 12 năm 2026) làm mốc kết thúc để quy đổi tỷ lệ theo năm, dù các khoản chi tiêu được tính đến ngày 11 tháng 12; các biểu đồ và dòng năm 2026 ở trên dùng ngày 11 tháng 12 (phiên bản 2.1). Năm 2026 chỉ mang tính mô tả.
- **F42** (major, segment 225): “dữ liệu thời điểm bắt đầu quý chính xác” describes accurate quarter-start timing rather than data on the outputs present at the exact cutoff.  
  Proposed fix: phiên bản 2, dựa trên dữ liệu xác định các đầu ra có sẵn theo đúng mốc đầu quý
- **F43** (critical, segment 227): “tư cách thuộc quý tại thời điểm bắt đầu quý” sounds like assignment to a calendar quarter. Review item 11 concerns whether an output was already present and thus counted in the opening stock.  
  Proposed fix: (17 điểm được nêu; mục 11: xác định đầu ra nào đã tồn tại vào đầu quý)
- **F44** (critical, segment 228): “không xác lập được tư cách thuộc quý” obscures the validation limit on determining which outputs were present at quarter starts. “thời gian phơi nhiễm … kết thúc sớm hơn các khoản chi tiêu” obscures the mismatch between two cutoffs in the last quarter’s rate.  
  Proposed fix: Các đợt rà soát cũng cho thấy H3 đạt sát ngưỡng và phụ thuộc vào độ dài khối bootstrap; phép đối chiếu với ảnh chụp UTXO không xác nhận được đầu ra nào đã tồn tại vào đầu mỗi quý; và trong quý cuối, mốc kết thúc dùng để quy đổi tỷ lệ theo năm sớm hơn ba ngày so với mốc kết thúc dùng để tính các khoản chi tiêu.
- **F45** (critical, segment 230): “phần lớn lượng tồn” asserts a majority. “Much of the stock” says the share is substantial without saying it exceeds half.  
  Proposed fix: vì một phần đáng kể lượng bitcoin hiện có nằm ở các bên trung gian, nơi những giao dịch nội bộ làm tuổi coin trở về mức ban đầu hoặc giữ nguyên tuổi coin vì những lý do không liên quan đến việc tiết kiệm.
- **F46** (major, segment 246): “Quét lại chính xác thời điểm bắt đầu quý” makes the quarter-start times the object of the rescan. The rescan determines which outputs were present at those times.  
  Proposed fix: Quét lại để xác định các đầu ra có sẵn theo đúng mốc đầu quý;
- **F47** (major, segment 249): “lỗi trình nạp năm 2009” can date the loader error itself to 2009. The trailing “được hiệu chỉnh” can also attach to the published responses rather than the error.  
  Proposed fix: Đã xong (ngày 13 tháng 12 năm 2026): cả hai đều phát hiện lỗi trình nạp không trừ các khoản chi tiêu trong năm 2009; hai đợt lần lượt nêu 9 và 6 điểm; các phản hồi đã được công bố; lỗi được hiệu chỉnh trong phiên bản 2.1.
- **F48** (major, segment 254): “lần quét thời điểm bắt đầu quý chính xác” suggests a scan of quarter-start times, rather than the scan that determined which outputs were present at those cutoffs.  
  Proposed fix: từ lần quét xác định các đầu ra có sẵn theo đúng mốc đầu quý; chúng tái lập chính xác mọi kết quả
- **F49** (major, segment 273): “dữ liệu thời điểm bắt đầu quý chính xác” obscures what changed before first publication: inclusion in the starting stock, not the timing of quarter boundaries.  
  Proposed fix: Công bố lần đầu, dưới dạng phiên bản 2: dựa trên dữ liệu xác định các đầu ra có sẵn theo đúng mốc đầu quý, sau khi một đợt rà soát bên ngoài phát hiện rằng cách lấy mốc đầu khoảng 1.000 khối trong lần chạy đầu tiên đã tính một số coin được tạo sau đầu quý vào lượng tồn đầu quý.
- **F50** (critical, segment 289): “tư cách thuộc quý chính xác” does not identify the claim that was withdrawn: exact knowledge of which outputs were present at quarter starts. “thời gian phơi nhiễm” also hides that December 6 was the cutoff used for the annualization denominator.  
  Proposed fix: thay khẳng định rằng đã xác định chính xác các đầu ra có sẵn vào đầu mỗi quý bằng phần nêu các giới hạn xác thực, và hiệu chỉnh các số liệu mô tả và biểu đồ năm 2026: ở quý cuối, các khoản chi tiêu được tính đến ngày 11 tháng 12 nhưng khoảng thời gian dùng để quy đổi tỷ lệ theo năm chỉ tính đến ngày 6 tháng 12.
- **F51** (major, segment 305): “Mỗi nguồn đã đọc nay cũng nêu…” makes the cited sources themselves appear to discuss this study’s results. It is this page’s discussion of each source that now explains the relationship.  
  Proposed fix: Phần trình bày về từng nguồn đã đọc nay cũng nêu rõ kết quả của nghiên cứu này liên hệ thế nào với công trình đó (kiểm tra phát hành 29, hiển thị trên chỉ mục nghiên cứu).

## Could not verify

- The intended page version and block date cannot be resolved from the English alone: segment 3 displays version 2.2 while segment 225 says 2.3; segment 181 dates block 979,718 to December 9 while segments 215 and 289 give December 11 for the data endpoint.
- The wording in English segment 193 appears to reverse the direction of the change from the bin-start proxy to exact quarter-start membership described in segments 199–200 and 274. The Vietnamese follows the wording of segment 193; the intended direction in that sentence needs author confirmation.
- English segment 305 describes alternatives as already run and recorded, then includes ones never tested. The supplied text does not resolve the scope of that qualification.
- The rendered charts and linked materials were not supplied; the review covers the captions, chart descriptions and markup provided.
