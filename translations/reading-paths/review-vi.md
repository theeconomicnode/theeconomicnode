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
