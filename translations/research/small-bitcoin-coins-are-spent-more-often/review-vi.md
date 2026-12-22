# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bd9e944a9df93c580f34096cb3b5b7e9322db9ef6dc3961e1ab653db8c8c6111`; 47999 tokens in, 13124 out; about $0.11.

## Verdict

Only after the fixes below. Several summaries and chart labels blur the distinction between how often coins were spent and how much bitcoin was spent. The technical results also need corrections to what was compared with zero, what the reference periods were, and which spends the loader error affected.

## Findings

- **F1** (major, segment 1): Read on its own, “Bitcoin được chi tiêu” suggests purchases rather than the movements counted by the study.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?
- **F2** (critical, segment 2): “Các coin nhỏ được chi tiêu nhiều hơn” can mean that a larger amount was spent, rather than that coins were spent more often. The standalone description also leaves “coin nhỏ” and “tuổi” unexplained.  
  Proposed fix: Gần đây, các coin có giá trị nhỏ (mỗi coin là một phần bitcoin riêng biệt) được chi tiêu, tức được chuyển đi, thường xuyên hơn các coin cùng độ tuổi trong giai đoạn 2013–16. Tổng lượng bitcoin được chi tiêu lại ít hơn; chưa xác định được độ tuổi của các coin giải thích được bao nhiêu phần của mức giảm.
- **F3** (major, segment 4): As a headline, “Bitcoin được chi tiêu” can be read as a question about purchases rather than recorded bitcoin movements.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?
- **F4** (major, segment 5): “Có thể bạn đã gặp” weakens “probably” to a possibility. “Mọi lần chi tiêu của mọi coin” also makes the coins sound like the spenders and leaves the first body use of “coin” unexplained.  
  Proposed fix: Có lẽ bạn đã gặp nhận định này dưới dạng nào đó: không ai còn chi tiêu bitcoin nữa, nó chỉ nằm yên. Với Bitcoin, bạn có thể kiểm tra một phần nhận định đó, vì mọi lần một coin (một phần bitcoin riêng biệt) được chi tiêu, tức được chuyển đi, đều được ghi công khai, dù không phải lần nào cũng là một khoản thanh toán.
- **F5** (major, segment 9): The standalone finding uses “các coin bitcoin nhỏ” and “được chi tiêu” without making clear that it counts individual pieces of bitcoin being moved, not small purchases.  
  Proposed fix: <b>Gần đây, các coin có giá trị nhỏ (mỗi coin là một phần bitcoin riêng biệt) được chi tiêu, tức được chuyển đi, thường xuyên hơn các coin cùng độ tuổi trong giai đoạn 2013–16, dù tổng lượng bitcoin được chi tiêu lại ít hơn; nguyên nhân vẫn chưa xác định được.</b>
- **F6** (critical, segment 12): “Được chi tiêu nhiều hơn” blurs the frequency finding into an amount claim, precisely where the sentence contrasts that finding with a lower total amount.  
  Proposed fix: Gần đây, các coin có giá trị nhỏ (mỗi coin là một phần bitcoin riêng biệt) được chi tiêu, tức được chuyển đi, thường xuyên hơn các coin cùng độ tuổi trong giai đoạn 2013–16, dù tổng lượng bitcoin được chi tiêu lại ít hơn; nguyên nhân vẫn chưa xác định được.
- **F7** (critical, segment 13): “Gần đây nó tương đương khoảng hai phần ba lượng đó” can make the recent figure sound like two thirds of the bitcoin that existed in 2016–17, rather than two thirds of the stock in the recent period.  
  Proposed fix: Trong giai đoạn 2016–17, lượng bitcoin được chi tiêu trong một năm từng tương đương gần như toàn bộ lượng bitcoin đã có sẵn khi đó; gần đây, mức này tương đương khoảng hai phần ba lượng bitcoin đã có sẵn trong giai đoạn gần đây.
- **F8** (major, segment 21): “Chưa xác định được là phần lớn” can be read as saying age was found not to explain most of the slowdown. The source leaves that question open.  
  Proposed fix: Với lượng bitcoin đã có sẵn, độ tuổi của các coin giải thích một phần mức chậm lại, nhưng chưa xác định được liệu đó có phải là phần lớn hay không. Kết quả này không cho biết bất kỳ người nắm giữ nào làm gì.
- **F9** (major, segment 22): “Ngày càng nhiều tiền” suggests a continuing trend, while the example only assumes a larger share in old savings. “Toàn bộ số tiền sẽ di chuyển chậm lại” can also imply that every part slows, although the wallet cash is explicitly unchanged.  
  Proposed fix: Nếu tỷ trọng tiền nằm trong các khoản tiết kiệm lâu năm tăng lên, tiền của bạn xét chung sẽ luân chuyển chậm lại, ngay cả khi bạn vẫn tiêu tiền mặt trong ví y như trước.
- **F10** (critical, segment 23): “Được chi tiêu nhiều hơn” can refer to the amount spent, but the chart compares spending frequency. “Coin nhỏ” also leaves the standalone chart title without an explicit Bitcoin subject.  
  Proposed fix: Coin bitcoin hai năm tuổi có giá trị nhỏ được chi tiêu thường xuyên hơn so với giai đoạn 2013–16
- **F11** (major, segment 24): “Theo kích cỡ coin” reads as physical size and does not tell a standalone reader that the groups are based on how much bitcoin each coin contains.  
  Proposed fix: Theo lượng bitcoin trong mỗi coin: các coin được chi tiêu (tức được chuyển đi) thường xuyên hơn bao nhiêu so với giai đoạn 2013–16
- **F12** (major, segment 25): “Các coin ... nằm trên mức không” puts the coins themselves above zero, rather than the difference in annual spending frequency. The standalone alt text also leaves the unit of “+0,18” implicit.  
  Proposed fix: Biểu đồ đường từ 2014 đến 2026 cho thấy chênh lệch về số lần chi tiêu (tức chuyển đi) mỗi năm trên mỗi coin so với các coin cùng độ tuổi trong giai đoạn 2013–16, theo lượng bitcoin trong mỗi coin. Chênh lệch ở nhóm dưới 0,01 bitcoin lớn hơn 0 từ năm 2018, ở mức khoảng +0,18 lần mỗi năm trên mỗi coin trong giai đoạn 2023–25; ở các nhóm có giá trị lớn hơn, chênh lệch vẫn gần hoặc dưới 0.
- **F13** (major, segment 30): “Các coin ... nằm trên mức không” puts the coins themselves above zero, rather than the difference in annual spending frequency. The standalone alt text also leaves the unit of “+0,18” implicit.  
  Proposed fix: Biểu đồ đường từ 2014 đến 2026 cho thấy chênh lệch về số lần chi tiêu (tức chuyển đi) mỗi năm trên mỗi coin so với các coin cùng độ tuổi trong giai đoạn 2013–16, theo lượng bitcoin trong mỗi coin. Chênh lệch ở nhóm dưới 0,01 bitcoin lớn hơn 0 từ năm 2018, ở mức khoảng +0,18 lần mỗi năm trên mỗi coin trong giai đoạn 2023–25; ở các nhóm có giá trị lớn hơn, chênh lệch vẫn gần hoặc dưới 0.
- **F14** (major, segment 47): “Ở những năm trước gần đây” can attach “gần đây” to when the bitcoin was created instead of when it was spent. “Năm 2016–17” also names a two-year period as a single year.  
  Proposed fix: Gần đây, bitcoin đã được tạo ra từ các năm trước được chi tiêu ít thường xuyên hơn so với giai đoạn 2016–17
- **F15** (major, segment 49): In standalone alt text, “100 bitcoin hiện có” can be read as today's stock, and “được chi tiêu” as payment volume. Each figure is an amount moved relative to the stock in the period being described.  
  Proposed fix: Biểu đồ đường từ 2012 đến 2026 cho thấy mức giảm: cứ 100 bitcoin đã có sẵn, lượng được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) trong một năm là gần 100 bitcoin trong giai đoạn 2016–17 và khoảng 67 bitcoin trong giai đoạn 2023–25. Việc các coin có độ tuổi cao hơn giải thích một phần mức giảm. Chỉ tính các coin.
- **F16** (major, segment 53): “Các năm được phép kiểm tra đem ra so sánh” can be parsed as years the test was permitted to compare, rather than the years it actually compared.  
  Proposed fix: Vùng tô bóng: các năm được so sánh trong phép kiểm tra.
- **F17** (major, segment 54): In standalone alt text, “100 bitcoin hiện có” can be read as today's stock, and “được chi tiêu” as payment volume. Each figure is an amount moved relative to the stock in the period being described.  
  Proposed fix: Biểu đồ đường từ 2012 đến 2026 cho thấy mức giảm: cứ 100 bitcoin đã có sẵn, lượng được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) trong một năm là gần 100 bitcoin trong giai đoạn 2016–17 và khoảng 67 bitcoin trong giai đoạn 2023–25. Việc các coin có độ tuổi cao hơn giải thích một phần mức giảm. Chỉ tính các coin.
- **F18** (major, segment 70): “Đưa vào thói quen của giai đoạn ấy” does not say what incorporates the habits. “Cần xem ... và một giai đoạn sau” also leaves unclear that distinguishing the explanations requires examining data from a later period.  
  Proposed fix: Đối với mức chậm lại, các coin bị mất vẫn tăng tuổi mà không cần ai quyết định giữ chúng, còn việc lấy 2013–16 làm mốc cũng đưa những thói quen của giai đoạn đó vào phép so sánh. Để phân biệt các khả năng này, cần xem coin nhỏ được chi tiêu trong những loại giao dịch nào, đồng thời xem xét dữ liệu của một giai đoạn sau chưa được dùng ở đây. Vì vậy câu hỏi còn bỏ ngỏ là ai đã di chuyển các coin, và vì sao.
- **F19** (major, segment 73): “Tách việc các coin được chi tiêu thường xuyên đến mức nào thay đổi khỏi việc...” obscures the key distinction between a change in spending frequency at a given age and a change in the age of the stock.  
  Proposed fix: Cách so sánh này tách sự thay đổi về tần suất chi tiêu ở cùng độ tuổi khỏi sự thay đổi do các coin có độ tuổi cao hơn.
- **F20** (major, segment 78): “Chuỗi” first appears without the required explanation, so readers may miss that the limitation is specifically about what Bitcoin's public record can show.  
  Proposed fix: Một coin được chuyển giữa các ví của cùng một chủ sở hữu bắt đầu lại từ tuổi 0, và chuỗi (sổ ghi công khai của Bitcoin) không cho biết bất kỳ ai đã nắm giữ bitcoin trong bao lâu.
- **F21** (major, segment 83): “Những loại giao dịch nào chi tiêu các coin nhỏ” makes the transaction types sound like spenders. The question is which kinds of transactions the coin movements occur in.  
  Proposed fix: Coin nhỏ được chi tiêu thường xuyên hơn trước trong những loại giao dịch nào, và điều kiện về phí có thay đổi khi các coin đó được chuyển đi không?
- **F22** (major, segment 84): “Việc chi tiêu có dịch chuyển trong năm đầu đời” can be read as movement of the coins, rather than a shift in when they were spent during their first year.  
  Proposed fix: Trong năm đầu tiên kể từ khi một coin được tạo ra, việc chi tiêu có chuyển từ những tuần đầu sang những tháng sau không?
- **F23** (major, segment 85): “Tức dữ liệu chưa ai xem” sounds like existing data that no one has inspected, rather than a future period that no one has yet observed.  
  Proposed fix: Nếu kiểm tra bằng dữ liệu của nửa đầu năm 2027, một giai đoạn chưa ai quan sát được, liệu việc các coin có độ tuổi cao hơn có giải thích được ít nhất một nửa mức chậm lại không?
- **F24** (major, segment 94): “Xác định thời điểm tạo ra coin trong phạm vi khoảng một tuần” can describe a one-week observation window. The week refers to the precision of the creation dates.  
  Proposed fix: Lần chạy đầu tiên chỉ ước lượng thời điểm tạo ra từng coin, với độ chính xác cỡ một tuần.
- **F25** (major, segment 98): “Các ngưỡng chúng phải vượt qua” makes the tests themselves sound like what had to clear the thresholds. “Mọi bản sửa đổi sau này sẽ” also leaves the conditional publication promise less explicit.  
  Proposed fix: Các phép kiểm tra, các ngưỡng mà kết quả từng phép kiểm tra phải vượt qua và các giai đoạn dùng để so sánh đều được ấn định trước lần chạy đầu tiên và không thay đổi. Cách xác định thời điểm tạo ra coin và thời điểm chạy thì khác với kế hoạch; bản ghi hiệu chỉnh nêu rõ những điểm khác đó. Nếu có sửa đổi sau này, chúng tôi sẽ công bố một phiên bản mới có ghi ngày và giữ lại phiên bản này.
- **F26** (major, segment 101): “Nghiên cứu đó đo mỗi kích cỡ coin di chuyển bao nhiêu” says that sizes move rather than that the study measures movements of coins grouped by size.  
  Proposed fix: Nghiên cứu đó đo mức độ di chuyển của các coin trong từng nhóm giá trị; nghiên cứu này tách ảnh hưởng của độ tuổi của các coin đã có sẵn khỏi mức chi tiêu ở từng độ tuổi, và thấy rằng các coin có giá trị nhỏ được chi tiêu thường xuyên hơn khi so sánh ở cùng độ tuổi.
- **F27** (major, segment 105): “Các kích cỡ coin nhỏ nhất di chuyển” makes sizes the things that move, and “mức độ tuổi của chúng dự đoán” obscures the expected frequency based on age.  
  Proposed fix: Việc coin thuộc các nhóm có giá trị nhỏ nhất di chuyển nhiều hơn sau năm 2022 có phải là cùng một thay đổi với việc các coin nhỏ được chi tiêu thường xuyên hơn mức dự đoán dựa trên độ tuổi của chúng không?
- **F28** (major, segment 118): The first use of “sats” is unexplained. In the same segment, “F cuối ÷ đầu” can mean values at endpoints rather than the ratio of the two study periods.  
  Proposed fix: Use “cho các đầu ra từ 1.000 sats trở lên (một sat là một phần trong một trăm triệu phần bằng nhau của một bitcoin)” at first use, and “H2: F của giai đoạn muộn ÷ F của giai đoạn sớm” for the ratio.
- **F29** (critical, segment 120): “Các đầu ra lớn hơn không thể phân biệt với không” compares the outputs themselves with zero. It is the difference in spending frequency for the larger-output groups that was not distinguishable from zero. “Khoảng ước lượng trải qua ngưỡng 25%” also obscures that the interval extends to both sides of the threshold.  
  Proposed fix: Use “ở các nhóm đầu ra có giá trị lớn hơn, chênh lệch về tần suất chi tiêu không thể phân biệt được với 0” and “vận tốc theo cơ cấu cố định thấp hơn khoảng 18%, với khoảng ước lượng bao gồm các mức giảm cả dưới lẫn trên ngưỡng 25%”.
- **F30** (major, segment 121): “Phần dư là thực tế trừ đi riêng việc già đi” reads as subtracting aging itself rather than subtracting the rate predicted by the aging-only comparison.  
  Proposed fix: “Phần dư” là mức thực tế trừ đi mức dự đoán khi chỉ tính sự thay đổi về cơ cấu độ tuổi.
- **F31** (major, segment 125): “Thời gian tiêu đề khối” does not clearly identify the timestamps in block headers. “Các đầu ra trước còn thiếu” can also be read as arbitrary older outputs rather than the previous outputs referenced by transactions.  
  Proposed fix: Ranh giới quý được xác định từ dấu thời gian trong phần đầu khối; các dấu thời gian này không phải lúc nào cũng tăng theo chiều cao khối. Những đầu ra trước đó được giao dịch tham chiếu nhưng không tìm thấy thì bị bỏ qua thay vì được tính.
- **F32** (major, segment 150): “Mỗi đầu ra ... được tách chính xác” leaves it unclear whether the output or its 1,000-block bin is split at quarter boundaries.  
  Proposed fix: Mỗi đầu ra được ghi lại theo nhóm 1.000 khối mà nó được tạo ra trong đó, theo giá trị của nó và theo quý mà nó được chi tiêu. Các nhóm 1.000 khối được tách chính xác tại mỗi mốc bắt đầu quý theo lịch.
- **F33** (critical, segment 187): “Mức chậm lại trông lớn hơn và rõ ràng hơn là do coin già đi: khoảng ba phần tư” leaves “khoảng ba phần tư” open to being read as the size of the slowdown rather than the share attributed to older coins.  
  Proposed fix: Điều đó khiến mức chậm lại có vẻ lớn hơn, đồng thời khiến vai trò của các coin có độ tuổi cao hơn có vẻ rõ ràng hơn: chúng dường như giải thích khoảng ba phần tư mức chậm lại.
- **F34** (critical, segment 188): “Đã được chi tiêu từ năm 2009” means ‘spent since 2009’, expanding an error that concerned spends made in 2009 only. “Các tổng ban đầu” can also be mistaken for the initial run's totals rather than starting-stock totals.  
  Proposed fix: Các coin đã được chi tiêu trong năm 2009 chưa bao giờ được loại khỏi các tổng lượng tồn đầu kỳ.
- **F35** (major, segment 194): “Chi tiêu ít đi, hay coin già đi?” can read as a general question about purchases, with no explicit Bitcoin subject in the heading.  
  Proposed fix: Lượng bitcoin được chi tiêu giảm, hay các coin bitcoin có độ tuổi cao hơn?
- **F36** (major, segment 198): “Các coin nhỏ” leaves the heading dependent on surrounding text to identify Bitcoin and to explain that ‘small’ refers to the amount in a coin.  
  Proposed fix: Coin bitcoin có giá trị nhỏ được chi tiêu thường xuyên hơn trước
- **F37** (major, segment 204): “Chưa được chi tiêu từ bốn năm trở lên” can be read as no purchases for four years. The standalone chart title is about bitcoin in individual coins that have not moved over that period.  
  Proposed fix: Tỷ trọng bitcoin trong các coin chưa được chuyển đi suốt ít nhất bốn năm đã tăng
- **F38** (major, segment 206): “Các coin chưa được chi tiêu” in standalone alt text leaves unexplained whether this is a record of payments or of coin movements.  
  Proposed fix: Biểu đồ dải xếp lớp từ 2012 đến 2026. Tỷ trọng bitcoin nằm trong các coin chưa được chuyển đi suốt ít nhất bốn năm tăng từ 21% năm 2016 lên 39% năm 2025. Biểu đồ tính các coin, không phải người.
- **F39** (major, segment 214): “Các coin chưa được chi tiêu” in standalone alt text leaves unexplained whether this is a record of payments or of coin movements.  
  Proposed fix: Biểu đồ dải xếp lớp từ 2012 đến 2026. Tỷ trọng bitcoin nằm trong các coin chưa được chuyển đi suốt ít nhất bốn năm tăng từ 21% năm 2016 lên 39% năm 2025. Biểu đồ tính các coin, không phải người.
- **F40** (major, segment 239): “Mức giảm trong chi tiêu” can be read as a drop in general spending or in the number of spends. The standalone chart title concerns the amount of bitcoin moved.  
  Proposed fix: Các coin bitcoin có độ tuổi cao hơn có thể giải thích 37% đến 60% mức giảm của lượng bitcoin được chuyển đi
- **F41** (major, segment 240): “Tỷ phần mức giảm” does not identify what fell, and “coin” gives a standalone reader no explicit Bitcoin subject.  
  Proposed fix: Tỷ phần mức giảm của lượng bitcoin được chuyển đi mà độ tuổi cao hơn của các coin có thể giải thích, theo 27 cách nhóm
- **F42** (major, segment 246): “Ba giai đoạn xuất phát” can be mistaken for three early comparison windows. The dots vary the reference period used to estimate spending rates by age.  
  Proposed fix: Các chấm: ba giai đoạn tham chiếu. Vùng tô bóng: khoảng ước lượng 95% cho cách nhóm theo độ tuổi chính.
- **F43** (major, segment 252): “Ba giai đoạn xuất phát” can be mistaken for three early comparison windows rather than the three reference periods.  
  Proposed fix: Các chấm: ba giai đoạn tham chiếu. Vùng tô bóng: khoảng ước lượng 95% cho cách nhóm theo độ tuổi chính.
- **F44** (major, segment 253): “Ba giai đoạn xuất phát khác nhau” misidentifies the reference periods varied in the chart as possible starting windows for the main comparison.  
  Proposed fix: Mỗi chấm là một lần chạy (ba giai đoạn tham chiếu khác nhau và ba ngưỡng giá trị tối thiểu cho mỗi coin; thay đổi ngưỡng tối thiểu hầu như không làm thay đổi kết quả).
- **F45** (major, segment 266): “Coin cũ” can suggest obsolete or previously used coins, rather than coins that have existed longer. The heading also omits Bitcoin and leaves “nhiều hơn” open to being read as a larger absolute amount.  
  Proposed fix: Tỷ lệ bitcoin được chi tiêu từ các coin lâu năm cao hơn trước
- **F46** (major, segment 268): “Trong nhiều năm nay được chi tiêu” allows “nay” to attach to the years without spending instead of to recent spending. “Ít hơn bitcoin mới” also leaves unclear that the comparison is between rates.  
  Proposed fix: Tỷ lệ chi tiêu của bitcoin chưa được chuyển đi suốt nhiều năm đã tăng, nhưng vẫn thấp hơn tỷ lệ của bitcoin mới
- **F47** (major, segment 269): “Các coin đã chờ” suggests the coins actively waited. The group is defined only by elapsed time without a recorded spend.  
  Proposed fix: Tỷ lệ bitcoin được chi tiêu trong một năm, tính trên lượng bitcoin trong các coin chưa được chuyển đi suốt từ bốn đến tám năm
- **F48** (major, segment 270): “Các coin đã chưa được chi tiêu” uses conflicting time markers and obscures the horizontal variable: how long the coins had gone without being moved. The standalone alt text also does not name Bitcoin.  
  Proposed fix: Biểu đồ đường so sánh ba giai đoạn, cho thấy tỷ lệ bitcoin được chi tiêu trong một năm theo thời gian các coin chưa được chuyển đi. Mỗi vạch lưới ứng với giá trị gấp mười lần vạch liền dưới. Với các coin chưa được chuyển đi suốt từ bốn đến tám năm, tỷ lệ này là khoảng 2% mỗi năm trong giai đoạn 2013–16 và 22% trong giai đoạn 2022–25.
- **F49** (major, segment 278): “Các coin đã chưa được chi tiêu” obscures the time spent unmoved, and the standalone alt text does not name Bitcoin.  
  Proposed fix: Biểu đồ đường so sánh ba giai đoạn, cho thấy tỷ lệ bitcoin được chi tiêu trong một năm theo thời gian các coin chưa được chuyển đi. Mỗi vạch lưới ứng với giá trị gấp mười lần vạch liền dưới. Với các coin chưa được chuyển đi suốt từ bốn đến tám năm, tỷ lệ này là khoảng 2% mỗi năm trong giai đoạn 2013–16 và 22% trong giai đoạn 2022–25.
- **F50** (critical, segment 296): “Giá trị nắm giữ” suggests that the denominator measures people's holdings. It is the value in the existing coins of each age group.  
  Proposed fix: Giá trị được chi tiêu mỗi năm chia cho tổng giá trị trong các coin đã có sẵn, tính riêng cho từng nhóm độ tuổi.
- **F51** (critical, segment 299): The repeated chart heading says “được chi tiêu nhiều hơn,” which can mean a larger amount even though the comparison is about frequency.  
  Proposed fix: <b>Coin bitcoin hai năm tuổi có giá trị nhỏ được chi tiêu thường xuyên hơn so với giai đoạn 2013–16.</b>
- **F52** (critical, segment 300): “Ở những năm trước gần đây” obscures when the spending happened. “Riêng các coin già hơn sẽ giải thích” reads as a future assertion rather than an estimate under the chart's stated assumption.  
  Proposed fix: <b>Gần đây, bitcoin đã được tạo ra từ các năm trước được chi tiêu ít thường xuyên hơn so với giai đoạn 2016–17.</b> Nếu các coin ở từng độ tuổi vẫn được chi tiêu thường xuyên như trong giai đoạn 2013–16, thì riêng sự thay đổi về cơ cấu độ tuổi sẽ giải thích khoảng một nửa mức giảm (khoảng từ 39% đến 96%).
- **F53** (major, segment 307): “Chưa xác định được là phần lớn” can imply age has been ruled out as the main explanation. “Không nói gì về việc một người nắm giữ cụ thể nào đang làm” also leaves the limitation about individual behavior unclear.  
  Proposed fix: Đối với lượng bitcoin đã có sẵn, độ tuổi của các coin giải thích một phần mức chậm lại, nhưng chưa xác định được liệu đó có phải là phần lớn hay không. Kết quả này không cho biết bất kỳ người nắm giữ cụ thể nào làm gì và không phải là quan điểm về bitcoin như một khoản đầu tư.
- **F54** (major, segment 348): “Chỉ ở dạng hẹp hơn” can suggest a shorter or differently formatted version. The review verdict concerns the scope of what can be published.  
  Proposed fix: Đã xong (ngày 13 tháng 12 năm 2026): “chỉ khi thu hẹp phạm vi”, 17 phát hiện trong đợt rà soát; các phản hồi đã được công bố

## Could not verify

- The official Vietnamese heading for “What survives the alternatives” in segment 182 is not included, so its cross-reference could not be checked against the heading it names.
- The chart title cited in segment 234 (“Older coins explain part of the slowdown”) does not appear as a title in the supplied segments. The exact Vietnamese cross-reference could not be verified.
- Segment 135 leaves the direction of the comparison unclear: its opening describes using bin starts instead of exact quarter starts, while the correction history describes the move from 0.74 to 0.54 when switching in the opposite direction. The translation follows the source wording.
- The value paired with “Blocks read” in segment 321 is not supplied, so it is not possible to verify whether the translation's “Số khối đã đọc” correctly labels a count rather than a range.
