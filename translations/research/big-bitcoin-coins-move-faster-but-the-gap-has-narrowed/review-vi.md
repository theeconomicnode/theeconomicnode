# Translation review: /vi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a4d493e4bd7d98f66eb3e04bb1d6655d730c9bc1854c95d34363cfed76b2ce87`; 53358 tokens in, 14548 out; about $0.13.

## Verdict

Only after the fixes below. The title and several chart texts obscure whether the study measured how often bitcoin moved or how much people spent. The technical sections also need corrections to the turnover calculation, the interpretation of the 2020–22 bounds, and the wording of several result labels and disclosures.

## Findings

- **F1** (critical, segment 1): “Coin bitcoin lớn chi nhiều hơn” makes the coins do the spending and reads as spending a larger amount, not moving more often.  
  Proposed fix: Coin bitcoin lớn được chi tiêu (di chuyển) thường xuyên hơn, nhưng chênh lệch đã thu hẹp
- **F2** (critical, segment 2): “Coin lớn nhanh hơn nhiều năm 2014–2025” does not say what happened more often and can be read as a claim about movement speed. The question also blurs “predict” into “cho biết.”  
  Proposed fix: Trên Bitcoin, kích thước của một coin (một phần bitcoin riêng lẻ) có giúp dự đoán tần suất coin đó di chuyển không? Trong giai đoạn 2014–2025, các coin lớn luân chuyển thường xuyên hơn nhiều, nhưng chênh lệch đã giảm từ khoảng 54 lần xuống còn 6,5 lần trong giai đoạn 2023–25.
- **F3** (critical, segment 4): “Được chi tiêu nhiều hơn” can mean a larger amount was spent, rather than a higher frequency. “Khoảng cách” does not identify the difference being compared.  
  Proposed fix: Coin bitcoin lớn được chi tiêu (di chuyển) thường xuyên hơn, nhưng chênh lệch đã thu hẹp
- **F4** (major, segment 11): In this standalone finding, “các coin lớn của Bitcoin được chi tiêu” leaves readers to decide whether “coin” means a separate piece of bitcoin or a currency, and whether “chi tiêu” means a payment.  
  Proposed fix: <b>Gần đây chênh lệch đã thu hẹp, nhưng trong mười hai năm, các coin bitcoin lớn (những phần bitcoin riêng lẻ có kích thước lớn) được chi tiêu, tức được di chuyển, thường xuyên hơn các coin nhỏ, tính trên cùng một lượng bitcoin.</b>
- **F5** (critical, segment 14): “Tính theo từng bitcoin” can suggest that individual bitcoins were tracked or counted one by one. The 39-fold comparison is between equal amounts of bitcoin in the two size groups.  
  Proposed fix: <b>Các coin bitcoin lớn được chi tiêu thường xuyên hơn nhiều.</b> Một coin là một phần bitcoin riêng lẻ chưa được chi tiêu, tức chưa được di chuyển. Tính trên cùng một lượng bitcoin, các coin lớn nhất được chi tiêu với tần suất gấp 39 lần các coin nhỏ nhất.
- **F6** (critical, segment 16): “Tính theo từng bitcoin” can make the 18 annual turns sound like observed movements of individual bitcoins rather than a rate normalized by the amount in the group.  
  Proposed fix: Các coin bitcoin lớn hiện ít luân chuyển hơn. Tính đến đầu tháng 12 năm 2026, lượng bitcoin được chi tiêu từ nhóm này, quy đổi theo năm, bằng khoảng 18 lần lượng bitcoin có trong nhóm, tương tự những năm gần đây.
- **F7** (critical, segment 18): “Điều đó không cho chúng ta biết gì về những người nắm giữ” reads as an absolute claim that nothing at all is learned about holders. The English previews which things the result does not tell us.  
  Proposed fix: Phần dưới giải thích chênh lệch đã thu hẹp từ cả hai đầu như thế nào (<a href="#gap-two-ways">hai cách đo chênh lệch</a>) và những điều kết quả đó không cho biết về người nắm giữ.
- **F8** (major, segment 22): “Người nắm giữ lớn” does not say that these holders own a large amount of bitcoin. “Không giữ nguyên” can mean merely that the pattern changes a little, rather than that it may not hold in the next period.  
  Proposed fix: Khi thấy hoạt động của Bitcoin được mô tả theo kích thước coin, hãy nhớ hai điều. Việc các coin lớn di chuyển không đồng nghĩa với việc những người nắm giữ nhiều bitcoin đang chi tiêu. Một quy luật quan sát được trong giai đoạn này có thể không còn đúng trong giai đoạn kế tiếp. Kết quả này không cho biết bất kỳ người nắm giữ cụ thể nào đã làm gì.
- **F9** (critical, segment 24): “Được chi tiêu nhiều hơn” leaves the chart title open to a comparison of amounts spent. The finding is about frequency.  
  Proposed fix: Các coin bitcoin lớn được chi tiêu thường xuyên hơn các coin nhỏ, nhưng chênh lệch đã thu hẹp
- **F10** (critical, segment 25): “Số lần các coin lớn nhất được chi tiêu thường xuyên hơn” can mean a count of occasions, not a multiplier comparing frequencies. The standalone subtitle also does not identify the coins as bitcoin.  
  Proposed fix: Ước tính từ tám nhóm kích thước: tần suất chi tiêu của các coin bitcoin lớn nhất gấp bao nhiêu lần tần suất của các coin nhỏ nhất
- **F11** (major, segment 26): “Chênh lệch theo đường khớp” is opaque in standalone alt text, and “các năm 2020–22 phụ thuộc” makes the years themselves, rather than the estimate for those years, depend on the method.  
  Proposed fix: Hai cột so sánh tần suất chi tiêu của các coin bitcoin lớn nhất với các coin nhỏ nhất. Ước tính bằng đường thẳng dựa trên tám nhóm kích thước, tần suất của nhóm lớn nhất gấp khoảng 54 lần trong 2014–19 và 6,5 lần trong 2023–25. Kết quả cho 2020–22 thay đổi tùy cách đo chênh lệch.
- **F12** (major, segment 29): “Chênh lệch theo đường khớp” is opaque in standalone alt text, and “các năm 2020–22 phụ thuộc” makes the years themselves, rather than the estimate for those years, depend on the method.  
  Proposed fix: Hai cột so sánh tần suất chi tiêu của các coin bitcoin lớn nhất với các coin nhỏ nhất. Ước tính bằng đường thẳng dựa trên tám nhóm kích thước, tần suất của nhóm lớn nhất gấp khoảng 54 lần trong 2014–19 và 6,5 lần trong 2023–25. Kết quả cho 2020–22 thay đổi tùy cách đo chênh lệch.
- **F13** (critical, segment 35): “Số lần thường xuyên hơn” does not clearly identify the table value as a ratio of frequencies. “Lượng có trong nhóm” does not specify that the normalization is by the amount of bitcoin.  
  Proposed fix: Tỷ số tần suất chi tiêu giữa nhóm coin lớn nhất và nhỏ nhất, ước tính bằng đường thẳng (tính trên cùng một lượng bitcoin)
- **F14** (critical, segment 38): “Các cỡ coin xích lại gần nhau” reads as a change in coin sizes. What converged was their spending rates.  
  Proposed fix: Sau năm 2022, tần suất chi tiêu của các nhóm kích thước coin xích lại gần nhau, không chỉ ở nhóm lớn nhất. Khi so sánh 2014–19 với 2023–25, có thể thấy ba thay đổi.
- **F15** (critical, segment 40): “Các coin nhỏ nhất tăng tốc” suggests that the coins moved faster, rather than that their spending rate increased. The annual unit should apply explicitly to both ends of the comparison.  
  Proposed fix: Tần suất chi tiêu của các coin nhỏ nhất tăng từ chưa đến một lần mỗi năm lên khoảng hai lần mỗi năm.
- **F16** (critical, segment 41): “Các coin lớn nhất cũng chậm lại” and “các coin … đi từ” obscure that 44, 74 and 17 are annual rates for the size group, not speeds or counts for individual coins.  
  Proposed fix: Tần suất chi tiêu của nhóm coin lớn nhất cũng giảm. Với nhóm coin từ 100 bitcoin trở lên, tần suất này là 44 lần mỗi năm trong 2014–19, 74 lần mỗi năm trong 2020–22, rồi giảm xuống 17 lần mỗi năm.
- **F17** (critical, segment 42): “Tốc độ của từng cỡ nói chung” can mean how fast individual coins travel. This sentence is specifically distinguishing aggregate rates from counts of individual-coin movements.  
  Proposed fix: Đây là tần suất chi tiêu tính chung cho từng nhóm kích thước, không phải số lần di chuyển của một coin riêng lẻ.
- **F18** (major, segment 45): “2026 đến ngày 8 tháng 12 là 18,0” leaves the unit implicit in standalone alt text, and “để riêng 2026 cho đến cuối công việc của mình” does not plainly disclose that it was the 2026 data that were held back.  
  Proposed fix: Biểu đồ so sánh tần suất chi tiêu hằng năm của các coin lớn nhất trên Bitcoin (từ 100 bitcoin trở lên), tính trên cùng một lượng bitcoin. Số liệu năm 2026 đến ngày 8 tháng 12, quy đổi theo năm, là 18,0 lần, gần với 16,8 lần trong 2023–25. Chúng tôi giữ riêng dữ liệu năm 2026 cho đến giai đoạn cuối của nghiên cứu.
- **F19** (critical, segment 47): “Tính theo cả năm” can be read as using a full year of observations. The observations stop on December 8 and are converted to an annual rate.  
  Proposed fix: Số liệu năm 2026 đến ngày 8 tháng 12, quy đổi theo năm; chưa được xem trước khi kiểm định.
- **F20** (major, segment 48): “2026 đến ngày 8 tháng 12 là 18,0” leaves the unit implicit in standalone alt text, and “để riêng 2026 cho đến cuối công việc của mình” does not plainly disclose that it was the 2026 data that were held back.  
  Proposed fix: Biểu đồ so sánh tần suất chi tiêu hằng năm của các coin lớn nhất trên Bitcoin (từ 100 bitcoin trở lên), tính trên cùng một lượng bitcoin. Số liệu năm 2026 đến ngày 8 tháng 12, quy đổi theo năm, là 18,0 lần, gần với 16,8 lần trong 2023–25. Chúng tôi giữ riêng dữ liệu năm 2026 cho đến giai đoạn cuối của nghiên cứu.
- **F21** (critical, segment 50): “Tính theo cả năm” can imply full-year observations, rather than annualization of data through December 8.  
  Proposed fix: Số liệu năm 2026 đến ngày 8 tháng 12, quy đổi theo năm.
- **F22** (critical, segment 51): “Tốc độ hằng năm” is not clearly a spending frequency, and “tính theo cả năm” can imply that the hollow dot includes the rest of December.  
  Proposed fix: <b>Cách đọc:</b> điểm cuối của mỗi đường cho biết tần suất chi tiêu hằng năm của nhóm coin từ 100 BTC trở lên trong một giai đoạn. Chấm rỗng biểu thị số liệu năm 2026 đến ngày 8 tháng 12, quy đổi theo năm. Mức 18,0 lần mỗi năm gần với mức 16,8 của 2023–25 và thấp hơn nhiều so với mức 74,4 của 2020–22.
- **F23** (major, segment 54): “Tính theo lượng nắm giữ” can suggest a denominator based on what holders own. The denominator is the amount of bitcoin in the size group.  
  Proposed fix: Số lần mỗi năm các coin từ 100 BTC trở lên được chi tiêu, tính trên mỗi bitcoin có trong nhóm
- **F24** (critical, segment 55): “Tính theo cả năm” can imply that the table incorporates observations for the entire year.  
  Proposed fix: 2026 đến ngày 8 tháng 12 (quy đổi theo năm)
- **F25** (critical, segment 67): “Ai nắm giữ một nhóm kích thước hay vì sao nó di chuyển” makes the size group itself the thing someone holds and the thing that moves. The limitation concerns ownership and movement of the coins in that group.  
  Proposed fix: Chúng tôi không thể nói ai nắm giữ các coin trong từng nhóm kích thước hay vì sao các coin đó di chuyển, và chúng tôi không cố xác định danh tính của bất kỳ ai.
- **F26** (critical, segment 74): “Các coin nhỏ nhất tăng tốc” can turn the research question into one about speed of movement instead of an increase in how often the coins were spent.  
  Proposed fix: Sau năm 2022, các coin nhỏ nhất được chi tiêu thường xuyên hơn là do điều kiện về phí cho phép chúng di chuyển, hay do cách chúng được tạo ra?
- **F27** (critical, segment 87): “Mọi bản sửa đổi sẽ được công bố” puts the revision disclosure in the future without explicitly preserving the hypothetical “Any revision would be published.”  
  Proposed fix: Nếu có sửa đổi, chúng tôi sẽ công bố một phiên bản mới có ghi ngày và vẫn giữ lại phiên bản này.
- **F28** (critical, segment 103): “Lượng tồn … là tổng tích lũy các đầu ra … trừ đi các đầu ra” can be read as defining stock only by counting outputs. The definition covers both the number of coins and their value in sats; the turnover formula here uses the latter.  
  Proposed fix: Lượng tồn của mỗi nhóm, tính theo số đầu ra và theo giá trị bằng sats, là tổng cộng dồn phần được tạo ra trừ phần đã được chi tiêu kể từ khối khởi nguyên.
- **F29** (critical, segment 103): “E mũ 7 × độ dốc” can be read as e raised to 7 and then multiplied by the slope. The whole product belongs in the exponent.  
  Proposed fix: exp(7 × độ dốc của ln vòng quay qua b1–b8)
- **F30** (critical, segment 103): “Phần của đà tăng 2014–19” locates the rise within 2014–19. The qualification concerns the rise from the 2014–19 level to the 2020–22 level.  
  Proposed fix: Điều này đặt giới hạn cho mức giảm của vòng quay trong 2020–22, chứ không đặt giới hạn cho phần mức tăng so với 2014–19 do các coin đó gây ra.
- **F31** (major, segment 105): “Đầu ra scan-2” can be mistaken for a transaction-output label. The disclosure concerns when the results from the second scan were opened.  
  Proposed fix: P09 được đóng băng trước khi mở kết quả của lần quét thứ hai.
- **F32** (major, segment 105): “Kiểm tra đặt trước … xác nhận trên dữ liệu để riêng” departs from the two fixed method labels used to distinguish the evidentiary status of H1 and H2 from that of H4.  
  Proposed fix: H1 và H2 là các phép kiểm tra định trước trên dữ liệu đã khám phá, không phải xác nhận bằng dữ liệu giữ lại
- **F33** (critical, segment 105): “Dự đoán về tờ tiền giấy … dấu ngược nhau” can mean that the test predicted something about banknotes and that the two results differed in sign from each other. Both results had signs opposite to their respective predictions for Bitcoin, which were based on banknotes.  
  Proposed fix: P09 (dự đoán dựa trên tiền giấy không được ủng hộ; dấu của các kết quả ngược với dấu dự đoán)
- **F34** (critical, segment 106): “Chưa giải quyết được” replaces the fixed statistical outcome label “chưa xác định” and can suggest a failed attempt to resolve the issue.  
  Proposed fix: Cách chúng tôi dùng từ: “được ủng hộ”, “chưa xác định” và “không được ủng hộ” là các loại kết quả mà mỗi giao thức đặt ra trước lần chạy.
- **F35** (critical, segment 107): “Mỗi giả thuyết” restricts the statement about pre-set thresholds to the nine hypotheses, leaving out the secondary check just introduced.  
  Proposed fix: Mỗi giả thuyết và phép kiểm tra thứ cấp đều được đánh giá theo ngưỡng riêng, định trước.
- **F36** (critical, segment 123): “54% giá trị 100+ BTC được chi tiêu” can make 100+ BTC look like the total amount spent rather than the threshold for the size group.  
  Proposed fix: Các coin có kích thước từ 10.000 BTC trở lên khi được tạo ra chiếm 54% lượng bitcoin được chi tiêu từ nhóm coin từ 100 BTC trở lên trong 2020–22
- **F37** (critical, segment 123): “Phần của đà tăng 2014–19” places the rise inside 2014–19. The result does not bound the coins’ contribution to the rise above the 2014–19 level.  
  Proposed fix: (giới hạn mức giảm của vòng quay trong 2020–22, chứ không giới hạn phần mức tăng so với 2014–19 do các coin đó gây ra)
- **F38** (critical, segment 127): “Giá đóng cửa trung bình hằng ngày của mỗi năm” can be read as an average calculated each day. The dollar equivalents use one average per year, calculated from that year’s daily closes.  
  Proposed fix: Tính theo trung bình các mức giá đóng cửa hằng ngày trong từng năm, 1.000–10.000 sats trị giá khoảng nửa xu đến năm xu vào năm 2014 và khoảng $1 đến $10 vào năm 2025.
- **F39** (critical, segment 129): “Tăng tỷ lệ của các coin được chi tiêu lại nhanh” can mean that the share of such coins increases. The effect is on measured turnover, and the sentence concerns coins created and spent within the same day.  
  Proposed fix: Các coin được tạo ra và chi tiêu trong cùng một ngày làm tăng lượng bitcoin được chi tiêu nhưng không được tính vào lượng tồn cuối ngày. Điều này làm tăng vòng quay đo được đối với các coin được chi tiêu nhanh sau khi tạo.
- **F40** (major, segment 131): The first use of “coinbase” is unglossed. A reader can mistake it for the company name and misunderstand which transactions are included.  
  Proposed fix: từ bất kỳ giao dịch nào, kể cả giao dịch coinbase (giao dịch ghi nhận phần thưởng khối)
- **F41** (major, segment 143): “Mỗi nhóm nắm giữ bao nhiêu bitcoin” makes the size group a holder. The calculation measures bitcoin contained in the coins in each group.  
  Proposed fix: Do đó, bằng cách cộng lượng bitcoin trong mọi coin được tạo ra và trừ đi lượng bitcoin trong mọi coin đã được chi tiêu kể từ khối đầu tiên, chúng tôi biết có bao nhiêu bitcoin trong các coin của mỗi nhóm vào từng ngày.
- **F42** (critical, segment 144): “Nhóm đã chi tiêu mười lần lượng bitcoin trung bình mà nó có” assigns spending to the size group. It should state a ratio between bitcoin spent from the group and bitcoin present in it.  
  Proposed fix: Vòng quay bằng 10 nghĩa là lượng bitcoin được chi tiêu từ nhóm trong một năm bằng mười lần lượng bitcoin trung bình có trong nhóm.
- **F43** (major, segment 171): “Các coin lớn và nhỏ nằm gần nhau hơn nhiều” leaves a standalone reader guessing whether coin sizes, positions or spending rates are closer.  
  Proposed fix: Biểu đồ chấm so sánh số lần chi tiêu mỗi năm của tám nhóm kích thước coin bitcoin trong ba giai đoạn; trong 2023–25, tần suất chi tiêu của nhóm coin lớn và nhóm coin nhỏ gần nhau hơn nhiều.
- **F44** (major, segment 181): “Các coin lớn và nhỏ nằm gần nhau hơn nhiều” leaves a standalone reader guessing whether coin sizes, positions or spending rates are closer.  
  Proposed fix: Biểu đồ chấm so sánh số lần chi tiêu mỗi năm của tám nhóm kích thước coin bitcoin trong ba giai đoạn; trong 2023–25, tần suất chi tiêu của nhóm coin lớn và nhóm coin nhỏ gần nhau hơn nhiều.
- **F45** (major, segment 202): “Giá trị nắm giữ” can suggest market value or holders’ balances. The table measures how often the amount of bitcoin in each group was turned over.  
  Proposed fix: Số lần mỗi năm lượng bitcoin có trong các coin của từng nhóm kích thước được chi tiêu.
- **F46** (major, segment 205): “Tỷ số khớp” does not explain the relationship between the ratio and the fitted line, and “số nhóm từ 1 đến 8” can mean the number of groups rather than their indices.  
  Proposed fix: Thống kê được kiểm định là tỷ số giữa hai đầu của đường thẳng ước tính từ ln vòng quay của cả tám nhóm, được đánh số từ 1 đến 8.
- **F47** (major, segment 211): “Tỷ số khớp” does not identify the table column as an estimate from a fitted line, in contrast to the direct ratio in the preceding column.  
  Proposed fix: Tỷ số ước tính bằng đường thẳng (dựa trên cả tám nhóm; dùng để kiểm định)
- **F48** (critical, segment 231): “Phép kiểm tra thứ cấp chưa giải quyết được” changes the named outcome “unresolved” to an undefined description of a check that could not be resolved.  
  Proposed fix: Áp dụng quy tắc ra quyết định đã ghi: H3 không được ủng hộ; kết quả của phép kiểm tra thứ cấp là “chưa xác định”.
- **F49** (major, segment 232): “Kiểm tra sau khi chạy các cận” attaches “các cận” to “chạy,” as though the bounds were run. The bounds were checked after the test was run.  
  Proposed fix: <b>Kiểm tra các cận sau khi chạy phép kiểm định (rà soát bên ngoài):</b>
- **F50** (critical, segment 235): “Chưa giải quyết được” is not the fixed outcome label “chưa xác định.”  
  Proposed fix: <b>Phép kiểm tra thứ cấp — kết quả chưa xác định:</b>
- **F51** (critical, segment 239): “Lượng phát hành tại khối 979.414” can mean issuance at that specific block. The check uses all bitcoin issued up to that block.  
  Proposed fix: T0: lượng tồn dựng lại phải nằm trong khoảng 99,9% đến 100% tổng lượng bitcoin đã phát hành tính đến khối 979.414
- **F52** (major, segment 273): “Các coin nhỏ nhất … tăng tốc” and “các coin lớn nhất … giảm” leave it unclear what changed. These are changes in annual spending rates, not in movement speed or coin size.  
  Proposed fix: Tần suất chi tiêu của nhóm coin nhỏ nhất, từ 1.000 đến 10.000 sats, tăng từ chưa đến một lần mỗi năm lên khoảng hai lần mỗi năm. Với nhóm coin lớn nhất, từ 100 BTC trở lên, tần suất này là 44 lần mỗi năm trong 2014–19, 74 lần mỗi năm trong 2020–22, rồi giảm xuống 17 lần mỗi năm.
- **F53** (major, segment 276): “Một input và một hoặc hai output” leaves the transaction output untranslated, even though the distinction between inputs and outputs defines this tested transaction class.  
  Proposed fix: giao dịch gửi đơn giản có một đầu vào, tức là có một đầu vào và một hoặc hai đầu ra (output)
- **F54** (critical, segment 289): “Độ dốc vẫn còn sau kiểm tra cấu trúc” suggests a fitted slope that persisted after the check took place. The outcome says the association between size and age at spending persists after adjustment for transaction construction.  
  Proposed fix: Loại kết quả được cố định từ trước: <b>mối liên hệ giữa kích thước coin và tuổi khi được chi tiêu vẫn còn sau khi điều chỉnh theo cấu trúc giao dịch</b>.
- **F55** (critical, segment 296): “Điều nó sẽ làm thay đổi” makes the effects of the proposed explanations sound like future outcomes. “Would” makes them conditional.  
  Proposed fix: Điều gì sẽ thay đổi nếu cách giải thích này đúng?
- **F56** (major, segment 302): “Chi tiêu của các coin lớn nhất” can make the coins the spenders rather than identifying the source of the bitcoin being moved.  
  Proposed fix: Lượng bitcoin được chi tiêu từ các coin lớn nhất
- **F57** (major, segment 305): “Chi tiêu của các coin nhỏ nhất” can make the coins the spenders rather than identifying the source of the bitcoin being moved.  
  Proposed fix: Lượng bitcoin được chi tiêu từ các coin nhỏ nhất
- **F58** (major, segment 309): “Làm dịch chuyển các khoản giữa các nhóm bitcoin cố định” can imply that a price change moves existing coins between groups. The thresholds in bitcoin stay fixed; what changes is which group a given dollar amount corresponds to.  
  Proposed fix: Biến động giá làm thay đổi nhóm tương ứng với cùng một số tiền tính bằng đô la, dù các ngưỡng tính bằng bitcoin vẫn cố định
- **F59** (critical, segment 316): “Nó cũng giới hạn mức độ mà đỉnh … dựa vào” says the study itself limits the coins’ contribution. The study estimates a bound on that contribution.  
  Proposed fix: Nghiên cứu cũng đặt ra một giới hạn bằng số cho mức độ đóng góp của các coin lớn nhất vào đỉnh 2020–22.
- **F60** (major, segment 317): “Các coin được gửi lại” can mean coins sent back to the previous sender. The cited rule concerns onward movement within about an hour, not the direction of the transfer.  
  Proposed fix: và xếp các coin được chuyển đi tiếp trong vòng khoảng một giờ vào loại luân chuyển nội bộ.
- **F61** (critical, segment 322): “Hầu hết các năm” can mean almost all years. The English says “most,” and the chart’s stated result is 8 of 12.  
  Proposed fix: Các ô của nhóm coin lớn nhất (từ 100 bitcoin trở lên) có màu đậm nhất trong đa số các năm; tần suất đạt đỉnh 106,8 lần mỗi năm vào năm 2022.
- **F62** (critical, segment 331): “Tính theo cả năm” can imply full-year data rather than an annual rate based on the partial year.  
  Proposed fix: *Số liệu năm 2026 đến ngày 8 tháng 12, quy đổi theo năm.
- **F63** (critical, segment 332): “Hầu hết các năm” can mean almost all years. The English says “most,” and the chart’s stated result is 8 of 12.  
  Proposed fix: Các ô của nhóm coin lớn nhất (từ 100 bitcoin trở lên) có màu đậm nhất trong đa số các năm; tần suất đạt đỉnh 106,8 lần mỗi năm vào năm 2022.
- **F64** (critical, segment 341): “Tính theo cả năm” can imply full-year data rather than an annual rate based on the partial year.  
  Proposed fix: *Số liệu năm 2026 đến ngày 8 tháng 12, quy đổi theo năm.
- **F65** (major, segment 342): “Đọc dọc theo một hàng” can send readers in the wrong direction. The comparison between sizes is horizontal; the comparison over time is vertical.  
  Proposed fix: Đọc ngang một hàng để so sánh các kích thước trong cùng một năm; đọc từ trên xuống trong một cột để theo dõi một kích thước qua các năm.
- **F66** (critical, segment 342): “Được tính theo cả năm” leaves the status of the 2026 row ambiguous: the rate is annualized, not measured over all of 2026.  
  Proposed fix: Hàng 2026 dùng dữ liệu đến ngày 8 tháng 12 và biểu thị tần suất quy đổi theo năm.
- **F67** (major, segment 354): “Giá trị nắm giữ” can suggest market value or holders’ balances rather than the amount of bitcoin present in the group.  
  Proposed fix: Số lần mỗi năm lượng bitcoin có trong các coin của từng nhóm kích thước được chi tiêu.
- **F68** (critical, segment 360): “Tất cả những gì các coin lớn đã chi tiêu, tính theo coin” makes the coins do the spending and can suggest that the chart shows a share of the number of coins. It shows a share of the amount of bitcoin spent.  
  Proposed fix: Tỷ trọng lượng bitcoin từ các coin lớn nhất trong tổng lượng bitcoin được chi tiêu từ các coin lớn; số liệu về coin, không phải về con người
- **F69** (critical, segment 361): “Các coin rất lớn tạo ra hơn một nửa tổng lượng chi tiêu” suggests the coins generated spending. The chart shows what share of the bitcoin spent from large coins came from the very largest coins.  
  Proposed fix: Ba cột so sánh ba giai đoạn: trong 2020–22, hơn một nửa lượng bitcoin được chi tiêu từ các coin lớn đến từ các coin lớn nhất; tỷ trọng này thấp hơn nhiều trong hai giai đoạn còn lại. Số liệu phản ánh coin, không phải con người.
- **F70** (critical, segment 366): “Các coin rất lớn tạo ra hơn một nửa tổng lượng chi tiêu” suggests the coins generated spending. The chart shows what share of the bitcoin spent from large coins came from the very largest coins.  
  Proposed fix: Ba cột so sánh ba giai đoạn: trong 2020–22, hơn một nửa lượng bitcoin được chi tiêu từ các coin lớn đến từ các coin lớn nhất; tỷ trọng này thấp hơn nhiều trong hai giai đoạn còn lại. Số liệu phản ánh coin, không phải con người.
- **F71** (major, segment 380): “Lượng bitcoin chúng nắm giữ” and “lượng nắm giữ của chính chúng” treat the coins themselves as holders. The exclusion applies to the bitcoin contained in those coins as well as the bitcoin spent from them.  
  Proposed fix: Loại khỏi phép tính cả lượng bitcoin được chi tiêu từ các coin này lẫn lượng bitcoin có trong chúng. […] Khi các coin mới tạo được chi tiêu chỉ sau vài giờ, rất khó xác định lượng bitcoin có trong nhóm này dựa trên các bản ghi theo tuần và theo tháng.
- **F72** (major, segment 404): “Chênh lệch khớp” is not a clear standalone chart label for the fitted comparison between the largest and smallest sizes.  
  Proposed fix: Chênh lệch tần suất chi tiêu giữa các coin bitcoin lớn nhất và nhỏ nhất, ước tính bằng đường thẳng: 54, 38, rồi 6,5 lần.
- **F73** (major, segment 405): “Các cỡ di chuyển giống nhau hơn” suggests that sizes move, or that the manner of movement is becoming similar. The lines compare spending frequencies.  
  Proposed fix: Các đường xích lại gần nhau nghĩa là tần suất chi tiêu của các nhóm kích thước trở nên gần nhau hơn.
- **F74** (major, segment 416): “Giá trị nắm giữ” can suggest market value or holders’ balances rather than the amount of bitcoin present in the group.  
  Proposed fix: Số lần mỗi năm lượng bitcoin có trong các coin của từng nhóm kích thước được chi tiêu.
- **F75** (major, segment 418): “Lượng chúng nắm giữ” makes the smallest coins holders, and “các kích thước giữa có tuổi” assigns the measured age to the sizes rather than to the coins.  
  Proposed fix: Tần suất chi tiêu của nhóm coin nhỏ nhất tăng vì lượng bitcoin được chi tiêu từ nhóm tăng nhanh hơn lượng bitcoin có trong nhóm. Các coin cũng có tuổi cao hơn khi được chi tiêu: trong 2023–25, các coin thuộc những nhóm kích thước trung bình đã tồn tại trung bình từ 39 đến 45 ngày khi được chi tiêu, so với từ 10 đến 25 ngày trong 2014–19.
- **F76** (major, segment 422): “Cỡ đó thay đổi nhiều” and “các cỡ nằm gần nhau” can be read as changes in coin sizes. The distances between dots represent differences in spending frequency.  
  Proposed fix: Các chấm cách xa nhau nghĩa là tần suất chi tiêu của nhóm kích thước đó thay đổi nhiều. Mỗi bước trên thang đo là một phép nhân: 1, 3, 10, 30, 100. Trong 2023–25 (các chấm đậm), tần suất chi tiêu của các nhóm kích thước gần nhau hơn nhiều so với trước.
- **F77** (critical, segment 423): “2026 giống 2023–25, không giống 2020–22” drops the qualification in “looks like” and may imply equivalence, which the note says was not tested. “Tính theo cả năm” also leaves the annualization unclear.  
  Proposed fix: <b>Số liệu năm 2026 có vẻ gần với 2023–25, không gần với 2020–22.</b> […] Chấm rỗng biểu thị số liệu năm 2026 đến ngày 8 tháng 12, quy đổi theo năm. Chúng tôi chưa xem số liệu năm 2026 khi ấn định phép kiểm định.
- **F78** (critical, segment 428): “Ngay sau khi được tạo ra” says the coins were spent immediately after creation. The English says “soon after,” without claiming immediacy.  
  Proposed fix: Giai đoạn có tần suất chi tiêu cao nhất của nhóm coin lớn nhất bao gồm một đợt các coin rất lớn được chi tiêu không lâu sau khi được tạo ra.
- **F79** (critical, segment 429): “Nó cũng giới hạn mức độ mà đỉnh … dựa vào” says the study itself limits the coins’ contribution, rather than estimating a bound on that contribution.  
  Proposed fix: Nghiên cứu cũng đặt ra một giới hạn bằng số cho mức độ đóng góp của các coin lớn nhất vào đỉnh 2020–22.
- **F80** (critical, segment 461): “Độ dốc vẫn còn sau kiểm tra cấu trúc” labels the result as a slope persisting after the check. What persists is the size–age association after adjustment for transaction construction.  
  Proposed fix: Đã xong (ngày 12 tháng 12 năm 2026): mối liên hệ giữa kích thước coin và tuổi khi được chi tiêu vẫn còn sau khi điều chỉnh theo cấu trúc giao dịch
- **F81** (critical, segment 471): “Chưa giải quyết được” does not preserve the fixed outcome label “chưa xác định.”  
  Proposed fix: Đã xong (ngày 12 tháng 12 năm 2026, sau lần chạy): H3 không được ủng hộ; kết quả của phép kiểm tra thứ cấp là “chưa xác định”

## Could not verify

- The exact Vietnamese headings and measure names on linked pages not included in the segment list.
- From segment 232 alone, whether “outside review” credits an external reviewer or means the check was outside the scope of a review. The proposed fix leaves that parenthetical unchanged.
