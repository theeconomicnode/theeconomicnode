# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f3a8833a66331244dbe79ef0b43424dc01bd060dab22411c4523a56325c230eb`; 47980 tokens in, 12939 out; about $0.11.

## Verdict

Publish as a labelled translation only after the fixes below. The most consequential issues are the loss of the frequency comparison in the search description, the conditional estimate presented as a future result, and wording that obscures what the charts and statistical thresholds measure.

## Findings

- **F1** (major, segment 1): In the standalone title, “chi tiêu” reads as paying or making purchases, not as moving bitcoin, including between wallets of the same owner.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?
- **F2** (critical, segment 2): “Được chi tiêu nhiều hơn” loses “more often” and can mean a larger amount of bitcoin. The standalone description also leaves “coin” and the technical sense of “chi tiêu” unexplained.  
  Proposed fix: Trên mạng Bitcoin, các coin nhỏ (những phần bitcoin riêng biệt, mỗi phần dưới 0,01 BTC) được chi tiêu, tức được chuyển đi, thường xuyên hơn so với các coin cùng tuổi trong giai đoạn 2013-16. Xét bitcoin nói chung, mức chi tiêu giảm; chưa xác định được bao nhiêu phần của mức giảm đó chỉ do cơ cấu độ tuổi của coin thay đổi.
- **F3** (major, segment 4): “Bitcoin được chi tiêu” in the heading implies payment before the article explains that transfers to oneself count too.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?
- **F4** (major, segment 11): The reusable finding leaves “coin” and “chi tiêu” unexplained. “Coin già đi” also suggests individual coins getting older, without making clear that the unresolved contribution is from an older mix of coins.  
  Proposed fix: <b>Trên mạng Bitcoin, các coin nhỏ (những phần bitcoin riêng biệt có số tiền nhỏ) được chi tiêu, tức được chuyển đi, thường xuyên hơn trong giai đoạn 2023–25 so với các coin cùng tuổi trong giai đoạn 2013–16, trong khi lượng bitcoin đã tồn tại được chi tiêu ít hơn; chưa xác định được bao nhiêu phần của mức giảm đó chỉ do cơ cấu độ tuổi của coin thay đổi.</b>
- **F5** (critical, segment 14): “Mỗi năm có thêm khoảng 18 coin” can be read as a result observed in every calendar year. The English gives a one-year rate comparison per 100 coins.  
  Proposed fix: Trong giai đoạn 2023–25, tính trên mỗi 100 coin nhỏ, số coin được chi tiêu trong một năm cao hơn khoảng 18 coin so với mức của các coin nhỏ cùng tuổi trong giai đoạn 2013–16.
- **F6** (critical, segment 16): “Riêng điều đó sẽ giải thích” reads as a future assertion. The English reports a conditional calculation based on the change in the age mix alone.  
  Proposed fix: Các coin lâu năm hơn được chi tiêu ít thường xuyên hơn, và cơ cấu độ tuổi của các coin trên Bitcoin đã dịch chuyển về phía các nhóm lâu năm hơn. Nếu chỉ tính thay đổi đó, ước tính sẽ giải thích được khoảng một nửa mức chậm lại.
- **F7** (major, segment 24): The standalone chart title leaves “coin nhỏ” and “chi tiêu” unexplained, making the finding sound like one about purchases.  
  Proposed fix: Trên Bitcoin, các coin chứa ít bitcoin được chi tiêu (chuyển đi) thường xuyên hơn trước đây
- **F8** (major, segment 25): “Mỗi năm một coin được chi tiêu thường xuyên hơn bao nhiêu” reads as repeated spending of an individual coin. The chart compares yearly rates per coin across groups of the same age.  
  Proposed fix: Chênh lệch về số lần chi tiêu mỗi năm trên mỗi coin so với các coin cùng tuổi trong giai đoạn 2013–16, theo lượng bitcoin mỗi coin chứa, từ năm 2014 đến 2026
- **F9** (critical, segment 26): “Phần dư về số lần chi tiêu” does not say that +0,18 is a difference in annual spends per coin; it can be read as a difference in total counts. “Mức dự đoán theo tuổi” also leaves the comparison period unnamed in the standalone alt text.  
  Proposed fix: Biểu đồ đường về chi tiêu coin trên Bitcoin (chi tiêu ở đây nghĩa là chuyển đi), theo cỡ coin, từ năm 2014 đến 2026. Biểu đồ cho thấy chênh lệch về số lần chi tiêu mỗi năm trên mỗi coin so với mức của các coin cùng tuổi trong giai đoạn 2013–16. Nhóm dưới 0,01 BTC có chênh lệch dương từ năm 2018, khoảng +0,18 trong giai đoạn 2023–25; các nhóm lớn hơn có chênh lệch gần bằng không hoặc âm.
- **F10** (critical, segment 31): “Phần dư về số lần chi tiêu” leaves the unit of +0,18 unclear: it is an annual difference per coin, not a total number of spends.  
  Proposed fix: Biểu đồ đường về chi tiêu coin trên Bitcoin (chi tiêu ở đây nghĩa là chuyển đi), theo cỡ coin, từ năm 2014 đến 2026. Biểu đồ cho thấy chênh lệch về số lần chi tiêu mỗi năm trên mỗi coin so với mức của các coin cùng tuổi trong giai đoạn 2013–16. Nhóm dưới 0,01 BTC có chênh lệch dương từ năm 2018, khoảng +0,18 trong giai đoạn 2023–25; các nhóm lớn hơn có chênh lệch gần bằng không hoặc âm.
- **F11** (major, segment 48): In isolation, “các coin được chi tiêu ít hơn” reads as fewer purchases, and “chúng đã già đi” leaves unclear that the stock shifted toward older coins.  
  Proposed fix: Trên Bitcoin, mức chi tiêu (chuyển đi) từ các coin đã có sẵn giảm, một phần vì các coin lâu năm chiếm tỷ trọng lớn hơn
- **F12** (major, segment 49): “Giá trị của các coin hiện có được chi tiêu” can suggest market value or money paid. The measure expresses the amount of bitcoin moved as a multiple of the amount already in those coins.  
  Proposed fix: Lượng bitcoin được chi tiêu mỗi năm bằng bao nhiêu lần lượng bitcoin trong các coin đã có sẵn: số liệu thực tế và hai phép so sánh
- **F13** (major, segment 50): “Vận tốc giá trị thực tế” is opaque in standalone alt text. “Mức dự đoán chỉ theo độ tuổi” does not distinguish the assumption that only the age mix changes from the line that holds it fixed.  
  Proposed fix: Biểu đồ ba đường về lượng bitcoin được chi tiêu mỗi năm so với lượng bitcoin trong các coin đã có sẵn, từ năm 2012 đến 2026. Tỷ lệ thực tế giảm từ khoảng 0,99 (2016–17) xuống 0,63 (2023–25); tỷ lệ dự đoán nếu chỉ cơ cấu độ tuổi thay đổi giảm từ 0,79 xuống 0,60; tỷ lệ tính với cơ cấu độ tuổi cố định giảm ít hơn.
- **F14** (major, segment 54): “Các năm được phép kiểm tra đem ra so sánh” reads as years that were permitted to be compared, rather than years the test compared.  
  Proposed fix: Chấm rỗng: năm 2026, đến ngày 11 tháng 12, chưa đủ cả năm. Vùng tô màu: các năm được so sánh trong phép kiểm tra.
- **F15** (major, segment 55): “Vận tốc giá trị thực tế” does not identify the ratio for a standalone reader, and “chỉ theo độ tuổi” does not identify what changes in the age-only comparison.  
  Proposed fix: Biểu đồ ba đường về lượng bitcoin được chi tiêu mỗi năm so với lượng bitcoin trong các coin đã có sẵn, từ năm 2012 đến 2026. Tỷ lệ thực tế giảm từ khoảng 0,99 (2016–17) xuống 0,63 (2023–25); tỷ lệ dự đoán nếu chỉ cơ cấu độ tuổi thay đổi giảm từ 0,79 xuống 0,60; tỷ lệ tính với cơ cấu độ tuổi cố định giảm ít hơn.
- **F16** (critical, segment 60): “Riêng các coin già đi sẽ giải thích” restates the estimate as a future assertion without tying it to the preceding counterfactual.  
  Proposed fix: Nếu chỉ tính thay đổi trong cơ cấu độ tuổi như ở đường xám nét đứt, mô hình sẽ giải thích được khoảng một nửa mức giảm (khoảng ước lượng từ 39% đến 96%).
- **F17** (major, segment 65): “Độ tuổi giữ cố định” implies that individual coins do not age. The comparison holds the distribution across age groups fixed.  
  Proposed fix: Giữ nguyên cơ cấu độ tuổi
- **F18** (major, segment 67): “Giá trị ... chia cho giá trị” can be read as a ratio of monetary valuations. Both quantities are amounts of bitcoin, and the denominator is the amount in the existing coins.  
  Proposed fix: Lượng bitcoin được chi tiêu mỗi năm từ các coin đã có sẵn, chia cho tổng lượng bitcoin trong các coin đó.
- **F19** (major, segment 79): “Chuỗi” appears without its required first-use gloss, leaving the reader to infer which record cannot show holding time.  
  Proposed fix: Một coin được chuyển giữa các ví của cùng một chủ sở hữu được tính lại tuổi từ đầu, và chuỗi khối (blockchain), tức sổ cái công khai của Bitcoin, không cho biết bất kỳ ai đã nắm giữ bitcoin trong bao lâu.
- **F20** (critical, segment 95): “Khiến kết quả thành chưa xác định” can refer to the study’s overall result. The English makes the estimated share attributable to older coins unresolved.  
  Proposed fix: Việc xác định chính xác các coin đã tồn tại vào đầu mỗi giai đoạn làm phần mức chậm lại được quy cho thay đổi cơ cấu độ tuổi giảm từ khoảng ba phần tư xuống khoảng một nửa, và tỷ phần này không còn được xác định rõ.
- **F21** (critical, segment 99): “Bất kỳ bản sửa đổi nào sau này sẽ được công bố” uses a future rather than making the condition explicit.  
  Proposed fix: Nếu có sửa đổi sau này, chúng tôi sẽ công bố một phiên bản mới có ghi ngày và vẫn giữ lại phiên bản này.
- **F22** (major, segment 106): The cited project page is left in English alone, unlike the same citation in segment 102. The glossary requires the English title followed by the Vietnamese title in brackets.  
  Proposed fix: <span class="muted">Cùng với <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [Trên Bitcoin, các coin lớn di chuyển nhanh hơn, nhưng khoảng cách đã thu hẹp].</span>
- **F23** (major, segment 119): “Đại lượng xấp xỉ theo điểm bắt đầu của ngăn” introduces “ngăn” without connecting it to the previously defined groups of 1,000 blocks. This obscures the proxy that caused the quarter-start error.  
  Proposed fix: Lần chạy đầu tiên dùng mốc đầu của nhóm khối làm mốc xấp xỉ cho thời điểm tạo đầu ra; một đợt rà soát bên ngoài (phát hiện 11) cho thấy cách làm này đã tính cả các đầu ra được tạo sau mốc đầu quý vào lượng tồn đầu quý. Các tệp xác định chính xác lượng tồn đầu quý đã thay thế dữ liệu xấp xỉ đó.
- **F24** (critical, segment 121): “Khoảng ước lượng trải qua ngưỡng 25%” does not state that the interval includes falls on both sides of the threshold and can sound as though it clears the threshold.  
  Proposed fix: vận tốc với cơ cấu độ tuổi cố định thấp hơn khoảng 18%, nhưng khoảng ước lượng bao gồm cả mức giảm dưới ngưỡng 25% lẫn mức giảm trên ngưỡng đó
- **F25** (critical, segment 126): “Thời gian tiêu đề khối” does not identify the timestamps in the block headers. “Các đầu ra trước còn thiếu” also obscures that the exclusion concerns previous outputs that the scan could not find.  
  Proposed fix: Ranh giới quý được xác định bằng dấu thời gian trong phần đầu của các khối. Các dấu thời gian này không phải lúc nào cũng tăng theo chiều cao khối. Những đầu ra được tham chiếu từ các giao dịch trước đó mà lần quét không tìm thấy thì bị bỏ qua, không được tính.
- **F26** (critical, segment 134): “Ngưỡng ... không đạt và cũng không bị bác bỏ” makes the threshold itself sound like something that could be rejected. The result neither meets the threshold nor rules out the share it represents.  
  Proposed fix: Khoảng ước lượng không đạt tiêu chí cận dưới ít nhất bằng 0,5, nhưng cũng không bác bỏ khả năng tỷ phần đạt ít nhất một nửa;
- **F27** (major, segment 141): “Xấp xỉ theo điểm bắt đầu của ngăn” does not tell readers what the first-run proxy used. This is the table label distinguishing the two runs.  
  Proposed fix: Lần chạy đầu tiên (lấy mốc đầu nhóm khối làm mốc xấp xỉ cho thời điểm tạo đầu ra)
- **F28** (critical, segment 166): “Ngăn con ... (một ngăn 1.000 khối, được tách ...)” makes the sub-bin sound like the 1.000-block bin itself. Age is measured from the start of the resulting sub-bin, which may start later than the parent bin.  
  Proposed fix: <b>Tuổi:</b> được đo tại mỗi mốc đầu quý, tính từ mốc đầu của nhóm con chứa khối tạo ra đầu ra đó. Nhóm con được xác định bằng cách tách nhóm 1.000 khối tại các mốc đầu quý. Tuổi được tính theo năm, mỗi năm 365,25 ngày.
- **F29** (major, segment 179): The quoted table heading “What survives the alternatives” is left untranslated, so a Vietnamese reader cannot use the reference to locate the localized table.  
  Proposed fix: Dùng đúng tiêu đề của bảng trong bản tiếng Việt; nếu bảng chưa có tiêu đề tiếng Việt, dùng “Kết quả nào vẫn đứng vững khi dùng các cách tính khác?” ở cả hai nơi.
- **F30** (critical, segment 181): “Kết quả xác thực giống hệt” asserts identity of the validation results; “validation identical” does not specify whether it means the procedure or the results. “Ngăn nằm vắt ngang” also leaves unclear that the excluded group contained blocks on both sides of the quarter boundary.  
  Proposed fix: Một lần kiểm tra sơ bộ loại nhóm khối nằm ở cả hai phía của mốc đầu quý đã đưa H1 về 0,52. Chúng tôi chọn quét lại để xác định chính xác lượng tồn đầu quý; mỗi nhóm khối được tách tại các mốc đầu quý (khâu xác thực giữ nguyên như ở lần quét ban đầu).
- **F31** (major, segment 187): The heading says “coin” without naming bitcoin, as the glossary requires, and in isolation “chi tiêu” suggests purchases.  
  Proposed fix: Các coin chứa ít bitcoin được chi tiêu (chuyển đi) thường xuyên hơn trước đây
- **F32** (major, segment 193): “Các coin đã già đi” in the chart title suggests tracking individual coins as they age. The chart shows a change in the share of bitcoin in older versus younger coins.  
  Proposed fix: Trên Bitcoin, các coin lâu năm chiếm tỷ trọng lớn hơn
- **F33** (major, segment 195): “Việc chi tiêu coin ... tỷ trọng giá trị” is opaque on its own and can suggest that the 21% and 39% are shares of spending. They are shares of the bitcoin in the existing stock.  
  Proposed fix: Biểu đồ miền xếp chồng, từ năm 2012 đến 2026, cho thấy tỷ trọng lượng bitcoin theo độ tuổi của các coin đã tồn tại vào đầu mỗi quý, chỉ tính coin từ 1.000 sats trở lên. Các coin từ bốn năm tuổi trở lên chiếm 21% lượng bitcoin đó vào năm 2016 và 39% vào năm 2025.
- **F34** (critical, segment 202): “Coin từ 4+ năm tuổi: 21% giá trị” does not make clear that the percentages are shares of all bitcoin in the existing coins, not shares of the older coins’ own value.  
  Proposed fix: Các coin từ 4 năm tuổi trở lên chiếm 21% lượng bitcoin trong các coin đã có sẵn vào năm 2016 và 39% vào năm 2025. Các nhãn ghi số liệu năm 2026.
- **F35** (major, segment 203): “Việc chi tiêu coin ... tỷ trọng giá trị” can make the age-composition chart sound like a chart of spending shares.  
  Proposed fix: Biểu đồ miền xếp chồng, từ năm 2012 đến 2026, cho thấy tỷ trọng lượng bitcoin theo độ tuổi của các coin đã tồn tại vào đầu mỗi quý, chỉ tính coin từ 1.000 sats trở lên. Các coin từ bốn năm tuổi trở lên chiếm 21% lượng bitcoin đó vào năm 2016 và 39% vào năm 2025.
- **F36** (major, segment 223): The chart reference “Coin già hơn giải thích một phần mức chậm lại” does not match the Vietnamese heading in segment 292, so readers cannot locate it by the quoted wording.  
  Proposed fix: Biểu đồ “Các coin già đi giải thích một phần mức chậm lại” trong bài viết cho thấy cả hai. Nếu tiêu đề biểu đồ được sửa, sao chép nguyên văn tiêu đề đã sửa vào đây.
- **F37** (major, segment 228): In the standalone title, “các coin già đi” does not identify the change in the age composition of the stock, and “việc chi tiêu” can be read as purchases.  
  Proposed fix: Cơ cấu độ tuổi nghiêng về các coin lâu năm hơn giải thích khoảng 40% đến 60% mức chậm lại của việc chi tiêu (chuyển đi) bitcoin
- **F38** (major, segment 230): “Thanh mốc một nửa” suggests a bar or bar-chart element. The English describes a dashed reference line at half.  
  Proposed fix: Đường nét đứt đánh dấu mốc một nửa.
- **F39** (critical, segment 235): “Ba giai đoạn xuất phát” can be mistaken for three earlier comparison windows; the dots vary the reference period. “Khoảng 95%” also leaves unclear that 95% is the level of the interval.  
  Proposed fix: Các chấm: ba giai đoạn cơ sở. Vùng tô màu: khoảng ước lượng 95% ứng với cách nhóm độ tuổi chính.
- **F40** (major, segment 236): “Thanh mốc một nửa” misidentifies the dashed reference line as a bar.  
  Proposed fix: Đường nét đứt đánh dấu mốc một nửa.
- **F41** (critical, segment 241): “Ba giai đoạn xuất phát” obscures that the dots vary the base period, and “khoảng 95%” does not identify 95% as the interval level.  
  Proposed fix: Các chấm: ba giai đoạn cơ sở. Vùng tô màu: khoảng ước lượng 95% ứng với cách nhóm độ tuổi chính.
- **F42** (critical, segment 242): “Ba giai đoạn xuất phát khác nhau” can be read as different early test windows. The three periods varied in this chart are the base periods.  
  Proposed fix: mỗi chấm là một lần chạy (ba giai đoạn cơ sở khác nhau và ba ngưỡng kích thước coin tối thiểu; thay đổi ngưỡng tối thiểu hầu như không làm thay đổi kết quả).
- **F43** (critical, segment 248): “3 tháng đầu tách riêng” can refer to the first three calendar months of the study or window. The row groups coins under three months old.  
  Proposed fix: Tách riêng nhóm coin dưới 3 tháng tuổi
- **F44** (critical, segment 249): “6 tháng đầu tách riêng” can refer to calendar months rather than the age of the coins.  
  Proposed fix: Tách riêng nhóm coin dưới 6 tháng tuổi
- **F45** (major, segment 258): The heading omits bitcoin despite using “coin.” It can also be read as more frequent use of old coins for purchases, while this section measures the amount of bitcoin moved.  
  Proposed fix: Tỷ lệ bitcoin được chi tiêu (chuyển đi) từ các coin lâu năm cao hơn trước
- **F46** (major, segment 260): “Các coin cũ được chi tiêu nhiều hơn” can be read as old coins being used for purchases more often. The chart compares annual shares of the amount of bitcoin moved, not frequencies counted coin by coin.  
  Proposed fix: Trên Bitcoin, tỷ lệ chi tiêu (chuyển đi) từ các coin lâu năm cao hơn trước, nhưng vẫn thấp hơn nhiều so với các coin ít tuổi
- **F47** (major, segment 262): “Thang logarit của giá trị được chi tiêu mỗi năm chia cho giá trị của các coin” is hard to parse and leaves unclear whether the logarithmic scale applies to the ratio or to its numerator.  
  Proposed fix: Biểu đồ đường về chi tiêu coin trên Bitcoin, theo độ tuổi, trong các giai đoạn 2013–16, 2017–21 và 2022–25. Trục dọc dùng thang logarit để biểu thị tỷ lệ giữa lượng bitcoin được chi tiêu mỗi năm và lượng bitcoin có trong các coin cùng nhóm tuổi. Với nhóm từ bốn đến tám năm tuổi, tỷ lệ này khoảng 2% mỗi năm trong giai đoạn 2013–16 và 22% trong giai đoạn 2022–25.
- **F48** (major, segment 270): “Thang logarit của giá trị được chi tiêu mỗi năm chia cho giá trị của các coin” obscures what the logarithmic axis displays.  
  Proposed fix: Biểu đồ đường về chi tiêu coin trên Bitcoin, theo độ tuổi, trong các giai đoạn 2013–16, 2017–21 và 2022–25. Trục dọc dùng thang logarit để biểu thị tỷ lệ giữa lượng bitcoin được chi tiêu mỗi năm và lượng bitcoin có trong các coin cùng nhóm tuổi. Với nhóm từ bốn đến tám năm tuổi, tỷ lệ này khoảng 2% mỗi năm trong giai đoạn 2013–16 và 22% trong giai đoạn 2022–25.
- **F49** (major, segment 278): “Từ trái sang phải, các coin già đi” can suggest the chart follows the same coins over time. The horizontal axis orders separate groups by age.  
  Proposed fix: Trục ngang xếp các nhóm coin từ ít tuổi nhất ở bên trái đến lâu năm nhất ở bên phải; đường càng thấp thì tỷ lệ bitcoin được chi tiêu càng nhỏ.
- **F50** (critical, segment 288): “Giá trị nắm giữ” suggests an amount held by people. The denominator is the amount of bitcoin contained in the coins of each age group.  
  Proposed fix: Trong mỗi nhóm tuổi, lấy lượng bitcoin được chi tiêu mỗi năm chia cho lượng bitcoin có trong các coin của nhóm đó.
- **F51** (major, segment 301): The heading uses bare “blockchain” instead of the glossary term, leaving an unexplained English loanword where the reader needs to recognize Bitcoin’s public record.  
  Proposed fix: Những điều chuỗi khối của Bitcoin không cho chúng ta biết
- **F52** (major, segment 328): “Đại lượng xấp xỉ theo điểm bắt đầu của ngăn” leaves the first-run method unidentified in the review record.  
  Proposed fix: chạy một lần với mốc đầu nhóm khối dùng làm mốc xấp xỉ cho thời điểm tạo đầu ra, và giữ nguyên kết quả

## Could not verify

- The localized heading for the table “What survives the alternatives” in segment 179 is not included, so the replacement must be checked against the actual table heading.
- In segment 136, the English sentence can be read as attributing the move from 0.74 to 0.54 to adopting the bin-start proxy, while segments 95 and 256 and the results table attribute that move to replacing the proxy. The translation follows the sentence’s wording; the intended direction should be verified against the authoritative English.
- The English “validation identical” in segment 181 does not specify whether the procedure, the results, or both were identical.
