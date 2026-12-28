# Translation review: /vi/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `582b154bced97e588b009121d02af674afc86a93d1ae6cdf113d1359f731bb8b`; 14269 tokens in, 7963 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to distinguish on-chain movement from payment, make the units and comparisons unambiguous, and explain technical terms that otherwise make some questions hard to understand on their own.

## Findings

- **F1** (critical, segment 2): “Kèm điều nghiên cứu tìm thấy và không xác lập” joins both verbs to the same object, making it sound as though the study found and did not establish the same thing. The English presents the finding and the limitation separately.  
  Proposed fix: Các câu hỏi đơn giản về Bitcoin với vai trò là tiền. Câu trả lời cho từng câu hỏi chỉ dựa trên các phép kiểm tra chúng tôi đã công bố và nêu rõ nghiên cứu phát hiện được gì, cũng như những gì nghiên cứu không xác lập được.
- **F2** (major, segment 5): “Các thử nghiệm … trên chuỗi khối Bitcoin” can read as experiments carried out on the network rather than tests of its record. This first use also omits the glossary form “chuỗi khối (blockchain)”.  
  Proposed fix: Chúng tôi chỉ trả lời dựa trên các phép kiểm tra dữ liệu chuỗi khối (blockchain) của Bitcoin mà chính chúng tôi đã công bố. Mỗi câu trả lời nêu rõ nghiên cứu phát hiện được gì, không xác lập được điều gì và có thể hiểu kết quả ra sao.
- **F3** (major, segment 9): “Bước bitcoin lớn” and “theo bước nhỏ” do not tell Vietnamese readers what is being compared: amounts that fall on round bitcoin values at wider or narrower intervals.  
  Proposed fix: Chuỗi khối không cho biết người ta dùng đơn vị tiền tệ nào để định giá. Chỉ có một dấu hiệu yếu: trong số các khoản dưới 100 đô la Mỹ vào năm 2025, số tiền tròn theo đô la Mỹ thường gặp hơn số tiền trùng với các mốc cách đều nhau theo nấc lớn tính bằng bitcoin, nhưng không thường gặp hơn số tiền trùng với các mốc theo nấc nhỏ.
- **F4** (major, segment 12): At its first use, “chi tiêu” has no gloss and ordinarily means spending on purchases. The question is about bitcoin moving on-chain, whether or not anyone was paid.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">Bitcoin có ít được chi tiêu (tức là được di chuyển trên chuỗi khối, không nhất thiết là để thanh toán) hơn trước không?</a>
- **F5** (critical, segment 13): “Toàn bộ bitcoin hiện có” can make today's total bitcoin supply sound like the denominator for the annual shares. Each share is measured against the bitcoin that existed in that year.  
  Proposed fix: Nhưng trong mỗi năm gần đây, tỷ lệ bitcoin được chi tiêu trên tổng lượng bitcoin tồn tại trong năm đó thấp hơn so với giai đoạn từ năm 2016 đến năm 2017.
- **F6** (critical, segment 17): “Các coin từ 100 trở lên” leaves 100 open to being read as a count of coins. The threshold is 100 bitcoin in each coin.  
  Proposed fix: Trong mười hai năm, bitcoin nằm trong các coin chứa ít nhất 100 bitcoin mỗi coin được chi tiêu với tần suất gấp khoảng 39 lần so với bitcoin nằm trong các coin nhỏ nhất.
- **F7** (major, segment 20): “Các khối chậm” does not say what is slow. The question compares how often new Bitcoin blocks are produced, not how slowly an individual block is processed.  
  Proposed fix: <a href="/questions/slow-blocks-fees/">Phí Bitcoin có tăng khi các khối mới được tạo ra thưa hơn không?</a>
- **F8** (major, segment 24): “Lợi dụng việc điều chỉnh độ khó” can mean benefiting from a reset without influencing it. “Game the difficulty adjustment” asks whether miners manipulate the adjustment to their advantage.  
  Proposed fix: <a href="/questions/miners-difficulty-clock/">Các thợ đào Bitcoin có thao túng việc điều chỉnh độ khó để có lợi cho mình không?</a>
- **F9** (major, segment 28): “Sáu xác nhận” leaves the reader of the standalone question to guess who confirms what. It refers to the block containing the transaction and five subsequent blocks.  
  Proposed fix: <a href="/questions/six-confirmations/">Người dùng Bitcoin có chờ đủ sáu xác nhận, tức là chờ giao dịch được ghi vào một khối rồi có thêm năm khối nối tiếp, không?</a>
- **F10** (critical, segment 29): “Không cho thấy” says only that the record does not show anyone waiting; “cannot show” states a limit of the record. “Sau khi nhận” also implies a recipient, and “ngay trước hoặc ngay sau đó” can point back to receipt rather than to the one-hour mark.  
  Proposed fix: Chuỗi khối không thể cho biết có ai đã chờ hay không. Từ năm 2015 đến 2018, số coin được chi tiêu vào khoảng một giờ (sáu đến bảy khối) sau khi xuất hiện trên chuỗi khối cao hơn số coin được chi tiêu ngay trước hoặc ngay sau mốc một giờ đó. Về sau, phần lớn chênh lệch này đã biến mất. Phép đếm này tính coin, không tính người.
- **F11** (major, segment 32): “Các khoản Bitcoin … được đặt theo đô la” can sound like bitcoin orders placed in dollars. The question asks whether amounts in bitcoin appear to have been set in dollar terms.  
  Proposed fix: <a href="/questions/amounts-round-currency/">Các số tiền bằng bitcoin có vẻ được ấn định theo đô la không?</a>
- **F12** (critical, segment 33): “Mức các khoản lân cận cho thấy” obscures that 2.7 is an excess over an expected count based on amounts close in value. “Ít hơn nhiều” can then be read as a smaller raw count for the other currencies rather than a smaller excess over their respective expected counts.  
  Proposed fix: Từ năm 2020 đến tháng 11 năm 2026, trong số các khoản dưới 10.000 đô la Mỹ, cứ 100 khoản thì số khoản có giá trị tròn theo đô la Mỹ cao hơn khoảng 2,7 khoản so với mức dự kiến dựa trên tần suất của các khoản có giá trị gần các mốc tròn đó. Mức chênh lệch này nhỏ hơn nhiều khi tính theo euro, yên, bảng Anh hoặc nhân dân tệ. Đây không phải là bảng xếp hạng mức độ sử dụng các đồng tiền.
- **F13** (major, segment 36): “Dùng multisig” leaves the standalone question dependent on an unexplained English technical term. The comparison is about how often coins are locked to more than one key.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">Với các coin chứa nhiều bitcoin hơn, cách khóa bằng nhiều khóa cùng lúc (multisig) có phổ biến hơn không?</a>
- **F14** (critical, segment 37): “Thường xuyên hơn bốn lần” can be read as an exact fourfold comparison or as more than four occurrences. The English says the rate for mid-sized coins was greater than four times the rate for tiny coins.  
  Proposed fix: Từ năm 2017 đến 2025, tỷ lệ coin được khóa bằng nhiều khóa cùng lúc ở nhóm coin cỡ vừa cao gấp hơn bốn lần tỷ lệ tương ứng ở nhóm coin rất nhỏ.
- **F15** (major, segment 40): “Các coin bitcoin nhỏ nhất đóng góp” makes the coins sound like contributors that paid the fees. The study assigns a share of fees to those coins; it does not identify who paid.  
  Proposed fix: <a href="/questions/small-coins-fees/">Bao nhiêu trong tổng phí của Bitcoin được gán cho các coin bitcoin nhỏ nhất?</a>
- **F16** (critical, segment 41): “Các coin dưới 0,01 bitcoin” does not clearly mark the cutoff as an amount in each coin, and “chỉ” adds emphasis not present in “held under”.  
  Proposed fix: Năm 2025, khoảng 57% phí của Bitcoin được gán cho các coin chứa dưới 0,01 bitcoin mỗi coin, dù nhóm này chiếm chưa đến nửa phần trăm tổng lượng bitcoin trong năm đó. Kết quả này cho biết phí được gán cho nhóm coin nào, chứ không cho biết ai đã trả phí.
- **F17** (major, segment 47): “Một ví Bitcoin cũ di chuyển” can mean that the wallet itself is moved or migrated. The question is about bitcoin moving out of an old wallet.  
  Proposed fix: <span>Khi bitcoin được chuyển đi từ một ví Bitcoin cũ, điều đó có nghĩa là ai đó đang bán bitcoin không?</span><span class="qst qst-in-progress">Đang thử nghiệm</span>
- **F18** (major, segment 48): “Sau lần halving” gives a reader unfamiliar with Bitcoin no way to tell what is halved. This question needs to make sense on its own.  
  Proposed fix: <span>Phí có thể trang trải chi phí bảo vệ mạng Bitcoin sau đợt giảm một nửa lượng bitcoin mới được thưởng cho mỗi khối không?</span><span class="qst qst-planned">Đã lên kế hoạch</span>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation obscures what the study counted in segment 37 and what the proposed Bitcoin upgrade would change in segments 44 and 45.

- **F19** (major, segment 37): “khóa nêu tên nhiều khóa” uses the same word for the spending condition and the cryptographic keys it lists, obscuring what was counted.  
  Proposed fix: Từ năm 2017 đến 2025, tỷ lệ coin cỡ vừa có điều kiện khóa ghi rõ nhiều khóa mật mã cao gấp hơn bốn lần tỷ lệ tương ứng ở các coin rất nhỏ.
- **F20** (major, segment 44): “Nâng cấp lượng tử” can sound like an upgrade that uses quantum technology, and “coin Bitcoin nhỏ quá đắt” can sound like a claim about the price of the coins rather than the fees to spend them.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">Nếu Bitcoin được nâng cấp để ứng phó với rủi ro từ máy tính lượng tử, liệu phí có quá cao để chi tiêu các coin bitcoin nhỏ không?</a>
- **F21** (major, segment 45): “Các chữ ký lớn hơn đang được soạn thảo” sounds as though individual signatures are being drafted. The English refers to proposed signature designs that take up more space.  
  Proposed fix: Các phương án chữ ký có kích thước lớn hơn đang được xây dựng.
- **F22** (major, segment 45): “mức giá phí cố định” can be read as a flat fee per transaction. The model keeps the price per unit of space fixed, so signature size still affects the fee.  
  Proposed fix: Trong mô hình giữ cố định mức phí trên mỗi đơn vị dung lượng giao dịch, nếu dùng loại chữ ký chiếm ít dung lượng nhất thì phí chi tiêu gần một nửa số coin của Bitcoin (tất cả đều rất nhỏ) sẽ cao hơn lượng bitcoin có trong từng coin đó.
