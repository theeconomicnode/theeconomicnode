# Translation review: /vi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `341b1c7ddeb272148b1f271a170e00ca6629724bbe6a4de8d6ed2d34b1b3a07e`; 8467 tokens in, 6006 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to make clear what the table counts, which outputs qualify for the reported percentages, and which payments the table cannot observe. It also needs to follow the glossary for output terminology and citations of the project's own pages.

## Findings

- **F1** (major, segment 5): “chỉ cách tải dữ liệu” can mean showing how to download the data. Here “load it” means reading the data into an analysis tool.  
  Proposed fix: Ghi chú này chỉ cách đọc dữ liệu vào công cụ phân tích
- **F2** (major, segment 5): The citation of “Does anyone price in bitcoin?” omits the required Vietnamese title in brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Có ai định giá bằng bitcoin không?]
- **F3** (major, segment 9): The citation of “Does anyone price in bitcoin?” again omits the required Vietnamese title in brackets.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Có ai định giá bằng bitcoin không?]
- **F4** (major, segment 17): “output giao dịch” leaves the table's unit of observation without the fixed Vietnamese term. The table counts transaction outputs, not transactions or payments.  
  Proposed fix: Bảng đếm các đầu ra (output) của giao dịch theo từng ngày UTC
- **F5** (major, segment 18): “một output … ở đơn vị tròn lớn nhất của nó” omits the glossary term and does not make clear what determines the unit: the output amount must be an exact multiple of it.  
  Proposed fix: Các cột <code>btc_round_*</code> loại trừ nhau: mỗi đầu ra (output) chỉ được đếm một lần, ở cột ứng với đơn vị tròn lớn nhất mà số tiền của đầu ra đó là bội số của đơn vị ấy.
- **F6** (major, segment 19): “Độ tròn theo đô la” suggests a degree of roundness. The correction is to the share of amounts near round dollar figures.  
  Proposed fix: Tỷ trọng các trường hợp có số tiền gần một mức tròn tính bằng đô la được hiệu chỉnh để trừ phần do ngẫu nhiên: tỷ trọng ròng là <code>(usd_near − usd_bg / 2) / n</code>, vì có những số tiền tình cờ nằm gần một mức tròn tính bằng đô la.
- **F7** (critical, segment 22): “2,0% tròn theo 10.000 sats” can be read as amounts rounded to that increment. The 2.0% counts outputs whose observed amounts were exact multiples of 10,000 sats. “output” also lacks the fixed Vietnamese term.  
  Proposed fix: Phát hiện F1 của nghiên cứu nêu: "Trong số các đầu ra (output) nhỏ (dưới 100 $) thuộc các giao dịch đơn giản trong năm 2025, tỷ trọng tròn theo đô la là 3,9% (sau khi trừ phần do ngẫu nhiên), còn 2,0% có số tiền là bội số của 10.000 sats." Phát hiện N1 bổ sung rằng 5,6% số đầu ra trong cùng nhóm có số tiền là bội số của 1.000 sats.
- **F8** (major, segment 32): “toàn bộ phần tái tạo của nghiên cứu” reads as a reproduction section within the study. The notebook is a full reproduction of the study.  
  Proposed fix: Nếu bạn thích dùng notebook, bản tái lập đầy đủ của nghiên cứu cũng được công bố dưới dạng notebook <a href="https://jupyter.org/">Jupyter</a>, với liên kết trong README của bộ dữ liệu.
- **F9** (major, segment 32): “các lệnh nhập một dòng” can be read as commands that import one row. It is the commands themselves that fit on one line.  
  Proposed fix: README cũng có các lệnh chỉ gồm một dòng để nhập dữ liệu vào bảng tính.
- **F10** (major, segment 34): “mô hình ngược lại ở các output lớn” can be read as a different analytical model. F4 concerns a pattern observed among large outputs, and “output” lacks the fixed Vietnamese term.  
  Proposed fix: Đổi <code>size</code> thành <code>large</code> để thấy mẫu hình ngược lại ở các đầu ra (output) lớn (phát hiện F4).
- **F11** (major, segment 34): The link text “khi một giao dịch không phải là thanh toán” replaces the project's English page title rather than retaining it and adding the translation in brackets.  
  Proposed fix: <a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [khi một giao dịch không phải là một khoản thanh toán]
- **F12** (major, segment 36): “năm đô la lần đầu dẫn đầu” can be momentarily read as “five dollars” and does not make clear that the rule identifies the first year in which dollar rounding leads.  
  Proposed fix: chẳng hạn quy tắc xác định năm đầu tiên mà tỷ trọng tròn theo đô la dẫn đầu
- **F13** (critical, segment 37): “đếm các output, gồm cả tiền thừa” can read as counting outputs plus leftover funds. The table counts outputs, including change outputs.  
  Proposed fix: Bảng đếm các đầu ra (output), kể cả các đầu ra trả lại tiền thừa
- **F14** (critical, segment 37): “không thấy được các thanh toán qua Lightning hay lưu ký” leaves it unclear whether “lưu ký” refers to custody itself or to a second category of unobservable payments. The limitation covers both Lightning payments and custodial payments.  
  Proposed fix: và không quan sát được các khoản thanh toán qua Lightning hoặc qua dịch vụ lưu ký
- **F15** (major, segment 49): “Mục lục” points readers to a table of contents, but this label introduces the publication's listing in the research register.  
  Proposed fix: Danh mục
- **F16** (major, segment 52): The self-citation omits the required bracketed Vietnamese title and leaves the publication type “Methods note” in English rather than using the glossary label.  
  Proposed fix: The Economic Node (2026). Explore our data yourself, with free tools [Tự khám phá dữ liệu của chúng tôi bằng các công cụ miễn phí]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/how-to-use-our-data/

## Could not verify

- The executable examples were not supplied, so their preservation in the translation could not be checked.
