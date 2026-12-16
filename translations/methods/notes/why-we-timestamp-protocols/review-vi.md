# Translation review: /vi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `6870eae7781f24361a1e9707866e54384513ba23b1f141c0c4bfae763d4ddeaf`; 9512 tokens in, 7664 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to preserve the time bound established by a Bitcoin timestamp, make clear that the confirming runs used previously explored data, and state explicitly that analyses affected by changes after results are seen are relabelled exploratory.

## Findings

- **F1** (major, segment 1): “Đóng dấu thời gian kiểm định” does not clearly say that the tests are what the authors timestamp, and the title drops “we.”  
  Proposed fix: Vì sao chúng tôi đóng dấu thời gian cho các kiểm định trước khi xem kết quả
- **F2** (major, segment 2): “Đóng dấu thời gian trên Bitcoin” leaves the object of timestamping unstated, and “thiếu sót ở đâu” does not clearly attribute the shortcomings to the authors.  
  Proposed fix: Vì sao chúng tôi ghi lại các kiểm định của mỗi nghiên cứu trước lần chạy xác nhận và đóng dấu thời gian cho các kiểm định đó trên Bitcoin, việc này chứng minh được gì và chúng tôi còn thiếu sót ở những điểm nào.
- **F3** (critical, segment 5): “Một quy luật” upgrades an observed pattern to a rule or regularity. The English does not establish that the pattern reflects any underlying rule.  
  Proposed fix: Một mẫu hình tìm thấy trong dữ liệu hầu như luôn có thể được giải thích sau khi đã quan sát thấy nó.
- **F4** (major, segment 9): “Kích thước đầu ra” suggests data size rather than the amount in an output. The English “output size” does not specify which measure is intended.  
  Proposed fix: If it means amount, use “theo số tiền của mỗi đầu ra (output)”; if it means data size, use “theo kích thước dữ liệu của mỗi đầu ra (output)”.
- **F5** (critical, segment 9): “Một quy luật” makes the apparent pattern sound like an underlying rule, although the paragraph explicitly allows that it may be noise.  
  Proposed fix: … chọn khoảng thời gian, ngưỡng hay nhóm so sánh khiến mẫu hình có vẻ mạnh nhất.
- **F6** (critical, segment 10): In “trước khi tuyển bệnh nhân từ năm 2005,” the date can be read as referring to patient enrolment. Since 2005 refers to how long the journals have imposed the requirement.  
  Proposed fix: … và kể từ năm 2005, các tạp chí y khoa hàng đầu đã yêu cầu phải đăng ký thử nghiệm trước khi bắt đầu tuyển bệnh nhân [2].
- **F7** (critical, segment 10): “Chỉ 36% lần lặp lại có kết quả như vậy” says the replications obtained significant results. The English says they reported significant results, using the same measure for originals and replications.  
  Proposed fix: 97% số nghiên cứu gốc đã báo cáo kết quả có ý nghĩa thống kê, nhưng chỉ 36% số nghiên cứu lặp lại báo cáo kết quả như vậy [3, 4].
- **F8** (major, segment 12): “Giao thức cố định” can read as “a fixed protocol.” The English introduces the items that the protocol itself sets.  
  Proposed fix: Mỗi nghiên cứu có một giao thức xác nhận. Giao thức này ấn định:
- **F9** (major, segment 14): “Dữ liệu chính xác” can mean accurate data, rather than exactly which data are used. “Khoảng khối” also leaves the intended range of blocks unclear.  
  Proposed fix: dữ liệu cụ thể sẽ dùng: dải khối, những gì được tính là một quan sát và những gì bị loại trừ;
- **F10** (critical, segment 17): “Dữ liệu chúng tôi đã khám phá” can mean data the authors discovered. The limitation is that the authors had already examined these same data during exploration.  
  Proposed fix: Trong các nghiên cứu của chúng tôi cho đến nay, lần chạy xác nhận dùng dữ liệu mà chúng tôi đã khảo sát trong giai đoạn khám phá. Vì vậy, đây là một kiểm tra định trước chứ không phải xác nhận bằng dữ liệu giữ lại, và mỗi nghiên cứu đều nêu rõ điều này.
- **F11** (major, segment 23): “Không muộn hơn khối đó” compares a time directly with a block and leaves the time bound awkwardly implicit.  
  Proposed fix: … rằng tệp đã tồn tại chậm nhất là khi khối đó được tạo.
- **F12** (critical, segment 27): “Đã tồn tại vào một thời điểm nhất định” states existence at a particular time rather than expressing the upper bound in “existed by a certain time.” “Chính xác tài liệu này” also leaves the reference to its exact contents unclear.  
  Proposed fix: Dấu thời gian chứng minh rằng tài liệu với đúng nội dung này đã tồn tại chậm nhất vào một thời điểm nhất định.
- **F13** (major, segment 29): “Cố định tài liệu, không cố định hành vi” can sound as though the timestamp prevents changes to the document but does not constrain conduct. The limitation is evidentiary: the timestamp says nothing about what the authors did.  
  Proposed fix: Dấu thời gian xác nhận phiên bản tài liệu đã tồn tại, chứ không xác nhận chúng tôi đã làm gì.
- **F14** (major, segment 30): “Cho kết quả như ý” casts the hypothetical selection in terms of a personally desired outcome. The English says only that someone could release the protocol that worked.  
  Proposed fix: Ai đó có thể đóng dấu thời gian cho nhiều giao thức và chỉ công bố giao thức có kết quả đáp ứng tiêu chí đã đặt ra.
- **F15** (major, segment 30): “Kết quả rỗng” without the glossary's “(null)” can be read as missing or empty results rather than the result category the authors commit to publishing.  
  Proposed fix: … cam kết công bố các kết quả rỗng (null), hẹp hơn và chưa kết luận được trong <a href="/research/">sổ đăng ký nghiên cứu</a> …
- **F16** (critical, segment 33): “Dán nhãn lại là khám phá” can mean labelling the analysis a discovery. The English says it loses its confirming status and is relabelled as exploratory analysis.  
  Proposed fix: Mọi thay đổi được thực hiện sau khi đã xem kết quả đều được ghi lại, và phần phân tích chịu ảnh hưởng được gắn lại nhãn là phân tích khám phá.
- **F17** (critical, segment 36): “Các kiểm định mà nó phải vượt qua” can make passing the tests sound like a requirement for a result to be published. The English refers to the tests against which the published result was to be assessed.  
  Proposed fix: … hay đối chiếu một kết quả đã công bố với các kiểm định đặt ra để xem kết quả đó có đạt yêu cầu hay không.
- **F18** (critical, segment 39): “Đã tồn tại vào ngày muộn hơn ấy” says the protocol existed on that later date, rather than preserving the upper bound in “existed by that later date.” The proof does not establish how much earlier the protocol existed.  
  Proposed fix: Bằng chứng đó chỉ cho thấy giao thức đã tồn tại chậm nhất vào ngày muộn hơn đó.
- **F19** (major, segment 41): “Tháng Giêng” can be understood as the first lunar month. This reference dates the bulletin to the Gregorian months January–February 2000.  
  Proposed fix: tháng 1–tháng 2 năm 2000

## Could not verify

- Segment 9: The supplied text does not establish whether “output size” means the amount in an output or its size in bytes.
- Segments 24–25: The two OpenTimestamps commands are referenced but not supplied, so their command text could not be checked.
