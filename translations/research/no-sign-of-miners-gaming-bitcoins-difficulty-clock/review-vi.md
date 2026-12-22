# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-22; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `41d51c70ad37e539d397e1ceda2974fa89f0608e12e9ddaad1f60069c3682c89`; 41496 tokens in, 21082 out; about $0.15.

## Verdict

Only after the fixes below. The translation blurs the distinction between how quickly blocks were produced and what time was written on them, obscures some comparisons and limitations, and makes several standalone chart texts easier to misread than the English.

## Findings

- **F1** (major, segment 1): “Làm chậm nó” does not tell a standalone reader what would slow down.  
  Proposed fix: Thợ đào có thể cùng làm chậm nhịp tạo khối của Bitcoin. Họ có làm vậy không?
- **F2** (major, segment 2): “Thợ đào giảm nhịp hay dịch dấu thời gian” omits Bitcoin and does not say what slows or where the times are recorded. The slash in “nhỏ/đơn lẻ” also obscures the two alternative limitations.  
  Proposed fix: Trong giai đoạn từ năm 2009 đến năm 2026, không có bằng chứng cho thấy thợ đào Bitcoin đã làm chậm nhịp tạo khối hoặc ghi thời gian trên khối muộn hơn để việc khai thác dễ hơn sau lần điều chỉnh độ khó kế tiếp; không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (major, segment 4): “Làm nó chậm lại” leaves the headline's central action unclear.  
  Proposed fix: Thợ đào có thể cùng làm chậm nhịp tạo khối của Bitcoin. Họ có làm vậy không?
- **F4** (major, segment 5): “Kiểm tra thời gian trên toàn mạng” can mean checking a network clock; “sự đẩy thời gian được ghi” does not clearly identify the second quantity measured.  
  Proposed fix: Chúng tôi đã kiểm tra nhịp tạo khối và thời gian ghi trên các khối của toàn mạng. Xét trung bình, chúng tôi không thấy nhịp tạo khối chậm lại hay thời gian ghi trên khối dịch về phía muộn hơn đến mức có ý nghĩa.
- **F5** (major, segment 6): “Hai tuần vừa qua kéo dài bao lâu” sounds like timing a fixed calendar interval, rather than measuring how long the preceding mining period took.  
  Proposed fix: Bitcoin thêm một <a href="/glossary/#block">khối</a>, tức một lô giao dịch, khoảng mười phút một lần. Khoảng hai tuần một lần, Bitcoin điều chỉnh độ khó của việc khai thác (cuộc cạnh tranh để thêm khối và nhận phần thưởng) dựa trên thời gian cần để tạo các khối trong chu kỳ vừa qua. Chúng tôi gọi đó là lần đặt lại độ khó.
- **F6** (major, segment 9): “Trong thời gian toàn mạng” does not identify network-wide timing as the evidence being examined.  
  Proposed fix: Hồ sơ công khai của Bitcoin cho phép chúng tôi kiểm tra. Từ tháng 12 năm 2009 đến cuối tháng 11 năm 2026, chúng tôi lấy xen kẽ một chu kỳ hai tuần để kiểm tra rồi bỏ qua chu kỳ kế tiếp, tổng cộng 235 chu kỳ. Chúng tôi xem số liệu về thời gian trên toàn mạng có dấu hiệu nào cho thấy các thợ đào, xét chung, vẫn giảm nhịp khai thác hay không.
- **F7** (major, segment 12): “Khuôn mẫu” is normally a template, not an observed pattern. In this standalone finding it obscures what the averages did not show.  
  Proposed fix: <b>Xét trung bình trên toàn mạng trong 235 chu kỳ hai tuần của Bitcoin, không có biến động nào đủ lớn để có ý nghĩa và lặp lại thành quy luật, dù xét khoảng thời gian giữa các khối hay thời gian ghi trên các khối.</b>
- **F8** (major, segment 15): “Chỉ chậm hơn … vào ngày cuối của mỗi hai tuần” leaves what was slower unclear and can be read as a calendar comparison.  
  Proposed fix: Vào ngày cuối của mỗi chu kỳ hai tuần, nhịp tạo khối của Bitcoin chỉ chậm hơn trung bình 1,6% so với các ngày giữa chu kỳ. Mức đó chưa đủ để có ý nghĩa; chúng tôi đã đặt ngưỡng 5%.
- **F9** (critical, segment 16): “Khối cuối … được ghi muộn 74 giây” can mean that the block itself was recorded late. The finding concerns the time written on the block.  
  Proposed fix: Thời gian ghi trên các khối muộn hơn dự kiến bao nhiêu? Tính trung bình, thời gian ghi trên khối cuối mỗi chu kỳ hai tuần muộn hơn dự kiến 74 giây, trong khi ngưỡng chúng tôi đã đặt trước là 600 giây.
- **F10** (major, segment 17): “Một nhóm năm trông chậm hơn” makes the years themselves sound slower and leaves the measured quantity unstated.  
  Proposed fix: Trong một nhóm năm, nhịp tạo khối vào ngày cuối chu kỳ có vẻ chậm hơn: 5,1% ở nửa dữ liệu chúng tôi kiểm tra và 0,8% ở nửa còn lại. Chúng tôi không kiểm tra riêng nhóm năm đó.
- **F11** (critical, segment 23): “Không cho biết nhóm nào đã làm gì” can reduce the limitation to not knowing which group did what. The data cannot determine what any group did, even if the group is known.  
  Proposed fix: Một nhóm thợ đào vẫn có thể đã làm thay đổi giá trị trung bình, nhưng các dữ liệu này không cho biết một nhóm cụ thể nào đã làm gì.
- **F12** (major, segment 23): “Ghi sai ngày của các khối” narrows the recorded time to a calendar date.  
  Proposed fix: Một thay đổi quy tắc được đề xuất, <a href="https://bips.dev/54">BIP 54</a>, nhằm ngăn một kiểu tấn công trong đó các thợ đào nắm phần lớn sức mạnh tính toán ghi sai thời điểm trên các khối.
- **F13** (major, segment 25): “Các lô giao dịch … chậm hơn” can be read as a delay in processing the transactions in a batch, rather than a slower pace of adding batches.  
  Proposed fix: Nhịp thêm các lô giao dịch của Bitcoin chậm hơn thường lệ 1,4% vào ngày cuối chu kỳ 14 ngày
- **F14** (major, segment 26): “Các khối mới có chậm hơn” does not state what was slower, and “trung bình của 235 chu kỳ” can sound like the average length of a cycle.  
  Proposed fix: Gần cuối chu kỳ hai tuần, các khối mới có xuất hiện chậm hơn không? Số liệu trung bình theo từng ngày từ 235 chu kỳ
- **F15** (critical, segment 27): “Bitcoin chưa bao giờ chậm hơn” reads as a claim about Bitcoin's entire history, not about the 14 plotted day averages.  
  Proposed fix: Biểu đồ đường, mỗi ngày một điểm trong 14 ngày. Mỗi điểm là giá trị trung bình của ngày tương ứng trong 235 chu kỳ hai tuần. Xét các giá trị trung bình này, nhịp tạo khối của Bitcoin không ngày nào chậm hơn thường lệ quá 1,4%; ngày 14 chậm nhất. Đường nét đứt ở mức 5% chỉ để làm mốc so sánh.
- **F16** (major, segment 28): “Sẽ có ý nghĩa” reads like a future outcome in this standalone label. The label identifies the level that would count as meaningful.  
  Proposed fix: 5% = ngưỡng chậm lại được coi là có ý nghĩa
- **F17** (critical, segment 33): “Bitcoin chưa bao giờ chậm hơn” extends the finding beyond the 14 plotted day averages.  
  Proposed fix: Biểu đồ đường, mỗi ngày một điểm trong 14 ngày. Mỗi điểm là giá trị trung bình của ngày tương ứng trong 235 chu kỳ hai tuần. Xét các giá trị trung bình này, nhịp tạo khối của Bitcoin không ngày nào chậm hơn thường lệ quá 1,4%; ngày 14 chậm nhất. Đường nét đứt ở mức 5% chỉ để làm mốc so sánh.
- **F18** (major, segment 34): “Sẽ có ý nghĩa” reads like a future outcome rather than identifying the level that would count as meaningful.  
  Proposed fix: 5% = ngưỡng chậm lại được coi là có ý nghĩa
- **F19** (major, segment 39): “Đường thẳng đi qua cả mười bốn ngày” can sound as though the line passes through every plotted point. “Một sự chậm lại muộn” also obscures the condition: a slowdown toward the end of the cycle.  
  Proposed fix: <b>Cách đọc:</b> hãy nhìn điểm cuối cùng, ứng với ngày trước lần đặt lại độ khó. Điểm này ở mức +1,4% so với đường xu hướng thẳng tính từ số liệu của cả mười bốn ngày. Nếu nhịp tạo khối chậm lại vào cuối chu kỳ, điểm đó có xu hướng cao hơn, dù đường xu hướng hấp thụ một phần mức tăng. Đường nét đứt ở mức 5% chỉ để làm mốc so sánh. Phép kiểm tra chính thức, dùng cách đo khác, cho kết quả 1,6%.
- **F20** (major, segment 45): “Trừ cùng phép so sánh” says to subtract a comparison procedure rather than the difference calculated by that procedure.  
  Proposed fix: Sau khi trừ đi mức chênh lệch tính theo cùng cách ở giữa chu kỳ, kết quả là −0,8% ở một nửa và +1,6% ở nửa kia; cả hai đều lệch không quá 2%.
- **F21** (critical, segment 46): “Nằm trong khoảng 1,5%” turns the approximate bound in “within about 1.5%” into a fixed range.  
  Proposed fix: Xét từng ngày, đường biểu diễn của chu kỳ hai tuần gần như phẳng: không ngày nào lệch khỏi xu hướng của chu kỳ quá khoảng 1,5%.
- **F22** (critical, segment 47): “Khối cuối … được ghi muộn hơn dự kiến” can describe a delay in recording the block, rather than a later value written on it.  
  Proposed fix: Tính trung bình, thời gian ghi trên khối cuối mỗi chu kỳ muộn hơn dự kiến 74 giây, tức khoảng một phần tám ngưỡng 600 giây được coi là có ý nghĩa.
- **F23** (critical, segment 48): “Các khối … bị ghi muộn” can mean the blocks themselves were recorded late. It also suggests an intervention that the chart does not establish.  
  Proposed fix: Thời gian ghi trên khối cuối chu kỳ của Bitcoin muộn hơn dự kiến từ 32 đến 131 giây
- **F24** (major, segment 49): “Khối khép lại mỗi hai tuần, số giây muộn trung bình” does not tell a standalone reader whether the block arrived late or carried a later recorded time.  
  Proposed fix: Theo nhóm năm: số giây trung bình mà thời gian ghi trên khối cuối mỗi chu kỳ hai tuần của Bitcoin muộn hơn dự kiến
- **F25** (critical, segment 50): “Khối … được ghi muộn trung bình” attaches the four delays to the act of recording the block, rather than to the time written on it.  
  Proposed fix: Biểu đồ cột. Thời gian ghi trên khối cuối mỗi chu kỳ hai tuần của Bitcoin muộn hơn dự kiến trung bình 35 giây tính đến năm 2012, 73 giây trong giai đoạn từ 2013 đến 2017, 32 giây từ 2018 đến 2021 và 131 giây từ 2022 đến 2026. Đường nét đứt ở mức 600 giây đánh dấu ngưỡng có ý nghĩa. Mọi cột đều thấp hơn ngưỡng này nhiều.
- **F26** (major, segment 51): “Mức dịch sẽ có ý nghĩa” neither identifies what shifts nor clearly labels 600 seconds as the threshold.  
  Proposed fix: 600 giây = ngưỡng dịch chuyển dấu thời gian có ý nghĩa
- **F27** (critical, segment 61): “Khối … được ghi muộn trung bình” attaches the four delays to the act of recording the block, rather than to the time written on it.  
  Proposed fix: Biểu đồ cột. Thời gian ghi trên khối cuối mỗi chu kỳ hai tuần của Bitcoin muộn hơn dự kiến trung bình 35 giây tính đến năm 2012, 73 giây trong giai đoạn từ 2013 đến 2017, 32 giây từ 2018 đến 2021 và 131 giây từ 2022 đến 2026. Đường nét đứt ở mức 600 giây đánh dấu ngưỡng có ý nghĩa. Mọi cột đều thấp hơn ngưỡng này nhiều.
- **F28** (major, segment 62): “Mức dịch sẽ có ý nghĩa” neither identifies what shifts nor clearly labels 600 seconds as the threshold.  
  Proposed fix: 600 giây = ngưỡng dịch chuyển dấu thời gian có ý nghĩa
- **F29** (critical, segment 72): “Các thời gian được ghi ở gần đó” can mean nearby clock values rather than times recorded on neighboring blocks. “Thời gian thực” can mean real-time processing rather than the actual time of the block. This obscures the measurement limitation.  
  Proposed fix: “Muộn hơn dự kiến” được tính bằng cách đối chiếu với thời gian ghi trên các khối lân cận, chứ không phải với thời điểm thực tế.
- **F30** (critical, segment 81): “Dù thế nào, các số liệu toàn mạng vẫn nhỏ” reads as an assertion about the observed figures rather than the consequence of either hypothetical scenario.  
  Proposed fix: Nếu xảy ra một trong hai tình huống giả định đó, các số liệu toàn mạng vẫn sẽ cho thấy tác động nhỏ.
- **F31** (major, segment 82): “Pool” is introduced without explanation, and “ai có thể hành động” can ask who is capable of acting rather than whose behavior might be hidden by the average.  
  Proposed fix: Mức dịch nhỏ của dấu thời gian cũng không nhất thiết là do ai đó chỉnh đồng hồ. Phần mềm khai thác hoặc quy ước của các nhóm khai thác (pool) vào cuối chu kỳ có thể tạo ra mức dịch đó. Câu hỏi vẫn bỏ ngỏ: ai có thể đang tác động đến nhịp tạo khối hoặc thời gian ghi trên khối mà số liệu trung bình không cho thấy?
- **F32** (major, segment 84): “Tính thời gian của 144 khối” can mean retrieving their timestamps rather than measuring their combined duration. “Trừ cùng phép so sánh” obscures that the resulting mid-period difference is what is subtracted.  
  Proposed fix: Để kiểm tra sự chậm lại, chúng tôi đo thời lượng của 144 khối vào ngày cuối rồi so nhịp tạo khối đó với nhịp trong năm ngày trước. Sau đó, chúng tôi trừ đi mức chênh lệch tính theo cùng cách ở giữa chu kỳ, khi còn xa lần đặt lại độ khó (<a href="/glossary/#last-day-slowdown">định nghĩa</a>).
- **F33** (major, segment 85): “Khoảng cách đi vào khối cuối” and “khoảng cách đi ra khỏi nó” are literal calques that do not identify the time intervals being compared.  
  Proposed fix: Để kiểm tra dấu thời gian, chúng tôi so khoảng thời gian từ khối liền trước đến khối cuối với khoảng thời gian từ khối cuối đến khối kế tiếp. Nếu thời gian ghi trên khối cuối quá muộn, khoảng thứ nhất dài hơn và khoảng thứ hai ngắn hơn (<a href="/glossary/#timestamp-shift">định nghĩa</a>). Cách này so sánh các khoảng chênh giữa những thời điểm ghi trên khối; nó không cho biết khối thực sự đến lúc nào hay đồng hồ đã bị chỉnh lệch bao nhiêu.
- **F34** (critical, segment 91): “Có thể bị đặt sớm hơn” implies that the earlier timestamp was actively set. The English only says it may lag behind the network clock.  
  Proposed fix: <b>Thời gian chính xác.</b> Dấu thời gian của một khối có thể được đặt muộn hơn giờ trên đồng hồ của mạng tới khoảng hai giờ; dấu thời gian đó cũng có thể sớm hơn giờ trên đồng hồ ấy. Mức cho phép đó không phải là sai số đo được, và sai số ở hai đầu của một ngày không nhất thiết triệt tiêu nhau.
- **F35** (major, segment 95): “Từng pool” is unexplained in the standalone question, and “chọn thời điểm tạo khối” suggests pools can choose exactly when a block is produced.  
  Proposed fix: Quanh lần điều chỉnh độ khó hai tuần một lần của Bitcoin, từng nhóm khai thác có thay đổi nhịp tạo khối hoặc cách ghi dấu thời gian theo cách mà số liệu trung bình toàn mạng che khuất không?
- **F36** (major, segment 96): “Mức dịch nhỏ về phía muộn hơn ở dấu thời gian cuối của một chu kỳ” and bare “pool” leave the subject and measurement hard to place when the question is read independently.  
  Proposed fix: Điều gì khiến thời gian ghi trên khối cuối một chu kỳ độ khó của Bitcoin muộn hơn đôi chút: phần mềm khai thác, đồng hồ của nhóm khai thác hay một nguyên nhân khác?
- **F37** (major, segment 99): “Mất các khối của chính mình” can mean miners lose blocks they already mined. The cost is foregoing blocks they could have mined while their machines are off.  
  Proposed fix: Thợ đào tắt máy bỏ lỡ cơ hội khai thác khối trong thời gian máy ngừng chạy, và phần lớn lợi ích thuộc về những người còn lại.
- **F38** (major, segment 101): “Đo thời gian trung bình toàn mạng” and “sự đẩy trung bình” do not identify the timing measurements or what was shifted.  
  Proposed fix: Chúng tôi đo nhịp tạo khối và thời gian ghi trên các khối trong các chu kỳ đã kiểm tra. Xét trung bình trên toàn mạng, chúng tôi không thấy dấu thời gian dịch về phía muộn hơn đến mức có ý nghĩa.
- **F39** (major, segment 107): In the cited title, “Bitcoin đôi khi chạy chậm” makes the historical observation sound like a standing claim and does not make clear what ran slow.  
  Proposed fix: Khi các khối đến chậm hơn gần cuối một chu kỳ vì những lý do thợ đào không kiểm soát, phí có tăng như sau các đợt chậm lại khác không? <span class="muted">Liên quan đến <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did?</a> [Bitcoin từng có lúc tạo khối chậm hơn. Khi đó, phí có tăng không?].</span>
- **F40** (critical, segment 119): “Khối cuối được ghi muộn bao nhiêu” can mean when the block was recorded, not how late its recorded time was.  
  Proposed fix: Nói đơn giản: với mỗi chu kỳ hai tuần, chúng tôi đo nhịp tạo khối chậm đi bao nhiêu vào ngày cuối và thời gian ghi trên khối cuối muộn hơn dự kiến bao nhiêu, rồi so từng kết quả với ngưỡng có ý nghĩa của thước đo tương ứng. Cả hai đều thấp hơn ngưỡng của mình nhiều. Dưới đây là phần chi tiết, tiếp theo là kết quả đầy đủ.
- **F41** (critical, segment 121): “Dữ liệu chu kỳ chẵn không bị giữ lại về mặt vật lý” can mean the data were not retained in storage. The disclosure is that the data were not physically withheld from access.  
  Proposed fix: Không có kết quả nào của các chu kỳ chẵn được tính trước khi đóng băng, nhưng dữ liệu của các chu kỳ chẵn không được cất riêng ngoài tầm truy cập của nhóm nghiên cứu.
- **F42** (major, segment 121): “Trừ một đường thẳng … tại cửa sổ 14” makes the line itself the quantity subtracted. The calculation subtracts its fitted value at that window.  
  Proposed fix: Mức vượt cuối = logarit tự nhiên của thời lượng cửa sổ cuối trừ đi giá trị tại cửa sổ 14 của đường xu hướng thẳng được khớp theo các cửa sổ 9 đến 13; placebo = tính tương tự tại cửa sổ 7, dùng các cửa sổ 2 đến 6; D1 = mức vượt cuối − placebo.
- **F43** (critical, segment 121): “Chạm giới hạn ¼–4” does not clearly distinguish being at a boundary from having the clamp applied. “Ở mức tối thiểu một giây” can likewise suggest an unspecified value of at least one second rather than a replacement of exactly one second.  
  Proposed fix: Không có chu kỳ xác nhận nào mà tỷ lệ phải bị chặn ở cận ¼ hoặc 4 (một chu kỳ khám phá có áp dụng giới hạn này). Mã thay mọi thời lượng cửa sổ không dương bằng một giây; không cửa sổ nào ở cả hai nửa cần đến bước này.
- **F44** (critical, segment 121): In “chậm hơn 1,6%, bị loại trừ” and “74 giây … bị loại trừ”, the wording can make the reported estimates themselves sound ruled out. “Cả hai sẽ được đọc” also fails to state clearly that applying the classification to the exploration figures is hypothetical.  
  Proposed fix: Kết quả (xác nhận): H1 D1 = 0,0155 (khoảng 95% từ −0,0074 đến 0,0386), tương ứng với mức chậm hơn 1,6%; H2 D2 = 74 giây (18 đến 132 giây). Cả H1 và H2 đều được xếp vào loại “bị loại trừ”. Khám phá: H1 −0,0080, H2 −48 giây; nếu áp dụng cùng quy tắc phân loại, cả hai cũng sẽ được xếp vào loại “bị loại trừ”.
- **F45** (major, segment 127): “Công suất 80%” can be read as physical or computing power in this article. It refers to statistical power.  
  Proposed fix: <b>Khả năng phát hiện</b> (mốc 2,8 sai số chuẩn, tương ứng xấp xỉ với lực kiểm định 80%, chứ không phải giá trị chính xác của lực kiểm định theo các quy tắc phân loại kết quả)
- **F46** (critical, segment 127): “Cùng con số” says the frozen analysis reports identical numbers, but it reports the same metric recalculated from the confirmation half, with different values.  
  Proposed fix: Phân tích đã đóng băng cũng báo cáo các mức phát hiện được tính theo cùng cách từ độ phân tán của chính nửa xác nhận: 3,4% (0,033 theo logarit) và 80 giây.
- **F47** (major, segment 132): “Những gì chuỗi cho thấy” introduces the glossary term “chuỗi” without saying which record it refers to or glossing it on first use.  
  Proposed fix: Một quan sát đếm những gì thể hiện trên chuỗi khối công khai của Bitcoin (blockchain).
- **F48** (major, segment 136): “Hành vi bù trừ lẫn nhau của từng pool” can be read as offsetting behavior within each pool, rather than behavior by different pools whose effects may cancel.  
  Proposed fix: Chưa xác định liệu hành vi của các nhóm khai thác riêng lẻ có triệt tiêu tác động của nhau và qua đó che khuất các tác động nhỏ hơn hoặc đơn lẻ hay không.
- **F49** (major, segment 140): “Từ thời gian khối” can refer to individual timestamps rather than the intervals from which computing power is inferred.  
  Proposed fix: Các khối xuất hiện ngẫu nhiên, nên chúng tôi suy ra sức mạnh tính toán từ khoảng thời gian giữa các khối thay vì quan sát trực tiếp sức mạnh tính toán.
- **F50** (critical, segment 141): “Có thể bị đặt sớm hơn” implies an active setting of the earlier timestamp. The English only says it may lag behind the network clock.  
  Proposed fix: <b>Thời gian chính xác.</b> Dấu thời gian của một khối có thể được đặt muộn hơn giờ trên đồng hồ của mạng tới khoảng hai giờ; dấu thời gian đó cũng có thể sớm hơn giờ trên đồng hồ ấy. Mức cho phép đó không phải là sai số đo được, và sai số ở hai đầu của một ngày không nhất thiết triệt tiêu nhau.
- **F51** (critical, segment 144): In “sẽ làm nó tăng”, “nó” can refer to the timestamp itself. The definition says that the later timestamp raises the derived measure.  
  Proposed fix: <b>Mức dịch dấu thời gian:</b> một nửa hiệu giữa khoảng thời gian từ khối liền trước đến khối cuối và khoảng thời gian từ khối cuối đến khối kế tiếp (khoảng thứ hai được quy về độ khó cũ). Nếu dấu thời gian được ghi muộn hơn thời điểm thực tế, giá trị của thước đo này sẽ tăng.
- **F52** (major, segment 147): “Câu hỏi này được đăng ký” can be mistaken for formal preregistration. “Chiều cao và thời gian” also translates the names of the two data columns, which the glossary requires keeping in English.  
  Proposed fix: <b>Trích xuất:</b> bảng khối được thu thập cho <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">nghiên cứu của chúng tôi về phí và nguồn cung khối</a>, trước khi câu hỏi này được đưa vào hồ sơ. Phân tích chỉ đọc hai cột của bảng: height và time.
- **F53** (major, segment 149): “Tái tạo cả hai nửa từng byte một” can mean reconstructing the input data. The byte-for-byte claim concerns the analysis output for each half.  
  Proposed fix: Chạy tập lệnh đã đóng băng trên bảng đã công bố sẽ tái tạo kết quả của cả hai nửa, khớp từng byte.
- **F54** (critical, segment 150): “Chiều cao chia hết cho 2.016, trừ một” can be read as saying the last block's height is divisible by 2.016. It is one less than a multiple of 2.016. The calque “khoảng cách đi vào và đi ra” also hides what the three timestamps can verify.  
  Proposed fix: Bất kỳ trình khám phá khối nào cũng hiển thị thời gian ghi trên khối cuối của một chu kỳ (có chiều cao khối bằng một bội số của 2.016 trừ đi một) và trên hai khối liền kề. Ba giá trị này cho biết khoảng thời gian từ khối liền trước đến khối cuối và từ khối cuối đến khối kế tiếp, nhưng chưa đủ để tính toàn bộ thước đo dấu thời gian.
- **F55** (major, segment 169): “Kích thước phát hiện được” and “công suất 80%” can suggest a physical size and physical power. This table column gives a detectable effect size at an approximate statistical benchmark.  
  Proposed fix: Mức tác động có thể phát hiện (mốc 2,8 sai số chuẩn, tương ứng xấp xỉ với lực kiểm định 80%)
- **F56** (critical, segment 207): “Không phải là một quyết định đóng băng riêng” confuses a decision already made with a decision criterion fixed in advance. The limitation is that excluding zero was not a separate prespecified decision criterion.  
  Proposed fix: Khoảng của H2 không chứa số không ở nửa xác nhận, nhưng chứa số không ở nửa khám phá. Việc khoảng này không chứa số không không phải là một tiêu chí phân loại riêng đã được ấn định trước, nên chúng tôi chỉ báo cáo một mức dịch nhỏ dưới ngưỡng mà nửa khám phá không cho thấy, chứ không coi đó là một thay đổi đồng hồ đã được xác lập hay một nguyên nhân đã biết.
- **F57** (critical, segment 208): “Các thời kỳ là khoảng chiều cao tại 225.000, 500.000 và 700.000” does not tell readers that those three heights are cutoffs defining the ranges.  
  Proposed fix: <b>Một thời kỳ trên 5% theo thước đo H1:</b> trong giai đoạn từ 2018 đến 2021 (các khối 500.000 đến 699.999; các thời kỳ được phân chia theo các mốc chiều cao khối 225.000, 500.000 và 700.000)
- **F58** (major, segment 210): “Khoảng cách … đi vào khối cuối hoặc … đi ra khỏi nó” does not communicate the time intervals. “Khoảng cách khối thực tế” is likewise unclear.  
  Proposed fix: Dùng “khoảng thời gian từ khối liền trước đến khối cuối dài hơn hoặc khoảng thời gian từ khối cuối đến khối kế tiếp ngắn hơn” cho vế đầu và “thay đổi thực tế về khoảng thời gian giữa các khối ở ranh giới chu kỳ” cho vế sau.
- **F59** (major, segment 213): “Cho kết quả giống hệt ở cả hai nửa” can mean that the halves produce the same results as each other. The claim is reproducibility within each half. The column names should also remain in English.  
  Proposed fix: Chúng tôi công bố hai cột height và time, cũng là hai cột duy nhất được dùng trong phân tích. Chạy lại phân tích với hai cột này tái tạo chính xác kết quả đã có của từng nửa dữ liệu.
- **F60** (major, segment 215): “Các coin … bị lộ trước các cuộc tấn công” suggests disclosure or a breach that took place. The earlier work argued that the strategy puts coins at risk.  
  Proposed fix: Và lập luận rằng chiến lược này khiến các coin (những phần bitcoin riêng biệt) có nguy cơ bị tấn công; họ không xem dữ liệu trên chuỗi.
- **F61** (critical, segment 215): “Đề xuất … sẽ giới hạn” states the proposed limit as a future fact. The English describes what the proposal would do if adopted.  
  Proposed fix: Thay “<a href="https://bips.dev/54">Đề xuất Consensus Cleanup (BIP 54)</a> sẽ giới hạn” bằng “Nếu được thông qua, <a href="https://bips.dev/54">đề xuất Consensus Cleanup (BIP 54)</a> sẽ giới hạn”.
- **F62** (major, segment 216): “Tại các lần đặt lại độ khó của Bitcoin trên dữ liệu chuỗi” can attach “trên dữ liệu chuỗi” to the resets rather than to the tests the authors looked for.  
  Proposed fix: Trong số các công trình đã xem, chúng tôi không thấy công trình nào dùng dữ liệu trên chuỗi để kiểm tra việc giảm nhịp tạo khối hoặc dịch dấu thời gian về phía muộn hơn quanh các lần đặt lại độ khó của Bitcoin.
- **F63** (major, segment 221): “Mất các khối của chính mình” can mean losing blocks already mined, rather than foregoing the opportunity to mine while the machines are off.  
  Proposed fix: Một thợ đào tắt máy bỏ lỡ cơ hội khai thác khối trong thời gian máy ngừng chạy. Việc khai thác dễ hơn sau đó mang lại lợi ích cho mọi thợ đào, kể cả những người vẫn tiếp tục khai thác.
- **F64** (major, segment 226): “Ngày” is narrower than the block timestamps at issue, and “đẩy một khối” suggests changing when the block itself arrives.  
  Proposed fix: Dùng “dấu thời gian” thay cho “ngày” khi nói về giá trị ghi trên khối. Thay câu về mức hai giờ bằng: “Việc dịch dấu thời gian của một khối về phía muộn hơn hai giờ theo quy tắc thông thường vẫn được phép.”
- **F65** (critical, segment 227): “Bị đẩy tới trung bình 600 giây” can mean a timestamp was moved to a value of 600 seconds or by up to that amount. The threshold is a mean forward shift of 600 seconds.  
  Proposed fix: Với dấu thời gian, ngưỡng là mức dịch trung bình 600 giây về phía muộn hơn, bằng khoảng thời gian thông thường giữa hai khối.
- **F66** (major, segment 228): “Độ trễ thời gian được ghi” can be read as a measured delay in the arrival or recording of blocks. The chart's second result concerns the time written on blocks.  
  Proposed fix: Nhịp tạo khối của Bitcoin chậm đi và thời gian ghi trên khối muộn hơn, nhưng cả hai mức đều thấp hơn nhiều so với ngưỡng có ý nghĩa tương ứng
- **F67** (major, segment 229): “Phần trăm kích thước sẽ có ý nghĩa” obscures the denominator and can suggest a physical size.  
  Proposed fix: Trong 235 chu kỳ được kiểm tra, mỗi kết quả đạt bao nhiêu phần trăm ngưỡng có ý nghĩa của chính thước đo đó
- **F68** (critical, segment 230): “Một phần trăm của vạch đích riêng” reads as one percent. Each bar instead shows the fraction of its own threshold reached by that result.  
  Proposed fix: Mỗi cột cho biết kết quả đạt bao nhiêu phần trăm ngưỡng có ý nghĩa đã đặt trước cho thước đo đó. Đường nét đứt ở 100% đánh dấu các ngưỡng này. Mức chậm lại của nhịp tạo khối đạt 32% ngưỡng tương ứng; mức muộn của thời gian ghi trên khối đạt 12% ngưỡng tương ứng. Hai thước đo dùng đơn vị khác nhau, nên không so sánh trực tiếp hai tỷ lệ này.
- **F69** (major, segment 231): “Tác động sẽ có ý nghĩa” reads like a future outcome and obscures what 100% denotes.  
  Proposed fix: 100% = ngưỡng tác động có ý nghĩa
- **F70** (major, segment 233): “Khối cuối bị ghi muộn hơn” can imply that someone recorded the block late. The value and interval describe its recorded time.  
  Proposed fix: <tspan font-weight="650">Chênh lệch giữa thời gian ghi trên khối cuối và thời gian dự kiến (phép kiểm tra chính):</tspan> +74 giây (+18 đến +132 giây)
- **F71** (major, segment 235): “Khối cuối bị ghi muộn hơn” implies a late recording and makes the negative estimate hard to interpret. The measure is a signed difference in recorded time.  
  Proposed fix: <tspan font-weight="650">Chênh lệch giữa thời gian ghi trên khối cuối và thời gian dự kiến (nửa dữ liệu còn lại):</tspan> −48 giây (−103 đến +5 giây)
- **F72** (critical, segment 236): “Một phần trăm của vạch đích riêng” reads as one percent. Each bar instead shows the fraction of its own threshold reached by that result.  
  Proposed fix: Mỗi cột cho biết kết quả đạt bao nhiêu phần trăm ngưỡng có ý nghĩa đã đặt trước cho thước đo đó. Đường nét đứt ở 100% đánh dấu các ngưỡng này. Mức chậm lại của nhịp tạo khối đạt 32% ngưỡng tương ứng; mức muộn của thời gian ghi trên khối đạt 12% ngưỡng tương ứng. Hai thước đo dùng đơn vị khác nhau, nên không so sánh trực tiếp hai tỷ lệ này.
- **F73** (major, segment 237): “Tác động sẽ có ý nghĩa” reads like a future outcome and obscures what 100% denotes.  
  Proposed fix: 100% = ngưỡng tác động có ý nghĩa
- **F74** (major, segment 240): “Khối cuối bị ghi muộn hơn” can imply a delay in recording the block or an intentional action. The label names a difference in the time written on the block.  
  Proposed fix: Chênh lệch giữa thời gian ghi trên khối cuối và thời gian dự kiến
- **F75** (major, segment 244): “Khối cuối bị ghi muộn hơn” suggests positive delay or intervention even though the accompanying estimate is negative.  
  Proposed fix: Chênh lệch giữa thời gian ghi trên khối cuối và thời gian dự kiến
- **F76** (major, segment 256): “Dấu thời gian cuối bị đẩy” reads as a count or measure of deliberate timestamp manipulation rather than a shift estimate.  
  Proposed fix: Mức dịch của dấu thời gian cuối (giây)
- **F77** (major, segment 262): “Dấu thời gian cuối bị đẩy” suggests deliberate manipulation rather than the signed shift being reported.  
  Proposed fix: Mức dịch của dấu thời gian cuối (giây)
- **F78** (major, segment 267): “Không chậm lại … đến mức nào gần ngưỡng” is hard to parse and can be read as saying there was no slowdown at all.  
  Proposed fix: Mức chậm lại của nhịp tạo khối trước các lần đặt lại độ khó còn cách xa ngưỡng có ý nghĩa.
- **F79** (critical, segment 268): “Nằm trong khoảng 1,5%” loses the approximation in “within about 1.5%”.  
  Proposed fix: Xét từng ngày, đường biểu diễn của chu kỳ hai tuần gần như phẳng: không ngày nào lệch khỏi xu hướng của chu kỳ quá khoảng 1,5%.
- **F80** (critical, segment 270): “Khối cuối … được ghi muộn hơn” blurs the measured timestamp and actual block timing. “Không phải là một quyết định đóng băng riêng” obscures that excluding zero was not a separate prespecified criterion.  
  Proposed fix: Tính trung bình, thời gian ghi trên khối cuối của chu kỳ muộn hơn dự kiến 74 giây (khoảng bootstrap 95% từ 18 đến 132 giây, theo các quy tắc đã đóng băng). Khoảng này không chứa số không, nhưng việc không chứa số không không phải là một tiêu chí phân loại riêng đã được ấn định trước. Nửa khám phá không cho thấy cùng một xu hướng (−48 giây, với khoảng chứa số không).
- **F81** (critical, segment 273): “Tính đến sức mạnh tính toán tăng trong chu kỳ” can be read as saying that growth occurred and was accounted for. The fitted line allows for the possibility of such growth.  
  Proposed fix: Mỗi điểm biểu thị thời lượng của một ngày trong chu kỳ (144 khối, đo theo thời gian ghi trên khối), so với đường xu hướng thẳng tính từ số liệu của cả mười bốn ngày. Cách này cho phép tính đến khả năng sức mạnh tính toán tăng trong chu kỳ.
- **F82** (critical, segment 274): “Thời gian được ghi ở gần đó, không phải thời gian thực” blurs the distinction between the recorded times on neighboring blocks and the actual time of the block.  
  Proposed fix: “Muộn hơn” được tính bằng cách đối chiếu với thời gian ghi trên các khối lân cận, chứ không phải với thời điểm thực tế.
- **F83** (critical, segment 276): “Dù thế nào, các con số trên toàn mạng vẫn nhỏ” sounds like a statement of fact regardless of what occurred. In English it is conditional on the two scenarios just posited.  
  Proposed fix: Nếu xảy ra một trong hai tình huống giả định đó, các số liệu toàn mạng vẫn sẽ cho thấy tác động nhỏ.
- **F84** (critical, segment 278): “Một lý do khả dĩ khiến một tác động lớn hơn không xuất hiện” hedges the explanation but treats the absence of a larger effect as established. The English also hedges the absence.  
  Proposed fix: Nếu thực sự không có tác động lớn hơn, vấn đề hành động tập thể là một cách lý giải khả dĩ. Đây không phải là động cơ đã được đo, và nghiên cứu này không cho biết vì sao tác động lại nhỏ.
- **F85** (major, segment 281): “Trao cho mọi thợ đào một phần thưởng chung” can be mistaken for a dedicated payout under the Bitcoin protocol. The shared benefit here is easier mining.  
  Proposed fix: Quy tắc độ khó của Bitcoin tạo ra lợi ích chung cho mọi thợ đào nếu họ cùng giảm nhịp khai thác, nhưng ai thực sự giảm nhịp thì tự chịu chi phí.
- **F86** (major, segment 283): “Nhắm vào điều đó … không kiểm tra nó” leaves both referents unclear, especially after a sentence about whether an attack is impossible.  
  Proposed fix: Biện pháp <a href="https://bips.dev/54">BIP 54</a> được đề xuất để ngăn kiểu tấn công time-warp; nghiên cứu này không kiểm tra biện pháp đó.
- **F87** (major, segment 284): “Thời gian trung bình toàn mạng” can mean averaged clock readings, and the bare “sự đẩy” does not identify the timestamp effect in the conclusion.  
  Proposed fix: Trong các chu kỳ đã kiểm tra, xét trung bình trên toàn mạng, chúng tôi không thấy nhịp tạo khối chậm lại hay thời gian ghi trên khối dịch về phía muộn hơn đến mức có ý nghĩa.
- **F88** (major, segment 286): “Thời gian là nguyên nhân” can mean time itself or the clock reading caused the fees to change; “định hình thời gian” and “sự đẩy” also leave the new study's measurements unclear.  
  Proposed fix: Trong nghiên cứu trước, nhịp xuất hiện của các khối là yếu tố tác động đến phí. Ở đây, câu hỏi là liệu chính các thợ đào có làm thay đổi nhịp tạo khối hoặc thời gian ghi trên khối hay không. Xét trung bình trên toàn mạng, chúng tôi không thấy nhịp tạo khối chậm lại hay thời gian ghi trên khối dịch về phía muộn hơn đến mức có ý nghĩa.
- **F89** (major, segment 287): “Ai có thể hành động” can ask who is capable of acting, rather than whose behavior might be masked by the average.  
  Proposed fix: Câu hỏi thú vị hơn vẫn còn bỏ ngỏ: ai có thể đang tác động đến nhịp tạo khối hoặc thời gian ghi trên khối mà số liệu trung bình không cho thấy?

## Could not verify

- The supplied material does not include the cited page's approved Vietnamese title, so the bracketed title in segment 107 could not be checked against it.
- The actual dataset headers were not supplied. The review treats “height” and “time” as column names where the English explicitly identifies them as columns.
- Segment 152 does not specify what was meant by “before looking”. The chronology suggests the confirmation half, but the recorded order does not establish whether anyone viewed those data.
