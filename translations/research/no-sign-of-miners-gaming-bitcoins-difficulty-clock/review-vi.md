# Translation review: /vi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `ccd71e1ec720d7ab6c5d5a8782e418f7e952ff30817b77c7bde25b2448226ee3`; 32442 tokens in, 10911 out; about $0.09.

## Verdict

Only after the fixes below. The translation omits Bitcoin from the standalone title and description, and several passages obscure what the study measured, what its thresholds mean, or how the confirmation was conducted.

## Findings

- **F1** (major, segment 1): “Điều chỉnh độ khó” omits Bitcoin, and “họ làm vậy” does not tell a reader seeing the title alone what miners might do.  
  Proposed fix: Cơ chế điều chỉnh độ khó của Bitcoin tạo động cơ để thợ đào can thiệp. Không thấy dấu hiệu họ làm vậy
- **F2** (major, segment 2): “Thợ đào” omits Bitcoin from the standalone description, and “dịch dấu thời gian” leaves the clock mechanism unexplained.  
  Proposed fix: Trong giai đoạn 2009–2026, không có bằng chứng cho thấy thợ đào Bitcoin giảm tốc độ khai thác hoặc ghi thời gian muộn hơn vào khối để việc khai thác dễ hơn sau lần điều chỉnh độ khó kế tiếp. Không thể loại trừ các tác động nhỏ hoặc đơn lẻ.
- **F3** (major, segment 5): “Dựa trên việc hai tuần vừa qua kéo dài bao lâu” sounds as though a fixed calendar fortnight can vary in length. The rule uses how long the preceding mining period actually took.  
  Proposed fix: Khoảng hai tuần một lần, Bitcoin điều chỉnh độ khó khai thác lên hoặc xuống dựa trên thời gian thực tế cần để khai thác các khối của chu kỳ vừa qua.
- **F4** (major, segment 14): The standalone limitation bullet uses the unexplained loanword “pool,” so a general reader may miss that the study cannot see what individual mining groups did either.  
  Proposed fix: <b>Những gì nghiên cứu không thấy được:</b> việc từng thợ đào hay từng nhóm khai thác đã làm gì, các trường hợp thao túng đơn lẻ, hoặc các tác động nhỏ hơn các ngưỡng chúng tôi đã đặt.
- **F5** (major, segment 26): “Thêm đúng hai giờ, như thông thường” adds exactness and makes a two-hour shift sound like routine behavior. The English says that an ordinary single-block shift of that size would remain permitted.  
  Proposed fix: Theo quy tắc thông thường, việc dịch dấu thời gian của một khối đơn lẻ về sau hai giờ vẫn được phép.
- **F6** (major, segment 30): In the standalone alt text, “tác động có ý nghĩa nhỏ nhất” can be read as the effect with the least significance, rather than the smallest effect large enough to matter. “Nửa xác nhận” and “Nửa khám phá” do not clearly name the data subsets.  
  Proposed fix: Đối với các lần điều chỉnh độ khó của Bitcoin, biểu đồ dùng chấm và đoạn thẳng để biểu thị từng ước tính và khoảng tương ứng theo tỷ lệ so với mức tác động nhỏ nhất có ý nghĩa thực tiễn. Nửa dữ liệu dùng để xác nhận: các khối ngày cuối đến chậm hơn +1,6% (−0,7% đến +3,9%); dấu thời gian cuối dịch muộn hơn +74 giây (+18 đến +132 giây). Nửa dữ liệu dùng để khám phá: các mức tương ứng là −0,8% và −48 giây. Đường đứt nét đánh dấu 100%.
- **F7** (major, segment 31): “Tác động có ý nghĩa nhỏ nhất” can make “nhỏ nhất” describe significance rather than effect size, obscuring what 100% represents.  
  Proposed fix: 100% = mức tác động nhỏ nhất có ý nghĩa thực tiễn
- **F8** (major, segment 35): “Bị đẩy muộn hơn” asserts a later timestamp even though the exploration estimate is negative. The label needs to identify a signed shift, not assert its direction.  
  Proposed fix: <tspan font-weight="650">Mức dịch dấu thời gian cuối, nửa dữ liệu khám phá:</tspan> −48 giây (−103 đến +5 giây)
- **F9** (major, segment 36): The repeated alt text uses “tác động có ý nghĩa nhỏ nhất,” which obscures the effect-size threshold, and “Nửa xác nhận” and “Nửa khám phá,” which do not clearly name the data subsets.  
  Proposed fix: Đối với các lần điều chỉnh độ khó của Bitcoin, biểu đồ dùng chấm và đoạn thẳng để biểu thị từng ước tính và khoảng tương ứng theo tỷ lệ so với mức tác động nhỏ nhất có ý nghĩa thực tiễn. Nửa dữ liệu dùng để xác nhận: các khối ngày cuối đến chậm hơn +1,6% (−0,7% đến +3,9%); dấu thời gian cuối dịch muộn hơn +74 giây (+18 đến +132 giây). Nửa dữ liệu dùng để khám phá: các mức tương ứng là −0,8% và −48 giây. Đường đứt nét đánh dấu 100%.
- **F10** (major, segment 37): “Tác động có ý nghĩa nhỏ nhất” can make “nhỏ nhất” describe significance rather than effect size, obscuring what 100% represents.  
  Proposed fix: 100% = mức tác động nhỏ nhất có ý nghĩa thực tiễn
- **F11** (major, segment 41): “Bị đẩy muộn hơn” asserts a later timestamp even though the exploration estimate is negative.  
  Proposed fix: <tspan font-weight="650">Mức dịch dấu thời gian cuối, nửa dữ liệu khám phá:</tspan> −48 giây (−103 đến +5 giây)
- **F12** (major, segment 48): “Tác động có ý nghĩa nhỏ nhất” leaves it unclear that the denominator is the minimum effect size deemed practically meaningful, not a measure of significance.  
  Proposed fix: Tỷ lệ so với mức tác động nhỏ nhất có ý nghĩa thực tiễn
- **F13** (major, segment 90): “Mức đẩy có ý nghĩa nhỏ nhất” does not clearly say that 600 seconds is the smallest timestamp shift that would matter in practice.  
  Proposed fix: 600 giây = mức dịch dấu thời gian nhỏ nhất có ý nghĩa thực tiễn
- **F14** (major, segment 101): “Mức đẩy có ý nghĩa nhỏ nhất” does not clearly say that 600 seconds is the smallest timestamp shift that would matter in practice.  
  Proposed fix: 600 giây = mức dịch dấu thời gian nhỏ nhất có ý nghĩa thực tiễn
- **F15** (major, segment 136): “Nhịp xuất hiện của các khối hoặc dấu thời gian ghi trong khối” replaces the English's single, broader reference to “the timing” with an explicit either-or formulation.  
  Proposed fix: Ở đây, câu hỏi là liệu chính thợ đào có tác động đến thời gian của các khối hay không.
- **F16** (critical, segment 167): “Các khối đến 977.759, 27 tháng 11 năm 2026, được đóng bởi khối 977.760” grammatically makes block 977,760 close the blocks collectively. It closes the last even period.  
  Proposed fix: các chu kỳ chẵn 16 đến 484 để xác nhận (235; đến khối 977.759, ngày 27 tháng 11 năm 2026; khối 977.760 khép lại chu kỳ chẵn cuối cùng)
- **F17** (critical, segment 167): “Để ngăn truy cập” adds an access-control purpose to a methodological disclosure. The English says only that the even-period data were not physically withheld.  
  Proposed fix: không có kết quả nào của chu kỳ chẵn được tính trước khi giao thức được đóng băng, nhưng dữ liệu của các chu kỳ chẵn không được giữ riêng về mặt vật lý.
- **F18** (major, segment 181): “Hành vi bù trừ của từng pool riêng lẻ” can mean that each pool compensates for its own behavior. The unresolved question is whether the behavior of different pools cancels out in the aggregate.  
  Proposed fix: vẫn chưa xác định được liệu hành vi của các nhóm khai thác riêng lẻ có triệt tiêu lẫn nhau và che khuất các tác động nhỏ hơn hoặc đơn lẻ hay không.
- **F19** (critical, segment 183): In “144 khoảng giữa các khối liên tiếp,” “liên tiếp” modifies the blocks, not the intervals. The definition requires 144 consecutive intervals, not just 144 intervals whose endpoints are adjacent blocks.  
  Proposed fix: <b>Cửa sổ:</b> 144 khoảng thời gian liên tiếp giữa các khối, tính theo dấu thời gian trong phần đầu khối (không theo thời điểm quan sát thấy khối đến), khoảng một ngày;
- **F20** (critical, segment 183): “Một dấu thời gian được ghi muộn hơn thời điểm thực” can describe the act of recording happening late. The measure increases when the timestamp value itself is later than the actual time.  
  Proposed fix: sao cho nếu giá trị dấu thời gian ghi trong khối muộn hơn thời điểm thực thì thước đo này tăng.
- **F21** (major, segment 241): “Lệnh đã được đóng băng” explicitly says the command itself was frozen. The English's modifier placement is less explicit; the audit account establishes that the command was unchanged and that the code was frozen.  
  Proposed fix: Lần thử thứ hai giống hệt, dùng lại cùng mã đã được đóng băng, cùng dữ liệu và cùng lệnh, bắt đầu mười giây sau và ghi kết quả.
- **F22** (major, segment 245): “Các tác động có ý nghĩa nhỏ nhất” obscures that what was fixed in advance was the minimum size of a practically meaningful effect, not the effects themselves.  
  Proposed fix: với mức tác động nhỏ nhất có ý nghĩa thực tiễn được ấn định trước cho từng phép kiểm tra.
- **F23** (major, segment 275): “Mức chậm của ngày cuối” makes the day itself sound slow. The named measure concerns how much more slowly blocks came on that day.  
  Proposed fix: <a href="/methods/measures/#difficulty-reset-last-day-excess">Mức chậm lại của các khối trong ngày cuối trước khi điều chỉnh độ khó</a> <span class="muted">(phiên bản 1)</span>

## Could not verify

- Which charts are designated page-only and how their labels, captions, and alt text appear in the rendered page or in standalone reuse.
