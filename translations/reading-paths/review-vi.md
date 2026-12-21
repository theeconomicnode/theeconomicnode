# Translation review: /vi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c1d768014589bba00a50fd8f2af0b728c8e24e9e7329e09d283372f423889f10`; 16560 tokens in, 7243 out; about $0.05.

## Verdict

Only after the fixes below. The translation blurs the distinction between individual bitcoin coins and bitcoin as a whole, leaves the technical sense of spending unexplained, and changes the scope or framing of several questions and limitations.

## Findings

- **F1** (critical, segment 2): “Chúng tôi phát hiện gì và không thể cho thấy gì” drops “our studies” and makes the limitation about what the authors can show rather than what the studies can show. In this standalone description, “chi tiêu” also reads as making purchases rather than moving bitcoin.  
  Proposed fix: Bạn mới ghé trang? Hãy bắt đầu bằng một câu hỏi đơn giản về tiền, chẳng hạn bitcoin được chi tiêu (tức là được chuyển đi, không nhất thiết để thanh toán) hay được để dành, rồi xem các nghiên cứu của chúng tôi đã phát hiện được gì và không thể cho thấy điều gì.
- **F2** (major, segment 7): “Người dùng quy mô nhỏ” sounds like small-scale businesses or operators. The English asks about small users without specifying an organizational scale.  
  Proposed fix: <a href="#fees">Phí có công bằng với người dùng nhỏ lẻ không?</a>
- **F3** (major, segment 8): At the first visible use, “chi tiêu” has no gloss and can mean paying for something. “Cất giữ” suggests storage or custody rather than putting bitcoin aside as savings.  
  Proposed fix: <a href="#spent">Bitcoin được chi tiêu hay được để dành?</a> (Ở đây, “chi tiêu” nghĩa là chuyển bitcoin đi, không nhất thiết để thanh toán.)
- **F4** (major, segment 10): “Số tiền bitcoin” can imply amounts already denominated in bitcoin, which is precisely what the question leaves open.  
  Proposed fix: <a href="#dollars">Các số tiền ghi trên mạng Bitcoin được ấn định theo đồng tiền nào?</a>
- **F5** (major, segment 14): “Dùng nó” introduces an object pronoun with no antecedent in the tooltip. The “it” in “What does it cost” is not an object pronoun referring to Bitcoin.  
  Proposed fix: Dùng Bitcoin tốn bao nhiêu và ai trả?
- **F6** (major, segment 18): “Được cất giữ” frames the question as one of storage or custody, not whether bitcoin was put aside as savings.  
  Proposed fix: Bitcoin được chi tiêu hay được để dành?
- **F7** (major, segment 19): “Các khoản bitcoin được ghi nhận riêng trên mạng” substitutes recorded amounts for the individual coins whose movements and sizes are observed. This is the first use of “coin” and needs both the glossary term and its gloss.  
  Proposed fix: Bitcoin chủ yếu là phương tiện thanh toán hay là phương tiện lưu giữ giá trị? Chúng tôi không quan sát được con người mà chỉ quan sát được các coin, tức từng phần bitcoin riêng biệt: chúng được chuyển đi thường xuyên đến đâu và mỗi coin chứa bao nhiêu bitcoin. Điều đó cho manh mối, chứ không phải câu trả lời đầy đủ.
- **F8** (major, segment 24): In the standalone title, “các coin lớn” can mean major cryptocurrencies, and “di chuyển nhanh hơn” can suggest faster transfers. The comparison is about how quickly pieces containing more bitcoin circulate.  
  Proposed fix: [Trên mạng Bitcoin, các coin chứa nhiều bitcoin luân chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp]
- **F9** (major, segment 27): “Các đồng coin” can denote different cryptocurrencies. The limitation distinguishes individual pieces of bitcoin from people, not currencies from people.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Nghiên cứu nói về các coin, không phải con người, và việc coin di chuyển bao gồm cả việc chuyển giữa các ví của cùng một chủ sở hữu.
- **F10** (critical, segment 28): “Toàn bộ lượng coin” can refer to the total number of coins rather than bitcoin as a whole. “Các coin nhỏ” can also mean minor cryptocurrencies when the title is read on its own.  
  Proposed fix: [Bitcoin: các coin chứa ít bitcoin luân chuyển thường xuyên hơn, còn bitcoin nói chung luân chuyển ít hơn]
- **F11** (major, segment 30): “Các đồng coin … đã già đi” makes the question sound like whether the same coins aged over time. The question concerns whether the coins being observed were simply older.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu xem xét tần suất chi tiêu của lượng bitcoin hiện có nói chung và đặt câu hỏi liệu các coin đơn giản là có tuổi cao hơn hay không.
- **F12** (critical, segment 31): “Các đồng coin được tạo ra” can be read as newly launched cryptocurrencies. The exclusion applies to individual pieces of bitcoin created during each three-month period.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Nghiên cứu của chúng tôi chỉ theo dõi các coin đã tồn tại vào đầu mỗi giai đoạn ba tháng và không tính các coin được tạo ra trong giai đoạn đó.
- **F13** (major, segment 32): “Số tiền bitcoin” can imply that the amounts are already denominated in bitcoin, prejudging the question.  
  Proposed fix: Các số tiền ghi trên mạng Bitcoin được ấn định theo đồng tiền nào?
- **F14** (major, segment 36): “Được cất giữ” in the cross-reference suggests custody rather than saving. The link text must also match the corrected section heading.  
  Proposed fix: Phát hiện và các hạn chế của nghiên cứu được tóm tắt tại <a href="#spent">Bitcoin được chi tiêu hay được để dành?</a>.
- **F15** (critical, segment 40): “Họ nhẩm tính bằng đồng tiền nào” narrows the limitation to mental arithmetic. The study cannot show which currency the sender thinks in, whether or not the sender does any arithmetic.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Số tiền tròn theo đô la là manh mối về đơn vị tiền tệ dùng để ấn định số tiền, chứ không phải bằng chứng. Những số tiền tròn này không cho thấy người gửi sống ở đâu, họ hình dung giá trị theo đồng tiền nào, hay người hay phần mềm đã chọn đô la.
- **F16** (major, segment 41): “Dùng nó” leaves the heading dependent on an antecedent that is not in the question.  
  Proposed fix: Dùng Bitcoin tốn bao nhiêu và ai trả?
- **F17** (major, segment 42): “Người dùng quy mô nhỏ” suggests small-scale businesses or operators rather than small users generally, and differs from “người dùng nhỏ lẻ” in the explanation below.  
  Proposed fix: Phí có công bằng với người dùng nhỏ lẻ không?
- **F18** (critical, segment 48): “Toàn bộ lượng coin” can be read as a count of coins rather than bitcoin as a whole, and “các coin nhỏ” can mean minor cryptocurrencies in the standalone title.  
  Proposed fix: [Bitcoin: các coin chứa ít bitcoin luân chuyển thường xuyên hơn, còn bitcoin nói chung luân chuyển ít hơn]
- **F19** (major, segment 49): “Các khoản chứa ít bitcoin” replaces individual coins with amounts. “Mỗi lần chi tiêu trả một khoản phí” can then read as a claim about purchases rather than coin movements.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu cho thấy các coin chứa ít bitcoin được chi tiêu thường xuyên đến đâu. Mỗi lần chi tiêu coin đều phát sinh phí, nhưng nghiên cứu này không đo phí.
- **F20** (major, segment 50): “Được cất giữ” in the cross-reference suggests custody rather than saving. The link text must also match the corrected section heading.  
  Proposed fix: Phát hiện và các hạn chế của nghiên cứu được tóm tắt tại <a href="#spent">Bitcoin được chi tiêu hay được để dành?</a>.
- **F21** (major, segment 60): “Người dùng quy mô nhỏ” suggests businesses or operators. The cross-reference should use the same wording as the corrected section heading.  
  Proposed fix: Phát hiện và các hạn chế của nghiên cứu được tóm tắt tại <a href="#fees">Phí có công bằng với người dùng nhỏ lẻ không?</a>.
- **F22** (major, segment 67): “Nghiên cứu mới gửi qua email” can mean studies that were just sent by email. The translation also drops “or,” which presents email and the other channels as alternatives.  
  Proposed fix: Hiểu về tiền qua Bitcoin, từng phát hiện một. Nhận các nghiên cứu mới qua email hoặc theo dõi qua <a href="/feed.xml">RSS</a> và <a href="/subscribe/">các kênh khác của chúng tôi</a>.

## Could not verify

- The Vietnamese titles on the linked study pages were not supplied, so I could not check whether the bracketed translations match the titles used on those pages.
