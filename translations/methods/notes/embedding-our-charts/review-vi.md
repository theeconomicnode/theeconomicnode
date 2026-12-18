# Translation review: /vi/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e31219f6e3c4d8e5ca6f6984c618c3151c4ea421deb13d2c2efdc5ac1f8488c5`; 8027 tokens in, 4570 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve what the chart measures, avoid strengthening the claim about tracking, and make clear what the six-inch print width applies to.

## Findings

- **F1** (major, segment 7): “Không mang loại kết quả” does not clearly distinguish the absence of a result-type label from the preceding statement that the note reports no result.  
  Proposed fix: Ghi chú không báo cáo kết quả nào, không được gán nhãn loại kết quả và không được tính là một nghiên cứu.
- **F2** (major, segment 10): “Giai đoạn của nghiên cứu” can mean a phase of the research project rather than the time period covered by the study and shown in the credit band.  
  Proposed fix: <b>Download SVG:</b> biểu đồ kèm một dải ghi nguồn ngay bên dưới, ghi tiêu đề và khoảng thời gian mà nghiên cứu bao quát, giấy phép và địa chỉ của nghiên cứu;
- **F3** (major, segment 11): “Để liên kết cùng hình ảnh đó từ trang của bạn” does not clearly say that the reader can display the same image on their own page by linking to it.  
  Proposed fix: <b>Copy image URL</b> và <b>Copy HTML embed code</b>, để hiển thị chính hình ảnh đó trên trang của bạn bằng liên kết đến ảnh;
- **F4** (major, segment 19): “Hình ảnh, liên kết đến nghiên cứu” can read as a list of separate elements. The English says the image itself links to the study.  
  Proposed fix: Đoạn mã HTML là một <code>&lt;figure&gt;</code> chuẩn: hình ảnh có liên kết đến nghiên cứu, kèm chú thích nêu phát hiện, phần ghi nguồn và giấy phép.
- **F5** (critical, segment 19): “Không theo dõi” asserts that no tracking occurs. The English says that the snippet does not require tracking.  
  Proposed fix: Đoạn mã này dùng được trên bất kỳ trang nào hoặc trong bất kỳ công cụ xuất bản nào chấp nhận HTML, mà không cần script hay cơ chế theo dõi nào.
- **F6** (critical, segment 26): In “khi in rộng sáu inch, chúng có kích thước…”, the nearest referent is the three credit lines, so the six-inch width can be read as applying to the lines rather than the whole image.  
  Proposed fix: Kết quả là ảnh 1.200 × 1.376 điểm ảnh của biểu đồ chính của nghiên cứu đó, với đầy đủ ba dòng ghi nguồn ở phía dưới; khi in ảnh với chiều rộng sáu inch, cỡ chữ của ba dòng này xấp xỉ cỡ chữ phần thân văn bản thông thường.
- **F7** (major, segment 28): “Dòng ‘điều này không cho thấy’” is an unfinished statement. The English identifies a caveat that tells readers what the finding does not show.  
  Proposed fix: Mỗi nghiên cứu còn có một thẻ phát hiện: một hình ảnh duy nhất có con số chính, một dòng nêu những điều mà phát hiện này không cho thấy và phần ghi nguồn.
- **F8** (major, segment 30): “Được phục vụ từ trang của chúng tôi” is a literal rendering of “served” that obscures the distinction between loading the image from the publisher’s site and using a downloaded copy.  
  Proposed fix: Khi bạn dùng địa chỉ ảnh để đưa ảnh lên trang của mình, ảnh được tải từ website của chúng tôi và hiển thị đúng như chúng tôi công bố.
- **F9** (critical, segment 32): “Các khoản tiền tròn theo bitcoin đang giảm” can mean that the monetary amounts themselves are getting smaller. The English refers to a decline involving amounts that are round when expressed in bitcoin, but does not specify in this sentence whether the declining measure is a count, a share, or something else.  
  Proposed fix: Biểu đồ chính của nghiên cứu cho thấy xu hướng giảm ở nhóm đầu ra (output) có số tiền là số tròn khi tính bằng bitcoin
- **F10** (major, segment 32): “Output, không phải thanh toán” leaves the measured unit in English alone instead of using the fixed Vietnamese term for transaction outputs.  
  Proposed fix: đầu ra (output), không phải thanh toán.
- **F11** (critical, segment 33): “Ghi chú này không đề cập gì” reads as “This note covers nothing.” The heading introduces specific topics that the note does not cover.  
  Proposed fix: Những nội dung ghi chú này không đề cập

## Could not verify

- The chart itself was not supplied, so the exact measure that declines in segment 32 could not be verified.
- The live interface was not supplied, so it was not possible to verify whether the English control labels in segments 9–13 match what readers see on the Vietnamese page.
