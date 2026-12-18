# Translation review: /vi/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `630ff0a41ff9929e0e14e4e5361fbc388df409802c037acc0b245c44c700dd47`; 8002 tokens in, 9100 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to preserve the disclosures about who reviews the research, what has been demonstrated, what readers can verify, and when clients are told about relevant interests. The founder’s investment experience also needs clarification before that sentence is finalized.

## Findings

- **F1** (major, segment 6): The first use of “full node” leaves the infrastructure term in English instead of using the glossary’s Vietnamese term with its English equivalent. The same untranslated term recurs in segments 9, 12, 13 and 18.  
  Proposed fix: Use “nút đầy đủ (full node)” at first mention and “nút đầy đủ” thereafter. In segment 12, use “một nút đầy đủ của mạng Bitcoin”.
- **F2** (major, segment 15): “Các bên rà soát AI riêng biệt” can mean separate parties that review AI. The English says separate AI systems act as the reviewers and challenge the tests.  
  Proposed fix: <b>Phương pháp có thể kiểm tra</b><span>Các kiểm định được ấn định trước lần chạy xác nhận, sau đó được các hệ thống AI riêng biệt xem xét và phản biện.</span>
- **F3** (major, segment 16): “Các lần rà soát” refers to occasions when reviews took place. What is released with each study is the content of the reviews, alongside the project’s responses.  
  Proposed fix: <b>Đầu ra mở</b><span>Mỗi nghiên cứu được phát hành cùng mã phân tích, dữ liệu tổng hợp, nội dung rà soát và phản hồi của chúng tôi.</span>
- **F4** (major, segment 17): “Các lần rà soát … đều được ghi lại” can mean that the review events are logged. The English includes the reviews themselves among the materials documented for others to examine.  
  Proposed fix: Quy trình được thiết kế để có thể kiểm tra: giao thức, mã, dữ liệu tổng hợp, nội dung rà soát và các phát hiện đều được ghi lại để người khác có thể xem xét, tái lập và mở rộng công trình.
- **F5** (critical, segment 18): “Điều đã được chứng minh” reads as what has been proved. The English distinguishes what has been shown in practice from what has merely been designed or built; it does not claim proof.  
  Proposed fix: <b>Hiện trạng.</b> Chúng tôi phân biệt rõ những gì đã được thiết kế, những gì đã được xây dựng và những gì thực tế đã cho thấy.
- **F6** (major, segment 18): “Các giao thức đóng băng” can be read as protocols for freezing something. “Frozen protocols” are protocols that have already been frozen and are now in use.  
  Proposed fix: Nút đầy đủ, hoạt động quét dữ liệu và các giao thức đã được đóng băng hiện đều đang vận hành.
- **F7** (major, segment 21): “Nguồn dữ liệu” means data sources generally. “Data feeds” are streams of supplied data, so the Vietnamese broadens the statement about what the project does not sell.  
  Proposed fix: Chúng tôi không bán bảng điều khiển hay luồng dữ liệu.
- **F8** (major, segment 24): “Do hệ thống AI của một nhà phát triển thứ hai” reads as one AI system. The disclosure explicitly refers to AI systems from a second, separate developer.  
  Proposed fix: Phần lớn công việc nghiên cứu (phân tích, viết mã, soạn thảo, tái lập và rà soát) do các hệ thống AI thực hiện; việc rà soát do các hệ thống AI của một nhà phát triển thứ hai, tách biệt với nhà phát triển thứ nhất, thực hiện.
- **F9** (major, segment 24): “Đưa ra các quyết định thiết kế được trình lên” can suggest that decisions already made are submitted for approval. The English says design questions are put to the Founder and Research Director, who makes the decisions.  
  Proposed fix: Khi được trình các vấn đề về thiết kế, Người sáng lập kiêm Giám đốc Nghiên cứu cũng là người đưa ra quyết định.
- **F10** (major, segment 24): “Những kiểm tra mà nó thực sự đã nhận được” makes the checks sound like items delivered to the study. The disclosure is about which checks were actually performed on it.  
  Proposed fix: Mỗi nghiên cứu liệt kê những bước kiểm tra thực sự đã được thực hiện đối với nghiên cứu đó.
- **F11** (major, segment 27): “Xác minh một giao thức” resolves the ambiguous “verify one” as verifying the protocol itself. The preceding sentences concern verifying a timestamp and its relation to the run, so the translation can misdirect readers about what the methods page explains.  
  Proposed fix: <a href="/methods/">Phần phương pháp của chúng tôi</a> giải thích cách thực hiện việc xác minh này.
- **F12** (critical, segment 29): “Kết quả rỗng” without the required “(null)” can be read as an empty or missing result rather than a published null result. The register lists null and inconclusive results as distinct categories.  
  Proposed fix: <b>Công bố cả kết quả rỗng (null).</b> <a href="/research/">Sổ đăng ký nghiên cứu</a> liệt kê mọi kết quả, kể cả kết quả rỗng (null), kết quả hẹp hơn và kết quả chưa kết luận được.
- **F13** (major, segment 30): “Cùng dấu vân tay” leaves the reader to guess that the fingerprints are digital identifiers of the listed materials, not biometric fingerprints.  
  Proposed fix: Replace “được liệt kê cùng dấu vân tay” with “được liệt kê kèm dấu vân tay số tương ứng”.
- **F14** (major, segment 31): In “DOI của một nghiên cứu xuất hiện trên trang của nó sau khi được nộp lưu trữ”, the unstated subject of “được nộp lưu trữ” can be read as the DOI. It is the study that is deposited and whose page then shows the DOI.  
  Proposed fix: Sau khi một nghiên cứu được nộp lưu trữ, DOI của nghiên cứu đó sẽ xuất hiện trên trang của nghiên cứu.
- **F15** (major, segment 33): “Vào các công ty Bitcoin và công nghệ” takes “Bitcoin and technology companies” to mean two kinds of companies. The English can also mean Bitcoin itself and technology companies. The choice changes the founder’s stated investment experience.  
  Proposed fix: Confirm the intended scope. If Bitcoin itself is meant, use “cùng kinh nghiệm đầu tư từ giai đoạn đầu vào Bitcoin và vào các công ty công nghệ”. If both objects are companies, use “cùng kinh nghiệm đầu tư từ giai đoạn đầu vào các công ty trong lĩnh vực Bitcoin và các công ty công nghệ”.
- **F16** (critical, segment 34): “Trước khi nhận một hợp đồng” limits the client disclosure to accepting a contract and ties its timing to contract acceptance. The English requires disclosure before an engagement, without specifying a contract.  
  Proposed fix: Lợi ích liên quan đến một nghiên cứu được công bố cho độc giả trên trang của nghiên cứu đó và được thông báo cho khách hàng trước khi bắt đầu công việc với họ.
- **F17** (major, segment 35): “Các sản phẩm tài chính, sàn giao dịch, lưu ký hay phân tích” makes “sàn giao dịch” an exchange platform rather than a category of product. In English, all four categories modify “products”.  
  Proposed fix: The Economic Node không bán những sản phẩm mà mình nghiên cứu trong các lĩnh vực tài chính, giao dịch, lưu ký hoặc phân tích.
- **F18** (major, segment 36): “Hợp đồng chuyên môn chọn lọc” restricts the professional engagements to contracts, and “buổi trình bày” makes briefings sound like generic presentations rather than a service providing concise information.  
  Proposed fix: The Economic Node cũng nhận thực hiện một số công việc chuyên môn có chọn lọc, như nghiên cứu theo đặt hàng, cung cấp thông tin tóm lược, đánh giá độc lập, tư vấn chiến lược và kinh tế, tư vấn nói chung và tư vấn nghiên cứu. Dự án hoan nghênh các đề xuất liên quan đến công việc của mình.
- **F19** (major, segment 36): “Một nguồn dữ liệu được duy trì và có tài liệu” does not clearly identify the second option as a maintained feed with documentation, as distinct from a one-off extract.  
  Proposed fix: Dự án cũng có thể cung cấp dữ liệu từ các thước đo của mình theo yêu cầu để một tổ chức sử dụng riêng: dưới dạng bản trích xuất một lần hoặc luồng dữ liệu được duy trì và có tài liệu mô tả.

## Could not verify

- Segment 27: Whether “verify one” specifically means verifying a timestamp or verifying a protocol through its proof.
- Segment 33: Whether the founder’s early-stage investment experience includes Bitcoin itself or refers only to investments in companies.
