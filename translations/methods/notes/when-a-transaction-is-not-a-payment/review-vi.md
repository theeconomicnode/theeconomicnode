# Translation review: /vi/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ec38847a3031ad06513506138e78914b6ada642613d154f7866b87759bb14470`; 16111 tokens in, 8548 out; about $0.12.

## Verdict

Only after the fixes below. The translation needs to preserve the limits of what Bitcoin’s public record shows, distinguish counts of recorded amounts from counts of payments, and keep hypothetical effects conditional.

## Findings

- **F1** (major, segment 2): “Sổ ghi Bitcoin” drops “public,” and “coin của chính mình” leaves “coin” unexplained in a standalone description. A reader could take it to mean a currency rather than a separate piece of bitcoin.  
  Proposed fix: Vì sao các số tiền ghi trên sổ công khai của Bitcoin không phải là các khoản thanh toán: một giao dịch có thể trả tiền cho nhiều người, chuyển tiền lại cho chính người gửi hoặc chỉ chuyển các phần bitcoin riêng lẻ (coin) của chính mình.
- **F2** (major, segment 6): “Ở dạng một mảnh duy nhất” sounds like a physical fragment. The example requires one separately recorded piece of bitcoin worth $100.  
  Proposed fix: <b>Ví dụ:</b> bạn có một phần bitcoin riêng lẻ trị giá 100 đô la và trả 30 đô la cho một cửa hàng.
- **F3** (major, segment 9): “Những khoản riêng lẻ … đầu ra (output) hay coin” does not clearly gloss a coin as one separate piece of bitcoin. “Thừa hưởng khoảng cách đó” then makes the record’s limitation sound like a numerical gap.  
  Proposed fix: Sổ ghi của Bitcoin liệt kê các giao dịch và các số tiền riêng lẻ do chúng tạo ra. Mỗi phần bitcoin riêng lẻ như vậy được gọi là một đầu ra (output) hay một coin. Sổ ghi này không liệt kê các khoản thanh toán. Một khoản thanh toán có thể tạo ra hai đầu ra, một giao dịch có thể trả tiền cho một trăm người, và nhiều giao dịch không trả tiền cho ai cả. Mọi thước đo dựa trên sổ ghi này đều có chung giới hạn đó, nên các nghiên cứu của chúng tôi dùng “đầu ra” và “giao dịch” ở những chỗ người khác có thể dùng “thanh toán” hay “người”.
- **F4** (major, segment 10): “Chuỗi” first appears without a gloss, leaving a general reader to guess that it means Bitcoin’s public transaction record.  
  Proposed fix: Chuỗi Bitcoin (sổ ghi giao dịch công khai) thực sự ghi lại điều gì?
- **F5** (major, segment 11): The first use of “chi tiêu” is unglossed and can be read as making a payment, precisely the distinction the note needs to preserve.  
  Proposed fix: Một giao dịch Bitcoin chi tiêu các đầu ra trước đó (tức là dùng chúng làm đầu vào để chuyển bitcoin đi, không nhất thiết để trả cho ai) và tạo ra các đầu ra mới.
- **F6** (major, segment 13): “Được chi tiêu nguyên vẹn” can suggest that an input remains intact, rather than that the full input is used.  
  Proposed fix: Đầu vào được chi tiêu toàn bộ.
- **F7** (major, segment 13): “30.000 sats” is the first use of the unit, but “sats” is not defined.  
  Proposed fix: Để trả 30.000 sats (mỗi sat là một phần trăm triệu của một bitcoin) từ một coin 100.000 sats, ví tạo ra hai đầu ra: 30.000 cho người nhận và phần còn lại, trừ phí, trả về chính ví đó.
- **F8** (major, segment 17): “Tất toán cho chúng” can be read as closing the custodial accounts. The things funded or settled in the English sentence are the payments.  
  Proposed fix: Một số khoản thanh toán hoàn toàn không diễn ra trên chuỗi: các khoản thanh toán qua Lightning (mạng thanh toán xây trên Bitcoin) hoặc trong các tài khoản lưu ký chỉ có thể được quan sát gián tiếp qua các giao dịch cấp vốn hoặc hoàn tất các khoản thanh toán đó.
- **F9** (critical, segment 19): “Không phải đầu ra chỉ mang dữ liệu” adds an exclusivity condition to the eligibility rule. The English excludes the data-carrier output class, not just outputs that carry nothing but data.  
  Proposed fix: không thuộc loại đầu ra mang dữ liệu
- **F10** (critical, segment 26): “Dù bên trong từng nhóm không có gì thay đổi” can read as a statement that nothing actually changed within the groups. The English makes this a hypothetical condition.  
  Proposed fix: Bất kỳ thước đo nào được tính trung bình trên tất cả các đầu ra đều gộp chung các nhóm này. Vì vậy, thước đo có thể thay đổi chỉ do cơ cấu các nhóm thay đổi, ngay cả nếu không có gì thay đổi trong từng nhóm.
- **F11** (major, segment 26): “Số tiền tròn đô la” can suggest an exact whole-dollar amount rather than an amount that is round when expressed in dollars.  
  Proposed fix: Sự gia tăng về “đầu ra có số tiền tròn khi tính bằng đô la” có thể có nghĩa là có thêm người chọn số tiền theo đô la, hoặc đơn giản là có thêm các khoản rút tiền với số tiền tính bằng đô la được gộp theo lô.
- **F12** (major, segment 28): “Một lần tự chuyển” does not identify who receives the funds and can suggest an automatic transfer. “Thu hẹp phạm vi hỗn hợp đang xét” also obscures the distinction between narrowing the set of transactions examined and identifying their purpose.  
  Proposed fix: Một giao dịch đơn giản có thể là một khoản thanh toán, một khoản rút tiền hoặc một lần chuyển bitcoin cho chính mình. Giao dịch dạng lô có thể đến từ bất kỳ sàn giao dịch, đơn vị xử lý thanh toán hay dịch vụ lưu ký nào. Phân loại theo cấu trúc giúp thu hẹp tập hợp giao dịch đang xét, nhưng không cho biết mục đích của từng giao dịch.
- **F13** (major, segment 30): “Số tiền lẻ” can mean an odd, fractional or small amount. Here the rule contrasts a round amount with a non-round one.  
  Proposed fix: Một quy tắc khác được mô tả rộng rãi giả định rằng số tiền tròn là khoản thanh toán, còn số tiền không tròn là tiền thừa (<a href="https://en.bitcoin.it/wiki/Privacy">Bitcoin Wiki, Privacy</a>).
- **F14** (critical, segment 31): “Sẽ tự tạo ra một xu hướng riêng” and “chính quy tắc sẽ quyết định kết quả” state future effects without making the conditions explicit. Both English effects are conditional on using the heuristics.  
  Proposed fix: Replace the first phrase with “nếu dùng các quy tắc này, sự thay đổi tỷ lệ sai sẽ tạo ra một xu hướng riêng trong thước đo”; replace the second with “nếu dùng quy tắc đó, chính quy tắc sẽ quyết định kết quả”.
- **F15** (major, segment 31): “Làm lệch tỷ trọng theo đô la hoặc tỷ trọng theo bitcoin” suggests bias rather than a possible shift and makes it unclear that these are shares of outputs with amounts round in each unit.  
  Proposed fix: Vì vậy, nghiên cứu đếm mọi đầu ra, kể cả tiền thừa, và nói rõ rằng tiền thừa có thể làm thay đổi tỷ trọng đầu ra có số tiền tròn khi tính bằng đô la hoặc tỷ trọng tương ứng khi tính bằng bitcoin; dữ liệu không thể tách riêng tiền thừa.
- **F16** (major, segment 39): “Nhóm quy mô theo đô la” does not say whose size is grouped and can be read as a category based on total transaction value. The dollar value classes refer to individual outputs.  
  Proposed fix: tệp này đếm số đầu ra theo từng ngày tính theo UTC, theo dạng cấu trúc của giao dịch và theo nhóm giá trị đầu ra tính bằng đô la.
- **F17** (critical, segment 43): “Nghiên cứu đếm số tiền” can mean tallying how much money there is. The study counts separately recorded amounts as observations; it neither sums their value here nor counts payments.  
  Proposed fix: Các con số của nghiên cứu này được dùng trong bảng trên trang này, và nghiên cứu đếm số khoản tiền riêng lẻ được ghi trên chuỗi, chứ không đếm số khoản thanh toán.

## Could not verify

- Segment 36: The linked study’s Vietnamese heading was not supplied, so I could not verify that “Những gì nghiên cứu không cho thấy” matches it exactly.
