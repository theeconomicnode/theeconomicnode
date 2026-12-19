# Translation review: /vi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `1da82d56329e757adf1bb461fee146fad5e5c53b0db6588b7c5d215756c1455b`; 9314 tokens in, 3006 out; about $0.02.

## Verdict

Only after the fixes below. The translation blurs the distinction between loading and downloading data, leaves a calculation step open to misreading, and changes both the certainty of an expected result and the meaning of a published statistic.

## Findings

- **F1** (major, segment 5): “chỉ cách tải dữ liệu” reads as instructions for downloading the data. The English already mentions downloading in the description; here “load it” means bringing the data into a tool for use.  
  Proposed fix: Ghi chú này chỉ cách nạp dữ liệu vào công cụ
- **F2** (major, segment 10): “Cộng các cột” can be read as adding the three columns together. The next step requires a separate total for each column across the retained rows.  
  Proposed fix: Tính tổng riêng cho từng cột <code>n</code>, <code>usd_near</code> và <code>usd_bg</code> trên các hàng đã giữ lại.
- **F3** (critical, segment 11): “Bạn sẽ được 3,9%” states that the reader will get this result, whereas “You should get 3.9%” gives the expected result.  
  Proposed fix: Kết quả dự kiến là 3,9%:
- **F4** (critical, segment 27): “2,0% tròn đến 10.000 sats” can mean that the amounts were rounded to a value or increment of 10,000 sats. The finding counts outputs whose amounts already were multiples of 10,000 sats, as defined in segment 23.  
  Proposed fix: và 2,0% có số tiền là bội số của 10.000 sats.

## Could not verify

- Segment 41: The protocol was not provided, so the exact measure meant by “dollars first lead” could not be verified.
- Segment 42: The English “from it” could refer to the table or to the study data more broadly. The Vietnamese explicitly chooses the table.
