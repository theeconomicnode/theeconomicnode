# Translation review: /vi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6b9f94f35d68c6c33c46922589d24f4103fea860f4d77a20d02addc2e13f70ed`; 9307 tokens in, 7052 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish fee rates from total fees, preserve the aggregate comparison for bitcoin spending, and state the limits of the studies without implying that they are merely gaps yet to be filled.

## Findings

- **F1** (critical, segment 2): “Các nghiên cứu liên quan, kết quả của chúng và điều chúng chưa cho thấy” drops “our” and does not say that the findings and limits are given for each study. “Chưa cho thấy” also means “has not shown yet,” not “does not show.”  
  Proposed fix: Mỗi lộ trình là một danh sách ngắn các nghiên cứu của chúng tôi có liên quan đến câu hỏi đó, nêu kết quả của từng nghiên cứu và những gì nghiên cứu đó không cho thấy.
- **F2** (major, segment 10): “Người dùng nhỏ” does not clearly convey users operating on a small scale. The English does not specify how that scale is measured.  
  Proposed fix: <a href="#fees">Phí có công bằng với người dùng quy mô nhỏ không?</a>
- **F3** (critical, segment 16): “Chúng ta không thấy con người” says people are not seen, but does not preserve the explicit limit in “we can’t see people.”  
  Proposed fix: Chúng ta chỉ quan sát được các đồng coin, chứ không thể quan sát được con người.
- **F4** (critical, segment 17): “Toàn bộ bitcoin di chuyển ít hơn” can be read as a claim about the entire stock moving less, rather than about movement measured in aggregate.  
  Proposed fix: <a class="pt" href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less</a> [Các đồng bitcoin nhỏ di chuyển nhiều hơn; xét chung, bitcoin di chuyển ít hơn]
- **F5** (critical, segment 18): “Toàn bộ bitcoin” replaces the aggregate comparison with a reference to the entire stock. “Phần nào” leaves unclear that the unresolved question is how much of the decrease older coins alone account for.  
  Proposed fix: Các đồng bitcoin nhỏ được chi tiêu thường xuyên hơn so với các đồng coin có cùng tuổi đời trước đây. Xét chung, bitcoin được chi tiêu ít hơn, và vẫn chưa rõ bao nhiêu trong mức giảm đó chỉ là do các đồng coin có tuổi đời cao hơn.
- **F6** (critical, segment 20): “Điều nghiên cứu chưa cho thấy” implies “not yet,” but the exclusion of coins created during each period is a limit of the study design.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b>
- **F7** (critical, segment 24): “Điều nghiên cứu chưa cho thấy” presents the distinction between tracking coins and observing people as something the study has not shown yet, rather than a limit of what it shows.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b>
- **F8** (major, segment 26): “Các khoản nhỏ” and “các khoản tròn” can refer to payments or entries rather than the recorded amounts being classified. “Các đơn vị tròn chính” also obscures that these units are the basis for deciding whether an amount is round in bitcoin.  
  Proposed fix: Trong các số tiền nhỏ được ghi trên mạng Bitcoin, tỷ lệ số tiền tròn theo đô la hiện cao hơn tỷ lệ số tiền tròn theo các đơn vị chính dùng để xét độ tròn theo bitcoin, chủ yếu vì số tiền tròn theo bitcoin đã trở nên hiếm hơn nhiều.
- **F9** (critical, segment 28): “Điều nghiên cứu chưa cho thấy” suggests the pricing inference is merely pending, whereas the English says the results do not show it.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b>
- **F10** (major, segment 32): “Các khoản nhỏ” and “các khoản tròn” can refer to payments or entries rather than the recorded amounts being classified. “Các đơn vị tròn chính” also obscures that these units are the basis for deciding whether an amount is round in bitcoin.  
  Proposed fix: Trong các số tiền nhỏ được ghi trên mạng Bitcoin, tỷ lệ số tiền tròn theo đô la hiện cao hơn tỷ lệ số tiền tròn theo các đơn vị chính dùng để xét độ tròn theo bitcoin, chủ yếu vì số tiền tròn theo bitcoin đã trở nên hiếm hơn nhiều.
- **F11** (critical, segment 34): “Điều nghiên cứu chưa cho thấy” suggests the pricing inference is merely pending, whereas the English says the results do not show it.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b>
- **F12** (major, segment 36): “Người dùng nhỏ” does not clearly convey users operating on a small scale. The English does not specify how that scale is measured.  
  Proposed fix: Phí có công bằng với người dùng quy mô nhỏ không?
- **F13** (major, segment 37): “Người gửi nhỏ tốn kém hơn mức đáng ra phải có” obscures both who pays and what is being compared: whether smaller-scale senders pay more than is warranted.  
  Proposed fix: Mức giá đó có khiến những người gửi quy mô nhỏ phải trả nhiều hơn mức hợp lý không?
- **F14** (critical, segment 39): “Mức phí điển hình cao hơn khoảng 36%” can assign the percentage to the total fee rather than the fee rate. “Các giao dịch rẻ nhất thay đổi nhiều nhất” does not say that the largest fee-rate increase was for the cheapest transactions.  
  Proposed fix: Từ năm 2016 đến 2024, khi các khối xuất hiện chậm hơn 10%, đơn giá phí điển hình cao hơn khoảng 36%; đơn giá này tăng nhiều nhất ở nhóm giao dịch rẻ nhất.
- **F15** (critical, segment 40): “Mức phí” does not distinguish fee rates from total fees, and “rõ nhất” says the rise was clearest rather than largest for the cheapest transactions.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu cho thấy đơn giá phí tăng khi các khối xuất hiện chậm hơn thường lệ, và tăng nhiều nhất ở nhóm giao dịch rẻ nhất.
- **F16** (critical, segment 41): “Chưa cho thấy” makes the limit sound temporary, and “không thể chứng minh” substitutes inability to prove for inability to show. “Giữ lại không gian khối” can also read as reserving space rather than deliberately leaving capacity unused.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Nghiên cứu không thể cho thấy rằng các pool đào không bao giờ cố ý để trống một phần chỗ trong khối. Nếu chỉ một pool đào làm vậy, việc đó không nhất thiết thể hiện trong các số liệu tổng hợp này.
- **F17** (critical, segment 42): “Toàn bộ bitcoin di chuyển ít hơn” can be read as a claim about the entire stock moving less, rather than about movement measured in aggregate.  
  Proposed fix: <a class="pt" href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins move more; bitcoin overall moves less</a> [Các đồng bitcoin nhỏ di chuyển nhiều hơn; xét chung, bitcoin di chuyển ít hơn]
- **F18** (critical, segment 43): “Toàn bộ bitcoin” replaces the aggregate comparison with a reference to the entire stock. “Phần nào” leaves unclear that the unresolved question is how much of the decrease older coins alone account for.  
  Proposed fix: Các đồng bitcoin nhỏ được chi tiêu thường xuyên hơn so với các đồng coin có cùng tuổi đời trước đây. Xét chung, bitcoin được chi tiêu ít hơn, và vẫn chưa rõ bao nhiêu trong mức giảm đó chỉ là do các đồng coin có tuổi đời cao hơn.
- **F19** (critical, segment 45): “Điều nghiên cứu chưa cho thấy” implies “not yet,” but the exclusion of coins created during each period is a limit of the study design.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b>
- **F20** (major, segment 46): “Hiểu blockchain cho thấy điều gì” can be parsed as asking what understanding the blockchain shows, rather than inviting readers to understand what the blockchain shows. It also omits the Vietnamese glossary term.  
  Proposed fix: Tìm hiểu những gì chuỗi khối (blockchain) cho thấy
- **F21** (major, segment 49): “Họ hành động theo đó” can refer to miners acting in accordance with the reset. “Act on it” refers to taking advantage of the opportunity created by the reset.  
  Proposed fix: <a class="pt" href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s mining reset tempts miners. No sign they act on it</a> [Việc đặt lại độ khó khai thác Bitcoin tạo cơ hội hấp dẫn cho thợ đào. Không có dấu hiệu họ tận dụng cơ hội đó]
- **F22** (major, segment 50): “Các khối không chậm đi” leaves unclear what slowed, and “thời gian được ghi lại” can refer to elapsed durations. The findings concern the pace at which blocks appeared and shifts in the recorded times.  
  Proposed fix: Xét trên 235 giai đoạn hai tuần kể từ năm 2009, chúng tôi không thấy dấu hiệu thợ đào đã cùng làm điều đó: nhịp xuất hiện của các khối không chậm đi đáng kể trước các đợt đặt lại, và các thời điểm được ghi lại hầu như không bị chỉnh lệch.
- **F23** (major, segment 51): “Lách đợt đặt lại” suggests bypassing or avoiding the reset, rather than manipulating it.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu kiểm tra xem các thợ đào có phối hợp để thao túng cơ chế đặt lại độ khó hai tuần một lần hay không.
- **F24** (critical, segment 52): “Điều nghiên cứu chưa cho thấy” presents what the test cannot rule out as something merely not shown yet.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b>
- **F25** (critical, segment 54): “Mức phí điển hình cao hơn khoảng 36%” can assign the percentage to the total fee rather than the fee rate. “Các giao dịch rẻ nhất thay đổi nhiều nhất” does not say that the largest fee-rate increase was for the cheapest transactions.  
  Proposed fix: Từ năm 2016 đến 2024, khi các khối xuất hiện chậm hơn 10%, đơn giá phí điển hình cao hơn khoảng 36%; đơn giá này tăng nhiều nhất ở nhóm giao dịch rẻ nhất.
- **F26** (critical, segment 56): “Chưa cho thấy” makes the limit sound temporary, and “không thể chứng minh” substitutes inability to prove for inability to show. “Giữ lại không gian khối” can also read as reserving space rather than deliberately leaving capacity unused.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Nghiên cứu không thể cho thấy rằng các pool đào không bao giờ cố ý để trống một phần chỗ trong khối. Nếu chỉ một pool đào làm vậy, việc đó không nhất thiết thể hiện trong các số liệu tổng hợp này.
- **F27** (major, segment 59): “Gượng ép một nghiên cứu cho vừa” does not make clear that the authors avoid making a study answer a question it does not address.  
  Proposed fix: Khi một câu hỏi cần thêm bằng chứng, chúng tôi nói rõ điều đó thay vì cố dùng một nghiên cứu để trả lời câu hỏi mà nghiên cứu đó không giải đáp được.

## Could not verify

- The supplied segments do not define what makes a user or sender “small” (segments 10, 36, and 37). The fixes leave that criterion unspecified.
