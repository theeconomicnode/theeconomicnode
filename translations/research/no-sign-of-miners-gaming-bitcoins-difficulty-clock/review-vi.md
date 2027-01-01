# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b0089bd5694019be1617984b7a78cb780487635c867e45ff04c9a66739cd6fc7`; 15756 tokens in, 7583 out; about $0.11.

Segments reviewed this round: [1, 2, 39, 45, 46, 85, 121, 215, 226, 228, 268, 273] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation needs to preserve the limits of the evidence, distinguish recorded times from actual clock changes, and make clear what the chart and test percentages refer to.

## Findings

- **F1** (major, segment 1): “Thợ đào” does not explicitly identify Bitcoin’s miners, and “Họ đã làm vậy chưa?” asks whether they have done it yet rather than whether they did it.  
  Proposed fix: Thợ đào Bitcoin có thể cùng làm chậm mạng lưới này. Họ đã làm vậy hay không?
- **F2** (major, segment 2): “Nhịp khối” and “chỉnh giờ khối” are opaque in a standalone description. “Hạ độ khó lần sau” can also sound like lowering difficulty from its current level, rather than lowering the level set by the next adjustment.  
  Proposed fix: Từ năm 2009 đến năm 2026, không có bằng chứng cho thấy thợ đào Bitcoin làm chậm nhịp tạo khối hoặc dịch thời gian ghi trên khối để hạ mức độ khó mà lần điều chỉnh tiếp theo sẽ đặt ra;
- **F3** (critical, segment 2): “Chưa loại trừ được” says the effects have not yet been ruled out. The English states a limit of the evidence: they cannot be ruled out.  
  Proposed fix: không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F4** (critical, segment 85): “Sẽ có ý nghĩa” makes “would matter” sound like a prediction. The link refers to thresholds set in advance for what would count as meaningful.  
  Proposed fix: <a href="/methods/notes/when-is-a-result-economically-meaningful/">mức tác động tối thiểu để được coi là có ý nghĩa thực tiễn</a>
- **F5** (major, segment 121): “Thời gian trong phần đầu” does not clearly identify the recorded timestamp in the block header, and “chiều cao” leaves the formula’s input unnamed instead of using the glossary term for block height.  
  Proposed fix: Use “dấu thời gian trong phần đầu khối” for “header time(s),” and write “Chu kỳ độ khó e = chiều cao khối ÷ 2.016”.
- **F6** (major, segment 121): “Không chia tỷ lệ” can be read as an instruction not to divide the ratio itself. “Unscaled” describes the comparison quantity used for the average.  
  Proposed fix: D2 = S trừ đi giá trị trung bình của cùng đại lượng đó (không điều chỉnh theo tỷ lệ) trên các khối 1 đến h−2 của chu kỳ
- **F7** (critical, segment 121): “Không phải một thay đổi đồng hồ đo được” obscures the measurement limit: S is a proxy, not a direct measurement of how far a clock was shifted.  
  Proposed fix: S là một đại lượng chỉ báo tính bằng giây, không phải số đo trực tiếp độ dịch của đồng hồ:
- **F8** (critical, segment 121): “Điều chúng tôi không kiểm tra” can refer to the calculation or the preceding statement as a whole. The English says specifically that the difficulty targets in the block headers were not checked.  
  Proposed fix: Tỷ lệ được tính từ dấu thời gian trong phần đầu khối và quy tắc đồng thuận, chứ không lấy từ các mục tiêu độ khó trong phần đầu khối; chúng tôi không kiểm tra các mục tiêu đó.
- **F9** (major, segment 215): “Có thể có lợi” describes a possible benefit in general. The model specifically found that a sufficiently large miner could profit.  
  Proposed fix: một thợ đào đủ lớn có thể thu lợi khi tắt máy trong một phần của mỗi chu kỳ để hạ độ khó kế tiếp
- **F10** (major, segment 215): In “được đề xuất để bịt cuộc tấn công time-warp của đa số sức mạnh tính toán,” the purpose clause has an unclear subject, and computing power is made the attacker. The English refers to miners who control a majority of that power.  
  Proposed fix: End the sentence after “chu kỳ trước” and continue: “Biện pháp này được đề xuất nhằm ngăn kiểu tấn công time-warp do các thợ đào nắm phần lớn sức mạnh tính toán thực hiện; chúng tôi không kiểm tra liệu biện pháp này có ngăn được kiểu tấn công đó hay không.”
- **F11** (major, segment 226): “Theo quy tắc thông thường” adds a qualification about what rules the shift follows. “Ordinary” describes the one-block shift, which the proposed change would still allow.  
  Proposed fix: Nếu thay đổi này được áp dụng, việc đơn thuần dịch dấu thời gian của một khối muộn thêm hai giờ vẫn sẽ được phép.
- **F12** (major, segment 226): “Cuộc tấn công time-warp bởi đa số sức mạnh tính toán” leaves computing power itself as the attacker. The limitation concerns an attack by miners who control most of that power.  
  Proposed fix: Nghiên cứu này không kiểm tra liệu các thợ đào nắm phần lớn sức mạnh tính toán có thể thực hiện một cuộc tấn công time-warp hay không.
- **F13** (major, segment 228): “Ngưỡng có ý nghĩa” can read as a statistical significance threshold. The heading says both effects fell well short of being large enough to matter in practice.  
  Proposed fix: Ở Bitcoin, mức chậm lại khi tạo khối và mức trễ của thời gian ghi trên khối đều thấp hơn nhiều so với mức được coi là có ý nghĩa thực tiễn
- **F14** (major, segment 273): “Lần đặt lại” does not identify what changes, and “144 khối, đo bằng thời gian được ghi): thời gian chúng mất” obscures what a dot measures. It represents the elapsed time for 144 blocks, measured using recorded times, relative to the trend line.  
  Proposed fix: <b>Không có sự chậm lại đến mức có ý nghĩa thực tiễn trước lần điều chỉnh độ khó.</b> Mỗi chấm biểu thị một ngày trong chu kỳ: thời gian để tạo 144 khối, tính theo các thời điểm ghi trên khối, so với đường xu hướng thẳng tính từ số liệu của cả mười bốn ngày
- **F15** (major, segment 273): “Ngày cuối nối vào khối đầu tiên” does not clearly say that the measured interval for the last day extends to the first block of the next period.  
  Proposed fix: Khoảng thời gian của ngày cuối kéo dài đến khối đầu tiên của chu kỳ kế tiếp.
- **F16** (critical, segment 273): “Trừ cùng thước đo lấy ở giữa chu kỳ (+1,6%)” can attach +1,6% to the mid-period comparison. It is the final test result after subtracting that comparison from the last day’s deviation.  
  Proposed fix: Trong phép kiểm tra, trước hết tính mức lệch của ngày cuối so với xu hướng của năm ngày liền trước, rồi trừ đi mức lệch tính theo cùng cách ở giữa chu kỳ. Kết quả sau khi trừ là +1,6%.
- **F9@r3** (major, segment 136): “Các pool riêng lẻ” leaves an English insider term unexplained in the finding. A reader seeing the finding on its own may not know that these are mining pools.  
  Proposed fix: Chưa xác định được liệu hành vi của các nhóm khai thác riêng lẻ có bù trừ lẫn nhau, qua đó che khuất các tác động nhỏ hơn hoặc đơn lẻ, hay không.

## Could not verify

- Whether the first use of “chuỗi” on the page is glossed, since the preceding segments were not supplied.
- Whether “block times” in segment 215 refers specifically to recorded timestamps or to intervals between blocks; the English does not specify.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The two chart descriptions should make clear that the measured slowdown was in the rate of block creation, and the related-research entry should distinguish that slowdown from shifts in recorded timestamps.

- **F18** (major, segment 27): “Các khối … chậm lại” can read as the payment batches themselves taking longer to process, and “ngày 14 chậm hơn bình thường 1,4%” does not make clear on its own that the percentage refers to the rate at which new blocks were created.  
  Proposed fix: Nhịp tạo khối của Bitcoin (mỗi khối là một lô thanh toán) chậm lại đôi chút vào cuối mỗi chu kỳ hai tuần: tính trung bình, nhịp tạo khối vào ngày 14 chậm hơn bình thường 1,4%, chậm nhất trong 14 ngày. Đường nét đứt chỉ giúp hình dung mức chậm lại.
- **F19** (major, segment 33): “Các khối … chậm lại” can read as the payment batches themselves taking longer to process, and “ngày 14 chậm hơn bình thường 1,4%” does not make clear on its own that the percentage refers to the rate at which new blocks were created.  
  Proposed fix: Nhịp tạo khối của Bitcoin (mỗi khối là một lô thanh toán) chậm lại đôi chút vào cuối mỗi chu kỳ hai tuần: tính trung bình, nhịp tạo khối vào ngày 14 chậm hơn bình thường 1,4%, chậm nhất trong 14 ngày. Đường nét đứt chỉ giúp hình dung mức chậm lại.
- **F20** (major, segment 106): “Cùng những khối đó, cùng các chu kỳ độ khó hai tuần, ở đây được kiểm tra xem có chậm lại và lệch dấu thời gian” blurs the data reused and the two things tested. The study checked whether the rate of block creation slowed and whether recorded timestamps shifted at the difficulty reset; “lệch dấu thời gian” can instead suggest that the timestamps were incorrect.  
  Proposed fix: Dùng lại bảng khối đã thu thập lần đầu cho nghiên cứu về phí và nguồn cung khối: lần này, chúng tôi dùng cùng các khối và cùng các chu kỳ độ khó hai tuần để kiểm tra xem vào lúc đặt lại độ khó, nhịp tạo khối có chậm lại hay không và dấu thời gian trên các khối có dịch chuyển hay không.

## Minimal-diff review, 2026-12-28

Segments [1, 2, 3, 4, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 124, 176, 211, 218, 229, 232, 269, 276] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The changed segments need to distinguish more clearly between block production and recorded timestamps, observed results and hypothetical thresholds, and a timing proxy and a direct measurement.

- **F21** (major, segment 1): “Thợ đào có thể cùng làm chậm Bitcoin” leaves the kind of slowdown unclear in a standalone title. “Họ có làm vậy không?” can also be read as asking what miners do generally, rather than what they did.  
  Proposed fix: Thợ đào Bitcoin có thể cùng làm chậm nhịp tạo khối. Họ đã làm vậy hay không?
- **F22** (critical, segment 2): In “không thấy khối chậm lại hay ghi giờ muộn đáng kể,” “đáng kể” can attach only to the late timestamps. That reading rules out any average slowdown, rather than a slowdown large enough to matter. “Ghi giờ muộn” can also mean the act of recording happened late.  
  Proposed fix: Trong 235 chu kỳ hai tuần của Bitcoin, 2009-2026, xét trung bình, chúng tôi không thấy nhịp tạo khối chậm lại đến mức có ý nghĩa, cũng không thấy thời gian ghi trên khối muộn hơn đến mức có ý nghĩa. Không thể loại trừ các tác động nhỏ hoặc riêng lẻ.
- **F23** (major, segment 4): “Họ có làm vậy không?” can ask about miners’ general behavior; “Did they?” asks whether they actually did it.  
  Proposed fix: Thợ đào Bitcoin có thể cùng làm chậm nhịp tạo khối. Họ đã làm vậy hay không?
- **F24** (critical, segment 15): “Mức 5% mới là đáng kể” turns “5% would have mattered” into a categorical statement and can be read as a claim about statistical significance.  
  Proposed fix: Nếu mức chậm lại là 5% thì mức đó đã đủ lớn để có ý nghĩa.
- **F25** (critical, segment 16): “600 giây mới có ý nghĩa” drops the hypothetical force of “600 seconds would matter” and adds the exclusive emphasis of “mới.”  
  Proposed fix: trong khi trước đó chúng tôi đã nói rằng nếu thời gian ghi trên khối muộn hơn dự kiến 600 giây thì mức chênh lệch đó sẽ đủ lớn để có ý nghĩa.
- **F26** (major, segment 27): “Các khối của Bitcoin (các lô giao dịch) chậm hơn” can make a reader of the standalone alt text think the transactions were slower to process. The percentage describes the pace of block production.  
  Proposed fix: Tính trung bình trong các chu kỳ hai tuần chúng tôi kiểm tra, nhịp tạo khối của Bitcoin (mỗi khối là một lô giao dịch) chậm hơn bình thường 1,4% vào ngày 14, ngày chậm nhất trong 14 ngày. Đường đứt nét chỉ giúp hình dung độ lớn của mức chênh lệch.
- **F27** (major, segment 33): “Các khối của Bitcoin (các lô giao dịch) chậm hơn” can make a reader of the standalone alt text think the transactions were slower to process. The percentage describes the pace of block production.  
  Proposed fix: Tính trung bình trong các chu kỳ hai tuần chúng tôi kiểm tra, nhịp tạo khối của Bitcoin (mỗi khối là một lô giao dịch) chậm hơn bình thường 1,4% vào ngày 14, ngày chậm nhất trong 14 ngày. Đường đứt nét chỉ giúp hình dung độ lớn của mức chênh lệch.
- **F28** (major, segment 46): “Đường xu hướng” omits that the line used for the comparison is straight. A generic trend line could be a different benchmark.  
  Proposed fix: Nếu nhịp tạo khối chậm lại trước lần đặt lại, điểm của ngày cuối sẽ có xu hướng cao hơn, nhưng đường xu hướng thẳng cũng được tính từ số liệu của ngày cuối nên chênh lệch thể hiện trên biểu đồ chỉ phản ánh một phần mức tăng đó.
- **F29** (major, segment 48): “Khối cuối của Bitcoin ghi thời gian hơi muộn” can mean that the timestamp was recorded late, rather than that the time written on the block was later than expected.  
  Proposed fix: Trong các chu kỳ hai tuần của Bitcoin được kiểm tra, thời gian ghi trên khối cuối mỗi chu kỳ trung bình muộn hơn dự kiến một chút
- **F30** (major, segment 49): “Số giây muộn hơn dự kiến ... của khối kết thúc mỗi hai tuần” does not give the chart reader a clear quantity: it can refer to when the block arrived. The English subtitle is elliptical; the adjoining title and alt text identify the quantity as the time written on the block.  
  Proposed fix: Số giây mà thời gian ghi trên khối cuối mỗi chu kỳ hai tuần muộn hơn dự kiến, tính trung bình theo nhóm năm trong các chu kỳ chúng tôi kiểm tra
- **F31** (major, segment 50): “Khối đóng mỗi hai tuần có thời điểm ghi muộn hơn dự kiến” can be read as saying the block was recorded late. The values are differences between the timestamp written on the final block and the expected timestamp.  
  Proposed fix: Biểu đồ cột. Tính trung bình, thời gian ghi trên khối cuối mỗi chu kỳ hai tuần của Bitcoin muộn hơn dự kiến: 35 giây đến năm 2012, 73 giây từ năm 2013 đến năm 2017, 32 giây từ năm 2018 đến năm 2021 và 131 giây từ năm 2022 đến năm 2026 (các mốc năm là xấp xỉ).
- **F32** (critical, segment 50): “Mức sẽ đáng kể” uses an unconditioned future for the hypothetical threshold “what would matter” and can suggest statistical significance.  
  Proposed fix: Đường đứt nét đánh dấu mức 600 giây: nếu độ chênh đạt mức này thì nó sẽ đủ lớn để có ý nghĩa.
- **F33** (major, segment 61): “Khối đóng mỗi hai tuần có thời điểm ghi muộn hơn dự kiến” can be read as saying the block was recorded late. The values are differences between the timestamp written on the final block and the expected timestamp.  
  Proposed fix: Biểu đồ cột. Tính trung bình, thời gian ghi trên khối cuối mỗi chu kỳ hai tuần của Bitcoin muộn hơn dự kiến: 35 giây đến năm 2012, 73 giây từ năm 2013 đến năm 2017, 32 giây từ năm 2018 đến năm 2021 và 131 giây từ năm 2022 đến năm 2026 (các mốc năm là xấp xỉ).
- **F34** (critical, segment 61): “Mức sẽ đáng kể” uses an unconditioned future for the hypothetical threshold “what would matter” and can suggest statistical significance.  
  Proposed fix: Đường đứt nét đánh dấu mức 600 giây: nếu độ chênh đạt mức này thì nó sẽ đủ lớn để có ý nghĩa.
- **F35** (critical, segment 124): “Một đại lượng thay thế ... không phải một thay đổi đồng hồ đo được” obscures the measurement limitation. “Thay đổi đồng hồ” can mean changing the clock itself rather than a shift in its reading.  
  Proposed fix: S là một chỉ số gián tiếp tính bằng giây, không phải số đo trực tiếp mức dịch chuyển của giờ trên đồng hồ:
- **F36** (critical, segment 218): “Khi nào có thể xuất hiện” weakens “when ... would appear” to when gaps might appear. The English describes the conditions under which the model yields gaps.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç và Akar</a> dùng mô hình để xác định trong những điều kiện nào khoảng trống khai thác phụ thuộc vào phí sẽ xuất hiện. Mô hình không cho thấy khoảng trống nào trong các điều kiện của năm 2026; khoảng trống chỉ xuất hiện sau thêm vài lần halving.
- **F37** (major, segment 229): “Vốn là mức dịch thông thường” adds a claim that two hours is a customary magnitude. The English says that an ordinary shift of one block by two hours would still be allowed, not that two-hour shifts are typical.  
  Proposed fix: Nếu thay đổi này được áp dụng, việc chỉ dịch dấu thời gian của một khối muộn thêm hai giờ vẫn sẽ được phép.
- **F38** (major, segment 276): “Mỗi chấm là một ngày ... thời gian chúng mất” leaves the plotted quantity unclear: “chúng” has no clear referent. The dots show how long each day’s 144 blocks took, using recorded times, compared with the trend line.  
  Proposed fix: Mỗi chấm biểu thị thời gian để tạo 144 khối trong một ngày của chu kỳ, tính theo thời gian ghi trên các khối, so với đường xu hướng thẳng khớp với số liệu của cả mười bốn ngày (để tính đến khả năng sức mạnh tính toán tăng trong chu kỳ).

## Minimal-diff review, 2027-01-01

Segments [296, 297] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Yes. Segments 296 and 297 are faithful enough to publish as part of the labelled translation. No critical or major fixes are needed.

None.
