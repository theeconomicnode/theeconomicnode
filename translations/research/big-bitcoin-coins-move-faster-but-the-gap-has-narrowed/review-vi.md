# Translation review: /vi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `56022a8e614056db341ecb94ae6f2710541e3912e70cec2ce8e63968a5be783d`; 16482 tokens in, 8082 out; about $0.11.

Segments reviewed this round: [1, 2, 4, 24, 25, 26, 29, 57, 59, 79, 103, 113, 137, 142, 289, 291, 359, 374, 380, 425, 426, 429, 461, 470] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The Vietnamese needs to distinguish spending frequency from value turnover, identify the coin groups and periods in the comparisons, and preserve what the checks did and did not establish.

## Findings

- **F1** (major, segment 1): “Di chuyển nhiều hơn” can mean that more bitcoin moved, rather than that large coins moved more often. “Gần đây hẹp lại” does not say what narrowed, so the contrast is unclear when the title stands alone.  
  Proposed fix: 2014–25: Coin bitcoin cỡ lớn được chi tiêu (tức được di chuyển) thường xuyên hơn, nhưng chênh lệch gần đây đã thu hẹp
- **F2** (critical, segment 2): In “giảm từ khoảng 54 xuống 6,5 lần (2023–25)”, the trailing date can describe the whole decline rather than the period with the 6.5-fold ratio. The opening “có dự đoán tần suất di chuyển?” also reads as though the size itself makes a prediction.  
  Proposed fix: Trên Bitcoin, có thể dự đoán tần suất di chuyển của một coin dựa vào kích cỡ của nó không? Trong giai đoạn 2014–2025, coin cỡ lớn luân chuyển nhanh hơn nhiều, nhưng chênh lệch đã giảm từ khoảng 54 lần xuống còn 6,5 lần ở giai đoạn 2023–25.
- **F3** (major, segment 26): “Theo đường thẳng khớp với số liệu” adds a straight-line description that the alt text does not make. It can also suggest that the line was fitted directly to the turnover values, rather than to their logarithms as described in segment 103.  
  Proposed fix: Replace “theo đường thẳng khớp với số liệu của cả tám nhóm kích cỡ” with “theo ước tính dựa trên mô hình khớp với số liệu của tám nhóm kích cỡ”.
- **F4** (major, segment 29): “Theo đường thẳng khớp với số liệu” adds a straight-line description that the alt text does not make. It can also suggest that the line was fitted directly to the turnover values, rather than to their logarithms as described in segment 103.  
  Proposed fix: Replace “theo đường thẳng khớp với số liệu của cả tám nhóm kích cỡ” with “theo ước tính dựa trên mô hình khớp với số liệu của tám nhóm kích cỡ”.
- **F5** (critical, segment 57): “Tần suất chi tiêu” specifies a frequency of spends. The English leaves the metric implicit, and segment 103 identifies the comparison for this group as value turnover, not a count-based frequency.  
  Proposed fix: Với các coin từ 100 bitcoin trở lên, số liệu năm 2026 tính đến ngày 8 tháng 12 phù hợp với số liệu giai đoạn 2023–25. Số liệu của một năm chưa kết thúc không đủ để cho thấy đặc điểm quan sát được này đã duy trì theo thời gian.
- **F6** (major, segment 59): “Đã có nhiều bitcoin hơn nằm trong” describes a balance rather than a possible shift into middle-sized coins. “Mà không cần ai thay đổi” says no one needed to change their spending frequency, rather than describing a scenario in which no one's frequency changed.  
  Proposed fix: Hoặc có thể nhiều bitcoin hơn đã dồn vào các coin cỡ trung được giữ lại mà tần suất chi tiêu của mọi người vẫn không đổi.
- **F7** (major, segment 103): “Số lượng và giá trị các đầu ra được tạo và được chi tiêu theo ngày” can be read as tabulating only outputs that were both created and spent on the same day. The scan tabulates creations and spends separately.  
  Proposed fix: Từ lần quét đầy đủ thứ hai (khối 0 đến 979.414), số lượng và giá trị của các đầu ra được tạo và của các đầu ra được chi tiêu được lập bảng theo ngày và theo nhóm kích thước (b1 1.000–9.999 sats … b8 100 BTC trở lên);
- **F8** (critical, segment 103): In “phép kiểm tra sau khi chạy trên lưới theo ngày cho 47,2%”, “trên lưới theo ngày” can modify the original run. The 47.2% came from the later check performed on the daily grid.  
  Proposed fix: một phép kiểm tra trên lưới theo ngày, thực hiện sau lần chạy, cho kết quả 47,2%;
- **F9** (major, segment 289): “Các lần gửi đơn giản một input” leaves it unclear what has one input and what subset the reported ratio describes.  
  Proposed fix: Trong các giao dịch gửi đơn giản chỉ có một đầu vào trong giai đoạn 2023–2025, R = 0,78.
- **F10** (critical, segment 289): “Đơn vị phân tích là giao dịch” adds a formal claim about the statistical unit of analysis. “Transactions, not people” limits the interpretation of the check; it does not say that the coin-age calculations use transactions as their unit.  
  Proposed fix: Ở đây chúng tôi xét giao dịch, không xét con người.
- **F11** (major, segment 291): “Đã có nhiều bitcoin hơn nằm trong” describes a balance rather than a possible shift into middle-sized coins. “Mà không cần ai thay đổi” says no one needed to change their spending frequency, rather than describing a scenario in which no one's frequency changed.  
  Proposed fix: Hoặc có thể nhiều bitcoin hơn đã dồn vào các coin cỡ trung được giữ lại mà tần suất chi tiêu của mọi người vẫn không đổi.
- **F12** (critical, segment 359): “Nhóm coin lớn nhất” can point to the study's largest size band, which is already the large-coin group in the comparison. “Giant coins” are the exceptionally large subset within that group.  
  Proposed fix: Trong giai đoạn 2020–22, hơn một nửa lượng bitcoin được chi tiêu (di chuyển) từ các coin bitcoin cỡ lớn đến từ những coin có kích cỡ đặc biệt lớn.
- **F13** (critical, segment 380): “Tần suất chi tiêu tính trên lượng bitcoin có trong nhóm” can be read as the number of spends per amount of bitcoin. The 47% bound and the values 74 and 39 refer to value turnover, which uses the amount moved, not the number of spends.  
  Proposed fix: Khi đó, vòng quay tính theo lượng bitcoin của nhóm coin từ 100 BTC trở lên trong giai đoạn 2020–22 giảm nhiều nhất 47%, từ 74 xuống không thấp hơn 39.
- **F14** (major, segment 425): “Kích thước coin của Bitcoin không xếp theo cách đó” sounds like a claim about how sizes are ordered. The English says that coin sizes do not correspond to the split between payment and savings balances in the way cash denominations do.  
  Proposed fix: Trên Bitcoin, kích cỡ coin không phản ánh sự phân chia giữa số dư để thanh toán và số dư để tiết kiệm theo cách đó.
- **F15** (critical, segment 429): “Các coin lớn nhất” can be read as the study's top size band rather than the exceptional subset within it. “Mức vòng quay cao” also drops the reference to the peak whose level the study places a bound on.  
  Proposed fix: Nghiên cứu cũng xác định giới hạn về mức đóng góp của các coin có kích cỡ đặc biệt lớn vào mức vòng quay ở đỉnh 2020–22.

## Could not verify

- Whether the required first-use glosses for coin, spending, sats, coinbase and chain appear at the right points on the full page; intervening segments were not supplied.

## Minimal-diff review, 2026-12-28

Segments [98] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 98 is faithful enough to publish as part of the labelled Vietnamese translation.

None.
