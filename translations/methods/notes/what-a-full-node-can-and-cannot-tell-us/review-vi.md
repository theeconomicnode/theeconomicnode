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
