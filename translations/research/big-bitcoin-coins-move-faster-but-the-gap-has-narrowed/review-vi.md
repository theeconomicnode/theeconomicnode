# Translation review: /vi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `12d5eac7a8d20ea44d1c4fe77f97ae13e8590bed3f316793b720e35edc83ee95`; 40554 tokens in, 10355 out; about $0.09.

## Verdict

Only after the fixes below. The headline and description blur the distinction between faster on-chain movement and more spending, two passages make value turnover sound like a count of movements, and several standalone chart texts need clearer wording.

## Findings

- **F1** (critical, segment 1): “Coin bitcoin lớn chi tiêu nhiều hơn” makes the coins sound like spenders and replaces faster movement with more spending. It also uses “coin” without making clear that the title is comparing separate amounts of bitcoin.  
  Proposed fix: Những phần chứa nhiều bitcoin luân chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp
- **F2** (critical, segment 2): “Kích cỡ coin bitcoin” does not clearly identify size as the amount of bitcoin in each piece. “Được chi tiêu nhiều hơn” can mean a greater amount was spent, rather than faster turnover, and drops the strength of “far faster.”  
  Proposed fix: Lượng bitcoin trong mỗi phần riêng biệt có dự đoán được phần đó luân chuyển thường xuyên đến đâu không? Trong giai đoạn 2014–2025, các phần chứa nhiều bitcoin luân chuyển nhanh hơn nhiều, nhưng đến giai đoạn 2023–25, mức chênh lệch đã giảm từ khoảng 54 lần xuống còn 6,5 lần.
- **F3** (critical, segment 4): “Được chi tiêu nhiều hơn” can describe a greater amount spent; the English headline says the larger coins moved faster.  
  Proposed fix: Những phần chứa nhiều bitcoin luân chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp
- **F4** (major, segment 5): “Các mảnh riêng biệt … với kích thước bất kỳ” evokes physical fragments. This is where readers need to learn that a coin is a separate amount of bitcoin and that its size is the amount it contains.  
  Proposed fix: Bitcoin được nắm giữ thành từng phần riêng biệt, gọi là coin; mỗi phần có thể chứa một lượng bitcoin bất kỳ.
- **F5** (major, segment 54): The standalone title adds “tần suất chi tiêu,” which can be read as the frequency of spending events. The chart compares how fast the bitcoin in each size group turned over, not how often spending events occurred.  
  Proposed fix: Chênh lệch về tốc độ luân chuyển giữa các phần bitcoin lớn và nhỏ đã thu hẹp sau năm 2022
- **F6** (major, segment 78): “Xáo trộn nội bộ” suggests disruption or rearrangement rather than funds being moved internally between wallets.  
  Proposed fix: Việc các coin rất lớn di chuyển nhanh có thể giống với việc luân chuyển nội bộ mà <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> và các nguồn khác mô tả trong các ví của sàn giao dịch và đơn vị lưu ký.
- **F7** (critical, segment 79): “Ngay sau khi được tạo ra” says immediately after creation. “Quick re-spending” describes a short interval without claiming it was immediate.  
  Proposed fix: Những phần chứa nhiều bitcoin nhất: một đợt chi tiêu dồn dập không lâu sau khi các phần đó được tạo ra
- **F8** (major, segment 96): “Vòng quay của coin lớn và coin nhỏ” replaces a plain-language headline with an unexplained metric and does not identify Bitcoin for a reader seeing the title on its own.  
  Proposed fix: Tốc độ luân chuyển của các phần bitcoin lớn và nhỏ đã xích lại gần nhau
- **F9** (major, segment 98): The standalone alt text gives three sets of values using “vòng quay” without saying what that metric measures. A reader can take the values as numbers of times individual coins moved.  
  Proposed fix: Replace “biểu đồ nối các mức vòng quay theo nhóm kích thước coin qua ba thời kỳ, thang logarit” with “biểu đồ nối các mức vòng quay hằng năm (lượng bitcoin chi tiêu quy theo năm chia cho lượng nắm giữ trung bình) theo nhóm kích thước coin qua ba giai đoạn, trên thang logarit”.
- **F10** (major, segment 108): The duplicate alt text likewise leaves “vòng quay” unexplained, so the figures can be mistaken for counts of individual coin movements.  
  Proposed fix: Replace “biểu đồ nối các mức vòng quay theo nhóm kích thước coin qua ba thời kỳ, thang logarit” with “biểu đồ nối các mức vòng quay hằng năm (lượng bitcoin chi tiêu quy theo năm chia cho lượng nắm giữ trung bình) theo nhóm kích thước coin qua ba giai đoạn, trên thang logarit”.
- **F11** (major, segment 125): “Vòng quay mỗi năm” does not give a standalone reader enough information to interpret the values 43,7, 74,4, 16,8 and 18,0 as spending relative to holdings rather than counts of movements.  
  Proposed fix: Replace “về vòng quay mỗi năm của các coin từ 100 BTC trở lên” with “về vòng quay hằng năm của các coin từ 100 BTC trở lên (lượng bitcoin chi tiêu quy theo năm chia cho lượng nắm giữ trung bình)”.
- **F12** (major, segment 128): The duplicate alt text likewise does not explain that “vòng quay mỗi năm” is spending relative to holdings, not a count of movements.  
  Proposed fix: Replace “về vòng quay mỗi năm của các coin từ 100 BTC trở lên” with “về vòng quay hằng năm của các coin từ 100 BTC trở lên (lượng bitcoin chi tiêu quy theo năm chia cho lượng nắm giữ trung bình)”.
- **F13** (critical, segment 135): “Thước đo đếm mọi lần di chuyển” says the measure tallies events. Here “counts every movement” says which movements are included in the measure, not that the measure counts events instead of measuring bitcoin amounts.  
  Proposed fix: Thước đo tính cả lượng bitcoin di chuyển trong mọi trường hợp, kể cả khi chuyển giữa các ví của cùng một chủ sở hữu, trả lại tiền thừa hoặc gộp các coin.
- **F14** (major, segment 144): “Đó là về người nắm giữ” can turn a result about estimated entities into a result about people. The contrast is between the entities holding the coins and the sizes of the coins themselves.  
  Proposed fix: Kết quả đó nói về các thực thể nắm giữ coin, không phải về kích thước coin; nghiên cứu của chúng tôi xem xét Bitcoin theo kích thước coin trong suốt lịch sử của nó.
- **F15** (major, segment 152): “Một xu hướng của giai đoạn này” suggests a time trend, whereas “a pattern from one period” refers to the observed relationship between coin size and movement.  
  Proposed fix: Coin lớn di chuyển không đồng nghĩa với việc những người nắm giữ nhiều bitcoin đang chi tiêu, và mối liên hệ quan sát được giữa kích thước coin và mức độ luân chuyển trong một giai đoạn có thể không còn đúng ở giai đoạn tiếp theo.
- **F16** (major, segment 172): “Duyệt các nghiên cứu” can be read as approving the studies rather than browsing them.  
  Proposed fix: <b>Khám phá các nghiên cứu.</b> <a href="/research/">Xem các nghiên cứu và phát hiện khác trong sổ đăng ký nghiên cứu.</a>
- **F17** (critical, segment 182): “Vòng quay đếm sự di chuyển của coin” makes the value-turnover formula sound like an event count. The final sentence specifies which movements the measure includes.  
  Proposed fix: Vòng quay tính cả lượng bitcoin luân chuyển qua các lần chuyển nội bộ và các khoản trả lại tiền thừa.
- **F18** (major, segment 190): “Cho thấy cần giới hạn phạm vi của nó” restricts status changes to evidence that narrows a finding’s scope. “Qualifies” also covers evidence that adds a caveat or changes how the finding should be interpreted.  
  Proposed fix: Trạng thái chỉ thay đổi khi bằng chứng sau này tái lập phát hiện, cho thấy cần bổ sung điều kiện hoặc lưu ý khi diễn giải phát hiện, hoặc mâu thuẫn với phát hiện; báo cáo này không bao giờ được viết lại.
- **F19** (major, segment 242): “Và, cho phép kiểm tra trên lưới, đến tháng 11 năm 2026” can be read as saying the records allow a grid check. The English specifies that the grid check, unlike the main analysis, used these records through November 2026.  
  Proposed fix: Các bản ghi về nhóm coin từ 10.000 BTC trở lên bao phủ các khối 0–979.718. Phân tích sử dụng các bản ghi này đến hết năm 2025; riêng phép kiểm tra trên lưới theo ngày sử dụng chúng đến hết tháng 11 năm 2026.

## Could not verify

- Segment 241: “outside review” can mean an external review, as translated by “rà soát bên ngoài,” or a check performed outside the scope of review. The supplied text does not establish which meaning is intended.
