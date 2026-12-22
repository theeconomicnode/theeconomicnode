# Translation review: /vi/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8095daa209a027efda2f2e2ecb91ea560c0ed88160ceeaa7ce82e30e22d7d301`; 45477 tokens in, 14543 out; about $0.12.

## Verdict

Only after the fixes below. The translation repeatedly blurs the distinction between a monetary value, a count of amounts, and the excess above an expected count. Several chart texts and methods passages also change or obscure what the evidence supports.

## Findings

- **F1** (major, segment 2): “Chủ yếu hướng về đô la Mỹ” does not say clearly that the round figures are evidence pointing to the dollar, rather than amounts directed toward dollars.  
  Proposed fix: Trong khoảng một tỷ giao dịch Bitcoin từ năm 2020 đến năm 2026, các số tiền có giá trị tròn chủ yếu cho thấy dấu vết của đô la Mỹ; không phát hiện mẫu hình nào đối với yên, bảng Anh hay nhân dân tệ.
- **F2** (major, segment 5): “100 đô la bitcoin” does not clearly mean bitcoin worth $100. “Chỉ con số đô la mới tròn” also leaves the hypothetical result implicit.  
  Proposed fix: Giả sử một người bạn gửi cho bạn “một lượng bitcoin trị giá 100 đô la”. Khi đó, bản ghi có thể chứa một lượng bitcoin trông lẻ với nhiều chữ số sau dấu phẩy. Trong ví dụ đó, chỉ giá trị tính bằng đô la mới là số tròn.
- **F3** (major, segment 6): “Nó thuộc loại tiền nào” suggests the amount itself belongs to another currency. “Chúng tôi tìm năm loại” then makes the currencies, rather than their traces, the objects of the search.  
  Proposed fix: Chỉ nhìn một số tiền thì chúng tôi không thể xác định số tiền đó được ấn định theo đơn vị tiền tệ nào. Nhưng bản ghi được công khai, nên ai cũng có thể tìm dấu vết. Chúng tôi đã tìm dấu vết của năm loại tiền tệ: đô la, euro, yên, bảng Anh và nhân dân tệ.
- **F4** (critical, segment 7): “Khoảng 2,7 trên mỗi 100 số tiền ... nằm ở một con số đô la tròn” can be read as the total frequency of round-dollar amounts. The 2.7 is the excess over the count predicted from nearby values.  
  Proposed fix: Dấu vết của đô la hiện rõ: cứ 100 số tiền Bitcoin có giá trị dưới 10.000 đô la thì có nhiều hơn khoảng 2,7 số tiền tròn khi quy ra đô la so với mức dự kiến từ các giá trị lân cận.
- **F5** (major, segment 12): “Rơi vào các con số đô la tròn nhiều hơn so với các số tiền bên cạnh” does not clearly compare frequencies rather than monetary values. This is the standalone finding sentence.  
  Proposed fix: <b>Kể từ năm 2020, trong nhóm số tiền Bitcoin có giá trị dưới 10.000 đô la, các số tiền có giá trị tròn khi quy ra đô la xuất hiện thường xuyên hơn các số tiền có giá trị lân cận; các số tiền có giá trị tròn khi quy ra euro, yên, bảng Anh hay nhân dân tệ ít phổ biến hơn nhiều.</b>
- **F6** (major, segment 15): “Bitcoin có một đỉnh nhỏ ... nhiều hơn các số tiền ngay bên cạnh” introduces an unexplained chart term and does not clearly say that nearby values occurred less often.  
  Proposed fix: Kể từ năm 2020, các số tiền Bitcoin có giá trị tròn khi quy ra đô la, chẳng hạn 50 đô la, xuất hiện thường xuyên hơn các số tiền có giá trị ngay lân cận. Kết quả này cho thấy các số tiền, chứ không cho biết ai đã chọn chúng.
- **F7** (critical, segment 16): “Số tiền đô la tròn vượt thêm nhiều gấp khoảng 13 lần” can be read as a comparison of monetary values. The ratio compares excess counts; “rất ít hoặc không có” also needs to refer to that excess.  
  Proposed fix: Từ năm 2023, số lượng số tiền tròn theo đô la vượt mức kỳ vọng nhiều gấp khoảng 13 lần số lượng vượt mức kỳ vọng tương ứng của euro. Với yên, bảng Anh và nhân dân tệ, phần vượt này rất nhỏ hoặc không có.
- **F8** (major, segment 17): “Các số tiền rất lớn hầu như không cho thấy chúng” makes the amounts the agents and leaves “chúng” unclear. The result is that the excess is barely visible among very large amounts.  
  Proposed fix: Gần như toàn bộ số tiền tròn theo đô la vượt mức kỳ vọng đều có giá trị dưới 3.000 đô la. Ở nhóm số tiền rất lớn, phần vượt này hầu như không xuất hiện.
- **F9** (major, segment 25): In isolation, “các số tiền đô la tròn ... các số tiền euro tròn” sounds like a comparison of amounts denominated in dollars and euros, rather than of Bitcoin amounts whose converted values are round.  
  Proposed fix: Số tiền Bitcoin có giá trị tròn khi quy ra đô la, như 50 đô la, xuất hiện nhiều hơn hẳn số tiền có giá trị tròn khi quy ra euro
- **F10** (major, segment 26): “Số tiền tròn nhiều hơn mức may rủi cho ra” can describe larger monetary values. The chart compares how many amounts were round with how many would be expected by chance.  
  Proposed fix: Phần chênh lệch giữa số lượng số tiền tròn quan sát được và số lượng dự kiến do ngẫu nhiên, theo loại tiền tệ, từ 2023 đến tháng mười một năm 2026
- **F11** (critical, segment 27): “Cao hơn các số tiền lân cận 2,57” can read as a difference in monetary values, and “quá nhỏ để tin được” turns insufficient certainty about the yuan result into a judgment that it is not credible.  
  Proposed fix: Biểu đồ cột, từ 2023 đến tháng 11 năm 2026. Trên mỗi 100 số tiền Bitcoin, số lượng có giá trị tròn khi quy đổi vượt mức dự kiến từ các giá trị lân cận là 2,57 với đô la, 0,19 với euro và 0,15 với nhân dân tệ (mức chênh quá nhỏ để có thể chắc chắn); yên là −0,01 và bảng Anh là −0,09, tức là không có phần vượt. Chỉ tính số tiền Bitcoin có giá trị dưới 10.000 đô la.
- **F12** (critical, segment 33): The duplicate alt text again uses “cao hơn các số tiền lân cận” for a difference in counts and “quá nhỏ để tin được” for insufficient certainty.  
  Proposed fix: Biểu đồ cột, từ 2023 đến tháng 11 năm 2026. Trên mỗi 100 số tiền Bitcoin, số lượng có giá trị tròn khi quy đổi vượt mức dự kiến từ các giá trị lân cận là 2,57 với đô la, 0,19 với euro và 0,15 với nhân dân tệ (mức chênh quá nhỏ để có thể chắc chắn); yên là −0,01 và bảng Anh là −0,09, tức là không có phần vượt. Chỉ tính số tiền Bitcoin có giá trị dưới 10.000 đô la.
- **F13** (critical, segment 39): “Khoảng 2,6 số tiền, nhiều hơn mức may rủi cho ra” can make 2.6 the total rather than the additional count. “Cho mức bằng thế” also suggests exact equality, whereas the comparison counts estimates at least as large.  
  Proposed fix: <b>Hãy nhìn thanh trên cùng.</b> Cứ 100 số tiền có giá trị dưới 10.000 đô la thì có nhiều hơn khoảng 2,6 số tiền tròn theo đô la so với mức dự kiến do ngẫu nhiên. Mức 0,19 của euro nhỉnh hơn kết quả từ các tỷ giá giả lập. Mức 0,15 của nhân dân tệ thì không: 3 trong 16 tỷ giá giả lập cho kết quả ít nhất bằng mức đó. Giá trị bằng hoặc thấp hơn 0 nghĩa là không tìm thấy phần vượt.
- **F14** (critical, segment 46): “Không đọc được đối với euro” sounds like a readability or data-access problem. The limitation is that the 2020–22 result cannot be interpreted for the euro.  
  Proposed fix: 0,22% (gộp cả giai đoạn 2020–22, giai đoạn không thể diễn giải kết quả đối với euro)
- **F15** (major, segment 54): “Các số tiền đô la tròn” in this standalone title sounds like amounts denominated in dollars, not Bitcoin amounts whose dollar values are round.  
  Proposed fix: Số tiền Bitcoin có giá trị tròn khi quy ra đô la, như 50 đô la, phần lớn có giá trị dưới 3.000 đô la
- **F16** (major, segment 55): “Số tiền đô la tròn nhiều hơn” leaves it unclear whether the chart shows larger dollar values or more amounts at round dollar figures.  
  Proposed fix: Số lượng số tiền tròn khi quy ra đô la vượt mức dự kiến do ngẫu nhiên, theo nhóm giá trị, từ 2020 đến tháng mười một năm 2026
- **F17** (major, segment 56): “Các số tiền Bitcoin đô la tròn” does not identify what is counted. The chart shows additional Bitcoin amounts with round dollar values per 100 amounts in each group.  
  Proposed fix: Biểu đồ cột, từ 2020 đến tháng 11 năm 2026: trên mỗi 100 số tiền Bitcoin trong từng nhóm giá trị, số lượng có giá trị tròn khi quy ra đô la vượt mức dự kiến do ngẫu nhiên là 2,81 ở nhóm dưới 3.000 đô la; 1,06 ở nhóm 3.000 đến 10.000 đô la; 1,18 ở nhóm 10.000 đến 30.000 đô la; và 0,04 ở nhóm từ 30.000 đô la trở lên.
- **F18** (major, segment 61): The duplicate alt text again uses “các số tiền Bitcoin đô la tròn,” obscuring the counted event and its comparison with chance.  
  Proposed fix: Biểu đồ cột, từ 2020 đến tháng 11 năm 2026: trên mỗi 100 số tiền Bitcoin trong từng nhóm giá trị, số lượng có giá trị tròn khi quy ra đô la vượt mức dự kiến do ngẫu nhiên là 2,81 ở nhóm dưới 3.000 đô la; 1,06 ở nhóm 3.000 đến 10.000 đô la; 1,18 ở nhóm 10.000 đến 30.000 đô la; và 0,04 ở nhóm từ 30.000 đô la trở lên.
- **F19** (critical, segment 66): “Tỷ lệ đô la tròn vượt thêm” does not name the counted amounts, and “toàn bộ số lượng vượt thêm” leaves the basis of the 97% unclear. The note distinguishes a share of the total excess count from a rate within a group.  
  Proposed fix: <b>Cách đọc:</b> tỷ lệ số tiền tròn theo đô la vượt mức kỳ vọng cao nhất ở nhóm dưới 3.000 đô la và gần bằng không ở nhóm từ 30.000 đô la trở lên. Trong tổng số lượng vượt mức kỳ vọng, 97% thuộc nhóm dưới 3.000 đô la. Mức 0,04 ở nhóm từ 30.000 đô la trở lên là tỷ lệ tính trong chính nhóm đó, không phải số lượng số tiền lớn có giá trị tròn.
- **F20** (major, segment 80): “Điều mà ‘tròn theo đô la’ tính là gì” does not clearly direct readers to the operational definition of what counts as round in dollars.  
  Proposed fix: Tiêu chí xác định một số tiền là “tròn theo đô la” được nêu trong <a href="/glossary/#round-in-dollars">bảng thuật ngữ</a>.
- **F21** (critical, segment 93): “Mọi người ở khắp nơi đều dùng” says everyone everywhere uses these tools. The English says there are people using them around the world, not that everyone does.  
  Proposed fix: Ở khắp nơi trên thế giới đều có người sử dụng các ứng dụng và sàn giao dịch lấy đô la làm đơn vị tính, và bản ghi không cho biết ai sống ở đâu.
- **F22** (critical, segment 95): “Nhiều tín hiệu rõ rệt” turns apparent signals into clear ones, even though the passage explains why those signals could be artefacts.  
  Proposed fix: Nhiều dấu hiệu tưởng như là tín hiệu thực xuất hiện vì tỷ giá nằm gần một bội số tròn của đô la, chẳng hạn peso Mexico gần 20 hoặc franc Thụy Sĩ gần 1.
- **F23** (major, segment 97): “Trong bốn ô yên ... mép trên của khoảng 95%” does not clearly tell a general reader that the number is a bound on the estimated pattern in each of four groups, not a percentage of the amounts or a bound on yen use.  
  Proposed fix: Trong cả bốn nhóm kết quả chúng tôi kiểm tra đối với yên (hai giai đoạn, hai nhóm giá trị), cận trên của khoảng tin cậy 95% không vượt quá 0,09 trên mỗi 100 số tiền.
- **F24** (major, segment 102): “Mức của đô la lặp lại phép đo” does not make clear that the study repeats an earlier measurement with a refined estimator as a consistency check.  
  Proposed fix: Để kiểm tra tính nhất quán, nghiên cứu này đo lại phần vượt của số tiền tròn theo đô la như trong nghiên cứu trước, bằng một bộ ước lượng đã được tinh chỉnh.
- **F25** (major, segment 112): “Một câu trả lời” omits the promise that the answer is one sentence long.  
  Proposed fix: Mỗi nghiên cứu mới được gửi qua email: một câu hỏi, một câu trả lời gói gọn trong một câu và một biểu đồ.
- **F26** (major, segment 115): “Bài viết ở trên tự đứng được” is a literal rendering that does not tell readers they can understand the article without the specialist section.  
  Proposed fix: <span class="lt">Phương pháp và kết quả đầy đủ</span><span class="ld">Kết quả nghiên cứu, các định nghĩa, các phép kiểm tra được đặt ra từ trước, toàn bộ kết quả và những gì chúng tôi đã kiểm tra. Phần này dành cho chuyên gia; có thể đọc và hiểu bài viết ở trên mà không cần đọc phần này.</span>
- **F27** (critical, segment 120): “Số lượng gần kỳ vọng = nền” obscures the expected count in the near band. Later, “đạt ngưỡng đó ... không ô nào khác đạt” makes the 0.1-point floor the only criterion, although another result clears that floor but fails the full rule.  
  Proposed fix: Dùng “số đầu ra kỳ vọng trong dải gần = số đầu ra trong các dải nền × tỷ số độ rộng có thể sử dụng”. Ở phần kết quả thứ cấp, dùng “kết quả của euro đối với các số tiền dưới 10k đô la trong giai đoạn 2023–26 đáp ứng quy tắc đánh giá (0,19 điểm phần trăm, khoảng tin cậy 95% từ 0,12 đến 0,27); không ô nào khác đáp ứng quy tắc”.
- **F28** (major, segment 123): “Tỷ lệ các đầu ra ở số tiền tròn vượt quá mức” can read as the proportion of a separate set of outputs exceeding a cutoff. The definition is a difference from the frequency predicted by nearby values.  
  Proposed fix: “Phần vượt” cho biết tỷ lệ đầu ra có số tiền tròn cao hơn mức dự kiến từ các số tiền lân cận bao nhiêu điểm phần trăm (gọi tắt là “điểm”).
- **F29** (major, segment 126): “Mức của đô la (H1) lặp lại ... một phép đo” makes the measured level the thing that repeats the measurement, obscuring why H1 is not new evidence.  
  Proposed fix: <b>Phần trùng với một nghiên cứu trước:</b> H1 đo lại phần vượt của số tiền tròn theo đô la đã được công bố trong <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [Có thứ gì được định giá bằng bitcoin không, hay tất cả đều bằng đô la?] trên cùng chuỗi khối, nhưng dùng bộ ước lượng đã được tinh chỉnh và xét tất cả đầu ra thay vì các giao dịch đơn giản. Vì vậy, đây là phép kiểm tra tính nhất quán, không phải bằng chứng mới.
- **F30** (critical, segment 127): “Nằm gọn trong một phần tư của giao thức” does not identify the quarter as a tolerance specified by the protocol, and can sound as if it means a quarter of the protocol itself.  
  Proposed fix: Mức thay đổi của mỗi ước lượng đều dưới 0,4% giá trị ban đầu, thấp hơn nhiều so với ngưỡng một phần tư do giao thức quy định, và cả ba phép kiểm tra vẫn đạt.
- **F31** (critical, segment 130): “2,72 điểm phần trăm số đầu ra” attaches percentage points to a count. The finding concerns the difference between two shares of outputs.  
  Proposed fix: Trong giai đoạn từ 2020 đến tháng 11 năm 2026, đối với các số tiền dưới 10.000 đô la, tỷ lệ đầu ra có số tiền tròn theo đô la cao hơn mức kỳ vọng 2,72 điểm phần trăm (khoảng tin cậy 95% từ 2,57 đến 2,88).
- **F32** (critical, segment 131): “Lớn hơn tổng có dấu ... là 2,48 điểm” can attach 2.48 to the signed sum rather than to the difference.  
  Proposed fix: Phần vượt của đô la cao hơn tổng có dấu của các phần vượt đối với euro, yên, bảng Anh và nhân dân tệ một mức chênh lệch 2,48 điểm phần trăm (2,27 đến 2,68);
- **F33** (critical, segment 133): “Số đếm gần trừ kỳ vọng” does not clearly identify the two counts being subtracted, and “không phải một tỷ lệ” leaves an apparent contradiction with the 97%. The source distinguishes a share of the total estimated excess from a rate within the group.  
  Proposed fix: Kết quả mô tả: 97% phần chênh lệch giữa số đầu ra quan sát được gần các giá trị tròn theo đô la và số đầu ra kỳ vọng ở đó (55,4 triệu trong tổng số 57,1 triệu) thuộc nhóm dưới 3.000 đô la. Đây là phần của tổng số lượng vượt mức kỳ vọng theo ước tính, không phải tỷ lệ tính trên số đầu ra của nhóm và cũng không phải số đầu ra có thể xác định riêng lẻ.
- **F34** (major, segment 139): “Ước lượng ngẫu nhiên” can mean making an estimate at random. The limitation concerns estimating the count expected by chance.  
  Proposed fix: <b>Cách ước lượng mức kỳ vọng do ngẫu nhiên.</b> Phương pháp dùng các số tiền có giá trị ngay lân cận mỗi số tròn để ước lượng số lượng dự kiến nếu chỉ do ngẫu nhiên. Cách làm này giả định các số tiền phân bố đều đặn, không có biến động đột ngột ở thang đo đó. Nếu giả định này không đúng, số lượng số tiền tròn vượt mức kỳ vọng mà chúng tôi tính được sẽ bị lệch.
- **F35** (major, segment 150): “Số lượng gần và kỳ vọng” does not identify the two published fields: the observed count in the near band and the expected count in that band.  
  Proposed fix: theo từng ngày, loại tiền tệ hoặc tỷ giá giả lập, và nhóm mức giá trị: số đầu ra quan sát được trong dải gần, số đầu ra kỳ vọng trong dải đó và số đầu ra đủ điều kiện.
- **F36** (major, segment 154): “100 đô la bitcoin” and “bất cứ thứ gì 100 đô la mua được” obscure that the wallet sends a quantity of bitcoin with a dollar value of $100 in the hypothetical example.  
  Proposed fix: Giả sử một ví cho phép người dùng gửi “một lượng bitcoin trị giá 100 đô la”. Khi đó, lượng bitcoin gửi đi sẽ tương ứng với lượng bitcoin mua được bằng 100 đô la trong ngày hôm đó, thường là một số sats lẻ; chỉ giá trị tính bằng đô la mới là số tròn (giá đóng cửa hằng ngày dùng trong nghiên cứu không nhất thiết trùng với tỷ giá của người gửi).
- **F37** (critical, segment 158): “Dữ liệu tổng hợp” can mean aggregated observations, especially on a page about daily aggregates. The reason for the limitation comes from synthetic data with no euro pricing.  
  Proposed fix: Ngay từ đầu, chúng tôi đã xác định rằng không thể diễn giải kết quả của euro trong giai đoạn 2020–22, vì khi áp dụng cho dữ liệu mô phỏng không có định giá bằng euro, phương pháp vẫn cho ra một phần vượt lên tới 0,18 điểm phần trăm trong giai đoạn đó.
- **F38** (major, segment 160): “Chỉ các ngày trong tuần” can be read as any day in the week. The robustness check excludes Saturdays and Sundays.  
  Proposed fix: Bên dưới là phép kiểm tra chỉ tính các ngày từ thứ Hai đến thứ Sáu: cả ba phép kiểm tra vẫn đạt, với H1 ở mức 2,54 điểm.
- **F39** (major, segment 161): “Hạt giống 20261211” is a literal rendering that does not identify the reproducibility parameter as the random-number generator seed.  
  Proposed fix: 10.000 lượt lấy mẫu cho H1 đến H3 (giá trị khởi tạo bộ sinh số ngẫu nhiên: 20261211)
- **F40** (critical, segment 186): “Số placebo lớn bằng” suggests exact equality and does not say what is being compared. The column counts comparison estimates that equal or exceed the observed estimate.  
  Proposed fix: Số tỷ giá giả lập cho kết quả ít nhất bằng ước lượng quan sát được
- **F41** (critical, segment 193): “Không đọc” sounds like the authors did not read the result. This is a protocol restriction on interpreting it because of a known estimator artefact.  
  Proposed fix: Không diễn giải (do sai lệch kỹ thuật đã biết của bộ ước lượng, theo giao thức)
- **F42** (critical, segment 199): “Không đọc” again obscures the pre-specified restriction on interpreting the result.  
  Proposed fix: Không diễn giải (do sai lệch kỹ thuật đã biết của bộ ước lượng, theo giao thức)
- **F43** (critical, segment 297): “3 trong 16 placebo của nó lớn bằng” suggests that three estimates exactly equal the yuan estimate. The rule counts estimates at least as large.  
  Proposed fix: Tuy nhiên, 3 trong 16 tỷ giá giả lập cho kết quả ít nhất bằng ước lượng của nhân dân tệ (khoảng kết quả giả lập từ −0,262 đến 0,394), nên ô này được xếp là “không phát hiện”.
- **F44** (critical, segment 301): “Ba trong 16 placebo của nó lớn bằng” suggests exact equality instead of the equal-or-greater comparison used to assess the yuan estimate.  
  Proposed fix: 0,15 điểm; ba trong 16 tỷ giá giả lập cho kết quả ít nhất bằng mức đó, nên không thể phân biệt kết quả của nhân dân tệ với các kết quả giả lập.
- **F45** (major, segment 304): “Mười bốn ô ... đã được đọc” describes reading data rather than interpreting fourteen results under the stated rule.  
  Proposed fix: Mười bốn ô kết quả, phân theo loại tiền tệ, giai đoạn và nhóm giá trị, được đưa vào diễn giải.
- **F46** (major, segment 305): “Chỉ tính các ngày trong tuần” does not explicitly identify the weekday-only subset and can be read as including every day of the week.  
  Proposed fix: chỉ tính các ngày từ thứ Hai đến thứ Sáu (1.804 ngày)
- **F47** (major, segment 307): “Số đếm gần trừ kỳ vọng của đô la” obscures what the 55.4 million and 1.7 million measure.  
  Proposed fix: Đối với đô la, chênh lệch giữa số đầu ra quan sát được gần các giá trị tròn và số đầu ra kỳ vọng ở đó là 55,4 triệu trong nhóm nhỏ nhất, so với khoảng 1,7 triệu ở ba nhóm còn lại cộng lại.
- **F48** (major, segment 310): “Các số tiền đô la tròn ... phổ biến trong Bitcoin” sounds like dollar-denominated amounts were present in Bitcoin rather than Bitcoin amounts matching round dollar figures.  
  Proposed fix: Số tiền Bitcoin có giá trị tròn khi quy ra đô la, như 50 đô la, xuất hiện phổ biến trong từng năm
- **F49** (major, segment 311): “Các số tiền ở con số đô la tròn so với các số tiền lân cận” does not make clear that the chart compares frequencies, not monetary values.  
  Proposed fix: Tần suất xuất hiện của số tiền có giá trị tròn khi quy ra đô la so với số tiền có giá trị lân cận, theo từng năm, từ 2020 đến 2026
- **F50** (major, segment 312): “Đường đô la tròn” and “đường euro tròn” are unclear in standalone alt text: the reader cannot tell what the lines or the figures per 100 represent.  
  Proposed fix: Biểu đồ theo năm về số tiền Bitcoin có giá trị dưới 10.000 đô la, từ 2020 đến tháng 11 năm 2026. Với đô la, số lượng số tiền tròn vượt mức kỳ vọng luôn cao hơn 0 rõ rệt, ở mức 1,9 đến 3,2 trên mỗi 100 số tiền. Với euro, mức vượt luôn dưới 0,4 trên mỗi 100; các điểm từ 2020 đến 2022 không đủ tin cậy để diễn giải.
- **F51** (major, segment 315): The duplicate alt text again leaves the measured quantity unidentified in “đường đô la tròn,” “đường euro tròn,” and “trên mỗi 100.”  
  Proposed fix: Biểu đồ theo năm về số tiền Bitcoin có giá trị dưới 10.000 đô la, từ 2020 đến tháng 11 năm 2026. Với đô la, số lượng số tiền tròn vượt mức kỳ vọng luôn cao hơn 0 rõ rệt, ở mức 1,9 đến 3,2 trên mỗi 100 số tiền. Với euro, mức vượt luôn dưới 0,4 trên mỗi 100; các điểm từ 2020 đến 2022 không đủ tin cậy để diễn giải.
- **F52** (critical, segment 318): “Các chấm rỗng ... không thể đọc được” suggests an illegible chart rather than a restriction on interpreting the euro estimates.  
  Proposed fix: Các giá trị của euro từ 2023 đến 2026 luôn dưới nửa phần trăm; không thể diễn giải các giá trị từ 2020 đến 2022, được biểu thị bằng các chấm rỗng (lý do được nêu trong bảng kết quả theo loại tiền tệ, giai đoạn và nhóm giá trị ở trên).
- **F53** (major, segment 329): “Loại tiền tệ quản lý của chính sàn đó” sounds like a currency managed by the exchange. The threshold is denominated in the currency used to regulate that exchange.  
  Proposed fix: mỗi ngưỡng được tính bằng đồng tiền dùng trong quy định áp dụng cho sàn tương ứng, nên có thể xác định đồng tiền dựa vào sàn nơi giao dịch diễn ra.
- **F54** (major, segment 332): “Các số tiền euro tròn nổi bật hơn cả 16 loại tiền tệ giả lập” compares amounts directly with currencies in a standalone chart title, instead of comparing the euro result with results from the invented rates.  
  Proposed fix: Số tiền tròn khi quy ra euro nổi bật hơn kết quả từ cả 16 tỷ giá giả lập đã thử
- **F55** (major, segment 333): “Số tiền tròn nhiều hơn mức may rủi cho ra” again leaves the standalone chart subtitle open to a reading about higher values rather than extra occurrences.  
  Proposed fix: Số lượng số tiền tròn vượt mức dự kiến do ngẫu nhiên, từ 2023 đến tháng mười một năm 2026: chấm lớn cho tiền tệ thực, chấm nhỏ cho tỷ giá giả lập
- **F56** (critical, segment 334): “0,06 phần vượt thêm trên mỗi 100” leaves the counted unit unclear. The surrounding chart table identifies 0.06 as the upper comparison value for the euro, not a ceiling for every currency.  
  Proposed fix: Biểu đồ chấm về số tiền Bitcoin, từ 2023 đến tháng 11 năm 2026. Với euro, mười sáu tỷ giá giả lập cho kết quả tối đa là 0,06 số tiền tròn vượt mức dự kiến trên mỗi 100 số tiền Bitcoin. Kết quả của euro cao hơn hẳn, ở mức 0,19. Kết quả của nhân dân tệ và yên nằm trong khoảng do các tỷ giá giả lập tương ứng tạo ra; kết quả của bảng Anh thấp hơn khoảng tương ứng.
- **F57** (critical, segment 339): The duplicate alt text again omits the counted unit after “0,06” and leaves the euro-specific comparison ceiling unqualified.  
  Proposed fix: Biểu đồ chấm về số tiền Bitcoin, từ 2023 đến tháng 11 năm 2026. Với euro, mười sáu tỷ giá giả lập cho kết quả tối đa là 0,06 số tiền tròn vượt mức dự kiến trên mỗi 100 số tiền Bitcoin. Kết quả của euro cao hơn hẳn, ở mức 0,19. Kết quả của nhân dân tệ và yên nằm trong khoảng do các tỷ giá giả lập tương ứng tạo ra; kết quả của bảng Anh thấp hơn khoảng tương ứng.
- **F58** (critical, segment 344): “Nằm bên phải cả 16 tỷ giá giả lập” and “thấp hơn cả 16 tỷ giá” compare excess estimates with raw exchange rates. “Ba trong số đó lớn bằng” also suggests exact equality.  
  Proposed fix: Kết quả quan sát của euro, 0,19%, nằm bên phải kết quả từ cả 16 tỷ giá giả lập, nhưng chỉ nhỉnh hơn một chút. Mức 0,15% của nhân dân tệ nằm trong khoảng kết quả từ các tỷ giá giả lập tương ứng (ba tỷ giá cho kết quả ít nhất bằng mức này); mức -0,01% của yên cũng nằm trong khoảng tương ứng, còn mức -0,09% của bảng Anh thấp hơn kết quả từ cả 16 tỷ giá giả lập tương ứng.
- **F59** (major, segment 348): “Các tỷ giá giả lập, từ thấp nhất đến cao nhất” labels the raw exchange rates. The rows contain the range of excess estimates computed using those rates.  
  Proposed fix: Khoảng kết quả theo tỷ giá giả lập, từ thấp nhất đến cao nhất
- **F60** (critical, segment 349): “Các tỷ giá giả lập lớn bằng tỷ giá thật” says the rates themselves are equal. The column counts rates that yield excess estimates equal to or greater than the estimate from the real rate.  
  Proposed fix: Số tỷ giá giả lập cho kết quả ít nhất bằng kết quả theo tỷ giá thực
- **F61** (critical, segment 364): “Khoảng 2,6 trên mỗi 100 số tiền rơi vào” can be read as the total observed count, and “cho mức bằng thế” suggests that three yuan comparison estimates exactly equal 0.15%.  
  Proposed fix: Dùng “2,57% nghĩa là, cứ 100 số tiền có giá trị dưới 10.000 đô la thì có nhiều hơn khoảng 2,6 số tiền tròn theo đô la so với mức dự kiến do ngẫu nhiên”. Với nhân dân tệ, dùng “3 trong 16 tỷ giá giả lập tương ứng cho kết quả ít nhất bằng mức đó”.
- **F62** (major, segment 365): “Số tiền bitcoin đô la tròn” and “mỗi cột là số tiền nhiều hơn” obscure that the bars show excess counts divided by the total count within each group, not monetary values.  
  Proposed fix: <b>Số tiền Bitcoin có giá trị tròn khi quy ra đô la phần lớn là các số tiền nhỏ.</b> Mỗi cột lấy số lượng số tiền tròn theo đô la vượt mức dự kiến do ngẫu nhiên trong nhóm đó, chia cho tổng số lượng số tiền được đếm trong cùng nhóm.
- **F63** (critical, segment 366): “Các số tiền của một năm tròn” makes “tròn” modify the year instead of the amounts, changing what each dot represents. “Không thể đọc được” also obscures the restriction on interpreting the euro values.  
  Proposed fix: Dùng “Mỗi chấm thể hiện mức chênh lệch giữa tỷ lệ số tiền có giá trị tròn quan sát được trong một năm và tỷ lệ dự kiến do ngẫu nhiên”. Với euro, dùng “không thể diễn giải các giá trị từ 2020 đến 2022, được biểu thị bằng các chấm rỗng, vì phương pháp có sai lệch đã biết đối với euro trong những năm đó”.
- **F64** (major, segment 373): “Euro lúc đầu trông lớn” and “đặt euro gần đây vào trong mức” make the currency itself the measured quantity rather than the rounding pattern in the exploratory sample.  
  Proposed fix: Khi khảo sát mẫu 1 trên 100, ban đầu chúng tôi thấy mẫu hình của euro có vẻ lớn. Phần lớn mức đó hóa ra là do một đặc điểm của phương pháp mà chúng tôi đã hiệu chỉnh. Sau đó, một phiên bản chặt chẽ hơn của phép đo cho thấy mẫu hình của euro trong giai đoạn gần đây nằm trong phạm vi có thể xuất hiện do ngẫu nhiên.
- **F65** (critical, segment 383): “Số khối đã đọc” specifically labels a count. The English label does not specify a count, and the study identifies the blocks by a range of heights.  
  Proposed fix: Các khối đã đọc
- **F66** (major, segment 392): “Các số đếm gần và kỳ vọng” does not say what is counted, and “không có ... số tiền” can sound as if the aggregates contain no information about amounts. The disclosure distinguishes the published summary counts from individual records.  
  Proposed fix: với mỗi ngày, loại tiền tệ hoặc tỷ giá giả lập, và nhóm mức giá trị, dữ liệu gồm số đầu ra quan sát được gần các số tiền tròn, số đầu ra kỳ vọng ở đó và số đầu ra đủ điều kiện. Không công bố từng giao dịch, từng số tiền hay địa chỉ.
- **F67** (major, segment 399): “Các phép kiểm tra tổng hợp” suggests combined tests rather than tests on synthetic data.  
  Proposed fix: Khảo sát trên mẫu 1 trên 100, với hai vòng rà soát AI bên ngoài và các phép kiểm tra trên dữ liệu mô phỏng
- **F68** (major, segment 414): “Mọi phát hiện đều đã được trả lời” can be mistaken for the study’s findings. Here the authors responded to every point raised in the review.  
  Proposed fix: Đã xong (ngày 11 tháng 12 năm 2026): rà soát phương pháp và biên tập, vòng 1; mọi vấn đề nêu trong rà soát đều đã được phản hồi
- **F69** (major, segment 420): “Trừ ngẫu nhiên (có che dải)” sounds as if randomness itself is subtracted. The measure subtracts the amount expected by chance and accounts for masked portions of the bands.  
  Proposed fix: <a href="/methods/measures/#round-currency-net-masked">Tròn theo một loại tiền tệ, sau khi trừ mức kỳ vọng do ngẫu nhiên (có tính đến các phần bị che trong các dải)</a> <span class="muted">(phiên bản 1)</span>

## Could not verify

- The English alt text in segments 334 and 339 does not explicitly limit 0.06 to the euro. The supplied comparison table supports that reading, but the chart itself was not supplied.
- The displayed value next to “Blocks read” in segment 383 was not supplied, so I could not check whether the interface shows a range of block heights or a count.
- The protocol itself was not supplied, so I could not verify the exact definition of the one-quarter tolerance referenced in segment 127.
