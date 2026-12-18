# Translation review: /vi/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9c69a5643648a4f25a345439b1809d8e7950a36f21260b9131150a8b254a5125`; 8857 tokens in, 4396 out; about $0.03.

## Verdict

Only after the fixes below. The title should keep the English framing, and the text should distinguish a withdrawal from a withdrawal instruction, structural classification from purpose, and an unchanged measure from an unchanged measured value.

## Findings

- **F1** (major, segment 1): “Khi nào một giao dịch không phải là thanh toán” reads as a direct question about when a transaction does not count as a payment. The English title introduces the situation without posing a question.  
  Proposed fix: Khi một giao dịch không phải là một khoản thanh toán
- **F2** (major, segment 2): “cách chúng tôi xử lý” omits the explicit point that the note explains how the project's studies handle these patterns, not merely how the authors handle them in general.  
  Proposed fix: và cách các nghiên cứu của chúng tôi xử lý những trường hợp này.
- **F3** (major, segment 4): “Khi nào một giao dịch không phải là thanh toán” turns the heading into a direct question, unlike the English.  
  Proposed fix: Khi một giao dịch không phải là một khoản thanh toán
- **F4** (major, segment 26): “một lệnh rút tiền” is an instruction to withdraw funds. The English refers to the withdrawal itself as something the transaction can carry.  
  Proposed fix: Một giao dịch đơn giản có thể thực hiện một khoản thanh toán, một khoản rút tiền hoặc một lần tự chuyển.
- **F5** (critical, segment 26): “thu hẹp phạm vi các hoạt động có thể nằm trong mỗi nhóm” implies that transaction shape rules out certain activities within each group. The English says that grouping by shape narrows the mix being examined, not that it determines which purposes are possible.  
  Proposed fix: Phân loại theo cấu trúc giúp tách tập hợp giao dịch thành các nhóm hẹp hơn, nhưng không xác định được mục đích của giao dịch.
- **F6** (major, segment 30): “thước đo giống nhau ở năm 2013 và năm 2025” can be read as saying the measured values were equal. The English says the same measure was used in both years.  
  Proposed fix: Đổi lại, thước đo được tính theo cùng một cách cho năm 2013 và năm 2025, và không có giả định của ai bị giấu bên trong.
- **F7** (major, segment 53): The bracketed title “Khi nào một giao dịch không phải là thanh toán” repeats the shift to a direct question and should match the corrected page title.  
  Proposed fix: The Economic Node (2026). When a transaction is not a payment [Khi một giao dịch không phải là một khoản thanh toán]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/when-a-transaction-is-not-a-payment/

## Could not verify

- The table body and the Python script referred to in the note were not included in the supplied segments, so their contents could not be reviewed.
