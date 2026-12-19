# Translation review: /vi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `945926f25fef30195337dc1e54b438c665819f27ca79fc3b7ec732f2e25da274`; 9335 tokens in, 3400 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear what the 5.6% measures and distinguish changing a filter value from replacing a column name.

## Findings

- **F1** (major, segment 27): “5,6% là bội số của 1.000 sats” can read as saying that the percentage itself is a multiple of 1,000 sats. The English refers to the amounts of outputs in the same group.  
  Proposed fix: Một phát hiện khác bổ sung rằng 5,6% số đầu ra trong cùng nhóm có số tiền là bội số của 1.000 sats.
- **F2** (major, segment 39): “Đổi <code>size</code> thành <code>large</code>” and “Đổi <code>shape</code> thành <code>batch</code>” can be read as instructions to replace the column names. The English instructs readers to change the values used to filter those columns.  
  Proposed fix: Lọc cột <code>size</code> theo giá trị <code>large</code> để thấy mô thức ngược lại ở các đầu ra lớn (xem phát hiện về các đầu ra lớn). Lọc cột <code>shape</code> theo giá trị <code>batch</code> để xem các giao dịch gộp khác ra sao (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [khi một giao dịch không phải là thanh toán] giải thích vì sao điều đó quan trọng).

## Could not verify

- The runnable code examples are not included in the supplied segments, so their preservation could not be checked.
