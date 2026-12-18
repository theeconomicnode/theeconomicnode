# Translation review: /vi/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bc54b0328a65f9f19fa8fa6c97d1449b193e884cfce9729ef2764fd7243a638f`; 5706 tokens in, 3127 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish held-out data from data already explored, clarify what is published, and use the fixed terms for null results and the protocol ledger.

## Findings

- **F1** (major, segment 2): “cách sử dụng thay đổi” is an awkward calque that does not clearly name the research topic: changes in how Bitcoin is used.  
  Proposed fix: Xem các nghiên cứu thực nghiệm về Bitcoin: cấu trúc tiền tệ, hành vi kinh tế, chi phí giao dịch và những thay đổi trong cách sử dụng Bitcoin, kèm theo các phát hiện, dữ liệu và mã.
- **F2** (major, segment 4): “Chỉ mục có thẩm quyền” suggests that the index exercises authority rather than that it is the definitive publication list. “Kết quả rỗng” without the glossary’s “(null)” can be mistaken for an empty result rather than a research result category.  
  Proposed fix: Danh mục chính thức liệt kê toàn bộ nội dung chúng tôi công bố, kể cả kết quả rỗng (null) và kết quả hẹp hơn.
- **F3** (major, segment 16): “dữ liệu giữ lại” can mean data that was simply retained, including data already explored. “Held-out data” means data kept separate from exploration for testing.  
  Proposed fix: <b>Câu hỏi và một câu trả lời ngắn,</b> kèm loại kết quả, cho biết kiểm định dùng dữ liệu đã được khám phá trước đó hay dữ liệu được giữ riêng và chưa dùng trong giai đoạn khám phá.
- **F4** (major, segment 18): “giao thức đóng băng của nó” can be read as a protocol for freezing something, rather than the method's protocol that has already been frozen.  
  Proposed fix: <b>Phương pháp và giao thức đi kèm (đã được đóng băng).</b>
- **F5** (major, segment 20): “Các bộ dữ liệu tổng hợp” can be read as synthetic datasets. The English specifies datasets presented at an aggregate level.  
  Proposed fix: <b>Dữ liệu và mã.</b> Các bộ dữ liệu ở cấp độ tổng hợp và mã dùng để dựng lại mọi biểu đồ và bảng.
- **F6** (major, segment 21): “Mọi lần rà soát, không chỉnh sửa” refers to occasions on which reviews took place. The disclosure is that the text of every review is published unedited.  
  Proposed fix: <b>Rà soát và phản hồi.</b> Từng bản rà soát được đăng nguyên văn, cùng câu trả lời của chúng tôi cho từng điểm.
- **F7** (major, segment 26): “nghiên cứu của chúng” awkwardly treats the questions as owners of studies rather than referring to the study that addresses each question. “Sổ ghi giao thức” replaces the fixed term “sổ cái” and can be read as a generic log.  
  Proposed fix: Các câu hỏi đang được nghiên cứu chỉ được liệt kê khi nghiên cứu tương ứng đã được công bố. Sổ cái công khai về giao thức của chúng tôi liệt kê dấu vân tay kỹ thuật số của từng giao thức mà chúng tôi đã đóng băng, kèm các ngày tháng thực tế và thông tin cho biết dấu thời gian Bitcoin của giao thức được tạo trước hay sau khi chạy kiểm định.

## Could not verify

Nothing listed.
