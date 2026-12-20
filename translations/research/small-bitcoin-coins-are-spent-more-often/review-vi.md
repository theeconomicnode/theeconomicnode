# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `ff8df91593738def7aa1c63866af652d676ec289bae36035c0ef463a83adc8f2`; 39207 tokens in, 10940 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between how often individual pieces of bitcoin are spent and how much bitcoin is spent overall. Several standalone texts also need clearer Vietnamese wording so readers can identify what was measured without the article beside them.

## Findings

- **F1** (critical, segment 1): “bitcoin nói chung ít hơn” drops the second finding’s verb and can mean there is less bitcoin. “Coin bitcoin nhỏ” and “di chuyển nhiều hơn” also leave the standalone title unclear about what is small and what happens more often.  
  Proposed fix: Các phần bitcoin có giá trị nhỏ được chuyển thường xuyên hơn; xét chung, bitcoin được chuyển ít hơn
- **F2** (critical, segment 2): “được chi tiêu nhiều hơn” can mean that a greater amount was spent, rather than that coins were spent more often. The description must distinguish those two measures on its own.  
  Proposed fix: Các phần bitcoin có giá trị nhỏ (dưới 0,01 BTC) được chi tiêu thường xuyên hơn các phần cùng độ tuổi trong giai đoạn 2013–16. Xét chung, tỷ lệ bitcoin được chi tiêu đã giảm; chưa rõ bao nhiêu phần của mức giảm là do các phần bitcoin hiện có có tuổi cao hơn.
- **F3** (major, segment 4): In the repeated headline, “Coin bitcoin nhỏ di chuyển nhiều hơn” does not make clear that “nhỏ” refers to the value of each piece and “nhiều hơn” to how often it moves.  
  Proposed fix: Các phần bitcoin có giá trị nhỏ được chuyển thường xuyên hơn; xét chung, bitcoin được chuyển ít hơn
- **F4** (major, segment 5): “Chuỗi cho thấy” introduces an unexplained “chain” in the opening, so a general reader may not recognize that the evidence comes from Bitcoin’s public record.  
  Proposed fix: Dữ liệu trên chuỗi khối (blockchain) của Bitcoin cho thấy hai xu hướng trái chiều.
- **F5** (major, segment 8): The standalone finding uses “coin bitcoin nhỏ” without making clear that it concerns separate pieces of bitcoin, not different cryptocurrencies. “Bao nhiêu phần trong đó” also leaves the reader to infer which of the two findings the qualification applies to.  
  Proposed fix: <b>Các phần bitcoin có giá trị nhỏ được chi tiêu thường xuyên hơn các phần cùng độ tuổi trước đây. Xét chung, tỷ lệ bitcoin được chi tiêu đã giảm, nhưng chưa rõ bao nhiêu phần của mức giảm là do các phần bitcoin hiện có có tuổi cao hơn.</b>
- **F6** (major, segment 11): The reusable bullet opens with “Coin nhỏ,” which can suggest small cryptocurrencies rather than pieces of bitcoin in a specified value range.  
  Proposed fix: <b>Các phần bitcoin có giá trị nhỏ được chi tiêu thường xuyên hơn:</b> trong giai đoạn 2023–25, các phần có giá trị từ 1.000 sats đến dưới 0,01 BTC được chi tiêu thường xuyên hơn các phần cùng độ tuổi trong giai đoạn 2013–16. Mức chênh lệch tương đương khoảng một lần chi tiêu thêm mỗi năm trên mỗi nhóm năm hoặc sáu phần bitcoin. Các phần có giá trị lớn hơn không cho thấy thay đổi rõ ràng. Kết quả này vượt qua phép kiểm tra chúng tôi đặt ra, nhưng chỉ vừa sát ngưỡng.
- **F7** (major, segment 12): “giảm từ khoảng bằng toàn bộ giá trị của chúng … xuống còn khoảng hai phần ba” leaves “two thirds” open to being read as a share of the earlier spending level. It is a share of the bitcoin in the existing coins, as is the earlier figure.  
  Proposed fix: <b>Xét chung, tỷ lệ bitcoin được chi tiêu đã giảm:</b> trong giai đoạn 2016–17, lượng bitcoin được chi tiêu mỗi năm từ các phần đã có sẵn xấp xỉ tổng lượng bitcoin trong các phần đó; đến giai đoạn 2023–25, tỷ lệ này còn khoảng hai phần ba.
- **F8** (major, segment 13): Read on its own, “mức chậm lại” does not identify what slowed or what the interval of 39% to 96% is a share of. “Sẽ giải thích” also reads like a forecast unless the comparison is stated as conditional.  
  Proposed fix: <b>Tuổi của các phần bitcoin hiện có tăng lên giải thích một phần mức giảm trong tỷ lệ chi tiêu, nhưng chưa rõ là bao nhiêu:</b> nếu chỉ xét sự thay đổi về độ tuổi, yếu tố này sẽ giải thích khoảng một nửa mức giảm, với khoảng ước lượng từ 39% đến 96%.
- **F9** (major, segment 14): “Là coin, không phải con người” reads as an identity statement rather than specifying what the study measures. That distinction matters when this summary bullet is reused.  
  Proposed fix: <b>Đối tượng được đo là các phần bitcoin, không phải con người:</b> bitcoin tồn tại dưới dạng những phần riêng biệt, ở đây gọi là coin; mỗi coin chỉ được chi tiêu một lần. Tuổi của coin không cho biết một người đã nắm giữ bitcoin trong bao lâu; việc chuyển giữa các ví của cùng một chủ sở hữu vẫn được tính là chi tiêu.
- **F10** (major, segment 24): The standalone chart title “Coin nhỏ” does not name Bitcoin and can be read as referring to small cryptocurrencies.  
  Proposed fix: Các phần bitcoin có giá trị nhỏ được chi tiêu thường xuyên hơn các phần cùng độ tuổi trước đây
- **F11** (major, segment 25): “theo kích thước coin” does not tell a standalone reader that the chart groups pieces of bitcoin by their value, not by a physical or technical size.  
  Proposed fix: Chênh lệch về số lần chi tiêu mỗi năm trên mỗi phần bitcoin so với các phần cùng độ tuổi trong giai đoạn 2013–16, phân theo giá trị của từng phần, từ 2014 đến 2026
- **F12** (major, segment 26): The alt text’s “phần dư tần suất chi tiêu … so với mức dự đoán theo độ tuổi” leaves the baseline and the unit of +0,18 unclear. The comparison is with spending at the same age in 2013–16, and the unit is annual spends per piece of bitcoin.  
  Proposed fix: Biểu đồ đường từ 2014 đến 2026, phân theo giá trị của từng phần bitcoin: số lần chi tiêu mỗi năm trên mỗi phần chênh lệch bao nhiêu so với các phần cùng độ tuổi trong giai đoạn 2013–16. Với các phần dưới 0,01 BTC, chênh lệch dương từ năm 2018 và vào khoảng +0,18 lần mỗi năm trong giai đoạn 2023–25. Với các phần có giá trị lớn hơn, chênh lệch gần bằng hoặc dưới 0.
- **F13** (major, segment 31): The repeated alt text leaves “phần dư tần suất chi tiêu” and +0,18 without a usable baseline or unit for a standalone reader.  
  Proposed fix: Biểu đồ đường từ 2014 đến 2026, phân theo giá trị của từng phần bitcoin: số lần chi tiêu mỗi năm trên mỗi phần chênh lệch bao nhiêu so với các phần cùng độ tuổi trong giai đoạn 2013–16. Với các phần dưới 0,01 BTC, chênh lệch dương từ năm 2018 và vào khoảng +0,18 lần mỗi năm trong giai đoạn 2023–25. Với các phần có giá trị lớn hơn, chênh lệch gần bằng hoặc dưới 0.
- **F14** (major, segment 38): “các loại coin nhỏ khác nhau có thể đang được tạo ra hiện nay” can mean that there are several kinds of small coins today. The hypothesis is that the kinds being created now may differ from those created before.  
  Proposed fix: Hoặc cũng có thể các loại coin nhỏ được tạo ra hiện nay khác với trước đây.
- **F15** (major, segment 41): The standalone chart title “Các coin già đi” does not identify Bitcoin or make clear that the finding concerns a shift toward older pieces in the existing stock.  
  Proposed fix: Bitcoin hiện có tập trung nhiều hơn ở các phần có tuổi cao
- **F16** (critical, segment 43): “21% giá trị năm 2016 và 39% năm 2025” can be read as a share of monetary value in those years. The figures refer to the share of the bitcoin in existing eligible pieces, not to a market valuation.  
  Proposed fix: Biểu đồ vùng xếp chồng từ 2012 đến 2026: tỷ trọng bitcoin theo nhóm tuổi của các phần hiện có, chỉ tính các phần từ 1.000 sats trở lên vào đầu mỗi quý. Các phần từ bốn năm tuổi trở lên chiếm 21% tổng lượng bitcoin trong các phần được tính vào năm 2016 và 39% vào năm 2025.
- **F17** (critical, segment 51): The repeated alt text’s “21% giá trị năm 2016 và 39% năm 2025” does not clearly identify the denominator as the amount of bitcoin in existing eligible pieces.  
  Proposed fix: Biểu đồ vùng xếp chồng từ 2012 đến 2026: tỷ trọng bitcoin theo nhóm tuổi của các phần hiện có, chỉ tính các phần từ 1.000 sats trở lên vào đầu mỗi quý. Các phần từ bốn năm tuổi trở lên chiếm 21% tổng lượng bitcoin trong các phần được tính vào năm 2016 và 39% vào năm 2025.
- **F18** (major, segment 62): “Coin già đi giải thích một phần mức chậm lại” leaves a standalone reader without a clear subject or measure. The chart concerns the share of existing bitcoin spent each year, not a slowdown in transaction processing.  
  Proposed fix: Tuổi cao hơn của các phần bitcoin hiện có giải thích một phần mức giảm của tỷ lệ chi tiêu
- **F19** (major, segment 64): “vận tốc chi tiêu quan sát được, tính theo giá trị” makes the values look like speeds without specifying the ratio. “Dự đoán chỉ tính riêng việc già đi” also reads like a forecast rather than the chart’s hypothetical comparison.  
  Proposed fix: Biểu đồ ba đường từ 2012 đến 2026. Tỷ lệ thực tế giữa lượng bitcoin được chi tiêu mỗi năm và tổng lượng bitcoin trong các phần hiện có giảm từ khoảng 0,99 (2016–17) xuống 0,63 (2023–25). Nếu chỉ tính ảnh hưởng của sự thay đổi về độ tuổi, tỷ lệ giảm từ 0,79 xuống 0,60; nếu giữ nguyên cơ cấu độ tuổi, tỷ lệ giảm ít hơn.
- **F20** (major, segment 69): The repeated alt text does not explain what “vận tốc … tính theo giá trị” measures and can make the aging-only comparison sound like a forecast.  
  Proposed fix: Biểu đồ ba đường từ 2012 đến 2026. Tỷ lệ thực tế giữa lượng bitcoin được chi tiêu mỗi năm và tổng lượng bitcoin trong các phần hiện có giảm từ khoảng 0,99 (2016–17) xuống 0,63 (2023–25). Nếu chỉ tính ảnh hưởng của sự thay đổi về độ tuổi, tỷ lệ giảm từ 0,79 xuống 0,60; nếu giữ nguyên cơ cấu độ tuổi, tỷ lệ giảm ít hơn.
- **F21** (critical, segment 74): The explanation of the blue line says only that spending at each age is held at the 2013–16 rate. It drops what varies in that comparison: the age composition of the existing coins.  
  Proposed fix: Đường nét đứt màu xanh là phép so sánh thứ nhất, chỉ tính ảnh hưởng của sự thay đổi về độ tuổi: đường này cho biết tỷ lệ chi tiêu chung sẽ là bao nhiêu với cơ cấu độ tuổi của từng quý nếu các coin ở mỗi độ tuổi vẫn được chi tiêu thường xuyên như trong giai đoạn 2013–16.
- **F22** (major, segment 82): “tách riêng ba tháng đầu” and “tách riêng sáu tháng đầu” can refer to the first calendar months of a period. The rows instead separate groups of coins that are under those ages.  
  Proposed fix: chia thành ba hàng theo cách nhóm độ tuổi: 53–60% khi xếp các coin dưới ba tháng tuổi vào một nhóm riêng, 47–51% khi xếp các coin dưới sáu tháng tuổi vào một nhóm riêng, 37–43% khi gộp tất cả coin dưới một năm tuổi vào cùng một nhóm; đường đánh dấu ngưỡng một nửa được vẽ bằng nét đứt.
- **F23** (major, segment 84): “3 tháng đầu tách riêng” can be read as a calendar window rather than an age band.  
  Proposed fix: Tách riêng nhóm coin dưới 3 tháng tuổi
- **F24** (major, segment 85): “6 tháng đầu tách riêng” can be read as a calendar window rather than an age band.  
  Proposed fix: Tách riêng nhóm coin dưới 6 tháng tuổi
- **F25** (major, segment 88): The repeated alt text’s “ba tháng đầu” and “sáu tháng đầu” can be read as calendar windows rather than ages of the coins being grouped.  
  Proposed fix: chia thành ba hàng theo cách nhóm độ tuổi: 53–60% khi xếp các coin dưới ba tháng tuổi vào một nhóm riêng, 47–51% khi xếp các coin dưới sáu tháng tuổi vào một nhóm riêng, 37–43% khi gộp tất cả coin dưới một năm tuổi vào cùng một nhóm; đường đánh dấu ngưỡng một nửa được vẽ bằng nét đứt.
- **F26** (major, segment 90): “3 tháng đầu tách riêng” can be read as a calendar window rather than an age band.  
  Proposed fix: Tách riêng nhóm coin dưới 3 tháng tuổi
- **F27** (major, segment 91): “6 tháng đầu tách riêng” can be read as a calendar window rather than an age band.  
  Proposed fix: Tách riêng nhóm coin dưới 6 tháng tuổi
- **F28** (major, segment 96): “Khi sáu tháng đầu được gộp lại” switches from grouping coins by age to apparently grouping months. The 47% to 51% result refers to putting all coins under six months old into one age group.  
  Proposed fix: Khi tất cả coin dưới sáu tháng tuổi được gộp vào một nhóm, con số là 47% đến 51%.
- **F29** (major, segment 101): “Coin cũ được chi tiêu nhiều hơn” can suggest obsolete coins or a rise in how often individual coins are spent. The section is about the share of bitcoin spent from pieces of greater age.  
  Proposed fix: Tỷ lệ bitcoin được chi tiêu từ các phần lâu năm đã tăng
- **F30** (major, segment 103): The standalone chart title “Coin cũ được chi tiêu nhiều hơn” names neither Bitcoin nor the measured share and can be read as a finding about spending frequency.  
  Proposed fix: Tỷ lệ bitcoin được chi tiêu từ các phần lâu năm đã tăng
- **F31** (major, segment 104): “mỗi đường lưới gấp mười lần đường bên dưới” compares the gridlines themselves rather than the values they mark.  
  Proposed fix: Tỷ lệ bitcoin được chi tiêu mỗi năm theo độ tuổi của từng phần bitcoin, trong ba giai đoạn (giá trị tại mỗi đường lưới gấp mười lần giá trị tại đường ngay bên dưới)
- **F32** (major, segment 127): “trên các lớp thứ hai” is a literal rendering that does not clearly identify the omitted payments as payments on second-layer networks built on Bitcoin.  
  Proposed fix: <b>Những gì không được tính:</b> các coin dưới 1.000 sats bị loại khỏi phân tích; các khoản thanh toán trên các mạng lớp hai của Bitcoin, như Lightning Network, không xuất hiện trong dữ liệu.
- **F33** (critical, segment 144): “có được chi tiêu ít hơn không” can refer to a smaller amount spent. Here the English explicitly asks whether coins of a given age are spent less often.  
  Proposed fix: các coin ở một độ tuổi nhất định có được chi tiêu ít thường xuyên hơn không, và cơ cấu độ tuổi của các coin hiện có có dịch chuyển về phía các nhóm lớn tuổi hơn không.
- **F34** (critical, segment 160): “các coin nhỏ được chi tiêu thường xuyên hơn ở cùng độ tuổi” does not identify the historical comparator and can be read as a comparison with larger coins of the same age. The finding is that small coins were spent more often than coins of the same age used to be.  
  Proposed fix: Nghiên cứu đó đo mức luân chuyển của từng nhóm giá trị so với lượng bitcoin hiện có trong nhóm đó; nghiên cứu này tách cơ cấu độ tuổi của các phần bitcoin hiện có khỏi mức chi tiêu ở từng độ tuổi, và nhận thấy các phần có giá trị nhỏ được chi tiêu thường xuyên hơn các phần cùng độ tuổi trước đây.
- **F35** (major, segment 177): In “các tỷ lệ chi tiêu theo nhóm tuổi (hazard) H của giai đoạn cơ sở (2013–16) và cơ cấu độ tuổi,” the base-period qualifier is attached only to the rates. Both the rates and the reference age mix are taken from 2013–16.  
  Proposed fix: Dùng các tỷ lệ chi tiêu theo nhóm tuổi (hazard) H và cơ cấu độ tuổi của cùng giai đoạn cơ sở (2013–16), vận tốc A của mỗi quý được so sánh với
- **F36** (major, segment 229): “kết quả riêng về số lần” sounds like a result about the raw number of spends. The separate count result measures spending frequency per output, counting outputs individually rather than weighting them by value.  
  Proposed fix: Điều nghiên cứu này bổ sung là việc áp dụng phương pháp đó, phân tích độ nhạy đối với cách nhóm tuổi và cách xác định thời điểm tạo đầu ra, cùng kết quả riêng về tần suất chi tiêu khi đếm từng đầu ra thay vì tính theo giá trị.

## Could not verify

- Segment 192: The English wording “Dating outputs at the start of their 1,000-block bin instead of exactly at quarter starts moved … from 0.74 … to 0.54” can be read as assigning the decrease to the switch toward the bin-start proxy. Segments 197–199 and 224–226 assign 0.74 to the proxy and 0.54 to the exact quarter-start data. The Vietnamese follows segment 192’s sentence structure; confirm the intended direction before changing it.
