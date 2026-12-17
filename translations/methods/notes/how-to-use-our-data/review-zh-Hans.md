# Translation review: /zh/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e09adfb4a952bc72addfd780d1f2dab22313f97f461798685fa2d9ef4f3d2cf5`; 8305 tokens in, 2149 out; about $0.02.

## Verdict

Only after the fixes below. The translation should make clear that the table is organized by day and that the coverage limitation concerns payments made through custodial services.

## Findings

- **F1** (major, segment 10): “每日表格” can read as a table issued or updated daily. Here “daily” describes the granularity of the data, not the publication schedule.  
  Proposed fix: Replace “即每日表格” with “即按日汇总的数据表”.
- **F2** (major, segment 37): “托管支付” can be read as escrow payments. The English limitation concerns payments made through custodial services, not just payments involving escrow.  
  Proposed fix: Replace “无法观测 Lightning 支付或托管支付” with “无法观测 Lightning 支付或通过托管服务完成的支付”.

## Could not verify

- The executable examples are not included in the supplied segments, so their preservation could not be checked.
- The referenced study’s Chinese text was not supplied, so the exact heading corresponding to “What it doesn’t show” in segment 37 could not be checked.
