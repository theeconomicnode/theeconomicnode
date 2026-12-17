# Translation review: /vi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `bbae77eb70ec38fa0566e93226a5928e9644ef8a973c3ac16858d769f4ec838a`; 9584 tokens in, 3511 out; about $0.03.

## Verdict

Only after the fixes below. The Vietnamese needs to clarify what is recorded and timestamped, preserve the scope of the warning about selective publication, and avoid narrowing or adding to the English elsewhere.

## Findings

- **F1** (major, segment 1): “đóng dấu thời gian kiểm định” can be read as recording when a test took place, rather than applying a timestamp to the tests themselves. The title also omits “we” and “our.”  
  Proposed fix: Vì sao chúng tôi đóng dấu thời gian cho các kiểm định của mình trước khi xem kết quả
- **F2** (major, segment 2): “ghi kiểm định mỗi nghiên cứu” does not clearly say that the tests for each study are written down. “đóng dấu thời gian chúng” likewise obscures what is timestamped, and “nó” has no clear antecedent.  
  Proposed fix: Vì sao chúng tôi ghi rõ các kiểm định của từng nghiên cứu trước lần chạy xác nhận và đóng dấu thời gian cho các kiểm định đó trên Bitcoin, việc này chứng minh được gì và chúng tôi đã có những thiếu sót ở đâu.
- **F3** (major, segment 9): “theo số tiền của mỗi đầu ra (output)” takes “output size” to mean the monetary amount. The English does not specify whether size refers to value or another measure, such as size in bytes.  
  Proposed fix: theo độ lớn của đầu ra (output)
- **F4** (critical, segment 30): “chỉ công bố giao thức có kết quả đáp ứng tiêu chí đã đặt ra” adds a condition about meeting preset criteria. The English warning is broader: someone could timestamp several protocols and release only the one that worked, without specifying what counted as success.  
  Proposed fix: Ai đó có thể đóng dấu thời gian cho nhiều giao thức và chỉ công bố giao thức cho kết quả mong muốn.
- **F5** (major, segment 34): “chưa làm được” suggests something the authors have not managed to do. “What we haven't” says only that it has not been done, not that an attempt failed or that the authors were unable to do it.  
  Proposed fix: Những gì chúng tôi đã làm và chưa làm cho đến nay
- **F6** (major, segment 39): “Những đồng bitcoin nhỏ” reads as coins that are small in physical size rather than coins holding a small amount of bitcoin.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Small bitcoin coins are spent more often</a> [Những đồng bitcoin có giá trị nhỏ được chi tiêu thường xuyên hơn]

## Could not verify

- The two OpenTimestamps commands described in segments 24–25 were not included in the supplied material.
- The supplied material does not establish whether “how our methods work” in segment 37 is the linked page’s formal title or descriptive link text.
