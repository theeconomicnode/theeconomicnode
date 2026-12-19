# Translation review: /vi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `99b20ca96581eaa44f4ef5bf980cb874760a7dce781d0ca695691c0efa7fd89b`; 9604 tokens in, 4632 out; about $0.03.

## Verdict

Only after the fixes below. The translation blurs the reported decline in bitcoin rounding, weakens the distinction between a guide and a result-bearing publication, and changes several citation instructions.

## Findings

- **F1** (major, segment 2): "phát hiện đánh số" does not make clear that the guide shows how to cite one numbered finding on its own, as distinct from citing the study or its data.  
  Proposed fix: Cách trích dẫn nghiên cứu đó, dữ liệu của nghiên cứu hoặc một phát hiện được đánh số
- **F2** (critical, segment 7): "không gắn nhãn loại kết quả nào" says that no result-type label is displayed. The English says the guide has no result type, not merely that it is unlabeled.  
  Proposed fix: Ghi chú này không báo cáo kết quả nào, không có loại kết quả và không được tính là một nghiên cứu.
- **F3** (major, segment 8): "Hãy tải tệp <b>RIS</b> từ cùng chỗ đó" omits "instead," so the download reads as an additional step rather than an alternative to copying and pasting the citation.  
  Proposed fix: Bạn dùng Zotero, Mendeley hoặc EndNote? Thay vì sao chép và dán trích dẫn, hãy tải tệp <b>RIS</b> ngay tại mục đó.
- **F4** (major, segment 23): "khẳng định có mức độ chắc chắn khác nhau" recasts differences in what the claims assert and how strongly they assert it as differences in certainty alone.  
  Proposed fix: Một nghiên cứu thường đưa ra nhiều nhận định với mức độ khẳng định khác nhau.
- **F5** (critical, segment 23): "các số tiền tròn tính bằng bitcoin ít xuất hiện hơn" says round amounts are less frequent without making clear that their frequency declined. It can be read as a comparison with another category rather than a decline over time.  
  Proposed fix: Trong nghiên cứu đó, sự suy giảm tần suất xuất hiện của các giá trị tròn tính bằng bitcoin là một trong các phát hiện được đánh số, có <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">liên kết riêng</a>.
- **F6** (major, segment 24): "được kiểm tra dựa trên một dự đoán và các quy tắc quyết định" describes the prediction and rules as the basis for the test, but does not say that the finding was checked against the prediction and assessed using those rules.  
  Proposed fix: Một phát hiện <b>mang tính xác nhận</b> được kiểm tra bằng cách đối chiếu với một dự đoán và áp dụng các quy tắc ra quyết định. Cả dự đoán lẫn các quy tắc này đều được xác định trước khi tiến hành phép kiểm tra xác nhận.
- **F7** (major, segment 25): "nếu bạn nêu một trạng thái" broadens the date instruction to any mention of a status. The English asks for the date when quoting the status from the source.  
  Proposed fix: nếu bạn trích dẫn trạng thái của phát hiện, hãy ghi ngày bạn đọc thông tin đó, vì trạng thái có thể đã thay đổi kể từ đó.
- **F8** (major, segment 30): "mã định danh cố định" says the identifier is fixed but does not convey that it is permanent.  
  Proposed fix: DOI là một mã định danh vĩnh viễn, vẫn hoạt động ngay cả khi địa chỉ web thay đổi.
- **F9** (major, segment 37): "lỗi về cách chúng tôi được trích dẫn được sửa như mọi lỗi khác" can refer to fixing errors in other people's citations. The English says that corrections to the project's own citation information are handled like other corrections.  
  Proposed fix: Nếu một tệp trích dẫn bị sai hoặc thiếu thông tin, <a href="/contact/">hãy cho chúng tôi biết</a>: chúng tôi xử lý các đính chính về thông tin trích dẫn theo cùng cách như các đính chính khác.

## Could not verify

- The citation examples introduced in segments 16 and 20 and the Python snippet and its output introduced in segments 26–27 were not supplied, so their contents could not be compared.
