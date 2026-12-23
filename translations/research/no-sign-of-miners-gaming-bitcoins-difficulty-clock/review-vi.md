# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2c926bce5937c6405757316f9ab0caffe2e6d39817d1f59b74c85a7701fe8661`; 20814 tokens in, 9626 out; about $0.14.

Segments reviewed this round: [1, 2, 9, 12, 23, 39, 45, 46, 47, 72, 82, 85, 91, 95, 99, 101, 121, 136, 141, 146, 147, 149, 208, 210, 215, 221, 226, 228, 233, 235, 240, 244, 256, 262, 268, 270, 273, 274, 278, 281, 283, 287] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The title and description need to state the question and the scope of the finding more clearly. Several passages also need to distinguish measured time from recorded timestamps and explain what the tests ruled out.

## Findings

- **F1** (major, segment 1): “Làm chậm khối” sounds as if miners could slow individual blocks rather than slow Bitcoin’s rate of block production. “Họ có làm không?” does not clearly ask whether they did so in the past.  
  Proposed fix: Thợ đào Bitcoin có thể cùng làm chậm nhịp tạo khối. Họ đã làm vậy hay không?
- **F2** (critical, segment 2): “Nới độ khó kỳ sau” is unclear about what miners would be trying to change: the English means making difficulty lower at the next adjustment. “Không loại trừ” also leaves unclear that the evidence cannot rule out small or isolated effects.  
  Proposed fix: Từ năm 2009 đến năm 2026, không có bằng chứng cho thấy thợ đào Bitcoin làm chậm nhịp tạo khối hoặc chỉnh thời gian ghi trên khối để độ khó ở lần điều chỉnh kế tiếp thấp hơn. Không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (major, segment 39): “Đường thẳng cũng nhích lên” suggests that the whole fitted line shifts upward. The English says that the fit absorbs part of the increase at the last point, reducing the gap shown for that point.  
  Proposed fix: Nếu nhịp tạo khối chậm lại vào cuối chu kỳ, chấm cuối sẽ có xu hướng cao hơn. Tuy nhiên, đường xu hướng cũng được tính từ số liệu của ngày cuối, nên chênh lệch giữa chấm đó và đường xu hướng chỉ phản ánh một phần mức tăng.
- **F4** (critical, segment 45): “Nhịp tạo khối” can be read as a production rate, but the signed percentages refer to differences in elapsed time. A reader who takes +1,6% as an increase in rate will reverse the direction of the finding.  
  Proposed fix: Vậy mà trong 470 chu kỳ đủ điều kiện kể từ tháng 12 năm 2009, thời gian cần để tạo số khối của ngày cuối trước lần điều chỉnh vẫn sát xu hướng ở cả hai nửa dữ liệu. Sau khi trừ đi mức chênh lệch tính theo cùng cách ở giữa chu kỳ, kết quả là −0,8% ở một nửa và +1,6% ở nửa kia, cả hai đều nằm trong phạm vi 2%.
- **F5** (major, segment 46): “Đường thẳng cũng nhích lên một phần” suggests that the line as a whole moves up. What matters here is that fitting the line to the data absorbs part of any increase at the final point.  
  Proposed fix: Nếu nhịp tạo khối chậm lại trước lần điều chỉnh, điểm của ngày cuối sẽ có xu hướng cao hơn. Tuy nhiên, đường xu hướng cũng được tính từ số liệu của ngày cuối, nên chênh lệch thể hiện trên biểu đồ chỉ phản ánh một phần mức tăng đó.
- **F6** (major, segment 85): “Nó không đọc thời điểm một khối thực sự đến” reads like a statement about which data the analysis reads, rather than a limit on what the comparison can tell us. It does not determine actual arrival time or the size of any clock adjustment.  
  Proposed fix: Cách này so sánh các khoảng cách giữa những thời điểm ghi trên khối; nó không cho biết một khối thực sự đến lúc nào hay đồng hồ đã được chỉnh bao nhiêu.
- **F7** (critical, segment 121): “14 cửa sổ gồm 144 khoảng giữa các khối” can mean that the 14 windows contain 144 intervals in total. The English specifies 144 intervals in each window.  
  Proposed fix: H1: với mỗi chu kỳ, chia thành 14 cửa sổ, mỗi cửa sổ gồm 144 khoảng thời gian giữa các khối;
- **F8** (critical, segment 121): “Kết quả thuộc loại ‘bị loại trừ’” can mean that the observed result was discarded. The classification rules out effects at or above the respective thresholds, not the reported estimates themselves.  
  Proposed fix: Kết quả (xác nhận): H1 D1 = 0,0155 (khoảng ước lượng 95% từ −0,0074 đến 0,0386), chậm hơn 1,6%; phân loại: loại trừ mức chậm từ ngưỡng đã đặt trở lên. H2 D2 = 74 giây (18 đến 132 giây); phân loại: loại trừ mức dịch về phía muộn từ ngưỡng đã đặt trở lên. Khám phá: H1 −0,0080, H2 −48 giây; nếu áp dụng cùng quy tắc phân loại, cả hai cũng sẽ được xếp vào loại loại trừ tác động từ ngưỡng tương ứng trở lên.
- **F9** (major, segment 136): “Các pool riêng lẻ” leaves an English insider term unexplained in the finding. A reader seeing the finding on its own may not know that these are mining pools.  
  Proposed fix: Chưa xác định được liệu hành vi của các nhóm khai thác riêng lẻ có bù trừ lẫn nhau, qua đó che khuất các tác động nhỏ hơn hoặc đơn lẻ, hay không.
- **F10** (critical, segment 215): “Khối đầu tiên của một chu kỳ có thể được ghi sớm hơn khối cuối của chu kỳ trước bao nhiêu” can be read as a limit on when the block itself is recorded. The proposal limits the difference between the timestamps written on the two blocks.  
  Proposed fix: Nếu được thông qua, <a href="https://bips.dev/54">đề xuất Consensus Cleanup (BIP 54)</a> sẽ giới hạn mức chênh lệch cho phép khi dấu thời gian của khối đầu tiên trong một chu kỳ sớm hơn dấu thời gian của khối cuối cùng trong chu kỳ trước. Đề xuất này nhằm ngăn cuộc tấn công time-warp do các thợ đào nắm phần lớn sức mạnh tính toán thực hiện; chúng tôi không kiểm tra liệu đề xuất có ngăn được cuộc tấn công đó hay không.
- **F11** (critical, segment 226): “Không cho phép khối đầu tiên của một chu kỳ được ghi sớm hơn khối liền trước nó quá hai giờ” can make the two-hour limit sound like a rule about actual block recording time. It applies to the timestamps written on the blocks.  
  Proposed fix: Thay đổi quy tắc được đề xuất trong <a href="https://bips.dev/54">Consensus Cleanup (BIP 54)</a> nhằm ngăn cuộc tấn công đó bằng cách không cho phép dấu thời gian của khối đầu tiên trong một chu kỳ sớm hơn dấu thời gian của khối liền trước quá hai giờ.
- **F12** (major, segment 228): “Nhịp tạo khối chậm hơn và thời gian ghi trên khối muộn hơn đều ở mức thấp hơn” makes the title sound as though the production rate and clock readings themselves are compared with a threshold. The comparison is between the sizes of the two measured changes and their respective thresholds.  
  Proposed fix: Ở Bitcoin, cả mức chậm lại khi tạo khối lẫn mức lệch về phía muộn của thời gian ghi trên khối đều thấp hơn nhiều so với ngưỡng tương ứng.
- **F13** (major, segment 268): “Đường thẳng cũng bao gồm ngày đó” can be read as saying the line extends through the last day on the horizontal axis. The qualification is that the last day’s value helps determine the fitted line, which can mask part of a slowdown.  
  Proposed fix: Nếu nhịp tạo khối chậm lại trước lần điều chỉnh, điểm của ngày cuối sẽ có xu hướng cao hơn. Tuy nhiên, do đường xu hướng thẳng được tính cả từ số liệu ngày cuối, chênh lệch trên biểu đồ chỉ phản ánh một phần mức tăng nếu mức tăng chỉ xảy ra vào ngày cuối. Nếu mức tăng dàn trải từ những ngày trước, đường xu hướng cũng có thể hấp thụ mức tăng đó.
- **F14** (major, segment 273): “Thời gian chúng mất” can read as time lost, rather than the time needed to produce the 144 blocks. “Đường, vốn bao gồm chấm đó” does not explain that the last point is used to fit the line, and “Hồ sơ này” refers to a dossier rather than the plotted profile.  
  Proposed fix: <b>Không có sự chậm lại đến mức có ý nghĩa thực tiễn trước lần điều chỉnh.</b> Mỗi chấm ứng với một ngày của chu kỳ: biểu đồ so sánh thời gian cần để tạo 144 khối, tính theo thời gian ghi trên các khối, với đường xu hướng thẳng được tính từ số liệu của cả mười bốn ngày. Cách này tính đến khả năng sức mạnh tính toán tăng trong chu kỳ. Trên 0 nghĩa là chậm hơn xu hướng. Nếu các thợ đào cùng khai thác chậm lại trước lần điều chỉnh, chấm cuối sẽ có xu hướng cao hơn. Tuy nhiên, số liệu của chấm cuối cũng được dùng để tính đường xu hướng, nên chênh lệch trên biểu đồ chỉ phản ánh một phần mức tăng. Ngày cuối kéo dài đến khối đầu tiên của chu kỳ kế tiếp. Biểu đồ này chỉ mang tính mô tả và dùng thước đo khác với phép kiểm tra:

## Could not verify

- Whether page-wide first-use glosses are present in the omitted segments.
- Whether the translated chart text fits in the rendered charts.
