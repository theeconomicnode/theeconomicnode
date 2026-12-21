# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0c06f58e457d90c2b2bb71329bfa65e0da7ed0985a898290b4b95c609916918a`; 39258 tokens in, 14548 out; about $0.11.

## Verdict

Only after the fixes below. Several passages obscure what was measured or which half of the data a result refers to. The timestamp chart title also turns a finding about the small size of a shift into a claim about how rarely it occurred. The Vietnamese should preserve the distinction between an observed shift, a result below a preset threshold, and evidence of deliberate manipulation.

## Findings

- **F1** (major, segment 1): “Gian lận quy tắc Bitcoin” is not idiomatic, and “Đã kiểm tra” reads like a status label rather than saying that the authors checked. This weakens the standalone title.  
  Proposed fix: Có ai lợi dụng quy tắc của Bitcoin để gian lận và kiếm thêm tiền không? Chúng tôi đã kiểm tra
- **F2** (major, segment 2): The standalone description drops “Bitcoin,” and “dịch dấu thời gian” does not tell a general reader which recorded times are meant. “Tác động nhỏ/đơn lẻ” also leaves the explicit “or” to a slash.  
  Proposed fix: Từ năm 2009 đến năm 2026, không có bằng chứng cho thấy thợ đào Bitcoin giảm nhịp tạo khối hoặc chỉnh giờ ghi trong khối để việc khai thác dễ hơn sau lần điều chỉnh độ khó kế tiếp. Không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (major, segment 4): “Gian lận quy tắc Bitcoin” obscures what the cheating consists in, and “Đã kiểm tra” drops the authors as the people who checked.  
  Proposed fix: Có ai lợi dụng quy tắc của Bitcoin để gian lận và kiếm thêm tiền không? Chúng tôi đã kiểm tra
- **F4** (major, segment 5): “Lần đặt lại hai tuần một lần” does not name what resets, and “sự đẩy các thời gian ghi nhận” obscures the second quantity the study checked.  
  Proposed fix: Nếu tất cả cùng giảm nhịp khai thác ngay trước lần điều chỉnh độ khó định kỳ hai tuần một lần, việc khai thác sẽ dễ hơn cho tất cả họ. Chúng tôi đã kiểm tra xem họ có làm vậy không. Chúng tôi không thấy nhịp tạo khối chậm lại đến mức đáng kể, cũng không thấy các mốc thời gian ghi trong khối dịch đi đến mức đó.
- **F5** (major, segment 6): “Dựa trên việc hai tuần vừa qua mất bao lâu” sounds as though Bitcoin measures how long two fixed calendar weeks lasted. “Các khối trông chậm hơn” also obscures the rate at which blocks appear.  
  Proposed fix: Khoảng hai tuần một lần, Bitcoin điều chỉnh độ khó khai thác dựa trên thời gian tạo các khối trong chu kỳ vừa qua.
- **F6** (major, segment 11): In the standalone finding sentence, “làm chậm các khối hoặc đẩy các thời gian ghi nhận” does not clearly distinguish slower block production from a change to the times written in the blocks.  
  Proposed fix: <b>Trong một nửa số chu kỳ hai tuần của Bitcoin từ năm 2009 đến năm 2026, chúng tôi không thấy dấu hiệu đáng kể nào cho thấy các thợ đào đã cùng giảm nhịp tạo khối hoặc dịch các mốc thời gian ghi trong khối để việc khai thác dễ hơn.</b>
- **F7** (major, segment 14): “Nhịp của các ngày trước” leaves the baseline implicit, and “mức lâu hơn 5% là mức chậm lại nhỏ nhất sẽ có ý nghĩa” makes the preset criterion sound like a forecast.  
  Proposed fix: <b>Chúng tôi không thấy nhịp tạo khối Bitcoin chậm lại đến mức đáng kể trước khi điều chỉnh độ khó.</b> Chúng tôi đã kiểm tra 235 chu kỳ hai tuần, từ tháng 12 năm 2009 đến cuối tháng 11 năm 2026. Hãy hình dung một loạt khối (các lô giao dịch) mà theo nhịp tạo khối của những ngày trước đó, lẽ ra mất 100 phút để tạo. Vào ngày cuối trước lần điều chỉnh độ khó, các khối đó mất trung bình khoảng 101,6 phút. Chúng tôi đã định trước rằng thời gian tăng 5% là mức chậm lại nhỏ nhất được coi là đáng kể.
- **F8** (critical, segment 15): “2018 đến 2021 chậm hơn 5,1%” leaves the quantity that slowed unnamed. “Ở nửa chu kỳ còn lại” can mean within the remaining half of one cycle, not in the other half of the sampled cycles.  
  Proposed fix: <b>Có một giai đoạn vượt ngưỡng đó một chút.</b> Xét riêng giai đoạn 2018 đến 2021, nhịp tạo khối ngày cuối chậm hơn 5,1% theo thước đo của nghiên cứu trong các chu kỳ được kiểm tra. Chúng tôi không kiểm định riêng từng giai đoạn; trong nửa số chu kỳ còn lại, mức chậm lại của cùng giai đoạn là 0,8%.
- **F9** (critical, segment 16): “Vị trí lẽ ra của nó” loses the counterfactual time against which the 74 seconds are measured. “Sự đẩy đồng hồ” can also be read as a literal adjustment of a clock, which the study did not measure.  
  Proposed fix: <b>Chúng tôi không thấy dấu thời gian dịch về phía muộn hơn đến mức đáng kể.</b> Thời điểm ghi trong khối cuối mỗi chu kỳ muộn hơn trung bình 74 giây so với thời điểm mà chúng tôi ước tính lẽ ra được ghi nếu không có sự dịch chuyển. Con số đó bằng khoảng một phần tám ngưỡng 600 giây để mức dịch được coi là đáng kể.
- **F10** (critical, segment 17): “Chúng tôi khám phá cứ cách một chu kỳ trước” does not clearly say that the authors first explored alternating periods, then fixed the test rules before running the test on the other half.  
  Proposed fix: <b>Các quy tắc được ấn định trước khi chạy phép kiểm tra.</b> Trong tổng số 470 chu kỳ, trước hết chúng tôi chọn cách một chu kỳ lấy một để phân tích thăm dò. Sau đó, chúng tôi ấn định các quy tắc và chạy phép kiểm tra một lần trên 235 chu kỳ còn lại.
- **F11** (critical, segment 18): “Nhiều nhóm triệt tiêu lẫn nhau, sẽ không hiện ra” says the groups cancel out or fail to appear. The limitation is that their actions may be invisible in the aggregate because their effects cancel.  
  Proposed fix: <b>Điều nghiên cứu này không cho thấy:</b> một thợ đào hay một nhóm thợ đào cụ thể đã làm gì. Nếu một nhóm hành động riêng lẻ, hoặc nếu tác động của nhiều nhóm triệt tiêu lẫn nhau, phép đo sẽ không cho thấy những hành động đó.
- **F12** (critical, segment 23): “Một thay đổi quy tắc được đề xuất sẽ chặn” reads as a future assertion. The English says what the proposal would do if adopted. Earlier in the same segment, “đẩy các thời gian ghi nhận” obscures the distinction between block production and recorded times.  
  Proposed fix: Use “chúng tôi không thấy dấu hiệu nào, xét trung bình, cho thấy các thợ đào đã cùng giảm nhịp tạo khối hoặc dịch các mốc thời gian ghi trong khối đến mức đáng kể” for the finding. Use “Nếu được thông qua, đề xuất thay đổi quy tắc này sẽ chặn một kiểu tấn công như vậy” for the start of the proposal sentence.
- **F13** (critical, segment 28): “Sẽ có ý nghĩa” frames the 5% benchmark as a future effect rather than a criterion for judging a slowdown.  
  Proposed fix: 5% = mức chậm lại được coi là đáng kể
- **F14** (critical, segment 34): “Sẽ có ý nghĩa” frames the 5% benchmark as a future effect rather than a criterion for judging a slowdown.  
  Proposed fix: 5% = mức chậm lại được coi là đáng kể
- **F15** (major, segment 39): “Được vẽ để làm thước đo” can make the dashed line sound like part of the measurement. It is shown for visual reference; the test uses a different measurement.  
  Proposed fix: Nếu các thợ đào cùng giảm nhịp tạo khối, chấm đó sẽ dịch lên về phía đường đứt nét ở mức 5%, được vẽ để người đọc dễ so sánh độ lớn. Mỗi chấm biểu thị một ngày, lấy trung bình trên 235 chu kỳ được kiểm tra. Phép kiểm tra dùng cách đo khác và cho kết quả 1,6%.
- **F16** (critical, segment 47): “Hầu như không bị ghi ngày muộn ở thời kỳ nào” says late dating almost never happened. The chart title is about how small the shift was in each period, not how often a block was dated late. “Ghi ngày” also suggests calendar dates rather than times recorded to the second.  
  Proposed fix: Dấu thời gian của khối Bitcoin cuối cùng trước khi điều chỉnh độ khó chỉ lệch nhẹ về phía muộn hơn ở mọi giai đoạn
- **F17** (critical, segment 48): “Mức đẩy nhỏ nhất mà chúng tôi đã đặt trước là sẽ có ý nghĩa” turns the preset 600-second criterion into a future claim.  
  Proposed fix: Đường đứt nét đánh dấu 600 giây, mức dịch nhỏ nhất mà chúng tôi đã định trước là đáng kể.
- **F18** (major, segment 49): In the standalone alt text, “dấu thời gian cuối theo thời kỳ” can be read as the last timestamp of each multiyear group. The chart averages the shifts for the last block of each difficulty period within a group.  
  Proposed fix: Điều chỉnh độ khó của Bitcoin: biểu đồ cột cho thấy dấu thời gian của khối cuối mỗi chu kỳ lệch về phía muộn hơn trung bình bao nhiêu giây ở từng giai đoạn: đến năm 2012 là 35 giây (48 chu kỳ); 2013–17 là 73 giây (69 chu kỳ); 2018–21 là 32 giây (49 chu kỳ); 2022–26 là 131 giây (69 chu kỳ). Đường đứt nét đánh dấu 600 giây.
- **F19** (critical, segment 50): “Mức dịch sẽ có ý nghĩa” presents a future claim instead of identifying the comparison criterion.  
  Proposed fix: 600 giây = mức dịch được coi là đáng kể
- **F20** (major, segment 60): In the standalone alt text, “dấu thời gian cuối theo thời kỳ” can be read as the last timestamp of each multiyear group. The chart averages the shifts for the last block of each difficulty period within a group.  
  Proposed fix: Điều chỉnh độ khó của Bitcoin: biểu đồ cột cho thấy dấu thời gian của khối cuối mỗi chu kỳ lệch về phía muộn hơn trung bình bao nhiêu giây ở từng giai đoạn: đến năm 2012 là 35 giây (48 chu kỳ); 2013–17 là 73 giây (69 chu kỳ); 2018–21 là 32 giây (49 chu kỳ); 2022–26 là 131 giây (69 chu kỳ). Đường đứt nét đánh dấu 600 giây.
- **F21** (critical, segment 61): “Mức dịch sẽ có ý nghĩa” presents a future claim instead of identifying the comparison criterion.  
  Proposed fix: 600 giây = mức dịch được coi là đáng kể
- **F22** (critical, segment 71): “Nửa chu kỳ được kiểm tra” and “nửa chu kỳ còn lại” can mean halves of one cycle, not two halves of the sample. “Mức đẩy … sẽ có ý nghĩa” also reads as a future claim rather than a preset criterion.  
  Proposed fix: <b>Cách đọc:</b> mỗi cột là mức dịch trung bình của một giai đoạn nhiều năm, tính trên các chu kỳ thuộc nửa dữ liệu dùng để kiểm tra. Đường đứt nét đánh dấu 600 giây, mức dịch nhỏ nhất mà chúng tôi đã định trước là đáng kể. Mọi cột đều thấp hơn ngưỡng này rất nhiều. Không có phép kiểm tra riêng cho từng giai đoạn, và nửa số chu kỳ còn lại cho các con số khác (−12 giây cho 2022–26).
- **F23** (major, segment 76): “Nửa khám phá” does not clearly identify a half of the sample used for exploratory analysis; it can read as ‘half discovered.’  
  Proposed fix: Nửa số chu kỳ dùng để phân tích thăm dò (giây; 48, 68, 50 và 69 chu kỳ)
- **F24** (major, segment 80): “Pool” is unexplained here, before the article defines mining pools. “Dù thế nào, các con số trên toàn mạng vẫn nhỏ” can also read as an unconditional claim rather than the consequence of either hypothetical example.  
  Proposed fix: Hoặc giả sử một vài nhóm khai thác chung (pool) ghi dấu thời gian muộn hơn trong khi đa số không làm vậy. Trong cả hai giả định đó, các số liệu của toàn mạng sẽ vẫn nhỏ.
- **F25** (major, segment 83): “Đo thời gian của 144 khối” is unclear about measuring elapsed time, and “trừ đi phép so sánh” leaves unclear what quantity is subtracted.  
  Proposed fix: Để kiểm tra mức chậm lại, chúng tôi đo thời gian cần để tạo 144 khối của ngày cuối rồi so với nhịp tạo khối của năm ngày trước đó. Sau đó, chúng tôi trừ đi mức chênh lệch tính theo cùng cách ở giữa chu kỳ, khi chưa gần lần điều chỉnh độ khó.
- **F26** (major, segment 84): “Khoảng cách đi vào khối cuối … khoảng cách đi ra khỏi nó” sounds spatial and does not identify the two elapsed-time intervals.  
  Proposed fix: Để kiểm tra mức dịch dấu thời gian, chúng tôi so sánh khoảng thời gian từ khối liền trước đến khối cuối của chu kỳ với khoảng thời gian từ khối cuối đến khối kế tiếp. Nếu thời điểm ghi trong khối cuối muộn hơn thời điểm thực, khoảng thứ nhất dài ra còn khoảng thứ hai ngắn lại. Chúng tôi tính như vậy cho từng chu kỳ trong 235 chu kỳ được kiểm tra rồi lấy trung bình.
- **F27** (critical, segment 85): “Các tác động nhỏ nhất sẽ có ý nghĩa” makes the two reference thresholds sound like predictions rather than criteria for comparing the results.  
  Proposed fix: Phương pháp đầy đủ và biểu đồ đối chiếu cả hai kết quả với mức tác động nhỏ nhất được coi là đáng kể cho mỗi phép kiểm tra nằm trong <a href="#how-we-measured">Phương pháp và kết quả đầy đủ</a>.
- **F28** (critical, segment 88): “Nhiều pool triệt tiêu lẫn nhau, sẽ không hiện ra” obscures the limitation: it is the effects of the pools’ actions that can cancel, leaving no trace in the aggregate.  
  Proposed fix: <b>Một thợ đào hay nhóm khai thác cụ thể đã làm gì.</b> Chúng tôi chỉ quan sát toàn mạng. Nếu một nhóm hành động riêng lẻ, hoặc nếu tác động của nhiều nhóm triệt tiêu lẫn nhau, số liệu toàn mạng sẽ không cho thấy những hành động đó.
- **F29** (critical, segment 119): “Ln của thời lượng cửa sổ cuối trừ đi một đường thẳng” leaves it unclear whether the subtraction occurs inside the logarithm. It also says to subtract a line, not the fitted value evaluated at window 14.  
  Proposed fix: mức vượt cuối = ln(thời lượng cửa sổ cuối) trừ đi giá trị tại cửa sổ 14 của đường thẳng khớp với các cửa sổ 9 đến 13
- **F30** (critical, segment 119): “Không được tách riêng về mặt vật lý để ngăn truy cập” adds an access-prevention purpose to a disclosure that says only that the even-period data were not physically withheld.  
  Proposed fix: không có kết quả nào của các chu kỳ chẵn được tính trước khi giao thức được đóng băng, nhưng dữ liệu của các chu kỳ chẵn không được giữ tách riêng về mặt vật lý
- **F31** (major, segment 134): “Chưa giải quyết” departs from the fixed Vietnamese result wording and can suggest a problem awaiting action rather than an unresolved interpretation. “Hành vi bù trừ của từng pool” can suggest that each pool offsets its own actions.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">Phát hiện 4</a> · Diễn giải · <b>Chưa xác định</b></span><br>Không có sự phối hợp có hệ thống nào có ý nghĩa kinh tế liên quan đến cơ chế điều chỉnh độ khó; vẫn chưa xác định liệu tác động từ hành vi của các nhóm khai thác có bù trừ lẫn nhau và che khuất các tác động nhỏ hơn hoặc đơn lẻ hay không.
- **F32** (major, segment 139): “Trước khi câu hỏi này được lập” can mean before the question was formulated. The chronology in the English is relative to when it was filed.  
  Proposed fix: trước khi câu hỏi này được ghi vào hồ sơ
- **F33** (major, segment 145): “Câu hỏi được lập” does not distinguish formulating the question from filing it, the event dated in the English.  
  Proposed fix: Câu hỏi được ghi vào hồ sơ ngày 14 tháng 12 năm 2026. Trình tự như sau:
- **F34** (critical, segment 150): “Lần chạy thử đầu tiên” implies a trial run. The disclosure describes the first attempt to run the confirmation analysis, which stopped before producing output.  
  Proposed fix: <b>Ngày 15 tháng 12 năm 2026, hơn hai giờ một chút sau khi chứng thực:</b> lần thử chạy đầu tiên trên nửa dữ liệu gồm các chu kỳ chẵn, qua một cơ chế kiểm tra chứng thực trước khi chạy; lần thử dừng trước khi ghi kết quả vì thiếu thư mục đầu ra.
- **F35** (critical, segment 199): “Cả hai nửa đều đọc là … ở cả hai phép kiểm tra” can imply that both halves underwent formal tests. The English distinguishes applying the outcome labels to the exploratory figures from running a second test.  
  Proposed fix: <b>So sánh phân tích thăm dò với phân tích xác nhận:</b> theo cùng quy tắc phân loại, cả hai nửa dữ liệu đều cho kết quả “bị loại trừ” đối với cả H1 lẫn H2; phân tích trên nửa dữ liệu thăm dò không phải là một phép kiểm tra thứ hai.
- **F36** (major, segment 200): “Không có khoảng” leaves the reader guessing what is missing from the subgroup result. The limitation is that no uncertainty interval or separate test is reported for that descriptive average.  
  Proposed fix: Đây là mức trung bình mô tả của một nhóm con, không có khoảng tin cậy và không được kiểm định riêng, nên không phải là kết quả xác nhận.
- **F37** (major, segment 202): In “làm thước đo tăng mà không có thay đổi đồng hồ nào, cũng như do…,” the final causes have no clear verb. The English says each listed factor could raise the measure without an actual clock change.  
  Proposed fix: <b>Điều gì khác làm thay đổi H2:</b> khoảng thời gian dài hơn từ khối liền trước đến khối cuối, hoặc ngắn hơn từ khối cuối đến khối kế tiếp, có thể làm thước đo tăng dù đồng hồ không thay đổi. Thay đổi về sức mạnh tính toán ở ranh giới chu kỳ, quy ước về thời điểm của nhóm khai thác hoặc mẫu khối, hay sai số ở một trong hai dấu thời gian lân cận cũng có thể làm thước đo tăng như vậy.
- **F38** (critical, segment 204): “Lần chạy thử đầu tiên” introduces the idea of a trial run into the account of the failed first attempt at the confirmation run.  
  Proposed fix: lần thử chạy đầu tiên
- **F39** (critical, segment 215): “Một đề xuất … sẽ chặn” presents the effect of the proposed rule change as a future fact. The English “would” makes it conditional on adoption.  
  Proposed fix: Nếu được thông qua, đề xuất thay đổi quy tắc <a href="https://bips.dev/54">Consensus Cleanup (BIP 54)</a> sẽ chặn cuộc tấn công đó
- **F40** (major, segment 217): “Cả hai phép kiểm tra … còn xa mức sẽ có ý nghĩa” makes the tests themselves sound inadequate or insignificant. It is the two estimated effects that fall well short of their preset benchmarks.  
  Proposed fix: Cả hai kết quả kiểm tra cơ chế điều chỉnh độ khó của Bitcoin đều thấp hơn nhiều so với ngưỡng tác động được coi là đáng kể
- **F41** (critical, segment 218): “Đã đặt trước là sẽ có ý nghĩa” makes the denominator sound like a forecast rather than a preset criterion.  
  Proposed fix: Mỗi kết quả được biểu thị theo tỷ lệ so với mức tác động nhỏ nhất mà chúng tôi đã định trước là đáng kể (100%)
- **F42** (critical, segment 220): “Tác động sẽ có ý nghĩa” reads as a future claim instead of defining what the 100% reference line represents.  
  Proposed fix: 100% = ngưỡng tác động được coi là đáng kể
- **F43** (major, segment 222): “Khối cuối bị ghi muộn hơn” can mean the block was written or recorded later. The quantity is the time written in the block.  
  Proposed fix: <tspan font-weight="650">Độ dịch về phía muộn hơn của dấu thời gian trong khối cuối (phép kiểm tra chính):</tspan> +74 giây (+18 đến +132 giây)
- **F44** (major, segment 224): “Khối cuối bị ghi muộn hơn” can mean the block was recorded later and reads as a categorical direction even though the estimate is negative. The label names a signed timestamp measure.  
  Proposed fix: <tspan font-weight="650">Độ dịch về phía muộn hơn của dấu thời gian trong khối cuối (nửa dữ liệu còn lại):</tspan> −48 giây (−103 đến +5 giây)
- **F45** (critical, segment 226): “Tác động sẽ có ý nghĩa” reads as a future claim instead of defining what the 100% reference line represents.  
  Proposed fix: 100% = ngưỡng tác động được coi là đáng kể
- **F46** (major, segment 229): “Khối cuối bị ghi muộn hơn” does not distinguish the time written in the block from when the block itself was recorded.  
  Proposed fix: Độ dịch về phía muộn hơn của dấu thời gian trong khối cuối
- **F47** (major, segment 233): “Khối cuối bị ghi muộn hơn” does not distinguish the signed timestamp measure from an assertion that the block itself was recorded later.  
  Proposed fix: Độ dịch về phía muộn hơn của dấu thời gian trong khối cuối
- **F48** (critical, segment 235): “Nửa chu kỳ còn lại” can refer to half of a single period. “Một phép kiểm tra là ‘bị loại trừ’” sounds as though the test itself was discarded, rather than its result being assigned an outcome label. The 100% line is also a preset criterion, not a future claim.  
  Proposed fix: Đường đứt nét ở 100% biểu thị mức tác động nhỏ nhất mà chúng tôi đã định trước là đáng kể. Kết quả được xếp loại “bị loại trừ” khi toàn bộ khoảng nằm bên trái đường đó. Các hàng màu cam là kết quả kiểm tra; các hàng màu xám là kết quả từ nửa số chu kỳ còn lại, được dùng để phân tích thăm dò trước.
- **F49** (major, segment 245): “Dấu thời gian cuối bị đẩy” does not say in which direction the shift is measured or make clear that the row reports the size of a shift, not a timestamp.  
  Proposed fix: Độ dịch về phía muộn hơn của dấu thời gian cuối (giây)
- **F50** (major, segment 251): “Dấu thời gian cuối bị đẩy” does not identify the signed shift being measured and can suggest an observed act of manipulation in this row.  
  Proposed fix: Độ dịch về phía muộn hơn của dấu thời gian cuối (giây)
- **F51** (critical, segment 256): The repeated “so với … so với” makes 1.6% sound like the unadjusted difference from the previous days’ trend. It is the last-day difference after subtracting the same measure from the middle of the period. The 5% figure is the comparison threshold.  
  Proposed fix: Sau khi lấy mức chậm lại của ngày cuối so với xu hướng của những ngày trước đó rồi trừ đi mức chênh lệch tính theo cùng cách ở giữa chu kỳ, kết quả trung bình là 1,6% (khoảng −0,7% đến +3,9%). Toàn bộ khoảng này nằm dưới ngưỡng 5% được coi là đáng kể.
- **F52** (critical, segment 262): “Tính đến việc sức mạnh tính toán tăng” treats growth as a fact rather than something the fitted line allows for. “Ngày cuối chạy vào khối đầu tiên” obscures that the plotted last day includes the interval ending at the next period’s first block.  
  Proposed fix: Replace “(đường này tính đến việc sức mạnh tính toán tăng trong chu kỳ)” with “(cách này cho phép tính đến khả năng sức mạnh tính toán tăng trong chu kỳ)”. Replace “Ngày cuối chạy vào khối đầu tiên của chu kỳ kế tiếp” with “Phép đo ngày cuối bao gồm cả khoảng thời gian từ khối cuối của chu kỳ đến khối đầu tiên của chu kỳ kế tiếp.”
- **F53** (critical, segment 265): “Dù thế nào, các con số trên toàn mạng vẫn nhỏ” can be read as an unconditional finding. The English says the figures would stay small in either of the two hypothetical scenarios.  
  Proposed fix: Trong cả hai giả định đó, các số liệu của toàn mạng sẽ vẫn nhỏ.
- **F54** (critical, segment 268): “Điều có thể phân biệt” weakens “what would tell these apart” to a possibility, erasing the distinction between the comparison that would distinguish the explanations and the behavior it could uncover.  
  Proposed fix: Để phân biệt các khả năng này: đối chiếu số khối và dấu thời gian của từng nhóm khai thác quanh mỗi lần điều chỉnh độ khó với thời điểm các khối đến do các nút khác ghi lại độc lập. Cách đó có thể phát hiện hành vi mà số liệu trung bình che khuất, nhưng không chứng minh được ý định.
- **F55** (critical, segment 276): “Nhiều pool triệt tiêu lẫn nhau, sẽ không hiện ra” obscures that the groups’ effects can cancel and their actions then be invisible to a network-wide measure.  
  Proposed fix: <b>Một thợ đào hay nhóm khai thác cụ thể đã làm gì.</b> Chúng tôi chỉ quan sát toàn mạng. Nếu một nhóm hành động riêng lẻ, hoặc nếu tác động của nhiều nhóm triệt tiêu lẫn nhau, số liệu toàn mạng sẽ không cho thấy những hành động đó.
- **F56** (major, segment 284): “Các coin bị phơi ra trước các cuộc tấn công” is a literal calque and leaves “coin” unglossed at first use. The English says the strategy puts separate pieces of bitcoin at risk of attack.  
  Proposed fix: và lập luận rằng chiến lược này khiến các coin có nguy cơ bị tấn công (mỗi coin là một phần bitcoin tách riêng)
- **F57** (major, segment 317): “Mức chậm của ngày cuối” reads as though the day itself slows. The measure is the slowdown in block production on that day.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-last-day-excess">Mức chậm lại của nhịp tạo khối vào ngày cuối trước khi điều chỉnh độ khó</a> <span class="muted">(phiên bản 1)</span>

## Could not verify

- Which charts are marked page-only, and how the supplied labels and captions appear in the rendered charts or embeds.
- Whether the Vietnamese title cited in segment 106 and the measure names in segments 317–318 match the wording on their linked pages; those pages were not supplied.
