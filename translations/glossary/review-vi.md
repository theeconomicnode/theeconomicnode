# Translation review: /vi/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0daad5ae36959213f7a5230825cd4ab07d377f2efa8ca559889aabaf800e12bb`; 39254 tokens in, 13981 out; about $0.22.

## Verdict

Only after the fixes below. The Vietnamese translation omits the study period from a repeated title, makes several measurement definitions easier to misread, and does not consistently distinguish on-chain spending from payment. The cited results and their qualifications need to be clear in Vietnamese without relying on the adjacent English.

## Findings

- **F1** (major, segment 2): In the standalone description, “từ khóa” suggests search keywords rather than the key terms the glossary defines.  
  Proposed fix: Các thước đo và thuật ngữ chính trong nghiên cứu về Bitcoin của chúng tôi: ý nghĩa bằng lời dễ hiểu, cách tính chính xác, giới hạn và cách trích dẫn từng mục.
- **F2** (major, segment 4): “Đếm từng thước đo” says the measures themselves are counted, rather than telling readers that the glossary gives the exact counting method for each measure.  
  Proposed fix: Giải thích bằng lời dễ hiểu các thuật ngữ trong các nghiên cứu về Bitcoin của chúng tôi và nêu chính xác cách đếm dùng cho từng thước đo. Bạn có thể liên kết đến bất kỳ mục nào.
- **F3** (major, segment 8): “Chi tiêu,” the page’s first use of the spending term, has no required gloss. On its own it ordinarily suggests spending money on something, not moving bitcoin without necessarily paying anyone.  
  Proposed fix: In the spending button, replace “Chi tiêu” with “Chi tiêu (di chuyển bitcoin, không nhất thiết để thanh toán)”; leave the tags and attributes unchanged.
- **F4** (major, segment 28): “Coin cũ và coin mới” introduces “coin” without the required gloss. “Nhiều coin cũ hơn không trông như chi tiêu ít hơn” also obscures the point: a different age mix can make spending look lower.  
  Proposed fix: Đây là cách so sánh mức chi tiêu giữa các năm trên cùng một cơ sở. Mỗi coin là một phần bitcoin riêng biệt. Cách này giữ nguyên tỷ trọng coin đã tồn tại lâu và coin mới tạo, để việc có nhiều coin đã tồn tại lâu hơn không tạo ấn tượng rằng mức chi tiêu thấp hơn.
- **F5** (major, segment 30): “Chỉ-theo-tuổi” sounds like a calculation based solely on age. The scenario instead changes the age mix while holding each age band’s spending rate fixed. The label also needs to match the explanation in segment 198.  
  Proposed fix: Chúng tôi chia coin thành các nhóm tuổi và dùng giai đoạn 2013–16 làm cơ sở. Kịch bản chỉ thay đổi cơ cấu tuổi cho biết mức chi tiêu sẽ là bao nhiêu nếu mỗi nhóm giữ nguyên tỷ lệ chi tiêu của giai đoạn 2013–16 trong khi cơ cấu tuổi thay đổi. Kịch bản cơ cấu tuổi cố định dùng tỷ lệ chi tiêu thực tế của từng nhóm với cơ cấu tuổi của giai đoạn 2013–16. Phần còn lại là phần dư.
- **F6** (major, segment 43): “Xác định thời điểm của các coin” does not say which event is being dated. The next segment makes clear that the shortcut assigned creation times.  
  Proposed fix: Một cách tính nhanh thời điểm tạo coin mà nghiên cứu về chi tiêu của chúng tôi ban đầu sử dụng rồi thay thế.
- **F7** (major, segment 45): “Lượng tồn đầu quý đó” can read as a bitcoin balance. The error here was that the procedure classified particular outputs as already present at the start of the quarter.  
  Proposed fix: Lần quét đầu tiên &quot;gán thời điểm cho mọi đầu ra (output) theo điểm bắt đầu của nhóm 1.000 khối chứa đầu ra đó (nếu nhóm kéo dài qua mốc đầu quý thì các đầu ra được tạo ngay sau mốc đó bị tính vào tập hợp đầu ra đã có ở đầu quý)&quot;. Thay vào đó, phiên bản được công bố tách các nhóm đúng tại từng mốc đầu quý.
- **F8** (major, segment 93): The heading “Tiền thối” conflicts with the fixed term “tiền thừa,” already used in the definition of how change is counted.  
  Proposed fix: Tiền thừa<a class="perm" href="#change" aria-label="Link to Change">#</a>
- **F9** (major, segment 94): The accessible link label “Tiền thối” uses a different term from the glossary’s required heading.  
  Proposed fix: Liên kết đến mục Tiền thừa
- **F10** (major, segment 100): “Tiền thối” and “đã tiêu” break the glossary terminology at the point where the definition distinguishes on-chain spending from a change of owner.  
  Proposed fix: Tiền thừa khiến một coin được tính là đã được chi tiêu ngay cả khi phần lớn lượng bitcoin trong coin đó vẫn thuộc về cùng một chủ sở hữu.
- **F11** (critical, segment 102): “Trong những năm đó” omits 2014–25 from the Vietnamese title. “Gần đây ít hơn” can mean that large coins were spent less in absolute terms, rather than that the difference narrowed.  
  Proposed fix: Replace only the bracketed translation with “[Trong giai đoạn 2014–25, coin bitcoin lớn được chi tiêu thường xuyên hơn, nhưng chênh lệch nhỏ hơn trong thời gian gần đây]”.
- **F12** (major, segment 105): “Ngày yên ả” introduces a second name for the specifically defined “Ngày yên ắng” used by the C1 check.  
  Proposed fix: Loại C1 (kiểm tra trên các ngày yên ắng)<a class="perm" href="#class-c1" aria-label="Link to Class C1 (calm-day check)">#</a>
- **F13** (major, segment 106): “Ngày yên ả” in the accessible label does not match the defined term “Ngày yên ắng.”  
  Proposed fix: Liên kết đến mục Loại C1 (kiểm tra trên các ngày yên ắng)
- **F14** (major, segment 108): “Đáp án ra cùng năm như trước” can mean that the answer was produced in the same calendar year. C1 means that the repeated count identified the same year.  
  Proposed fix: Một nhãn từ nghiên cứu đầu tiên của chúng tôi. Chúng tôi đếm lại, chỉ dùng những ngày giá bitcoin ổn định. C1 nghĩa là lần đếm lại cho ra cùng một năm như lần đếm trước.
- **F15** (major, segment 110): “Được xác nhận trong những ngày yên ả” can describe when the confirmation happened, not which days supplied the data. The passage also renames the defined “ngày yên ắng” and uses “năm giao nhau” for a year when dollars moved ahead.  
  Proposed fix: Theo mục &quot;Quy tắc cho trang&quot; trong bản sửa đổi giao thức: &quot;C1: Y_calm bằng Y_frozen&quot; nghĩa là &quot;Có thể nêu năm đô la vượt lên, với kết quả đã được xác nhận bằng dữ liệu của các ngày yên ắng&quot;. Y_frozen là năm đô la vượt lên theo kết quả của các phép kiểm tra đã được đóng băng; Y_calm là năm đầu tiên mà từ đó mọi năm sau đều có kết quả &quot;đô la dẫn trước&quot; khi chỉ xét các ngày yên ắng. Các loại còn lại là C2 (vượt lên sớm hơn khi chỉ xét các ngày yên ắng), C3 (vượt lên muộn hơn hoặc không vượt lên khi chỉ xét các ngày yên ắng) và C4 (không xác định được).
- **F16** (major, segment 115): “Coin (đầu ra giao dịch)” leaves the loanword in a heading without identifying it as a piece of bitcoin, as the glossary requires.  
  Proposed fix: Coin bitcoin (đầu ra giao dịch)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F17** (major, segment 116): The accessible heading “Coin (đầu ra giao dịch)” likewise omits Bitcoin as the subject.  
  Proposed fix: Liên kết đến mục Coin bitcoin (đầu ra giao dịch)
- **F18** (major, segment 120): The exclusion at “1.000 sats” is the page’s first use of sats, but the unit is not explained there. “Chưa tiêu” also uses everyday spending language in the technical definition of a coin.  
  Proposed fix: Use “Về mặt kỹ thuật, đó là một đầu ra giao dịch chưa được chi tiêu (unspent transaction output).” and “Các nghiên cứu của chúng tôi không tính coin dưới 1.000 sats. Một sat là một phần trăm triệu của một bitcoin.”
- **F19** (major, segment 127): “Nhóm kích cỡ coin (đô la)” leaves “coin” unidentified and puts the dollar unit in parentheses without making clear that dollar value determines the classification.  
  Proposed fix: Nhóm coin bitcoin theo giá trị tính bằng đô la<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F20** (major, segment 128): The accessible label “Nhóm kích cỡ coin (đô la)” likewise needs to identify the subject and the basis of the classification.  
  Proposed fix: Liên kết đến mục Nhóm coin bitcoin theo giá trị tính bằng đô la
- **F21** (critical, segment 134): The translation changes the divisor and two classification boundaries inside protected inline code, replacing the English grouping marks with periods. This makes the formula ambiguous outside Vietnamese number formatting and violates the requirement to preserve code verbatim.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F22** (critical, segment 146): “Việc làm tròn … ở 10.000 sats trở lên” suggests actively rounding values or applying a minimum coin amount, not counting round amounts at a step of 10,000 sats or above. “Bên cạnh kết quả chính” changes the reference from the headline to the main result, and “xu hướng vẫn giữ nguyên” says the trend was unchanged rather than that it still held.  
  Proposed fix: Từ bảng &quot;Cách phân loại kết quả&quot; của giao thức: &quot;Đã xác nhận, hẹp hơn&quot; áp dụng khi &quot;T2, T5 đạt; T3 không đạt&quot;. Hệ quả được ghi trong bảng: &quot;Đô la chỉ giữ vị trí dẫn trước khi đếm các số tiền tròn theo bitcoin với bước từ 10.000 sats trở lên; kết quả ở bước 1.000 sats được nêu ngay cạnh tiêu đề. Xu hướng vẫn đứng vững.&quot;
- **F23** (major, segment 148): “Trang này đọc loại kết quả ấy như” is a literal rendering that obscures how the study interprets the result label. The distinction between already explored data and held-out data needs to stay explicit.  
  Proposed fix: Trong nghiên cứu đó, dữ liệu đã được khám phá từ trước. Vì vậy, trang này diễn giải nhãn kết quả là một kiểm tra định trước trên dữ liệu đã khám phá, chứ không phải là xác nhận bằng dữ liệu giữ lại.
- **F24** (major, segment 162): “Đầu ra có số tiền nhỏ” can describe ordinary small outputs, including the study’s small-coin categories. Here “dust” refers to outputs with very small amounts.  
  Proposed fix: Mỗi coin được tính một lần bất kể giá trị. Những đợt xuất hiện nhiều đầu ra có số tiền rất nhỏ (dust) và nhiều giao dịch spam làm thay đổi chỉ số này.
- **F25** (critical, segment 164): “Trong những năm đó” omits 2014–25, and “gần đây ít hơn” can imply less spending rather than a smaller difference.  
  Proposed fix: Replace only the bracketed translation with “[Trong giai đoạn 2014–25, coin bitcoin lớn được chi tiêu thường xuyên hơn, nhưng chênh lệch nhỏ hơn trong thời gian gần đây]”.
- **F26** (major, segment 186): “Đo phí dưới dạng mức phí” does not distinguish the total fee from the fee rate. The distinction is the point of the definition.  
  Proposed fix: Chúng tôi đo mức phí trên mỗi đơn vị không gian khối: số sats trả cho mỗi đơn vị không gian khối mà giao dịch chiếm (sats trên mỗi byte ảo).
- **F27** (major, segment 198): “Chỉ do già đi M” makes the label sound like a claim that individual coins getting older caused the result. This is a scenario that varies the mix of age groups while using the base-period rates.  
  Proposed fix: Theo giao thức: &quot;cơ cấu tuổi cố định F (cơ cấu tuổi của giai đoạn cơ sở × các tỷ lệ chi tiêu của quý này)&quot;, bên cạnh &quot;giá trị thực tế A&quot; và &quot;chỉ thay đổi cơ cấu tuổi M (cơ cấu tuổi của quý này × H)&quot;, với &quot;các tỷ lệ chi tiêu H và cơ cấu tuổi của giai đoạn cơ sở&quot;. Hazard là tỷ lệ chi tiêu của một nhóm tuổi.
- **F28** (major, segment 218): “Trước kỳ đặt lại” suggests a period of resetting. The measure is for the last day before the difficulty adjustment, a single boundary.  
  Proposed fix: Mức chậm lại trong ngày cuối trước lần điều chỉnh độ khó<a class="perm" href="#last-day-slowdown" aria-label="Link to Last-day slowdown before a reset">#</a>
- **F29** (major, segment 219): The accessible label likewise uses “kỳ đặt lại” for a single adjustment.  
  Proposed fix: Liên kết đến mục Mức chậm lại trong ngày cuối trước lần điều chỉnh độ khó
- **F30** (major, segment 227): In “chúng sẽ triệt tiêu lẫn nhau,” the pronoun can point to the miners rather than to the effects that offset each other in the network-wide measure.  
  Proposed fix: Thước đo này phản ánh toàn mạng. Nếu các thợ đào có những hành động theo hai hướng ngược nhau, tác động của các hành động đó sẽ triệt tiêu lẫn nhau.
- **F31** (major, segment 232): “Độ lệch dấu thời gian cuối trước kỳ đặt lại” does not identify the timestamp as the one on the final block and suggests a reset period rather than an adjustment boundary.  
  Proposed fix: Độ lệch dấu thời gian của khối cuối trước lần điều chỉnh độ khó<a class="perm" href="#timestamp-shift" aria-label="Link to Last-timestamp shift before a reset">#</a>
- **F32** (major, segment 233): The accessible label has the same ambiguity about which timestamp and which boundary are meant.  
  Proposed fix: Liên kết đến mục Độ lệch dấu thời gian của khối cuối trước lần điều chỉnh độ khó
- **F33** (major, segment 237): “Khoảng cách giữa khối cuối cùng và các khối lân cận” can mean distance in block height. The inputs are gaps in time.  
  Proposed fix: Thước đo tính bằng giây cho mỗi chu kỳ. Nó so sánh chênh lệch thời gian giữa khối cuối và các khối lân cận với đại lượng tương ứng của các khối khác trong chu kỳ.
- **F34** (major, segment 247): “Giá trị đối chứng” suggests individual numeric values, and “loại tiền placebo” leaves the control unexplained in Vietnamese. The controls are hypothetical currencies whose exchange rates follow the same movements.  
  Proposed fix: Đối chứng có cùng biến động tỷ giá (đồng tiền giả định)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F35** (major, segment 248): The accessible label “Giá trị đối chứng … (loại tiền placebo)” repeats the same misleading description of the controls.  
  Proposed fix: Liên kết đến mục Đối chứng có cùng biến động tỷ giá (đồng tiền giả định)
- **F36** (major, segment 252): “Từng giá trị trong 16 giá trị đối chứng” describes 16 scalar values, not 16 hypothetical currency controls. “Phần vượt của số tiền tròn” can also be read as an excess monetary amount rather than excess frequency.  
  Proposed fix: Theo giao thức: &quot;16 đối chứng có cùng biến động tỷ giá của đồng tiền đó (tỷ giá của chính đồng tiền ấy × các hằng số cố định được chọn sao cho không có số tròn nào được ánh xạ đến gần một số tròn khác)&quot;. Phần tỷ lệ số tiền tròn vượt mức ngẫu nhiên của một đồng tiền được so sánh với cùng thước đo tính cho từng đối chứng trong số 16 đối chứng của đồng tiền đó.
- **F37** (major, segment 254): “Vượt qua cả 16 placebo” can sound like passing 16 tests, which is precisely what the limitation says was not established. It means the measured value was higher than for each control.  
  Proposed fix: Việc thước đo cho giá trị cao hơn cả 16 đối chứng tự nó không phải là một kiểm định ý nghĩa thống kê, vì không có gì bảo đảm các đồng tiền giả định biến động theo cùng cách như đồng tiền thật.
- **F38** (major, segment 256): “Số tiền Bitcoin” does not clearly distinguish the amounts denominated in bitcoin from the dollar figures they are compared with. The bracketed translation also spells out the source’s numeric example “$50.”  
  Proposed fix: Replace only the bracketed translation with “[Các số tiền tính bằng bitcoin có khớp với các mốc tròn tính bằng đô la, chẳng hạn $50, không?]”.
- **F39** (major, segment 259): “Tuổi trung bình khi chi tiêu” can be read as the average age of people when they spend. The measure concerns how long coins had existed when they were used up.  
  Proposed fix: Tuổi trung bình của coin bitcoin khi được chi tiêu<a class="perm" href="#age-at-spending" aria-label="Link to Mean age at spending">#</a>
- **F40** (major, segment 260): The accessible label “Tuổi trung bình khi chi tiêu” likewise leaves whose age is measured unclear.  
  Proposed fix: Liên kết đến mục Tuổi trung bình của coin bitcoin khi được chi tiêu
- **F41** (critical, segment 270): “Trong những năm đó” omits 2014–25, and “gần đây ít hơn” can imply less spending rather than a smaller difference.  
  Proposed fix: Replace only the bracketed translation with “[Trong giai đoạn 2014–25, coin bitcoin lớn được chi tiêu thường xuyên hơn, nhưng chênh lệch nhỏ hơn trong thời gian gần đây]”.
- **F42** (major, segment 301): “Một số nguyên lần nghìn sats” is a mechanically assembled phrase that obscures the divisibility condition in the definition.  
  Proposed fix: Tỷ lệ coin có số tiền là bội số của một nghìn sats. Một sat là một phần trăm triệu của một bitcoin.
- **F43** (critical, segment 305): The protected code changes the modulus from “1,000” to “1.000,” which can be read as a decimal in code notation.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F44** (critical, segment 315): “Có số tiền tròn 10.000 sats” can mean coins containing exactly 10,000 sats. The definition covers all whole multiples of 10,000 sats, including the examples.  
  Proposed fix: Tỷ lệ coin có số tiền là bội số của 10.000 sats, chẳng hạn đúng 50.000 hoặc 120.000 sats. Một sat là một phần trăm triệu của một bitcoin.
- **F45** (critical, segment 319): The protected code changes the modulus from “10,000” to “10.000,” which can be read as a decimal in code notation.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F46** (major, segment 329): “Mức chỉ riêng may rủi sẽ cho” reads like a future outcome and obscures that the measure takes away an expected chance component.  
  Proposed fix: Tỷ lệ coin có giá trị tính bằng đô la gần một mốc tròn như $20, sau khi trừ phần tỷ lệ dự kiến nếu chỉ do ngẫu nhiên.
- **F47** (critical, segment 331): In “1, 2, 2,5 hoặc 5 × 10ⁿ đô la,” commas serve as both list and decimal separators, and the multiplication can appear to apply only to 5. All four coefficients generate dollar reference points.  
  Proposed fix: Một coin được tính nếu giá trị của nó theo giá đóng cửa trong ngày cách một mốc tròn không quá 1%. Các mốc tròn được tạo bằng cách nhân từng hệ số — 1; 2; 2,5; 5 — với 10ⁿ đô la, bắt đầu từ $0,50. Chúng tôi trừ đi một nửa tỷ lệ coin có giá trị cách các mốc đó 3–5%, dùng phần bị trừ để ước tính tỷ lệ trùng hợp do ngẫu nhiên. Các coin dưới $0,50 vẫn được tính vào tổng số coin nhưng không bao giờ được tính là tròn.
- **F48** (critical, segment 372): “Trong những năm đó” omits 2014–25, and “gần đây ít hơn” can imply less spending rather than a smaller difference.  
  Proposed fix: Replace only the bracketed translation with “[Trong giai đoạn 2014–25, coin bitcoin lớn được chi tiêu thường xuyên hơn, nhưng chênh lệch nhỏ hơn trong thời gian gần đây]”.
- **F49** (major, segment 387): “Theo số lượng” leaves it unclear what is counted, and “các coin hiện có” does not identify the coins as pieces of bitcoin in the heading.  
  Proposed fix: Tỷ lệ chi tiêu tính theo số coin bitcoin hiện có<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F50** (major, segment 388): The accessible label likewise leaves the counted unit unclear.  
  Proposed fix: Liên kết đến mục Tỷ lệ chi tiêu tính theo số coin bitcoin hiện có
- **F51** (major, segment 401): “Theo giá trị” can be understood as weighting by market value in dollars. This measure uses the amount of bitcoin rather than the number of coins or their dollar value.  
  Proposed fix: Tỷ lệ chi tiêu tính theo lượng bitcoin trong các coin hiện có<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F52** (major, segment 402): The accessible label “theo giá trị” also leaves the weighting unit open to a dollar-value reading.  
  Proposed fix: Liên kết đến mục Tỷ lệ chi tiêu tính theo lượng bitcoin trong các coin hiện có
- **F53** (critical, segment 406): “40% … sẽ được chi tiêu trong một năm với nhịp độ ấy” can read as a forecast. The English describes a conditional annual equivalent, not what will be spent.  
  Proposed fix: Giá trị 0,4 nghĩa là nếu nhịp độ đó được giữ nguyên trong một năm, lượng bitcoin được chi tiêu sẽ bằng 40% lượng bitcoin trong các coin ấy.
- **F54** (major, segment 415): “Chưa phân định” suggests that categories could not be distinguished and does not use the fixed result label “chưa xác định.”  
  Proposed fix: Được ủng hộ, chưa xác định và bị loại trừ<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F55** (major, segment 416): The accessible label uses “chưa phân định” instead of the fixed result label.  
  Proposed fix: Liên kết đến mục Được ủng hộ, chưa xác định và bị loại trừ
- **F56** (major, segment 420): “Chưa phân định … dữ liệu không thể giải quyết” obscures both the result label and the reason: the data did not suffice to settle the result under the threshold rule.  
  Proposed fix: Chưa xác định: khoảng ước lượng quá rộng hoặc cắt qua ngưỡng, nên dữ liệu không đủ để đưa ra kết luận.
- **F57** (critical, segment 422): “Chúng tôi không thể biết” can imply that the answer is unknowable. “We could not tell” refers to what could be determined from this test, and the glossary uses “chưa xác định” for the label.  
  Proposed fix: Chưa xác định không có nghĩa là không có hiệu ứng. Điều đó có nghĩa là chúng tôi không thể đưa ra kết luận từ dữ liệu này.
- **F58** (major, segment 428): “Lãnh địa” suggests a domain someone controls rather than one of the project’s research categories.  
  Proposed fix: Mảng nghiên cứu<a class="perm" href="#territory" aria-label="Link to Territory">#</a>
- **F59** (major, segment 429): The accessible label “Lãnh địa” repeats the misleading category name.  
  Proposed fix: Liên kết đến mục Mảng nghiên cứu
- **F60** (major, segment 431): “Lãnh địa nghiên cứu” does not convey the plain category meaning of “research areas.”  
  Proposed fix: Một trong năm mảng nghiên cứu mà chúng tôi dùng để phân loại mọi nghiên cứu.
- **F61** (major, segment 433): “Trỗi dậy và phối hợp” suggests a rise to power or prominence, not the emergence of order without a central authority. “Năm lãnh địa” also repeats the misleading category name.  
  Proposed fix: Replace “Năm lãnh địa và mô tả của chúng:” with “Năm mảng nghiên cứu và nội dung của từng mảng:” and “Trỗi dậy và phối hợp” with “Sự hình thành tự phát và phối hợp”.
- **F62** (major, segment 435): “Lãnh địa” in the limitation does not match the intended internal research classification.  
  Proposed fix: Mảng nghiên cứu là cách chúng tôi phân nhóm các nghiên cứu trong sổ đăng ký nghiên cứu. Đây không phải là một lĩnh vực của kinh tế học và không nói lên điều gì về kết quả của một nghiên cứu.
- **F63** (major, segment 443): The compressed list “ở nhóm một phần mười … ở giữa, hoặc ở nhóm một phần mười” can be read as defining a middle tenth. The middle is the median, not a group of that size.  
  Proposed fix: Trong một chu kỳ hai tuần, mức phí trả trên mỗi đơn vị không gian khối ở nhóm một phần mười giao dịch có mức phí thấp nhất, ở mức giữa (trung vị), hoặc ở nhóm một phần mười giao dịch có mức phí cao nhất.
- **F64** (major, segment 445): “Đơn vị của mức phí là sats trên mỗi byte ảo” assigns the unit to the fee itself rather than explicitly to the fee rate.  
  Proposed fix: Mức phí trên mỗi đơn vị không gian khối được tính bằng sats trên mỗi byte ảo; byte ảo là một đơn vị đo không gian khối.
- **F65** (critical, segment 458): “Nó đã chi tiêu gấp mười lần lượng nó có” makes the size group an actor that spends bitcoin. The example describes a ratio of bitcoin measured in the group, not the behavior of a spender.  
  Proposed fix: Lượng bitcoin được chi tiêu từ các coin trong một nhóm kích cỡ trong một năm, chia cho lượng bitcoin có trong nhóm. Giá trị 10 nghĩa là lượng bitcoin được chi tiêu bằng mười lần lượng bitcoin có trong nhóm.
- **F66** (critical, segment 460): “Dải đó nắm giữ” and “dải đã chi tiêu” turn a statistical group into a holder and spender. The numerator and denominator are quantities of sats, not actions by the group.  
  Proposed fix: Lấy số sats được chi tiêu từ các coin trong dải trong một năm, chia cho số sats bình quân mỗi ngày có trong các coin thuộc dải đó. Vòng quay bằng 10 nghĩa là số sats được chi tiêu bằng mười lần số sats bình quân có trong dải. Điều đó không có nghĩa là mỗi coin được chuyển đi mười lần.
- **F67** (critical, segment 466): “Trong những năm đó” omits 2014–25, and “gần đây ít hơn” can imply less spending rather than a smaller difference.  
  Proposed fix: Replace only the bracketed translation with “[Trong giai đoạn 2014–25, coin bitcoin lớn được chi tiêu thường xuyên hơn, nhưng chênh lệch nhỏ hơn trong thời gian gần đây]”.

## Could not verify

- Whether the Vietnamese renderings of quoted protocol headings and outcome labels in segments 110, 146 and 291 match the exact wording used on the referenced pages. The Vietnamese versions of those pages and protocols were not supplied.
