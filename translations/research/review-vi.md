# Translation review: /vi/research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4f5f8e5306a3789fc4a08c300dcd6b0f07f3ca7e3b21726c1ffe0181db134641`; 5711 tokens in, 3131 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to clarify the distinction between previously explored and held-out data, the evidence used to date a protocol, and a few phrases that could mislead Vietnamese readers.

## Findings

- **F1** (major, segment 2): “Duyệt nghiên cứu” can mean approving studies rather than browsing them. “Thay đổi trong cách sử dụng” also narrows “changing use” to changes in how Bitcoin is used.  
  Proposed fix: Xem các nghiên cứu thực nghiệm về Bitcoin: cấu trúc tiền tệ, hành vi kinh tế, chi phí giao dịch và những thay đổi trong việc sử dụng Bitcoin. Các nghiên cứu có kèm theo phát hiện, dữ liệu và mã.
- **F2** (major, segment 6): “Các phát hiện thực nghiệm gốc” can suggest raw or initial findings. The English refers to original findings from the project's own empirical work.  
  Proposed fix: Các phát hiện từ chính công việc thực nghiệm của chúng tôi, được kiểm định theo một giao thức đã được ấn định trước khi chạy kiểm định.
- **F3** (major, segment 16): “Dữ liệu giữ lại” can mean data that were simply retained. “Held-out data” means data set aside from exploration for later testing.  
  Proposed fix: <b>Câu hỏi và một câu trả lời ngắn,</b> kèm loại kết quả, cho biết kiểm định dùng dữ liệu đã được khám phá trước đó hay dữ liệu được giữ riêng, không dùng trong quá trình khám phá.
- **F4** (major, segment 18): In “dấu thời gian Bitcoin được tạo trước lần chạy nếu chúng tôi có,” the trailing condition is unclear. The fallback is triggered by the absence of a pre-run Bitcoin timestamp, not merely by the absence of any Bitcoin timestamp.  
  Proposed fix: <b>Phương pháp và giao thức đã được đóng băng của phương pháp đó.</b> Các kiểm định và quy tắc đạt/không đạt, cùng bằng chứng về thời điểm chúng được ấn định: nếu có dấu thời gian Bitcoin được tạo trước khi chạy kiểm định thì dùng dấu thời gian đó; nếu không thì dùng bản ghi nội bộ của chúng tôi. Nghiên cứu nêu rõ loại bằng chứng được dùng.
- **F5** (major, segment 23): “Khi chính ghi chú nói như vậy” leaves unclear what the note must say. The English makes inclusion conditional on the note itself stating that it includes the material.  
  Proposed fix: và chỉ kèm giao thức, dữ liệu hoặc mã nếu chính ghi chú nêu rõ là có kèm.
- **F6** (major, segment 26): “Đang được điều tra” can suggest a formal investigation or survey rather than a research question that is still being studied.  
  Proposed fix: Các câu hỏi đang được nghiên cứu sẽ không được liệt kê cho đến khi nghiên cứu tương ứng được công bố.

## Could not verify

Nothing listed.
