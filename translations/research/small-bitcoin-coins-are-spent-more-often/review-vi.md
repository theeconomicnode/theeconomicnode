# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9411264a5eaf4820077c10078366d82d58ca2c5441a405af807c1bee59fe7e38`; 13661 tokens in, 3668 out; about $0.06.

Segments reviewed this round: [2, 118, 201, 241, 247, 337] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Vietnamese description blurs the distinction between how often small coins were spent and how much bitcoin was spent, and it does not say exactly what remains unresolved about coin age.

## Findings

- **F1** (critical, segment 2): “Được chi tiêu … nhiều hơn” can mean that a larger quantity was spent. The English compares how often small coins were spent with how often equally old coins were spent in 2013–16.  
  Proposed fix: Gần đây, các coin nhỏ (những phần bitcoin riêng lẻ có giá trị nhỏ) được chi tiêu (tức được chuyển đi, không nhất thiết là để thanh toán) thường xuyên hơn so với các coin cùng độ tuổi trong giai đoạn 2013–16.
- **F2** (critical, segment 2): “Bitcoin chi tiêu giảm; vai trò của tuổi chưa rõ” does not clearly identify the amount of bitcoin as what fell, and it replaces uncertainty about how much of that fall coin age explains with a vague statement about the role of age.  
  Proposed fix: Lượng bitcoin được chi tiêu ít hơn; chưa xác định được độ tuổi của coin giải thích bao nhiêu phần của mức giảm này.
- **F3** (major, segment 118): “Những gì điều này được đối chiếu và những gì không được đối chiếu” is grammatically unclear and obscures that the referenced section identifies both what the scan was checked against and what it was not checked against.  
  Proposed fix: xem mục “Giới hạn xác thực” để biết lần quét này đã được đối chiếu với những gì và chưa được đối chiếu với những gì
- **F4** (major, segment 201): “Mô hình chi tiêu của coin nhỏ khác với các nhóm kích thước còn lại” compares a spending model with groups of coins. The finding is about a measured difference in how often coins in those groups were spent, not a difference between models.  
  Proposed fix: Kết quả này cho thấy tần suất coin nhỏ được chi tiêu khác với tần suất tương ứng ở các nhóm kích thước còn lại.
- **F5@r2@r3** (critical, segment 101): The bracketed Vietnamese title omits “In 2014–25”. Keeping the dates in the English link does not carry the study period into the Vietnamese title.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu nhiều hơn, nhưng gần đây mức chênh lệch đã thu hẹp]
- **F6@r2@r3** (critical, segment 105): The bracketed Vietnamese title omits “In 2014–25”. The period applies to the cited study, not to this segment’s separate comparison after 2022.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu nhiều hơn, nhưng gần đây mức chênh lệch đã thu hẹp]
- **F1@r1@r2@r3** (major, segment 1): In the standalone title, “được chi tiêu” can be read as being used to make purchases. The study counts movements, including those that are not payments.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?

## Could not verify

- Whether “Giới hạn xác thực” exactly matches the referenced heading, which was not supplied.
- Whether the required first-use glosses in the running text appear in the omitted segments.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 9, 12, 13, 15, 23, 24, 25, 26, 30, 31, 38, 41, 46, 47, 49, 54, 65, 113, 124, 132, 145, 160, 182, 199, 201, 203, 206, 214, 231, 234, 239, 240, 241, 247, 269, 299, 300] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The description changes spending frequency into an ambiguous quantity, several findings and chart texts obscure what the spending rates are measured against, and some methods wording blurs what was counted or how the result was checked.

- **F8** (critical, segment 2): “Được chi tiêu nhiều hơn” can mean that a larger amount of bitcoin was spent. The finding is that small coins were spent more often. The standalone description also leaves “coin nhỏ” unexplained.  
  Proposed fix: Liệu các coin đã tồn tại lâu hơn (coin là một phần bitcoin riêng biệt) có giải thích được vì sao tỷ lệ chi tiêu tính trên lượng bitcoin đã có sẵn giảm không? Chưa xác định: trong giai đoạn 2023–25, các coin chứa ít bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) thường xuyên hơn so với các coin cùng độ tuổi trong giai đoạn 2013–16.
- **F9** (critical, segment 9): “Lượng bitcoin đã tồn tại được chi tiêu ít hơn” can report a smaller absolute amount spent. The finding concerns spending relative to the bitcoin that already existed.  
  Proposed fix: <b>Trong giai đoạn 2023–25, các coin chứa ít bitcoin được chi tiêu thường xuyên hơn so với các coin cùng độ tuổi trong giai đoạn 2013–16, trong khi tỷ lệ chi tiêu tính trên lượng bitcoin đã có sẵn lại thấp hơn; nguyên nhân chưa xác định.</b>
- **F10** (critical, segment 12): “Lượng bitcoin đã tồn tại được chi tiêu ít hơn” can report a smaller absolute amount spent rather than a lower spending rate relative to the existing stock.  
  Proposed fix: Trong giai đoạn 2023–25, các coin chứa ít bitcoin được chi tiêu thường xuyên hơn so với các coin cùng độ tuổi trong giai đoạn 2013–16, trong khi tỷ lệ chi tiêu tính trên lượng bitcoin đã có sẵn lại thấp hơn; nguyên nhân chưa xác định.
- **F11** (major, segment 13): “Gần 100 trên mỗi 100” leaves the unit and denominator unclear in Vietnamese. These are amounts of bitcoin, not counts of coins or spends, and the same denominator applies to both periods.  
  Proposed fix: Tính trên mỗi 100 đơn vị bitcoin đã có sẵn, lượng bitcoin được chi tiêu mỗi năm (một phần được chi tiêu hơn một lần) là gần 100 đơn vị trong giai đoạn 2016–17 và khoảng 63 đơn vị trong giai đoạn 2023–25.
- **F12** (major, segment 23): “Các coin Bitcoin nhỏ” is unclear as a standalone chart title: it does not tell a general reader that “nhỏ” refers to the amount of bitcoin in each coin.  
  Proposed fix: Các coin chứa ít bitcoin được chi tiêu thường xuyên hơn so với các coin cùng độ tuổi trước đây
- **F13** (major, segment 24): “Một cỡ coin” leaves the chart reader to guess what size means. The lines group coins by the amount of bitcoin they contain.  
  Proposed fix: Mỗi đường biểu thị một nhóm coin theo lượng bitcoin trong mỗi coin
- **F14** (critical, segment 25): “Số lần mỗi năm mỗi coin được chi tiêu nhiều hơn” obscures what the chart plots: a difference between annual spend counts per coin, not a count of occasions on which one group exceeded another. “+0,18 mỗi năm” also leaves the unit implicit.  
  Proposed fix: Biểu đồ đường từ năm 2014 đến năm 2026, chia nhóm theo lượng bitcoin trong mỗi coin. Biểu đồ cho thấy chênh lệch giữa số lần chi tiêu mỗi năm trên mỗi coin và số lần tương ứng của các coin cùng độ tuổi trong giai đoạn 2013–16. Với các coin chứa dưới 0,01 bitcoin, chênh lệch dương từ năm 2018 và vào khoảng +0,18 lần mỗi năm trong giai đoạn 2023–25. Với các coin chứa nhiều bitcoin hơn, chênh lệch đạt đỉnh năm 2017 và ở gần hoặc dưới mức bằng không từ năm 2022.
- **F15** (critical, segment 30): “Số lần mỗi năm mỗi coin được chi tiêu nhiều hơn” obscures that the plotted values are differences in annual spend counts per coin. “+0,18 mỗi năm” leaves the counted unit implicit.  
  Proposed fix: Biểu đồ đường từ năm 2014 đến năm 2026, chia nhóm theo lượng bitcoin trong mỗi coin. Biểu đồ cho thấy chênh lệch giữa số lần chi tiêu mỗi năm trên mỗi coin và số lần tương ứng của các coin cùng độ tuổi trong giai đoạn 2013–16. Với các coin chứa dưới 0,01 bitcoin, chênh lệch dương từ năm 2018 và vào khoảng +0,18 lần mỗi năm trong giai đoạn 2023–25. Với các coin chứa nhiều bitcoin hơn, chênh lệch đạt đỉnh năm 2017 và ở gần hoặc dưới mức bằng không từ năm 2022.
- **F16** (critical, segment 47): “Lượng bitcoin đã tồn tại được chi tiêu ... ít hơn” reads as a fall in the absolute amount spent. The chart compares spending relative to the amount of bitcoin already in existence.  
  Proposed fix: Tỷ lệ chi tiêu tính trên lượng bitcoin đã có sẵn thấp hơn trong giai đoạn 2023–25 so với giai đoạn 2016–17
- **F17** (major, segment 49): In isolation, “99 trên mỗi 100” does not clearly identify the denominator as the amount of existing bitcoin. “Các coin cũ hơn” can also suggest older types of coin rather than coins that had existed longer.  
  Proposed fix: Biểu đồ đường từ năm 2012 đến năm 2026 cho thấy mức giảm. Tính trên mỗi 100 đơn vị bitcoin đã có sẵn, lượng bitcoin được chi tiêu trong một năm (một phần được chi tiêu hơn một lần) là khoảng 99 đơn vị trong giai đoạn 2016–17 và khoảng 63 đơn vị trong giai đoạn 2023–25. Các coin đã tồn tại lâu hơn có thể giải thích một phần mức giảm.
- **F18** (major, segment 54): In isolation, “99 trên mỗi 100” does not clearly identify the denominator as the amount of existing bitcoin. “Các coin cũ hơn” can also suggest older types of coin rather than coins that had existed longer.  
  Proposed fix: Biểu đồ đường từ năm 2012 đến năm 2026 cho thấy mức giảm. Tính trên mỗi 100 đơn vị bitcoin đã có sẵn, lượng bitcoin được chi tiêu trong một năm (một phần được chi tiêu hơn một lần) là khoảng 99 đơn vị trong giai đoạn 2016–17 và khoảng 63 đơn vị trong giai đoạn 2023–25. Các coin đã tồn tại lâu hơn có thể giải thích một phần mức giảm.
- **F19** (major, segment 124): “Nằm giữa 0,135 và 0,140” drops “stays,” which says condition (b)'s lower bound remains in that range as block length changes.  
  Proposed fix: cận dưới của điều kiện (b) vẫn nằm trong khoảng từ 0,135 đến 0,140.
- **F20** (critical, segment 124): “Một lần triển khai thứ hai” can read as another run rather than a second implementation. “Nằm khoảng giữa” can be read as near the midpoint rather than anywhere within the reported range.  
  Proposed fix: Kết quả cũng thay đổi theo các lần lấy mẫu ngẫu nhiên: một cách triển khai thứ hai của quy tắc đã đóng băng, sử dụng các lượt lấy mẫu ngẫu nhiên khác, cho cận dưới của điều kiện (a) nằm trong khoảng ước chừng từ 0,045 đến 0,052.
- **F21** (major, segment 132): “Theo giá trị” does not clearly say that the spending measure is value-weighted, and “giá trị của nó” leaves unclear what the four-year-old outputs' shares are calculated against.  
  Proposed fix: <span class="fmeta"><a href="#finding-F2">Phát hiện 2</a> · Quan sát · <b>Được ủng hộ</b></span><br>Vận tốc chi tiêu của lượng bitcoin đã có sẵn, tính theo trọng số giá trị, trung bình khoảng 0,99 mỗi năm trong giai đoạn 2016–17 và 0,63 trong giai đoạn 2023–25; các đầu ra từ bốn năm tuổi trở lên chiếm 21% giá trị của lượng bitcoin này năm 2016 và 39% năm 2025 (19% và 37% khi loại bỏ các coin được chi tiêu trong năm 2009).
- **F22** (critical, segment 145): “Gộp lượng tồn và lượng chi tiêu” reads as pooling amounts spent only. The method pools spend observations and also applies when coins are counted individually.  
  Proposed fix: <b>Tham số tham chiếu:</b> để tính tỷ lệ chi tiêu theo nhóm tuổi (hazard) và cơ cấu độ tuổi của giai đoạn cơ sở, chúng tôi gộp dữ liệu về lượng tồn và các lần chi tiêu từ các quý trong giai đoạn đó.
- **F23** (major, segment 160): “Điểm bắt đầu của ngăn” sounds like the start of a physical compartment and does not match the term used for this same approximation in segments 120 and 182.  
  Proposed fix: Lần chạy đầu tiên (dùng phép xấp xỉ lấy thời điểm bắt đầu nhóm khối làm mốc)
- **F24** (critical, segment 199): “Vào đầu mỗi kỳ” adds an unspecified sampling cutoff. The English says only “existing coins.”  
  Proposed fix: Nếu đếm từng coin một, bất kể lượng bitcoin trong đó, các coin đã có sẵn được chi tiêu với tần suất thấp hơn trước đây.
- **F25** (major, segment 199): “Tỷ lệ theo số lần” describes a count of spends but does not identify what distinguishes this measure: it is calculated per coin, regardless of the amount of bitcoin in each coin.  
  Proposed fix: (tần suất tính trên mỗi coin là 0,60 và 0,47, lần lượt là trung bình của chuỗi hằng năm "count_all" trong outputs/yearly.csv)
- **F26** (critical, segment 201): “Nằm khoảng giữa 0,045 và 0,052” can mean near the midpoint. The English reports a range for the lower bound.  
  Proposed fix: Một lần chạy thứ hai với các lượt lấy mẫu ngẫu nhiên khác cho cận dưới này nằm trong khoảng ước chừng từ 0,045 đến 0,052.
- **F27** (major, segment 203): “Các coin già đi” uses human ageing language and suggests that the finding tracks individual coins growing older. The figures describe the age distribution of the existing stock.  
  Proposed fix: Trong cùng quãng thời gian đó, độ tuổi của các coin nhìn chung cao hơn:
- **F28** (major, segment 234): “Coin già đi” and “riêng việc già đi” obscure that the first comparison changes the age mix while keeping age-specific spending frequencies fixed. “Được chi tiêu ít hơn” in the explanation of the second comparison can mean a smaller amount rather than a lower frequency.  
  Proposed fix: Để xem phần nào của mức giảm có thể giải thích chỉ bằng việc các coin có độ tuổi cao hơn, chúng tôi thực hiện hai phép so sánh. <b>Thứ nhất, chỉ thay đổi độ tuổi</b> (câu hỏi thứ hai, về các coin đã tồn tại lâu hơn): nếu các coin ở từng độ tuổi vẫn được chi tiêu với đúng tần suất như trong giai đoạn 2013–16 và chỉ cơ cấu độ tuổi thay đổi, thì tỷ lệ hằng năm sẽ giảm từ 0,79 xuống 0,60, tức khoảng 54% mức giảm thực tế. <b>Thứ hai, giữ nguyên cơ cấu độ tuổi</b> (câu hỏi thứ nhất, về các coin ở một độ tuổi nhất định): giả sử cơ cấu độ tuổi của các coin vẫn như trong giai đoạn 2013–16 và chỉ tần suất chi tiêu ở mỗi độ tuổi thay đổi. Phép so sánh này cho thấy các coin cùng độ tuổi có được chi tiêu với tần suất thấp hơn trước đây hay không. Biểu đồ "Tỷ lệ chi tiêu tính trên lượng bitcoin đã có sẵn thấp hơn trong giai đoạn 2023–25 so với giai đoạn 2016–17" trong bài viết cho thấy cả hai.
- **F29** (major, segment 239): “Các coin già đi” uses human ageing language in a standalone chart title. The comparison is about a shift toward coins that have existed longer.  
  Proposed fix: Cơ cấu coin chuyển về các nhóm có độ tuổi cao hơn có thể giải thích từ 37% đến 60% mức giảm của lượng bitcoin được chi tiêu
- **F30** (major, segment 240): “Tỷ lệ mức giảm” can be read as the rate of decline itself, rather than the share of that decline that older coins could explain. “Coin già hơn” also obscures that age means time in existence.  
  Proposed fix: Phần trong mức giảm của lượng bitcoin được chi tiêu mà các coin đã tồn tại lâu hơn có thể giải thích, theo ba cách phân nhóm tuổi
- **F31** (major, segment 269): “Các coin chứa nó” has an unclear reference, and “tỷ lệ bitcoin được chi tiêu ... theo” can read as a breakdown of all bitcoin spent rather than the spending share within each age group.  
  Proposed fix: Tỷ lệ bitcoin được chi tiêu trong một năm ở từng nhóm coin phân theo thời gian chưa được chi tiêu, trong ba giai đoạn
- **F32** (major, segment 299): “Trên mức không” does not clearly name the difference being plotted, and “không nằm trên mức không ở mọi năm” can be read as saying the small-coin line was never above zero. The English says it was not above zero in every year.  
  Proposed fix: <b>Các coin chứa ít bitcoin được chi tiêu thường xuyên hơn so với các coin cùng độ tuổi trước đây.</b> Mỗi đường biểu thị một nhóm theo lượng bitcoin trong mỗi coin. Chênh lệch dương nghĩa là các coin trong nhóm được chi tiêu thường xuyên hơn so với các coin cùng độ tuổi trong giai đoạn 2013–16; chênh lệch âm nghĩa là tần suất chi tiêu thấp hơn. Không phải năm nào chênh lệch của nhóm coin chứa ít bitcoin cũng dương (năm 2017, chênh lệch hơi âm). Chênh lệch âm vào các năm 2014, 2015 và 2017, và dương vào mọi năm từ 2018 trở đi (+0,21 vào năm 2025). Chấm rỗng: dữ liệu năm 2026 chỉ đến ngày 11 tháng 12, chưa đủ cả năm.
- **F33** (critical, segment 300): The opening “Lượng bitcoin ... được chi tiêu ... ít hơn” can be read as an absolute-volume finding. The caption also introduces “giai đoạn cơ sở” before saying what period it means and drops the plain-language label for the first comparison.  
  Proposed fix: <b>Tỷ lệ chi tiêu tính trên lượng bitcoin đã có sẵn thấp hơn trong giai đoạn 2023–25 so với giai đoạn 2016–17.</b> Nếu giữ nguyên tần suất chi tiêu ở từng độ tuổi, riêng thay đổi về cơ cấu độ tuổi của các coin sẽ giải thích khoảng một nửa mức giảm (khoảng ước lượng từ 39% đến 96%). Đường màu cam là kết quả quan sát được. Đường xám đứt nét là phép so sánh thứ nhất, chỉ xét thay đổi về cơ cấu độ tuổi: mức chi tiêu dự tính theo cơ cấu độ tuổi thực tế nếu các coin ở từng độ tuổi được chi tiêu với tần suất như trong giai đoạn 2013–16. Đường xám nhạt là phép so sánh thứ hai, giữ nguyên cơ cấu độ tuổi: cơ cấu độ tuổi của các coin vẫn như trong giai đoạn 2013–16, còn mức chi tiêu ở từng độ tuổi có thể thay đổi. Vùng tô bóng: hai giai đoạn chúng tôi đã so sánh. Chấm rỗng: dữ liệu năm 2026 chỉ đến ngày 11 tháng 12, chưa đủ cả năm.

## Minimal-diff review, 2027-01-01

Segments [101, 105, 316, 317] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Both Vietnamese citations omit the study period and turn a finding about the share of bitcoin value moved into a finding about how often coins moved.

- **F34** (critical, segment 101): The bracketed title omits “In 2014–25,” and “được chi tiêu thường xuyên hơn” changes the measure from the share of value moved to the frequency of coin movements. That also blurs the distinction between the two studies in the next sentence.  
  Proposed fix: Replace only the bracketed title with: [Trong giai đoạn 2014–25, tỷ lệ giá trị được chi tiêu cao hơn ở các coin chứa nhiều bitcoin, nhưng gần đây chênh lệch đã thu hẹp]
- **F35** (critical, segment 105): The bracketed title omits “In 2014–25,” and “được chi tiêu thường xuyên hơn” makes the linked study sound as though it measured the same frequency that the question contrasts with how much bitcoin moved.  
  Proposed fix: Replace only the bracketed title with: [Trong giai đoạn 2014–25, tỷ lệ giá trị được chi tiêu cao hơn ở các coin chứa nhiều bitcoin, nhưng gần đây chênh lệch đã thu hẹp]
