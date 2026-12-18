# Translation review: /vi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `785c57a401a901a8bdf07950fea49cb4095026b1b303d49e4d7ffd3939610168`; 9260 tokens in, 6076 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes an exact version identifier and needs corrections to how it describes the finding, its qualifications, and the rules for confirmatory testing.

## Findings

- **F1** (major, segment 1): “Cách trích dẫn nghiên cứu của chúng tôi” omits “in your paper or article,” making the page title a general citation guide rather than identifying its intended use.  
  Proposed fix: Trích dẫn nghiên cứu của chúng tôi trong bài nghiên cứu hoặc bài viết của bạn
- **F2** (major, segment 4): The heading repeats “Cách trích dẫn nghiên cứu của chúng tôi” and likewise omits “in your paper or article.”  
  Proposed fix: Trích dẫn nghiên cứu của chúng tôi trong bài nghiên cứu hoặc bài viết của bạn
- **F3** (critical, segment 5): “Cùng các điều kiện đi kèm” presents the qualifications as conditions. The English says readers can recover the same caveats about what the study's claims support.  
  Proposed fix: cùng phiên bản, cùng các con số và cùng những lưu ý về phạm vi và mức độ chắc chắn của các kết luận
- **F4** (major, segment 9): “Vẫn được giữ lại” says earlier versions are retained, but does not say they remain available to readers.  
  Proposed fix: còn người đọc vẫn có thể truy cập các phiên bản trước, kèm ghi chú có ngày tháng nêu rõ những gì đã thay đổi và lý do
- **F5** (critical, segment 9): “Phiên bản 1,0” changes the exact version identifier “1.0.” The dot is part of the identifier, not a decimal separator to localize.  
  Proposed fix: “phiên bản 1.0”
- **F6** (critical, segment 16): “Phiên bản 1,0” again changes the exact identifier. In the same sentence, “số nghiên cứu” can mean a count of studies rather than the study number, and “một tài liệu tham khảo cũ” points to an old source rather than an existing citation to the old version.  
  Proposed fix: Khóa này chứa số hiệu nghiên cứu và mã phiên bản (1 và v10 cho phiên bản 1.0), nên phiên bản sau sẽ có khóa khác và trích dẫn cũ sẽ không âm thầm trỏ đến các con số mới.
- **F7** (major, segment 17): “Các công cụ tham khảo lưu từ trình duyệt” does not clearly identify reference-management tools that save citation information from the browser; it can read as though the tools themselves are saved.  
  Proposed fix: nên các công cụ quản lý tài liệu tham khảo có chức năng lưu thông tin trích dẫn từ trình duyệt, chẳng hạn <a href="https://www.zotero.org/download/connectors">Zotero Connector</a>, tự lấy tiêu đề, tác giả, ngày, phiên bản và số hiệu báo cáo mà không cần nhập thủ công.
- **F8** (critical, segment 22): “Mức giảm của việc làm tròn theo bitcoin” describes the size of the decline and can suggest an act of rounding. The English identifies the decline itself as the finding, without attributing it to anyone's actions.  
  Proposed fix: Trong nghiên cứu đó, sự suy giảm của hiện tượng giá trị tròn tính bằng bitcoin là phát hiện F2, tại <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a>.
- **F9** (critical, segment 23): In “một dự đoán và các quy tắc quyết định đã được xác định trước,” the advance specification can be read as applying only to the rules. The English requires both the prediction and the rules to be specified before the test is run. The label describes how the finding was tested, not whether it was confirmed.  
  Proposed fix: Một phát hiện mang nhãn <b>xác nhận</b> được kiểm tra dựa trên một dự đoán và các quy tắc ra quyết định; cả dự đoán lẫn các quy tắc đều được xác định trước khi tiến hành phép kiểm tra xác nhận.
- **F10** (critical, segment 24): “Có điều kiện” and “làm rõ điều kiện” turn qualification into a matter of formal conditions rather than limits on what the finding supports. “Lặp lại” can mean merely restating the finding, and “bị mâu thuẫn” does not clearly say later evidence runs against it.  
  Proposed fix: <b>Trạng thái</b> của một phát hiện (được bằng chứng ủng hộ, được bổ sung giới hạn, có bằng chứng trái ngược, v.v.) khác với phiên bản của nghiên cứu. […] Trạng thái là đánh giá hiện tại. Trạng thái thay đổi nếu một nghiên cứu sau tái lập được phát hiện, cho thấy cần giới hạn phạm vi hoặc mức độ khẳng định của phát hiện, hoặc đưa ra kết quả trái với phát hiện đó.
- **F11** (major, segment 30): “Bản tải dữ liệu” does not clearly identify what is archived. The English refers to the downloadable data among the study materials saved to the Internet Archive.  
  Proposed fix: Không phụ thuộc vào việc có DOI hay không, trang của mỗi nghiên cứu đã công bố, trang tài liệu nghiên cứu, dữ liệu có thể tải xuống và các tệp mã của nghiên cứu đều được lưu vào <a href="https://web.archive.org/">Internet Archive</a> sau khi công bố
- **F12** (major, segment 32): “Bỏ điều kiện đi kèm” calls the second comparison a condition rather than a qualification of the finding. “Output” also departs from the glossary, and “theo bước” leaves it unclear that the comparison is with amounts at multiples of the stated sat steps.  
  Proposed fix: <b>Bỏ phần giới hạn của kết luận.</b> Nghiên cứu cho thấy, trong số các đầu ra (output) có số tiền nhỏ, tỷ lệ có giá trị tròn tính bằng đô la cao hơn tỷ lệ có giá trị là bội số của 10.000 sat, nhưng không cao hơn tỷ lệ có giá trị là bội số của 1.000 sat. Chỉ trích dẫn nửa đầu sẽ đảo ngược một phần kết quả.
- **F13** (major, segment 33): “Chúng không phải là bình duyệt của tạp chí” can make “Chúng” refer to the studies, obscuring the distinction between adversarial review and journal peer review.  
  Proposed fix: Các lượt rà soát đó không phải là bình duyệt của tạp chí, và trích dẫn không nên ngụ ý rằng các nghiên cứu đã qua bình duyệt của tạp chí.
- **F14** (major, segment 34): “Output” replaces the fixed Vietnamese term in the heading, the description of what is counted, and the instruction about what to write. That instruction should use the same term as the Vietnamese studies.  
  Proposed fix: <b>Gọi đầu ra (output) là khoản thanh toán khi trích dẫn.</b> Các thước đo của chúng tôi đếm các đầu ra của giao dịch, bao gồm cả tiền thừa trả lại và các khoản chuyển gộp. Hãy dùng “đầu ra” hoặc “giao dịch” đúng như cách gọi trong nghiên cứu, không dùng “thanh toán” hay “người”.
- **F15** (major, segment 35): “Ghi chú này không đề cập gì” reads as saying the note covers nothing, rather than introducing the topics it does not cover.  
  Proposed fix: Những nội dung ghi chú này không đề cập
- **F16** (major, segment 36): “Các chỉnh sửa … được sửa” makes it sound as though the corrections themselves contain errors. The English says citation corrections are handled like any other correction.  
  Proposed fix: Nếu một tệp trích dẫn có lỗi hoặc thiếu thông tin, <a href="/contact/">hãy cho chúng tôi biết</a>: các đính chính liên quan đến cách trích dẫn nghiên cứu của chúng tôi được xử lý như mọi đính chính khác.
- **F17** (major, segment 49): The self-citation retains the English title but omits its required Vietnamese translation in square brackets. The publication type should use the glossary term “Ghi chú phương pháp.”  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [Trích dẫn nghiên cứu của chúng tôi trong bài nghiên cứu hoặc bài viết của bạn]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The BibTeX entries, Python example, and sample output referred to on the page were not supplied.
- The displayed label of the citation section on the Vietnamese study page was not supplied, so it was not possible to verify whether “Cite this study” matches what readers see.
