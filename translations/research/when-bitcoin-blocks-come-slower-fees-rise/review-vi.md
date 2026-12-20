# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `cd873546a9f03826ddd54b19a89433a8da240a9193ffee9a271a0e4cd30e02e6`; 32305 tokens in, 9577 out; about $0.08.

## Verdict

Only after the fixes below. The translation preserves the main numerical results and most of the qualifications, but several standalone texts can be misread as reporting percentage-based fees, and some passages change what was measured, what was tested, or what the study can conclude.

## Findings

- **F1** (major, segment 2): In the standalone description, “tỷ lệ phí” can read as a percentage charged rather than a fee per unit of block space. “Mức tập trung khai thác” also drops the reference to mining pools, and “chưa rõ” leaves it unclear whether the measures themselves or their effects remain unresolved.  
  Proposed fix: Từ 2016 đến 2024, mức phí trên mỗi đơn vị không gian khối Bitcoin tăng khi khối được tạo chậm hơn và giảm khi khối được tạo nhanh hơn; mức thay đổi lớn nhất ở phân khúc phí thấp. Chưa rõ mức độ đầy của khối hay mức độ tập trung giữa các nhóm khai thác có làm thay đổi phản ứng này hay không.
- **F2** (major, segment 8): In the standalone finding, “tỷ lệ phí điển hình” can be read as a typical percentage charge. The 36% is the relative increase in the fee per unit of block space, not a change in a percentage-based charge.  
  Proposed fix: <b>Từ 2016 đến 2024, khi số khối Bitcoin được tạo mỗi ngày giảm 10%, mức phí điển hình trên mỗi đơn vị không gian khối cao hơn khoảng 36%; mức phí này thay đổi nhiều nhất ở nhóm giao dịch có phí thấp nhất trên mỗi đơn vị không gian.</b>
- **F3** (major, segment 19): “Mỗi khối chứa một lượng giới hạn” does not identify what is limited. Following “gửi bitcoin,” it can be read as a limit on the amount of bitcoin a block can carry rather than on the space available for transactions.  
  Proposed fix: Mỗi khối chỉ có một lượng không gian giới hạn để chứa giao dịch
- **F4** (major, segment 54): “Một phần mười dung lượng khối” in the standalone alt text can mean a tenth of total block capacity, including unused space. The comparison is based on the space used in each block, ranked by fee per unit of space.  
  Proposed fix: Biểu đồ chấm về mức phí Bitcoin trên mỗi đơn vị không gian khối, kèm các khoảng ước lượng 95%, khi khối được tạo chậm hơn 10%: một phần mười không gian đã dùng trong mỗi khối có mức phí thấp nhất +79% (46% đến 104%), trung vị +36% (21% đến 46%), một phần mười có mức phí cao nhất +16% (8% đến 24%).
- **F5** (major, segment 55): “Dung lượng khối” can be read as total capacity rather than the space used to calculate the low-fee tenth.  
  Proposed fix: Một phần mười không gian đã dùng có phí theo dung lượng thấp nhất
- **F6** (major, segment 57): “Dung lượng khối” can be read as total capacity rather than the space used to calculate the high-fee tenth.  
  Proposed fix: Một phần mười không gian đã dùng có phí theo dung lượng cao nhất
- **F7** (major, segment 58): “Một phần mười dung lượng khối” in the standalone alt text can mean a tenth of total block capacity. The fee-rate comparison uses space actually occupied in each block.  
  Proposed fix: Biểu đồ chấm về mức phí Bitcoin trên mỗi đơn vị không gian khối, kèm các khoảng ước lượng 95%, khi khối được tạo chậm hơn 10%: một phần mười không gian đã dùng trong mỗi khối có mức phí thấp nhất +79% (46% đến 104%), trung vị +36% (21% đến 46%), một phần mười có mức phí cao nhất +16% (8% đến 24%).
- **F8** (major, segment 59): “Dung lượng khối” can be read as total capacity rather than the space used to calculate the low-fee tenth.  
  Proposed fix: Một phần mười không gian đã dùng có phí theo dung lượng thấp nhất
- **F9** (major, segment 61): “Dung lượng khối” can be read as total capacity rather than the space used to calculate the high-fee tenth.  
  Proposed fix: Một phần mười không gian đã dùng có phí theo dung lượng cao nhất
- **F10** (major, segment 83): “Điều mà việc hạn chế dự đoán” makes the act of restricting space sound like the source of the prediction. The weaker response is opposite to what the hypothesis of space restriction predicts.  
  Proposed fix: (phản ứng yếu hơn, ngược chiều với dự đoán của giả thuyết hạn chế không gian khối)
- **F11** (major, segment 91): “Bằng hai kịch bản gán khối (cận dưới và cận trên)” adds a claim about how the uncertainty is bounded. It can be read as saying those two scenarios bound the actual uncertainty in pool attribution, whereas the methods describe them as conditional assignments.  
  Proposed fix: Chúng tôi đặt giới hạn cho sự bất định đó thay vì đoán.
- **F12** (major, segment 96): “Tập trung hơn vào một số ít pool” makes a small number of pools sound like a condition of the test. The English asks whether the effect grows as mining-pool concentration increases.  
  Proposed fix: và liệu tác động có mạnh hơn khi mức độ tập trung giữa các nhóm khai thác tăng hay không.
- **F13** (major, segment 98): “Mức độ chặt của thị trường” can suggest how tightly the market was regulated. Here “tight” refers to how scarce available block space was relative to demand.  
  Proposed fix: Với những ai quan tâm đến năng lực xử lý giao dịch của Bitcoin, đây là thước đo mức độ eo hẹp của nguồn cung không gian khối so với nhu cầu trong những năm này: những thay đổi nhỏ về nguồn cung cũng có tác động lớn.
- **F14** (major, segment 101): “Tập trung hơn vào một số ít pool” narrows the prediction to an apparent small-group condition; the tested prediction was a stronger response at higher pool concentration.  
  Proposed fix: rằng phản ứng mạnh hơn khi mức độ tập trung giữa các nhóm khai thác cao hơn
- **F15** (major, segment 104): “Khi mức sàn phí có tác dụng” means whenever the floor has an effect. “When the fee floor binds” refers to the more specific condition in which fees are at the floor.  
  Proposed fix: Khi phí chạm mức sàn, bao nhiêu không gian khối không được dùng, và ai trả cao hơn mức sàn?
- **F16** (major, segment 108): “Một thị trường thắt chặt” can suggest a market undergoing a tightening process, rather than a market with little spare supply relative to demand.  
  Proposed fix: Nghiên cứu này cho thấy nguồn cung eo hẹp so với nhu cầu trong một thị trường cụ thể, chứ không đưa ra quy luật cho các thị trường khác.
- **F17** (major, segment 136): “Mức độ tập trung hoạt động khai thác vào một số ít pool” makes the unresolved result sound specific to mining concentrated among a small number of pools. The unresolved question concerns the response to mining-pool concentration as measured.  
  Proposed fix: Vẫn chưa rõ mức độ đầy của khối hay mức độ tập trung giữa các nhóm khai thác có làm thay đổi phản ứng đó hay không.
- **F18** (critical, segment 140): “Sau khi đã xem các phiên 1–3” can mean after watching the sessions, rather than after seeing what the exploratory analyses showed. That distinction matters to the disclosure that the thresholds were not set blind.  
  Proposed fix: được đặt sau khi chúng tôi đã xem kết quả của các phiên khám phá 1–3.
- **F19** (critical, segment 144): “Một số yếu tố chủ yếu tác động ở đầu rẻ” presents the low-fee effect as established. The English keeps it within the scope of possible, untested mechanisms.  
  Proposed fix: trong đó một số yếu tố có thể tác động chủ yếu ở phân khúc phí thấp.
- **F20** (major, segment 149): “Tỷ lệ phí trung vị của khối” describes a median within an individual block. The reported slope uses the period-level median of the individual blocks’ median fee rates.  
  Proposed fix: Giai đoạn 2016–2024, giữa hai chu kỳ độ khó liên tiếp, trung vị theo chu kỳ của các tỷ lệ phí trung vị từng khối thay đổi -2,89 điểm log trên mỗi điểm log thay đổi của số khối mỗi ngày (-3,62 đến -1,82), sau khi kiểm soát lợi suất giá.
- **F21** (critical, segment 181): “Không cách nào xử lý được” can mean there is no way to handle mislabelled tags or pools under common control. The English states only that neither of the two assignment scenarios handles them.  
  Proposed fix: và cả hai kịch bản đều không xử lý trường hợp thẻ bị gắn nhầm hoặc nhiều nhóm khai thác nằm dưới cùng một quyền kiểm soát.
- **F22** (major, segment 184): “Tăng khi hoạt động khai thác tập trung hơn vào một số ít pool” adds a small-group condition to the reported relationship in the cited work. The English says the fee spreads and excess fees rise with pool concentration.  
  Proposed fix: và chênh lệch phí cùng "phí vượt mức" tăng khi mức độ tập trung giữa các nhóm khai thác tăng
- **F23** (major, segment 185): “Tập trung hơn vào một số ít pool” narrows the prediction to an apparent small-group condition; the prediction tested was that the response strengthens as pool concentration increases.  
  Proposed fix: rằng phản ứng mạnh hơn khi mức độ tập trung giữa các nhóm khai thác cao hơn

## Could not verify

- The rendered charts, including whether any axis labels or units are visible in the images but absent from the numbered segments.
- Which charts are explicitly marked as page-only and which texts are reused separately beyond the supplied title, description, labels and alt text.
