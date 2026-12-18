# Translation review: /vi/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e38af661d4895e8f4002fb576fca2ea4a2fdf4d1185ae526100186a40139af7a`; 8383 tokens in, 7521 out; about $0.05.

## Verdict

Only after the fixes below. The translation changes the scope of the disclosure about evidence, loses the direction of the block timestamp limit, and leaves several technical distinctions unclear.

## Findings

- **F1** (critical, segment 1): “cho ta biết và không cho ta biết” says what the records do and do not tell us, rather than what they can and cannot tell us. “Hồ sơ của Bitcoin” also loses the emphasis on Bitcoin’s own records.  
  Proposed fix: Các bản ghi của chính Bitcoin có thể và không thể cho chúng ta biết điều gì
- **F2** (major, segment 2): “cách chúng tôi gắn nhãn” omits that the labels are applied in the studies. “Full node Bitcoin” also omits the glossary’s Vietnamese term.  
  Proposed fix: Những gì một nút đầy đủ (full node) của Bitcoin ghi lại chính xác, những gì chỉ có thể suy ra, những gì nút này không bao giờ quan sát được và cách các nghiên cứu của chúng tôi gắn nhãn từng loại bằng chứng.
- **F3** (critical, segment 4): “cho ta biết và không cho ta biết” describes what the records do and do not tell us, not what they can and cannot tell us. “Hồ sơ của Bitcoin” omits the emphasis of “own.”  
  Proposed fix: Các bản ghi của chính Bitcoin có thể và không thể cho chúng ta biết điều gì
- **F4** (major, segment 5): “một bản ghi về một nền kinh tế đầy đủ khác thường. Nó cũng hẹp khác thường” can describe the economy itself as complete and narrow. Both qualities describe the record. “full node” and “blockchain” also omit the glossary’s Vietnamese terms.  
  Proposed fix: Mỗi nghiên cứu của chúng tôi đều bắt đầu từ dữ liệu đọc từ nút đầy đủ (full node) Bitcoin của chính chúng tôi: một bản sao đầy đủ của chuỗi khối (blockchain), được kiểm tra theo các quy tắc của Bitcoin. Nhờ đó, chúng tôi có một bản ghi về một nền kinh tế với mức độ đầy đủ khác thường. Tuy nhiên, phạm vi của bản ghi này cũng hẹp khác thường. Ghi chú này trình bày những gì nút ghi lại chính xác, những gì chỉ có thể suy ra từ dữ liệu của nút và những gì nút không bao giờ quan sát được.
- **F5** (major, segment 7): “không mang loại kết quả nào” does not clearly say that the note is not assigned a result-type label, a separate point from reporting no result.  
  Proposed fix: Ghi chú này không báo cáo kết quả nào, không được gán loại kết quả nào và không được tính là một nghiên cứu.
- **F6** (major, segment 9): After “khối đầu tiên năm 2009,” “mọi giao dịch trong đó” can refer to the transactions in the first block alone. The English means every transaction in every downloaded block. “full node” also omits the Vietnamese glossary term.  
  Proposed fix: Một nút đầy đủ tải xuống mọi khối kể từ khối đầu tiên vào năm 2009 và kiểm tra mọi giao dịch trong từng khối theo các quy tắc của giao thức.
- **F7** (major, segment 10): “output” is left in English where the note first distinguishes transaction outputs from inputs. The glossary requires “đầu ra (output).”  
  Proposed fix: giao dịch chi tiêu những đầu ra (output) nào đã được tạo trước đó (đó là các đầu vào của giao dịch), tạo ra những đầu ra mới nào, và số tiền chính xác của từng đầu ra tính bằng satoshi;
- **F8** (major, segment 11): “output nào là phương tiện chứa dữ liệu chứ không phải một lượng bitcoin” does not clearly distinguish outputs that carry data from outputs that carry a bitcoin amount. It also omits the fixed Vietnamese term for output.  
  Proposed fix: loại điều kiện chi tiêu của từng đầu ra (loại script), và từ đó xác định đầu ra nào chứa dữ liệu thay vì mang một số tiền bằng bitcoin;
- **F9** (critical, segment 13): “input trừ output” can be read as subtracting the number of outputs from the number of inputs. The fee is the difference between their total amounts.  
  Proposed fix: phí của giao dịch, đơn giản là tổng số tiền của các đầu vào trừ đi tổng số tiền của các đầu ra, và kích thước của giao dịch.
- **F10** (major, segment 14): “lượng coin hiện có” suggests the current stock, while the reconstruction applies at any block. “quy mô của từng coin” leaves unclear that size here is the amount, not data size. The sentence also uses “output” instead of the fixed Vietnamese term.  
  Proposed fix: Ví dụ rõ nhất là lượng coin còn lại tại một khối bất kỳ: lấy tập hợp tất cả các đầu ra đã được tạo tính đến khối đó và loại bỏ các đầu ra đã được chi tiêu tính đến cùng khối, ta có toàn bộ tập coin chưa chi tiêu, cùng tuổi và số tiền của từng coin.
- **F11** (critical, segment 16): “không quá hai giờ so với thời gian của mạng” can imply a two-sided tolerance; the English gives a one-sided limit on how far ahead the timestamp can be. “trung vị của mười một khối” does not identify the timestamps as the values being compared, and “nhưng không chính xác” can describe the rules rather than the timestamp.  
  Proposed fix: Các quy tắc của Bitcoin giới hạn dấu thời gian này (phải muộn hơn trung vị của các dấu thời gian của mười một khối trước đó và không được đi trước thời gian của mạng quá hai giờ), nhưng không bảo đảm dấu thời gian đó chính xác.
- **F12** (major, segment 17): “mức phí đặt giá” does not clearly identify the missing records as fee bids. “blockchain” also omits the fixed Vietnamese term.  
  Proposed fix: Chuỗi khối không lưu các hàng đợi trước đây, các mức phí chào đã bị thay thế hay các mức phí chào cho những giao dịch chưa bao giờ được xác nhận.
- **F13** (major, segment 20): “Tiền thối, gộp lô” is unclear in a passage explaining what creates non-payment outputs: “tiền thối” can suggest physical change, and “gộp lô” does not tell the reader what is being batched. The passage also uses “output” instead of the fixed Vietnamese term.  
  Proposed fix: <b>Thanh toán.</b> Một đầu ra không phải là một khoản thanh toán. Việc trả lại tiền thừa, gộp nhiều khoản thanh toán vào một giao dịch, hợp nhất các đầu ra hoặc chuyển tiền giữa các ví của cùng một người đều tạo ra những đầu ra không thanh toán cho ai
- **F14** (major, segment 20): The linked title “khi một giao dịch không phải là thanh toán” replaces the English title of a cited project page. The glossary requires the English title followed by the translation in square brackets.  
  Proposed fix: (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [khi một giao dịch không phải là một khoản thanh toán]).
- **F15** (critical, segment 21): “có khả năng được kiểm soát cùng nhau” can mean that common control is merely possible. “Probably controlled together” says common control is likely, while still treating the grouping as a guess.  
  Proposed fix: Các quy tắc kinh nghiệm có thể nhóm những coin nhiều khả năng do cùng một thực thể kiểm soát
- **F16** (major, segment 22): “không phải là cùng một thứ” leaves the comparison implicit, and “làm độ tuổi của nó đặt lại” obscures the mechanism: a transfer between one person’s own wallets resets coin age without a sale.  
  Proposed fix: Tuổi của coin không đồng nhất với thời gian một người đã nắm giữ bitcoin: một coin có thể được chuyển giữa các ví của cùng một người, khiến tuổi của coin được tính lại từ đầu dù không có ai bán bitcoin.
- **F17** (major, segment 25): “một khoản tiền có tròn theo đô la” and “một số khoản tròn theo đô la” do not clearly locate roundness in the numerical amount expressed in dollars. “output” also omits the fixed Vietnamese term.  
  Proposed fix: Chuỗi không có dữ liệu về giá: để biết số tiền tính bằng đô la có phải là số tròn hay không, nghiên cứu <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Có ai định giá bằng bitcoin không?] của chúng tôi quy đổi từng đầu ra theo giá đóng cửa của ngày tương ứng, lấy từ một nguồn bên ngoài. Giá đó là một <b>bộ dữ liệu bên ngoài</b>, và nghiên cứu nêu rõ điều đó cũng như những giới hạn đi kèm: vào những ngày giá biến động mạnh, dùng giá đóng cửa hằng ngày sẽ bỏ sót một số trường hợp mà số tiền tính bằng đô la là số tròn.
- **F18** (critical, segment 26): “Ghi chú này không bao giờ trình bày” restricts the disclosure to this methods note. In context, “The article” refers to the article presenting each study: it does not present proxies or outside results as direct observations.  
  Proposed fix: Bài viết về mỗi nghiên cứu không bao giờ trình bày một biến đại diện hay một kết quả từ bên ngoài như thể đó là điều được quan sát trực tiếp.
- **F19** (major, segment 28): “nạp tiền hoặc tất toán cho chúng” can be read as deposits or account closure. The English refers to transactions that fund or settle the off-chain payments, not just deposits or the closing of accounts.  
  Proposed fix: Các khoản thanh toán qua Lightning hoặc trong các tài khoản lưu ký, chẳng hạn như tài khoản trên sàn giao dịch, chỉ có thể được thấy gián tiếp qua các giao dịch cấp vốn hoặc quyết toán những khoản thanh toán đó.
- **F20** (major, segment 31): “ước tính vòng quanh” does not convey the methodological limitation: the authors state the limits of the data rather than trying to work around them by estimating.  
  Proposed fix: Đây là những giới hạn của dữ liệu, không phải do chúng tôi chưa nỗ lực đủ, nên chúng tôi nêu rõ các giới hạn đó thay vì dùng phép ước tính để tìm cách vượt qua chúng.
- **F21** (critical, segment 33): “một dòng cho mỗi ngày UTC, dạng giao dịch và nhóm kích thước theo đô la” can be read as a row for each separate category. The unit is one row per combination of UTC day, transaction shape and dollar amount band.  
  Proposed fix: Chẳng hạn, bảng theo ngày của <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Có ai định giá bằng bitcoin không?] có một dòng cho mỗi tổ hợp gồm ngày theo UTC, dạng giao dịch và nhóm theo số tiền tính bằng đô la, và <a href="/data/does-anyone-price-in-bitcoin/v1/README.md">README</a> của bảng mô tả từng cột.
- **F22** (major, segment 33): “có full node riêng” leaves the reproduction requirement in English instead of using the fixed Vietnamese term for the kind of node needed.  
  Proposed fix: Bất kỳ ai có nút đầy đủ (full node) riêng đều có thể dựng lại cùng các số liệu tổng hợp từ cùng các khối
- **F23** (major, segment 35): “cách việc trích xuất dữ liệu của chúng tôi hoạt động” obscures the reference to the extraction process, and “chiếc máy mà nó chạy trên đó” can read as the machine the note runs on. The English is itself ambiguous between the node and the extraction process. “full node” also omits the fixed Vietnamese term.  
  Proposed fix: Ghi chú này mô tả các loại bằng chứng mà một nút đầy đủ có thể cung cấp. Ghi chú không mô tả chi tiết quy trình trích xuất dữ liệu của chúng tôi và không bao giờ mô tả máy tính chạy nút đó. Nếu “it runs on” chỉ quy trình trích xuất, dùng “máy tính chạy quy trình trích xuất đó” thay cho “máy tính chạy nút đó”.
- **F24** (critical, segment 48): The bracketed title “Hồ sơ của Bitcoin cho ta biết và không cho ta biết điều gì” repeats the loss of “own” and changes what the records can and cannot tell us into what they do and do not tell us.  
  Proposed fix: The Economic Node (2026). What Bitcoin&#x27;s own records can and can&#x27;t tell us [Các bản ghi của chính Bitcoin có thể và không thể cho chúng ta biết điều gì]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/what-a-full-node-can-and-cannot-tell-us/

## Could not verify

- Segment 35: The English does not establish whether “it” in “the machine it runs on” refers to the full node or the data extraction process.
