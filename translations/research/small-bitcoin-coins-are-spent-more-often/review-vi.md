# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `84144ad618ee6844bd36801ac22d78195caa2c2f0049feeb928e0d3bcb3b095d`; 20972 tokens in, 9078 out; about $0.13.

Segments reviewed this round: [2, 4, 9, 12, 14, 15, 16, 21, 23, 35, 43, 45, 51, 52, 56, 57, 59, 63, 64, 67, 69, 101, 105, 118, 120, 124, 125, 133, 134, 161, 164, 172, 175, 182, 199, 201, 204, 222, 233, 241, 247, 263, 270, 278, 286, 297, 299, 303, 307, 321, 337, 362] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between an amount of bitcoin and a rate or share, and make several comparisons, test rules, and validation limits clearer before publication.

## Findings

- **F1** (major, segment 2): In the standalone description, “coin chứa ít bitcoin” leaves general readers to guess what a coin is, while “chi tiêu” can be read as payment. “Tuổi giải thích bao nhiêu” also leaves unstated what age might explain.  
  Proposed fix: Gần đây, các coin chứa ít bitcoin (mỗi coin là một phần bitcoin riêng biệt) được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) thường xuyên hơn các coin cùng tuổi trong giai đoạn 2013–16. Lượng bitcoin được chuyển đi ít hơn; chưa xác định được độ tuổi của các coin giải thích bao nhiêu phần của mức giảm đó.
- **F2** (critical, segment 14): “Không phải bằng chứng” says the hint is not evidence. “Not proof” says it is not conclusive, without denying that it is evidence.  
  Proposed fix: Đó là một dấu hiệu, chưa đủ để chứng minh.
- **F3** (major, segment 59): The dashed-line explanation gives the fixed spending-rate assumption but omits what is allowed to change: the age mix alone.  
  Proposed fix: Đường xám đứt nét biểu thị mức chi tiêu sẽ là bao nhiêu nếu chỉ cơ cấu độ tuổi thay đổi và các coin ở mỗi độ tuổi vẫn được chi tiêu thường xuyên như trong giai đoạn 2013–16.
- **F4** (major, segment 69): “Những loại coin đang được tạo ra” drops “small” from the proposed explanation, broadening it from the kinds of small coins being created to the kinds of coins being created generally.  
  Proposed fix: Một khả năng là kết quả về các coin chứa ít bitcoin xuất phát từ những loại coin chứa ít bitcoin đang được tạo ra, thay vì do các coin tương tự được chi tiêu nhanh hơn.
- **F5** (critical, segment 101): The bracketed Vietnamese title omits “In 2014–25”. Keeping the dates in the English link does not carry the study period into the Vietnamese title.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu nhiều hơn, nhưng gần đây mức chênh lệch đã thu hẹp]
- **F6** (critical, segment 105): The bracketed Vietnamese title omits “In 2014–25”. The period applies to the cited study, not to this segment’s separate comparison after 2022.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu nhiều hơn, nhưng gần đây mức chênh lệch đã thu hẹp]
- **F7** (critical, segment 118): “Ngưỡng cận dưới ≥ 0,5” can read as a lower bound on the threshold. The rule requires the lower bound of the bootstrap interval to be at least 0.5.  
  Proposed fix: điều kiện để đạt ngưỡng: cận dưới của khoảng ước lượng ≥ 0,5
- **F8** (major, segment 125): “Cờ coinbase (giao dịch tạo coin mới của mỗi khối)” glosses the flag as a transaction and can make it sound as though the comparison classifies newly issued bitcoin. The flag identifies outputs from the coinbase transaction.  
  Proposed fix: cờ coinbase (cho biết đầu ra có thuộc giao dịch nhận phần thưởng khối hay không)
- **F9** (critical, segment 161): “Tỷ phần của mức giảm … mà mô hình dự đoán” can be read as a share of a model-predicted decline. H1 is the share of the observed decline predicted by the age-only model.  
  Proposed fix: H1: trong mức giảm quan sát được của vận tốc chi tiêu theo giá trị bitcoin từ giai đoạn 2016–17 đến 2023–25, tỷ phần mà mô hình dự đoán được khi chỉ cho cơ cấu độ tuổi thay đổi.
- **F10** (major, segment 172): “Xác định chính xác các đầu ra” says the outputs themselves were identified without error. “Exact quarter starts” identifies the boundary used in place of the bin-start proxy; it does not remove the validation limits.  
  Proposed fix: Vận tốc chi tiêu theo giá trị bitcoin theo từng giai đoạn (dùng đúng mốc đầu quý)
- **F11** (major, segment 182): “Đại lượng xấp xỉ theo điểm bắt đầu của ngăn” does not tell Vietnamese readers that the first run used the start of a group of blocks as a proxy.  
  Proposed fix: (dùng phép xấp xỉ lấy thời điểm bắt đầu nhóm khối làm mốc)
- **F12** (major, segment 199): “Các coin đã già đi” reads as biological or physical ageing. The measured change is that the coins had existed for longer.  
  Proposed fix: Nhưng một phần là do các coin đã tồn tại lâu hơn.
- **F13** (critical, segment 201): “Mức chênh lệch cao hơn trong hai nhóm còn lại” leaves the comparison for +0,22 unclear: it is the higher of the two other groups’ deviations from their age-based expectations. “Ít nhất 0,05 mỗi năm” also leaves the unit of the second threshold unclear.  
  Proposed fix: For the first comparison: “(mức chênh lệch so với dự kiến theo độ tuổi của nhóm coin nhỏ cao hơn +0,22 lần chi tiêu trên mỗi coin mỗi năm so với mức chênh lệch cao hơn trong hai nhóm còn lại, với khoảng ước lượng từ +0,14 đến +0,33)”. For the second: “Phép kiểm tra cũng yêu cầu rằng, khi gộp mọi kích cỡ và đếm từng coin một, số lần chi tiêu trên mỗi coin mỗi năm phải cao hơn ít nhất 0,05 so với mức dự kiến nếu chỉ xét độ tuổi.”
- **F14** (critical, segment 204): “Tỷ trọng bitcoin … đã tăng” says the share of bitcoin rose. The English title says these coins now contain a larger amount of bitcoin.  
  Proposed fix: Lượng bitcoin trong các coin chưa được chi tiêu (tức chưa được chuyển đi) từ bốn năm trở lên nay lớn hơn trước
- **F15** (critical, segment 222): “Tỷ trọng bitcoin ở các lớp trên cùng … tăng” adds a percentage-share interpretation. The English caption says the top layers grow without specifying a share.  
  Proposed fix: Các lớp trên cùng, tương ứng với những coin đã tồn tại lâu nhất, dày lên theo thời gian.
- **F16** (critical, segment 241): “Mức giảm trong tỷ lệ bitcoin được chi tiêu” makes the underlying decline a fall in a rate. In the English, 37% to 60% is the share of the decline in the amount of bitcoin spent that longer coin ages could explain.  
  Proposed fix: Các chấm đều nằm trong khoảng từ 37% đến 60%, cho biết việc các coin đã tồn tại lâu hơn có thể giải thích bao nhiêu phần của mức giảm về lượng bitcoin được chi tiêu (tức được chuyển đi).
- **F17** (critical, segment 247): “Mức giảm trong tỷ lệ bitcoin được chi tiêu” makes the underlying decline a fall in a rate. In the English, 37% to 60% is the share of the decline in the amount of bitcoin spent that longer coin ages could explain.  
  Proposed fix: Các chấm đều nằm trong khoảng từ 37% đến 60%, cho biết việc các coin đã tồn tại lâu hơn có thể giải thích bao nhiêu phần của mức giảm về lượng bitcoin được chi tiêu (tức được chuyển đi).
- **F18** (major, segment 303): “Những loại coin đang được tạo ra” omits that the proposed alternative concerns the kinds of small coins being created. “Coin bị mất già đi” also reads as physical ageing rather than elapsed time.  
  Proposed fix: Một khả năng là kết quả về các coin chứa ít bitcoin xuất phát từ những loại coin chứa ít bitcoin đang được tạo ra (chẳng hạn do ví thay đổi cách trả tiền thừa, hoặc do có các coin mang dữ liệu), thay vì do các coin tương tự được chi tiêu nhanh hơn. Còn về mức chậm lại, độ tuổi của các coin bị mất vẫn tăng mà không phải do ai quyết định.
- **F19** (critical, segment 337): “Số dư cuối kỳ” can imply checks at the ends of reporting periods. The comparison was limited to balances at the last block of the scan.  
  Proposed fix: Lần quét toàn chuỗi theo nhóm (khối 0–979.718) được đối chiếu với ảnh chụp trạng thái UTXO tại khối cuối của lần quét (chỉ đối chiếu số dư tại khối đó; xem Giới hạn xác thực)
- **F20** (major, segment 362): “Chỉ thay đổi cơ cấu độ tuổi và giữ nguyên cơ cấu độ tuổi” reads as two contradictory instructions for one calculation. The English names two distinct variants of the measure.  
  Proposed fix: <a href="/methods/measures/#age-standardised-velocity">Vận tốc chi tiêu chuẩn hóa theo độ tuổi (hai cách tính: chỉ cho cơ cấu độ tuổi thay đổi, hoặc giữ cơ cấu độ tuổi cố định)</a> <span class="muted">(phiên bản 1)</span>
- **F1@r1** (major, segment 1): In the standalone title, “được chi tiêu” can be read as being used to make purchases. The study counts movements, including those that are not payments.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?

## Could not verify

- The omitted segments prevent checking page-wide first-use glosses and whether “Phương pháp và kết quả đầy đủ” in segment 59 matches the actual Vietnamese heading.
- In segments 270, 278 and 286, “jumps by ten” is rendered as a factor of ten. The stated purpose of the scale supports that reading, but the chart was not supplied to verify the gridlines.
