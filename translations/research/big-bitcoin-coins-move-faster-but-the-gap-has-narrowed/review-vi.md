# Translation review: /vi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `75ba1b585759f25a32286e8285dc8cb234f17c4cf16f4b227b16c1a57ebaea9a`; 37428 tokens in, 15044 out; about $0.11.

## Verdict

Only after the fixes below. The Vietnamese changes the strength of several findings and blurs distinctions between coin size and turnover, spending volume and spending rate, and data retained versus data withheld for a test. The statistical conditions, chart labels, and audit disclosures need to convey those distinctions before publication.

## Findings

- **F1** (major, segment 1): “Coin lớn” omits “bitcoin,” leaving the subject of the standalone title unspecified.  
  Proposed fix: Coin bitcoin cỡ lớn di chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp
- **F2** (critical, segment 2): “Tần suất chi tiêu” replaces the broader “how often it moves,” “nhanh hơn” drops “far,” and “54 lần” drops “about.” The question also omits the predictive sense of “predict.”  
  Proposed fix: Có thể dự đoán tần suất di chuyển của một coin bitcoin dựa vào kích thước của nó không? Trong giai đoạn 2014–2025, coin lớn luân chuyển nhanh hơn nhiều, nhưng mức chênh lệch đã giảm từ khoảng 54 lần xuống còn 6,5 lần trong giai đoạn 2023–25.
- **F3** (major, segment 4): “Coin lớn” omits “bitcoin” from the article heading.  
  Proposed fix: Coin bitcoin cỡ lớn di chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp
- **F4** (major, segment 18): “Cộng tất cả coin được tạo ra và được chi tiêu” reads as adding created and spent coins together, possibly as counts, rather than tallying the bitcoin added to and removed from holdings.  
  Proposed fix: Do đó, bằng cách cộng lượng bitcoin trong mọi coin được tạo ra và trừ lượng bitcoin trong mọi coin đã chi tiêu kể từ khối đầu tiên, chúng tôi biết mỗi nhóm nắm giữ bao nhiêu bitcoin vào từng ngày.
- **F5** (critical, segment 19): “Nắm giữ vào một ngày trung bình” can mean holdings on a representative day. The denominator is average daily holdings.  
  Proposed fix: Đó là lượng bitcoin được chi tiêu từ một nhóm kích thước trong một năm, chia cho lượng bitcoin mà nhóm đó nắm giữ trung bình mỗi ngày trong năm đó.
- **F6** (major, segment 21): “Khoảng cách kích thước” reads as a difference in coin sizes rather than a difference in turnover between size bands.  
  Proposed fix: Chênh lệch vòng quay rõ rệt giữa các nhóm kích thước, năm này qua năm khác
- **F7** (critical, segment 22): “Rất nhanh” strengthens “quickly.” Also, “cùng một tỷ lệ các loại giao dịch” can suggest a single ratio instead of the same distribution of transaction types for every size band.  
  Proposed fix: Khi một khoản thanh toán lớn tạo ra khoản tiền thừa lớn, hoặc một dịch vụ gom nhiều coin thành một, các coin lớn được tạo ra và chi tiêu nhanh. […] Khi chuẩn hóa mọi nhóm kích thước theo cùng một cơ cấu các loại giao dịch, chênh lệch về tuổi thu hẹp từ khoảng 14 lần xuống khoảng 5 lần.
- **F8** (critical, segment 23): “Khoảng cách khép lại” suggests that the gap disappeared. Here “the gap closed” refers to the substantial narrowing shown in the results, not elimination.  
  Proposed fix: Từng năm: nhóm giữa chậm lại, chênh lệch thu hẹp
- **F9** (major, segment 36): “Được giữ lại đến khi kiểm định” can mean the data were retained, without conveying that they were set aside before the test.  
  Proposed fix: *Dữ liệu năm 2026 đến ngày 8 tháng 12 được để riêng cho đến khi kiểm định; số liệu được quy đổi theo năm.
- **F10** (major, segment 48): “Được giữ lại đến khi kiểm định” can mean the data were retained, without conveying that they were set aside before the test.  
  Proposed fix: *Dữ liệu năm 2026 đến ngày 8 tháng 12 được để riêng cho đến khi kiểm định; số liệu được quy đổi theo năm.
- **F11** (major, segment 49): “Nhanh hơn khoảng cùng một bội số” obscures the heatmap legend: each darker step multiplies turnover by approximately the same factor.  
  Proposed fix: Mỗi bậc đậm hơn tương ứng với mức tăng vòng quay theo một hệ số gần như không đổi.
- **F12** (critical, segment 53): “Khoảng cách kích thước,” “2023–25 vẫn nhỏ hơn,” and “khoảng cách giữa giai đoạn cao nhất và thấp nhất” leave it unclear what is being compared. The 6-to-11 figure is the ratio of the largest to the smallest period-level turnover gap, not the turnover gap between the two coin bands in a single period.  
  Proposed fix: Khi chia mười hai năm thành ba giai đoạn, chênh lệch vòng quay giữa các nhóm kích thước thu hẹp mạnh ở giai đoạn cuối. […] Thứ tự của hai giai đoạn đầu đảo ngược, nhưng theo cả hai cách tính, chênh lệch trong 2023–25 vẫn nhỏ hơn nhiều. Ngay cả khi tính đến mức độ dao động do từng tháng cụ thể, tỷ số giữa mức chênh lệch lớn nhất và nhỏ nhất trong ba giai đoạn vẫn vào khoảng 6 đến 11 lần.
- **F13** (major, segment 54): “Khoảng cách kích thước” makes it sound as if the coin sizes themselves became more similar.  
  Proposed fix: Chênh lệch vòng quay giữa các nhóm kích thước đã thu hẹp sau 2022
- **F14** (major, segment 74): “Kích thước đó đã thay đổi nhiều” says the coin size changed. The dots show a change in turnover within the same size band.  
  Proposed fix: Các chấm cách xa nhau cho thấy vòng quay của nhóm kích thước đó thay đổi nhiều giữa các giai đoạn.
- **F15** (major, segment 76): “Khoảng cách kích thước không phải là một đặc điểm cố định” can be read as saying that the size bands or their boundaries are not fixed. The finding is that the difference in turnover is not fixed.  
  Proposed fix: Nhưng mức chênh lệch vòng quay thay đổi rất nhiều, nên chênh lệch này không phải là một đặc điểm cố định của hệ thống.
- **F16** (critical, segment 78): “Ngay sau khi” changes “soon after” to “immediately after,” a stronger timing claim. “Những nơi khác” also attributes the description to places rather than to other sources.  
  Proposed fix: Việc các coin rất lớn được chi tiêu không lâu sau khi được tạo ra góp phần đáng kể vào mức hoạt động đó. […] Việc các coin rất lớn di chuyển nhanh có thể giống với sự luân chuyển nội bộ trong các ví của sàn giao dịch và đơn vị lưu ký mà <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> và các nguồn khác mô tả.
- **F17** (critical, segment 80): “Tỷ trọng chi tiêu … đến từ” obscures the denominator and can suggest a share of spending events. “Của chúng” does not clearly identify the coins whose mean age is shown.  
  Proposed fix: Phần do các coin từ 10.000 BTC trở lên đóng góp vào tổng lượng bitcoin đã chi tiêu từ các coin từ 100 BTC trở lên, cùng tuổi trung bình khi chi tiêu của nhóm từ 10.000 BTC trở lên
- **F18** (critical, segment 81): “Tỷ trọng toàn bộ chi tiêu” does not clearly identify the share as a share of bitcoin value, and “của chúng” leaves the age cohort unclear.  
  Proposed fix: Các cột: phần do các coin từ 10.000 BTC trở lên đóng góp vào tổng lượng bitcoin đã chi tiêu từ các coin 100+ BTC: 5% trong 2014-19, 54% trong 2020-22, 14% trong 2023-25, 22% trong năm 2026 đến ngày 8 tháng 12. Tuổi trung bình khi chi tiêu của các coin từ 10.000 BTC trở lên: 31 ngày, 0,7 ngày, 19 ngày, 11 ngày.
- **F19** (critical, segment 86): “Tỷ trọng toàn bộ chi tiêu” does not clearly identify the share as a share of bitcoin value, and “của chúng” leaves the age cohort unclear.  
  Proposed fix: Các cột: phần do các coin từ 10.000 BTC trở lên đóng góp vào tổng lượng bitcoin đã chi tiêu từ các coin 100+ BTC: 5% trong 2014-19, 54% trong 2020-22, 14% trong 2023-25, 22% trong năm 2026 đến ngày 8 tháng 12. Tuổi trung bình khi chi tiêu của các coin từ 10.000 BTC trở lên: 31 ngày, 0,7 ngày, 19 ngày, 11 ngày.
- **F20** (major, segment 91): “Tỷ trọng toàn bộ bitcoin … đến từ” obscures the distinction between the subset in the numerator and the total in the denominator.  
  Proposed fix: <b>Cách đọc:</b> mỗi cột cho biết các coin từ 10.000 BTC trở lên đóng góp bao nhiêu phần trong tổng lượng bitcoin đã chi tiêu từ các coin từ 100 BTC trở lên. Bên dưới mỗi cột là tuổi trung bình của các coin từ 10.000 BTC trở lên khi được chi tiêu, tính với trọng số như nhau cho mỗi coin.
- **F21** (major, segment 95): “Các kích thước coin tiến lại gần nhau” suggests the amounts in the size bands converged. The comparison is between the bands' turnover rates.  
  Proposed fix: Sau 2022, vòng quay của các nhóm kích thước coin xích lại gần nhau, không chỉ ở những nhóm lớn nhất.
- **F22** (major, segment 96): “Coin lớn và coin nhỏ hội tụ” does not say what converged and can suggest that the coins' sizes converged.  
  Proposed fix: Vòng quay của coin lớn và coin nhỏ xích lại gần nhau
- **F23** (critical, segment 98): “Khoảng cách từ trên xuống dưới theo đường khớp” can be read as vertical distance on the chart. The multiples are fitted turnover ratios between the largest and smallest size bands.  
  Proposed fix: Các đường xích lại gần nhau trong 2023-25: tỷ số vòng quay giữa nhóm lớn nhất và nhóm nhỏ nhất, tính theo đường xu hướng khớp với dữ liệu, lần lượt là 54 lần, 38 lần và 6,5 lần.
- **F24** (critical, segment 107): “Khoảng cách từ trên xuống dưới theo đường khớp” does not identify the multiples as fitted turnover ratios between the two extreme size bands.  
  Proposed fix: Tỷ số vòng quay giữa nhóm lớn nhất và nhỏ nhất, tính theo đường xu hướng khớp với dữ liệu: 54× trong 2014–19, 38× trong 2020–22, 6,5× trong 2023–25.
- **F25** (critical, segment 108): “Khoảng cách từ trên xuống dưới theo đường khớp” can be read as vertical distance on the chart. The multiples are fitted turnover ratios between the largest and smallest size bands.  
  Proposed fix: Các đường xích lại gần nhau trong 2023-25: tỷ số vòng quay giữa nhóm lớn nhất và nhóm nhỏ nhất, tính theo đường xu hướng khớp với dữ liệu, lần lượt là 54 lần, 38 lần và 6,5 lần.
- **F26** (critical, segment 117): “Khoảng cách từ trên xuống dưới theo đường khớp” does not identify the multiples as fitted turnover ratios between the two extreme size bands.  
  Proposed fix: Tỷ số vòng quay giữa nhóm lớn nhất và nhỏ nhất, tính theo đường xu hướng khớp với dữ liệu: 54×, 38×, 6,5×.
- **F27** (critical, segment 120): “Tăng khoảng từ 2,7 đến 4,6 lần” can be read as an increment rather than a final-to-initial multiple. “Điều đó giải thích” also risks turning the accounting decomposition into the causal explanation the preceding sentence disclaims.  
  Proposed fix: Với các coin từ 0,001 đến 1 BTC, lượng nắm giữ tăng lên khoảng 2,7 đến 4,6 lần mức ban đầu. Theo phép phân tách này, phần tăng đó chiếm khoảng một nửa mức giảm vòng quay, hoặc hơn.
- **F28** (critical, segment 122): “Quy luật” strengthens “pattern” in both statements limiting the scope of the 2026 check.  
  Proposed fix: Phép kiểm tra này dễ vượt qua: mức của 2023–25 vốn đã thấp hơn ngưỡng rất nhiều, nên kết quả cho thấy chưa có sự trở lại mức hoạt động cao trước đây, chứ không phải là một phép kiểm định mới đối với xu hướng đã quan sát. Các coin nhỏ nhất vẫn ở mức khoảng 2 lần mỗi năm, như trong 2023–25. Phép kiểm tra này chỉ xem xét mức vòng quay của một nhóm, không kiểm tra toàn bộ xu hướng giữa các nhóm kích thước, và không thể loại trừ một đợt tăng ngắn trong năm.
- **F29** (major, segment 125): “Được giữ lại đến khi kiểm định” does not clearly distinguish data set aside for the test from data merely retained.  
  Proposed fix: … và 18,0 trong năm 2026 đến ngày 8 tháng 12. Dữ liệu năm 2026 được để riêng cho đến khi kiểm định.
- **F30** (major, segment 126): “Được giữ lại” in this standalone label reads as “retained,” not “held out.”  
  Proposed fix: 2026 (dữ liệu để riêng cho phép kiểm định)
- **F31** (major, segment 128): “Được giữ lại đến khi kiểm định” does not clearly distinguish data set aside for the test from data merely retained.  
  Proposed fix: … và 18,0 trong năm 2026 đến ngày 8 tháng 12. Dữ liệu năm 2026 được để riêng cho đến khi kiểm định.
- **F32** (major, segment 129): “Được giữ lại” in this standalone label reads as “retained,” not “held out.”  
  Proposed fix: 2026 (dữ liệu để riêng cho phép kiểm định)
- **F33** (critical, segment 133): “Quy luật” upgrades the observed “pattern” to a rule, despite the explicit limitation about an incomplete year.  
  Proposed fix: Kết quả này phù hợp với khả năng xu hướng quan sát được trong 2023–25 tiếp diễn đến hết ngày 8 tháng 12 năm 2026, nhưng một năm chưa trọn vẹn không thể xác lập rằng xu hướng đó đã tiếp diễn.
- **F34** (critical, segment 135): “Một nhóm có vẻ sôi động” adds “appears.” The limitation applies even to a group with measured high turnover, not merely one that appears active.  
  Proposed fix: Một nhóm có vòng quay cao vẫn có thể chứa nhiều coin không bao giờ di chuyển.
- **F35** (critical, segment 136): “Giá đóng cửa trung bình hằng ngày của mỗi năm” blurs the averaging period. The conversion uses the average of each year's daily closing prices.  
  Proposed fix: Tính theo trung bình các mức giá đóng cửa hằng ngày trong từng năm, 1.000–10.000 sats trị giá khoảng nửa cent đến năm cent vào năm 2014 và khoảng 1 đến 10 đô la Mỹ vào năm 2025.
- **F36** (major, segment 141): “Các mặc định chọn coin và tiền thừa” obscures that these are wallet settings. “Gom giao dịch theo lô” suggests grouping already separate transactions rather than batching payments in one transaction.  
  Proposed fix: Các thiết lập mặc định của ví về cách chọn coin và xử lý tiền thừa, việc gộp nhiều khoản thanh toán vào một giao dịch, việc hợp nhất (gộp nhiều coin nhỏ thành một) và biến động giá làm dịch chuyển các số tiền giữa những nhóm có ranh giới cố định tính bằng bitcoin cũng có thể làm chênh lệch thu hẹp.
- **F37** (critical, segment 142): “Vì được chi tiêu ít hơn” can mean the largest coins were spent less often. The decomposition attributes their slower turnover mostly to a fall in the amount of bitcoin spent.  
  Proposed fix: Phép phân tách này làm rõ được phần nào: vòng quay của các nhóm cỡ trung giảm phần lớn vì lượng bitcoin nắm giữ trong đó tăng, còn vòng quay của các nhóm lớn nhất giảm chủ yếu vì lượng bitcoin được chi tiêu từ các nhóm này giảm.
- **F38** (major, segment 144): “Số dư dùng để giao dịch” can mean trading balances or balances used for any on-chain transaction; “working balances” refers back to money held for paying. “Các thực thể được ước tính nắm giữ nhiều coin hơn” also attaches the estimate to the size of their holdings rather than to the identification of the entities.  
  Proposed fix: Replace “số dư dùng để giao dịch” with “số dư dùng để thanh toán” and “các thực thể được ước tính nắm giữ nhiều coin hơn di chuyển chúng nhanh hơn” with “trong số các thực thể được xác định bằng ước tính, những thực thể nắm giữ nhiều coin hơn luân chuyển coin nhanh hơn”.
- **F39** (critical, segment 146): “Ngay sau khi” makes “soon after” an assertion of immediate spending.  
  Proposed fix: Giai đoạn có vòng quay cao nhất của nhóm coin lớn nhất ghi nhận một đợt các coin rất lớn được chi tiêu không lâu sau khi được tạo ra.
- **F40** (critical, segment 147): “Khoảng cách kích thước” puts the change in the sizes themselves, and “giới hạn phạm vi mà đỉnh … dựa vào” obscures that the study estimates a bound on the largest coins' contribution.  
  Proposed fix: Nghiên cứu cho thấy chênh lệch vòng quay giữa các nhóm kích thước đã thu hẹp mạnh trong 2023–25. Nghiên cứu cũng xác định được cận trên cho mức đóng góp của các coin lớn nhất vào đỉnh vòng quay trong 2020–22.
- **F41** (critical, segment 152): “Quy luật” is stronger than “pattern.” “Người nắm giữ lớn” also leaves implicit that these are holders of large amounts, not holders of large individual coins.  
  Proposed fix: Coin lớn di chuyển không đồng nghĩa với việc những người nắm giữ nhiều bitcoin đang chi tiêu, và xu hướng quan sát được trong một giai đoạn có thể không lặp lại ở giai đoạn sau.
- **F42** (major, segment 155): The definition leaves “unspent transaction output” untranslated instead of using the glossary term and uses “dùng hết nguyên vẹn,” which can sound as though something survives intact after being used up.  
  Proposed fix: Một phần bitcoin riêng biệt: một số tiền được tạo ra trong một giao dịch và được dùng hết trong một giao dịch sau đó. (Về mặt kỹ thuật, đó là một đầu ra (output) chưa được chi tiêu của giao dịch.) Số dư của một ví thường gồm nhiều coin.
- **F43** (major, segment 163): “Tổng số” can refer only to counts. The disclosure applies to all published daily totals, including totals of bitcoin amounts.  
  Proposed fix: Không. Chúng tôi chỉ công bố số liệu tổng hợp theo ngày cho từng nhóm kích thước. Không địa chỉ, giao dịch hay người nắm giữ nào được xác định.
- **F44** (critical, segment 178): “Thông báo về bất kỳ chỉnh sửa nào” promises a notice for any edit. The English promises notice of any correction, not every edit.  
  Proposed fix: Mỗi tuần một email, chỉ vào những tuần có ấn phẩm mới, cộng với thông báo mỗi khi có đính chính.
- **F45** (critical, segment 183): “Tổng lượng tồn cuối ngày của giai đoạn đó” can read as the stock at the end of the period rather than the sum over all days. “Tỷ số trên-dưới theo đường khớp” does not identify the two bands, and the opening uses “output” without the glossary term.  
  Proposed fix: Use “đầu ra (output)” for “output.” Write the formula as “Vòng quay giá trị = 365,25 × số sats được chi tiêu trong một giai đoạn ÷ tổng các mức tồn cuối ngày của tất cả các ngày trong giai đoạn đó.” For H2 use “tỷ số vòng quay giữa nhóm lớn nhất và nhóm nhỏ nhất theo đường xu hướng khớp với dữ liệu (hàm exp áp dụng cho tích của 7 và độ dốc của ln vòng quay qua b1–b8)”.
- **F46** (critical, segment 185): “Dấu ngược nhau” says the observed signs were opposite to each other. The claim is that the sign of each observed relationship was opposite to its prediction.  
  Proposed fix: P09 (dự đoán theo tiền giấy không được ủng hộ: dấu của từng mối liên hệ quan sát được đều ngược với dự đoán)
- **F47** (major, segment 186): “Output” and “full node” in the coverage and provenance label omit the Vietnamese glossary terms.  
  Proposed fix: Use “mọi đầu ra (output) được tạo ra và được chi tiêu” and “Dữ liệu từ nút đầy đủ (full node) của chính chúng tôi”.
- **F48** (major, segment 188): “Output tiền thừa” omits the glossary term in a limitation that distinguishes change outputs from economic transfers.  
  Proposed fix: các đầu ra (output) trả lại tiền thừa
- **F49** (critical, segment 191): “Lặp lại, hạn chế hoặc bác bỏ” obscures the status criteria: later evidence can replicate the finding, qualify its scope, or contradict it without necessarily disproving it. “Quy luật” also strengthens “pattern” in the definition of interpretation.  
  Proposed fix: … còn diễn giải nêu ý nghĩa của xu hướng quan sát được. Trạng thái chỉ thay đổi khi bằng chứng về sau tái lập một phát hiện, cho thấy cần giới hạn phạm vi của phát hiện đó, hoặc mâu thuẫn với phát hiện đó; báo cáo này không bao giờ được viết lại.
- **F50** (major, segment 192): “Kích thước output” omits the glossary term in a finding that specifically reports turnover by transaction output size.  
  Proposed fix: kích thước đầu ra (output)
- **F51** (major, segment 195): “Có điều kiện” implies a conditional status rather than a finding qualified by exceptions. “Thứ tự chỉ tăng chặt chẽ” does not clearly identify what increased strictly.  
  Proposed fix: <span class="fmeta"><a href="#finding-F3">F3</a> · Quan sát · <b>Có giới hạn</b></span><br>Trong mọi năm, nhóm nhỏ nhất có vòng quay thấp nhất và nhóm lớn nhất có vòng quay cao hơn nhóm nhỏ nhất; vòng quay chỉ tăng nghiêm ngặt theo thứ tự kích thước trong các năm 2016, 2017 và 2019 (kết quả khám phá).
- **F52** (critical, segment 196): “Già hơn 4,78 lần” and “già hơn 4,40 lần” can read as increments above the reference ages. The figures are age ratios.  
  Proposed fix: <span class="fmeta"><a href="#finding-F4">F4</a> · Quan sát · <b>Được ủng hộ</b></span><br>Trong 2014–2025, khi giữ cố định cơ cấu các loại giao dịch, tuổi khi chi tiêu của các coin 1.000–9.999 sats bằng 4,78 lần tuổi khi chi tiêu của các coin từ 100 BTC trở lên (khoảng 95%: 3,91–5,99; tỷ số chưa điều chỉnh: 13,9). Trong các lần gửi đơn giản chỉ dùng một đầu vào, tỷ số này là 4,40 (2,89–7,16).
- **F53** (major, segment 198): “Có điều kiện” makes the result label sound conditional rather than qualified by the limitations stated below it.  
  Proposed fix: <b>Có giới hạn</b>
- **F54** (critical, segment 200): “Tỷ số vòng quay trên-dưới theo đường khớp” does not clearly identify the fitted comparison as the largest band divided by the smallest band.  
  Proposed fix: Tỷ số vòng quay giữa nhóm lớn nhất và nhóm nhỏ nhất, tính theo đường xu hướng khớp với dữ liệu, là 53,9 (2014–19), 38,5 (2020–22) và 6,5 (2023–25); max ÷ min là 8,3 (5,9–11,3).
- **F55** (critical, segment 201): “Có trọng số theo coin” does not specify that each coin has equal weight, rather than weighting by the bitcoin value of the coin.  
  Proposed fix: (tuổi trung bình 0,7 ngày, với trọng số như nhau cho mỗi coin)
- **F56** (critical, segment 204): “Có trọng số theo coin” leaves the table's basis of weighting ambiguous.  
  Proposed fix: Vòng quay giá trị mỗi năm; tuổi trung bình khi chi tiêu tính theo ngày, với trọng số như nhau cho mỗi coin.
- **F57** (critical, segment 231): “Tỷ số trên-dưới theo đường khớp” obscures the endpoints of the tested statistic. “Exp của 7 × độ dốc” also leaves the scope of the exponential unclear.  
  Proposed fix: H2 sự phụ thuộc vào thời kỳ: tỷ số vòng quay giữa nhóm lớn nhất và nhóm nhỏ nhất theo đường xu hướng khớp với dữ liệu (hàm exp áp dụng cho tích của 7 và độ dốc của ln vòng quay qua b1–b8) khác nhau từ 2 lần trở lên giữa các giai đoạn (cận dưới 95% của max ÷ min)
- **F58** (critical, segment 237): “Ngoài phần khám phá” can mean outside an exploratory section of the report. The qualification is that the data were not part of the exploration.  
  Proposed fix: H4 năm 2026 đến ngày 8 tháng 12 (mô tả, dùng dữ liệu chưa được xem trong giai đoạn khám phá): vòng quay b8 ≤ một nửa mức của 2020–22
- **F59** (critical, segment 240): “Tuổi trung bình có trọng số theo coin” does not distinguish equal weight per coin from weighting by value. “Ngăn 1.000 khối” also obscures that creation dates are assigned to ranges of blocks.  
  Proposed fix: Use “vì dữ liệu toàn chuỗi chỉ ghi nhận thời điểm tạo coin theo khoảng 1.000 khối và thời điểm chi tiêu theo tháng” and “tuổi trung bình khi chi tiêu là 31, 0,7 và 19 ngày, với trọng số như nhau cho mỗi coin”.
- **F60** (major, segment 241): “Được ủng hộ” and “đúng” replace the literal values written by the script. This makes the disclosure unusable for identifying those values in the original machine-readable output.  
  Proposed fix: … khi đó tập lệnh phân tích đã ghi "supported" cho H3 và "true" cho phép kiểm tra thứ cấp.
- **F61** (critical, segment 242): “Đếm theo ngày lẻ” can mean counting odd-numbered days or leftover whole days. The original bounds count fractions of a day.  
  Proposed fix: Các cận ban đầu tính cả phần lẻ của ngày, trong khi mẫu số của nhóm 100+ BTC dùng lượng nắm giữ cuối ngày.
- **F62** (critical, segment 248): “Ba output coinbase đầu tiên” says these were the first three coinbase outputs; “early” does not say that. “Có thể chi tiêu từ 1.000 sats trở lên” can make 1.000 sats sound like the amount an output can spend rather than the amount it contains. The definition also omits the glossary term.  
  Proposed fix: <b>Coin:</b> một đầu ra (output) của giao dịch, có thể chi tiêu được và chứa ít nhất 1.000 sats, từ bất kỳ giao dịch nào, kể cả giao dịch coinbase. Các đầu ra (output) dữ liệu OP_RETURN (loại script nulldata, bất kể chứa số tiền nào) và các đầu ra (output) có giá trị bằng không không được tính. Ba đầu ra (output) coinbase từ thời kỳ đầu không bao giờ có thể chi tiêu được — đầu ra của khối khởi nguyên và hai đầu ra coinbase bị trùng lặp năm 2010 (tổng cộng 150 BTC) — vẫn được tính vào lượng tồn của nhóm 10–100 BTC, chiếm 0,003% lượng tồn của nhóm này và không làm thay đổi kết quả nào.
- **F63** (critical, segment 250): “Không có nhóm-ngày nào âm” leaves unclear what must not be negative. The stop rule concerns reconstructed stock for each size band on each day.  
  Proposed fix: T0: lượng tồn dựng lại nằm trong khoảng từ 99,9% đến 100% lượng phát hành tại khối 979.414, và lượng tồn không âm ở bất kỳ nhóm nào vào bất kỳ ngày nào; nếu không thì dừng. Kết quả: đạt (99,9996%).
- **F64** (critical, segment 295): “Được ủng hộ (yếu đi)” can say that support for the finding weakened. The verdict supports a weakening of the age gap.  
  Proposed fix: Được ủng hộ (chênh lệch về tuổi thu hẹp)
- **F65** (major, segment 296): “Chỉ là phía chi tiêu” is unclear about what the adjustment covers, and “độ dốc vẫn còn sau khi tính đến cấu trúc” does not identify transaction construction or the age gradient that survives it.  
  Proposed fix: Use “Loại kết quả được cố định từ trước: <b>xu hướng tuổi khi chi tiêu giảm theo kích thước vẫn còn sau khi điều chỉnh theo cấu trúc giao dịch</b>.” Replace “Đây chỉ là phía chi tiêu; vòng quay (dòng ÷ lượng tồn), thước đo chính của nghiên cứu, không được tính lại ở đây” with “Phép kiểm tra này chỉ xét các coin đã được chi tiêu; ở đây không tính lại vòng quay (lượng chi tiêu ÷ lượng tồn), thước đo chính của nghiên cứu”.
- **F66** (critical, segment 298): “Khoảng cách kích thước” puts the change in the sizes themselves, and “giới hạn phạm vi mà đỉnh … dựa vào” obscures that the study estimates a bound on the largest coins' contribution.  
  Proposed fix: Nghiên cứu cho thấy chênh lệch vòng quay giữa các nhóm kích thước đã thu hẹp mạnh trong 2023–25. Nghiên cứu cũng xác định được cận trên cho mức đóng góp của các coin lớn nhất vào đỉnh vòng quay trong 2020–22.
- **F67** (major, segment 299): “Tự xoay vòng” does not clearly convey internal re-sending; “vận tốc cao hơn” does not identify monetary velocity; and “có tường phí không được tìm kiếm” obscures the scope of the literature search. “Output” and “full node” also bypass the glossary in the descriptions of earlier work.  
  Proposed fix: Use “các đầu ra (output) trả lại tiền thừa”, “kích thước đầu ra (output)”, “nút đầy đủ (full node)”, and “coi việc gửi lại coin trong vòng khoảng một giờ là luân chuyển nội bộ”. Replace “các tác nhân được gom cụm giàu hơn có vận tốc cao hơn” with “các tác nhân được xác định bằng phương pháp gom cụm có tốc độ luân chuyển coin cao hơn nếu nắm giữ nhiều tài sản hơn”. Replace the final clause with “việc tìm kiếm không bao gồm các bảng dữ liệu chỉ truy cập được khi trả phí”.
- **F68** (major, segment 309): “Độ dốc vẫn còn sau khi tính đến cấu trúc” does not identify the age gradient or the transaction-construction adjustment in this standalone audit result.  
  Proposed fix: Đã xong (ngày 12 tháng 12 năm 2026, 19:08 UTC): xu hướng tuổi khi chi tiêu giảm theo kích thước vẫn còn sau khi điều chỉnh theo cấu trúc giao dịch
- **F69** (major, segment 312): “Các phép kiểm tra nghiên cứu trước” can be read as checks performed earlier in this study, not checks of prior work. “Khi mở dữ liệu” also specifies an object that “at opening” does not name.  
  Proposed fix: Rà soát các công trình trước đây: giai đoạn A khi bắt đầu, giai đoạn B trước phép kiểm định theo giai đoạn, và lần rà soát cuối về đóng góp của nghiên cứu
- **F70** (major, segment 318): “Rà soát kỹ thuật các tạo phẩm” makes the review technical rather than identifying technical materials as its subject. The red-team term also omits the glossary form.  
  Proposed fix: Rà soát các sản phẩm kỹ thuật, đội đỏ (red team) AI, rà soát AI bên ngoài đối với phương pháp của phiên bản 1.0
- **F71** (major, segment 319): “Mọi phát hiện đều đã được trả lời” conflates points raised by the reviewer with research findings. The disclosure is that the authors responded to each point from the review.  
  Proposed fix: Đã xong (ngày 10–11 tháng 12 năm 2026); rà soát AI bên ngoài đối với phiên bản này (ngày 12 tháng 12 năm 2026), mọi điểm nêu trong bản rà soát đều đã được phản hồi
- **F72** (major, segment 329): “Kích thước output” omits the glossary term in the name of the measure.  
  Proposed fix: <a href="/methods/measures/#value-turnover-by-band">Vòng quay giá trị theo nhóm kích thước đầu ra (output)</a> <span class="muted">(phiên bản 1)</span>
- **F73** (major, segment 330): “Kích thước output” omits the glossary term in the name of the measure.  
  Proposed fix: <a href="/methods/measures/#count-turnover-by-band">Vòng quay theo số lượng, phân theo nhóm kích thước đầu ra (output)</a> <span class="muted">(phiên bản 1)</span>
- **F74** (major, segment 341): “Các phép kiểm tra nghiên cứu trước” can mean earlier checks on this study rather than review of earlier research.  
  Proposed fix: Replace “các phép kiểm tra nghiên cứu trước” with “việc rà soát các công trình nghiên cứu trước đây”.

## Could not verify

- Whether the rendered chart shows a 2026 share and mean age for the 10,000+ BTC coins. The supplied English alt text in segments 81 and 86 gives both values, while segment 242 says neither is shown.
- Whether “outside review” in segment 242 attributes the check to an external review or says it was conducted outside the review process. The Vietnamese chooses the first reading.
- What exactly was opened at stage A in segment 312. The English says only “at opening.”
