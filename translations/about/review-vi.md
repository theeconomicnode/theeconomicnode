# Translation review: /vi/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ff5205f23210cbeda828332dfa56ab17419089dde5d4a098183a7276024f1aaf`; 15659 tokens in, 5773 out; about $0.09.

## Verdict

Only after the fixes below. The Vietnamese needs to clarify what the one-minute heading promises, which products The Economic Node does not sell, and what the methods page explains how to verify.

## Findings

- **F1** (major, segment 4): In “Ai đứng sau dự án này, trong một phút,” the time phrase can be read as saying someone is behind the project for one minute. The English promises a one-minute overview.  
  Proposed fix: Một phút tìm hiểu ai đứng sau dự án này
- **F2** (major, segment 20): In “không bán các sản phẩm tài chính, trao đổi tài sản, lưu ký hay phân tích,” the last three items can read as separate activities the project does not perform. The English lists four categories of products it investigates but does not sell.  
  Proposed fix: The Economic Node không bán các sản phẩm mình nghiên cứu thuộc những nhóm sau: sản phẩm tài chính, sản phẩm phục vụ việc trao đổi tài sản, sản phẩm lưu ký và sản phẩm phân tích.
- **F3** (major, segment 24): “Cách thực hiện việc xác minh này” says how to perform an unspecified verification. The English says the methods page explains how to verify an individual timestamp.  
  Proposed fix: <a href="/methods/">Phần phương pháp của chúng tôi</a> giải thích cách xác minh một dấu thời gian như vậy.

## Could not verify

- Segment 18: “an early-stage investor in Bitcoin and technology companies” can mean an investor in bitcoin itself and in technology companies, or an investor in Bitcoin companies and technology companies. The Vietnamese chooses the second reading; the English does not unambiguously establish which is intended.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The revised Vietnamese needs to clarify what the project does not sell, what the dated proof shows and what readers can verify, and which public record the project uses to test claims about Bitcoin.

- **F4** (major, segment 5): In “không phải một công ty bán bitcoin hay một sản phẩm giao dịch,” readers can take “một sản phẩm giao dịch” as a second thing the project is not, rather than a second thing the company sells. The latter is the more natural reading of the English.  
  Proposed fix: Đây là một dự án nghiên cứu độc lập quy mô nhỏ, không phải công ty bán bitcoin hoặc bán sản phẩm phục vụ giao dịch.
- **F5** (major, segment 24): “Bằng chứng cho biết thời điểm đó” does not say which event the proof dates. It dates the recording of the proof on Bitcoin's ledger, not the locking of the test plan or the run. “Dấu thời gian của nó” also leaves it unclear whether the timestamp belongs to the study or to its plan.  
  Proposed fix: Khi chúng tôi cũng ghi lên sổ cái công khai của Bitcoin một bằng chứng có ghi ngày về kế hoạch kiểm định (một dấu thời gian), bằng chứng đó cho biết nó được ghi lên sổ cái khi nào; <a href="/methods/timestamps/">bản ghi dấu thời gian</a> liệt kê kế hoạch kiểm định của từng nghiên cứu đã công bố và cho biết dấu thời gian của kế hoạch có trước hay sau lần chạy.
- **F6** (major, segment 24): “Cách thực hiện việc xác minh này” leaves the object of verification unstated. A reader could take it to mean verifying the study result rather than verifying a timestamp.  
  Proposed fix: <a href="/methods/">Phần phương pháp của chúng tôi</a> giải thích cách xác minh một dấu thời gian.
- **F7** (major, segment 37): “Dựa trên hồ sơ công khai của nó” can sound like relying on public documents about Bitcoin. The English says the project checks claims against Bitcoin's own public record, called “bản ghi công khai” elsewhere on this page.  
  Proposed fix: Chúng tôi đối chiếu những điều người ta nói về nền kinh tế Bitcoin với bản ghi công khai của Bitcoin để kiểm tra, và ghi nguồn dữ liệu cũng như các công trình trước đó mà chúng tôi sử dụng.
