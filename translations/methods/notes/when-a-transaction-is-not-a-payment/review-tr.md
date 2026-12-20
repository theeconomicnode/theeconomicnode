# Translation review: /tr/methods/notes/when-a-transaction-is-not-a-payment/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d87b07ced2558be8962e60f617a54eea2a977931c3b2f1d2b6f3dd227a3fcfa0`; 8825 tokens in, 2785 out; about $0.02.

## Verdict

Only after the fixes below. The description omits what the measurements concern, and the discussion of change outputs leaves two key measures open to being read as currency shares.

## Findings

- **F1** (major, segment 2): “Ölçümleri bozmaları” drops “Bitcoin” and does not say how the patterns distort the measures. “Çalışmalarımızın yaklaşımı” likewise leaves implicit how the studies handle those patterns.  
  Proposed fix: Zincir üzerindeki çıktılar neden ödeme değildir: para üstü, ödemelerin toplu işlenmesi, birleştirme ve kendine aktarım; bu örüntülerin Bitcoin’e ilişkin ölçümleri nasıl çarpıttığı ve çalışmalarımızda bunları nasıl ele aldığımız.
- **F2** (major, segment 29): “Dolar payını ya da bitcoin payını” can be read as the proportions held or paid in each currency. Here the two shares are proportions of outputs with amounts that are round in dollars or in bitcoin, respectively.  
  Proposed fix: Bu nedenle çalışma, para üstü dahil her çıktıyı sayar ve para üstünün, tutarı dolar cinsinden yuvarlak olan çıktıların payını ya da tutarı bitcoin cinsinden yuvarlak olan çıktıların payını değiştirebileceğini ve verilerden hangi çıktıların para üstü olduğunun anlaşılamadığını açıkça belirtir.

## Could not verify

- The annual table’s data rows and the body of the Python script were not supplied.
