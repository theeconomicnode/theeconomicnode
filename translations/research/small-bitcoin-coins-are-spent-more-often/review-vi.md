# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6eb176b2f89ac0912104c92ca2744292340a2ce7e392162e073a1dc3613241e3`; 40834 tokens in, 8850 out; about $0.09.

## Verdict

Only after the fixes below. The description can be read as a claim about how much bitcoin was spent rather than how often small coins were spent. The technical summary also needs to state clearly that the interval spans both sides of the 25% threshold, and the correction history needs to identify what the first run used as a proxy for output creation time.

## Findings

- **F1** (major, segment 1): “bitcoin nói chung ít hơn” drops “moves” and can be read as saying there is less bitcoin overall.  
  Proposed fix: Coin bitcoin nhỏ di chuyển nhiều hơn; bitcoin nói chung di chuyển ít hơn
- **F2** (critical, segment 2): “được chi tiêu nhiều hơn” can refer to a larger amount spent. The finding is about spending frequency among coins of the same age. “năm 2013–16” also treats a multi-year comparison period as a single year.  
  Proposed fix: Các coin bitcoin nhỏ (dưới 0,01 BTC) được chi tiêu thường xuyên hơn so với các coin cùng độ tuổi trong giai đoạn 2013–16. Xét chung, bitcoin được chi tiêu ít hơn; chưa xác định được bao nhiêu phần của mức giảm đó chỉ là do các coin đã già đi.
- **F3** (major, segment 12): “mỗi năm, lượng bitcoin … giảm” can imply that spending fell every year. The English compares the amount spent per year in two periods, without claiming a year-by-year decline.  
  Proposed fix: <b>Bitcoin nói chung được chi tiêu ít hơn:</b> lượng bitcoin được chi tiêu hằng năm từ các coin hiện có giảm từ mức xấp xỉ toàn bộ giá trị của các coin đó trong giai đoạn 2016–17 xuống còn khoảng hai phần ba giá trị của chúng trong giai đoạn 2023–25.
- **F4** (major, segment 73): “Rỗng: 2026 (mô tả)” can read as saying the 2026 data are blank. “Hollow” describes the plotted markers; the data are present for descriptive purposes.  
  Proposed fix: Chấm rỗng: năm 2026 (chỉ mang tính mô tả). Vùng tô bóng: các giai đoạn được so sánh trong bài kiểm tra.
- **F5** (major, segment 74): “tỷ lệ chi tiêu chung sẽ là bao nhiêu nếu coin ở mỗi độ tuổi…” states which spending rates are held fixed but leaves out what varies in the blue line: the actual shift toward older coins.  
  Proposed fix: Đường nét đứt màu xanh là phép so sánh thứ nhất, chỉ xét việc coin già đi: đường này cho biết cơ cấu độ tuổi thực tế của các coin sẽ tạo ra tỷ lệ chi tiêu chung nào nếu coin ở mỗi độ tuổi vẫn được chi tiêu thường xuyên như trong giai đoạn 2013–16.
- **F6** (major, segment 104): “mỗi đường lưới gấp mười lần đường bên dưới” compares the gridlines themselves rather than the values they represent on the scale.  
  Proposed fix: Tỷ lệ bitcoin được chi tiêu mỗi năm, theo độ tuổi của coin, trong ba giai đoạn (giá trị tại mỗi đường lưới gấp mười lần giá trị tại đường ngay bên dưới)
- **F7** (major, segment 126): “chúng tôi không thể tách chúng ra” can mean the researchers cannot remove lost coins from the count. The limitation is that they cannot identify which coins are lost.  
  Proposed fix: <b>Coin bị mất.</b> Coin bị mất vẫn được tính và trông giống các coin rất cũ chưa bao giờ được chi tiêu; chúng tôi không thể nhận ra coin nào đã bị mất.
- **F8** (major, segment 128): “các khoảng giá trị” can be read as ranges of observed values. What was new in the final run was the uncertainty ranges for the estimates, not new observations.  
  Proposed fix: Điểm mới trong lần chạy cuối là các cách chạy khác và các khoảng ước lượng.
- **F9** (major, segment 143): “về việc một người nắm giữ cụ thể nào đang làm” is missing the equivalent of “what” and can read as a reference to someone's work rather than to their behavior as a holder.  
  Proposed fix: Kết quả này không cho biết bất kỳ người nắm giữ cụ thể nào làm gì, và không thể hiện quan điểm về bitcoin như một khoản đầu tư.
- **F10** (major, segment 178): “đại lượng xấp xỉ theo điểm bắt đầu của ngăn” does not identify what was approximated. The correction concerns using the start of an output's creation block group as its creation time.  
  Proposed fix: Lần chạy đầu tiên lấy mốc đầu nhóm khối làm thời điểm tạo đầu ra. Một đợt rà soát bên ngoài (phát hiện 11) cho thấy cách tính xấp xỉ này đã đưa các đầu ra được tạo sau mốc đầu quý vào lượng tồn đầu quý, nên dữ liệu xấp xỉ được thay bằng các tệp xác định chính xác đầu ra nào đã tồn tại vào đầu quý.
- **F11** (critical, segment 180): “khoảng ước lượng trải qua ngưỡng 25%” does not clearly say that the interval extends to both sides of the threshold. That is why the result is unresolved, not evidence that the threshold was met.  
  Proposed fix: vận tốc chi tiêu theo giá trị khi giữ nguyên cơ cấu độ tuổi thấp hơn khoảng 18%, với khoảng ước lượng bao gồm cả mức giảm dưới 25% lẫn mức giảm trên 25%
- **F12** (major, segment 180): “dựa trên đại lượng xấp xỉ theo điểm bắt đầu của ngăn” leaves the basis of the superseded run unclear: it approximated creation time using the start of the corresponding block group.  
  Proposed fix: Một bài kiểm tra đã đóng băng (P016c), không phải kiểm tra mù. Lần chạy đầu tiên, vốn lấy mốc đầu nhóm khối làm thời điểm tạo đầu ra, được thay thế bằng bản ghi hiệu chỉnh dựa trên dữ liệu xác định chính xác những đầu ra đã tồn tại vào đầu quý. Cả hai đều được công bố.
- **F13** (major, segment 181): “full node” omits the Vietnamese term required by the glossary for the study's data source.  
  Proposed fix: Dữ liệu từ nút đầy đủ (full node) của chính chúng tôi
- **F14** (major, segment 183): “thời gian tiêu đề khối” does not clearly identify the timestamp stored in the block header. “các đầu ra trước” can mean any earlier outputs, rather than the outputs referenced by transaction inputs.  
  Proposed fix: Ranh giới quý được xác định từ dấu thời gian trong phần đầu khối; các dấu thời gian này không phải lúc nào cũng tăng theo chiều cao khối. Nếu thiếu đầu ra được một đầu vào giao dịch tham chiếu, đầu ra đó bị bỏ qua chứ không được tính.
- **F15** (major, segment 190): “21% giá trị của nó … và 39%” leaves the denominator unclear. Both percentages refer to the value of all existing outputs, not to spending velocity.  
  Proposed fix: các đầu ra từ bốn năm tuổi trở lên chiếm 21% tổng giá trị của lượng tồn hiện có vào năm 2016 và 39% vào năm 2025.
- **F16** (major, segment 197): “xấp xỉ theo điểm bắt đầu của ngăn” does not tell the reader what the first-run column approximates.  
  Proposed fix: Lần chạy đầu tiên (lấy mốc đầu nhóm khối làm thời điểm tạo đầu ra)
- **F17** (major, segment 225): “xấp xỉ theo điểm bắt đầu của ngăn” obscures the dating method that distinguishes the unpublished preview from the corrected version.  
  Proposed fix: Phiên bản 1 là bản xem trước dựa trên lần chạy đầu tiên, trong đó mốc đầu nhóm khối được dùng làm thời điểm tạo đầu ra; bản này chưa bao giờ được công bố, và văn bản cùng kết quả của nó được giữ trong tài liệu nghiên cứu.
- **F18** (major, segment 226): “chạy một lần trên đại lượng xấp xỉ theo điểm bắt đầu của ngăn” obscures how the inputs to the first run were dated.  
  Proposed fix: Ngày 12 tháng 12 năm 2026: P016c được đóng băng và chạy một lần trên dữ liệu lấy mốc đầu nhóm khối làm thời điểm tạo đầu ra: H1, H2, H3 được ủng hộ. Kết quả được giữ nguyên (tài liệu nghiên cứu, data/v1-proxy).
- **F19** (major, segment 230): “khối lượng thực” does not clearly distinguish economically meaningful volume from all recorded on-chain volume, leaving the denominator of 75% unclear. “kết quả riêng về số lần” likewise fails to identify that the separate result is calculated by counting outputs rather than weighting by bitcoin value.  
  Proposed fix: Replace “khoảng 75% khối lượng thực” with “khoảng 75% khối lượng giao dịch có ý nghĩa kinh tế”; replace “kết quả riêng về số lần” with “kết quả riêng tính theo số đầu ra được chi tiêu thay vì theo giá trị bitcoin”.
- **F20** (major, segment 236): “chỉ số dư cuối” can be parsed as the name of an indicator. The parenthesis limits the snapshot comparison to terminal balances only.  
  Proposed fix: Lần quét cohort toàn chuỗi (khối 0–979.718) được đối chiếu với một ảnh chụp UTXO tại khối cuối cùng của lần quét (chỉ đối chiếu số dư cuối; xem Giới hạn xác thực)
- **F21** (major, segment 242): “chạy một lần trên đại lượng xấp xỉ theo điểm bắt đầu của ngăn” leaves the audit trail unclear about which input approximation was used for the frozen run.  
  Proposed fix: bài kiểm tra được chạy một lần trên dữ liệu lấy mốc đầu nhóm khối làm thời điểm tạo đầu ra; kết quả được giữ nguyên
- **F22** (major, segment 250): “các đầu ra trước” can mean any outputs that occur earlier. The outstanding reconciliation concerns the previous outputs referenced by transaction inputs.  
  Proposed fix: Đối chiếu ở cấp nút: ranh giới quý, các đầu ra được đầu vào giao dịch tham chiếu, toàn bộ ảnh chụp
- **F23** (major, segment 254): “các bảng cấp ngăn” does not tell readers which level of data was withheld. The tables group outputs by the blocks in which they were created.  
  Proposed fix: các bảng chi tiết theo nhóm khối tạo đầu ra không được công bố vì một số ô mô tả một đầu ra duy nhất
- **F24** (major, segment 273): “cách xác định thời điểm theo điểm bắt đầu của ngăn” does not say that the first run assigned output creation times using the start of each block group, the choice that caused the error.  
  Proposed fix: sau khi một đợt rà soát bên ngoài phát hiện rằng lần chạy đầu tiên đã lấy mốc đầu nhóm khối làm thời điểm tạo đầu ra, khiến một số coin được tạo sau mốc đầu quý bị tính vào lượng tồn đầu quý.

## Could not verify

- Which version should appear in the publication badge: segment 3 gives 2.2, while segments 225 and 305 identify version 2.3. The translation follows each corresponding English segment.
- Which date should accompany block 979,718: segment 181 gives December 9, while segments 215 and 289 give December 11. The translation preserves the respective source dates.
- The intended direction of the dating comparison in segment 193: the sentence attaches the change from 0.74 to 0.54 to wording that starts with bin-start dating, while segments 152 and 274 attribute that change to replacing bin-start dating with exact quarter-start membership.
- Text embedded in the chart images was not supplied. Only the supplied chart titles, labels, notes and alternative text could be checked.
