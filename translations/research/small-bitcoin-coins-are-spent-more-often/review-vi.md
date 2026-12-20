# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `0f836deae2fa4fed21fe3cc326696ab16823d03ce6ce02f30cd3b93ffbd95efc`; 39487 tokens in, 10277 out; about $0.09.

## Verdict

Only after the fixes below. The search title obscures the contrast between movement of small coins and movement of bitcoin overall, and the search description drops the main uncertainty. Two versions of a chart’s alt text also leave the spending measure’s numerator broader than the English specifies.

## Findings

- **F1** (major, segment 1): “Phần bitcoin nhỏ chi tiêu thường xuyên hơn, tổng thể ít hơn” makes the bitcoin pieces sound like they do the spending and leaves the subject of the second clause unstated. The English contrasts movement of small coins with movement of bitcoin overall.  
  Proposed fix: Các phần bitcoin có giá trị nhỏ được chuyển thường xuyên hơn; xét chung, lượng bitcoin được chuyển đã giảm
- **F2** (critical, segment 2): The description stops at “bitcoin được chi tiêu ít hơn” and omits that the study could not determine how much of the decline was due solely to the coins being older. “Các phần dưới 0,01 BTC” also does not explicitly name the subject for a reader seeing the description on its own.  
  Proposed fix: Các phần bitcoin dưới 0,01 BTC được chi tiêu thường xuyên hơn so với các phần cùng độ tuổi trong giai đoạn 2013–16. Xét chung, bitcoin được chi tiêu ít hơn, nhưng chưa rõ bao nhiêu phần của mức giảm chỉ là do các phần bitcoin hiện có đã lâu năm hơn.
- **F3** (major, segment 18): “Người ta đang giữ bitcoin của mình” states that people own or hold bitcoin, rather than that they are continuing to hold on to it. The latter is the interpretation being attributed to CryptoSlate.  
  Proposed fix: Báo cáo diễn giải điều đó là dấu hiệu cho thấy người ta tiếp tục nắm giữ bitcoin của mình.
- **F4** (major, segment 26): “Giai đoạn tham chiếu đầu tiên” adds an unexplained “first” and makes the comparison depend on surrounding chart text. The comparator is the spending rate for same-age coins in 2013–16, as identified in segments 25 and 36.  
  Proposed fix: Biểu đồ đường từ 2014 đến 2026 cho thấy, theo từng nhóm giá trị, số lần chi tiêu mỗi năm trên mỗi phần bitcoin chênh lệch bao nhiêu so với các phần cùng độ tuổi trong giai đoạn 2013–16. Với các phần dưới 0,01 BTC, mức chênh lệch dương từ năm 2018 và vào khoảng +0,18 lần mỗi năm trên mỗi phần trong giai đoạn 2023–25. Với các phần có giá trị lớn hơn, mức chênh lệch gần bằng 0 hoặc dưới 0.
- **F5** (major, segment 31): “Giai đoạn tham chiếu đầu tiên” adds an unexplained “first” and leaves the standalone alt text without an identifiable baseline.  
  Proposed fix: Biểu đồ đường từ 2014 đến 2026 cho thấy, theo từng nhóm giá trị, số lần chi tiêu mỗi năm trên mỗi phần bitcoin chênh lệch bao nhiêu so với các phần cùng độ tuổi trong giai đoạn 2013–16. Với các phần dưới 0,01 BTC, mức chênh lệch dương từ năm 2018 và vào khoảng +0,18 lần mỗi năm trên mỗi phần trong giai đoạn 2023–25. Với các phần có giá trị lớn hơn, mức chênh lệch gần bằng 0 hoặc dưới 0.
- **F6** (major, segment 36): “Mỗi đường là một kích thước coin” reads as though each line represents one exact coin value. Each line represents a value band, such as all coins under 0,01 BTC.  
  Proposed fix: <b>Cách đọc biểu đồ:</b> mỗi đường biểu thị một nhóm theo giá trị của các phần bitcoin.
- **F7** (major, segment 41): “Tập trung nhiều hơn ở” can read as a comparison between older and younger groups at one point in time. The English headline states a change over time.  
  Proposed fix: Tỷ trọng bitcoin nằm trong các phần lâu năm đã tăng
- **F8** (major, segment 42): In the standalone chart description, “bitcoin được nắm giữ trong các coin” can suggest that bitcoin is held in other cryptocurrencies. The age groups are groups of discrete pieces of bitcoin.  
  Proposed fix: Tỷ trọng bitcoin nằm trong các phần bitcoin thuộc từng nhóm tuổi, từ 2012 đến 2026
- **F9** (major, segment 63): “Lượng bitcoin được chi tiêu mỗi năm từ các coin hiện có” uses “coin” in the standalone chart text without identifying it as a piece of bitcoin rather than a type of cryptocurrency.  
  Proposed fix: Lượng bitcoin được chi tiêu mỗi năm từ các phần bitcoin đã có sẵn, tính theo tỷ lệ trên tổng lượng bitcoin trong chính các phần đó, từ 2012 đến 2026
- **F10** (critical, segment 64): In “giữa lượng bitcoin được chi tiêu mỗi năm và tổng lượng bitcoin trong các phần hiện có,” only the denominator is restricted to existing coins. The numerator also excludes spending from coins created after the quarter began.  
  Proposed fix: Biểu đồ ba đường từ 2012 đến 2026. Tỷ lệ thực tế, tính bằng lượng bitcoin được chi tiêu mỗi năm từ các phần đã có sẵn chia cho tổng lượng bitcoin trong chính các phần đó, giảm từ khoảng 0,99 (2016–17) xuống 0,63 (2023–25). Nếu chỉ tính đến thay đổi về cơ cấu độ tuổi, tỷ lệ sẽ giảm từ 0,79 xuống 0,60; nếu giữ nguyên cơ cấu độ tuổi, tỷ lệ sẽ giảm ít hơn.
- **F11** (critical, segment 69): “Lượng bitcoin được chi tiêu mỗi năm” leaves the numerator open to all spending; the English restricts both the spending measured and the denominator to existing coins.  
  Proposed fix: Biểu đồ ba đường từ 2012 đến 2026. Tỷ lệ thực tế, tính bằng lượng bitcoin được chi tiêu mỗi năm từ các phần đã có sẵn chia cho tổng lượng bitcoin trong chính các phần đó, giảm từ khoảng 0,99 (2016–17) xuống 0,63 (2023–25). Nếu chỉ tính đến thay đổi về cơ cấu độ tuổi, tỷ lệ sẽ giảm từ 0,79 xuống 0,60; nếu giữ nguyên cơ cấu độ tuổi, tỷ lệ sẽ giảm ít hơn.
- **F12** (major, segment 94): “Ba giai đoạn xuất phát” can be read as three versions of the early comparison window. The dots instead vary the reference period used to calculate the baseline rates, as specified in segment 216.  
  Proposed fix: <b>Cách đọc biểu đồ:</b> mỗi hàng là một cách nhóm coin theo độ tuổi; mỗi chấm là một lần chạy với một trong ba giai đoạn cơ sở và một trong ba mức giá trị tối thiểu của coin. Thay đổi mức tối thiểu hầu như không làm thay đổi kết quả.
- **F13** (major, segment 105): “Chi tiêu coin bitcoin” and “giá trị được chi tiêu mỗi năm chia cho giá trị nắm giữ” make the standalone alt text hard to parse. In particular, the denominator is the bitcoin in the same age group, not an unspecified holding or its price.  
  Proposed fix: Biểu đồ đường trên thang logarit cho ba giai đoạn 2013–16, 2017–21 và 2022–25. Với mỗi nhóm tuổi, biểu đồ cho thấy lượng bitcoin được chi tiêu mỗi năm tính theo tỷ lệ trên tổng lượng bitcoin trong nhóm đó. Với các phần bitcoin từ bốn đến tám năm tuổi, tỷ lệ này là khoảng 2% mỗi năm trong giai đoạn 2013–16 và khoảng 22% trong giai đoạn 2022–25.
- **F14** (major, segment 113): “Chi tiêu coin bitcoin” and “giá trị nắm giữ” do not clearly identify, in this standalone alt text, the stock of bitcoin against which annual spending is measured.  
  Proposed fix: Biểu đồ đường trên thang logarit cho ba giai đoạn 2013–16, 2017–21 và 2022–25. Với mỗi nhóm tuổi, biểu đồ cho thấy lượng bitcoin được chi tiêu mỗi năm tính theo tỷ lệ trên tổng lượng bitcoin trong nhóm đó. Với các phần bitcoin từ bốn đến tám năm tuổi, tỷ lệ này là khoảng 2% mỗi năm trong giai đoạn 2013–16 và khoảng 22% trong giai đoạn 2022–25.
- **F15** (major, segment 116): “1–2 n.” does not unambiguously identify years as the age unit.  
  Proposed fix: 1–2 năm
- **F16** (major, segment 117): “2–4 n.” does not unambiguously identify years as the age unit.  
  Proposed fix: 2–4 năm
- **F17** (major, segment 118): “4–8 n.” does not unambiguously identify years as the age unit.  
  Proposed fix: 4–8 năm
- **F18** (major, segment 119): “8+ n.” does not unambiguously identify years as the age unit.  
  Proposed fix: 8+ năm
- **F19** (critical, segment 177): In “bao gồm 352.633 BTC đã được chi tiêu và vượt quá lượng phát hành theo lịch,” the clause about exceeding issuance can attach to the 352.633 BTC. It is each published stock total that exceeded scheduled issuance.  
  Proposed fix: Phiên bản 2.1: trình nạp đã đóng băng không trừ lượng bitcoin đã được chi tiêu trong năm 2009. Vì vậy, mọi tổng lượng bitcoin đã công bố từ năm 2010 đều tính cả 352.633 BTC đã được chi tiêu, khiến các tổng này vượt quá lượng phát hành theo lịch;
- **F20** (major, segment 177): “Điểm bắt đầu của ngăn” introduces “ngăn” without connecting it to the creation groups of 1.000 blocks defined earlier in the paragraph. This obscures which boundary the first run used as a proxy.  
  Proposed fix: Lần chạy đầu tiên lấy mốc đầu mỗi nhóm 1.000 khối làm mốc xấp xỉ cho thời điểm tạo các đầu ra trong nhóm.
- **F21** (major, segment 179): “Đại lượng xấp xỉ theo điểm bắt đầu của ngăn” does not identify what was approximated or what the “ngăn” was. The choice to date outputs at the start of their block group is central to the correction.  
  Proposed fix: Một bài kiểm tra đã đóng băng (P016c), không mù; lần chạy đầu tiên lấy mốc đầu mỗi nhóm 1.000 khối làm mốc xấp xỉ cho thời điểm tạo các đầu ra trong nhóm. Bản ghi hiệu chỉnh thay thế lần chạy đó bằng kết quả dựa trên dữ liệu xác định chính xác các đầu ra tồn tại vào đầu quý. Cả hai đều được công bố.
- **F22** (major, segment 180): “Full node” is left in English without the glossary’s Vietnamese term, leaving the source of the data unexplained in the study’s metadata.  
  Proposed fix: Dữ liệu từ nút đầy đủ (full node) của chính chúng tôi
- **F23** (major, segment 196): “Xấp xỉ theo điểm bắt đầu của ngăn” does not tell the reader that this column uses the start of each block group as a proxy for output creation time.  
  Proposed fix: Lần chạy đầu tiên (lấy mốc đầu nhóm khối làm mốc xấp xỉ cho thời điểm tạo đầu ra)
- **F24** (major, segment 224): “Xấp xỉ theo điểm bắt đầu của ngăn” leaves the key difference between the preview and the corrected version unclear: the preview dated outputs using the start of their block group.  
  Proposed fix: Phiên bản 1 là bản xem trước dựa trên lần chạy đầu tiên, trong đó mốc đầu mỗi nhóm 1.000 khối được dùng để xấp xỉ thời điểm tạo các đầu ra trong nhóm;
- **F25** (major, segment 225): “Chạy một lần trên đại lượng xấp xỉ theo điểm bắt đầu của ngăn” does not identify the input used for the original test: outputs dated approximately using the start of their block group.  
  Proposed fix: Ngày 12 tháng 12 năm 2026: P016c được đóng băng và chạy một lần trên dữ liệu lấy mốc đầu mỗi nhóm 1.000 khối làm mốc xấp xỉ cho thời điểm tạo các đầu ra trong nhóm: H1, H2, H3 được ủng hộ.
- **F26** (critical, segment 227): “352.633 BTC (2.887 đầu ra) đã được chi tiêu và vượt quá lượng phát hành theo lịch” can make the already-spent amount, rather than each published stock total, appear to exceed scheduled issuance.  
  Proposed fix: trình nạp đã đóng băng không trừ lượng bitcoin đã được chi tiêu trong năm 2009. Vì vậy, mọi tổng lượng bitcoin đã công bố từ năm 2010 đều tính cả 352.633 BTC (2.887 đầu ra) đã được chi tiêu, khiến các tổng này vượt quá lượng phát hành theo lịch.
- **F27** (major, segment 241): “Chạy một lần trên đại lượng xấp xỉ theo điểm bắt đầu của ngăn” leaves the original run’s input unclear in the audit trail.  
  Proposed fix: chạy một lần trên dữ liệu lấy mốc đầu mỗi nhóm 1.000 khối làm mốc xấp xỉ cho thời điểm tạo các đầu ra trong nhóm; kết quả được giữ nguyên
- **F28** (major, segment 253): “Các bảng cấp ngăn” does not identify the granularity of the unpublished data. The disclosure distinguishes tables by creation-block group from the public quarterly totals.  
  Proposed fix: các bảng số liệu theo từng nhóm khối dùng để xác định thời điểm tạo đầu ra không được công bố vì một số ô mô tả một đầu ra duy nhất

## Could not verify

- The intended direction of the comparison in segment 192: its opening can be read as saying that replacing exact quarter-start data with the proxy lowered the estimate, whereas segments 195–199 associate 0.74 with the proxy and 0.54 with the exact data. The Vietnamese follows the local English wording.
- Which chart variants are shared and which stay on the study page; the chart assets and page-only flags were not supplied.
