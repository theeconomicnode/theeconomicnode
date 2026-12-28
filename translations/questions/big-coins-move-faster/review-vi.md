# Translation review: /vi/questions/big-coins-move-faster/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7802e41003b46f6d43861257742b85d1cd2c4c1ff48dd5e6b3ffb84ca35fbbc3`; 11820 tokens in, 3547 out; about $0.03.

## Verdict

Only after the fixes below. The description needs to identify the unit and both sides of the comparison, and the full English source is needed to verify its final clause. The translation also needs to distinguish movement from spending in the ordinary sense and restore the period and comparison in the cited study title.

## Findings

- **F1** (major, segment 1): In the standalone title, “coin bitcoin lớn” and “coin nhỏ” can sound like different types of currency. The question is about separate pieces that contain more or less bitcoin.  
  Proposed fix: Các coin chứa nhiều bitcoin có di chuyển nhanh hơn các coin chứa ít bitcoin không?
- **F2** (critical, segment 2): “Các coin từ 100 trở lên” does not say that 100 is the amount of bitcoin in each coin, and “so với coin nhỏ nhất” compares bitcoin on one side with coins on the other. The English compares how often the bitcoin in each group was spent.  
  Proposed fix: Trong mười hai năm, bitcoin nằm trong các coin chứa từ 100 bitcoin trở lên được chi tiêu với tần suất gấp khoảng 39 lần so với bitcoin nằm trong các coin chứa ít bitcoin nhất.
- **F3** (major, segment 2): The standalone description uses “coin” and “được chi tiêu” without the required first-use glosses. Readers can mistake a coin for a currency and interpret spending as payment.  
  Proposed fix: At first use, write “coin (phần bitcoin riêng lẻ)” and “được chi tiêu (tức là được chuyển đi, không nhất thiết là để thanh toán)”.
- **F4** (major, segment 2): The translation ends at “đã thu hẹp”, but the English starts another sentence, “Big coins still”, and cuts off. The translation does not carry that final qualification.  
  Proposed fix: Obtain the complete English sentence before publication. If it is “Big coins still moved faster”, as in segment 8, append “Các coin chứa nhiều bitcoin vẫn di chuyển nhanh hơn.”
- **F5** (major, segment 5): The repeated heading “Các coin bitcoin lớn … coin nhỏ” does not make clear that size refers to the amount of bitcoin in each coin.  
  Proposed fix: Các coin chứa nhiều bitcoin có di chuyển nhanh hơn các coin chứa ít bitcoin không?
- **F6** (major, segment 6): The page defines “coin” through “được chi tiêu” but does not explain that this means being moved, not necessarily being used to pay someone. Without the gloss, the definition invites a payment interpretation.  
  Proposed fix: Coin là một phần bitcoin riêng lẻ đang chờ được chi tiêu (tức là được chuyển đi, không nhất thiết là để thanh toán).
- **F7** (major, segment 12): “Người nắm giữ lớn” leaves unclear what makes the holders large. The English means people who hold a large amount of bitcoin.  
  Proposed fix: Coin lớn di chuyển không đồng nghĩa với việc những người nắm giữ nhiều bitcoin chi tiêu.
- **F8** (major, segment 12): “Một mô hình … có thể không còn đúng” reads as a model that may cease to be valid. The English is about an observed pattern that may not recur in the next period.  
  Proposed fix: Và điều quan sát được trong một giai đoạn có thể không lặp lại trong giai đoạn kế tiếp.
- **F9** (critical, segment 13): The bracketed title omits “In 2014–25”. It also renders “but less so lately” as “nhưng gần đây thì ít hơn”, which can imply that large coins were spent less often in absolute terms, rather than that the difference in frequency narrowed.  
  Proposed fix: Replace only the bracketed translation with “[Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp]”.

## Could not verify

- The exact wording after “Big coins still” in segment 2. Segment 8 suggests a completion but does not establish the wording of the description.

## Minimal-diff review, 2026-12-28

Segments [2, 13, 14, 15, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description changes what the 39-fold comparison refers to, and the translated study title drops the years covered.

- **F10** (critical, segment 2): “So với các coin nhỏ nhất” compares bitcoin in the largest coins with the smallest coins themselves. The English compares how often bitcoin in each group was spent.  
  Proposed fix: Replace “so với các coin nhỏ nhất” with “so với bitcoin trong các coin nhỏ nhất”.
- **F11** (major, segment 2): In the standalone description, “coin” is unexplained and “được chi tiêu” can be read as referring to purchases. The measure counts bitcoin being moved, whether or not it was used to pay someone.  
  Proposed fix: At first mention, use “coin (mẩu bitcoin riêng lẻ)”. Replace “được chi tiêu” with “được chi tiêu (tức là được chuyển đi, không nhất thiết để thanh toán)”.
- **F12** (major, segment 13): “Bạn có muốn kiểm tra” reads as asking whether readers want to do the testing themselves, while the English asks whether they want the test done. “Cách cắt dữ liệu” is also an opaque calque for a different way of dividing up the data.  
  Proposed fix: Bạn có muốn điều này được kiểm tra cho một giai đoạn khác hoặc với một cách phân chia dữ liệu khác không?
- **F13** (major, segment 14): “Các phân tích chỉ trả lời một câu hỏi” describes analyses that deliver an answer to one question. The English defines the scope of each analysis without promising that it will settle the question.  
  Proposed fix: Chúng tôi thực hiện các phân tích trên dữ liệu từ chuỗi khối (blockchain) Bitcoin công khai, mỗi phân tích tập trung vào một câu hỏi.
- **F14** (major, segment 14): “Kèm một ghi chú ngắn về phương pháp, dữ liệu và mã” can mean a single note about the method, data and code. The English says the data and code are themselves delivered alongside the short methods note.  
  Proposed fix: Mỗi phân tích tập trung gồm một câu hỏi và một phương pháp được nêu rõ. Khi bàn giao, chúng tôi gửi kèm một ghi chú phương pháp ngắn cùng với dữ liệu và mã.
- **F15** (critical, segment 16): “Trong cả giai đoạn khảo sát” drops the explicit period “2014–25” from the bracketed translation. The linked English title retains the dates, but a Vietnamese reader should not have to rely on it for the period.  
  Proposed fix: In the bracketed title, replace “Trong cả giai đoạn khảo sát” with “Trong giai đoạn 2014–25”. Leave the linked English title unchanged.
- **F16** (major, segment 16): “Các coin lớn được chi tiêu nhiều hơn” can mean that a larger amount of bitcoin was spent, rather than that the coins were spent more often. The bracketed title also uses “coin” without identifying it as bitcoin.  
  Proposed fix: In the bracketed title, replace “các coin lớn được chi tiêu nhiều hơn” with “các coin bitcoin lớn được chi tiêu thường xuyên hơn”.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Publish as a labelled translation only after the fixes below. The description and results passage need to distinguish coin movements from payments, the offer needs to preserve who would do the work and what it promises, and the cited title needs its study period restored.

- **F17** (major, segment 2): In this standalone description, “các coin … được chi tiêu” leaves “coin” undefined and can make the 39-fold comparison sound like a comparison of payments rather than movements of separate pieces of bitcoin.  
  Proposed fix: Trong mười hai năm, các coin bitcoin (mỗi coin là một mẩu bitcoin riêng lẻ) chứa từ 100 bitcoin trở lên được chi tiêu (tức là được chuyển đi, không nhất thiết để trả cho ai) với tần suất gấp khoảng 39 lần so với các coin nhỏ nhất được kiểm tra, tính trên cùng một lượng bitcoin.
- **F18** (major, segment 8): “Một mẩu bitcoin đang chờ được chi tiêu” drops “riêng lẻ” from the page’s definition of a coin and leaves “chi tiêu” open to the everyday reading of making a payment. The frequency comparison counts movements whether or not anyone was paid.  
  Proposed fix: Ở đây, coin là một mẩu bitcoin riêng lẻ đang chờ được chi tiêu (tức là được chuyển đi, không nhất thiết để trả cho ai).
- **F19** (major, segment 13): “Bạn có muốn kiểm tra” asks whether the reader wants to do the test. “Want this tested” asks whether the reader wants the test done for them, as the following offer makes clear.  
  Proposed fix: Bạn có muốn chúng tôi kiểm tra điều này cho một giai đoạn khác hoặc với một cách phân chia dữ liệu khác không?
- **F20** (critical, segment 14): “Các phân tích chỉ trả lời một câu hỏi” says the analyses answer a question. “One-question analyses” defines the scope of the work without promising that the question can be answered.  
  Proposed fix: Chúng tôi thực hiện các phân tích, mỗi phân tích tập trung vào một câu hỏi, dùng dữ liệu từ chuỗi khối (blockchain) Bitcoin công khai. Mỗi phân tích tập trung xem xét một câu hỏi bằng một phương pháp được nêu rõ và được gửi kèm một ghi chú phương pháp ngắn, dữ liệu và mã.
- **F21** (critical, segment 16): The bracketed translation “Các coin lớn được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch thu hẹp” omits “In 2014–25,” which sets the period for the finding. It also leaves “coin” unqualified by “bitcoin” in the translated title.  
  Proposed fix: Viết dựa trên nghiên cứu <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [Trong giai đoạn 2014–25, các coin bitcoin lớn được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp], ngày 14 tháng 12 năm 2026.
