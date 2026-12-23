# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `edf4cf3c050dcc221a4177e8267aaa4cb92977dc69c4d1a3fa9e022a29659efd`; 21747 tokens in, 9633 out; about $0.14.

Segments reviewed this round: [2, 10, 14, 21, 23, 25, 30, 35, 39, 48, 51, 52, 53, 67, 68, 81, 82, 87, 88, 101, 112, 116, 129, 132, 136, 137, 139, 141, 142, 146, 153, 156, 159, 160, 191, 197, 198, 217, 220, 231, 233, 235, 242, 248, 258, 269, 271, 273, 275, 276, 309] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. The reviewed segments still contain ambiguities about what the percentages measure, what the statistical checks establish, and how some chart labels should be read on their own.

## Findings

- **F1** (major, segment 2): The standalone description drops the explanation that blocks are batches of transactions. “Khối chậm” can suggest that individual blocks are slow, and “phần rẻ” does not identify the cheapest block space.  
  Proposed fix: Trong giai đoạn 2016–2024, phí Bitcoin trên mỗi đơn vị dung lượng khối tăng khi các lô giao dịch (khối) được tạo ra chậm hơn và giảm khi chúng được tạo ra nhanh hơn. Phí biến động mạnh nhất ở phần dung lượng có mức phí thấp nhất. Chưa xác định được liệu các khối đầy hay các thợ đào lớn có ảnh hưởng hay không.
- **F2** (major, segment 14): In “một phần mười khối có mức phí thấp nhất,” “có mức phí thấp nhất” can modify “khối.” The comparison is between the cheapest and dearest tenths of space within a block, not between different blocks.  
  Proposed fix: cao hơn khoảng 79% ở một phần mười dung lượng có mức phí thấp nhất trong khối, so với 16% ở một phần mười dung lượng có mức phí cao nhất.
- **F3** (critical, segment 23): “Tạo ít hơn 10% số khối mỗi ngày” can mean that Bitcoin produced less than 10% of the usual daily block count, rather than 10% fewer blocks per day.  
  Proposed fix: Khi số khối Bitcoin tạo ra mỗi ngày giảm 10%, mức phí điển hình cao hơn khoảng 36%
- **F4** (critical, segment 25): “Có ít khối mỗi ngày hơn 10%” can be read as a drop of more than 10%. The chart estimates the difference for a 10% drop.  
  Proposed fix: biểu đồ cột cho thấy mức phí này cao hơn bao nhiêu trong các giai đoạn hai tuần mà số khối mỗi ngày giảm 10% so với giai đoạn liền trước, từ năm 2016 đến năm 2024.
- **F5** (critical, segment 30): “Có ít khối mỗi ngày hơn 10%” can be read as a drop of more than 10%. The chart estimates the difference for a 10% drop.  
  Proposed fix: biểu đồ cột cho thấy mức phí này cao hơn bao nhiêu trong các giai đoạn hai tuần mà số khối mỗi ngày giảm 10% so với giai đoạn liền trước, từ năm 2016 đến năm 2024.
- **F6** (critical, segment 35): “Ở phần rẻ nhất là khoảng 79%, ở phần đắt nhất khoảng 16%” leaves the percentages looking like fee levels rather than estimates of how much higher the fee rates were.  
  Proposed fix: Ở phần dung lượng có phí thấp nhất, mức phí trên mỗi đơn vị dung lượng cao hơn khoảng 79%; ở phần có phí cao nhất, mức phí này cao hơn khoảng 16%.
- **F7** (major, segment 67): The added explanation “giữa số khối mỗi ngày và mức phí” describes a relationship between levels, but the line summarizes how the two measures changed between consecutive periods.  
  Proposed fix: Đường màu cam: xu hướng trung bình.
- **F8** (major, segment 81): The added explanation “giữa số khối mỗi ngày và mức phí” describes a relationship between levels, but the line summarizes how the two measures changed between consecutive periods.  
  Proposed fix: Đường màu cam: xu hướng trung bình.
- **F9** (major, segment 82): “Các chấm tạo thành một dải” says the points form a band. The English only says they tend upward to the right.  
  Proposed fix: Nhìn chung, các chấm có xu hướng cao dần về phía bên phải.
- **F10** (major, segment 87): “Mối liên hệ giữa hai yếu tố này” points back to mining and demand. In context, the sentence offers a possible explanation for the measured link between block pace and fees.  
  Proposed fix: Một yếu tố làm hoạt động khai thác và nhu cầu cùng biến động, chẳng hạn một đợt hoạt động tăng vọt khi giá biến động, cũng có thể tạo ra mối liên hệ giữa nhịp tạo khối và mức phí.
- **F11** (critical, segment 116): “Ngay trước khi chạy” makes the timing immediate, whereas the English says “shortly before.” “Một kiểm tra được đặt trước” can also read as a check scheduled in advance, rather than one whose design was specified in advance.  
  Proposed fix: Phép kiểm định được ấn định không lâu trước khi chạy, sau khi chúng tôi đã thăm dò dữ liệu của chính các năm đó, và sẽ không thay đổi. Vì vậy, đây là một kiểm tra định trước, không phải một phép kiểm định mù.
- **F12** (critical, segment 132): “Một số giả thuyết được ủng hộ, một số vẫn chưa xác định” replaces the mixed outcome label with a classification of the hypotheses. It blurs the distinction between the unresolved question and H2, which the same segment explicitly says was not supported.  
  Proposed fix: Kết quả hỗn hợp:
- **F13** (critical, segment 136): The heading “không phải xác nhận bằng dữ liệu giữ lại” says what kind of confirmation this was not, but drops the direct disclosure that no data were held out. “Không thể chạy cửa sổ một năm như hiện được viết” is also an opaque rendering of the script limitation.  
  Proposed fix: Use “<b>Không kiểm định mù, không có dữ liệu giữ lại:</b>” for the heading and “ở dạng hiện tại, tập lệnh đã đóng băng không thể chạy kiểm định trên dữ liệu của một năm” for the final clause.
- **F14** (major, segment 139): “Nhận định p10 cao hơn hay thấp hơn trung vị” reads as a comparison of the fee-rate percentiles themselves. The limitation concerns comparisons of the estimated responses at those percentiles.  
  Proposed fix: H1b chỉ kiểm định chênh lệch giữa p10 và p90 (mọi so sánh xem phản ứng ở p10 hay ở trung vị lớn hơn đều chỉ dựa trên các ước lượng điểm).
- **F15** (critical, segment 141): “Một số yếu tố trong đó chủ yếu ảnh hưởng” states as fact that some factors mainly affect the cheap end. In the English, that remains part of what the untested alternatives could do.  
  Proposed fix: Một số yếu tố trong đó có thể tác động chủ yếu ở phân khúc phí thấp.
- **F16** (critical, segment 146): “Mức phí trung vị tính theo khối” can mean a median fee amount per block. The coefficient and interval refer to a fee rate, not a total fee amount.  
  Proposed fix: mức phí trung vị trên mỗi đơn vị dung lượng, tính theo khối, thay đổi -2,89 điểm log
- **F17** (major, segment 159): “Trong giai đoạn kiểm định” can refer to when the test was run or to a separate testing period. The cutoff is the median over the analysis window.  
  Proposed fix: ngưỡng chia các chu kỳ thành hai nhóm đầy hơn và ít đầy hơn được cố định tại trung vị của tỷ lệ khối đầy trong toàn bộ khoảng thời gian phân tích (0,095).
- **F18** (critical, segment 197): “Mức tập trung của pool” can refer to concentration within a pool, not the concentration of mining across pools. “Phép kiểm định đó chưa xác định” can also imply that the test itself has not been specified, rather than that it left the prediction unresolved.  
  Proposed fix: Use “tăng khi hoạt động khai thác tập trung hơn vào một số nhóm khai thác” for the first phrase and “nhưng phép kiểm định đó chưa cho kết quả dứt khoát” for the second.
- **F19** (critical, segment 198): “Kết quả vẫn chưa xác định” can suggest that the test result is not yet available. The English says the completed test left the concentration question unresolved.  
  Proposed fix: theo hai kịch bản gán khối, nhưng phép kiểm định chưa giải đáp được câu hỏi đó.
- **F20** (major, segment 217): “Đặt giá cho một chỗ trong khối” suggests setting a price for a fixed slot rather than offering a fee for the amount of space a transaction uses. “Số người muốn vào các khối” also literally puts people, rather than their transactions, into the blocks.  
  Proposed fix: Use “Để gửi bitcoin, bạn đề nghị một mức phí để giao dịch của mình có chỗ trong khối.” and “Vì vậy, tỷ lệ phí là một mức giá, do số người muốn đưa giao dịch của mình vào các khối tiếp theo và dung lượng các khối đó cung cấp quyết định.”
- **F21** (critical, segment 220): “Khoảng một khối sau mỗi mười phút” attaches the approximation to the number of blocks. The English attaches it to the time between blocks.  
  Proposed fix: Mỗi khối là một lô giao dịch; Bitcoin thêm một khối khoảng mười phút một lần.
- **F22** (critical, segment 235): “Một số người gửi có thể đã nâng giá” presents the mechanism as something senders may actually have done in the periods studied. The English describes what senders might do, then explicitly says their bids were not observed.  
  Proposed fix: Một khả năng khác: một số người gửi có thể đề nghị mức phí cao hơn để giao dịch của họ được đưa vào khối.
- **F23** (critical, segment 242): “Không khoảng nào cho phép kết luận rằng phí Bitcoin tăng nhiều hơn” gives only one side of the limitation. The English says the estimated increases were not clearly larger and that none of the intervals settles the question either way.  
  Proposed fix: Các chấm biểu thị ước lượng, kèm khoảng ước lượng 95%, cho giai đoạn 2016–2024. Không thấy phí Bitcoin tăng nhiều hơn một cách rõ ràng khi các khối (lô giao dịch) đầy hơn hoặc khi một vài thợ đào lớn tạo ra phần lớn số khối. Không khoảng nào cho phép kết luận dứt khoát về điều này.
- **F24** (critical, segment 248): “Không khoảng nào cho phép kết luận rằng phí Bitcoin tăng nhiều hơn” gives only one side of the limitation. The English says the estimated increases were not clearly larger and that none of the intervals settles the question either way.  
  Proposed fix: Các chấm biểu thị ước lượng, kèm khoảng ước lượng 95%, cho giai đoạn 2016–2024. Không thấy phí Bitcoin tăng nhiều hơn một cách rõ ràng khi các khối (lô giao dịch) đầy hơn hoặc khi một vài thợ đào lớn tạo ra phần lớn số khối. Không khoảng nào cho phép kết luận dứt khoát về điều này.
- **F25** (critical, segment 269): “Các số đếm này không cho thấy” confines the final limitation to the counts. The English first says the counts do not show that the floor was binding, then cautions against drawing conclusions from the near-zero result about whether fees could respond or what caused the result.  
  Proposed fix: Những quan sát này không cho thấy phí không thể phản ứng, cũng không cho thấy mức sàn là nguyên nhân khiến phản ứng ước tính gần bằng không.
- **F26** (major, segment 271): “Tạo thành một dải từ góc dưới bên trái lên góc trên bên phải” suggests a band extending between the corners, rather than an overall upward tendency. “Mối quan hệ đã khớp” also does not clearly identify the line as a model estimate.  
  Proposed fix: Nhìn chung, các chấm có xu hướng cao dần từ trái sang phải: nhịp tạo khối chậm hơn đi kèm với mức phí cao hơn. Đường kẻ biểu thị mối liên hệ ước lượng từ mô hình sau khi tính đến giá bitcoin.
- **F27** (critical, segment 273): “Không đo được giá phản ứng ra sao” suggests a failed attempt or an inability to measure the price response. The English limits what this study shows: an association, not a cause or a measured price response.  
  Proposed fix: Điều đó phù hợp với tình trạng khan hiếm dung lượng khối, nhưng nghiên cứu cho thấy một mối liên hệ, chứ không chỉ ra nguyên nhân hay đưa ra số đo về phản ứng của giá.
- **F28** (major, segment 275): “Nối hai thứ này với nhau” is opaque and points back to mining and demand. In context, the proposed mechanism could explain the measured link between block pace and fees.  
  Proposed fix: Một yếu tố làm hoạt động khai thác và nhu cầu cùng biến động, chẳng hạn một đợt hoạt động tăng vọt khi giá biến động, cũng có thể tạo ra mối liên hệ giữa nhịp tạo khối và mức phí.
- **F29** (critical, segment 276): “Kết quả kiểm định độ tập trung của chúng tôi chưa xác định” can suggest that the result has not been determined yet. The English reports a completed but unresolved test. “Cho kết quả theo chiều ngược” also states the direction more categorically than “pointed the other way.”  
  Proposed fix: Phép kiểm định của chúng tôi về độ tập trung chưa cho kết quả dứt khoát, và một kiểm tra bổ sung có thêm số hạng tương tác giữa nguồn cung và năm (không loại bỏ các tác động theo thời gian) cho dấu hiệu theo chiều ngược với dự đoán về việc hạn chế dung lượng khối.

## Could not verify

- The supplied excerpts do not establish whether segment 160 is the first use of “coinbase” on the page and therefore requires the glossary’s first-use explanation.
