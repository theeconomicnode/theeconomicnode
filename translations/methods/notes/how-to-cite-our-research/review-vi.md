# Translation review: /vi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5ff349e350bfd54aa84b7cb4311d7335387932290c13dcc472d687c22967887b`; 16933 tokens in, 5417 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to distinguish quoting from citing, make the standalone description clear about what can be cited, and correct wording that could mislead readers about what the study measures or what the publisher commits to fixing.

## Findings

- **F1** (major, segment 1): “trích dẫn” collapses two distinct actions in the standalone title: quoting a study verbatim and citing it as a source.  
  Proposed fix: Làm thế nào để trích nguyên văn từ một nghiên cứu của chúng tôi hoặc dẫn nguồn nghiên cứu đó?
- **F2** (major, segment 2): “trích dẫn nghiên cứu, dữ liệu hoặc phát hiện đánh số” does not make clear on its own that readers can cite the particular study, its data, or one of its numbered findings.  
  Proposed fix: Bạn đang viết về một nghiên cứu về Bitcoin? Xem cách trích dẫn nghiên cứu đó, dữ liệu đi kèm hoặc một trong các phát hiện được đánh số của nghiên cứu, với các mẫu trích dẫn có sẵn, tệp BibTeX và RIS, cùng liên kết đến các phát hiện.
- **F3** (major, segment 4): “trích dẫn” drops the heading’s distinction between quoting verbatim and citing a source.  
  Proposed fix: Làm thế nào để trích nguyên văn từ một nghiên cứu của chúng tôi hoặc dẫn nguồn nghiên cứu đó?
- **F4** (major, segment 5): “một tham chiếu có sẵn” can read as a cross-reference or link rather than a ready-made bibliographic citation the reader can copy.  
  Proposed fix: bạn có thể sao chép một mẫu trích dẫn có sẵn trên trang nghiên cứu
- **F5** (major, segment 6): “tham chiếu có sẵn” again obscures that the example is a formatted citation, not a link or cross-reference.  
  Proposed fix: <b>Ví dụ:</b> mẫu trích dẫn có sẵn cho nghiên cứu đó bắt đầu bằng
- **F6** (major, segment 9): “cùng những điều kiện hạn chế” reads as restrictive conditions rather than the qualifications that accompany the findings and govern how readers should interpret them.  
  Proposed fix: để người đọc tìm được đúng phiên bản, đúng những con số bạn đã đọc và đầy đủ các lưu ý đi kèm về cách hiểu kết quả.
- **F7** (major, segment 25): “các số tiền tròn tính bằng bitcoin” can be read as amounts denominated in bitcoin. The relevant property is that the amounts are round when expressed in bitcoin, regardless of what they were originally priced in.  
  Proposed fix: Trong nghiên cứu đó, một trong các phát hiện được đánh số là các số tiền có giá trị tròn khi biểu thị bằng bitcoin xuất hiện ít thường xuyên hơn. Phát hiện này có <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">liên kết riêng</a>.
- **F8** (major, segment 27): “bị kết quả khác mâu thuẫn” is not idiomatic Vietnamese and obscures what the status label means: another result conflicts with the finding.  
  Proposed fix: <b>Trạng thái</b> của một phát hiện (được ủng hộ, có thêm điều kiện hoặc lưu ý, mâu thuẫn với kết quả khác, v.v.) khác với phiên bản của nghiên cứu.
- **F9** (major, segment 35): “10.000 sat” and “1.000 sat” do not use the fixed unit form “sats” and leave it unexplained at first use. The opening “các đầu ra (output) nhỏ, tỷ lệ” also leaves the group over which the proportions are calculated grammatically unclear.  
  Proposed fix: <b>Bỏ vế giới hạn kết luận.</b> Nghiên cứu cho thấy trong số các đầu ra (output) nhỏ, tỷ lệ có số tiền tròn khi tính bằng đô la cao hơn tỷ lệ có số tiền là bội số của 10.000 sats (mỗi sat là một phần trăm triệu của một bitcoin), nhưng không cao hơn tỷ lệ có số tiền là bội số của 1.000 sats. Chỉ trích dẫn nửa đầu sẽ đảo ngược một phần kết quả.
- **F10** (major, segment 37): “tiền thối” departs from the fixed term “tiền thừa,” and “các khoản chuyển gộp” can suggest that the amounts themselves were merged rather than that separate transfers were processed in a batch.  
  Proposed fix: Các thước đo của chúng tôi đếm các đầu ra của giao dịch, bao gồm tiền thừa và các khoản chuyển được xử lý theo lô.
- **F11** (critical, segment 39): “xử lý các đính chính” says the publisher handles corrections but no longer explicitly commits to fixing errors in how its publications can be cited.  
  Proposed fix: Nếu một tệp trích dẫn có lỗi hoặc thiếu thông tin, <a href="/contact/">hãy cho chúng tôi biết</a>: chúng tôi sửa lỗi về cách trích dẫn các ấn phẩm của mình như mọi lỗi khác.
- **F12** (major, segment 55): The bracketed Vietnamese title again merges “quote or cite” into “trích dẫn.” It should match the corrected page title.  
  Proposed fix: [Làm thế nào để trích nguyên văn từ một nghiên cứu của chúng tôi hoặc dẫn nguồn nghiên cứu đó?]

## Could not verify

- The exact label displayed for “Cite this study” on the localized study page was not provided, so the cross-references in segments 5, 10 and 15 could not be checked against it.

## Minimal-diff review, 2026-12-28

Segments [19, 35, 37, 39] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation needs to distinguish the study identifier from a study count, make clear which outputs the result applies to, and clarify the guidance on quoting, batched transfers, and citation corrections.

- **F13** (critical, segment 19): “Số nghiên cứu” can mean the number of studies. The 1 in the citation key is the identifier of this particular study, not a count.  
  Proposed fix: Khóa trích dẫn gồm số hiệu của nghiên cứu và mã phiên bản (1 và v15 cho phiên bản 1.5), nên phiên bản sau có khóa khác và trích dẫn cũ không tự động dẫn đến những con số mới.
- **F14** (major, segment 35): In “Nghiên cứu thấy rằng các đầu ra (output) nhỏ, tỷ lệ…”, the clause before the comma can be read as a separate claim that the outputs are small. The English limits both rate comparisons to outputs with small amounts.  
  Proposed fix: Nghiên cứu cho thấy rằng trong số các đầu ra (output) có số tiền nhỏ, tỷ lệ có giá trị tròn theo đô la cao hơn tỷ lệ có giá trị là bội số của 10.000 sats (mỗi sat là một phần trăm triệu của một bitcoin), nhưng không cao hơn tỷ lệ có giá trị là bội số của 1.000 sats.
- **F15** (major, segment 35): “Chỉ trích nửa đầu” reads as “criticizing the first half,” not “quoting only the first half.”  
  Proposed fix: Nếu chỉ trích dẫn nửa đầu, người đọc sẽ hiểu ngược một phần kết quả.
- **F16** (major, segment 37): “Các khoản chuyển gộp” can suggest that several transfers were merged into a single transfer. The English refers to outputs for separate transfers carried out together in one transaction.  
  Proposed fix: Các thước đo của chúng tôi đếm đầu ra của giao dịch, kể cả đầu ra trả lại tiền thừa và đầu ra tương ứng với các khoản chuyển được thực hiện chung trong một giao dịch.
- **F17** (major, segment 39): “Các đính chính … được sửa” says that the corrections themselves are fixed. The English says that errors in how the project can be cited are corrected like other errors.  
  Proposed fix: Nếu một tệp trích dẫn có lỗi hoặc thiếu thông tin, <a href="/contact/">hãy cho chúng tôi biết</a>: lỗi về cách trích dẫn chúng tôi được sửa như bất kỳ lỗi nào khác.

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 19 is faithful enough to publish as a labelled translation. No critical or major fixes are needed.

None.

## Minimal-diff review, 2026-12-31

Segments [19, 35, 37, 39] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 35 turns a warning about misrepresenting a result into a prediction about readers, and segment 39 blurs what the authors will correct.

- **F18** (major, segment 35): “Người đọc sẽ hiểu ngược một phần kết quả” predicts how readers will interpret the quotation. The English says that the partial quotation itself reverses part of the result.  
  Proposed fix: Việc chỉ trích dẫn nửa đầu làm đảo ngược một phần kết quả.
- **F19** (major, segment 39): “Lỗi về cách trích dẫn chúng tôi được sửa như bất kỳ lỗi nào khác” can be read as a promise to fix errors in other people's citations. The English says that corrections to the project's own citation information are handled like any other correction.  
  Proposed fix: Chúng tôi xử lý các đính chính về cách trích dẫn tài liệu của mình như mọi đính chính khác.
