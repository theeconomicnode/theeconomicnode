# Translation review: /vi/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `548588c121d12bf739ccda9ed51edcf9a9593139a5b6ad184d8a6582c68ddedb`; 8497 tokens in, 5141 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to keep the limits specific to the node, preserve the distinction between inputs and outputs, and identify the dollar-based grouping as a grouping by monetary amount.

## Findings

- **F1** (major, segment 1): “Hồ sơ riêng của Bitcoin” can suggest private records. “Bitcoin's own records” means the records kept by Bitcoin itself, not records that are private.  
  Proposed fix: Các bản ghi của chính Bitcoin có thể và không thể cho chúng ta biết điều gì
- **F2** (critical, segment 2): “điều gì không bao giờ thấy được” reads as a general impossibility rather than a limit on what the node can observe. “các nghiên cứu” also loses “our,” and “Full node Bitcoin” does not use the glossary term.  
  Proposed fix: Một nút đầy đủ (full node) của Bitcoin ghi lại chính xác những gì, những gì chỉ có thể suy ra, những gì nút đó không bao giờ quan sát được, và cách các nghiên cứu của chúng tôi gắn nhãn từng loại bằng chứng.
- **F3** (major, segment 4): “Hồ sơ riêng của Bitcoin” can suggest private records rather than the records kept by Bitcoin itself.  
  Proposed fix: Các bản ghi của chính Bitcoin có thể và không thể cho chúng ta biết điều gì
- **F4** (critical, segment 17): “những mức phí chào giá của các giao dịch đã bị thay thế hoặc chưa bao giờ được xác nhận” applies the qualifiers to the transactions. The English applies them to the fee bids themselves, which are the items identified as missing from the blockchain.  
  Proposed fix: Các hàng đợi trước đây và những mức phí đề xuất đã bị thay thế hoặc chưa bao giờ được xác nhận không có trong chuỗi khối.
- **F5** (major, segment 20): “gộp nhiều đầu vào thành một” reads as merging several inputs into a single input. The English refers to consolidating coins, without specifying a count.  
  Proposed fix: Replace “gộp nhiều đầu vào thành một” with “hợp nhất coin”.
- **F6** (major, segment 21): “do cùng một bên kiểm soát” specifies a single controlling party. The English says only that the coins are probably controlled together.  
  Proposed fix: Replace “những coin nhiều khả năng do cùng một bên kiểm soát” with “những coin nhiều khả năng được kiểm soát chung”.
- **F7** (critical, segment 22): “Thời gian ai đó nắm giữ bitcoin thì khác với độ tuổi này” can be read as saying the two durations always differ. The English distinguishes what they measure, not whether their values can coincide.  
  Proposed fix: Độ tuổi này không đồng nghĩa với thời gian một người đã nắm giữ bitcoin:
- **F8** (major, segment 26): “Bài viết về mỗi nghiên cứu” suggests a separate article about each study, shifting the disclosure rule to a publication the English does not introduce.  
  Proposed fix: Replace “Bài viết về mỗi nghiên cứu” with “Bài viết”.
- **F9** (critical, segment 33): “nhóm kích thước theo đô la” does not clearly identify the table's grouping variable. The classes are ranges of monetary amounts in dollars, not groups based on transaction size.  
  Proposed fix: Replace “nhóm kích thước theo đô la” with “nhóm theo khoảng số tiền tính bằng đô la”.
- **F10** (major, segment 48): “Hồ sơ riêng của Bitcoin” in the bracketed title can suggest private records rather than the records kept by Bitcoin itself.  
  Proposed fix: [Các bản ghi của chính Bitcoin có thể và không thể cho chúng ta biết điều gì]

## Could not verify

- Segment 35: In “the machine it runs on,” the English does not unambiguously identify whether “it” refers to the full node or the data-extraction process. The translation chooses the latter.
