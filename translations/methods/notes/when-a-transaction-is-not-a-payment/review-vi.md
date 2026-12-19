# Translation review: /vi/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `94f58a8f112ec092a41466370d9cd2a6e9af7c3bd27869c4fe17ec33af6ed19d`; 8853 tokens in, 4198 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to clarify what is counted, how transaction structure limits interpretation, and what the dollar and bitcoin shares measure.

## Findings

- **F1** (major, segment 2): “Các nghiên cứu xử lý thế nào” makes the standalone description sound as though the note explains how studies in general handle these patterns. The English refers specifically to The Economic Node’s studies.  
  Proposed fix: Vì sao đầu ra trên chuỗi không phải là khoản thanh toán: tiền thừa, gộp theo lô, hợp nhất và tự chuyển; các kiểu này làm lệch các thước đo về Bitcoin ra sao và các nghiên cứu của chúng tôi xử lý chúng như thế nào.
- **F2** (major, segment 11): “Được chi tiêu nguyên vẹn” suggests that the input is spent intact. The point is that spending an input consumes its entire value; none of that value stays in the original output.  
  Proposed fix: Khi chi tiêu một đầu vào, phải chi tiêu toàn bộ giá trị của đầu vào đó.
- **F3** (major, segment 26): “Thu hẹp phạm vi hỗn hợp đang xét” reads as narrowing the scope of the analysis. The English says that grouping transactions by structure narrows the mix of activities being compared, without identifying the purpose of any transaction.  
  Proposed fix: Phân loại theo cấu trúc giúp thu hẹp phạm vi các hoạt động được gộp chung. Cách phân loại này không xác định được mục đích của giao dịch.
- **F4** (major, segment 29): “Tỷ trọng theo đô la hoặc tỷ trọng theo bitcoin” can be read as shares measured in those currencies, rather than shares of outputs whose amounts are round in those currencies. “Làm lệch” also implies bias where the English says that change can alter either share.  
  Proposed fix: Vì vậy, nghiên cứu đếm mọi đầu ra, kể cả đầu ra tiền thừa, và nói rõ rằng tiền thừa có thể làm thay đổi tỷ trọng đầu ra có số tiền tròn khi tính bằng đô la hoặc tỷ trọng đầu ra có số tiền tròn khi tính bằng bitcoin, nhưng dữ liệu không cho phép tách riêng các đầu ra tiền thừa.
- **F5** (major, segment 37): “Nhóm quy mô theo đô la” does not make clear that the dollar-value bin is based on the output amount. The later phrases “đầu ra thuộc hình dạng đó” and “đầu ra của chính hình dạng đó” can also make shape sound like a property of the output rather than of the transaction that contains it.  
  Proposed fix: Bảng trên lấy số liệu từ tệp dữ liệu đã công bố của nghiên cứu, <a href="/data/does-anyone-price-in-bitcoin/v1/econ_shape.csv">econ_shape.csv</a> (CC0). Tệp này đếm số đầu ra theo ngày UTC, dạng giao dịch và nhóm giá trị đầu ra tính bằng đô la. Đoạn mã này chỉ dùng thư viện chuẩn của Python và in hai tỷ trọng cho mỗi dạng giao dịch: tỷ trọng đầu ra nằm trong các giao dịch thuộc dạng đó trên tổng số đầu ra, và tỷ trọng đầu ra có số tiền là bội số chính xác của 10.000 sats trong số các đầu ra nằm trong các giao dịch thuộc dạng đó:

## Could not verify

- The table rows and the Python script referred to in the text were not included, so their presentation in the translation could not be checked.
