# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `19b88466a07ee386c874b8310c059e711e48aa449beb1dc6aa81d6a851d8c70c`; 39859 tokens in, 11100 out; about $0.10.

## Verdict

Only after the fixes below. The translation needs corrections to the headline and summary, the units and denominators of several measures, and the wording of the sensitivity results and audit disclosures.

## Findings

- **F1** (major, segment 1): “Coin nhỏ” omits that the coins are bitcoin outputs, and “toàn bộ bitcoin” can read as every bitcoin rather than bitcoin in aggregate.  
  Proposed fix: Coin bitcoin nhỏ di chuyển nhiều hơn; bitcoin nói chung di chuyển ít hơn
- **F2** (major, segment 2): “Coin nhỏ” omits “bitcoin,” “năm 2013–16” labels a range as a single year, and “chưa rõ bao nhiêu” leaves unstated that the unresolved quantity is the share of the aggregate slowdown.  
  Proposed fix: Coin bitcoin nhỏ (dưới 0,01 BTC) được chi tiêu thường xuyên hơn các coin cùng độ tuổi trong giai đoạn 2013–16. Xét chung, bitcoin được chi tiêu ít hơn; chưa xác định được bao nhiêu phần của mức giảm đó chỉ do coin già đi.
- **F3** (critical, segment 20): “Một phần trăm triệu” can be misread as involving a percentage. The definition is one of one hundred million equal parts of a bitcoin.  
  Proposed fix: một sat bằng một phần trong một trăm triệu phần bằng nhau của một bitcoin
- **F4** (major, segment 38): “Coin nhỏ hoạt động khác đi” suggests that small coins changed their behavior over time. Here “behave differently” refers to the difference between small coins and the other size classes.  
  Proposed fix: Kết quả này cho thấy mô hình chi tiêu của coin nhỏ khác với mô hình của các nhóm kích thước còn lại. Kết quả không cho biết vì sao.
- **F5** (critical, segment 74): “Tỷ lệ chi tiêu mà các coin cũ hơn sẽ có” can be read as a rate for the older-coin subset. The blue line is the rate for the whole stock under the aging-only comparison, with spending rates at each age held at their baseline values.  
  Proposed fix: Đường nét đứt màu xanh là phép so sánh thứ nhất, chỉ xét sự thay đổi cơ cấu độ tuổi: đường này cho biết tỷ lệ chi tiêu chung sẽ là bao nhiêu nếu coin ở mỗi độ tuổi vẫn được chi tiêu thường xuyên như trong giai đoạn 2013–16.
- **F6** (critical, segment 94): “Mà kết quả hầu như không khác nhau” can apply to both the starting periods and the minimum sizes. The negligible differences are attributable to the choice of minimum size, not to the choice of starting period as well.  
  Proposed fix: mỗi chấm là một lần chạy (dùng ba giai đoạn xuất phát khác nhau và ba mức kích thước coin tối thiểu; thay đổi mức tối thiểu hầu như không làm thay đổi kết quả).
- **F7** (critical, segment 100): “Tổng số ban đầu” can mean the original totals from an earlier run. The loader error concerns the stock totals at the start of each quarter.  
  Proposed fix: Các coin đã được chi tiêu trong năm 2009 chưa bao giờ được trừ khỏi tổng lượng bitcoin có vào đầu mỗi quý.
- **F8** (critical, segment 124): “90% khối lượng giao dịch trên chuỗi” adds “giao dịch” to the denominator and can be read as trading volume, especially just after a reference to exchanges. The estimate concerns the volume of bitcoin moved on-chain.  
  Proposed fix: ước tính rằng khoảng 90% tổng lượng bitcoin dịch chuyển trên chuỗi không gắn với các giao dịch có ý nghĩa kinh tế.
- **F9** (major, segment 131): “Khiến coin cũ trông như coin mới” can suggest that the custodian's coins appear newly issued. The point is that an internal move makes the coins appear younger in the age measure.  
  Proposed fix: Khi một đơn vị lưu ký lớn di chuyển coin của chính mình, các coin cũ có thể hiện lên trong dữ liệu như những coin ít tuổi.
- **F10** (critical, segment 146): “Nhiều coin hơn thuộc cỡ và độ tuổi đó” can mean a larger absolute count. The definition concerns the share of coins of that size and age that were spent in a year.  
  Proposed fix: Một coin chỉ có thể được chi tiêu một lần, nên "được chi tiêu thường xuyên hơn" nghĩa là tỷ lệ coin được chi tiêu trong một năm cao hơn trong số các coin có cùng kích thước và độ tuổi đó.
- **F11** (major, segment 163): “Hơn mức độ tuổi của chúng dự đoán” can be read as comparing an observed age with a predicted age. The comparison is with the spending frequency predicted from age.  
  Proposed fix: Mức luân chuyển tăng ở các nhóm coin nhỏ nhất sau năm 2022 có phải là cùng một thay đổi với việc coin nhỏ được chi tiêu thường xuyên hơn mức dự đoán dựa trên độ tuổi của chúng không?
- **F12** (major, segment 178): “Mỗi ngăn tạo 1.000 khối” reads as though the bin creates blocks. It is a bin of 1.000 blocks used to group outputs by when they were created.  
  Proposed fix: với mỗi nhóm gồm 1.000 khối dùng để phân loại đầu ra theo thời điểm tạo được tách tại mỗi mốc đầu quý theo lịch
- **F13** (major, segment 178): “Các hazard H” leaves a central input undefined for Vietnamese readers. In this calculation, the hazards are spending rates conditional on the age group, not generic risks.  
  Proposed fix: Với các tỷ lệ chi tiêu theo nhóm tuổi (hazard) H và cơ cấu độ tuổi của giai đoạn cơ sở (2013–16), vận tốc A của mỗi quý được so sánh với dự đoán chỉ xét sự thay đổi cơ cấu độ tuổi M (cơ cấu độ tuổi của quý này × H) và vận tốc theo cơ cấu cố định F (cơ cấu cơ sở × tỷ lệ chi tiêu theo nhóm tuổi của quý này); R = A − M là phần dư so với các tỷ lệ chi tiêu tham chiếu, không phải là thước đo hành vi
- **F14** (critical, segment 180): “Kết quả về số lần” can be read as a raw count of spends. The result narrowly supported by the rule is based on spending frequency per output, as distinct from the two value-based results.  
  Proposed fix: kết quả tính theo tần suất chi tiêu trên mỗi đầu ra chỉ vừa đủ được ủng hộ theo quy tắc định trước
- **F15** (critical, segment 182): “Mức này sẽ được đọc là chưa xác định” assigns the verdict to the number 0,042 rather than to H3. “Không vững trước lựa chọn này” can also suggest that the frozen two-quarter choice itself is the failing case; the result is sensitive to changing the block length.  
  Proposed fix: và 0,042 với khối bốn quý; nếu dùng khối bốn quý thì kết quả H3 sẽ là chưa xác định. Cận dưới của điều kiện (b) nằm trong khoảng từ 0,135 đến 0,140. Quy tắc đã đóng băng (khối hai quý) quyết định kết luận kiểm định, nên H3 được ủng hộ, nhưng chỉ sát ngưỡng; kết quả không vững khi thay đổi độ dài khối.
- **F16** (major, segment 183): “Theo ngăn tạo” does not identify the grouping used for the snapshot comparison, and “theo thứ tự chiều cao” does not identify block height, the ordering against which header times are being compared.  
  Proposed fix: Use “theo nhóm khối chứa thời điểm tạo đầu ra, kích thước và cờ coinbase” for the snapshot grouping and “dựa vào thời gian ghi trong tiêu đề khối; các mốc thời gian này không phải lúc nào cũng tăng theo chiều cao khối” for the boundary limitation.
- **F17** (critical, segment 191): “Dự đoán 0,54 (0,39–0,96) mức giảm” does not clearly mark 0,54 as a share of the fall; it can read as the predicted fall in velocity itself.  
  Proposed fix: Theo dự đoán, riêng sự thay đổi cơ cấu độ tuổi giải thích 0,54 (0,39–0,96) của mức giảm vận tốc chi tiêu tính theo giá trị từ giai đoạn 2016–17 đến 2023–25
- **F18** (major, segment 198): “Giá trị điểm” can read as a score. The robustness rule uses the point estimate, in contrast to the interval bounds used to classify H1.  
  Proposed fix: Kết quả được coi là vững nếu ước lượng điểm ≥ 0,5 trong ít nhất 18 trên 27 cấu hình
- **F19** (major, segment 202): “Chỉ xét giá trị điểm” does not clearly say that the 27/27 applies to point estimates only, not to an interval-based result.  
  Proposed fix: 0,82 (0,68–0,99); 27/27 (chỉ xét ước lượng điểm); <b>chưa xác định</b>
- **F20** (major, segment 221): “Các hazard và cơ cấu của giai đoạn cơ sở gộp lượng tồn” makes the parameters the agents doing the pooling. Pooling stock and spends across the base quarters is how those parameters are calculated.  
  Proposed fix: <b>Tham số tham chiếu:</b> Để tính tỷ lệ chi tiêu theo nhóm tuổi (hazard) và cơ cấu độ tuổi của giai đoạn cơ sở, chúng tôi gộp lượng tồn và lượng chi tiêu của các quý trong giai đoạn đó. Nhóm tuổi chiếm dưới 0,5% lượng tồn cơ sở dùng tỷ lệ chi tiêu của nhóm tuổi trẻ hơn liền kề (trong giai đoạn cơ sở chính, nhóm 8+ năm dùng tỷ lệ của nhóm liền kề). Nếu một nhóm tuổi không có lượng tồn trong một quý, tỷ lệ chi tiêu của nhóm đó trong quý ấy được đặt bằng không.
- **F21** (major, segment 227): “Ngăn nằm vắt ngang” leaves out what the bin straddles. The preliminary check excluded the block bin that crosses the quarter-start boundary.  
  Proposed fix: Một bước kiểm tra sơ bộ loại bỏ nhóm khối vắt qua mốc đầu quý đã đưa H1 xuống 0,52.
- **F22** (major, segment 228): “Rà soát phương pháp bằng AI bên ngoài” can make “bên ngoài” describe the AI tool instead of the review. “Kiểm tra red team” also leaves the separate review role in unexplained English instead of using the fixed glossary term.  
  Proposed fix: một đợt rà soát AI bên ngoài về phương pháp và một đợt kiểm tra riêng do đội đỏ (red team) thực hiện, đều xem xét dữ liệu đã hiệu chỉnh, mã quét và lần chạy lại
- **F23** (major, segment 240): “Các bước kiểm tra nghiên cứu trước” can mean research checks done earlier rather than checks of the prior literature. “Kiểm tra đóng góp cuối cùng” can also make “cuối cùng” describe the contribution rather than the check.  
  Proposed fix: Đối chiếu với các nghiên cứu trước: giai đoạn A khi bắt đầu, giai đoạn B khi có kết quả, và bước cuối là kiểm tra đóng góp của nghiên cứu này
- **F24** (critical, segment 242): “Người ngoài không thể kiểm tra ngày của nó” leaves the antecedent of “nó” unclear. The disclosure is that outsiders cannot verify the date of the internal commit that froze the protocol.  
  Proposed fix: được đóng băng bằng một commit trước khi chạy (commit nằm trong hồ sơ nội bộ, nên người ngoài không thể kiểm chứng ngày của commit này)
- **F25** (major, segment 248): “Một đợt kiểm tra red team riêng” leaves the review role untranslated despite the fixed Vietnamese term.  
  Proposed fix: một đợt kiểm tra riêng do đội đỏ (red team) thực hiện (một tác tử Claude không tham gia nghiên cứu)
- **F26** (major, segment 262): “Theo số lượng của lượng tồn” does not say what is counted. The measure counts outputs rather than weighting them by bitcoin value.  
  Proposed fix: Vận tốc chi tiêu của lượng tồn hiện có, tính theo số đầu ra
- **F27** (major, segment 289): “Một đợt kiểm tra red team” does not use the fixed Vietnamese name for the review role. “Không có kết luận nào thay đổi” also broadens “no verdict changed,” which refers specifically to the formal outcomes of the tests.  
  Proposed fix: Replace “một đợt kiểm tra red team” with “một đợt kiểm tra do đội đỏ (red team) thực hiện” and “không có kết luận nào thay đổi” with “không có kết luận kiểm định nào thay đổi.”
- **F28** (major, segment 301): Both quoted headline versions are left in English without Vietnamese renderings. A Vietnamese-only reader cannot tell what wording the revision changed.  
  Proposed fix: Tiêu đề được rút gọn từ &quot;Small bitcoin coins are spent more often, while spending from existing bitcoin has slowed&quot; [Coin bitcoin nhỏ được chi tiêu thường xuyên hơn, trong khi việc chi tiêu từ lượng bitcoin hiện có đã chậm lại] thành &quot;Small coins move more, while bitcoin as a whole moves less&quot; [Coin nhỏ di chuyển nhiều hơn, trong khi bitcoin nói chung di chuyển ít hơn]
- **F29** (major, segment 316): “Ngay cả khi trang web này không còn” narrows the condition to the site ceasing to exist. The English also covers the site still existing but no longer being accessible.  
  Proposed fix: để người đọc vẫn có thể truy cập chúng ngay cả khi trang web này không còn truy cập được.

## Could not verify

- Segment 100: The English attachment of “more than all the bitcoin ever created” is ambiguous. The translation attaches it to each published stock total, not to the 352,633 BTC error amount. The technical descriptions elsewhere support the stock-total reading.
- Segment 193: The English “instead of” construction appears to put the dating methods in the reverse order from the correction history. The Vietnamese follows the supplied English; the intended direction of the comparison needs author confirmation.
