# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `731b03cc9dd335a6e63a75212a9ed14aa16b0836c4bc4028bc2264cf1b34656f`; 32317 tokens in, 9926 out; about $0.08.

## Verdict

Only after the fixes below. The Vietnamese needs to distinguish an easier adjustment from easier mining after the adjustment, identify what the charts measured and which data each estimate came from, and preserve the stated sequence and scope of the confirmation run.

## Findings

- **F1** (major, segment 1): “Độ khó của Bitcoin” makes difficulty itself the source of the incentive, rather than the recurring adjustment of mining difficulty. “Họ hành động” does not tell a standalone reader what the miners had an incentive to do.  
  Proposed fix: Việc điều chỉnh độ khó đào Bitcoin tạo động cơ để thợ đào can thiệp. Không có dấu hiệu họ làm vậy
- **F2** (critical, segment 2): “Để lần chỉnh độ khó tới dễ hơn” says the miners would make the adjustment itself easier. The intended benefit is easier mining after the adjustment.  
  Proposed fix: Trong giai đoạn 2009–2026, không có bằng chứng cho thấy thợ đào Bitcoin đã giảm nhịp khai thác hoặc thay đổi thời điểm ghi trong khối để việc khai thác dễ hơn sau lần điều chỉnh độ khó kế tiếp; không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (major, segment 4): “Không thấy dấu hiệu họ hành động vì điều đó” reads as a statement about why miners acted. The headline says there is no sign they acted on the incentive to intervene.  
  Proposed fix: Việc điều chỉnh độ khó đào Bitcoin tạo động cơ để thợ đào can thiệp. Không có dấu hiệu họ làm vậy
- **F4** (major, segment 5): “Thời gian thực tế” can be read as actual elapsed time measured by the network, rather than elapsed time derived from the times recorded in blocks. “Chu kỳ trước” also drops the source's explicit two-week reference.  
  Proposed fix: Khoảng hai tuần một lần, Bitcoin làm cho công việc này dễ hơn hoặc khó hơn, dựa trên thời gian để tạo ra các khối trong chu kỳ hai tuần trước đó.
- **F5** (major, segment 8): “Các khối không chậm đi đáng kể” can read as a claim of statistical non-significance rather than a finding about practical magnitude. “Thời gian được ghi lại hầu như không bị đẩy” also obscures what shifted and in which direction.  
  Proposed fix: <b>Trong 235 chu kỳ hai tuần kể từ năm 2009, chúng tôi không thấy dấu hiệu nào cho thấy các thợ đào cùng nhau làm cho việc khai thác ở chu kỳ kế tiếp dễ hơn: nhịp xuất hiện của các khối không chậm đi đến mức có ý nghĩa thực tiễn, còn dấu thời gian ghi trong khối chỉ xê dịch rất ít về phía muộn hơn.</b>
- **F6** (major, segment 14): The unexplained loanword “pool” makes a key limitation hard to understand when this summary bullet is read on its own: the study cannot distinguish what individual miners or mining groups did.  
  Proposed fix: <b>Những gì nghiên cứu không thể cho biết:</b> từng thợ đào hoặc từng nhóm khai thác (pool) đã làm gì, có xảy ra thao túng đơn lẻ hay không, hoặc có tác động nào nhỏ hơn các ngưỡng đã đặt trước hay không.
- **F7** (major, segment 29): “Một tác động đáng kể” can be read as a statistically significant effect. The 100% marker denotes the practical magnitude selected in advance, not statistical significance.  
  Proposed fix: Mỗi ước tính được biểu thị theo tỷ lệ phần trăm so với mức tác động nhỏ nhất mà chúng tôi đã xác định trước là đáng báo cáo; 100% tương ứng với mức tác động có ý nghĩa thực tiễn.
- **F8** (major, segment 30): In standalone alt text, “Xác nhận” can look like a verdict, while “Nửa khám phá” does not identify the other half of the sample. “Ngày cuối chậm hơn” does not say what slowed, and “dấu thời gian cuối bị đẩy” obscures the measured direction.  
  Proposed fix: Các lần điều chỉnh độ khó đào Bitcoin: biểu đồ dùng chấm và đoạn thẳng để thể hiện từng ước tính và khoảng tương ứng, theo tỷ lệ so với mức tác động nhỏ nhất có ý nghĩa thực tiễn. Nửa số chu kỳ dùng để kiểm tra: mức chậm lại của nhịp xuất hiện các khối trong ngày cuối là +1,6% (−0,7% đến +3,9%); mức dịch về phía muộn hơn của dấu thời gian cuối chu kỳ là +74 giây (+18 đến +132 giây). Nửa số chu kỳ dùng để thăm dò dữ liệu: các mức tương ứng là −0,8% và −48 giây. Đường đứt nét đánh dấu 100%.
- **F9** (major, segment 32): “Ngày cuối chậm hơn, xác nhận” does not identify the block pace being measured and can make “xác nhận” sound like a verdict rather than a data subset.  
  Proposed fix: <tspan font-weight="650">Mức chậm lại của nhịp xuất hiện các khối trong ngày cuối, nửa dữ liệu dùng để xác nhận:</tspan> +1,6% (−0,7% đến +3,9%)
- **F10** (major, segment 33): “Dấu thời gian cuối bị đẩy, xác nhận” blurs the distinction between a measured shift and a confirmed act of manipulation. “Confirmation” names the data subset.  
  Proposed fix: <tspan font-weight="650">Mức dịch về phía muộn hơn của dấu thời gian cuối chu kỳ, nửa dữ liệu dùng để xác nhận:</tspan> +74 giây (+18 đến +132 giây)
- **F11** (major, segment 34): “Ngày cuối chậm hơn, nửa khám phá” leaves unclear what slowed and what the half consists of.  
  Proposed fix: <tspan font-weight="650">Mức chậm lại của nhịp xuất hiện các khối trong ngày cuối, nửa dữ liệu dùng để khám phá:</tspan> −0,8% (−3,0% đến +1,5%)
- **F12** (major, segment 35): “Dấu thời gian cuối bị đẩy, nửa khám phá” does not define the direction of the shift or identify the half of the data used. The negative value is a shift in the earlier direction, not a count or magnitude of detected manipulation.  
  Proposed fix: <tspan font-weight="650">Mức dịch về phía muộn hơn của dấu thời gian cuối chu kỳ, nửa dữ liệu dùng để khám phá:</tspan> −48 giây (−103 đến +5 giây)
- **F13** (major, segment 36): The repeated alt text again uses “Xác nhận” as if it could be a verdict and “Nửa khám phá” without identifying a data subset. The terms “ngày cuối chậm hơn” and “bị đẩy” also leave the measures unclear.  
  Proposed fix: Các lần điều chỉnh độ khó đào Bitcoin: biểu đồ dùng chấm và đoạn thẳng để thể hiện từng ước tính và khoảng tương ứng, theo tỷ lệ so với mức tác động nhỏ nhất có ý nghĩa thực tiễn. Nửa số chu kỳ dùng để kiểm tra: mức chậm lại của nhịp xuất hiện các khối trong ngày cuối là +1,6% (−0,7% đến +3,9%); mức dịch về phía muộn hơn của dấu thời gian cuối chu kỳ là +74 giây (+18 đến +132 giây). Nửa số chu kỳ dùng để thăm dò dữ liệu: các mức tương ứng là −0,8% và −48 giây. Đường đứt nét đánh dấu 100%.
- **F14** (major, segment 38): “Ngày cuối chậm hơn, xác nhận” leaves the measured block pace implicit and makes the data-subset label sound like a possible verdict.  
  Proposed fix: <tspan font-weight="650">Mức chậm lại của nhịp xuất hiện các khối trong ngày cuối, nửa dữ liệu dùng để xác nhận:</tspan> +1,6% (−0,7% đến +3,9%)
- **F15** (major, segment 39): “Dấu thời gian cuối bị đẩy, xác nhận” can be read as confirmed manipulation rather than a measured shift in the confirmation half.  
  Proposed fix: <tspan font-weight="650">Mức dịch về phía muộn hơn của dấu thời gian cuối chu kỳ, nửa dữ liệu dùng để xác nhận:</tspan> +74 giây (+18 đến +132 giây)
- **F16** (major, segment 40): “Ngày cuối chậm hơn, nửa khám phá” leaves unclear what slowed and what the half consists of.  
  Proposed fix: <tspan font-weight="650">Mức chậm lại của nhịp xuất hiện các khối trong ngày cuối, nửa dữ liệu dùng để khám phá:</tspan> −0,8% (−3,0% đến +1,5%)
- **F17** (major, segment 41): “Dấu thời gian cuối bị đẩy, nửa khám phá” does not identify the signed measure or the data subset.  
  Proposed fix: <tspan font-weight="650">Mức dịch về phía muộn hơn của dấu thời gian cuối chu kỳ, nửa dữ liệu dùng để khám phá:</tspan> −48 giây (−103 đến +5 giây)
- **F18** (major, segment 67): “Mỗi ngày ... đến chậm hơn hay nhanh hơn” reads as if the days themselves arrived early or late. The chart measures the pace of blocks on each day relative to the period trend.  
  Proposed fix: Replace the text before the day-by-day values with: “Các lần điều chỉnh độ khó đào Bitcoin: biểu đồ đường cho thấy trong từng ngày của chu kỳ 14 ngày, các khối xuất hiện chậm hơn hay nhanh hơn bao nhiêu so với xu hướng của chu kỳ, tính trung bình trên 235 chu kỳ:”
- **F19** (major, segment 73): The repeated “mỗi ngày ... đến chậm hơn hay nhanh hơn” again makes the days, rather than the pace of blocks on those days, the measured quantity.  
  Proposed fix: Replace the text before the day-by-day values with: “Các lần điều chỉnh độ khó đào Bitcoin: biểu đồ đường cho thấy trong từng ngày của chu kỳ 14 ngày, các khối xuất hiện chậm hơn hay nhanh hơn bao nhiêu so với xu hướng của chu kỳ, tính trung bình trên 235 chu kỳ:”
- **F20** (major, segment 120): “Ngày cuối ... lệch khỏi xu hướng của nó” suggests that the day deviated from its own trend. The English pronoun is compressed, but the preceding results make clear that it is last-day block pace that is compared against a trend.  
  Proposed fix: Tuy vậy, qua 470 chu kỳ kể từ tháng 12 năm 2009, nhịp xuất hiện của các khối trong ngày cuối trước lần điều chỉnh độ khó lệch trung bình không quá 2% so với xu hướng ở cả hai nửa dữ liệu (−0,8% ở một nửa, +1,6% ở nửa kia).
- **F21** (major, segment 167): “Tiêu đề khối” means the title of a block, not its header. This misidentifies the reference data that the ratio was not checked against and conflicts with “phần đầu” earlier in the same segment.  
  Proposed fix: Tỷ lệ này không được đối chiếu với các giá trị mục tiêu về độ khó trong phần đầu khối
- **F22** (major, segment 178): “Giả dược” normally denotes an inactive medical treatment. Here “placebo” is the comparison value computed with the same measure in the middle of the period, as defined in segment 183.  
  Proposed fix: Mức chậm hơn xu hướng của ngày cuối sau khi trừ giá trị đối chứng giữa chu kỳ (placebo) là 0,0155
- **F23** (critical, segment 184): “Trước khi xem kết quả trên dữ liệu xác nhận” limits the timing claim to not having seen the results. The source and surrounding chronology place the rule-setting before looking at the confirmation data for that analysis.  
  Proposed fix: Các phép kiểm tra được định trước khi xem dữ liệu xác nhận
- **F24** (critical, segment 191): “Đầu ra duy nhất được ghi lại của lần chạy xác nhận” can limit the disclosure to outputs of this particular run. The English says this was the only recorded confirmation output, across the attempts.  
  Proposed fix: Đây là đầu ra xác nhận duy nhất được ghi nhận.
- **F25** (major, segment 239): In “các thay đổi ở ranh giới trong sức mạnh tính toán, quy ước ... hay sai số,” the last two items can read as things that must themselves change at the boundary. The source lists timing conventions and neighboring timestamp errors as separate possible causes.  
  Proposed fix: Thước đo cũng có thể tăng do sức mạnh tính toán thay đổi ở ranh giới chu kỳ, do quy ước về thời điểm của nhóm khai thác hoặc mẫu khối, hoặc do sai số ở một trong hai dấu thời gian lân cận.
- **F26** (major, segment 245): “Tại các lần đặt lại độ khó của Bitcoin trên dữ liệu chuỗi” can attach “trên dữ liệu chuỗi” to the adjustments. It is the prior tests the authors looked for that would have used on-chain data.  
  Proposed fix: Trong các công trình đã xem xét, chúng tôi không thấy phép kiểm tra nào dùng dữ liệu trên chuỗi để kiểm tra việc giảm nhịp khai thác hoặc dịch dấu thời gian ở các lần điều chỉnh độ khó đào Bitcoin;

## Could not verify

- Which charts are designated page-only, and which labels and captions travel together in the rendered charts or embeds, are not shown in the supplied segments.
