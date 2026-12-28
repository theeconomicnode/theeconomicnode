# Translation review: /vi/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9b64c7f8a6a973389cb11e214d0d560aebaaf4db18413f8545abab2d3758b0cb`; 15387 tokens in, 1662 out; about $0.05.

## Verdict

Only after the fixes below. The translation misstates the print-size comparison and makes the chart’s finding more specific than the supplied English supports.

## Findings

- **F1** (major, segment 29): “Chữ thường của phần nội dung” can mean lowercase letters. The English compares the size of the three credit lines with the usual type size of body text.  
  Proposed fix: khi hình được in với chiều rộng sáu inch, cỡ chữ của ba dòng ghi nguồn này gần bằng cỡ chữ thông thường của phần nội dung.
- **F2** (critical, segment 35): “Các đầu ra (output) có số tiền tròn khi tính bằng bitcoin ngày càng ít đi” says that the number of qualifying outputs fell. The English says “bitcoin-round amounts falling” without specifying whether the chart measures a count, a share, or another statistic.  
  Proposed fix: Biểu đồ chính của nghiên cứu cho thấy xu hướng giảm đối với các số tiền tròn khi tính bằng bitcoin

## Could not verify

- The exact measure plotted in segment 35 and whether the quoted caveat matches the wording in the published Vietnamese study.
- Whether the interface labels match the live controls on the Vietnamese study pages.

## Minimal-diff review, 2026-12-28

Segments [29, 35] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation changes what the chart shows and makes the print-size comparison misleading.

- **F3** (major, segment 29): “Chữ thường” normally means lowercase letters. The English compares the credit lines’ type size with ordinary body text, not with lowercase letters. Six inches is the width of the printed image.  
  Proposed fix: Kết quả là một hình ảnh 1.200 × 1.638 điểm ảnh của biểu đồ chính của nghiên cứu đó, với ba dòng ghi nguồn đầy đủ ở phía dưới; khi in ảnh ở chiều rộng sáu inch, ba dòng này có cỡ chữ xấp xỉ cỡ chữ của phần nội dung chính. Mở tệp SVG trong trình duyệt rồi in, hoặc xuất tệp từ <a href="https://inkscape.org/">Inkscape</a>, cũng được.
- **F4** (critical, segment 35): “Các số tiền tròn khi tính bằng bitcoin đang giảm” reads as though the amounts themselves are getting smaller. The chart finding is that amounts that are round in bitcoin became less common.  
  Proposed fix: Biểu đồ chính của nghiên cứu cho thấy các số tiền tròn khi tính bằng bitcoin xuất hiện ít thường xuyên hơn trong giai đoạn được thể hiện, nhưng "không kết quả nào ở đây cho thấy hàng hóa hay dịch vụ được định giá bằng đô la, hay bằng bitcoin."
