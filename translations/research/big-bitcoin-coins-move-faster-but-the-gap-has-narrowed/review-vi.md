# Translation review: /vi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f7cd0385980ca237d825264c2ac6887e95620a8be27791723725e1f79d3d3177`; 37903 tokens in, 10947 out; about $0.09.

## Verdict

Only after the fixes below. The Vietnamese translation needs corrections to the turnover comparisons, the scope of the 2026 result, and several descriptions of what the tests and published data establish.

## Findings

- **F1** (major, segment 2): “Kích thước coin có cho biết tần suất di chuyển?” drops “bitcoin” and asks whether size tells the reader the frequency rather than whether size predicts it.  
  Proposed fix: Có thể dự đoán tần suất di chuyển của một coin bitcoin dựa vào kích thước của nó không?
- **F2** (critical, segment 20): “Nó đã sai” states that the prediction was wrong rather than saying that it did not hold on this measure. “Đó” also follows the sentence saying the opposite of what was predicted.  
  Proposed fix: Từ cách tiền mặt lưu thông, chúng tôi dự đoán các coin lớn sẽ ít luân chuyển. Chúng tôi ghi lại dự đoán này trước khi mở dữ liệu, nhưng theo thước đo này, dự đoán đó không đứng vững: coin càng lớn thì càng được chi tiêu thường xuyên.
- **F3** (critical, segment 20): “Tám nhóm xếp theo đúng thứ tự kích thước” says the groups are ordered by size but does not say that their turnover follows that order. That is the finding, not a description of how the groups were listed.  
  Proposed fix: Xét toàn bộ giai đoạn, vòng quay tăng dần theo kích thước qua cả tám nhóm: vòng quay của nhóm lớn nhất gấp khoảng 39 lần vòng quay của nhóm nhỏ nhất.
- **F4** (critical, segment 49): “Tăng thêm khoảng cùng một bội số” can be read as adding an increment. Each shade step represents roughly the same multiplicative factor.  
  Proposed fix: Mỗi bậc đậm hơn tương ứng với việc nhân vòng quay với một hệ số gần như nhau.
- **F5** (major, segment 74): “Mỗi bước trên thang đo là một phép nhân: 1, 3, 10, 30, 100” makes the listed values sound like successive multipliers. They are tick labels on a multiplicative scale.  
  Proposed fix: Thang đo là thang logarit, với các mốc 1, 3, 10, 30, 100.
- **F6** (major, segment 79): “Các coin lớn nhất” loses the distinction between the largest regular size band and the very largest coins within it, which are the subject of this chart.  
  Proposed fix: Các coin cực lớn: một đợt chi tiêu lại nhanh và dồn dập
- **F7** (major, segment 98): “Các coin từ 100 BTC trở lên là 43,7, 74,4, 16,8” predicates the numbers of the coins themselves. The numbers are the groups’ turnover in the three periods.  
  Proposed fix: Vòng quay của nhóm coin từ 100 BTC trở lên lần lượt là 43,7, 74,4 và 16,8; của nhóm coin nhỏ nhất lần lượt là 0,66, 0,65 và 1,95.
- **F8** (major, segment 108): “Các coin từ 100 BTC trở lên là 43,7, 74,4, 16,8” predicates the numbers of the coins themselves. The numbers are the groups’ turnover in the three periods.  
  Proposed fix: Vòng quay của nhóm coin từ 100 BTC trở lên lần lượt là 43,7, 74,4 và 16,8; của nhóm coin nhỏ nhất lần lượt là 0,66, 0,65 và 1,95.
- **F9** (critical, segment 133): “Xu hướng 2023–25 tiếp tục” can mean turnover continued to converge or the gap continued to narrow. The English says the 2026 result is consistent with the pattern observed in 2023–25 persisting, not with a directional trend continuing.  
  Proposed fix: Kết quả này phù hợp với khả năng đặc điểm quan sát được trong giai đoạn 2023–25 vẫn duy trì đến hết ngày 8 tháng 12 năm 2026, nhưng dữ liệu của một năm chưa trọn vẹn không đủ để kết luận rằng đặc điểm đó đã được duy trì.
- **F10** (major, segment 140): “Làm các coin nhỏ đắt hơn hoặc rẻ hơn để di chuyển” can be read as making the coins themselves more or less expensive. The hypothesis concerns the cost of moving them.  
  Proposed fix: Ở những năm khác nhau, phí có thể khiến chi phí chuyển các coin nhỏ cao hơn hoặc thấp hơn.
- **F11** (major, segment 141): “Cũng có thể như vậy” does not clearly say what the listed mechanisms might explain. “Dịch chuyển số tiền giữa các nhóm bitcoin cố định” can also suggest that existing coins change bands; the English refers to amounts falling into different bands while the thresholds in bitcoin stay fixed.  
  Proposed fix: Chênh lệch cũng có thể thu hẹp do các thiết lập mặc định của ví về cách chọn coin và xử lý tiền thừa, việc gộp nhiều khoản thanh toán vào một giao dịch, việc hợp nhất (gộp nhiều coin nhỏ thành một), hoặc biến động giá khiến số tiền giao dịch rơi vào các nhóm kích thước khác nhau dù các ngưỡng tính bằng bitcoin vẫn cố định.
- **F12** (major, segment 144): “Kích thước coin của Bitcoin không xếp theo cách đó” sounds like a statement about how coin sizes are arranged or denominated. The comparison is about how denomination or size relates to spending and holding.  
  Proposed fix: Mối liên hệ giữa kích thước coin và mức độ luân chuyển của bitcoin không giống mối liên hệ giữa mệnh giá và cách sử dụng tiền mặt.
- **F13** (critical, segment 146): “Khoảng cách kích thước” makes the reported figure sound like a difference in the sizes of coins. The figure is the gap in turnover between size bands, and it is that gap that changed by period.  
  Proposed fix: Ban đầu, chúng tôi dùng một con số duy nhất cho giai đoạn 2014 đến 2025 để báo cáo chênh lệch vòng quay giữa các nhóm kích thước. Khi xem xét từng giai đoạn, chúng tôi thấy chính mức chênh lệch này đã thay đổi. Chênh lệch rất lớn trước năm 2023 và nhỏ hơn nhiều kể từ đó.
- **F14** (critical, segment 147): “Các coin lớn nhất” can refer to the 100+ BTC band as a whole. The bound concerns the very largest subset within that band.  
  Proposed fix: Nghiên cứu cũng xác định cận trên cho mức đóng góp của các coin cực lớn vào đỉnh 2020–22.
- **F15** (critical, segment 160): “Các coin 10.000 BTC” reads as coins of exactly 10,000 BTC. The English question uses shorthand for the previously defined group of coins of 10,000 BTC or more.  
  Proposed fix: Vậy các coin từ 10.000 BTC trở lên khi đó không quan trọng sao?
- **F16** (critical, segment 163): “Số liệu tổng hợp theo ngày” can include daily averages or other aggregate statistics. The publication disclosure is narrower: only daily totals by size band are published.  
  Proposed fix: Không. Chúng tôi chỉ công bố các tổng số hằng ngày của từng nhóm kích thước. Không công bố danh tính người nắm giữ hay thông tin nhận diện bất kỳ địa chỉ hoặc giao dịch nào.
- **F17** (critical, segment 183): “Một phép kiểm tra sau khi chạy trên lưới theo ngày” can mean the original run used the daily grid. The daily grid was used for the separate check carried out after the run.  
  Proposed fix: một phép kiểm tra trên lưới theo ngày, thực hiện sau lần chạy, cho kết quả 47,2%
- **F18** (major, segment 185): “Độ dốc theo kích thước được ủng hộ” makes the result sound like support for a fitted slope. The size-gradient result concerns turnover rising with size; the fitted slope is used separately for the period comparison.  
  Proposed fix: Kết quả ủng hộ nhận định rằng vòng quay tăng theo kích thước coin;
- **F19** (major, segment 228): “H1 độ dốc theo kích thước” labels H1 as a slope test, although its listed criteria are the end-band turnover ratio and Spearman’s rank correlation.  
  Proposed fix: H1 vòng quay tăng theo kích thước coin trong giai đoạn 2014–2025: cận dưới 95% của vòng quay b8 ÷ b1 ≥ 2 và Spearman ρ ≥ 0,7
- **F20** (major, segment 241): “Quy tắc quyết định đã viết sẽ quyết định” puts the decision in the future. The written rule already governs the corrected verdicts stated here.  
  Proposed fix: Theo quy tắc quyết định đã ghi, H3 không được ủng hộ và phép kiểm tra thứ cấp vẫn chưa có kết luận.
- **F21** (major, segment 243): “Phép kiểm tra cấu trúc các khối 276.000–931.000” reads as a check of block structure. The check concerns transaction construction and covers that block range.  
  Proposed fix: phép kiểm tra cấu trúc giao dịch: các khối 276.000–931.000 (2014–2025)
- **F22** (major, segment 283): “Tỷ lệ gộp 2014–2025 của các loại giao dịch” sounds like a single pooled ratio. The standardization uses the pooled distribution across all listed transaction types.  
  Proposed fix: được chuẩn hóa theo cơ cấu các loại giao dịch trong dữ liệu gộp của giai đoạn 2014–2025
- **F23** (critical, segment 283): “Hiệu ứng có ý nghĩa được cố định từ trước” sounds as though the effect itself was fixed, or as though the protocol specifies statistical significance. The group fixed the minimum effect size it would treat as meaningful.  
  Proposed fix: Ngưỡng để coi hiệu ứng là đủ lớn được đặt trước ở hệ số 2.
- **F24** (critical, segment 298): “Các coin lớn nhất” can mean the entire 100+ BTC band. The bound applies to the very largest subset within it.  
  Proposed fix: Nghiên cứu cũng xác định cận trên cho mức đóng góp của các coin cực lớn vào đỉnh 2020–22.
- **F25** (major, segment 299): “Độ nghỉ” and “độ nghỉ trung bình” are opaque calques for Bitcoin dormancy. The passages describe a measure of how long coins remain unmoved, not a measure of pauses in network activity.  
  Proposed fix: Replace “độ nghỉ trung bình” with “thời gian trung bình coin không di chuyển” and “độ nghỉ và tuổi coin” with “thời gian coin không di chuyển và tuổi coin”.
- **F26** (major, segment 316): “Quy tắc quyết định đã viết sẽ quyết định H3” presents the H3 determination as pending. The English says the written rule governs the determination.  
  Proposed fix: kết luận về H3 căn cứ vào quy tắc quyết định đã ghi
- **F27** (major, segment 333): “Mọi chỉnh sửa” and “trang chỉnh sửa” refer to edits generally. The second sentence specifically promises a research-wide record of corrections, distinct from the revision log for all changes to this study.  
  Proposed fix: Mọi đính chính trong các nghiên cứu của chúng tôi đều được liệt kê trên <a href="/corrections/">trang đính chính</a>.
- **F28** (major, segment 341): In “các bản rà soát, được người sáng lập phê duyệt,” the approval can attach to the reviews. The English says the founder approved publication.  
  Proposed fix: Công bố lần đầu. <span class="muted">Lý do: Người sáng lập phê duyệt việc công bố sau các phép kiểm định đã đóng băng P09, P009b và P009c, các phiên khám phá, việc rà soát các công trình nghiên cứu trước đây và các bản rà soát.</span>

## Could not verify

- The rendered charts and tables were not supplied, so I could compare their captions, alternative text and labels only against the supplied English segments, not against the visuals.
- The destination pages were not supplied, so I could not verify whether the link wording in segments 172 and 173 is a formal page title subject to the glossary’s English-title-plus-bracketed-translation rule.
