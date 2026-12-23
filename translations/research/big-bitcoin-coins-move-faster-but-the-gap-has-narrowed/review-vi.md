# Translation review: /vi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `6df6235b758dd2fd0b8ed6960d5bc3fa82141b95a3e85bd9dbf1e4c2f307d1c3`; 53720 tokens in, 15415 out; about $0.26.

## Verdict

Only after the fixes below. The headline can be read as saying that large coins were spent less often recently, rather than that the gap between large and small coins narrowed. Several chart texts also risk confusing bitcoin moved with purchases, coin counts, or the movement of individual coins. The methods text needs targeted fixes to preserve what was measured, what was held back, and what the tests did not establish.

## Findings

- **F1** (critical, segment 1): “Chi tiêu nhiều hơn, gần đây ít hơn” can refer to a greater amount spent or a recent fall in large-coin activity. The English compares frequencies and says the difference narrowed.  
  Proposed fix: 2014–25: Coin chứa nhiều bitcoin được chi tiêu (di chuyển) thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp
- **F2** (critical, segment 2): “Được chi tiêu nhiều lần hơn” drops the strength of “far faster” and reads as a count of spending events rather than a comparison of turnover rates.  
  Proposed fix: Trên Bitcoin, lượng bitcoin trong một coin (một phần bitcoin riêng lẻ) có giúp dự đoán tần suất coin đó di chuyển không? Trong giai đoạn 2014–2025, các coin lớn di chuyển thường xuyên hơn nhiều so với các coin nhỏ, nhưng tỷ số tần suất đã giảm từ khoảng 54 lần xuống 6,5 lần trong 2023–25.
- **F3** (critical, segment 4): “Được chi tiêu nhiều hơn, nhưng gần đây ít hơn” leaves both the frequency comparison and the narrowing ambiguous. The heading also omits bitcoin when naming coins.  
  Proposed fix: 2014–25: Coin chứa nhiều bitcoin được chi tiêu (di chuyển) thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp
- **F4** (major, segment 6): In “chưa được di chuyển, không nhất thiết để trả cho ai,” the payment qualification sits inside the explanation of “not yet moved.” It is unclear that the qualification applies to what counts as spending.  
  Proposed fix: Một coin là một phần bitcoin riêng lẻ chưa được chi tiêu: một giao dịch tạo ra nó và một giao dịch sau đó sử dụng hết phần bitcoin đó. Ở đây, “chi tiêu” nghĩa là di chuyển bitcoin, không nhất thiết là trả cho ai.
- **F5** (major, segment 11): On its own, “các coin lớn của Bitcoin được chi tiêu” can read as a claim about purchases involving a class of cryptocurrency. The standalone finding should make clear what coin size and spending mean.  
  Proposed fix: <b>Gần đây, chênh lệch đã thu hẹp, nhưng xét cả mười hai năm, với cùng một lượng bitcoin, các coin chứa nhiều bitcoin được chi tiêu (tức được di chuyển) thường xuyên hơn các coin chứa ít bitcoin.</b>
- **F6** (major, segment 24): In the standalone chart title, “được chi tiêu” can mean used for purchases, and “coin bitcoin lớn” does not make clear what is large.  
  Proposed fix: Coin chứa nhiều bitcoin được chi tiêu (di chuyển) thường xuyên hơn, nhưng chênh lệch đã thu hẹp
- **F7** (major, segment 25): “Tần suất chi tiêu của các coin” reads like spending performed by coins; “ước tính qua tám cỡ” does not clearly say that all eight groups inform the estimate.  
  Proposed fix: Tần suất chi tiêu (di chuyển) của các coin bitcoin lớn nhất gấp bao nhiêu lần so với các coin nhỏ nhất, ước tính từ số liệu của cả tám nhóm
- **F8** (major, segment 26): “Chi tiêu coin” reads like expenditure, and “đường thẳng qua tám cỡ coin” can suggest that the line passes through all eight observed values rather than being fitted to them.  
  Proposed fix: Biểu đồ hai cột về tần suất chi tiêu (di chuyển) của coin trên Bitcoin. Từ số liệu của cả tám cỡ coin, biểu đồ ước tính tần suất của nhóm lớn nhất so với nhóm nhỏ nhất: khoảng 54 lần trong 2014–19 và 6,5 lần trong 2023–25. Kết quả cho 2020–22 phụ thuộc vào cách tính chênh lệch.
- **F9** (major, segment 29): “Chi tiêu coin” reads like expenditure, and “đường thẳng qua tám cỡ coin” can be mistaken for a line passing through all eight observed values.  
  Proposed fix: Biểu đồ hai cột về tần suất chi tiêu (di chuyển) của coin trên Bitcoin. Từ số liệu của cả tám cỡ coin, biểu đồ ước tính tần suất của nhóm lớn nhất so với nhóm nhỏ nhất: khoảng 54 lần trong 2014–19 và 6,5 lần trong 2023–25. Kết quả cho 2020–22 phụ thuộc vào cách tính chênh lệch.
- **F10** (major, segment 32): “Một đường thẳng qua cả tám cỡ” can imply that the straight line passes through every observed value. These are fitted estimates, not an exact line through the observations.  
  Proposed fix: Các tỷ số này được ước tính bằng cách khớp một đường thẳng với số liệu của cả tám cỡ coin, chứ không chỉ dựa vào hai cỡ ở hai đầu.
- **F11** (major, segment 43): In the standalone chart title, “được chi tiêu” can be read as purchases. The comparison is about recorded coin movement.  
  Proposed fix: Từ đầu năm 2026 đến ngày 8 tháng 12, các coin bitcoin lớn được chi tiêu (di chuyển) thường xuyên như trong những năm gần đây
- **F12** (major, segment 57): “2026 đến ngày 8 tháng 12 phù hợp với 2023–25” leaves the reader to compare dates rather than rates, and “mô hình này đã được duy trì” can suggest an actively maintained model rather than a pattern persisting.  
  Proposed fix: Với các coin từ 100 bitcoin trở lên, tần suất chi tiêu trong năm 2026 đến ngày 8 tháng 12 phù hợp với mức của giai đoạn 2023–25. Số liệu của một năm chưa kết thúc không đủ để cho thấy xu hướng này đã kéo dài.
- **F13** (critical, segment 59): “Các coin cỡ trung được giữ lại” suggests a deliberate decision to keep coins. The hypothesis is about more bitcoin being present in the stock of the middle groups, not about holders choosing to save.  
  Proposed fix: Hoặc lượng bitcoin nằm trong các coin cỡ trung chưa được di chuyển có thể đã tăng, dù tần suất chi tiêu của mọi người không thay đổi.
- **F14** (major, segment 60): “Phân tích ... thành” obscures the breakdown, and “ai đã làm điều nào trong hai điều đó” has no clear pair of actions in Vietnamese because one component is called “lượng bitcoin có trong nhóm.”  
  Proposed fix: Phần <a href="#alternatives">Phương pháp và kết quả đầy đủ</a> tách thay đổi của từng cỡ coin giữa 2016 và 2025 thành hai phần: thay đổi về lượng bitcoin được chi tiêu và thay đổi về lượng bitcoin có trong nhóm. Phép so sánh chỉ xét hai năm, nên không xác định được thay đổi xảy ra khi nào hay ai đã chi tiêu hoặc nắm giữ lượng bitcoin đó.
- **F15** (critical, segment 62): “Vào một ngày trung bình” can be read as using the stock on a selected typical day rather than the daily average. “Khoảng 45 mỗi năm” also leaves the multiplier without a unit in Vietnamese.  
  Proposed fix: Chúng tôi chia số đó cho lượng bitcoin trung bình mỗi ngày có trong các coin cỡ đó. Tính trung bình trong giai đoạn 2014 đến 2025, kết quả là khoảng 45 lần mỗi năm.
- **F16** (major, segment 76): The heading “Coin ở đây là gì?” uses an ambiguous loanword without naming bitcoin or identifying the kind of coin.  
  Proposed fix: Trong nghiên cứu này, một coin bitcoin là gì?
- **F17** (major, segment 77): “Đầu ra giao dịch chưa tiêu” uses colloquial “tiêu” in the technical definition. It can make an unspent output sound like money that has not been used for purchases.  
  Proposed fix: (Thuật ngữ kỹ thuật: “đầu ra (output) chưa được chi tiêu của một giao dịch”, tiếng Anh là “unspent transaction output”.)
- **F18** (critical, segment 79): “Năm 2026 chưa được xem” can mean that the 2026 data still have not been examined. The English says they had not been examined at the earlier point when the choices and rules were fixed.  
  Proposed fix: Khi đó, chúng tôi chưa xem dữ liệu năm 2026.
- **F19** (major, segment 82): “Có không quan trọng ... không?” obscures whether the question asks if these coins mattered or if they did not.  
  Proposed fix: Có phải các coin từ 10.000 BTC trở lên không quan trọng trong giai đoạn cao điểm 2020–22?
- **F20** (critical, segment 83): “Loại chúng ra sẽ làm giảm” uses an unmarked future construction for a counterfactual calculation. The condition needs to be explicit.  
  Proposed fix: Nhưng nếu loại các coin này khỏi phép tính, tần suất chi tiêu của nhóm đó sẽ giảm nhiều nhất 47%, chưa đạt ngưỡng một nửa mà chúng tôi đã đặt ra.
- **F21** (critical, segment 103): “Cả số đầu ra lẫn giá trị bằng sats” is added inside the stock definition immediately before the value-turnover formula. That addition leaves it unclear whether the formula's denominator uses output counts or value.  
  Proposed fix: Lượng tồn của mỗi nhóm là lượng được tạo ra cộng dồn trừ đi lượng đã được chi tiêu cộng dồn, tính từ khối khởi nguyên. Vòng quay giá trị = 365,25 × số sats được chi tiêu trong một giai đoạn ÷ tổng lượng tồn cuối ngày tính bằng sats trong giai đoạn đó.
- **F22** (critical, segment 103): “54% lượng chi tiêu của b8” does not identify the denominator as the value in bitcoin spent from b8. It can be mistaken for a share of spending events or outputs.  
  Proposed fix: H3 loại bỏ các coin có giá trị từ 10.000 BTC trở lên khi được tạo ra (chiếm 54% lượng bitcoin được chi tiêu từ nhóm b8 trong 2020–22, tuổi trung bình 0,7 ngày)
- **F23** (major, segment 113): “Cho thấy cần giới hạn phạm vi của nó” narrows “qualifies” to reducing the scope. Later evidence can also qualify how a finding is stated or under what conditions it holds.  
  Proposed fix: Trạng thái chỉ thay đổi khi bằng chứng sau này tái lập một phát hiện, cho thấy cần nêu phát hiện đó kèm điều kiện hoặc giới hạn, hoặc mâu thuẫn với phát hiện đó; báo cáo này không bao giờ được viết lại.
- **F24** (critical, segment 124): “Theo tốc độ hằng năm” is unclear about what was annualized. The 18.0 is the turnover rate from partial-year data expressed on a yearly basis, not a full-year observation.  
  Proposed fix: Vòng quay của nhóm 100+ BTC trong năm 2026 đến ngày 8 tháng 12, quy đổi theo năm, là 18,0, so với 74,4 (2020–22) và 16,8 (2023–25).
- **F25** (major, segment 137): “Theo một ngăn 1.000 khối” is an opaque literal rendering of “bin.” It does not clearly indicate the precision of the creation dates used for the bounds.  
  Proposed fix: Các cận cho các coin có giá trị từ 10.000 BTC trở lên khi được tạo ra lấy từ một lượt quét toàn chuỗi riêng (đến khối 979.718). Lượt quét này chỉ xác định coin được tạo trong khoảng 1.000 khối nào và được chi tiêu trong tháng nào.
- **F26** (major, segment 142): The heading uses bare “coin” and says “chi tiêu của từng cỡ,” which makes the size category sound like the spender and leaves the subject implicit.  
  Proposed fix: Cách chúng tôi đo tần suất chi tiêu (di chuyển) của các coin bitcoin theo cỡ
- **F27** (critical, segment 145): “Tiền mặt gợi ý rằng các coin lớn sẽ là những coin ít hoạt động” reads as a future prediction. “Would be” here is an expectation conditional on the analogy with cash.  
  Proposed fix: Phép so sánh với tiền mặt gợi ý rằng nếu Bitcoin cũng giống tiền mặt thì các coin lớn sẽ ít di chuyển hơn. Theo thước đo này, kết quả không như vậy.
- **F28** (major, segment 169): “Mức độ thường xuyên chi tiêu giữa các coin” can read as spending between coins. The standalone chart title compares the movement rates of two size groups.  
  Proposed fix: Đến 2023–25, chênh lệch về tần suất chi tiêu (di chuyển) giữa các nhóm coin bitcoin lớn và nhỏ đã thu hẹp
- **F29** (major, segment 170): “Với tám nhóm coin” does not clearly say that the chart gives a separate rate for each group; it could be read as a rate pooled over eight groups.  
  Proposed fix: Số lần bitcoin được chi tiêu (di chuyển) mỗi năm trong từng nhóm, từ nhóm coin nhỏ nhất đến nhóm lớn nhất trong tám nhóm
- **F30** (major, segment 171): “Mỗi cỡ trong tám cỡ coin bitcoin được chi tiêu” makes the size itself the object being spent and leaves the spending sense unclear in standalone alt text.  
  Proposed fix: Biểu đồ chấm so sánh tần suất chi tiêu (di chuyển) hằng năm của tám nhóm coin bitcoin trong ba giai đoạn. Trong 2023–25, tần suất của các nhóm coin lớn và nhỏ gần nhau hơn nhiều.
- **F31** (major, segment 181): “Mỗi cỡ trong tám cỡ coin bitcoin được chi tiêu” makes size the object being spent rather than identifying a movement rate for each group.  
  Proposed fix: Biểu đồ chấm so sánh tần suất chi tiêu (di chuyển) hằng năm của tám nhóm coin bitcoin trong ba giai đoạn. Trong 2023–25, tần suất của các nhóm coin lớn và nhỏ gần nhau hơn nhiều.
- **F32** (critical, segment 202): “Số lần mỗi năm lượng bitcoin có trong các coin ... được chi tiêu” can be read as tracking how often the same bitcoin was spent. The label is a turnover rate relative to the group's stock.  
  Proposed fix: Lượng bitcoin được chi tiêu mỗi năm từ từng nhóm coin, tính theo số lần so với lượng bitcoin có trong nhóm.
- **F33** (critical, segment 205): “Đọc từ dưới lên trên” can mean reading from a low plotted value to a high one. The fitted ratio compares the estimated turnover of size group 8 with size group 1.  
  Proposed fix: Thống kê dùng để kiểm định là tỷ số vòng quay ước tính của nhóm lớn nhất so với nhóm nhỏ nhất. Hai giá trị được suy ra từ đường thẳng khớp với ln vòng quay của tám nhóm, đánh số từ 1 đến 8.
- **F34** (major, segment 212): “Khoảng này chỉ được đặt” can imply that the interval itself was fixed in advance, rather than saying which statistic has a reported interval. “Đầu ra” also obscures that the next sentence refers to the frozen test result.  
  Proposed fix: Chỉ thống kê dùng để kiểm định mới có khoảng ước tính: tỷ số theo đường khớp lớn nhất chia cho tỷ số theo đường khớp nhỏ nhất là 8,3 (khoảng 95% từ 5,9 đến 11,3). Kết quả đã đóng băng không có khoảng ước tính cho tỷ số của riêng từng giai đoạn.
- **F35** (critical, segment 230): “Chi tiêu của các coin ... là chính xác theo tháng” does not clearly say what is known exactly. It is the monthly amount of bitcoin spent from these coins, not their monthly stock or the timing of each spend.  
  Proposed fix: Lượng bitcoin được chi tiêu từ các coin có giá trị từ 10.000 BTC trở lên khi được tạo ra được xác định chính xác theo tháng; lượng tồn của chúng chỉ được xác định trong phạm vi các cận.
- **F36** (major, segment 239): “Dự đoán về tờ tiền giấy” says the prediction was about banknotes. It was a prediction about Bitcoin based on the banknote comparison.  
  Proposed fix: Trái với dự đoán dựa trên phép so sánh với tiền giấy.
- **F37** (major, segment 289): “Độ dốc vẫn còn sau kiểm tra cấu trúc” suggests that a fitted slope survived a generic structural check. The named result concerns the relationship between coin size and age at spending after adjustment for transaction mix.  
  Proposed fix: Loại kết quả được xác định trước: <b>Mối liên hệ giữa cỡ coin và tuổi khi được chi tiêu vẫn còn sau khi điều chỉnh theo cơ cấu các loại giao dịch</b>.
- **F38** (critical, segment 291): “Các coin cỡ trung được giữ lại” suggests deliberate retention. The proposed mechanism is an increase in the amount of bitcoin present in the middle groups, even if spending habits did not change.  
  Proposed fix: Hoặc lượng bitcoin nằm trong các coin cỡ trung chưa được di chuyển có thể đã tăng, dù tần suất chi tiêu của mọi người không thay đổi.
- **F39** (critical, segment 293): “Các cỡ trên cùng chủ yếu vì được chi tiêu ít hơn” can mean fewer spending events. The breakdown attributes most of the fall in turnover at the top to a lower amount of bitcoin spent, as distinct from a change in stock.  
  Proposed fix: Phép phân tích này giúp làm rõ phần nào: vòng quay của các nhóm cỡ trung giảm chủ yếu vì có nhiều bitcoin hơn trong các coin thuộc các nhóm đó; ở các nhóm cỡ lớn nhất, vòng quay giảm chủ yếu vì lượng bitcoin được chi tiêu từ các nhóm đó giảm.
- **F40** (major, segment 316): “Ước tính một giới hạn” recasts the study's result as an approximate threshold. The English says the study bounds the contribution to the 2020–22 peak level.  
  Proposed fix: Nghiên cứu cũng xác định được giới hạn về mức đóng góp của các coin lớn nhất vào mức vòng quay cao trong giai đoạn 2020–22.
- **F41** (major, segment 342): “Nhanh hơn gần cùng một bội số” is unclear about what the color scale multiplies. Each darker step represents roughly the same multiplicative increase in the rate.  
  Proposed fix: Mỗi bậc màu đậm hơn tương ứng với tần suất cao hơn theo một hệ số gần như không đổi.
- **F42** (critical, segment 354): “Số lần mỗi năm lượng bitcoin có trong các coin ... được chi tiêu” can suggest that the same coins were spent repeatedly. The label is for annual turnover relative to stock.  
  Proposed fix: Lượng bitcoin được chi tiêu mỗi năm từ từng nhóm coin, tính theo số lần so với lượng bitcoin có trong nhóm.
- **F43** (critical, segment 359): “Hơn một nửa lượng chi tiêu” does not identify what was halved. On a standalone chart, it can mean half the spending events or half the expenditure, rather than half the amount of bitcoin moved.  
  Proposed fix: Trong 2020–22, hơn một nửa lượng bitcoin được chi tiêu (di chuyển) từ các coin lớn đến từ nhóm coin lớn nhất
- **F44** (critical, segment 360): “Tính theo coin” can mean calculated by number of coins, conflicting with the bitcoin-amount share stated earlier in the same sentence. “Các coin rất lớn nhất” also obscures the numerator.  
  Proposed fix: Tỷ trọng lượng bitcoin được chi tiêu từ nhóm coin lớn nhất trong tổng lượng bitcoin được chi tiêu từ các coin lớn. Số liệu dựa trên các coin, không phải trên người nắm giữ.
- **F45** (critical, segment 374): “Phần chi tiêu” leaves the table's denominator ambiguous between spending-event count and amount of bitcoin spent.  
  Proposed fix: Tỷ trọng lượng bitcoin từ các coin 10.000+ BTC trong tổng lượng bitcoin được chi tiêu từ các coin 100+ BTC
- **F46** (major, segment 380): “Tốc độ chi tiêu” can mean how quickly a transfer happens. The bound is on annual spending frequency relative to the group's stock, not on transfer speed.  
  Proposed fix: Khi đó, tần suất chi tiêu tính trên lượng bitcoin có trong nhóm coin từ 100 BTC trở lên trong 2020–22 giảm nhiều nhất 47%, từ 74 xuống không thấp hơn 39.
- **F47** (critical, segment 383): “44 lần mỗi năm, rồi 17 lần” can be read as contrasting an annual rate with a total count. Both numbers are annual rates.  
  Proposed fix: Trên Bitcoin, tần suất chi tiêu (di chuyển) của coin lớn giảm từ 44 xuống 17 lần mỗi năm
- **F48** (critical, segment 385): “Các đường hội tụ trong 2023–25” can imply that the rates meet. The chart shows the lines drawing closer, not the disappearance of the gap.  
  Proposed fix: Các đường xích lại gần nhau trong 2023–25.
- **F49** (critical, segment 395): “Các đường hội tụ trong 2023–25” can imply equal rates by that period. The lines draw closer but remain apart.  
  Proposed fix: Các đường xích lại gần nhau trong 2023–25.
- **F50** (major, segment 405): “Mỗi bậc trên thang đo là một phép nhân” does not tell readers how to read the scale. The values increase by multiplication rather than by adding a fixed amount.  
  Proposed fix: Các mốc trên thang đo tăng theo bội số, không tăng thêm một lượng cố định.
- **F51** (critical, segment 416): “Số lần mỗi năm lượng bitcoin có trong các coin ... được chi tiêu” can suggest that the chart counts repeat spends of the same bitcoin. It reports turnover normalized by each group's stock.  
  Proposed fix: Lượng bitcoin được chi tiêu mỗi năm từ từng nhóm coin, tính theo số lần so với lượng bitcoin có trong nhóm.
- **F52** (critical, segment 420): “Chưa trở lại giai đoạn hoạt động nhiều” suggests that a return is expected later and frames the comparison as a return to a period rather than to that period's activity level.  
  Proposed fix: Phép kiểm tra này dễ vượt qua: mức của 2023–25 vốn đã thấp hơn ngưỡng rất nhiều. Vì vậy, kết quả chỉ cho thấy tần suất tính theo năm của nhóm này không trở lại mức cao của giai đoạn 2020–22, chứ không kiểm định lại toàn bộ mối liên hệ giữa cỡ coin và vòng quay.
- **F53** (major, segment 422): “Khoảng cách theo kích thước” and “các cỡ nằm gần nhau” can be read as differences in the sizes themselves. It is the frequency of coin movement across sizes that converged. “Mỗi bước ... là một phép nhân” also obscures how the scale is read.  
  Proposed fix: <b>Chênh lệch về tần suất chi tiêu giữa các cỡ coin đã thu hẹp sau 2022.</b> Mỗi hàng là một cỡ coin; mỗi chấm cho thấy tần suất chi tiêu của cỡ đó trong một giai đoạn. Các chấm cách xa nhau nghĩa là tần suất của cỡ đó thay đổi nhiều. Các mốc trên thang đo tăng theo bội số: 1, 3, 10, 30, 100. Trong 2023–25 (các chấm đậm), tần suất của các cỡ coin gần nhau hơn nhiều so với trước.
- **F54** (critical, segment 425): “Một phân tích giả định một mối quan hệ cố định sẽ gây hiểu lầm” leaves the counterfactual as an unmarked future statement rather than explicitly conditioning the warning on the assumption.  
  Proposed fix: Nếu một phân tích giả định rằng mối liên hệ này cố định, phân tích đó sẽ gây hiểu lầm.
- **F55** (major, segment 426): “Kích thước của nó đến từ số tiền được gửi cộng với tiền thừa” reads as an arithmetic rule that every coin contains the sent amount plus change. The study describes sent amounts and change as separate amounts that can create coins.  
  Proposed fix: Một coin không phải là một tờ tiền: lượng bitcoin trong coin phụ thuộc vào số tiền mà giao dịch tạo ra cho phần gửi đi hoặc phần tiền thừa.
- **F56** (major, segment 429): “Ước tính một giới hạn” changes a bound on the contribution to the observed peak level into an approximate limit.  
  Proposed fix: Nghiên cứu cũng xác định được giới hạn về mức đóng góp của các coin lớn nhất vào mức vòng quay cao trong giai đoạn 2020–22.
- **F57** (critical, segment 459): In “H1 và H2 không được ủng hộ, theo hướng ngược lại,” the trailing phrase does not clearly say that the observed results went against the predictions. Evidence pointing in the opposite direction is more specific than lack of support.  
  Proposed fix: Đã xong (ngày 10 tháng 12 năm 2026): phép kiểm tra lượng tồn đạt yêu cầu; kết quả đi theo hướng ngược với dự đoán của cả H1 và H2, nên không ủng hộ giả thuyết nào trong hai giả thuyết này.
- **F58** (major, segment 461): “Độ dốc vẫn còn sau kiểm tra cấu trúc” sounds like a result about a fitted slope. The result is that the size–age relationship persisted after standardizing the mix of transaction kinds.  
  Proposed fix: Đã xong (ngày 12 tháng 12 năm 2026): mối liên hệ giữa cỡ coin và tuổi khi được chi tiêu vẫn còn sau khi điều chỉnh theo cơ cấu các loại giao dịch
- **F59** (major, segment 470): “Quy tắc quyết định bằng văn bản quyết định H3” obscures the disclosure: the written decision rule governs the verdict on H3, not the original machine-readable label.  
  Proposed fix: Kết luận đối với H3 căn cứ vào quy tắc ra quyết định đã được ghi thành văn bản.

## Could not verify

- Segment 90: the linked Vietnamese page was not supplied, so I could not check whether the bracketed translation matches its published title.
- Segment 276: the English punctuation does not make clear whether “simple one-input” is a separate category from “simple.” The protocol or category definitions would resolve this.
- Segment 456: the supplied text does not identify what “its batch” refers to.
