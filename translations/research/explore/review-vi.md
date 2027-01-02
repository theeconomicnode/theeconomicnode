# Translation review: /vi/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1f181617f9159f0c8900c49ae01bb9c750c4978eca993495b1a268d13c683e6e`; 16013 tokens in, 8919 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to distinguish fee rates from fees, preserve the hypothetical status of the signature costs, and clarify what several comparisons measure.

## Findings

- **F1** (major, segment 11): “blockchain” leaves the term unexplained at its first occurrence in the supplied text and omits the glossary wording.  
  Proposed fix: Replace “những gì blockchain cho thấy” with “những gì chuỗi khối (blockchain) cho thấy”.
- **F2** (major, segment 24): In “Các mối liên kết được nghiên cứu giải thích”, “được nghiên cứu” can be read as “are studied”, obscuring the distinction between links the studies explain and questions they have not tested.  
  Proposed fix: Những mối liên kết mà các nghiên cứu giải thích
- **F3** (major, segment 34): “blockchain” leaves unexplained English jargon in the topic label instead of using the Vietnamese glossary term.  
  Proposed fix: Hiểu những gì chuỗi khối (blockchain) cho thấy
- **F4** (major, segment 35): “Đơn vị tính toán” means a unit used for calculation, not the monetary unit in which prices and values are expressed.  
  Proposed fix: Đơn vị đo lường giá trị
- **F5** (major, segment 37): “Ở một cỡ bước” and “ở một bước mịn hơn” do not tell a general reader that the comparison changes when the round-amount marks are closer together.  
  Proposed fix: Năm 2025, khi dùng một khoảng cách nhất định giữa các mốc tròn, số tiền tròn theo đô la phổ biến hơn số tiền tròn theo bitcoin; khi dùng các mốc tròn sát nhau hơn, số tiền tròn theo đô la lại ít phổ biến hơn.
- **F6** (major, segment 39): “Được chi tiêu” has no gloss at its first occurrence in the supplied text, so readers can take the question to be about payments rather than recorded movements of bitcoin.  
  Proposed fix: Bitcoin có được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) nhiều hơn hay ít hơn trước đây?
- **F7** (major, segment 40): “Các coin chứa ít bitcoin” introduces “coin” without saying that each coin is a separate piece of bitcoin, not a whole bitcoin or a separate currency.  
  Proposed fix: Replace “các coin chứa ít bitcoin” with “các coin (mỗi coin là một phần bitcoin riêng biệt) chứa ít bitcoin”.
- **F8** (critical, segment 40): “Tỷ lệ chi tiêu tính trên lượng bitcoin đã có sẵn” explicitly makes the comparison a rate. The English says that less of the existing bitcoin was spent without explicitly choosing between an amount and a share.  
  Proposed fix: Replace “trong khi tỷ lệ chi tiêu tính trên lượng bitcoin đã có sẵn lại thấp hơn” with “trong khi phần được chi tiêu trong số bitcoin đã có từ trước lại ít hơn”.
- **F9** (major, segment 55): “Khóa yêu cầu nhiều khóa hơn” uses the same word for the lock and its keys and changes “with more keys” into a claim about how many keys the lock requires.  
  Proposed fix: Cơ chế khóa của các coin chứa nhiều bitcoin hơn có gắn với nhiều chìa khóa hơn không?
- **F10** (major, segment 57): “Gánh tỷ trọng phí lớn quá mức” suggests that the fees exceed an acceptable level. The English asks whether the fee share was disproportionate.  
  Proposed fix: Tỷ trọng phí được phân bổ cho các phần bitcoin nhỏ có lớn bất tương xứng với tỷ trọng bitcoin nằm trong các phần đó không?
- **F11** (major, segment 59): “Có tốn hơn số tiền mà các coin siêu nhỏ chứa không?” does not clearly frame the comparison as conditional on using the new signatures, and “số tiền” leaves the comparison unit unclear.  
  Proposed fix: Nếu dùng chữ ký Bitcoin mới, liệu phí để chi tiêu một coin rất nhỏ có vượt lượng bitcoin chứa trong coin đó không?
- **F12** (critical, segment 65): “Áp dụng cho toàn bộ giao dịch” can mean that the bands cover all transactions. “For whole transactions” specifies the unit being classified: each transaction as a whole.  
  Proposed fix: Nghiên cứu về phí dùng cùng các khoảng giá trị theo đô la để phân nhóm theo tổng giá trị của từng giao dịch.
- **F13** (critical, segment 66): “Mức phí thấp hơn” refers to lower fees rather than lower fee rates. The question compares fees per unit of block space, not total fees.  
  Proposed fix: Các coin nhỏ nhất có di chuyển thường xuyên hơn trong những giai đoạn mà mức phí trên mỗi đơn vị không gian khối thấp hơn không?
- **F14** (critical, segment 67): “Mức phí thấp nhất” identifies the two-week periods by the lowest fees rather than by the lowest fee rates.  
  Proposed fix: Sau khi tính đến độ tuổi của các đầu ra, các đầu ra dưới 0,01 BTC có được chi tiêu thường xuyên hơn trong những chu kỳ hai tuần có mức phí trên mỗi đơn vị không gian khối thấp nhất không?
- **F15** (critical, segment 69): “Khoảng một giờ, tức sáu khối” presents six blocks as equivalent to an hour, even though the question tests the two timings separately. “Các lần chi tiêu tăng thêm” and “một đỉnh nhô lên” also obscure that the bump is an excess over the expected number of spends.  
  Proposed fix: Trên mạng Bitcoin, trước đây số lần coin được chi tiêu cao hơn dự kiến vào khoảng một giờ, hay sáu khối, sau khi coin được chuyển đến. Khi phải mất hơn một giờ mới có sáu khối, số lần chi tiêu có còn cao hơn dự kiến không? Nếu có, phần vượt mức đó xuất hiện ở mốc sáu khối, ở mốc một giờ, hay không ở mốc nào trong hai mốc đó?
- **F16** (major, segment 70): “Số tiền đô la tròn” can sound like an amount denominated in dollars, while “số tiền lẻ” can mean an amount with fractional units. The comparison is between round and non-round dollar values at the time the bitcoin coins were created.  
  Proposed fix: Các coin có giá trị quy ra đô la là số tròn lúc được tạo ra có được chi tiêu sớm hơn các coin có giá trị quy ra đô la không tròn lúc được tạo ra không?
- **F17** (critical, segment 72): “Chữ ký mới nhẹ nhất sẽ khiến” reads as a future consequence rather than the result of a stated hypothetical choice. “Tốn chi phí để chi tiêu nhiều hơn” also blurs whether it is the fee or the amount spent that exceeds the bitcoin in the coin.  
  Proposed fix: Nếu dùng loại chữ ký mới chiếm ít chỗ nhất trong một mô hình với một đơn giá phí cố định, thì phí để chi tiêu gần một nửa số coin của Bitcoin sẽ cao hơn lượng bitcoin chứa trong từng coin đó; tất cả các coin này đều rất nhỏ.
- **F18** (critical, segment 73): “Với chữ ký mới … sẽ cao hơn” makes the cost comparison sound like a future outcome. The group is defined by what the cost would be if the new signatures were used.  
  Proposed fix: Những coin mà nếu dùng chữ ký mới thì chi phí đưa vào giao dịch sẽ vượt lượng bitcoin chứa trong chúng có nằm trong nhóm coin nhỏ được chi tiêu thường xuyên hơn so với các coin cùng độ tuổi trước đây không?
- **F19** (major, segment 75): “Rơi vào các mốc đô la tròn nhiều hơn so với các số tiền ngay bên cạnh” leaves the two sides of the comparison unclear. The study compares how often amounts landed on round figures with how often they landed on neighboring figures.  
  Proposed fix: Nghiên cứu kia cho thấy các số tiền riêng lẻ dưới 10.000 đô la xuất hiện ở các mốc tròn tính theo đô la thường xuyên hơn ở các giá trị sát những mốc đó.
- **F20** (critical, segment 77): “Áp dụng cho toàn bộ giao dịch” can be read as applying the classes to all transactions. The English specifies that each transaction is classified by its total value.  
  Proposed fix: Dùng cùng các nhóm giá trị theo đô la như nghiên cứu về các số tiền tròn, tính theo giá đóng cửa hằng ngày. Ở đây, các nhóm đó được áp dụng theo tổng giá trị của từng giao dịch để đo xem phí chiếm bao nhiêu phần giá trị của giao dịch đó.
- **F21** (critical, segment 78): “Số liệu thống kê mức phí theo từng khối” describes per-block statistics on fee amounts, not per-block statistics on fee rates.  
  Proposed fix: Biểu đồ minh họa bối cảnh của mức phí sàn năm 2026 dùng cùng số liệu thống kê theo từng khối về mức phí trên mỗi đơn vị không gian khối mà nghiên cứu về nguồn cung khối và phí sử dụng.
- **F22** (major, segment 80): “Có thấp hơn một năm sau so với vào thời điểm đó không?” puts “một năm sau” after the comparative, making it hard to tell which time is being compared with which. The activity is measured one year later and compared with activity when blocks were slow and fees were higher.  
  Proposed fix: Một năm sau thời điểm các khối đến chậm và phí cao hơn, mức hoạt động trên chuỗi với các khoản có giá trị nhỏ tính theo đô la có thấp hơn so với thời điểm đó không?

## Could not verify

- The rendered page was not supplied, so first-use glosses were checked in the supplied segment order only.
