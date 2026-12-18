# Translation review: /vi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a510c80ebe4f988ceb25c29d5186a26473fc1bd5e595df4dbfdcfa039d9e1131`; 9298 tokens in, 5457 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes the exact version identifier in two places and obscures distinctions the guide asks readers to preserve when citing findings: what declined, whether a finding was tested or confirmed, and what it means for a later study to qualify a finding.

## Findings

- **F1** (major, segment 2): “liên kết phát hiện” does not clearly say that the links lead to individual findings.  
  Proposed fix: Cách trích dẫn nghiên cứu đó, dữ liệu của nghiên cứu hoặc một phát hiện được đánh số, với các mẫu trích dẫn có sẵn, tệp BibTeX và RIS, cùng liên kết đến các phát hiện.
- **F2** (major, segment 5): “cùng các giới hạn đi kèm” narrows “the same qualifications” to limitations. It should also cover conditions and caveats that affect how the findings are read.  
  Proposed fix: cùng phiên bản, cùng các con số và cùng những điều kiện và lưu ý đi kèm
- **F3** (major, segment 7): “không mang loại kết quả nào” can read as another way of saying the note reports no result. The English separately discloses that the note has no result-type label.  
  Proposed fix: Ghi chú không báo cáo kết quả nào, không được gán loại kết quả nào và không được tính là một nghiên cứu.
- **F4** (critical, segment 9): “phiên bản 1,0” changes the exact version identifier. The dot in “version 1.0” is part of the identifier, not a decimal separator to localize.  
  Proposed fix: "phiên bản 1.0"
- **F5** (critical, segment 16): “1 và v10 cho phiên bản 1,0” gives the wrong literal version identifier when explaining how the citation key is formed.  
  Proposed fix: (1 và v10 cho phiên bản 1.0)
- **F6** (major, segment 17): “số báo cáo” can mean the number of reports. The metadata field is the identifying number of the report being cited.  
  Proposed fix: tự lấy tiêu đề, tác giả, ngày, phiên bản và số hiệu báo cáo mà không cần gõ gì.
- **F7** (critical, segment 22): “sự giảm các số tiền tròn tính bằng bitcoin” can mean that the amounts themselves became smaller. F2 concerns round bitcoin amounts becoming less common.  
  Proposed fix: Trong nghiên cứu đó, việc các số tiền tròn tính bằng bitcoin xuất hiện ít phổ biến hơn là phát hiện F2, tại <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a>.
- **F8** (critical, segment 23): “phát hiện <b>xác nhận</b>” can be read as a finding that confirms something. “Confirmatory” labels how the finding was tested, not whether the prediction held.  
  Proposed fix: Một phát hiện <b>qua kiểm tra xác nhận</b> đã được kiểm tra đối chiếu với một dự đoán và các quy tắc ra quyết định được xác định trước khi tiến hành phép kiểm tra xác nhận.
- **F9** (critical, segment 24): “bị giới hạn phạm vi” and “giới hạn phạm vi” make “qualified” and “qualifies” mean only that the finding's scope was narrowed. A later study can also qualify a finding by adding a condition or caveat.  
  Proposed fix: Replace “bị giới hạn phạm vi” with “có thêm điều kiện hoặc lưu ý”, and replace “tái lập, giới hạn phạm vi hoặc đưa ra kết quả mâu thuẫn với phát hiện đó” with “tái lập phát hiện đó, bổ sung điều kiện hoặc lưu ý cho phát hiện đó, hoặc đưa ra kết quả mâu thuẫn với phát hiện đó”.
- **F10** (major, segment 24): “bị mâu thuẫn” can be read as saying the finding is internally inconsistent. The status means that other results contradict it.  
  Proposed fix: Replace “bị mâu thuẫn” with “có kết quả nghiên cứu khác mâu thuẫn với phát hiện đó”.
- **F11** (major, segment 32): “Bỏ phần giới hạn” can suggest dropping a separate limitations section, while “nhưng không thường hơn so với tròn theo bước” leaves the second comparison unclear. The omitted qualification is that dollar roundness is not more frequent than roundness in 1.000-sat steps.  
  Proposed fix: <b>Bỏ vế giới hạn kết luận.</b> Nghiên cứu cho thấy trong số các đầu ra (output) có giá trị nhỏ, tỷ lệ có giá trị tròn tính theo đô la cao hơn tỷ lệ có giá trị là bội số của 10.000 sat, nhưng không cao hơn tỷ lệ có giá trị là bội số của 1.000 sat. Chỉ trích nửa đầu sẽ đảo ngược một phần kết quả.
- **F12** (major, segment 49): The citation gives the original title without the required Vietnamese title in brackets, and leaves the publication type “Methods note” in English instead of using the glossary label.  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [Trích dẫn nghiên cứu của chúng tôi trong bài báo hoặc bài viết của bạn]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The example study and dataset citation entries, the five lines of Python, and their output are not included in the supplied segments.
