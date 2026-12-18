# Translation review: /vi/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `58b235b284df2aebc7efdd17033c730b1dd38e759856dc33a889ef1106dde9d4`; 8748 tokens in, 6686 out; about $0.04.

## Verdict

Only after the fixes below. The translation weakens the description of measurement distortion, changes the claim about how change outputs can affect the reported shares, and leaves the script’s denominators unclear.

## Findings

- **F1** (critical, segment 2): “tác động lên các thước đo Bitcoin” says the patterns affect the measures, but drops the stronger claim that they distort them. “cách chúng tôi xử lý” also omits that the studies handle these patterns.  
  Proposed fix: Vì sao đầu ra (output) trên chuỗi không phải là các khoản thanh toán: tiền thừa, gộp theo lô, hợp nhất và tự chuyển; các kiểu này làm sai lệch các thước đo Bitcoin như thế nào và các nghiên cứu của chúng tôi xử lý chúng ra sao.
- **F2** (major, segment 5): The cited study title is replaced by “Có ai định giá bằng bitcoin không?” rather than retaining the English title and adding the translation in brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin? [Có ai định giá bằng bitcoin không?]</a>
- **F3** (major, segment 5): The note introduces “đầu ra (output)” but then switches to bare “output,” even when explicitly telling readers which term the studies use. The switch recurs in segments 9–13, 17, 19, 24–25, 29–30, 32–33, 37 and 40, including in the table header and the bolded terminology statement.  
  Proposed fix: Use “đầu ra (output)” to introduce the term and “đầu ra” thereafter. In segment 5, write “có thể tạo ra hai đầu ra” and “các nghiên cứu của chúng tôi dùng ‘đầu ra’ và ‘giao dịch’”. In segment 19, use “Số đầu ra (triệu)”; in segment 32, use <b>đầu ra</b>. Apply the same term throughout.
- **F4** (major, segment 7): “không mang loại kết quả” is a calque that does not clearly convey that the note has no assigned result type.  
  Proposed fix: Ghi chú này không báo cáo kết quả nào, không được gán loại kết quả nào và không được tính là một nghiên cứu.
- **F5** (major, segment 12): “Gộp lô” can mean merging existing batches, whereas the paragraph describes putting multiple outputs into a single transaction as a batch.  
  Proposed fix: <b>Gộp theo lô.</b>
- **F6** (major, segment 14): “vào kho lạnh” reads like a move into a refrigerated warehouse rather than a move into cold storage for bitcoin.  
  Proposed fix: Replace “vào kho lạnh” with “sang hình thức lưu trữ lạnh”.
- **F7** (major, segment 24): “lệnh rút tiền theo lô” can suggest withdrawal instructions issued in batches. The alternative explanation concerns withdrawals being grouped into on-chain transactions, not how the instructions were issued.  
  Proposed fix: Mức tăng về “đầu ra có số tiền tròn tính theo đô la” có thể có nghĩa là có thêm người chọn số tiền tính theo đô la, hoặc đơn giản là có thêm các khoản rút tiền với số tiền tính theo đô la được gộp vào giao dịch theo lô.
- **F8** (major, segment 25): “có hành vi khác nhau” can be read as a claim about the behavior of people in the groups. The comparison is between structurally defined groups of outputs. “mọi mức quy mô theo đô la” also leaves unclear that dollar size refers to the value of each output.  
  Proposed fix: Các nhóm thực sự cho thấy sự khác biệt. Trong cùng bảng đó cho năm 2025, tính chung mọi mức giá trị của đầu ra tính bằng đô la, 4,5% số đầu ra trong các giao dịch đơn giản có số tiền là bội số chính xác của 10.000 sats, so với 3,8% trong các giao dịch dạng lô và 2,7% trong các giao dịch hợp nhất.
- **F9** (major, segment 26): “bộ xử lý thanh toán” can refer to a hardware or software component, but “payment processor” here is a service provider, parallel to an exchange or custodial service.  
  Proposed fix: Một giao dịch dạng lô có thể đến từ bất kỳ sàn giao dịch, đơn vị xử lý thanh toán hay dịch vụ lưu ký nào.
- **F10** (major, segment 26): “Hình dạng thu hẹp phạm vi pha trộn” does not make clear what is narrowed. The point is that a structural classification narrows the range of activities that might be represented without identifying a transaction’s purpose.  
  Proposed fix: Phân loại theo cấu trúc giúp thu hẹp phạm vi các hoạt động có thể xuất hiện trong mỗi nhóm, nhưng không xác định được mục đích của từng giao dịch.
- **F11** (critical, segment 29): “có thể làm lệch cả tỷ trọng theo đô la lẫn tỷ trọng theo bitcoin” changes “can shift either … or” to “can shift both.” “dữ liệu không thể tách được điều đó” also obscures that the data cannot isolate change.  
  Proposed fix: Vì vậy, nghiên cứu đếm mọi đầu ra, kể cả đầu ra tiền thừa, và nói rõ rằng tiền thừa có thể làm thay đổi tỷ trọng đầu ra có số tiền tròn tính theo đô la hoặc tỷ trọng đầu ra có số tiền tròn tính theo bitcoin, và dữ liệu không cho phép tách riêng các đầu ra tiền thừa.
- **F12** (major, segment 34): “khi chúng có ý nghĩa” can read as a condition on whether the payments themselves are meaningful. “Where they matter” means where change and off-chain payments are important to the study.  
  Proposed fix: Phần “Những gì nghiên cứu không cho thấy” của mỗi nghiên cứu nêu những gì chuỗi không thể quan sát, trong đó có tiền thừa và các khoản thanh toán ngoài chuỗi nếu các yếu tố này quan trọng đối với nghiên cứu.
- **F13** (critical, segment 37): “tỷ trọng output của từng hình dạng, cùng tỷ trọng output của mỗi hình dạng là bội số chính xác” does not clearly distinguish the two denominators. The first is all outputs; the second is only outputs of the given shape.  
  Proposed fix: Đoạn mã này chỉ dùng thư viện chuẩn của Python. Với mỗi dạng giao dịch, mã in ra hai tỷ trọng: số đầu ra thuộc dạng đó trên tổng số đầu ra, và số đầu ra có số tiền là bội số chính xác của 10.000 sats trên tổng số đầu ra thuộc chính dạng đó:

## Could not verify

- The data rows of the table were not supplied, so their translation and alignment with the column headers could not be checked.
- The body of shapes.py was not supplied, so its preservation in the translation could not be checked.
