# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `210fc54384feda7c9ee32992946411195cf648cd1401cad8961e7e793459af8e`; 28487 tokens in, 13846 out; about $0.10.

## Verdict

Only after the fixes below. The translation reverses or obscures the direction of the timestamp shift in several places, blurs the distinction between recorded timestamps and actual timing, and needs corrections to the methods, audit trail, and subscription disclosure.

## Findings

- **F1** (major, segment 1): “Đặt lại độ khó” omits Bitcoin, and “họ làm theo” sounds as though the miners are following instructions rather than acting on an incentive.  
  Proposed fix: Cơ chế điều chỉnh độ khó khai thác của Bitcoin tạo động cơ để thợ đào can thiệp. Không thấy dấu hiệu họ làm vậy
- **F2** (major, segment 2): “Làm chậm” leaves out what miners slow down, “dời đồng hồ” can mean moving a clock, and “hạ độ khó” can imply an absolute decrease rather than an easier reset than would otherwise occur.  
  Proposed fix: Từ năm 2009 đến năm 2026, không có bằng chứng cho thấy thợ đào Bitcoin giảm nhịp khai thác hoặc ghi dấu thời gian muộn hơn để độ khó sau lần điều chỉnh kế tiếp thấp hơn mức lẽ ra được áp dụng; không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (major, segment 4): “Cơ chế đặt lại của Bitcoin” omits what is reset: mining difficulty. “Họ làm theo” suggests compliance with instructions.  
  Proposed fix: Cơ chế điều chỉnh độ khó khai thác của Bitcoin tạo động cơ để thợ đào can thiệp. Không thấy dấu hiệu họ làm vậy
- **F4** (major, segment 5): “Hai tuần vừa qua kéo dài bao lâu” reads as the duration of a fixed calendar fortnight. The rule uses the actual elapsed time of the preceding mining period.  
  Proposed fix: Khoảng hai tuần một lần, Bitcoin điều chỉnh công việc này cho dễ hơn hoặc khó hơn, tùy vào thời gian thực tế để hoàn thành chu kỳ trước.
- **F5** (major, segment 7): “Kết luận” changes the result label from the glossary’s “phát hiện” to “conclusion.”  
  Proposed fix: Phát hiện trong một câu
- **F6** (critical, segment 8): “Không chậm lại đáng kể” can be read as a claim about statistical significance, whereas “meaningfully” refers to the size of the effect. “Thời gian được ghi hầu như không bị đẩy” does not clearly identify either the recorded timestamps or the direction of their small shift.  
  Proposed fix: <b>Qua 235 chu kỳ hai tuần kể từ năm 2009, chúng tôi không thấy dấu hiệu nào cho thấy thợ đào cùng làm điều đó: các khối không đến chậm hơn ở mức có ý nghĩa thực tiễn trước các lần điều chỉnh độ khó, và các dấu thời gian được ghi chỉ lệch rất ít về phía muộn hơn.</b>
- **F7** (major, segment 12): “Vị trí lẽ ra của nó” does not convey the counterfactual time against which the 74-second shift is measured.  
  Proposed fix: <b>Không có mức dịch dấu thời gian đủ lớn để có ý nghĩa thực tiễn:</b> dấu thời gian cuối của chu kỳ trung bình muộn hơn 74 giây so với thời điểm lẽ ra được ghi theo ước tính của chúng tôi, tức khoảng một phần tám ngưỡng 600 giây. Có thể đo được mức dịch nhỏ này, nhưng nó không phải là bằng chứng về thao túng có phối hợp.
- **F8** (major, segment 21): “Từ bỏ các khối của chính mình” can mean relinquishing blocks already mined. The cost is missing out on blocks the miner could have found while its machines are idle.  
  Proposed fix: Thợ đào tắt máy bỏ lỡ cơ hội tìm được khối trong thời gian máy ngừng chạy.
- **F9** (major, segment 24): “Ngày cuối của một chu kỳ sẽ kéo dài hơn” can be read as the calendar day itself becoming longer. The comparison is the time taken to mine the blocks in that part of the period.  
  Proposed fix: Nếu nhiều thợ đào giảm nhịp khai thác, các khối trong ngày cuối của chu kỳ sẽ mất nhiều thời gian hơn để được khai thác so với các ngày trước đó.
- **F10** (major, segment 26): “Đẩy một khối thêm hai giờ” makes the block itself sound delayed. What would remain allowed is dating a single block later.  
  Proposed fix: Việc ghi dấu thời gian của một khối muộn hơn hai giờ như thông thường vẫn sẽ được phép.
- **F11** (critical, segment 27): “Một ngày cuối chậm hơn xu hướng 5%” does not identify block timing as the quantity being compared. “Bị đẩy về phía trước” leaves the direction of the 600-second threshold unclear.  
  Proposed fix: Với việc giảm nhịp khai thác, ngưỡng là các khối trong ngày cuối đến chậm hơn xu hướng 5%; nếu các yếu tố khác không đổi, mức này sẽ làm độ khó kế tiếp giảm khoảng 0,36% (5% của một ngày trong mười bốn ngày). Với đồng hồ, ngưỡng là dấu thời gian dịch về phía muộn hơn trung bình 600 giây, khoảng thời gian thông thường giữa hai khối.
- **F12** (major, segment 30): In the chart’s alternative text, “ngày cuối chậm hơn” makes the day itself the measured quantity, and “dấu thời gian cuối bị đẩy” does not explain that the positive estimate represents a shift toward a later recorded time.  
  Proposed fix: Biểu đồ điểm và khoảng, trong đó mỗi ước tính được biểu thị theo tỷ lệ so với tác động nhỏ nhất có ý nghĩa. Nửa xác nhận: các khối trong ngày cuối đến chậm hơn +1,6% (−0,7% đến +3,9%); dấu thời gian cuối dịch về phía muộn hơn +74 giây (+18 đến +132 giây). Nửa dữ liệu khám phá: −0,8% và −48 giây. Đường đứt nét đánh dấu 100%.
- **F13** (major, segment 36): The repeated alternative text again labels the result as “ngày cuối chậm hơn” rather than slower blocks and leaves the direction of “dấu thời gian cuối bị đẩy” unclear.  
  Proposed fix: Biểu đồ điểm và khoảng, trong đó mỗi ước tính được biểu thị theo tỷ lệ so với tác động nhỏ nhất có ý nghĩa. Nửa xác nhận: các khối trong ngày cuối đến chậm hơn +1,6% (−0,7% đến +3,9%); dấu thời gian cuối dịch về phía muộn hơn +74 giây (+18 đến +132 giây). Nửa dữ liệu khám phá: −0,8% và −48 giây. Đường đứt nét đánh dấu 100%.
- **F14** (major, segment 42): “Một phép kiểm tra được xem là ‘bị loại trừ’” can be read as discarding the test. The English uses “ruled out” as the classification assigned to the result when the whole interval is below the threshold.  
  Proposed fix: Kết quả của một phép kiểm tra được xếp loại là "bị loại trừ" khi toàn bộ đoạn thẳng biểu thị khoảng 95% nằm bên trái đường đứt nét.
- **F15** (critical, segment 64): “Nằm trong khoảng 1,5% so với xu hướng” does not clearly say that about 1.5% is the maximum deviation from the trend, not a level expressed as a percentage of the trend.  
  Proposed fix: Xét từng ngày, đường biểu diễn của chu kỳ hai tuần gần như phẳng: không ngày nào lệch khỏi xu hướng của chu kỳ quá khoảng 1,5%.
- **F16** (major, segment 67): “Mỗi ngày ... đến chậm hơn hay nhanh hơn” makes a day sound like the thing that arrives, obscuring what the percentages describe.  
  Proposed fix: Biểu đồ đường cho thấy, vào từng ngày trong 14 ngày của một chu kỳ độ khó, các khối đến chậm hơn hay nhanh hơn bao nhiêu so với xu hướng của chu kỳ, tính trung bình trên 235 chu kỳ:
- **F17** (major, segment 73): The repeated alternative text “mỗi ngày ... đến chậm hơn hay nhanh hơn” again fails to identify block timing as the plotted quantity.  
  Proposed fix: Biểu đồ đường cho thấy, vào từng ngày trong 14 ngày của một chu kỳ độ khó, các khối đến chậm hơn hay nhanh hơn bao nhiêu so với xu hướng của chu kỳ, tính trung bình trên 235 chu kỳ:
- **F18** (critical, segment 79): “Chính ngày cuối cũng kéo lên (+1,4%)” can make +1.4% the amount by which the last day raises the fitted line. It is the descriptive last-day estimate relative to that line. Similarly, +1.6% is the test estimate after subtraction, not the mid-period measure. “Ngày cuối chạy sang khối đầu tiên” also obscures where the measurement ends.  
  Proposed fix: Khoảng đo của ngày cuối kết thúc tại khối đầu tiên của chu kỳ kế tiếp. Biểu đồ này mang tính mô tả và đo một đại lượng khác với phép kiểm tra: ở đây, ngày cuối chậm hơn 1,4% so với đường xu hướng tuyến tính được khớp với cả mười bốn ngày; chính dữ liệu của ngày cuối cũng kéo đường này lên. Trong phép kiểm tra, chúng tôi so ngày cuối với xu hướng của năm ngày trước đó rồi trừ đi cùng thước đo ở giữa chu kỳ, cho kết quả chậm hơn 1,6%. Đường đứt nét ở mức 5% là ngưỡng của phép kiểm tra, chỉ được vẽ để người đọc hình dung độ lớn.
- **F19** (critical, segment 85): “Khối cuối ... được ghi muộn hơn dự kiến 74 giây” can mean that the block itself was recorded or arrived late. The observation concerns the timestamp assigned to the block.  
  Proposed fix: Trung bình, dấu thời gian ghi trong khối cuối của chu kỳ muộn hơn dự kiến 74 giây (nhiều khả năng trong khoảng từ 18 đến 132 giây).
- **F20** (major, segment 86): “Các con số ... không được kiểm tra” can mean the figures were not checked for accuracy. The limitation is that no statistical test was performed on those era figures.  
  Proposed fix: Các con số này chỉ mô tả dữ liệu, không qua kiểm định thống kê, và các thời kỳ chỉ tương ứng gần đúng với những năm đó.
- **F21** (critical, segment 88): “Dịch về phía sau” suggests a backward shift. The chart measures how much later the recorded timestamp was.  
  Proposed fix: Mức dịch trung bình về phía muộn hơn của dấu thời gian cuối mỗi chu kỳ, tính bằng giây và phân theo thời kỳ, so với ngưỡng 600 giây mà chúng tôi đã đặt trước là mức dịch nhỏ nhất có ý nghĩa
- **F22** (critical, segment 89): “Mức dịch về phía sau” gets the direction of the chart’s measure wrong.  
  Proposed fix: Biểu đồ cột về mức dịch trung bình về phía muộn hơn của dấu thời gian cuối theo thời kỳ: đến năm 2012 là 35 giây (48 chu kỳ); 2013–17 là 73 giây (69 chu kỳ); 2018–21 là 32 giây (49 chu kỳ); 2022–26 là 131 giây (69 chu kỳ). Đường đứt nét đánh dấu 600 giây.
- **F23** (critical, segment 100): The repeated chart description again uses “mức dịch về phía sau” for a shift toward a later timestamp.  
  Proposed fix: Biểu đồ cột về mức dịch trung bình về phía muộn hơn của dấu thời gian cuối theo thời kỳ: đến năm 2012 là 35 giây (48 chu kỳ); 2013–17 là 73 giây (69 chu kỳ); 2018–21 là 32 giây (49 chu kỳ); 2022–26 là 131 giây (69 chu kỳ). Đường đứt nét đánh dấu 600 giây.
- **F24** (major, segment 111): “Các con số theo thời kỳ khác” can mean figures for other eras rather than different figures for the same eras. “Không được kiểm tra riêng” can also be read as lack of verification rather than lack of a separate test.  
  Proposed fix: Các thời kỳ đã được mô tả từ trước, nhưng không có phép kiểm định riêng cho từng thời kỳ. Nửa dữ liệu được khám phá trước cho các con số khác đối với cùng các thời kỳ đó.
- **F25** (critical, segment 120): “Nằm trong khoảng 2% so với xu hướng” does not clearly preserve the bound: in each half, the average last-day timing was no more than 2% away from trend.  
  Proposed fix: Tuy vậy, qua 470 chu kỳ kể từ tháng 12 năm 2009, thời gian khai thác các khối trong ngày cuối trước lần điều chỉnh độ khó lệch trung bình không quá 2% so với xu hướng ở cả hai nửa dữ liệu (−0,8% ở một nửa, +1,6% ở nửa kia).
- **F26** (major, segment 123): “Khoảng cách dài hơn vào khối cuối, hoặc ngắn hơn ra khỏi nó” does not identify the two time intervals that could explain the result without clock manipulation.  
  Proposed fix: Thước đo tăng nếu khoảng thời gian từ khối liền trước đến khối cuối dài hơn, hoặc nếu khoảng thời gian từ khối cuối đến khối kế tiếp ngắn hơn. Phần mềm khai thác hoặc quy ước của pool tại ranh giới giữa hai chu kỳ có thể tạo ra một trong hai tình huống đó.
- **F27** (major, segment 127): “Trao cho mỗi thợ đào một phần thưởng chung” reads as a payout made by the protocol. The shared benefit is that mining becomes easier, while the miners who slow down bear the cost themselves.  
  Proposed fix: Quy tắc điều chỉnh độ khó của Bitcoin tạo ra lợi ích chung cho mọi thợ đào nếu họ cùng giảm nhịp khai thác, nhưng ai giảm nhịp thì tự chịu chi phí.
- **F28** (major, segment 129): “Những điều chúng tôi không thể nói” can imply that the authors cannot disclose something. The heading is about what the study cannot determine.  
  Proposed fix: Những điều chúng tôi không thể xác định
- **F29** (major, segment 136): “Thời gian là nguyên nhân” and “tự định hình thời gian” turn the specific timing of blocks into an abstract claim about time.  
  Proposed fix: Trong nghiên cứu trước, nhịp xuất hiện của các khối là yếu tố tác động đến phí. Ở đây, câu hỏi là liệu chính thợ đào có tác động đến nhịp xuất hiện của các khối hoặc dấu thời gian ghi trong khối hay không.
- **F30** (major, segment 139): “Tính thời điểm khối hoặc dấu thời gian khác đi” suggests a difference in calculation. The question is about how pools time their blocks or assign timestamps.  
  Proposed fix: Quanh mỗi lần điều chỉnh độ khó hai tuần một lần, từng pool khai thác có chọn thời điểm tạo khối hoặc ghi dấu thời gian theo cách khác mà số liệu trung bình toàn mạng không thể hiện hay không?
- **F31** (critical, segment 140): “Mức dịch nhỏ về phía sau” changes the direction of the shift whose cause the authors want to investigate.  
  Proposed fix: Điều gì khiến dấu thời gian cuối của một chu kỳ dịch nhẹ về phía muộn hơn: phần mềm khai thác, đồng hồ của pool hay nguyên nhân nào khác?
- **F32** (major, segment 142): “Lần đặt lại ... là một trong những quy tắc” treats a single reset as a rule, and “đã bẻ quy tắc” suggests that miners broke the rule rather than took advantage of how it works.  
  Proposed fix: Nếu bạn nắm giữ hoặc sử dụng bitcoin, cơ chế điều chỉnh độ khó là một trong những quy tắc giúp duy trì nhịp khoảng một khối mỗi mười phút. Xét trung bình, nghiên cứu không thấy dấu hiệu thợ đào đã tận dụng quy tắc này để thu lợi ở mức có ý nghĩa kinh tế.
- **F33** (critical, segment 147): “Trong toàn bộ lịch sử của Bitcoin” implies exhaustive coverage of Bitcoin’s history. The English describes a study spanning that history without claiming that every period was included.  
  Proposed fix: Chúng tôi xem xét hành vi thông thường qua các giai đoạn trong lịch sử Bitcoin và không thấy mức dịch trung bình nào đủ lớn để có ý nghĩa.
- **F34** (major, segment 152): In “các nghiên cứu trước của chúng tôi mà chưa nghiên cứu nào kiểm tra,” the relative clause can attach to the earlier studies. It is the proposed connections that have not been tested.  
  Proposed fix: Đây là những mối liên hệ giữa kết quả này và các nghiên cứu trước của chúng tôi. Chưa có nghiên cứu nào kiểm tra những mối liên hệ này.
- **F35** (critical, segment 163): “Kèm thông báo về mọi hiệu chính” can imply that correction notices are included only with the weekly publication email. The English promises correction notices in addition to publication emails.  
  Proposed fix: Chúng tôi gửi một email mỗi tuần, nhưng chỉ vào những tuần có ấn phẩm mới. Ngoài ra, chúng tôi gửi thông báo về mọi đính chính.
- **F36** (major, segment 168): “Thời gian tiêu đề” does not identify the field as the timestamp in the block header. In the period formula, bare “chiều cao” also omits that the quantity is block height.  
  Proposed fix: Dữ liệu: dấu thời gian trong phần đầu của từng khối từ 1 đến 979.892, lấy từ nút của chính chúng tôi. Chu kỳ độ khó e = chiều cao khối ÷ 2.016
- **F37** (critical, segment 168): “Dữ liệu chu kỳ chẵn không bị giữ lại về mặt vật lý” can be read as saying the data were not retained. The disclosure is that they were not physically withheld from access, although no even-period results were computed before the freeze.  
  Proposed fix: Hai nửa dùng chung các dấu thời gian ở ranh giới: không có kết quả nào của các chu kỳ chẵn được tính trước khi giao thức được đóng băng, nhưng dữ liệu của các chu kỳ chẵn không được tách riêng để ngăn truy cập.
- **F38** (critical, segment 168): The H2 definition calls S “mức dịch về phía sau,” reversing the direction of the quantity defined by the formula.  
  Proposed fix: mức dịch về phía muộn hơn của t<sub>h</sub>
- **F39** (major, segment 168): “Giao thức đã cố định” does not use the fixed glossary wording for a formally frozen protocol.  
  Proposed fix: Replace both occurrences of “giao thức đã cố định” with “giao thức đã được đóng băng”, retaining capitalization at the start of a sentence.
- **F40** (major, segment 171): “Lãnh địa: Sự nổi lên” reads like a geographical or political label rather than a research category on emergence and coordination.  
  Proposed fix: Lĩnh vực: Hiện tượng nổi sinh và sự phối hợp
- **F41** (major, segment 173): “Giao thức đã cố định” and “trước khi cố định” obscure the formal freeze that dates the exploration-based detection benchmark and depart from the fixed wording.  
  Proposed fix: giao thức đã được đóng băng nêu 3,2% (0,032 theo logarit; 3,3% khi quy đổi chính xác) cho H1 và 78 giây cho H2, tính từ độ phân tán của nửa dữ liệu khám phá trước khi giao thức được đóng băng.
- **F42** (major, segment 174): “Được quyết định riêng” can mean that the decisions to run the two tests were made separately. Here the results are classified separately.  
  Proposed fix: <b>Hai phép kiểm tra,</b> với kết quả được phân loại riêng; không công bố hay áp dụng hiệu chỉnh cho nhiều phép kiểm tra.
- **F43** (critical, segment 176): “Tỷ lệ logarit” can mean a ratio of logarithms, and “phần trăm thời gian” can mean a share of total time. H1 is the logarithm of a ratio, converted on the page to a relative difference in duration.  
  Proposed fix: <b>Đơn vị:</b> H1 là logarit của một tỷ số (trang này quy đổi sang mức chênh lệch thời lượng tính bằng phần trăm: cận trên 0,0386 tương ứng với 3,94%); H2 tính bằng giây.
- **F44** (major, segment 178): “Bằng chứng sau này lặp lại, hạn định ... một phát hiện” does not clearly distinguish reproducing a finding from evidence that qualifies its scope.  
  Proposed fix: Trạng thái chỉ thay đổi khi bằng chứng sau này tái lập một phát hiện, làm rõ điều kiện hoặc giới hạn áp dụng của phát hiện đó, hoặc mâu thuẫn với phát hiện đó; báo cáo này không bao giờ được viết lại.
- **F45** (major, segment 182): “Hành vi bù trừ của từng pool” can suggest that each pool offsets its own actions. The unresolved possibility is that actions by different pools offset one another in the aggregate.  
  Proposed fix: Không có sự phối hợp có hệ thống và có ý nghĩa về mặt kinh tế quanh đồng hồ độ khó; vẫn chưa rõ liệu hành vi của các pool riêng lẻ có triệt tiêu lẫn nhau và qua đó che giấu các tác động nhỏ hơn hoặc đơn lẻ hay không.
- **F46** (major, segment 184): “Thời gian tiêu đề” obscures the distinction between block-header timestamps and observed arrival times. “Khoảng cách vào” and “khoảng cách ra” do not name the intervals used in the window and timestamp-shift definitions.  
  Proposed fix: <b>Chu kỳ độ khó:</b> 2.016 khối liên tiếp, bắt đầu tại chiều cao khối chia hết cho 2.016; độ khó được điều chỉnh tại khối đầu tiên của chu kỳ kế tiếp, dựa trên khoảng thời gian giữa khối đầu và khối cuối của chu kỳ. <b>Cửa sổ:</b> 144 khoảng thời gian liên tiếp giữa các khối, tính theo dấu thời gian trong phần đầu khối (không phải thời điểm khối đến quan sát được), tương đương khoảng một ngày; cửa sổ 14 kết thúc tại khối đầu tiên của chu kỳ kế tiếp, nên bao gồm khoảng thời gian từ khối cuối của chu kỳ đến khối đầu tiên được khai thác ở độ khó mới. <b>Mức vượt cuối:</b> cửa sổ cuối kéo dài hơn bao nhiêu (tính theo logarit) so với xu hướng của năm cửa sổ trước đó. <b>Placebo:</b> cùng thước đo ở giữa chu kỳ, khi không có lần điều chỉnh độ khó nào gần kề. <b>Mức dịch dấu thời gian:</b> một nửa hiệu giữa khoảng thời gian từ khối liền trước đến khối cuối và khoảng thời gian từ khối cuối đến khối kế tiếp (khoảng thứ hai được quy về độ khó cũ). Vì vậy, ghi dấu thời gian muộn hơn thời điểm thực sẽ làm thước đo tăng.
- **F47** (major, segment 186): “Câu hỏi được lập” says the question was drawn up, not that it was filed before being fast-tracked.  
  Proposed fix: Câu hỏi được đưa vào hồ sơ ngày 14 tháng 12 năm 2026 và được xử lý theo quy trình rút gọn.
- **F48** (critical, segment 188): “Trước 21:29” excludes 21:29 itself, whereas “by 21:29” gives an inclusive latest time.  
  Proposed fix: <b>14 tháng 12, chậm nhất lúc 21:29:</b> chỉ phân tích khám phá trên nửa lẻ, bằng bản nháp của mã phân tích (được báo cáo bên dưới).
- **F49** (major, segment 189): “Được phê duyệt và cố định” does not preserve the glossary label for the formal freeze recorded in the manifest.  
  Proposed fix: được phê duyệt và đóng băng trong một bản kê khai cũng liệt kê bảng khối và tệp dùng để chia dữ liệu thành hai nửa.
- **F50** (critical, segment 191): “Dừng trước khi ghi kết quả” leaves open whether the failed attempt wrote something other than results. The audit claim is that it stopped before writing output.  
  Proposed fix: lần thử dừng trước khi ghi bất kỳ dữ liệu đầu ra nào (do thiếu thư mục đầu ra).
- **F51** (major, segment 192): “Kết quả xác nhận duy nhất” can imply a single result, although there were two tests. The claim concerns the single recorded output of the confirmation run.  
  Proposed fix: Đây là đầu ra duy nhất được ghi lại của lần chạy xác nhận.
- **F52** (critical, segment 237): “Chưa được lặp lại” can mean no replication has been attempted. Here the shift was not reproduced across the two halves, and the exploration half is explicitly not a second test.  
  Proposed fix: Khoảng của H2 không chứa 0 ở nửa xác nhận nhưng chứa 0 ở nửa khám phá. Việc khoảng này không chứa 0 không phải là quy tắc quyết định đã được đóng băng, nên chúng tôi báo cáo đây là một mức dịch nhỏ, dưới ngưỡng và không được tái lập giữa hai nửa dữ liệu.
- **F53** (critical, segment 238): “Các dải chiều cao tại 225.000, 500.000 và 700.000” does not identify those values as the block-height cutoffs that define the eras.  
  Proposed fix: trong giai đoạn 2018 đến 2021 (các khối 500.000 đến 699.999; các thời kỳ được phân theo các mốc chiều cao khối 225.000, 500.000 và 700.000)
- **F54** (major, segment 239): “Khoảng cách vào khối đầu tiên” does not tell readers which extra interval is included in the last-12-block measure.  
  Proposed fix: Như với cửa sổ cuối, phép đo này bao gồm khoảng thời gian từ khối cuối của chu kỳ đến khối đầu tiên của chu kỳ kế tiếp.
- **F55** (major, segment 240): “Khoảng cách dài hơn vào khối cuối hoặc ngắn hơn ra khỏi nó” obscures which time intervals can raise H2 without a clock change.  
  Proposed fix: <b>Điều gì khác làm thay đổi H2:</b> khoảng thời gian dài hơn từ khối liền trước đến khối cuối, hoặc ngắn hơn từ khối cuối đến khối kế tiếp, làm thước đo tăng mà không cần có thay đổi nào ở đồng hồ. Thay đổi về sức mạnh tính toán ở ranh giới giữa hai chu kỳ, quy ước về thời điểm của pool hoặc mẫu khối, hay sai số ở một trong hai dấu thời gian lân cận cũng có thể làm thước đo tăng.
- **F56** (critical, segment 242): “Dừng trước khi ghi bất kỳ kết quả nào” is narrower than the disclosed audit fact that the first attempt wrote no output at all.  
  Proposed fix: dừng trước khi ghi bất kỳ dữ liệu đầu ra nào vì thư mục đầu ra không tồn tại; không có gì được in ra hay được xem.
- **F57** (major, segment 243): “Các cột chiều cao và thời gian” does not clearly identify the two published fields as block height and the time recorded for the block.  
  Proposed fix: chúng tôi công bố hai cột chiều cao khối và dấu thời gian của khối, là hai cột duy nhất mà mã phân tích đọc
- **F58** (critical, segment 245): “Chỉ thấy sau thêm vài lần halving” can read as an empirical observation. The claim about when mining gaps appear is a result of modelling.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç và Akar</a> dùng mô hình để xác định khi nào các khoảng trống khai thác phụ thuộc vào phí sẽ xuất hiện. Theo mô hình, không có khoảng trống nào trong điều kiện năm 2026 và chúng chỉ xuất hiện sau vài lần halving nữa.
- **F59** (major, segment 251): “Các nửa được chia” says that the halves were split, potentially suggesting a further subdivision. The audit step divided the original set of periods into two halves.  
  Proposed fix: Các chu kỳ được chia thành hai nửa trước khi xem dữ liệu (chu kỳ lẻ để khám phá, chu kỳ chẵn để xác nhận)
- **F60** (major, segment 255): “Được cố định” does not use the glossary wording for the formal protocol freeze in the audit trail.  
  Proposed fix: Giao thức, mã phân tích và các bài kiểm thử được đóng băng trong một bản kê khai đã được đóng dấu thời gian trên Bitcoin trước khi nửa dữ liệu xác nhận được mở ra
- **F61** (major, segment 265): “Rà soát AI bên ngoài, phương pháp và biên tập” can be read as a list of separate activities. Methods and editorial content were the subjects of the outside AI review.  
  Proposed fix: Rà soát AI bên ngoài về phương pháp và biên tập
- **F62** (major, segment 269): “Chiều cao và thời gian tiêu đề” does not accurately name the published block-height and block-header timestamp fields.  
  Proposed fix: bảng khối (chiều cao khối và dấu thời gian trong phần đầu của từng khối, lấy từ dữ liệu công khai trên chuỗi)
- **F63** (major, segment 271): “Được cố định trong bản kê khai” does not use the fixed term for the protocol’s formal freeze.  
  Proposed fix: được đóng băng trong bản kê khai
- **F64** (critical, segment 277): The measure’s name says “dịch về phía sau,” reversing the direction in “Forward shift.”  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-timestamp-shift">Mức dịch về phía muộn hơn của dấu thời gian cuối trước một lần điều chỉnh độ khó</a> <span class="muted">(phiên bản 1)</span>
- **F65** (major, segment 291): “Giải thích động cơ” can be read as explaining miners’ actual motivations. The English says the opening explains the incentive created by the rule, not a measured motive.  
  Proposed fix: phần mở đầu mới giải thích lợi ích kinh tế mà quy tắc này tạo ra cho thợ đào nếu họ cùng giảm nhịp khai thác

## Could not verify

- Whether the link text in segment 157 is the formal title of the linked methods note or a descriptive label. The linked page’s title is not supplied, so the glossary rule for citing an in-house page title cannot be checked there.
