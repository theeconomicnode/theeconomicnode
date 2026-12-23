# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `56be130521a33000771c7fd30631b3d7e9aa65394f21e35afe4afc3f03245799`; 27245 tokens in, 12397 out; about $0.18.

Segments reviewed this round: [1, 2, 4, 5, 6, 9, 12, 15, 16, 17, 23, 25, 26, 27, 28, 33, 34, 39, 45, 46, 47, 48, 49, 50, 51, 61, 62, 72, 81, 82, 84, 85, 91, 95, 96, 99, 101, 107, 119, 121, 127, 132, 136, 140, 141, 144, 146, 147, 149, 150, 169, 207, 208, 210, 213, 215, 216, 221, 226, 227, 228, 229, 230, 231, 233, 235, 236, 237, 240, 244, 256, 262, 267, 268, 270, 273, 274, 276, 278, 281, 283, 284, 286, 287] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The translation sometimes changes what was measured, turns an aggregate comparison into a claim about coordinated behavior, or obscures the direction or reference point of a reported effect.

## Findings

- **F1** (major, segment 1): “Thợ đào có thể cùng làm chậm Bitcoin” leaves the miners’ connection to Bitcoin implicit and can suggest slowing Bitcoin in general rather than slowing the production of its blocks.  
  Proposed fix: Thợ đào Bitcoin có thể cùng làm chậm nhịp tạo khối. Họ có làm vậy không?
- **F2** (critical, segment 2): “Làm chậm khối” obscures what slows down, “ghi thời gian muộn” substitutes a late reading for shifting the recorded time, and “để khai thác dễ hơn” drops the link to the next difficulty reset.  
  Proposed fix: Trong giai đoạn 2009–2026, không có bằng chứng cho thấy thợ đào Bitcoin làm chậm nhịp tạo khối hoặc dịch thời gian ghi trên khối để lần điều chỉnh độ khó kế tiếp giúp việc khai thác dễ hơn. Không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (critical, segment 9): “Xét chung, vẫn cùng giảm” implies the miners acted together. “Taken together” says the study looks at the miners in aggregate, not that they coordinated.  
  Proposed fix: Hồ sơ công khai của Bitcoin cho phép chúng tôi kiểm tra. Từ tháng 12 năm 2009 đến cuối tháng 11 năm 2026, chúng tôi lấy cách một chu kỳ hai tuần để kiểm tra, tổng cộng 235 chu kỳ, nhằm tìm xem số liệu thời gian của toàn mạng có dấu hiệu nào cho thấy các thợ đào, xét chung, vẫn khai thác chậm lại hay không.
- **F4** (major, segment 12): “Quy luật” suggests an underlying law or regular rule, not a pattern in the observed timing. The sentence also leaves “đủ lớn” open to being read as qualifying the recorded times rather than the size of the pattern.  
  Proposed fix: <b>Trong 235 chu kỳ hai tuần của Bitcoin, số liệu trung bình toàn mạng không cho thấy mẫu hình nào đủ lớn để có ý nghĩa khi xét khoảng thời gian giữa các khối hoặc thời gian ghi trên các khối.</b>
- **F5** (major, segment 23): “Sự đẩy dấu thời gian” reads as an act of deliberately changing timestamps rather than a shift in recorded times. “Bịt một kiểu tấn công” also obscures that the proposal aims to prevent a type of attack.  
  Proposed fix: Use “Trên toàn mạng, xét trung bình, chúng tôi không thấy nhịp tạo khối chậm lại hay thời gian ghi trên khối dịch về phía muộn hơn đến mức có ý nghĩa.” and “Một thay đổi quy tắc được đề xuất, <a href="https://bips.dev/54">BIP 54</a>, nhằm ngăn một kiểu tấn công trong đó các thợ đào nắm phần lớn sức mạnh tính toán ghi sai thời gian trên các khối.”
- **F6** (major, segment 39): “Đường thẳng hấp thụ một phần mức nâng” is an opaque calque: the reader cannot readily tell that the fitted line itself moves up, reducing the visible gap. “Chính phép kiểm tra, đo theo cách khác” also makes the test, rather than the timing, sound like what was measured.  
  Proposed fix: Nếu nhịp tạo khối chậm lại vào cuối chu kỳ, điểm cuối sẽ có xu hướng cao hơn, nhưng đường xu hướng cũng nhích lên nên chênh lệch thể hiện trên biểu đồ nhỏ đi một phần. Đường nét đứt ở mức 5% chỉ để cho thấy độ lớn tương đối. Phép kiểm tra dùng cách đo khác và cho kết quả 1,6%.
- **F7** (major, segment 45): “Ngày cuối trước lần đặt lại vẫn gần với xu hướng của nó” attributes the trend to one day. It is the pace on that day that stayed close to the trend.  
  Proposed fix: Vậy mà trong 470 chu kỳ đủ điều kiện kể từ tháng 12 năm 2009, nhịp tạo khối vào ngày cuối trước lần đặt lại vẫn sát xu hướng ở cả hai nửa dữ liệu.
- **F8** (major, segment 46): “Hồ sơ hai tuần” sounds like a document, and “nâng ngày cuối lên” does not say that the plotted point for the last day would move higher.  
  Proposed fix: Xét từng ngày, đường biểu diễn cho chu kỳ hai tuần gần như phẳng: không ngày nào lệch khỏi xu hướng của chu kỳ quá khoảng 1,5%. Nếu nhịp tạo khối chậm lại trước lần đặt lại, điểm của ngày cuối sẽ có xu hướng cao hơn, nhưng đường xu hướng cũng nhích lên nên chênh lệch thể hiện trên biểu đồ nhỏ đi một phần. Điểm của ngày cuối không nổi bật.
- **F9** (major, segment 47): “Phép kiểm tra đồng hồ tìm thấy một điều nhỏ” sounds like an examination of clocks themselves and does not identify what was small. The test found a small shift in recorded times, not a measured change to a clock.  
  Proposed fix: Phép kiểm tra dấu thời gian phát hiện một độ lệch nhỏ.
- **F10** (major, segment 72): “Mỗi cột là trung bình của một khoảng năm” makes the range of years the quantity being averaged. Each bar represents the mean recorded-time delay for periods in that group of years.  
  Proposed fix: Mỗi cột cho biết mức muộn trung bình của thời gian ghi trên khối cuối, tính cho các chu kỳ thuộc một nhóm năm trong nửa dữ liệu được kiểm tra. Nhóm năm đó không được kiểm tra riêng, và nửa dữ liệu còn lại cho số liệu khác (−12 giây cho 2022–26).
- **F11** (critical, segment 82): “Ai có thể đang tác động” asks who might already be acting now. The English leaves open who might act in circumstances where an average would hide it.  
  Proposed fix: Vậy câu hỏi vẫn bỏ ngỏ: ai có thể làm thay đổi nhịp tạo khối hoặc thời gian ghi trên khối mà số liệu trung bình không cho thấy?
- **F12** (major, segment 85): “Phép kiểm tra đồng hồ” suggests the authors tested clocks directly. They compared gaps in recorded block times and explicitly say they did not measure how far a clock was moved.  
  Proposed fix: Với phép kiểm tra dấu thời gian, chúng tôi so khoảng thời gian từ khối liền trước đến khối cuối với khoảng thời gian từ khối cuối đến khối kế tiếp.
- **F13** (major, segment 91): “Thời gian của một khối có thể được đặt muộn hơn đồng hồ” can be read as setting the time later, rather than recording a timestamp that is ahead of the network clock.  
  Proposed fix: <b>Thời gian chính xác.</b> Dấu thời gian ghi trên một khối có thể chỉ thời điểm sau giờ hiện tại theo đồng hồ của mạng tới khoảng hai giờ, hoặc chỉ thời điểm trước giờ đó. Mức cho phép đó không phải là sai số đo được, và sai số ở hai đầu của một ngày không nhất thiết triệt tiêu nhau.
- **F14** (major, segment 95): “Thay đổi nhịp tạo khối hoặc cách ghi dấu thời gian” asks about changing the production rate or recording method. The English asks whether individual pools time their blocks or the timestamps on them differently.  
  Proposed fix: Quanh thời điểm đặt lại độ khó hai tuần một lần, từng nhóm khai thác có điều chỉnh thời điểm tạo khối hoặc thời gian ghi trên khối theo cách mà số liệu trung bình toàn mạng che khuất không?
- **F15** (major, segment 99): “Bỏ lỡ cơ hội khai thác khối” reduces the private cost to missing a generic opportunity. The model’s trade-off is that miners forgo the blocks they could have mined themselves while their machines are off.  
  Proposed fix: Khi tắt máy, thợ đào từ bỏ những khối mà chính họ có thể khai thác trong thời gian máy ngừng chạy, và phần lớn lợi ích thuộc về những người còn lại.
- **F16** (critical, segment 101): “Không thấy nhịp tạo khối chậm lại hay…” adds a separate finding about block slowdown. This sentence reports the timing measurement and says there was no meaningful average push.  
  Proposed fix: Trong các chu kỳ đã kiểm tra, chúng tôi đo các chỉ số thời gian trung bình trên toàn mạng và không thấy mức dịch chuyển trung bình nào đủ lớn để có ý nghĩa.
- **F17** (major, segment 121): “Phần vượt cuối” names the H1 quantity differently from “Mức vượt cuối” in the definition at segment 144. Readers following D1 may take these as different quantities.  
  Proposed fix: H1: với mỗi chu kỳ, 14 cửa sổ, mỗi cửa sổ gồm 144 khoảng thời gian giữa các khối; mức vượt cuối = ln của thời lượng cửa sổ cuối trừ giá trị tại cửa sổ 14 của đường thẳng khớp với các cửa sổ 9 đến 13; placebo = tính tương tự cho cửa sổ 7 từ các cửa sổ 2 đến 6; D1 = mức vượt cuối − placebo.
- **F18** (critical, segment 121): “Cả H1 và H2 đều được xếp vào loại ‘bị loại trừ’” attaches the result label to the hypotheses themselves. The English attaches it to the reported test results, not to the possibility of any H1 or H2 effect.  
  Proposed fix: Kết quả (xác nhận): H1 D1 = 0,0155 (khoảng 95% −0,0074 đến 0,0386), chậm hơn 1,6%, kết quả thuộc loại “bị loại trừ”; H2 D2 = 74 giây (18 đến 132 giây), kết quả thuộc loại “bị loại trừ”.
- **F19** (critical, segment 136): “Sự đẩy dấu thời gian” makes the measurement sound like an observed act. “Triệt tiêu tác động của nhau” suggests complete cancellation, while “offsetting behavior” can hide an effect without fully canceling it.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">Phát hiện 4</a> · Diễn giải · <b>Chưa xác định</b></span><br>Hai thước đo thời gian trung bình trên toàn mạng ở nửa dữ liệu được kiểm tra không cho thấy nhịp tạo khối chậm lại hay thời gian ghi trên khối dịch về phía muộn hơn đến mức có ý nghĩa kinh tế. Chưa xác định được liệu hành vi của các nhóm khai thác riêng lẻ có bù trừ lẫn nhau, qua đó che khuất các tác động nhỏ hơn hoặc đơn lẻ, hay không.
- **F20** (major, segment 141): As in segment 91, “được đặt muộn hơn đồng hồ” can describe when the time is set rather than the timestamp’s permitted lead over the network clock.  
  Proposed fix: <b>Thời gian chính xác.</b> Dấu thời gian ghi trên một khối có thể chỉ thời điểm sau giờ hiện tại theo đồng hồ của mạng tới khoảng hai giờ, hoặc chỉ thời điểm trước giờ đó. Mức cho phép đó không phải là sai số đo được, và sai số ở hai đầu của một ngày không nhất thiết triệt tiêu nhau.
- **F21** (major, segment 146): “Chiều cao” drops the fixed term “chiều cao khối,” “nút đầy đủ” omits the required “full node” gloss, and “nhãn pool” leaves unclear that the excluded labels identify mining pools.  
  Proposed fix: <b>Nguồn:</b> chuỗi khối công khai của Bitcoin, đọc từ một nút đầy đủ (full node): chiều cao khối và dấu thời gian trong phần đầu của mọi khối từ 1 đến 979.892 (tháng 12 năm 2026). Không dùng dữ liệu nào khác: không dùng giá, giao dịch hay nhãn nhận diện nhóm khai thác.
- **F22** (major, segment 147): “Trước khi câu hỏi này được lập” says the table predates formulation of the question. The English specifically says the table was collected before the question was filed.  
  Proposed fix: Trước khi câu hỏi này được ghi vào hồ sơ.
- **F23** (major, segment 149): “Mã đã đóng băng” replaces the specific executable artifact, the script, with generic code. The glossary also requires “script” to remain unchanged.  
  Proposed fix: Chạy script đã đóng băng trên bảng đã công bố sẽ tái tạo kết quả của cả hai nửa, khớp từng byte.
- **F24** (major, segment 208): “Không có khoảng” does not identify a statistical interval. “Cùng thời kỳ là 0,8%” then makes the period itself sound like the quantity expressed as a percentage.  
  Proposed fix: Đây là giá trị trung bình mô tả của một nhóm con, không kèm khoảng ước lượng hay phép kiểm tra riêng, và không phải kết quả xác nhận: giao thức chỉ kiểm tra ước tính gộp. Trong nửa dữ liệu khám phá, nhịp tạo khối ngày cuối của cùng thời kỳ chậm hơn 0,8% theo cùng thước đo.
- **F25** (critical, segment 210): “Cũng như các thay đổi … hoặc sai số” carries over the unqualified “làm thước đo tăng” to all the listed factors. The English identifies those factors as ways the measure could increase without a clock change, not as factors that invariably increase it.  
  Proposed fix: Mức tăng tương tự có thể xảy ra mà không cần chỉnh đồng hồ, do thay đổi sức mạnh tính toán ở ranh giới chu kỳ, quy ước về thời gian của nhóm khai thác hoặc của mẫu khối, hay sai số ở một trong hai dấu thời gian lân cận.
- **F26** (critical, segment 215): “Thời điểm … sẽ xuất hiện” and “chỉ thấy khoảng trống sau…” can read as a forecast about real mining. The English reports when gaps would appear in the model, including the absence of modelled gaps under 2026 conditions.  
  Proposed fix: <a href="https://arxiv.org/abs/2610.22451">Kılıç và Akar</a> dùng mô hình để xem khi nào có thể xuất hiện khoảng trống khai thác phụ thuộc vào phí. Trong mô hình, không có khoảng trống nào dưới các điều kiện của năm 2026; phải qua thêm vài lần halving thì mô hình mới cho thấy khoảng trống.
- **F27** (major, segment 215): “Các thời gian khối” and “trên cả hai đòn bẩy” are literal calques that obscure what was examined in the cited work and what this study measured directly.  
  Proposed fix: Use “khi xem dữ liệu về thời gian tạo khối của Bitcoin trong năm 2022 và 2023” for the first phrase and “Chúng tôi kiểm tra trực tiếp ranh giới chu kỳ, xét cả nhịp tạo khối lẫn thời gian ghi trên khối, trong 235 chu kỳ đủ điều kiện đánh số chẵn” for the second.
- **F28** (major, segment 221): “Bỏ lỡ cơ hội khai thác khối” leaves out that the miner forgoes its own potential block production. “Việc khai thác dễ hơn … thuộc về” is also unclear about who benefits.  
  Proposed fix: Khi tắt máy, thợ đào từ bỏ những khối mà chính họ có thể khai thác trong thời gian máy ngừng chạy. Sau đó, mọi thợ đào đều được hưởng lợi từ việc khai thác dễ hơn, kể cả những người vẫn tiếp tục khai thác.
- **F29** (critical, segment 226): “Muộn hơn hai giờ … vẫn được phép” can mean more than two hours is allowed, rather than a shift of two hours. It also leaves implicit that “would still be allowed” is conditional on the proposed change.  
  Proposed fix: Nếu thay đổi này được áp dụng, việc dịch dấu thời gian của một khối thêm hai giờ về phía muộn hơn theo quy tắc thông thường vẫn sẽ được phép.
- **F30** (major, segment 228): “Nhịp tạo khối của Bitcoin chậm đi” reads as a statement that Bitcoin slowed down over time. This standalone title compares the sizes of two measured deviations with the levels that would matter.  
  Proposed fix: Ở Bitcoin, nhịp tạo khối chậm hơn và thời gian ghi trên khối muộn hơn đều ở mức thấp hơn nhiều so với ngưỡng có ý nghĩa.
- **F31** (critical, segment 233): “So với dự kiến” leaves the direction of the signed result unstated. The label needs to tell the reader that a positive value means a later timestamp.  
  Proposed fix: <tspan font-weight="650">Dấu thời gian của khối cuối muộn hơn dự kiến bao nhiêu (phép kiểm tra chính):</tspan> +74 giây (+18 đến +132 giây)
- **F32** (critical, segment 235): “So với dự kiến” does not tell the reader whether a negative value means earlier or later. The English labels the measure in the later direction, so −48 seconds falls in the earlier direction.  
  Proposed fix: <tspan font-weight="650">Dấu thời gian của khối cuối muộn hơn dự kiến bao nhiêu (nửa dữ liệu còn lại):</tspan> −48 giây (−103 đến +5 giây)
- **F33** (major, segment 240): “So với dự kiến” names a comparison but drops the direction from “dated later.”  
  Proposed fix: Dấu thời gian của khối cuối muộn hơn dự kiến bao nhiêu
- **F34** (major, segment 244): “So với dự kiến” names a comparison but drops the direction from “dated later.”  
  Proposed fix: Dấu thời gian của khối cuối muộn hơn dự kiến bao nhiêu
- **F35** (major, segment 256): “Mức dịch” leaves the sign convention unspecified: this is the measure of a shift toward a later time, not an unsigned amount of movement.  
  Proposed fix: Mức dịch về phía muộn hơn của dấu thời gian cuối (giây)
- **F36** (major, segment 262): “Mức dịch” leaves the sign convention unspecified: this is the measure of a shift toward a later time, not an unsigned amount of movement.  
  Proposed fix: Mức dịch về phía muộn hơn của dấu thời gian cuối (giây)
- **F37** (major, segment 268): “Hồ sơ hai tuần,” “nâng ngày cuối lên,” and “mức tăng … bị xu hướng hấp thụ” obscure the distinction between a rise in a plotted point and a rise in the fitted trend used for comparison.  
  Proposed fix: Xét từng ngày, đường biểu diễn cho chu kỳ hai tuần gần như phẳng: không ngày nào lệch khỏi xu hướng của chu kỳ quá khoảng 1,5%. Nếu nhịp tạo khối chậm lại trước lần đặt lại, điểm của ngày cuối sẽ có xu hướng cao hơn. Tuy nhiên, đường xu hướng thẳng được tính cả từ số liệu ngày cuối, nên một phần mức tăng chỉ xảy ra vào ngày đó sẽ làm chính đường xu hướng nhích lên. Nếu mức tăng trải ra cả các ngày trước đó, nó có thể được phản ánh ngay trong đường xu hướng thay vì hiện ra như một độ lệch. Điểm của ngày cuối vẫn nằm trong cùng dải hẹp với các ngày còn lại.
- **F38** (major, segment 270): “Phép kiểm tra đồng hồ có tìm thấy một điều, nhưng không nhiều” sounds like a physical-clock test that found little evidence. The English says the test did find a shift, but that the shift was small.  
  Proposed fix: Phép kiểm tra dấu thời gian phát hiện một độ lệch, nhưng độ lệch đó nhỏ.
- **F39** (critical, segment 273): “Chính ngày cuối kéo lên (+1,4%)” can attach +1,4% to how far the fitted line moved. It is the last day’s deviation from the fitted line, not the amount by which that day pulled the line up.  
  Proposed fix: Biểu đồ này chỉ dùng để mô tả và dùng cách đo khác với phép kiểm tra: điểm của ngày cuối cao hơn 1,4% so với đường xu hướng tính từ cả mười bốn ngày, dù số liệu của chính ngày cuối cũng kéo đường đó lên. Còn phép kiểm tra so ngày cuối với xu hướng của năm ngày trước đó, rồi trừ cùng thước đo tính ở giữa chu kỳ (+1,6%).
- **F40** (major, segment 274): “Các thời kỳ mang tính mô tả” assigns the qualification to the periods, rather than to the estimates calculated for them.  
  Proposed fix: Các số liệu theo thời kỳ chỉ dùng để mô tả; chúng tôi không kiểm tra riêng từng thời kỳ, và nửa dữ liệu đã khám phá trước cho các số liệu khác theo thời kỳ.
- **F41** (critical, segment 278): “Nếu quả thật không có” adds a suggestion that the absence of a larger effect is in particular doubt. The English offers one possible explanation without that intensifier and explicitly says the motive was not measured.  
  Proposed fix: Vấn đề hành động tập thể là một cách giải thích có thể có cho việc không thấy tác động lớn hơn. Nghiên cứu không đo động cơ này và không cho thấy vì sao tác động lại nhỏ.
- **F42** (major, segment 281): “Thời gian trung bình toàn mạng” sounds like a single average time, and “sự đẩy dấu thời gian” suggests an observed act. The finding is about averages of timing measures, not about anyone deliberately moving a timestamp.  
  Proposed fix: Trong 235 chu kỳ đã kiểm tra, số liệu thời gian trung bình trên toàn mạng không cho thấy nhịp tạo khối chậm lại hay thời gian ghi trên khối dịch về phía muộn hơn đến mức có ý nghĩa kinh tế.
- **F43** (major, segment 283): “Sự đẩy dấu thời gian” conflates a measured timing shift with deliberate action. “Bản sửa lỗi time-warp” sounds like a software bug fix, rather than a proposed rule change aimed at a particular attack.  
  Proposed fix: Nghiên cứu này không thấy nhịp tạo khối chậm lại hay thời gian ghi trên khối dịch về phía muộn hơn đến mức có ý nghĩa khi xét trung bình trên toàn mạng. Điều đó không có nghĩa là không thể tấn công quy tắc này. Đề xuất <a href="https://bips.dev/54">BIP 54</a> nhằm ngăn kiểu tấn công time-warp, và nghiên cứu này không kiểm tra đề xuất đó.
- **F44** (critical, segment 287): “Ai có thể đang tác động” again changes the open question about who might act into a question about action already under way.  
  Proposed fix: Vậy còn một câu hỏi thú vị hơn: ai có thể làm thay đổi nhịp tạo khối hoặc thời gian ghi trên khối mà số liệu trung bình không cho thấy?

## Could not verify

- Whether required first-use glosses appear earlier in the omitted segments.
- Whether the bracketed Vietnamese title in segment 107 matches the published translation of the linked page.
