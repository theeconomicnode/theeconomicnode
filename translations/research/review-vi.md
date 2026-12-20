# Translation review: /vi/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `d84c320a38be962fa42172dc29a8054d9efbd7b71fbb81d574dd9a7f5c87b37e`; 9785 tokens in, 2805 out; about $0.02.

## Verdict

Only after the fixes below. The main publication rules are preserved, but the standalone description should clearly scope all four topics to Bitcoin, and several phrases obscure what gets listed and when the protocols were fixed.

## Findings

- **F1** (major, segment 2): In “cấu trúc tiền tệ của Bitcoin, hành vi kinh tế, chi phí giao dịch và thay đổi trong cách sử dụng,” only the first topic is explicitly tied to Bitcoin. In a standalone description, a reader can take the remaining topics as general rather than as aspects of Bitcoin.  
  Proposed fix: Xem các nghiên cứu thực nghiệm về Bitcoin: cấu trúc tiền tệ, hành vi kinh tế, chi phí giao dịch và những thay đổi trong cách Bitcoin được sử dụng. Các nghiên cứu có kèm phát hiện, dữ liệu và mã.
- **F2** (major, segment 4): In “Những kết quả không tìm thấy gì, hoặc ít hơn chúng tôi mong đợi,” the elliptical “ít hơn” can read as fewer results than expected, rather than results that showed less than expected.  
  Proposed fix: Những kết quả không cho thấy gì hoặc cho thấy ít hơn chúng tôi dự kiến cũng được liệt kê.
- **F3** (major, segment 6): “Chỉ mục có thẩm quyền” sounds as though the index has been granted authority. The English identifies the register as the definitive place to look up the project's publications.  
  Proposed fix: Sổ đăng ký này là danh mục tra cứu chính thức cho toàn bộ nội dung chúng tôi công bố.
- **F4** (major, segment 8): “Trước khi chạy” leaves unstated what was run, obscuring that the protocol was fixed before the tests were carried out.  
  Proposed fix: Các phát hiện từ chính công việc thực nghiệm của chúng tôi, được kiểm định theo một giao thức đã được ấn định trước đợt kiểm định.
- **F5** (major, segment 21): “Trước lần chạy” does not clearly identify the event that the Bitcoin timestamp must precede. The timing condition refers to the study's tests.  
  Proposed fix: Các kiểm định và quy tắc đạt/không đạt, cùng bằng chứng về thời điểm các kiểm định và quy tắc đó được ấn định: nếu có dấu thời gian trên Bitcoin được tạo trước đợt kiểm định thì dùng dấu thời gian đó; nếu không thì dùng bản ghi nội bộ của chúng tôi. Nghiên cứu nêu rõ loại bằng chứng được dùng.
- **F6** (major, segment 29): “Dấu vân tay” does not make clear that the public ledger lists a digital identifier for each protocol. “Trước hay sau lần chạy” also leaves readers to infer that the recorded timing is relative to the tests.  
  Proposed fix: Sổ cái công khai về các giao thức của chúng tôi liệt kê mã nhận dạng (dấu vân tay số) của từng giao thức đã được chúng tôi đóng băng, kèm ngày tháng thực tế và thông tin cho biết dấu thời gian trên Bitcoin của giao thức đó được tạo trước hay sau đợt kiểm định.

## Could not verify

Nothing listed.
