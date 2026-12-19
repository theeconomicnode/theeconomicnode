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
