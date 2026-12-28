# Translation review: /vi/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `576c32b2a19592699da40aca1edaf79e1e7febbc29aab74d2bbe1fba65ea8579`; 12643 tokens in, 3696 out; about $0.03.

## Verdict

Only after the fixes below. The translation must make clear that the list’s signature has to verify before a matching fingerprint can establish a file’s origin and integrity. It also needs to distinguish expected verification results from guarantees or advice.

## Findings

- **F1** (major, segment 1): “Kiểm tra một tệp có đến từ chúng tôi” can read as an instruction to inspect a file already known to come from the publisher. The standalone title should make clear that the file’s origin is what the reader checks.  
  Proposed fix: Kiểm tra xem tệp có đến từ The Economic Node hay không
- **F2** (major, segment 2): “dữ liệu, mã hoặc tệp giao thức” makes only the protocol a file. The English describes checking a file containing data, code or a protocol.  
  Proposed fix: Cách dùng khóa công khai của The Economic Node để xác minh rằng một tệp chứa dữ liệu, mã hoặc giao thức của một nghiên cứu thực sự đến từ dự án này và chưa bị thay đổi.
- **F3** (major, segment 3): “Kiểm tra một tệp có đến từ chúng tôi” does not clearly mark the file’s origin as the question to be checked.  
  Proposed fix: Kiểm tra xem tệp có đến từ The Economic Node hay không
- **F4** (major, segment 4): In “một bản sao tìm thấy ở bất kỳ đâu với chữ ký của chúng tôi”, “với chữ ký” can be read as describing the copy as found with a signature. The signature is what the reader uses to check the copy.  
  Proposed fix: Bạn có thể dùng chữ ký của chúng tôi để kiểm tra xem bản sao bạn tìm được ở bất kỳ đâu có bị thay đổi hay không.
- **F5** (major, segment 5): “trang hiệu chỉnh” suggests a page for adjustments or calibration, not a page where the publisher records corrections.  
  Proposed fix: <a href="/corrections/">trang đính chính</a>
- **F6** (critical, segment 7): “Một tệp có vân tay nằm trong danh sách được xác minh là đến từ chúng tôi” can be read as saying that a listed fingerprint alone verifies the file’s origin. The English also requires the list’s signature to verify.  
  Proposed fix: Nếu chữ ký của danh sách hợp lệ và dấu vân tay của tệp khớp với một mục trong danh sách, thì tệp đó đến từ chúng tôi và chưa bị thay đổi.
- **F7** (major, segment 7): “Chữ ký bao gồm các tệp” says the signature contains the files. The English describes what the signature covers, not what it contains.  
  Proposed fix: Chữ ký áp dụng cho các tệp, không áp dụng cho trang web nơi các tệp được đăng.
- **F8** (major, segment 9): “khóa trần” is an opaque literal rendering of “bare key”. It does not clearly distinguish the public key by itself from the version formatted for the verification command.  
  Proposed fix: Tải <a href="/allowed_signers" download>allowed_signers</a> (khóa ở định dạng mà lệnh kiểm tra bên dưới đọc được) hoặc tệp chỉ chứa khóa công khai, <a href="/signing-key.pub" download>signing-key.pub</a>. Dấu vân tay của khóa là:
- **F9** (critical, segment 15): “Nó sẽ báo” states what the command will output. “It should say” gives the expected output, not a guarantee.  
  Proposed fix: Thông báo dự kiến là <code>Good "file" signature for theeconomicnode.com</code>. Sau đó, hãy đối chiếu từng tệp với danh sách:
- **F10** (critical, segment 16): “Mọi tệp bạn đã tải xuống nên hiện <code>OK</code>” reads as a recommendation rather than the expected verification result for each downloaded file.  
  Proposed fix: Kết quả kiểm tra dự kiến cho từng tệp bạn đã tải xuống là <code>OK</code>.
- **F11** (major, segment 18): After the instruction to download the file again, “nếu vẫn thất bại” can refer to the download failing. The English asks readers to report a file that still fails verification after they download it again.  
  Proposed fix: Hãy tải lại tệp từ trang tài liệu của nghiên cứu trên trang web này. Nếu tệp tải lại vẫn không qua được bước kiểm tra, vui lòng <a href="/contact/">cho chúng tôi biết</a>.
- **F12** (major, segment 18): “trang hiệu chỉnh” makes the second announcement location sound like a settings or adjustment page rather than the publisher’s corrections page.  
  Proposed fix: <a href="/corrections/">trang đính chính</a>

## Could not verify

- The command blocks introduced after segments 14 and 15 are not included, so their preservation could not be checked.

## Minimal-diff review, 2026-12-28

Segments [15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Publish as a labelled translation only after the fix below.

- **F13** (major, segment 15): “Nó nên báo” reads like a recommendation about what the command ought to display. The English tells readers what output to expect.  
  Proposed fix: Thông báo dự kiến khi chạy lệnh là <code>Good "file" signature for theeconomicnode.com</code>. Sau đó so sánh từng tệp với danh sách:
