# Translation review: /vi/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `938fae6384e21a4357068e15d717d4797e765b15859d54aeef99b54af9378aa5`; 23687 tokens in, 10019 out; about $0.07.

## Verdict

Only after the fixes below. The translation changes protected formula text and leaves several definitions open to materially different readings, including what counts as prior data exploration, which coin stock is measured, and how the fee-rate groups are ranked.

## Findings

- **F1** (major, segment 1): “Các định nghĩa vận hành của TEN” can read as definitions about how TEN operates. The title refers to definitions that specify how terms and measures are applied in the research.  
  Proposed fix: Các định nghĩa thao tác của TEN
- **F2** (major, segment 4): “Các định nghĩa vận hành của TEN” repeats the misleading title: “operational” describes the definitions, not TEN's operations.  
  Proposed fix: Các định nghĩa thao tác của TEN
- **F3** (major, segment 18): “Lấy mẫu lại các đoạn lịch sử” reads as resampling portions of history rather than stretches of the historical data. The latter is the procedure being defined.  
  Proposed fix: Trong các nghiên cứu của chúng tôi, đó là khoảng giá trị phù hợp với dữ liệu, được tạo ra bằng cách lấy mẫu lại các đoạn dữ liệu lịch sử.
- **F4** (major, segment 31): “Chỉ-theo-tuổi” sounds like spending broken down by age. “Aging-only” is a counterfactual in which only the age mix changes and the spending rate in each band stays at its base-period value.  
  Proposed fix: Kịch bản chỉ thay đổi cơ cấu tuổi cho biết mức chi tiêu sẽ quan sát được nếu mỗi dải tuổi giữ nguyên tốc độ chi tiêu của giai đoạn 2013–16 trong khi cơ cấu tuổi thay đổi. Kịch bản cơ cấu tuổi cố định áp dụng tốc độ chi tiêu thực tế của từng dải cho cơ cấu tuổi của giai đoạn 2013–16.
- **F5** (critical, segment 44): “Một chu kỳ độ khó (khoảng hai tuần)” adds “khoảng” to the English description “one two-week difficulty period.” The English uses the nominal two-week period here; it states the approximation separately in segment 114.  
  Proposed fix: Tốc độ xuất hiện của các khối trong một chu kỳ độ khó hai tuần. Bitcoin đặt mục tiêu 144 khối mỗi ngày.
- **F6** (major, segment 70): The glossary entry names the technical term “output” as “đầu ra giao dịch” instead of using the fixed bilingual label “đầu ra (output).”  
  Proposed fix: Coin — đầu ra (output)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F7** (major, segment 71): “Coin (đầu ra giao dịch)” repeats the non-glossary label in the accessible link text.  
  Proposed fix: Liên kết đến mục Coin — đầu ra (output)
- **F8** (major, segment 75): The sentence that explicitly tells readers what label the project uses quotes only “đầu ra,” omitting “output” from the fixed bilingual term.  
  Proposed fix: Chúng tôi dùng &quot;đầu ra&quot; (output) khi đếm những gì giao dịch tạo ra, và dùng &quot;coin&quot; khi theo dõi một đầu ra cho đến lúc nó được chi tiêu.
- **F9** (critical, segment 89): The divisor “100,000,000” and the class thresholds “10,000” were changed to dotted numerals inside protected inline code. Vietnamese number formatting applies to prose, not to this formula.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F10** (major, segment 124): “Giao thức đóng băng” can mean a protocol for freezing something. “Frozen” describes the state of the protocol itself.  
  Proposed fix: Giao thức đã được đóng băng<a class="perm" href="#frozen-protocol" aria-label="Link to Frozen protocol">#</a>
- **F11** (major, segment 125): “Giao thức đóng băng” repeats the ambiguous label in the accessible link text.  
  Proposed fix: Liên kết đến mục Giao thức đã được đóng băng
- **F12** (critical, segment 131): “Dữ liệu đã được khám phá trước đó” can mean that the data had already been discovered. The limitation concerns prior exploratory analysis of the data, which weakens the evidential weight of the result.  
  Proposed fix: Nếu dữ liệu đã qua phân tích thăm dò, nghiên cứu sẽ nêu rõ điều đó, và kết quả có sức nặng bằng chứng thấp hơn.
- **F13** (major, segment 146): “Nó nhìn thấy toàn mạng” does not clearly convey that the measure aggregates across the network, and “chúng sẽ triệt tiêu lẫn nhau” leaves unclear what cancels out. It is the effects of opposing actions.  
  Proposed fix: Chỉ số này đo ở cấp toàn mạng. Nếu các thợ đào khác nhau hành động theo những hướng trái ngược, tác động của các hành động đó sẽ triệt tiêu lẫn nhau.
- **F14** (major, segment 166): “Tuổi trung bình khi chi tiêu” can be read on its own as the average age of the people spending. The measure is the age of the coins when they are spent.  
  Proposed fix: Tuổi trung bình của coin tại thời điểm được chi tiêu<a class="perm" href="#age-at-spending" aria-label="Link to Mean age at spending">#</a>
- **F15** (major, segment 167): “Tuổi trung bình khi chi tiêu” leaves the subject of the age measure unclear in the accessible link text as well.  
  Proposed fix: Liên kết đến mục Tuổi trung bình của coin tại thời điểm được chi tiêu
- **F16** (critical, segment 188): The modulus in the protected formula was changed from “1,000” to “1.000,” which can be read as a decimal value in code notation.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F17** (critical, segment 202): The modulus in the protected formula was changed from “10,000” to “10.000,” which can be read as a decimal value in code notation.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F18** (critical, segment 214): “Quanh 1, 2, 2,5 hoặc 5 × 10ⁿ đô la, từ $0,50” can attach the multiplier only to 5 and leaves the reference for the $0.50 floor unclear. That changes which amounts qualify. The English notation is also compressed; the proposed wording assumes the multiplier applies to all four coefficients.  
  Proposed fix: Một coin đạt điều kiện số tròn nếu giá trị của nó theo giá đóng cửa trong ngày chênh không quá 1% so với một mốc tròn. Các mốc tròn có dạng k × 10ⁿ đô la Mỹ, với k là 1; 2; 2,5 hoặc 5, và chỉ dùng các mốc từ $0,50 trở lên.
- **F19** (major, segment 263): “Trong giao thức đóng băng” repeats the ambiguous name where the definition relies on the protocol already having been frozen.  
  Proposed fix: Được ghi trong giao thức đã được đóng băng trước lần chạy xác nhận.
- **F20** (critical, segment 287): “Bitcoin hiện đang tồn tại” points to the stock that exists now. The measure concerns bitcoin that was already in existence at the start of the measurement window, as specified in segment 289.  
  Proposed fix: Bao nhiêu trong số bitcoin đã có từ trước được chi tiêu trong một năm.
- **F21** (major, segment 303): “Dữ liệu không thể giải quyết” does not say what the data cannot resolve. The label means the result does not allow a conclusion, not that the underlying question cannot be resolved.  
  Proposed fix: Chưa phân định: khoảng ước lượng quá rộng hoặc cắt qua ngưỡng, nên không thể kết luận từ dữ liệu.
- **F22** (critical, segment 314): “Nhóm một phần mười số giao dịch có mức phí thấp nhất, ở giữa” can be read as ranking by total fees or as describing a middle tenth. The measure refers to positions in the distribution of fees per unit of block space: the lower tenth cutoff, the middle, and the upper tenth cutoff.  
  Proposed fix: Trong một chu kỳ hai tuần, mức phí trên mỗi đơn vị không gian khối tại một trong ba mốc của phân bố mức phí đó theo giao dịch: ngưỡng của nhóm một phần mười thấp nhất, mức ở giữa hoặc ngưỡng của nhóm một phần mười cao nhất.

## Could not verify

- The English in segments 214 and 216 does not explicitly group all four coefficients before × 10ⁿ. Confirm that the multiplier applies to all four before adopting the proposed wording in segment 214.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 86, 90, 96, 98, 100, 102, 116, 122, 124, 128, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 265, 267, 278, 284, 290, 302, 308, 314, 320, 328, 334, 342, 348, 354, 369, 376, 382, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.11.

Only after the fixes below. The translation drops the study period and obscures the narrowing gap in a repeated title, makes a measure based on multiples of 10,000 sats sound like a count at exactly 10,000 sats, and assigns a cross-year average to the denominator alone.

- **F23** (major, segment 4): “Đếm từng thước đo” makes the measures themselves sound like the things being counted. The English promises to explain what is counted and how for each measure.  
  Proposed fix: Giải thích bằng lời dễ hiểu các thuật ngữ trong các nghiên cứu về Bitcoin của chúng tôi và nêu chính xác chúng tôi đếm như thế nào cho từng chỉ số. Bạn có thể đặt liên kết đến bất kỳ mục nào.
- **F24** (major, segment 28): “Coin mới” can mean newly created coins rather than relatively young coins. “Nhiều coin cũ hơn không trông như chi tiêu ít hơn” also obscures the point: a change in the age mix can make spending appear to fall.  
  Proposed fix: Một cách để so sánh mức chi tiêu giữa các năm trên cùng cơ sở. Cách này giữ nguyên tỷ trọng của coin có tuổi cao và coin có tuổi thấp, để việc số coin có tuổi cao tăng không tạo ấn tượng rằng mức chi tiêu giảm.
- **F25** (critical, segment 90): “Trong những năm đó” drops 2014–25 from the Vietnamese title and depends on outside context. “Gần đây ít hơn” can mean that large coins were spent less in absolute terms, rather than that their lead over small coins narrowed.  
  Proposed fix: [Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn coin chứa ít bitcoin, nhưng mức chênh lệch đã thu hẹp về cuối giai đoạn]
- **F26** (critical, segment 124): “Mẫu số được tính bằng cách lấy trung bình…” explicitly assigns the cross-year averaging to the denominator alone. The more natural reading of “averaged over years” is that the annual ratios are averaged. The English is ambiguous enough that the calculation should be checked before publication.  
  Proposed fix: Với mỗi năm, lấy số coin được dùng hết trong năm chia cho số coin chưa được chi tiêu trung bình mỗi ngày của nhóm kích cỡ đó. Sau đó lấy trung bình các tỷ lệ hằng năm.
- **F27** (major, segment 128): “Đầu ra có số tiền nhỏ” describes small outputs in general. “Dust” refers to outputs with very small amounts, not ordinary small outputs as a class.  
  Proposed fix: Những đợt có nhiều đầu ra với số tiền rất nhỏ (dust) và những đợt có nhiều giao dịch rác (spam) làm thay đổi chỉ số này.
- **F28** (critical, segment 130): “Trong những năm đó” omits 2014–25 from the Vietnamese title, and “gần đây ít hơn” can be read as an absolute decline rather than a narrower gap between large and small coins.  
  Proposed fix: [Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn coin chứa ít bitcoin, nhưng mức chênh lệch đã thu hẹp về cuối giai đoạn]
- **F29** (critical, segment 212): “Trong những năm đó” omits 2014–25 from the Vietnamese title, and “gần đây ít hơn” can be read as an absolute decline rather than a narrower gap between large and small coins.  
  Proposed fix: [Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn coin chứa ít bitcoin, nhưng mức chênh lệch đã thu hẹp về cuối giai đoạn]
- **F30** (major, segment 231): “Một số nguyên lần nghìn sats” does not clearly state the counting rule: the amount must be an exact multiple of one thousand sats.  
  Proposed fix: Tỷ lệ coin có số tiền tính bằng sats chia hết cho một nghìn. Một sat là một phần trăm triệu của một bitcoin.
- **F31** (critical, segment 245): “Số tiền tròn 10.000 sats” reads as exactly 10,000 sats. The examples show that the measure counts exact multiples of 10,000 sats.  
  Proposed fix: Tỷ lệ coin có số tiền là bội số của 10.000 sats, chẳng hạn đúng 50.000 hoặc 120.000. Một sat là một phần trăm triệu của một bitcoin.
- **F32** (major, segment 259): “Vượt quá mức chỉ riêng may rủi sẽ cho” leaves the hypothetical comparison unclear. The measure is the share above what would be expected by chance alone, not the full share near a round dollar value.  
  Proposed fix: Tỷ lệ coin có giá trị tính bằng đô la gần một số tròn như $20, sau khi trừ đi tỷ lệ dự kiến nếu việc gần số tròn chỉ là do ngẫu nhiên.
- **F33** (critical, segment 302): “Trong những năm đó” omits 2014–25 from the Vietnamese title, and “gần đây ít hơn” can be read as an absolute decline rather than a narrower gap between large and small coins.  
  Proposed fix: [Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn coin chứa ít bitcoin, nhưng mức chênh lệch đã thu hẹp về cuối giai đoạn]
- **F34** (critical, segment 308): “Là đủ lớn” turns “would be big enough” into a flat assertion. The definition concerns a threshold selected before the test, not a judgment that an observed result was large enough.  
  Proposed fix: Trước khi kiểm tra, chúng tôi xác định mức mà nếu kết quả đạt tới thì sẽ đủ lớn để đáng quan tâm.
- **F35** (major, segment 376): “Nó đã chi tiêu gấp mười lần lượng nó có” makes the size group sound like a spender. The example compares two quantities of bitcoin: the amount spent from that group in a year and the amount in the group.  
  Proposed fix: Lấy lượng bitcoin được chi tiêu trong một năm từ một nhóm coin phân theo kích cỡ, chia cho lượng bitcoin có trong nhóm đó. Chỉ số 10 nghĩa là lượng bitcoin được chi tiêu từ nhóm trong năm gấp mười lần lượng bitcoin có trong nhóm.
- **F36** (critical, segment 384): “Trong những năm đó” omits 2014–25 from the Vietnamese title, and “gần đây ít hơn” can be read as an absolute decline rather than a narrower gap between large and small coins.  
  Proposed fix: [Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn coin chứa ít bitcoin, nhưng mức chênh lệch đã thu hẹp về cuối giai đoạn]
