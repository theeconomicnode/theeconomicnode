# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a6ae448d6c17ad1e1986651efc4f8c0bfe5e8483e5bd48d0c3260a12c34009d8`; 29633 tokens in, 11752 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs corrections to the headline and summary, several chart labels that obscure what was measured, and technical wording about the confirmation data. The fixes also keep measured timestamp shifts separate from evidence of deliberate manipulation.

## Findings

- **F1** (major, segment 1): “Độ khó của Bitcoin” makes difficulty itself the source of the incentive, rather than the difficulty reset. “Chưa thấy họ hành động” drops the link between the miners’ actions and that incentive.  
  Proposed fix: Việc điều chỉnh độ khó của Bitcoin tạo động lực để thợ đào can thiệp. Không có dấu hiệu họ làm vậy
- **F2** (critical, segment 2): “Để lần chỉnh độ khó tới dễ hơn” says the next adjustment would be easier, rather than that mining would be easier after it.  
  Proposed fix: Từ năm 2009 đến năm 2026, không có bằng chứng cho thấy thợ đào Bitcoin giảm tốc độ khai thác hoặc dịch dấu thời gian để việc khai thác dễ hơn sau lần điều chỉnh độ khó kế tiếp; không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (major, segment 5): “Mọi thợ đào đều chia sẻ việc khai thác dễ hơn” sounds as though miners share the work. The point is that they all get the benefit, even though only the miner who switches off gives up a chance at the reward.  
  Proposed fix: Việc tắt máy có cái giá của nó: thợ đào làm vậy mất cơ hội nhận phần thưởng trong thời gian tắt máy, trong khi sau đó việc khai thác trở nên dễ hơn đối với mọi thợ đào.
- **F4** (major, segment 8): “Các khối không chậm đi đáng kể” leaves the practical threshold unclear in this standalone finding, and “thời gian được ghi lại hầu như không bị đẩy” does not clearly describe a small shift toward later recorded timestamps.  
  Proposed fix: <b>Trong 235 chu kỳ hai tuần kể từ năm 2009, chúng tôi không thấy dấu hiệu nào cho thấy các thợ đào cùng làm cho việc khai thác ở chu kỳ kế tiếp dễ hơn: các khối không xuất hiện chậm đi đến mức có ý nghĩa thực tiễn, và các dấu thời gian ghi trong khối chỉ dịch rất nhẹ về phía muộn hơn.</b>
- **F5** (critical, segment 26): “Thêm đúng hai giờ, như thông thường” makes the allowance sound as though it applies to a shift of exactly two hours, or as though such a shift ordinarily occurs. The sentence is about what the ordinary rule would still allow.  
  Proposed fix: Việc ghi dấu thời gian của một khối muộn hơn hai giờ theo quy tắc thông thường vẫn được phép.
- **F6** (major, segment 30): In the standalone chart description, “ngày cuối chậm hơn” does not identify what slowed, “dấu thời gian cuối bị đẩy” reads as an alteration rather than an estimated shift, and “nửa khám phá” does not clearly identify the data split.  
  Proposed fix: Điều chỉnh độ khó của Bitcoin: biểu đồ chấm và khoảng, biểu thị mỗi ước tính theo tỷ lệ so với tác động nhỏ nhất có ý nghĩa thực tiễn. Nửa dữ liệu xác nhận: mức chậm lại của các khối trong ngày cuối +1,6% (−0,7% đến +3,9%); mức dịch của dấu thời gian cuối +74 giây (+18 đến +132 giây). Nửa dữ liệu khám phá: lần lượt −0,8% và −48 giây. Đường đứt nét đánh dấu 100%.
- **F7** (major, segment 32): “Ngày cuối chậm hơn” leaves the chart label unclear about what was slower: the arrival of blocks, not the day itself.  
  Proposed fix: <tspan font-weight="650">Mức chậm lại của các khối trong ngày cuối, nửa dữ liệu xác nhận:</tspan> +1,6% (−0,7% đến +3,9%)
- **F8** (major, segment 33): “Dấu thời gian cuối bị đẩy” reads as an alteration that occurred, rather than the name of the estimated shift plotted on this row.  
  Proposed fix: <tspan font-weight="650">Mức dịch của dấu thời gian cuối, nửa dữ liệu xác nhận:</tspan> +74 giây (+18 đến +132 giây)
- **F9** (major, segment 34): “Ngày cuối chậm hơn, nửa khám phá” leaves unclear both what slowed and which half of the data the label refers to.  
  Proposed fix: <tspan font-weight="650">Mức chậm lại của các khối trong ngày cuối, nửa dữ liệu khám phá:</tspan> −0,8% (−3,0% đến +1,5%)
- **F10** (major, segment 35): “Dấu thời gian cuối bị đẩy, nửa khám phá” reads as an alteration that occurred and does not clearly identify the exploration half of the data.  
  Proposed fix: <tspan font-weight="650">Mức dịch của dấu thời gian cuối, nửa dữ liệu khám phá:</tspan> −48 giây (−103 đến +5 giây)
- **F11** (major, segment 36): In the repeated chart description, “ngày cuối chậm hơn” does not identify what slowed, “dấu thời gian cuối bị đẩy” reads as an alteration rather than an estimated shift, and “nửa khám phá” does not clearly identify the data split.  
  Proposed fix: Điều chỉnh độ khó của Bitcoin: biểu đồ chấm và khoảng, biểu thị mỗi ước tính theo tỷ lệ so với tác động nhỏ nhất có ý nghĩa thực tiễn. Nửa dữ liệu xác nhận: mức chậm lại của các khối trong ngày cuối +1,6% (−0,7% đến +3,9%); mức dịch của dấu thời gian cuối +74 giây (+18 đến +132 giây). Nửa dữ liệu khám phá: lần lượt −0,8% và −48 giây. Đường đứt nét đánh dấu 100%.
- **F12** (major, segment 38): “Ngày cuối chậm hơn” leaves the chart label unclear about what was slower: the arrival of blocks, not the day itself.  
  Proposed fix: <tspan font-weight="650">Mức chậm lại của các khối trong ngày cuối, nửa dữ liệu xác nhận:</tspan> +1,6% (−0,7% đến +3,9%)
- **F13** (major, segment 39): “Dấu thời gian cuối bị đẩy” reads as an alteration that occurred, rather than the name of the estimated shift plotted on this row.  
  Proposed fix: <tspan font-weight="650">Mức dịch của dấu thời gian cuối, nửa dữ liệu xác nhận:</tspan> +74 giây (+18 đến +132 giây)
- **F14** (major, segment 40): “Ngày cuối chậm hơn, nửa khám phá” leaves unclear both what slowed and which half of the data the label refers to.  
  Proposed fix: <tspan font-weight="650">Mức chậm lại của các khối trong ngày cuối, nửa dữ liệu khám phá:</tspan> −0,8% (−3,0% đến +1,5%)
- **F15** (major, segment 41): “Dấu thời gian cuối bị đẩy, nửa khám phá” reads as an alteration that occurred and does not clearly identify the exploration half of the data.  
  Proposed fix: <tspan font-weight="650">Mức dịch của dấu thời gian cuối, nửa dữ liệu khám phá:</tspan> −48 giây (−103 đến +5 giây)
- **F16** (major, segment 49): “Ngày cuối chậm hơn” does not identify the pace of block arrivals as the quantity in the table.  
  Proposed fix: Mức chậm lại của các khối trong ngày cuối
- **F17** (major, segment 52): “Dấu thời gian cuối bị đẩy” reads as a claim of alteration rather than as the name of the estimated shift.  
  Proposed fix: Mức dịch của dấu thời gian cuối (giây)
- **F18** (major, segment 55): “Ngày cuối chậm hơn” does not identify the pace of block arrivals as the quantity in the table.  
  Proposed fix: Mức chậm lại của các khối trong ngày cuối
- **F19** (major, segment 58): “Dấu thời gian cuối bị đẩy” reads as a claim of alteration rather than as the name of the estimated shift.  
  Proposed fix: Mức dịch của dấu thời gian cuối (giây)
- **F20** (major, segment 67): “Mỗi ngày trong 14 ngày của một chu kỳ độ khó đến chậm hơn hay nhanh hơn” makes the days themselves the things arriving. The percentages describe the pace of block arrivals on each day.  
  Proposed fix: Điều chỉnh độ khó của Bitcoin: biểu đồ đường cho thấy các khối trong từng ngày của chu kỳ độ khó dài 14 ngày đến chậm hơn hay nhanh hơn bao nhiêu so với xu hướng của chu kỳ, tính trung bình trên 235 chu kỳ:
- **F21** (major, segment 73): “Mỗi ngày trong 14 ngày của một chu kỳ độ khó đến chậm hơn hay nhanh hơn” makes the days themselves the things arriving. The percentages describe the pace of block arrivals on each day.  
  Proposed fix: Điều chỉnh độ khó của Bitcoin: biểu đồ đường cho thấy các khối trong từng ngày của chu kỳ độ khó dài 14 ngày đến chậm hơn hay nhanh hơn bao nhiêu so với xu hướng của chu kỳ, tính trung bình trên 235 chu kỳ:
- **F22** (major, segment 79): “Thời gian 144 khối của ngày đó mất” is a literal rendering that can be read as saying the blocks were lost. The dot measures the time taken to produce them relative to the fitted trend.  
  Proposed fix: <b>Cách đọc:</b> mỗi chấm ứng với một ngày trong chu kỳ: thời gian cần để tạo 144 khối của ngày đó được so với đường xu hướng tuyến tính ước tính từ dữ liệu của cả mười bốn ngày (qua đó tính đến khả năng sức mạnh tính toán tăng trong chu kỳ).
- **F23** (major, segment 116): “Nửa khám phá (giây)” does not say what is measured in seconds and can read as a duration of exploration. The column gives the timestamp shift in the exploration half.  
  Proposed fix: Mức dịch trong nửa dữ liệu khám phá (giây)
- **F24** (critical, segment 168): “Các khối đến 977.759, 27 tháng 11 năm 2026, được đóng bởi khối 977.760” attaches the closing block to the blocks collectively. Block 977.760 closes the final confirmation period.  
  Proposed fix: các chu kỳ chẵn 16 đến 484 để xác nhận (235 chu kỳ; dữ liệu đến khối 977.759, ngày 27 tháng 11 năm 2026; khối 977.760 khép lại chu kỳ xác nhận cuối cùng)
- **F25** (critical, segment 168): “Không được tách riêng về mặt vật lý để ngăn truy cập” adds a purpose and can be read as leaving open whether the data were physically separated for some other reason. The disclosure simply says they were not physically withheld.  
  Proposed fix: không có kết quả nào của các chu kỳ chẵn được tính trước khi giao thức được đóng băng, nhưng dữ liệu của các chu kỳ chẵn không được tách riêng về mặt vật lý.
- **F26** (major, segment 168): “Các mục tiêu độ khó trong tiêu đề khối” calls the block header a title, although the same segment correctly identifies it as “phần đầu” when discussing timestamps.  
  Proposed fix: Tỷ lệ này không được đối chiếu với các mục tiêu độ khó ghi trong phần đầu khối;
- **F27** (major, segment 179): “Trừ giả dược” sounds like subtracting a medical placebo and obscures the defined mid-period reference measurement used in H1.  
  Proposed fix: Mức vượt của ngày cuối trừ đi giá trị đối chứng giữa chu kỳ (placebo) là 0,0155 (chậm hơn 1,56%; khoảng 95% -0,0074 đến 0,0386) trên 235 chu kỳ chẵn; cận trên thấp hơn ln 1,05.
- **F28** (major, segment 182): “Hành vi bù trừ của từng pool riêng lẻ” can be read as each pool compensating internally or deliberately. The unresolved possibility is that different pools’ actions offset one another.  
  Proposed fix: Không có sự phối hợp có hệ thống nào có ý nghĩa kinh tế quanh đồng hồ độ khó; vẫn chưa rõ liệu hành vi của các pool riêng lẻ có triệt tiêu tác động của nhau và qua đó che khuất các tác động nhỏ hơn hoặc đơn lẻ hay không.
- **F29** (critical, segment 185): “Định trước khi xem kết quả trên dữ liệu xác nhận” narrows the safeguard to not having seen the results. The English heading refers to fixing what to test before looking at the confirmation data.  
  Proposed fix: Những gì chúng tôi định kiểm tra trước khi xem dữ liệu xác nhận
- **F30** (major, segment 243): “Một bảng khối rộng hơn” can be read as a table covering more blocks. The contrast here is with the published extract containing only the two columns the analysis reads.  
  Proposed fix: phân tích đã được đóng băng đọc một bảng khối có nhiều cột hơn, lấy từ nghiên cứu về nguồn cung khối của chúng tôi;
- **F31** (major, segment 245): “Không thấy khoảng trống chiến lược nào” can mean that the authors found no gap in a strategy. The reported finding is that they found no mining gaps attributable to strategic delay.  
  Proposed fix: không phát hiện khoảng trống khai thác nào do thợ đào chủ động trì hoãn việc bắt đầu khai thác vì lý do chiến lược;
- **F32** (major, segment 246): “Tại các lần đặt lại độ khó của Bitcoin trên dữ liệu chuỗi” leaves “trên dữ liệu chuỗi” attached to the resets rather than to how earlier work would have tested for the two behaviors.  
  Proposed fix: Trong các công trình đã xem xét, chúng tôi không thấy phép kiểm tra nào dùng dữ liệu trên chuỗi để kiểm tra xem thợ đào có giảm tốc độ khai thác hoặc dịch dấu thời gian quanh các lần điều chỉnh độ khó của Bitcoin hay không;
- **F33** (major, segment 276): The link replaces the English title of the project’s cited measure entry with “Mức chậm của ngày cuối trước một lần đặt lại độ khó.” This removes the fixed English identifier rather than supplying a bracketed translation.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-last-day-excess">Last-day slowdown before a difficulty reset</a> [Mức chậm lại của các khối trong ngày cuối trước một lần điều chỉnh độ khó] <span class="muted">(phiên bản 1)</span>
- **F34** (major, segment 277): The link replaces the English title of the project’s cited measure entry with “Mức dịch về phía muộn hơn của dấu thời gian cuối trước một lần đặt lại độ khó.” The English identifier should remain alongside the bracketed translation.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-timestamp-shift">Forward shift of the last timestamp before a difficulty reset</a> [Mức dịch về phía muộn hơn của dấu thời gian cuối trước một lần điều chỉnh độ khó] <span class="muted">(phiên bản 1)</span>
- **F35** (major, segment 291): “Động cơ khiến thợ đào có thể muốn can thiệp” recasts the incentive created by the rule as a claim about what miners might want. The English revision note says the opening explains the incentive.  
  Proposed fix: phần mở đầu mới giải thích lợi ích kinh tế có thể thúc đẩy việc can thiệp,
- **F36** (major, segment 300): “Dấu hiệu” means a sign or piece of evidence, not a graphical mark. The disclosure says the plotted marks did not change.  
  Proposed fix: Không. Chỉ thay đổi tiêu đề, phụ đề, ghi chú và văn bản thay thế của biểu đồ; không có con số, dấu biểu diễn dữ liệu hay phát hiện nào thay đổi, và mọi đầu ra khi dựng lại đều giống hệt từng byte.

## Could not verify

- The supplied text does not establish whether the link label in segment 157 is the cited methods page’s official title or a descriptive navigation label.
- Rendered charts and tables, linked files, and archive copies were not supplied for inspection.
