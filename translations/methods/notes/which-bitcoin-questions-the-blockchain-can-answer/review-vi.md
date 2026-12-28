# Translation review: /vi/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `ab45295953a0f36deca1951d36db352709e585f55fabf07b2912e818aeec1a52`; 10393 tokens in, 4315 out; about $0.03.

## Verdict

Only after the fixes below. The title should tell readers to check a specific question, the description should state that the note explains how to apply the framework, and the sampling example should identify which coins were present at each quarter's start.

## Findings

- **F1** (major, segment 1): “Câu hỏi về Bitcoin có trả lời được từ chuỗi khối không?” asks a general yes-or-no question instead of telling readers to check whether a particular question is answerable.  
  Proposed fix: Kiểm tra xem một câu hỏi về Bitcoin có thể được trả lời dựa trên chuỗi khối hay không
- **F2** (major, segment 2): “cách chúng tôi dùng trước khi thiết kế nghiên cứu, và áp dụng cho mọi nhận định on-chain” leaves out what is used and does not clearly say that the note explains how to apply the framework to any on-chain claim.  
  Proposed fix: Khung phân loại gồm bốn nhóm, cho biết hồ sơ công khai của Bitcoin có thể và không thể trả lời những câu hỏi nào, cách chúng tôi dùng khung này trước khi thiết kế một nghiên cứu, và cách áp dụng khung này cho bất kỳ nhận định nào dựa trên dữ liệu on-chain.
- **F3** (major, segment 4): “Câu hỏi về Bitcoin có trả lời được từ chuỗi khối không?” turns the instruction to check a particular question into a general yes-or-no question.  
  Proposed fix: Kiểm tra xem một câu hỏi về Bitcoin có thể được trả lời dựa trên chuỗi khối hay không
- **F4** (major, segment 33): “khám phá với một mẫu 1%” does not clearly identify an exploratory analysis, and “đồng coin hiện có … vào đầu mỗi quý” can be read as referring to coins that exist today rather than the stock of coins present at the start of each quarter.  
  Proposed fix: Nghiên cứu đó thực hiện phân tích thăm dò trên một mẫu 1%, rồi dựng lại toàn bộ chuỗi để đo tất cả các đồng coin từ 1.000 sats trở lên còn tồn tại vào đầu mỗi quý.
- **F5** (major, segment 58): “Nhà xuất bản” can identify The Economic Node as a publishing house rather than simply the organization that published the note.  
  Proposed fix: Đơn vị xuất bản
- **F6** (major, segment 65): The bracketed title “Câu hỏi về Bitcoin có trả lời được từ chuỗi khối không?” repeats the shift from an instruction to a general yes-or-no question.  
  Proposed fix: The Economic Node (2026). Check whether a Bitcoin question can be answered from the blockchain [Kiểm tra xem một câu hỏi về Bitcoin có thể được trả lời dựa trên chuỗi khối hay không]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 29, 30, 35, 38, 42, 55, 61, 62, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to distinguish spending frequency from the amount spent, clarify which test remains unrun and why, and preserve what the reported percentages measure.

- **F7** (major, segment 29): “Các khoản tiền” can suggest sums actually transferred rather than the numeric amounts the transaction records. “Một đồng coin” can also suggest a currency unit rather than one separate piece of bitcoin. Both distinctions matter in this paragraph.  
  Proposed fix: Use “Một giao dịch ghi lại số tiền và các điều kiện chi tiêu.” and replace “vì sao một đồng coin được chuyển đi” with “vì sao một coin được chuyển đi”.
- **F8** (major, segment 30): In “trông như thể trả lời được chúng”, “chúng” points to “giới hạn”, making it sound as though the measure answers the limitations. What it appears to answer are the questions just discussed.  
  Proposed fix: Một số giới hạn như vậy dễ bị bỏ qua vì một thước đo trên chuỗi có vẻ trả lời được những câu hỏi như vậy.
- **F9** (major, segment 30): The English study title is ambiguous on its own, but the next clause specifies frequency. “Chi tiêu nhiều hơn hay ít hơn” is readily read as a comparison of the total amount of bitcoin spent.  
  Proposed fix: Keep the English link text and use “[Bitcoin được chi tiêu với tần suất cao hơn hay thấp hơn trước đây?]” immediately after the link.
- **F10** (major, segment 30): “Vẫn nằm trong số đếm” obscures that lost coins are still included in the count. “Chuỗi không có cách nào để nhận ra chúng” also obscures the point that the data cannot distinguish lost coins from very old coins that are never spent.  
  Proposed fix: Nghiên cứu nêu thêm một hạn chế tương tự: các coin bị mất vẫn được tính và trông giống hệt các coin rất cũ không bao giờ được chi tiêu; dữ liệu trên chuỗi không cho phép phân biệt hai nhóm này.
- **F11** (major, segment 35): “Coin nhỏ” can suggest lesser-known cryptocurrencies rather than pieces containing little bitcoin, and “đã khám phá bằng một mẫu” does not clearly identify the 1% sample as the exploration step before the full reconstruction.  
  Proposed fix: Nghiên cứu nói trên về các coin chứa ít bitcoin đã dùng một mẫu 1% để thăm dò dữ liệu, rồi dựng lại toàn bộ chuỗi để đo từng coin tồn tại vào đầu mỗi quý và chứa ít nhất 1.000 sats.
- **F12** (critical, segment 35): In “một phép kiểm định về các số bitcoin tròn, thay đổi theo độ lớn của số tiền”, it is unclear whether the test or the round numbers change with the amount. The limitation concerns a test designed to scale with the size of the amount, not all tests of round bitcoin amounts.  
  Proposed fix: Replace the text after the colon with “phép kiểm định xem các số tiền tính bằng bitcoin có tròn hay không cần được điều chỉnh theo độ lớn của số tiền. Phép kiểm định đó cần dữ liệu không có trong bản trích xuất của nghiên cứu, nên phần này của câu hỏi vẫn chưa được kiểm định và phải đợi đến một lần quét sau.”
- **F13** (major, segment 38): “Những ngày bình lặng” can mean days with little trading or on-chain activity, rather than days with little price movement. “Cả hai” can also be read as referring only to the high and low, leaving out the disclosure about closing prices.  
  Proposed fix: Replace the text from “và phép kiểm tra” onward with “và phép kiểm tra đối với những ngày giá ít biến động dùng giá cao nhất và thấp nhất của từng ngày từ một sàn giao dịch. Trang nghiên cứu ghi rõ rằng cả dữ liệu giá đóng cửa lẫn dữ liệu giá cao nhất và thấp nhất trong ngày đều đến từ bên ngoài, đồng thời nêu các hạn chế của từng nguồn.”
- **F14** (critical, segment 42): “Sau khi trừ yếu tố ngẫu nhiên” can imply that randomness was removed from the measurement. The reported share is net of the proportion expected to be round by chance.  
  Proposed fix: Vào những ngày giá ít biến động nhất năm 2025, 5,5% số đầu ra nhỏ có số tiền tròn khi quy đổi sang đô la (sau khi trừ tỷ lệ dự kiến có số tiền tròn do ngẫu nhiên); vào những ngày giá biến động mạnh nhất, tỷ lệ này là 1,2%.
- **F15** (critical, segment 42): “Tỷ trọng tròn theo bitcoin” leaves out what the share is a share of and can be read as a share of the amount of bitcoin rather than a proportion of outputs. “Hoạt động khác nhau” also leaves the comparison between the two groups of days unclear.  
  Proposed fix: Một phần chênh lệch là do bỏ sót khi phát hiện, còn một phần phản ánh sự khác biệt về hoạt động giữa hai nhóm ngày, vì tỷ lệ đầu ra có số tiền tròn khi tính bằng bitcoin cũng tăng vào những ngày giá biến động mạnh.
- **F16** (major, segment 55): “Chi tiêu nhiều hơn hay ít hơn” in the translated study title can be read as referring to the total amount spent, although the following sentence makes clear that the study measures how often bitcoin is spent.  
  Proposed fix: Keep the English link text and use “[Bitcoin được chi tiêu với tần suất cao hơn hay thấp hơn trước đây?]” immediately after the link.
