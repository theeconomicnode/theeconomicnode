# Translation review: /vi/questions/bitcoin-spent-less/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e1e9d4c1b96e5b3a930353a3aaa4222252ea445c35b79f449675a1b8a571eaf0`; 11886 tokens in, 3918 out; about $0.03.

## Verdict

Only after the fixes below. The description changes the comparison group and leaves the denominator implicit, the study summary introduces an unspecified threshold, and the interpretation can be read as describing an absolute amount rather than a share.

## Findings

- **F1** (major, segment 1): In the standalone title, “được chi tiêu” can be read as paying for something. It lacks the required first-use gloss that the study counts movement, not necessarily payment.  
  Proposed fix: Bitcoin có được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) ít hơn trước không?
- **F2** (critical, segment 2): “so với coin cùng tuổi” drops “small” from the comparison group. The English compares small coins with small coins of the same age, not with coins of any size.  
  Proposed fix: so với các coin nhỏ cùng tuổi trong giai đoạn 2013 đến 2016.
- **F3** (critical, segment 2): “tỷ lệ bitcoin được chi tiêu” omits the denominator: all existing bitcoin.  
  Proposed fix: Nhưng mỗi năm, phần được chi tiêu chiếm tỷ lệ nhỏ hơn trong toàn bộ lượng bitcoin hiện có.
- **F4** (major, segment 2): In the standalone description, “Các coin nhỏ gần đây được chi tiêu” neither identifies coins as separate pieces of bitcoin nor explains that spending means movement, not necessarily payment.  
  Proposed fix: Gần đây, các coin có lượng bitcoin nhỏ (mỗi coin là một phần bitcoin riêng lẻ) được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) thường xuyên hơn một chút
- **F5** (major, segment 5): The visible page heading uses “được chi tiêu” without the first-use gloss, so readers can mistake the question for one about payments rather than movement.  
  Proposed fix: Bitcoin có được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) ít hơn trước không?
- **F6** (critical, segment 8): “một kết quả sát ngưỡng” says the result was close to a threshold. “A narrow result” does not identify a threshold or say how close the result was to one.  
  Proposed fix: một kết quả có phạm vi hẹp
- **F7** (critical, segment 12): “lượng nguồn cung hiện có đã di chuyển mỗi năm” can be read as the absolute quantity moved. In context, the English refers to the share of the existing supply that moved.  
  Proposed fix: Kết quả này cho biết tỷ lệ bitcoin hiện có được di chuyển mỗi năm, chứ không cho biết số người sử dụng Bitcoin có giảm hay không.

## Could not verify

- Segment 2: The English description ends after “was,” so its missing ending cannot be checked.
- Segment 8: The English does not explicitly say whether “narrow” refers to the scope of the result or to a small margin. The proposed wording follows the scope reading.

## Minimal-diff review, 2026-12-28

Segments [2, 12, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The standalone description needs to identify bitcoin and explain what is being counted, and the body needs to preserve the distinction between coin age and holding period.

- **F8** (major, segment 2): “Coin nhỏ … được chi tiêu” does not identify bitcoin in the standalone description or explain that a coin is a separate piece of bitcoin and that being spent means being moved, not necessarily used for payment.  
  Proposed fix: Replace the opening through “hơn chút” with “Gần đây, các coin nhỏ (những mẩu bitcoin riêng lẻ chứa ít bitcoin) được chi tiêu (tức là được chuyển đi, không nhất thiết để thanh toán) thường xuyên hơn một chút”.
- **F9** (critical, segment 2): In “coin nhỏ cùng tuổi 2013–2016,” the years appear to date the coins rather than identify the period in which their spending frequency was measured.  
  Proposed fix: Replace the comparison with “so với mức ghi nhận ở các coin nhỏ cùng tuổi trong giai đoạn 2013–2016.”
- **F10** (critical, segment 12): “Tuổi của một coin không cho biết ai đó đã giữ nó bao lâu” says that coin age provides no information about how long someone held it. The English makes the narrower distinction that coin age is not itself anyone’s holding period.  
  Proposed fix: Tuổi của một coin không đồng nghĩa với thời gian nắm giữ coin đó của bất kỳ ai.
- **F11** (major, segment 13): “Bạn có muốn kiểm tra” makes the reader the likely person doing the testing, rather than asking whether they want the test done. “Cách cắt dữ liệu” is a literal calque that does not clearly convey a different way of dividing the data.  
  Proposed fix: Bạn có muốn chúng tôi kiểm tra điều này cho một giai đoạn khác hoặc theo một cách phân chia dữ liệu khác không?
- **F12** (major, segment 14): “Các phân tích chỉ trả lời một câu hỏi trên chuỗi khối” suggests that each analysis delivers an answer and can be read as saying the analysis runs on the blockchain. The English describes the scope of each analysis and the source of its data.  
  Proposed fix: Mỗi phân tích của chúng tôi tập trung vào một câu hỏi và sử dụng dữ liệu từ chuỗi khối (blockchain) công khai của Bitcoin.
- **F13** (major, segment 15): “Xem các quy mô” leaves it unclear that the link shows the available sizes of commissioned analyses.  
  Proposed fix: <a href="/work-with-us/">Xem các gói phân tích và câu hỏi mẫu</a>
