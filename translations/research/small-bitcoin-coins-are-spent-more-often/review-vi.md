# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `4cd790b0783641153a2e52a39707bea0551c218d1b9fa9a406d76dbb76e9f175`; 48724 tokens in, 12555 out; about $0.22.

## Verdict

Only after the fixes below. The translation changes a bootstrap setting and risks misrepresenting what several headlines, chart labels and captions measure. The main distinctions to restore are spending frequency versus amount, a change in the mix of coin ages versus a change at each age, and coin movements versus payments or people.

## Findings

- **F1** (major, segment 1): In the standalone title, “được chi tiêu” can be read as being used to make purchases. The study counts movements, including those that are not payments.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?
- **F2** (critical, segment 2): “Được chi tiêu nhiều hơn” can mean a larger amount of bitcoin, but the first comparison is about how often coins moved. “Tuổi giải thích bao nhiêu” also leaves unclear that the unresolved question is how much the older mix of coins explains the drop.  
  Proposed fix: Gần đây, các coin chứa ít bitcoin được chi tiêu (tức được chuyển đi) thường xuyên hơn các coin cùng tuổi trong giai đoạn 2013–16. Tính chung, lượng bitcoin được chuyển đi ít hơn; chưa xác định được các coin lâu năm hơn giải thích bao nhiêu phần của mức giảm.
- **F3** (major, segment 4): As a heading, “được chi tiêu” can make the question sound as though it is about purchases rather than recorded movements.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?
- **F4** (major, segment 9): “Các coin bitcoin nhỏ” leaves a standalone reader to guess whether “nhỏ” refers to a kind of coin or to the amount of bitcoin in each piece.  
  Proposed fix: <b>Gần đây, các coin chứa ít bitcoin được chi tiêu (tức được chuyển đi) thường xuyên hơn các coin cùng tuổi trong giai đoạn 2013–16, dù tính chung lượng bitcoin được chi tiêu ít hơn; nguyên nhân chưa xác định.</b>
- **F5** (major, segment 12): “Các coin bitcoin nhỏ” does not explain what makes the coins small in this reusable summary.  
  Proposed fix: Gần đây, các coin chứa ít bitcoin được chi tiêu (tức được chuyển đi) thường xuyên hơn các coin cùng tuổi trong giai đoạn 2013–16, dù tính chung lượng bitcoin được chi tiêu ít hơn; nguyên nhân chưa xác định.
- **F6** (major, segment 14): “Các coin già đi” sounds like the coins themselves deteriorate. The question is whether spending slowed because the coins in the stock had been in existence longer.  
  Proposed fix: Mức chi tiêu giảm có phải chỉ vì các coin đã tồn tại lâu hơn không? Có lẽ điều đó giải thích khoảng một nửa mức giảm. Đó là một gợi ý, không phải bằng chứng.
- **F7** (major, segment 15): “Kết quả về coin nhỏ còn mỏng” is an opaque calque. The weakness concerns the evidence for the result, not the amount of data or the size of the observed difference.  
  Proposed fix: Bằng chứng cho kết quả về các coin chứa ít bitcoin còn yếu: kết quả chỉ vừa đủ vượt qua phép kiểm tra mà chúng tôi dùng để loại trừ khả năng kết quả là do may rủi.
- **F8** (critical, segment 16): “Một người chuyển coin của chính mình cũng được tính” makes the person the thing being counted. The study counts the move.  
  Proposed fix: <b>Điều này không cho thấy:</b> ai đã di chuyển các coin, hay vì sao. Chi tiêu nghĩa là di chuyển, <a href="/methods/notes/when-a-transaction-is-not-a-payment/">không nhất thiết là trả tiền</a>, và việc một người chuyển coin của chính mình cũng được tính.
- **F9** (critical, segment 21): “Không cho biết từng người nắm giữ làm gì” can mean only that the study cannot report what each holder does individually. The English says it reveals nothing about what any holder does.  
  Proposed fix: Kết quả này không cho biết gì về hành vi của bất kỳ người nắm giữ nào.
- **F10** (major, segment 23): “Được chi tiêu … ở tuổi hai năm … so với giai đoạn” attaches the age to the act of spending and leaves the comparison group implicit in the standalone chart title.  
  Proposed fix: Gần đây, các coin hai năm tuổi chứa ít bitcoin được chi tiêu (tức được chuyển đi) thường xuyên hơn so với các coin cùng tuổi trong giai đoạn 2013–16
- **F11** (major, segment 35): “Mỗi đường là một kích cỡ coin” can suggest physical size or one exact denomination. The lines represent groups by how much bitcoin each coin contains. “+0,21 mỗi năm trên mỗi coin” also leaves the event being counted unstated.  
  Proposed fix: <b>Cách đọc biểu đồ:</b> mỗi đường biểu thị một nhóm coin theo lượng bitcoin trong mỗi coin. Đường nằm trên mức không nghĩa là các coin trong nhóm được chi tiêu (tức được chuyển đi) thường xuyên hơn các coin cùng tuổi trong giai đoạn 2013–16. Đường của nhóm chứa ít bitcoin nằm trên mức không trong mọi năm kể từ 2018 (năm 2025, chênh lệch là +0,21 lần chi tiêu trên mỗi coin mỗi năm). Các chấm rỗng biểu thị năm 2026, với số liệu chỉ đến ngày 11 tháng 12.
- **F12** (major, segment 43): “Các coin hiện có” can mean coins still in existence today. This source line refers to coins already in existence at the start of each period, and “là coin, không phải con người” leaves the object of the count unclear.  
  Proposed fix: Nguồn: The Economic Node. Chỉ tính những coin đã tồn tại vào đầu mỗi kỳ; không đếm người.
- **F13** (major, segment 45): “Các coin hiện có” can read as coins still unspent today, even though the historical rates concern coins already in existence at the start of each measurement period. “Các coin già” is also unclear about the time being measured.  
  Proposed fix: Nếu đếm từng coin, các coin đã tồn tại vào đầu mỗi kỳ được chi tiêu ít thường xuyên hơn trước: khoảng 60 lần chi tiêu mỗi năm trên mỗi 100 coin trong giai đoạn 2016–17 và khoảng 47 lần trong giai đoạn 2023–25. Thoạt nhìn, đó chỉ là mức chậm lại. Nhưng các coin trong lượng tồn cũng có độ tuổi cao hơn, và những coin đã tồn tại lâu hơn ít được chuyển đi hơn.
- **F14** (major, segment 51): “Chỉ theo độ tuổi” can be read as a breakdown by age. The line instead estimates what would happen if only the age mix changed.  
  Proposed fix: Chỉ thay đổi cơ cấu độ tuổi
- **F15** (major, segment 52): “Độ tuổi như giai đoạn 2013–16” does not say what is kept the same: the distribution of coins across ages, not the age of each coin.  
  Proposed fix: Giữ nguyên cơ cấu độ tuổi của giai đoạn 2013–16
- **F16** (major, segment 56): “Chỉ theo độ tuổi” suggests an age breakdown rather than an estimate in which only the age mix changes.  
  Proposed fix: Chỉ thay đổi cơ cấu độ tuổi
- **F17** (major, segment 57): “Độ tuổi như giai đoạn 2013–16” leaves unclear that the age mix, not individual coin ages, is held fixed.  
  Proposed fix: Giữ nguyên cơ cấu độ tuổi của giai đoạn 2013–16
- **F18** (critical, segment 59): “Riêng các coin già hơn sẽ giải thích” can read as a future prediction. The estimate of half the fall is conditional on spending frequencies at each age staying at their 2013–16 levels.  
  Proposed fix: Đường xám đứt nét biểu thị mức chi tiêu ước tính nếu các coin ở mỗi độ tuổi vẫn được chi tiêu thường xuyên như trong giai đoạn 2013–16. Theo giả định đó, riêng thay đổi về cơ cấu độ tuổi sẽ giải thích khoảng một nửa mức giảm, dù tỷ phần này có thể từ hai phần năm đến gần như toàn bộ.
- **F19** (major, segment 63): “Riêng việc già đi” does not tell the reader what this column varies: the age mix of the stock, with spending rates by age held fixed.  
  Proposed fix: Chỉ thay đổi cơ cấu độ tuổi
- **F20** (major, segment 64): “Độ tuổi giữ cố định” implies that each coin's age is frozen. The comparison holds the mix of ages fixed.  
  Proposed fix: Giữ nguyên cơ cấu độ tuổi
- **F21** (major, segment 67): “Các coin hiện có” can be read as coins still in existence today, not coins already in existence at the start of each period.  
  Proposed fix: Nguồn: The Economic Node. Chỉ tính những coin đã tồn tại vào đầu mỗi kỳ; không đếm người.
- **F22** (major, segment 69): The construction “có thể xuất phát từ việc loại coin nhỏ nào … chứ không phải” is difficult to parse and can sound as if faster spending is ruled out. The English offers a competing hypothesis.  
  Proposed fix: Một khả năng là kết quả về các coin chứa ít bitcoin phản ánh những loại coin đang được tạo ra, chứ không nhất thiết là các coin tương tự được chi tiêu nhanh hơn.
- **F23** (major, segment 101): The bracketed translation of the cited title omits “In 2014–25,” so the translated title loses the period of the finding. “Các coin lớn” also does not identify bitcoin in the translated title.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu nhiều hơn, nhưng gần đây mức chênh lệch đã thu hẹp]
- **F24** (major, segment 105): The bracketed title omits the period “In 2014–25” and leaves “các coin lớn” unidentified as bitcoin coins.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu nhiều hơn, nhưng gần đây mức chênh lệch đã thu hẹp]
- **F25** (critical, segment 118): “Bootstrap với mỗi khối là một quý” inserts a one-quarter block length. The English says “quarter-block bootstrap,” and segment 124 specifies that the primary rule used blocks of two quarters.  
  Proposed fix: tỷ lệ H1 0,54 (khoảng ước lượng 95% từ bootstrap theo khối gồm hai quý: 0,39–0,96; ngưỡng cận dưới ≥ 0,5)
- **F26** (major, segment 120): “Kết quả về số đếm” does not identify what was counted, and “chênh lệch … không thể phân biệt với không” is an opaque rendering of a difference not distinguishable from zero.  
  Proposed fix: <b>Kết quả không đồng nhất: kết quả tính theo số đầu ra được ủng hộ vừa đủ theo quy tắc định trước (các đầu ra dưới 0,01 BTC được chi tiêu thường xuyên hơn mức dự đoán từ tỷ lệ chi tiêu theo độ tuổi trong giai đoạn 2013–16; với các nhóm đầu ra lớn hơn, không phân biệt được chênh lệch này với mức không); cả hai kết quả tính theo giá trị bitcoin đều chưa xác định (độ tuổi cao hơn của các coin giải thích khoảng một nửa mức giảm của vận tốc chi tiêu tính theo giá trị bitcoin, với khoảng ước lượng cho tỷ phần được giải thích trải từ thấp hơn nhiều đến cao hơn nhiều so với một nửa; vận tốc theo cơ cấu cố định thấp hơn khoảng 18%, với khoảng ước lượng nằm ở cả hai phía của ngưỡng 25%).</b>
- **F27** (major, segment 124): “Vòng lặp có hạt giống cố định” is a literal calque that obscures the random-number seed used in the resampling. “Khối hai quý đã đóng băng” also assigns the freeze to the blocks rather than the rule specifying their length.  
  Proposed fix: Use “trong cùng vòng lặp lấy mẫu có giá trị khởi tạo cố định cho bộ sinh số ngẫu nhiên” and “với các khối hai quý theo quy tắc đã đóng băng”, respectively.
- **F28** (critical, segment 125): In “dấu thời gian trong phần đầu khối, vốn không phải lúc nào cũng tăng”, “vốn” can attach to the block headers. The validation limitation is specifically that the timestamps need not increase with block height.  
  Proposed fix: Ranh giới quý được xác định từ dấu thời gian ở phần đầu các khối. Các dấu thời gian này không phải lúc nào cũng tăng theo chiều cao khối.
- **F29** (critical, segment 133): “Ngưỡng … không đạt và cũng không bị bác bỏ” makes the decision rule sound as if it were itself tested. The lower bound does not clear the rule, but the interval does not rule out a share of at least half. “Vận tốc giá trị” also omits that this is spending velocity.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">Phát hiện 3</a> · Phân loại · <b>Chưa xác định</b></span><br>Mô hình chỉ tính thay đổi về cơ cấu độ tuổi dự đoán mức thay đổi đó giải thích 0,54 (0,39–0,96) của mức giảm vận tốc chi tiêu theo giá trị từ giai đoạn 2016–17 đến giai đoạn 2023–25. Cận dưới không đạt ngưỡng ít nhất 0,5, nhưng khoảng ước lượng cũng không loại trừ tỷ phần từ một nửa trở lên; ước lượng điểm đạt ít nhất một nửa trong 12 trên 27 phương án phân tích.
- **F30** (major, segment 134): “Vận tốc giá trị” can be read as the speed at which bitcoin's market value changes, rather than spending velocity measured by bitcoin value.  
  Proposed fix: Replace “vận tốc giá trị” with “vận tốc chi tiêu theo giá trị bitcoin”.
- **F31** (major, segment 161): “Mức giảm vận tốc giá trị … được dự đoán chỉ bởi việc già đi” does not clearly identify either the spending measure or the age-mix-only prediction defining H1.  
  Proposed fix: H1: tỷ phần của mức giảm vận tốc chi tiêu theo giá trị bitcoin từ giai đoạn 2016–17 đến giai đoạn 2023–25 mà mô hình dự đoán nếu chỉ thay đổi cơ cấu độ tuổi.
- **F32** (major, segment 164): “Vận tốc giá trị với cơ cấu cố định” does not identify spending as the measure or age as the composition held fixed.  
  Proposed fix: H2: vận tốc chi tiêu theo giá trị bitcoin khi giữ nguyên cơ cấu độ tuổi, 2023–25 ÷ 2016–17.
- **F33** (major, segment 172): The table heading “Vận tốc giá trị theo cửa sổ” can be read as referring to changes in value rather than value-weighted spending.  
  Proposed fix: Vận tốc chi tiêu theo giá trị bitcoin theo từng giai đoạn (xác định chính xác các đầu ra đã tồn tại vào đầu quý)
- **F34** (major, segment 175): The column label “Riêng việc già đi” hides that the estimate varies the mix of ages, not the spending rates at those ages.  
  Proposed fix: Chỉ thay đổi cơ cấu độ tuổi
- **F35** (major, segment 182): “Bảng "What survives the alternatives"” uses an English-only label for a table on the translated page. Readers cannot reliably match it to a localized heading.  
  Proposed fix: Replace the English-only table name with the exact Vietnamese heading used on the page. If the heading has not yet been localized, use “Kết quả nào còn giữ được khi đổi cách phân tích” in both places.
- **F36** (major, segment 199): “Các coin hiện có” can imply coins that survive to the present. The historical rate is based on coins already in existence at the start of each period.  
  Proposed fix: Nếu đếm từng coin bất kể lượng bitcoin trong đó, các coin đã tồn tại vào đầu mỗi kỳ được chi tiêu ít thường xuyên hơn trước.
- **F37** (major, segment 201): “Phần dư lớn hơn” introduces an unexplained technical label in the reader-facing comparison. “Phí có thể làm chúng rẻ hơn hoặc đắt hơn để di chuyển” can also be read as fees affecting the price of the coins, rather than the cost of moving them.  
  Proposed fix: Use “nhóm coin nhỏ cao hơn +0,22 lần chi tiêu trên mỗi coin mỗi năm so với mức chênh lệch cao hơn trong hai nhóm còn lại, với khoảng ước lượng từ +0,14 đến +0,33” and “Chi phí chuyển các coin này có thể cao hơn hoặc thấp hơn vào những thời điểm khác nhau, tùy theo mức phí.”
- **F38** (critical, segment 204): “Tổng lượng bitcoin … hiện cao hơn” explicitly claims an increase in absolute bitcoin. The English title is ambiguous on that point, but the subtitle and alt text identify the plotted result as a larger share of existing bitcoin.  
  Proposed fix: Tỷ trọng bitcoin trong các coin chưa được chi tiêu (tức chưa được chuyển đi) từ bốn năm trở lên đã tăng
- **F39** (critical, segment 222): “Các lớp trên cùng, tức các coin già nhất, lớn dần” equates the layers with the coins themselves and can imply that the coins grow. The chart shows that the oldest groups account for an increasing share of bitcoin.  
  Proposed fix: Tỷ trọng bitcoin ở các lớp trên cùng, tương ứng với các nhóm coin đã tồn tại lâu nhất, tăng theo thời gian.
- **F40** (major, segment 233): “Các coin hiện có” can make this historical chart sound as if it includes only coins still in existence today.  
  Proposed fix: Nguồn: The Economic Node. Chỉ tính những coin đã tồn tại vào đầu mỗi kỳ; không đếm người.
- **F41** (critical, segment 241): “Mức giảm của lượng bitcoin được chi tiêu” refers to a drop in absolute bitcoin spent. The plotted shares explain a drop in the spending rate relative to existing bitcoin, as specified in the chart title and subtitle.  
  Proposed fix: Biểu đồ chấm, mỗi chấm ứng với một trong 27 cách phân nhóm coin theo độ tuổi. Các chấm đều nằm trong khoảng từ 37% đến 60%, cho biết cơ cấu coin lâu năm hơn có thể giải thích bao nhiêu phần của mức giảm trong tỷ lệ bitcoin được chi tiêu (tức được chuyển đi).
- **F42** (critical, segment 247): The duplicate alt text also uses “lượng bitcoin được chi tiêu” where the chart measures the decline in the rate of spending relative to existing bitcoin.  
  Proposed fix: Biểu đồ chấm, mỗi chấm ứng với một trong 27 cách phân nhóm coin theo độ tuổi. Các chấm đều nằm trong khoảng từ 37% đến 60%, cho biết cơ cấu coin lâu năm hơn có thể giải thích bao nhiêu phần của mức giảm trong tỷ lệ bitcoin được chi tiêu (tức được chuyển đi).
- **F43** (major, segment 263): “Các coin hiện có” can imply present-day survivors, not coins already in existence at the start of the measurement period.  
  Proposed fix: Nguồn: The Economic Node. Chỉ tính những coin đã tồn tại vào đầu mỗi kỳ; không đếm người.
- **F44** (critical, segment 270): “Mỗi đường lưới tăng thêm mười đơn vị” specifies an additive scale. The chart explanation in segment 286 makes clear that the scale increases by a factor of ten at each gridline.  
  Proposed fix: Replace “trên thang đo mà mỗi đường lưới tăng thêm mười đơn vị” with “trên thang đo mà giá trị tại mỗi vạch lưới cao gấp mười lần giá trị tại vạch ngay dưới”.
- **F45** (critical, segment 278): The duplicate alt text repeats “tăng thêm mười đơn vị,” misdescribing the tenfold scale as additive.  
  Proposed fix: Replace “trên thang đo mà mỗi đường lưới tăng thêm mười đơn vị” with “trên thang đo mà giá trị tại mỗi vạch lưới cao gấp mười lần giá trị tại vạch ngay dưới”.
- **F46** (major, segment 286): “Từ trái sang phải, các coin già đi” can make the horizontal axis sound as though it tracks the same coins as they age. It orders distinct age groups. “Thấp hơn … chi tiêu ít hơn” should identify the lower share of bitcoin spent.  
  Proposed fix: Từ trái sang phải là các nhóm coin có độ tuổi tăng dần; đường càng thấp thì tỷ lệ bitcoin được chi tiêu trong nhóm càng thấp.
- **F47** (major, segment 297): “Các coin hiện có” can make the scope sound like a sample of coins that survive to the present rather than the stock in existence at each period's start.  
  Proposed fix: Nguồn: The Economic Node. Chỉ tính những coin đã tồn tại vào đầu mỗi kỳ; không đếm người.
- **F48** (major, segment 299): The repeated chart title places “ở tuổi hai năm” after spending and does not identify two-year-old coins as the historical comparison group.  
  Proposed fix: <b>Gần đây, các coin hai năm tuổi chứa ít bitcoin được chi tiêu (tức được chuyển đi) thường xuyên hơn so với các coin cùng tuổi trong giai đoạn 2013–16.</b>
- **F49** (major, segment 303): “Có thể xuất phát từ việc loại coin nhỏ nào … chứ không phải” makes the distinction between two hypotheses hard to follow and can be read as ruling out faster spending.  
  Proposed fix: Một khả năng là kết quả về các coin chứa ít bitcoin phản ánh những loại coin đang được tạo ra (chẳng hạn do ví thay đổi cách trả tiền thừa, hoặc do có các coin mang dữ liệu), chứ không nhất thiết là các coin tương tự được chi tiêu nhanh hơn.
- **F50** (critical, segment 307): “Không cho biết từng người nắm giữ làm gì” can imply only a lack of individual-level detail. The disclosure is that the result says nothing about what any particular holder does.  
  Proposed fix: Kết quả này không cho biết gì về hành vi của bất kỳ người nắm giữ nào, cũng không đưa ra quan điểm về bitcoin như một khoản đầu tư.
- **F51** (major, segment 321): “Số khối đã đọc” specifies a count. “Blocks read” does not specify a count and can label the range of blocks read.  
  Proposed fix: Các khối đã đọc
- **F52** (critical, segment 337): “Chỉ số dư cuối” can be parsed as a terminal-balance indicator rather than a restriction to terminal balances. This is a limitation of the validation, not a field name or an indicator.  
  Proposed fix: Lần quét cohort toàn chuỗi (khối 0–979.718) được đối chiếu với ảnh chụp UTXO tại khối cuối của lần quét (chỉ đối chiếu số dư cuối kỳ; xem Giới hạn xác thực)
- **F53** (major, segment 362): “Riêng việc già đi và cơ cấu cố định” does not state which composition changes or is held fixed. These are two distinct age-standardized measures.  
  Proposed fix: <a href="/methods/measures/#age-standardised-velocity">Vận tốc chi tiêu chuẩn hóa theo độ tuổi (chỉ thay đổi cơ cấu độ tuổi và giữ nguyên cơ cấu độ tuổi)</a> <span class="muted">(phiên bản 1)</span>

## Could not verify

- In segment 135, “at the start of their 1,000-block bin instead of exactly at quarter starts” reads as the change that moved the estimate from 0.74 to 0.54. Segments 94, 184 and 187 describe the change in the opposite order: from the bin-start proxy to exact quarter-start data. The Vietnamese follows segment 135 as written; the intended wording needs confirmation before either direction is edited.
- The exact displayed Vietnamese headings for the table cited in segment 182 and the chart cited in segment 234 are not identifiable from the supplied segments. The English chart name quoted in segment 234 does not match the apparent chart title in segment 47, so the intended reference and its localized wording need checking.
- The value displayed under “Blocks read” in segment 321 was not supplied, so I could not verify whether the page displays a count or a range.
