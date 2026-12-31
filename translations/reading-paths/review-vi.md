# Translation review: /vi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0635a8e09fd603431809a2c314cb422509b1344c687355025c1583f4ef3b272c`; 16938 tokens in, 7041 out; about $0.10.

## Verdict

Only after the fixes below. The Vietnamese description weakens a limitation, a study summary loses an equality comparison, and two translated study titles omit details that remain visible only in English. Several other passages need clarification to preserve what the studies measured or could not rule out.

## Findings

- **F1** (critical, segment 2): “Không cho thấy gì” says what the studies do not show, rather than what they cannot show. The description also drops “plain” from “a plain question,” and “Mới đến?” reads like a question about physical arrival.  
  Proposed fix: Bạn mới ghé trang này? Hãy bắt đầu bằng một câu hỏi đơn giản về tiền, chẳng hạn bitcoin được chi tiêu (tức là được chuyển đi, không nhất thiết để trả cho ai) hay được để dành, rồi xem các nghiên cứu của chúng tôi đã phát hiện được gì và không thể cho thấy điều gì.
- **F2** (major, segment 10): “Các số tiền ghi trên mạng Bitcoin” adds a restriction to amounts recorded on the network and does not explicitly identify the amounts as amounts of bitcoin. The question is about the currency used as the basis for setting those amounts, not about how the network records them.  
  Proposed fix: <a href="#dollars">Đồng tiền nào được dùng làm chuẩn để ấn định các số tiền bằng bitcoin?</a>
- **F3** (critical, segment 21): “Cũng thường” says that both patterns were common but drops the finding that they were equally frequent. “Số đô la tròn” can also mean round figures such as 50 dollars, whereas “whole-dollar amounts” means any integer number of dollars.  
  Proposed fix: Năm 2025, các coin nhỏ (trị giá dưới 100 đô la) thường có giá trị bằng một số nguyên đô la; tần suất có giá trị tròn khi tính bằng bitcoin cũng cao ngang vậy.
- **F4** (critical, segment 24): The bracketed Vietnamese title omits the 2014–25 period and uses “Coin lớn” without identifying bitcoin. “Được chi tiêu nhiều hơn” can also be read as a greater amount spent rather than a higher frequency, which segment 25 identifies as the finding.  
  Proposed fix: Replace the bracketed text with: [Trong giai đoạn 2014–25, các coin bitcoin lớn được chi tiêu thường xuyên hơn các coin nhỏ, nhưng chênh lệch gần đây đã thu hẹp]
- **F5** (major, segment 29): “Nguyên nhân chưa ngã ngũ” sounds as though a dispute over the cause has yet to be resolved. The English says the reason remains undetermined; the glossary wording is “chưa xác định.”  
  Proposed fix: Replace “nguyên nhân chưa ngã ngũ” with “nguyên nhân vẫn chưa xác định được”.
- **F6** (major, segment 30): In “mức độ thường xuyên bitcoin hiện có được chi tiêu nói chung,” “có được chi tiêu” can be read as whether bitcoin can be spent, and “nói chung” does not clearly indicate that the frequency is calculated across existing bitcoin as a whole.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu xem xét tần suất chi tiêu tính chung cho lượng bitcoin đã có và đặt câu hỏi liệu có phải đơn giản là các coin đã có tuổi cao hơn hay không.
- **F7** (major, segment 32): As in segment 10, “các số tiền ghi trên mạng Bitcoin” adds a recording condition and obscures that the question concerns the currency used to set amounts of bitcoin. The heading should match the navigation link.  
  Proposed fix: Đồng tiền nào được dùng làm chuẩn để ấn định các số tiền bằng bitcoin?
- **F8** (critical, segment 37): The bracketed Vietnamese title drops the example “like $50.” The example remains in the English link text but is missing from the translation that explains what a round dollar figure means.  
  Proposed fix: Replace the bracketed text with: [Khi quy đổi sang đô la, các số tiền bằng bitcoin có khớp với những mức tròn như 50 đô la không?]
- **F9** (major, segment 38): “Rơi vào mốc đô la tròn nhiều hơn so với các số tiền lân cận” does not clearly compare how often the two groups of amounts occur. It can be read as comparing the sizes of the amounts instead.  
  Proposed fix: Từ năm 2020, trong số các số tiền bằng bitcoin trị giá dưới 10.000 đô la, những số tiền có giá trị đúng bằng một mốc đô la tròn xuất hiện thường xuyên hơn những số tiền có giá trị gần mốc đó; các mốc tròn tính theo euro, yên, bảng Anh và nhân dân tệ ít gặp hơn nhiều.
- **F10** (major, segment 45): “Các khối chậm hơn” can refer to individual blocks being slow to process. The finding concerns blocks arriving less frequently, as the next segment makes clear.  
  Proposed fix: Từ năm 2016 đến 2024, các khối xuất hiện thưa hơn đi kèm với mức phí cao hơn; các mức phí thấp nhất tăng nhiều nhất.
- **F11** (major, segment 46): “Nhóm giao dịch rẻ nhất” can be read as transactions involving the smallest amounts rather than transactions that cost the least in fees.  
  Proposed fix: Replace “và tăng nhiều nhất ở nhóm giao dịch rẻ nhất” with “và tăng nhiều nhất ở nhóm giao dịch có phí thấp nhất”.
- **F12** (major, segment 47): “Giữ lại chỗ trong khối” can mean reserving block space for later use. The limitation concerns miners deliberately leaving some space unused and that behavior potentially not appearing in the aggregate figures.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Nghiên cứu không thể cho thấy rằng các nhóm thợ đào không bao giờ cố ý để trống một phần chỗ trong khối; nếu một nhóm làm vậy, việc đó có thể không thể hiện trong các số liệu tổng hợp này.
- **F13** (major, segment 49): “Mỗi lần chi tiêu một coin đều phát sinh phí” can imply a separate fee for each coin moved. The English attaches the fee to each spend, not to each individual coin.  
  Proposed fix: Replace “Mỗi lần chi tiêu một coin đều phát sinh phí” with “Mỗi lần chi tiêu đều có phí”.
- **F14** (major, segment 53): “Đòi hỏi … phải tuân thủ chúng” turns “ask … to behave” into a strict compliance requirement. The English describes the behavior the rules rely on without saying that the rules compel it.  
  Proposed fix: Các quy tắc của Bitcoin trông cậy vào việc những thợ đào ẩn danh đang cạnh tranh với nhau sẽ hành xử đúng mực. Khi lách quy tắc đem lại lợi ích, liệu thợ đào có làm vậy không?
- **F15** (major, segment 55): “Thời gian khối” does not identify the actual intervals between blocks and can be mistaken for the recorded times on blocks. The English distinguishes the two measurements.  
  Proposed fix: Trong 235 chu kỳ hai tuần của Bitcoin, số liệu trung bình trên toàn mạng không cho thấy kiểu biến động nào đủ lớn để đáng kể, dù xét khoảng thời gian giữa các khối hay thời điểm được ghi trên từng khối.
- **F16** (major, segment 56): “Bẻ cong quy tắc” can suggest changing the rule itself. The study tests whether miners coordinated to bend the existing rule, not whether they rewrote it.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu kiểm tra xem các thợ đào có phối hợp để lách quy tắc điều chỉnh lại độ khó khai thác mỗi hai tuần hay không.
- **F17** (major, segment 57): “Một nhóm thợ đào hành động đơn lẻ” can be read as miners within the group acting individually. The limitation is that the study cannot rule out one group acting independently of other miners, even if its own members coordinate.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Nghiên cứu không thể loại trừ khả năng một thợ đào hoặc một nhóm thợ đào hành động mà không phối hợp với các thợ đào khác, cũng không thể loại trừ những tác động nhỏ hơn ngưỡng mà chúng tôi đã định trước là đáng kể.
- **F18** (critical, segment 67): “Một câu trả lời” preserves the number of answers but omits that the answer is one sentence long.  
  Proposed fix: Replace “một câu trả lời” with “một câu trả lời gói gọn trong một câu”.

## Could not verify

- Whether the Vietnamese attribute translations in segments 13–15 are inserted into the rendered tooltips; the HTML supplied in segment 12 retains the English title attributes.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. Several passages change what was measured, what the data can show, or what holds only under a model assumption.

- **F19** (major, segment 21): “Ở một cỡ bước” and “ở một bước mịn hơn” do not tell a standalone reader that the comparison changes with the spacing between the round amounts being tested.  
  Proposed fix: Năm 2025, số tiền tròn theo đô la phổ biến hơn số tiền tròn theo bitcoin khi xét một khoảng cách nhất định giữa các mốc tròn, nhưng ít phổ biến hơn khi xét các mốc tròn cách nhau một khoảng nhỏ hơn.
- **F20** (critical, segment 29): “Lượng bitcoin đã tồn tại được chi tiêu ít hơn” can carry over the preceding comparison of spending frequency. The second comparison is about how much of the bitcoin already in existence was spent, not how often it was spent. The standalone wording also leaves “chi tiêu” open to a reading about purchases.  
  Proposed fix: Trong giai đoạn 2023–25, các coin chứa ít bitcoin được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) thường xuyên hơn các coin cùng độ tuổi trong giai đoạn 2013–16, trong khi phần bitcoin đã có từ trước được chi tiêu lại nhỏ hơn; nguyên nhân vẫn chưa xác định.
- **F21** (critical, segment 32): “Khóa yêu cầu nhiều khóa hơn” says that opening the lock requires more keys. The English asks whether the locks have more keys associated with them, not how many keys are required to open them.  
  Proposed fix: [Các coin chứa nhiều bitcoin hơn có cơ chế khóa gắn với nhiều chìa khóa hơn không?]
- **F22** (critical, segment 33): “Tần suất cao hơn bốn lần” can be read as an exact fourfold comparison rather than strictly more than four times as often. “Có khóa nêu nhiều khóa” also obscures that the study counted visible locks listing keys, and “một số có thể bị che giấu” leaves unclear what may not be visible.  
  Proposed fix: Trong giai đoạn 2017–25, các coin Bitcoin cỡ trung bình được chi tiêu riêng lẻ (tức là được di chuyển riêng, không nhất thiết để thanh toán) cho thấy cơ chế khóa liệt kê nhiều chìa khóa với tần suất gấp hơn bốn lần so với các coin rất nhỏ; có thể có những cơ chế khóa như vậy không hiện rõ trong dữ liệu.
- **F23** (major, segment 34): “Có thường xuyên hơn một khóa nêu nhiều khóa” is hard to parse and does not clearly ask whether a lock listing several keys occurs more often on larger coins.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu kiểm tra câu hỏi này: Ở các coin chứa nhiều bitcoin hơn, cơ chế khóa liệt kê nhiều chìa khóa có xuất hiện thường xuyên hơn không?
- **F24** (major, segment 35): “Kích cỡ của một coin không phải là tài sản của bất kỳ ai” can sound as though the coin is not anyone’s property. The limitation is that the amount in one coin is not a measure of anyone’s wealth.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Lượng bitcoin trong một coin không phải là thước đo tài sản của bất kỳ ai, và cơ chế khóa của coin đó không phải là thước đo mức độ an toàn của nó.
- **F25** (major, segment 42): “Rơi vào các mốc đô la tròn nhiều hơn các giá trị ngay lân cận” does not clearly compare frequencies, and “phần vượt” does not identify what the other round figures exceeded.  
  Proposed fix: Từ năm 2020 đến tháng 11 năm 2026, các số tiền bitcoin dưới 10.000 đô la thường trùng với các mốc tròn tính bằng đô la hơn là với các mức ngay sát những mốc đó; ở các mốc tròn tính bằng euro, yên, bảng Anh và nhân dân tệ, tần suất cũng cao hơn ở các mức lân cận nhưng chênh lệch nhỏ hơn nhiều.
- **F26** (critical, segment 50): “Tỷ lệ phí” can mean a fee charged as a percentage, rather than a fee per unit of block space. “Ở đầu rẻ” also fails to identify the low end of the fee-rate range.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu cho thấy từ năm 2016 đến năm 2024, phí tính trên mỗi đơn vị không gian khối có xu hướng cao hơn trong những giai đoạn hai tuần mà các khối xuất hiện chậm hơn so với giai đoạn liền trước; mức tăng tính theo phần trăm lớn nhất thuộc về nhóm có mức phí trên mỗi đơn vị thấp nhất.
- **F27** (major, segment 55): In the standalone title, “bitcoin có được chi tiêu” can be read as a question about purchases rather than about bitcoin being moved.  
  Proposed fix: [Sau một giờ, bitcoin có được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) thường xuyên hơn bình thường không?]
- **F28** (critical, segment 56): “Mức tăng đó” can mean an increase over time. The finding is about an excess over the expected coin count at about one hour, only a small part of which remained by 2025. “Chi tiêu” also needs to be distinguished from payment in this standalone summary.  
  Proposed fix: Trong bốn năm bắt đầu từ năm 2015, số coin được chi tiêu (tức là được di chuyển, không nhất thiết để thanh toán) vào khoảng một giờ sau khi xuất hiện trên Bitcoin cao hơn dự kiến; đến năm 2025, phần vượt mức dự kiến đó chỉ còn lại một phần nhỏ.
- **F29** (critical, segment 59): “Coin nhỏ gánh phí nhiều hơn hẳn so với giá trị” reads as saying that small coins themselves bear fees greater than their face value. The comparison is between the share of fees assigned to them and their share of bitcoin held.  
  Proposed fix: [Trên Bitcoin, tỷ trọng phí gán cho các coin chứa ít bitcoin cao hơn nhiều so với tỷ trọng của chúng trong lượng bitcoin được nắm giữ]
- **F30** (critical, segment 60): “Trong toàn bộ bitcoin” drops “held” from the denominator and can be read as referring to the entire bitcoin supply.  
  Proposed fix: Trên Bitcoin, trong năm năm được kiểm tra thuộc giai đoạn 2018–25, tỷ trọng phí gán cho các coin dưới 0,01 bitcoin gấp khoảng 60 đến 140 lần tỷ trọng của các coin đó trong lượng bitcoin được nắm giữ.
- **F31** (critical, segment 61): “Gánh nhiều phí hơn phần của chúng” makes coins sound like fee payers and leaves “their share” open to a judgment about fairness. Here it means their share of bitcoin held.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu kiểm tra câu hỏi này: Trên Bitcoin, tỷ trọng phí gán cho các coin dưới 0,01 bitcoin có lớn hơn tỷ trọng của chúng trong lượng bitcoin được nắm giữ không?
- **F32** (major, segment 63): “Chữ ký Bitcoin mới có tốn hơn số tiền mà các coin siêu nhỏ chứa không?” replaces the English title of the linked study. The English title must remain, followed by the Vietnamese title in brackets.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Nếu dùng loại chữ ký mới trên Bitcoin, phí có cao hơn lượng bitcoin trong các coin rất nhỏ không?]
- **F33** (critical, segment 64): “Sẽ khiến” presents the model result as a future consequence without the explicit condition required for “would.” “Mức giá phí” also obscures that the model fixes one fee price, not one total fee per transaction.  
  Proposed fix: Nếu dùng loại chữ ký mới chiếm ít chỗ nhất trong một mô hình chỉ xét một đơn giá phí cố định, thì với gần một nửa số coin Bitcoin, phí để đưa coin vào giao dịch sẽ cao hơn lượng bitcoin trong chính coin đó; tất cả các coin thuộc nhóm này đều chứa rất ít bitcoin.
- **F34** (critical, segment 65): “Chữ ký Bitcoin mới có làm cho ... không?” can be read as asking what new signatures do, rather than what would happen if they were used.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu kiểm tra câu hỏi này: Nếu dùng loại chữ ký mới trên Bitcoin, phí để đưa một coin chứa ít bitcoin vào giao dịch có cao hơn lượng bitcoin trong coin đó không?
- **F35** (critical, segment 66): “Mọi người sẽ làm gì” shifts from any individual’s hypothetical response to what people generally will do. “Phí sẽ phản ứng ra sao” likewise leaves the fee response in the future rather than tying it to the hypothetical change.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> ai sở hữu các coin, hay nếu Bitcoin áp dụng loại chữ ký mới thì bất kỳ ai sẽ làm gì hoặc phí sẽ thay đổi ra sao.

## Minimal-diff review, 2026-12-28

Segments [29, 32, 33, 34, 35, 50, 56, 57, 59, 60, 61, 64, 65, 66] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The changed segments blur several study limitations, specify a broader comparison base than the English does, and leave one research question unclear in Vietnamese.

- **F36** (critical, segment 33): “Không hiện rõ trong dữ liệu” suggests that some locks are visible but unclear. “Some may be hidden” allows for locks that the data do not reveal at all.  
  Proposed fix: Replace “có thể có những cơ chế khóa như vậy không hiện rõ trong dữ liệu” with “dữ liệu có thể không cho thấy một số cơ chế khóa như vậy”.
- **F37** (critical, segment 35): “Không phải là thước đo tài sản” says coin size cannot serve as a measure of wealth; the English says that the size of a single coin is not the same as anyone’s wealth. “Mức độ an toàn của nó” also leaves out the past reference in “how safe it was.”  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Lượng bitcoin trong một coin không đồng nghĩa với tổng tài sản của bất kỳ ai, và không thể dùng cơ chế khóa để đo xem coin đó đã an toàn đến mức nào.
- **F38** (major, segment 57): “Một giờ sau khi đến” leaves the reader to guess where the bitcoin arrived and can suggest receipt by a person. The preceding changed segment uses “xuất hiện trên Bitcoin” for the same event.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu kiểm tra câu hỏi này: Bitcoin có từng được chi tiêu với tần suất cao bất thường vào thời điểm một giờ sau khi xuất hiện trên Bitcoin không, và hiện tượng đó có kéo dài không?
- **F39** (major, segment 59): “Tỷ trọng của chúng trong toàn bộ bitcoin” makes the headline explicitly about a share of the entire bitcoin supply. The English compares the coins’ share of fees with their share of value without specifying the entire supply.  
  Proposed fix: Replace only the bracketed translation with “[Trên Bitcoin, tỷ trọng phí gán cho các coin chứa ít bitcoin cao hơn nhiều so với tỷ trọng của nhóm này tính theo lượng bitcoin]”.
- **F40** (critical, segment 60): “Trong toàn bộ bitcoin” makes the denominator for the 60-to-140-times comparison the entire bitcoin supply. The source refers to the group’s share of bitcoin held and does not specify the entire supply.  
  Proposed fix: Trên Bitcoin, trong năm năm được kiểm tra thuộc giai đoạn 2018–25, tỷ trọng phí gán cho các coin dưới 0,01 bitcoin gấp khoảng 60 đến 140 lần tỷ trọng của nhóm này tính theo lượng bitcoin chứa trong các coin.
- **F41** (major, segment 61): “Trong toàn bộ bitcoin” turns the question about whether the coins bear more than their share of fees into a test explicitly benchmarked against the entire bitcoin supply.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu kiểm tra câu hỏi này: Trên Bitcoin, tỷ trọng phí gán cho các coin dưới 0,01 bitcoin có lớn hơn tỷ trọng của nhóm này tính theo lượng bitcoin không?
- **F42** (critical, segment 66): “Nếu Bitcoin áp dụng loại chữ ký mới” narrows the behavioral and fee limitations to network-wide adoption, which the English does not stipulate. “Phí sẽ thay đổi ra sao” also suggests that fees would necessarily change, rather than leaving their response open.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> ai sở hữu các coin; trong tình huống giả định đó, nghiên cứu cũng không cho thấy người ta sẽ làm gì hay mức phí sẽ phản ứng ra sao.

## Minimal-diff review, 2026-12-28

Segments [2, 21, 24, 29, 32, 33, 34, 35, 42, 49, 50, 56, 57, 59, 60, 61, 63, 64, 65, 66, 83, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to preserve the study period and frequency comparison in the title, clarify what was counted and compared, and keep the signature-cost question and its limitations hypothetical.

- **F43** (major, segment 2): In the standalone description, “Mới đến?” sounds like a question about arriving somewhere, and “nghiên cứu đã tìm thấy gì” does not identify the findings as coming from The Economic Node’s own studies.  
  Proposed fix: Lần đầu ghé trang này? Hãy bắt đầu từ một câu hỏi đơn giản về tiền, chẳng hạn bitcoin được chi tiêu (tức là được chuyển đi, không nhất thiết để thanh toán) hay được để dành, rồi xem các nghiên cứu của chúng tôi đã phát hiện gì và không thể cho thấy điều gì.
- **F44** (major, segment 21): “Ở một cỡ bước … ở một bước mịn hơn” is an opaque calque. The comparison reverses when the spacing between the round amounts is smaller.  
  Proposed fix: Năm 2025, khi xét các mốc tròn cách nhau theo một khoảng nhất định, số tiền tròn theo đô la xuất hiện thường xuyên hơn số tiền tròn theo bitcoin; khi xét các mốc tròn cách nhau sát hơn, số tiền tròn theo đô la lại ít gặp hơn.
- **F45** (critical, segment 24): The Vietnamese title replaces “In 2014–25” with the context-dependent “Trong cả giai đoạn khảo sát.” It also says “được chi tiêu nhiều hơn,” which can mean a greater amount of bitcoin was moved rather than that the coins were moved more often.  
  Proposed fix: [Trong giai đoạn 2014–25, các coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp]
- **F46** (critical, segment 29): “Được chi tiêu lại” can be read as “was spent again.” The English compares how much of the bitcoin that already existed was moved, without saying that it was moved again.  
  Proposed fix: … trong khi phần được chi tiêu trong lượng bitcoin đã có từ trước thì nhỏ hơn; nguyên nhân vẫn chưa xác định.
- **F47** (critical, segment 33): “Không hiện rõ trong dữ liệu” suggests that some locks are visible but unclear. “Some may be hidden” allows that the data may not show some of these locks at all.  
  Proposed fix: …; dữ liệu có thể không cho thấy một số cơ chế khóa như vậy.
- **F48** (critical, segment 42): “Rơi vào các mốc đô la tròn nhiều hơn các giá trị ngay lân cận” does not clearly compare frequencies, and “phần vượt ít hơn nhiều” can sound like a smaller excess in monetary value. Both comparisons are about how often amounts fell on round figures versus nearby figures.  
  Proposed fix: Từ năm 2020 đến tháng 11 năm 2026, các số tiền bằng bitcoin có giá trị dưới 10.000 đô la Mỹ rơi vào các mốc tròn theo đô la Mỹ thường xuyên hơn so với các mốc sát bên; với euro, yên, bảng Anh và nhân dân tệ, chênh lệch về tần suất giữa các mốc tròn và các mốc sát bên nhỏ hơn nhiều.
- **F49** (major, segment 50): “Nhóm có mức phí trên mỗi đơn vị thấp nhất” identifies a single lowest-fee group. The English locates the largest percentage rise at the low end without specifying a single lowest group.  
  Proposed fix: …; tính theo phần trăm, mức tăng lớn nhất nằm ở các mức đơn giá phí thấp.
- **F50** (major, segment 57): “Một giờ sau khi đến” does not say where the bitcoin arrived and can sound like the recipient received a payment. The question concerns when bitcoin appeared on the network, not when a person received it.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu đặt câu hỏi: Ở mốc một giờ sau khi xuất hiện trên mạng Bitcoin, bitcoin có được chi tiêu với tần suất cao bất thường không, và hiện tượng đó có kéo dài không?
- **F51** (major, segment 59): “Tỷ trọng của chúng trong toàn bộ bitcoin” leaves the basis of the share unclear in a standalone title. “Value” means the amount of bitcoin the coins contain, not their share of the number of coins.  
  Proposed fix: [Trên Bitcoin, tỷ trọng phí được gán cho các coin chứa ít bitcoin cao hơn nhiều so với tỷ trọng của nhóm coin này tính theo lượng bitcoin mà chúng chứa]
- **F52** (critical, segment 60): “Tỷ trọng của các coin đó trong toàn bộ bitcoin” does not clearly retain the denominator for the 60-to-140-times comparison: the share of the amount of bitcoin held, not the share of the coin count.  
  Proposed fix: Trên Bitcoin, trong năm năm được kiểm tra thuộc giai đoạn 2018–25, tỷ trọng phí được gán cho các coin chứa dưới 0,01 bitcoin gấp khoảng 60 đến 140 lần tỷ trọng mà lượng bitcoin trong các coin đó chiếm trong tổng lượng bitcoin được nắm giữ.
- **F53** (major, segment 61): “Tỷ trọng của chúng trong toàn bộ bitcoin” leaves it unclear whether the fee share is compared with a share of the coin count or a share of the bitcoin amount.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu đặt câu hỏi: Trên Bitcoin, tỷ trọng phí được gán cho các coin chứa dưới 0,01 bitcoin có cao hơn tỷ trọng của nhóm coin này tính theo lượng bitcoin mà chúng chứa không?
- **F54** (critical, segment 63): “Chữ ký Bitcoin mới có tốn hơn…” can be read as a question about what existing signatures cost, rather than what would happen if new signatures were used. The link also replaces the English title instead of keeping it and adding the Vietnamese title in brackets.  
  Proposed fix: <a class="pt" href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Nếu dùng chữ ký mới trên Bitcoin, phí để đưa một coin chứa rất ít bitcoin vào giao dịch có cao hơn lượng bitcoin trong coin đó không?]
- **F55** (critical, segment 66): “Nếu Bitcoin áp dụng loại chữ ký mới” adds a specific network-adoption scenario and limits two of the listed unknowns to that scenario. The English does not impose that condition.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> người ta sẽ làm gì, ai sở hữu các coin, hay phí sẽ thay đổi ra sao.

## Minimal-diff review, 2026-12-29

Segments [36, 37, 38, 39, 60] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Vietnamese needs to make clear which values matched across repeated transfers and preserve the distinction between those matches and how people think about money.

- **F56** (major, segment 37): “Các số tiền lặp lại tới cùng một địa chỉ Bitcoin giữ giá trị đô la” and “giữ lượng bitcoin ít thường xuyên hơn” obscure what was compared: whether amounts sent to the same address on different occasions matched in dollar value or in quantity of bitcoin. The latter phrase can be read as retaining bitcoin less often.  
  Proposed fix: Qua các đợt biến động giá, số tiền của những lần chuyển bitcoin đến cùng một địa chỉ trùng nhau về giá trị quy ra đô la thường xuyên hơn trong giai đoạn 2024–26 so với giai đoạn 2011–15, nhưng ít trùng nhau về lượng bitcoin hơn.
- **F57** (major, segment 38): “Biến động mạnh” restricts the question to large price swings, which the English does not specify. “Kiểm tra câu hỏi” and “các số tiền bitcoin lặp lại giữ nguyên” also make it unclear that the study tests whether amounts match across separate occasions.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu này kiểm tra xem khi giá bitcoin biến động, số tiền chuyển bằng bitcoin ở những lần khác nhau trùng nhau về giá trị quy ra đô la hay về lượng bitcoin.
- **F58** (major, segment 39): “Suy nghĩ bằng đô la” is a literal calque that obscures the limitation: matching dollar values do not show whether anyone uses dollars as their mental unit of value.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Việc giá trị quy ra đô la không đổi không cho thấy rằng có ai lấy đô la làm thước đo khi nghĩ về các khoản tiền.
