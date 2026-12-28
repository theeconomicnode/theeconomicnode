# Translation review: /vi/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f171639b237ad52872351320c68250e219ad31f6fc14112c46641c1212866089`; 14503 tokens in, 3820 out; about $0.03.

## Verdict

Only after the fixes below. The Vietnamese is not yet faithful enough to publish as a labelled translation: it changes or obscures whose app is described, what is recorded, and which privacy commitments apply to the project and its service providers.

## Findings

- **F1** (major, segment 2): The standalone description says “ứng dụng YouTube,” which can mean YouTube’s own app. The English says “our YouTube app.”  
  Proposed fix: The Economic Node thu thập những thông tin gì về độc giả, người đăng ký và người gửi thư (rất ít), ai xử lý những thông tin đó và ứng dụng của The Economic Node dùng để đăng video lên YouTube sử dụng dữ liệu Google như thế nào.
- **F2** (major, segment 4): “Số lượt truy cập ẩn danh” can mean a count of visits made anonymously, rather than a count that does not identify visitors. “Các thư” also narrows the broader “messages” to letters or emails.  
  Proposed fix: Chúng tôi thu thập càng ít càng tốt: số lượt truy cập được thống kê ẩn danh, địa chỉ email của người đăng ký, bản ghi về mọi khoản thanh toán ủng hộ chúng tôi và các tin nhắn mọi người gửi cho chúng tôi.
- **F3** (critical, segment 8): After “Chúng tôi đếm lượt truy cập bằng …,” the clauses “không dùng cookie, không lưu địa chỉ IP và không xây dựng hồ sơ” read as commitments by The Economic Node. The English explicitly attributes all three to GoatCounter.  
  Proposed fix: Chúng tôi đếm lượt truy cập bằng <a href="https://www.goatcounter.com/">GoatCounter</a>. Dịch vụ này không dùng cookie, không lưu địa chỉ IP và không lập hồ sơ về khách truy cập.
- **F4** (major, segment 8): “Trang giới thiệu” normally means an About or introduction page, not the external site that referred the visitor. This misstates what GoatCounter records.  
  Proposed fix: Dịch vụ này ghi lại trang được truy cập, trang web mà khách truy cập đến từ đó và các thông tin chung như trình duyệt, kích thước màn hình, quốc gia và ngôn ngữ trình duyệt.
- **F5** (major, segment 18): “Một phản bác nghiên cứu của chúng tôi” is hard to parse and omits the fixed term “ý kiến phản bác.” “Trang phản bác” can also sound like a page where the project rebuts others, rather than a page explaining how the project handles objections to its research.  
  Proposed fix: Nếu bạn gửi email đến <a href="mailto:research@theeconomicnode.com">research@theeconomicnode.com</a>, chúng tôi chỉ dùng nội dung thư và địa chỉ email của bạn để trả lời và, nếu thư nêu ý kiến phản bác đối với nghiên cứu của chúng tôi, để xử lý ý kiến đó theo cách mô tả trên <a href="/challenge/">trang về ý kiến phản bác</a> của chúng tôi.
- **F6** (major, segment 18): “Các vấn đề được mở” reads as generic problems, not as posts created in GitHub’s Issues section. Readers may miss which submissions are public.  
  Proposed fix: Các mục được tạo trong phần Issues của <a href="https://github.com/theeconomicnode/theeconomicnode">kho GitHub</a> của chúng tôi đều công khai và chịu sự điều chỉnh của các điều khoản của GitHub.
- **F7** (critical, segment 20): “Cá nhân” drops the qualifier “private” and makes the commitment cover all individuals. “Công ty tư nhân” can mean a privately owned or private-sector business, which does not preserve the explicit contrast with “công ty đại chúng.”  
  Proposed fix: Chúng tôi không bao giờ xác định danh tính của những cá nhân không phải là người của công chúng hoặc của các công ty không đại chúng, cũng không xác định địa chỉ chưa được công bố của bất kỳ ai; các công ty đại chúng có thể được nêu tên dựa trên thông tin do chính họ công bố công khai.
- **F8** (critical, segment 24): “Không đăng nhập cho khách truy cập” can mean that the app does not log in on visitors’ behalf, leaving open whether visitors can sign in through it. The English says the app does not sign visitors in.  
  Proposed fix: Ứng dụng không có chức năng đăng nhập dành cho khách truy cập và không thu thập, lưu trữ hay chia sẻ dữ liệu về bất kỳ người dùng YouTube hay Google nào.

## Could not verify

- Segment 20: The supplied text does not establish whether “private individuals” means people who are not public figures or people acting in a private capacity. The proposed wording uses the first reading.

## Minimal-diff review, 2026-12-28

Segments [8, 20, 24] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation needs to preserve whom the research privacy policy covers and distinguish the app not signing visitors in from the app preventing them from signing in.

- **F9** (critical, segment 20): “Cá nhân riêng tư” can suggest people who are personally discreet, rather than private individuals. “Công ty tư nhân” can mean private-sector companies, a category that can include public companies. Both phrases obscure the scope of the non-identification promise and its exception.  
  Proposed fix: Chúng tôi không bao giờ xác định danh tính của những cá nhân không phải là người của công chúng hay của các công ty không đại chúng, cũng không xác định địa chỉ chưa được công bố của bất kỳ ai; các công ty đại chúng có thể được nêu tên dựa trên thông tin do chính họ công bố công khai.
- **F10** (major, segment 24): “Nó không cho khách truy cập đăng nhập” says the app does not let visitors sign in. The English says the app does not sign visitors in, not that it prevents them from doing so.  
  Proposed fix: Ứng dụng không thực hiện việc đăng nhập cho khách truy cập và không thu thập, lưu trữ hay chia sẻ dữ liệu về bất kỳ người dùng YouTube hay Google nào.
