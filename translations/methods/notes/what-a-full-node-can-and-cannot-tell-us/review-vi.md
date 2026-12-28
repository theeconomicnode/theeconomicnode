# Translation review: /vi/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `73c232ec386361e9678892063e94236d2a1ef3e91d86870969432f3339c4074d`; 8494 tokens in, 3139 out; about $0.02.

## Verdict

Only after the fixes below. Restore the scope of the description, clarify the terminology for fee bids and the limits of on-chain data, and resolve the ambiguous reference to the machine in segment 35 before publication.

## Findings

- **F1** (major, segment 2): “Nút đầy đủ (full node)” omits that this is a Bitcoin node, and “cách chúng tôi gắn nhãn” omits that the labels are used specifically in the project's studies.  
  Proposed fix: Nút đầy đủ (full node) của Bitcoin ghi lại chính xác những gì, những gì chỉ có thể suy ra, những gì nút không bao giờ quan sát được và cách các nghiên cứu của chúng tôi gắn nhãn từng loại bằng chứng.
- **F2** (major, segment 17): “Mức phí chào giá” can read as a fee charged for making a bid, rather than the transaction fee offered for confirmation.  
  Proposed fix: Các hàng đợi trước đây và những mức phí giao dịch đã được đề xuất nhưng bị thay thế hoặc không bao giờ được xác nhận đều không có trong chuỗi khối.
- **F3** (major, segment 25): “Chuỗi không có giá” can be read as saying the chain itself has no price. The limitation is that the chain does not record price data.  
  Proposed fix: Chuỗi khối không ghi thông tin về giá:
- **F4** (major, segment 33): “Nhóm kích thước” suggests groups based on physical dimensions or transaction byte size. The English leaves the general size measure unspecified and then gives a dollar-amount class as its example.  
  Proposed fix: Các bản dữ liệu chúng tôi phát hành chỉ gồm dữ liệu tổng hợp: số đếm và tổng theo ngày, theo nhóm quy mô hoặc theo dạng giao dịch.
- **F5** (major, segment 35): “Chiếc máy chạy quy trình đó” makes the machine specifically the one running data extraction. The English “the machine it runs on” could instead refer to the machine running the full node.  
  Proposed fix: If “it” refers to the full node, use “và không bao giờ mô tả máy tính chạy nút đó.” If it refers to the extraction process, keep the current wording.

## Could not verify

- Segment 35: The supplied English does not establish whether the final “it” refers to the full node or the data extraction process.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 23, 24, 27, 30, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to preserve what the record cannot reveal, distinguish a set of coins from the amount of bitcoin it contains, and make clear what the reported percentages and comparisons refer to.

- **F6** (major, segment 1): “Nó không cho thấy gì?” asks what the data does not show, and can even be read as saying it shows nothing. The title asks what the data cannot show.  
  Proposed fix: Dữ liệu của chúng tôi đến từ đâu, và dữ liệu này không thể cho thấy điều gì?
- **F7** (major, segment 4): “Nó không cho thấy gì?” drops the distinction between what the data does not show and what it cannot show.  
  Proposed fix: Dữ liệu của chúng tôi đến từ đâu, và dữ liệu này không thể cho thấy điều gì?
- **F8** (critical, segment 16): “Lượng coin tồn tại,” “lượng coin dựng lại,” and “nó đạt 99,9996%” blur two different quantities: the reconstruction produces a set of individual coins, but the percentage compares the total amount of bitcoin in that set with the amount issued. It is not a percentage of the number of coins.  
  Proposed fix: Replace “Rõ nhất là lượng coin tồn tại” with “Ví dụ rõ nhất là tập hợp các coin chưa chi tiêu”. Replace the sentence beginning “Trước khi chạy bất kỳ kiểm định nào” with “Trước khi tiến hành bất kỳ kiểm định nào, nghiên cứu đã đối chiếu tổng lượng bitcoin trong tập hợp dựng lại với lượng bitcoin do giao thức phát hành. Tại khối 979.414, tổng lượng bitcoin trong tập hợp đó bằng 99,9996% lượng bitcoin đã phát hành.”
- **F9** (major, segment 16): “Đầu ra đã được chi tiêu” can be read as outputs used to pay someone, making the reconstructed set sound as if it excludes only payments. The supplied text does not show the required gloss that spending means movement, not necessarily payment.  
  Proposed fix: If the gloss is not already present, add “(tức đã được di chuyển, không nhất thiết là để trả cho ai)” at the first use of “chi tiêu” on the page. In this segment, the gloss would follow “đầu ra đã được chi tiêu”.
- **F10** (major, segment 16): “Các coin lớn” can mean major cryptocurrencies. The cited title means individual coins that contain larger amounts of bitcoin.  
  Proposed fix: [Trên mạng Bitcoin, các coin chứa nhiều bitcoin hơn di chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp]
- **F11** (critical, segment 24): “Việc ai đó đã nắm giữ bitcoin trong bao lâu thì không giống như vậy” can be read as saying that holding duration is not known with the same precision. The English makes a different point: the age of a coin and the time a person held bitcoin are not the same measure.  
  Proposed fix: Tuổi của coin không phải là thời gian một người đã nắm giữ bitcoin: coin có thể được chuyển giữa các ví của cùng một người, khiến tuổi của coin được tính lại từ đầu mà không có ai bán bitcoin.
- **F12** (critical, segment 27): “Node không thể trả lời” frames the limitation as what the software can answer, rather than what researchers can learn from its data. “Chuỗi không có giá” can also mean the chain itself has no price, rather than that it records no prices.  
  Proposed fix: Có những câu hỏi hoàn toàn không thể trả lời chỉ dựa vào dữ liệu từ nút này. Chuỗi không ghi dữ liệu về giá: để biết một số tiền khi quy đổi sang đô la có phải là số tròn hay không,
- **F13** (major, segment 30): “Sự sụt giảm của các khoản thanh toán nhỏ” can suggest that the amounts of small payments fell. The comparison is that fewer small payments appear on the chain, not that the payments are smaller.  
  Proposed fix: Khi các khoản thanh toán nhỏ chuyển ra ngoài chuỗi, nhìn vào dữ liệu trên chuỗi sẽ thấy như thể số khoản thanh toán nhỏ đã giảm.
- **F14** (major, segment 35): “Nhóm kích thước theo đô la” obscures that the grouping is by monetary value, not transaction size. The row is defined by the combination of all three grouping variables.  
  Proposed fix: có một hàng cho mỗi tổ hợp gồm ngày tính theo UTC, dạng giao dịch và nhóm theo giá trị tính bằng đô la
- **F15** (major, segment 35): “Full node riêng” switches from the established “nút đầy đủ” to an unexplained English term in the statement about who can reproduce the data.  
  Proposed fix: Bất kỳ ai có nút đầy đủ riêng đều có thể dựng lại cùng các số liệu tổng hợp đó từ cùng các khối
- **F16** (major, segment 38): “Các coin lớn” can mean major cryptocurrencies when the reading recommendation is seen on its own. The subject is individual coins containing larger amounts of bitcoin.  
  Proposed fix: [Trên mạng Bitcoin, các coin chứa nhiều bitcoin hơn di chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp]
- **F17** (major, segment 38): “Mọi lượng bitcoin chưa chi tiêu” can be read as the total amount of unspent bitcoin. The English says the study reconstructed each individual unspent amount.  
  Proposed fix: Nghiên cứu này đã dựng lại từng khoản bitcoin chưa chi tiêu từ bản ghi công khai của Bitcoin và nêu rõ những điều không thể biết được từ bản ghi này.
- **F18** (major, segment 53): The bracketed title repeats “nó không cho thấy gì?”, which does not convey what the data cannot show. The translated title in the citation should match the corrected page title.  
  Proposed fix: The Economic Node (2026). Where does our data come from, and what can&#x27;t it show? [Dữ liệu của chúng tôi đến từ đâu, và dữ liệu này không thể cho thấy điều gì?]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/what-a-full-node-can-and-cannot-tell-us/
