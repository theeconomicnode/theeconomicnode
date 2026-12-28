# Translation review: /vi/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `70501ca0824bb3f43cf6d9507d65cdb2e7f33af4fe0fe662eb44b489fe5bc2f8`; 8339 tokens in, 4376 out; about $0.03.

## Verdict

Only after the fixes below. The description omits part of the page’s purpose, and the account of the coin-size study changes the scope of two claims.

## Findings

- **F1** (major, segment 2): The description ends at “nhận định hẹp hơn,” omitting “and why they matter.” It also drops “our,” making the description sound as though it applies to Bitcoin research generally.  
  Proposed fix: Cách các nghiên cứu về Bitcoin của chúng tôi xử lý những dự đoán không đứng vững hoặc chỉ đứng vững ở dạng hẹp hơn: các quy tắc ra quyết định cố định, việc công bố kết quả rỗng (null) và các nhận định hẹp hơn, cũng như lý do những điều này quan trọng.
- **F2** (critical, segment 17): “Tăng dần qua cả tám nhóm” states a trend across the bands. The English says turnover rose with coin size “in every one of eight size bands.” The translation should retain that wording rather than resolve it as an across-band trend only.  
  Proposed fix: Tốc độ luân chuyển tăng theo lượng BTC trong mỗi coin ở cả tám nhóm kích cỡ, từ khoảng 1,1 lần mỗi năm ở nhóm nhỏ nhất đến khoảng 45 lần mỗi năm ở nhóm lớn nhất.
- **F3** (critical, segment 18): “Chênh lệch về tốc độ luân chuyển” makes both follow-up findings explicitly about turnover. The English says only “the size gap,” after discussing both turnover and age at spending.  
  Proposed fix: liệu chênh lệch theo lượng BTC trong mỗi coin có còn tồn tại khi giữ cố định cơ cấu các loại giao dịch hay không (có, dù chênh lệch giảm), và chênh lệch đó có thay đổi theo thời gian hay không (đã thu hẹp mạnh kể từ năm 2023)?
- **F4** (major, segment 25): “Các mức quy mô” can be read as different sample sizes or scales of analysis, rather than different size categories used to slice the data.  
  Proposed fix: Sau một phép kiểm định không đạt, chúng tôi không tiếp tục thử các năm, các nhóm kích cỡ hoặc các tập con khác cho đến khi tìm được một trường hợp đạt tiêu chí.

## Could not verify

- Segment 17: The English does not establish whether the authors intended a claim about the trend within each band in addition to the trend across bands.
- Segment 18: The material does not establish whether “the size gap” refers to turnover alone or also to age at spending.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The main issue is that the translation describes rounding as an action rather than reporting how often the recorded amounts were round under each definition.

- **F5** (major, segment 6): In “và nó vẫn còn trên trang,” “nó” could refer to the study rather than the failed prediction. The English says the failed prediction is still reported on the study page.  
  Proposed fix: Nghiên cứu đã báo cáo dự đoán không đứng vững đó, và dự đoán này vẫn được nêu trên trang nghiên cứu.
- **F6** (major, segment 18): “Các coin lớn” introduces “coin” without a gloss at its first occurrence in the supplied text. A reader unfamiliar with Bitcoin may read it as a whole bitcoin rather than a separate piece containing any amount of bitcoin.  
  Proposed fix: If “coin” has not already been glossed earlier on the page, use this opening sentence: Nghiên cứu của chúng tôi về coin (từng phần bitcoin riêng biệt), <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [Trên Bitcoin, các coin lớn di chuyển nhanh hơn, nhưng khoảng cách đã thu hẹp], bắt đầu từ một ý tưởng quen thuộc về tiền mặt: tờ tiền mệnh giá nhỏ được trao tay thường xuyên còn tờ tiền mệnh giá lớn nằm trong ngăn kéo.
- **F7** (critical, segment 22): “Làm tròn theo đô la dẫn đầu” and “làm tròn theo bitcoin vẫn dẫn đầu” describe rounding operations. The study compared how common already-round recorded amounts were. “Một thước đo bitcoin mịn hơn” also fails to make clear that the second definition uses smaller steps.  
  Proposed fix: Trong số các đầu ra (output) có số tiền nhỏ vào năm 2025, số tiền tròn theo đô la phổ biến hơn số tiền là bội số chính xác của 10.000 sats (một sat là một phần trăm triệu bitcoin). Nếu dùng bội số của 1.000 sats làm thước đo độ tròn theo bitcoin với bước nhỏ hơn, số tiền tròn theo bitcoin vẫn phổ biến hơn số tiền tròn theo đô la.
- **F8** (major, segment 34): “Dự đoán đầu tiên cho kết quả ngược lại” makes the prediction sound as if it produced the result and leaves the comparison unclear. The test result went in the opposite direction to the first prediction.  
  Proposed fix: Đó là nghiên cứu mà kết quả kiểm định đi ngược lại dự đoán đầu tiên.
