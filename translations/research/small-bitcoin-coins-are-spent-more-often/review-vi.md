# Translation review: /vi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `45b437de22628e20f2ee24f8138fc69948b8da2d6593590943f30346226f643d`; 16057 tokens in, 6258 out; about $0.09.

Segments reviewed this round: [2, 14, 59, 69, 118, 125, 161, 172, 182, 199, 201, 204, 222, 241, 247, 303, 337, 362] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The description does not clearly distinguish how often individual coins were spent from how much bitcoin was spent, and the H1 methods summary specifies a bootstrap block length that the English does not give.

## Findings

- **F1** (critical, segment 2): “Được chi tiêu … nhiều hơn” can mean that more bitcoin was spent, rather than that individual small coins were spent more often. “Bitcoin chi tiêu giảm” does not clearly name the separate measure, the total amount of bitcoin spent. The standalone description also leaves “coin” unexplained and does not say explicitly that the unresolved question concerns how much of that drop age explains.  
  Proposed fix: Gần đây, những coin chứa ít bitcoin (mỗi coin là một phần bitcoin riêng lẻ) được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) thường xuyên hơn so với những coin cùng độ tuổi trong giai đoạn 2013–16. Lượng bitcoin được chi tiêu thấp hơn; chưa xác định được độ tuổi của các coin giải thích được bao nhiêu phần của mức giảm này.
- **F2** (major, segment 118): “Quét cohort toàn chuỗi” leaves the English term “cohort” unexplained in Vietnamese, obscuring that the scan groups outputs by when they were created.  
  Proposed fix: Replace “Từ một lần quét cohort toàn chuỗi” with “Từ một lần quét toàn bộ chuỗi theo các nhóm đầu ra phân theo thời điểm tạo”.
- **F3** (critical, segment 118): “Bootstrap theo khối gồm hai quý” adds a two-quarter block length to the H1 interval. The English says “quarter-block bootstrap” without specifying that length here; the two-quarter comparison in segment 201 is for a different interval.  
  Proposed fix: Replace “khoảng 95% theo bootstrap theo khối gồm hai quý: 0,39–0,96” with “khoảng ước lượng 95% tính bằng bootstrap theo các khối thời gian tính theo quý: 0,39–0,96”.
- **F4** (major, segment 201): “Dự đoán mù” can read as a blind guess. The limitation is that the prediction was not made without prior knowledge of the data: the researchers had already seen rough estimates when they chose the threshold.  
  Proposed fix: Chúng tôi chọn ngưỡng đó sau khi đã thấy các ước lượng sơ bộ, nên đây không phải là một dự đoán được đưa ra trước khi xem dữ liệu.
- **F5** (major, segment 241): The standalone alt text leaves “coin” unexplained, so a Vietnamese reader could take “phân nhóm coin” to mean grouping different cryptocurrencies. “Đã tồn tại lâu hơn” also leaves out the sense of coins going longer without being moved.  
  Proposed fix: Biểu đồ chấm có một chấm cho mỗi cách trong 27 cách phân nhóm theo độ tuổi của các coin (những phần bitcoin riêng lẻ). Mỗi chấm cho biết các coin chưa được chuyển đi trong thời gian dài hơn có thể giải thích bao nhiêu phần của mức giảm về lượng bitcoin được chi tiêu (tức được chuyển đi); tất cả các chấm đều nằm trong khoảng từ 37% đến 60%.
- **F6** (major, segment 247): The standalone alt text leaves “coin” unexplained, so a Vietnamese reader could take “phân nhóm coin” to mean grouping different cryptocurrencies. “Đã tồn tại lâu hơn” also leaves out the sense of coins going longer without being moved.  
  Proposed fix: Biểu đồ chấm có một chấm cho mỗi cách trong 27 cách phân nhóm theo độ tuổi của các coin (những phần bitcoin riêng lẻ). Mỗi chấm cho biết các coin chưa được chuyển đi trong thời gian dài hơn có thể giải thích bao nhiêu phần của mức giảm về lượng bitcoin được chi tiêu (tức được chuyển đi); tất cả các chấm đều nằm trong khoảng từ 37% đến 60%.
- **F7** (major, segment 337): “Quét cohort toàn chuỗi” leaves the reader to guess what “cohort” means in this summary of what was checked.  
  Proposed fix: Lần quét toàn bộ chuỗi theo các nhóm đầu ra phân theo thời điểm tạo (khối 0–979.718) được đối chiếu với ảnh chụp trạng thái UTXO tại khối cuối của lần quét (chỉ đối chiếu số dư tại khối đó; xem Giới hạn xác thực)
- **F5@r2** (critical, segment 101): The bracketed Vietnamese title omits “In 2014–25”. Keeping the dates in the English link does not carry the study period into the Vietnamese title.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu nhiều hơn, nhưng gần đây mức chênh lệch đã thu hẹp]
- **F6@r2** (critical, segment 105): The bracketed Vietnamese title omits “In 2014–25”. The period applies to the cited study, not to this segment’s separate comparison after 2022.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu nhiều hơn, nhưng gần đây mức chênh lệch đã thu hẹp]
- **F1@r1@r2** (major, segment 1): In the standalone title, “được chi tiêu” can be read as being used to make purchases. The study counts movements, including those that are not payments.  
  Proposed fix: Bitcoin được chi tiêu (tức được chuyển đi, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?

## Could not verify

- Whether the references to “Phương pháp và kết quả đầy đủ” and to the table “What survives the alternatives” reproduce the actual Vietnamese heading and table title exactly; those labels were not supplied separately. “Giới hạn xác thực” does match the supplied heading in segment 125.
- Whether “the larger of the other sizes” in segments 118 and 201 means the group with the larger residual or the group with larger coins. The Vietnamese specifies the larger residual; the supplied English allows either reading without the test definition.
- First-use glosses in the omitted portions of the page.
