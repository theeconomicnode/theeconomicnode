# Translation review: /vi/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `5e62c76d361413e02763abe9d7633e82048c73642ed2e14a09d1e9f95b6fbd82`; 10269 tokens in, 6730 out; about $0.04.

## Verdict

Only after the fixes below. The translation omits when the framework is used and obscures several distinctions that matter to the method: what counts as evidence, what causes the observed detection gap, and what measurement would resolve it.

## Findings

- **F1** (critical, segment 2): “cách chúng tôi dùng nó” omits “before designing a study,” removing the point at which the authors apply the framework.  
  Proposed fix: Khung phân loại gồm bốn nhóm cho biết hồ sơ công khai của Bitcoin có thể và không thể trả lời những câu hỏi nào, cách chúng tôi dùng khung này trước khi thiết kế một nghiên cứu và cách áp dụng khung này cho bất kỳ nhận định nào dựa trên dữ liệu on-chain.
- **F2** (major, segment 5): “ranh giới quan sát được” reads as a boundary that can itself be observed, rather than the boundary of what can be observed.  
  Proposed fix: Trước khi thiết kế một nghiên cứu, chúng tôi xếp câu hỏi của nghiên cứu đó vào một trong bốn loại giới hạn, gọi chung là ranh giới của những gì có thể quan sát.
- **F3** (major, segment 7): “không mang loại kết quả nào” obscures the separate point that the note is not assigned a result-type label, as distinct from not reporting a result.  
  Proposed fix: Ghi chú không báo cáo kết quả nào, không được gán nhãn loại kết quả và không được tính là một nghiên cứu.
- **F4** (major, segment 9): The definition switches from “nút đầy đủ (full node)” to the bare English “full node” and uses “Blockchain” alone for the record being defined. In the output definition, “không giống” describes dissimilarity rather than making clear that an output and a payment are not equivalent.  
  Proposed fix: Chuỗi khối (blockchain) là danh sách đầy đủ, công khai của mọi giao dịch Bitcoin từng được xác nhận. Nút đầy đủ (full node) là một máy tính kiểm tra các giao dịch và khối của Bitcoin theo quy tắc của mạng; một số nút đầy đủ, trong đó có nút của chúng tôi, còn giữ một bản sao đầy đủ của chuỗi khối. Mỗi giao dịch tạo ra các <b>đầu ra (output)</b>: mỗi đầu ra là một số tiền tính bằng bitcoin, bị khóa theo một điều kiện chi tiêu và có thể được chi tiêu trong giao dịch sau (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">không thể đánh đồng một đầu ra với một khoản thanh toán</a>). Khi một câu hỏi vượt ra ngoài hồ sơ đó, lý do thuộc một trong bốn nhóm:
- **F5** (major, segment 28): In “một thước đo trên chuỗi trông như thể trả lời được chúng,” “chúng” points back to the limits. The point is that an on-chain measure can appear to answer the questions subject to those limits.  
  Proposed fix: Một số giới hạn này dễ bị bỏ sót vì một thước đo trên chuỗi có vẻ trả lời được những câu hỏi mà dữ liệu trên chuỗi thực ra không thể trả lời.
- **F6** (critical, segment 30): “không bao giờ ước lượng vòng qua nó” is an opaque calque in a methodological disclosure. The authors never use an estimate to get around this limit.  
  Proposed fix: Việc chúng tôi làm: nêu giới hạn trong phần "Những gì nghiên cứu không cho thấy" và không bao giờ dùng ước lượng để tìm cách vượt qua giới hạn đó.
- **F7** (major, segment 32): “toàn bộ lượng coin … phân theo tuổi và kích thước” can be read as an aggregate quantity grouped by physical or data size. The reconstruction concerns the full set of coins then in existence, grouped by age and monetary amount. The paragraph also reverts to the bare English “full node.”  
  Proposed fix: Ở câu đầu, dùng “từ một nút đầy đủ (full node)”. Ở câu cuối: “Nhưng mẫu không đủ để dựng lại toàn bộ tập hợp coin còn tồn tại vào một ngày trong quá khứ, phân theo tuổi và số tiền của từng đồng, vì các đồng coin được tạo ra và các đồng coin được chi tiêu được lấy mẫu riêng, và chênh lệch giữa hai nhóm quá nhiễu để có thể tin cậy.”
- **F8** (major, segment 33): “có quy mô theo độ lớn của khoản đó” can be read as saying the scope or scale of the study changes. It is the round-amount test that must be adjusted to the size of the amount being tested.  
  Proposed fix: Để kiểm tra xem các số tiền tính bằng bitcoin có phải là số tròn hay không bằng một phép thử điều chỉnh theo độ lớn của từng số tiền, cần có dữ liệu mà bản trích xuất của nghiên cứu không chứa. Vì vậy, phần này của câu hỏi vẫn chưa được kiểm tra cho đến một lần quét sau.
- **F9** (major, segment 34): “kéo giãn dữ liệu đang có” does not clearly convey the contrast between planning another scan and asking more of the existing data than it can support.  
  Proposed fix: Khi câu hỏi đòi hỏi thêm dữ liệu, chúng tôi lên kế hoạch quét chuỗi thay vì cố rút ra từ dữ liệu hiện có một câu trả lời mà dữ liệu đó không đủ sức hỗ trợ.
- **F10** (major, segment 36): “phép kiểm tra những ngày yên ả” reads as a check of the days themselves and does not identify low price volatility as the condition for the check.  
  Proposed fix: và phép kiểm tra trên những ngày giá ít biến động sử dụng giá cao nhất và thấp nhất của từng ngày do một sàn giao dịch cung cấp.
- **F11** (major, segment 37): “đặt giá phí” can suggest setting a fee schedule, and “những mức giá” can refer to market prices in this section. The source is about fee bids for transaction confirmation and earlier bids that were replaced by higher bids.  
  Proposed fix: Mở đoạn bằng “Việc chào mức phí để giao dịch được xác nhận là một ví dụ khác.” Thay câu cuối bằng “Các mức phí đã chào rồi bị thay bằng mức cao hơn và các giao dịch không bao giờ được xác nhận đều không có trên chuỗi khối (blockchain). Vì vậy, muốn nghiên cứu chúng sau sự việc, cần có dữ liệu được lưu trữ riêng về những giao dịch từng chờ xác nhận.”
- **F12** (critical, segment 38): “chỉ dùng dữ liệu bên ngoài khi nó thực sự giúp trả lời” requires only that the data genuinely help. “Materially advances” requires a substantial contribution, without requiring the outside data to provide an answer.  
  Proposed fix: chỉ dùng dữ liệu bên ngoài khi dữ liệu đó giúp đạt được tiến triển đáng kể trong việc giải đáp một câu hỏi về Bitcoin
- **F13** (critical, segment 40): “một phần là hoạt động khác” can imply a separate kind of activity. The finding attributes part of the measured gap to missed detections and part to a difference in activity between the groups of days.  
  Proposed fix: Một phần chênh lệch là do phép đo bỏ sót một số trường hợp, còn một phần là do hoạt động khác nhau giữa hai nhóm ngày, vì tỷ lệ đầu ra có số tiền tròn tính theo bitcoin cũng tăng vào những ngày giá biến động.
- **F14** (critical, segment 41): “nói rõ phép đo tốt hơn sẽ giải quyết điều gì” says to specify what a better measurement would resolve. The English says to specify what better measurement would resolve the open question.  
  Proposed fix: Việc chúng tôi làm: báo cáo kết quả kèm theo độ bất định, nêu rõ cần phép đo tốt hơn như thế nào để giải đáp câu hỏi, và để ngỏ câu hỏi thay vì khẳng định một câu trả lời mà dữ liệu không đủ căn cứ để đưa ra.
- **F15** (major, segment 43): “Một giới hạn có thể được lập luận” does not clearly distinguish making a case that a limit exists from demonstrating it.  
  Proposed fix: Có thể đưa ra lập luận về sự tồn tại của một giới hạn, hoặc chứng minh rằng giới hạn đó tồn tại. Chúng tôi phân biệt hai trường hợp này.
- **F16** (major, segment 43): “dữ liệu tổng hợp” can mean aggregated or compiled data. The example calls for synthetic data with a known true answer, not an aggregation of observations.  
  Proposed fix: chẳng hạn bằng cách áp dụng phép đo cho dữ liệu nhân tạo mà đáp án đúng đã được biết trước
- **F17** (major, segment 47): “khối lượng giao dịch” can be read as on-chain transaction volume. The example is trading volume, offered as a source of evidence outside the chain.  
  Proposed fix: các nguồn bên ngoài, chẳng hạn như khảo sát hoặc số liệu về khối lượng mua bán Bitcoin, có thể bổ sung bằng chứng
- **F18** (major, segment 48): “Việc đặt giá diễn ra trước đó” leaves it unclear that the missing history is about bids for transaction fees, not bitcoin pricing.  
  Proposed fix: Để nghiên cứu các mức phí đã được chào trước đó, cần có dữ liệu mempool đã lưu trữ (loại thứ ba)
- **F19** (major, segment 52): “các hệ thống mà chúng tôi chạy dữ liệu trên đó” is a calque that obscures what is outside the note’s scope: the systems used to process the data.  
  Proposed fix: và không mô tả các hệ thống chúng tôi dùng để xử lý dữ liệu.

## Could not verify

Nothing listed.
