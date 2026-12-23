# Translation review: /vi/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `79bb0e9718335230ce8a22c1022c03fd030fe1abe01948e58ba19de2e2a22abb`; 33690 tokens in, 11943 out; about $0.19.

## Verdict

Only after the fixes below. The Vietnamese citations omit the study period in five places, several definitions blur what is counted or how a rate is calculated, and three inline formulas do not preserve the source code. The first uses of key terms also need the glossary’s explanations so readers do not mistake recorded bitcoin movements for payments.

## Findings

- **F1** (major, segment 2): In this standalone description, “từ khóa của chúng tôi” suggests search keywords rather than key terms used in the Bitcoin research.  
  Proposed fix: Giải thích bằng lời đơn giản ý nghĩa của các thước đo và thuật ngữ chính trong nghiên cứu về Bitcoin của chúng tôi, cách tính chính xác từng thước đo, các hạn chế và cách trích dẫn từng mục.
- **F2** (major, segment 25): “Tốc độ chi tiêu” can read as how fast coins are spent rather than a spending rate adjusted for the mix of coin ages.  
  Proposed fix: Tỷ lệ chi tiêu chuẩn hóa theo tuổi<a class="perm" href="#age-standardized-spending-rate" aria-label="Link to Age-standardized spending rate">#</a>
- **F3** (major, segment 26): “Tốc độ chi tiêu” suggests speed and should match the corrected measure heading.  
  Proposed fix: Liên kết đến Tỷ lệ chi tiêu chuẩn hóa theo tuổi
- **F4** (major, segment 28): The first explanatory use of “coin” and “chi tiêu” does not say that a coin is a separate piece of bitcoin or that spending here means movement, not necessarily payment. “Số coin có tuổi cao tăng lên” also foregrounds the raw count rather than the change in age mix that the adjustment addresses.  
  Proposed fix: Một cách để so sánh công bằng giữa các năm về mức chi tiêu (tức là mức di chuyển, không nhất thiết là thanh toán) của các coin, mỗi coin là một phần bitcoin riêng biệt. Cách này giữ nguyên tỷ trọng của coin có tuổi cao và coin có tuổi thấp, để tỷ trọng coin có tuổi cao tăng lên không tạo ấn tượng rằng mức chi tiêu giảm.
- **F5** (major, segment 30): “Chỉ-theo-tuổi” does not identify what varies in the hypothetical calculation, and “Cơ cấu-cố-định là các tốc độ thực tế” reads as a label for the observed rates themselves rather than a measure calculated by applying them to the base-period age mix.  
  Proposed fix: Chúng tôi chia các coin thành các nhóm tuổi và lấy giai đoạn 2013–16 làm cơ sở. Mức «chỉ thay đổi cơ cấu tuổi» là mức chi tiêu mà chúng tôi sẽ quan sát được nếu tỷ lệ chi tiêu của từng nhóm giữ nguyên như trong giai đoạn 2013–16, còn cơ cấu tuổi thay đổi. Mức «giữ cố định cơ cấu tuổi» được tính bằng cách áp dụng các tỷ lệ chi tiêu thực tế của từng nhóm cho cơ cấu tuổi của giai đoạn 2013–16. Phần còn lại là phần dư.
- **F6** (major, segment 81): “Tiền thối” is not the fixed term for a change output and differs from “tiền thừa” in the definition below the heading.  
  Proposed fix: Tiền thừa<a class="perm" href="#change" aria-label="Link to Change">#</a>
- **F7** (major, segment 82): “Tiền thối” does not match the fixed term or the corrected heading that this link names.  
  Proposed fix: Liên kết đến Tiền thừa
- **F8** (major, segment 88): “Tiền thối” switches away from the glossary term “tiền thừa,” and “đã tiêu” can sound like the bitcoin was paid away even though the sentence explains that most stays with the same owner.  
  Proposed fix: Tiền thừa khiến một coin được tính là đã được chi tiêu ngay cả khi phần lớn lượng bitcoin trong coin đó vẫn thuộc về cùng một chủ sở hữu.
- **F9** (critical, segment 90): The Vietnamese title replaces “In 2014–25” with “Trong cả giai đoạn đó.” It omits the dates and depends on an unstated period.  
  Proposed fix: Replace the bracketed title with “[Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu nhiều hơn coin chứa ít bitcoin, nhưng mức chênh lệch giảm về cuối giai đoạn]”.
- **F10** (major, segment 93): “Coin (đầu ra giao dịch)” does not identify Bitcoin in the heading. A reader seeing the entry on its own could take “coin” to mean a cryptocurrency rather than one separate piece of bitcoin.  
  Proposed fix: Coin bitcoin (đầu ra giao dịch)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F11** (major, segment 94): The link label “Coin (đầu ra giao dịch)” likewise leaves the referent of “Coin” unspecified and does not match the corrected heading.  
  Proposed fix: Liên kết đến Coin bitcoin (đầu ra giao dịch)
- **F12** (major, segment 98): The first use of “sats” leaves the unit in the exclusion threshold unexplained; the definition appears much later on the page.  
  Proposed fix: Các coin dưới 1.000 sats (mỗi sat là một phần trăm triệu của một bitcoin) không được đưa vào các nghiên cứu của chúng tôi.
- **F13** (major, segment 105): “Nhóm kích cỡ coin (đô la)” leaves the standalone heading unclear about both what a coin refers to and whether the grouping is by physical size or monetary value.  
  Proposed fix: Nhóm coin bitcoin theo giá trị tính bằng đô la<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F14** (major, segment 106): The label “Nhóm kích cỡ coin (đô la)” does not clearly identify the dollar-value grouping of bitcoin coins or match the corrected heading.  
  Proposed fix: Liên kết đến Nhóm coin bitcoin theo giá trị tính bằng đô la
- **F15** (major, segment 112): The translation changes the numeric formatting inside the inline formula from “100,000,000” and “10,000” to “100.000.000” and “10.000.” The code must stay unchanged.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F16** (critical, segment 124): “Chia cho … rồi lấy trung bình qua các năm” instructs the reader to average the ratios after division. The accompanying formula specifies a denominator that is itself the mean of the yearly daily averages.  
  Proposed fix: Lấy số coin được dùng hết tính theo năm chia cho số coin chưa được chi tiêu bình quân mỗi ngày trong nhóm. Mẫu số là trung bình của các mức bình quân ngày tính riêng cho từng năm.
- **F17** (critical, segment 130): “Trong cả giai đoạn đó” omits the explicit 2014–25 period from the Vietnamese title.  
  Proposed fix: Replace the bracketed title with “[Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu nhiều hơn coin chứa ít bitcoin, nhưng mức chênh lệch giảm về cuối giai đoạn]”.
- **F18** (major, segment 137): “Bitcoin làm việc thêm khối khó hơn hoặc dễ hơn” can be parsed as Bitcoin working harder or more easily, rather than Bitcoin adjusting how hard it is to add blocks.  
  Proposed fix: Khoảng hai tuần một lần (2.016 khối), Bitcoin điều chỉnh để việc thêm khối trở nên khó hơn hoặc dễ hơn, dựa trên dấu thời gian ghi trong các khối. Chúng tôi gọi cơ chế này là đồng hồ độ khó.
- **F19** (major, segment 139): “Nếu nhiều hơn” does not clearly identify what must be greater. The comparison is elapsed time against two weeks, not a larger number of blocks.  
  Proposed fix: Một chu kỳ gồm 2.016 khối. Nếu theo dấu thời gian, việc thêm 2.016 khối gần nhất mất chưa đến hai tuần, việc đào sẽ khó hơn. Nếu mất hơn hai tuần, việc đào sẽ dễ hơn.
- **F20** (major, segment 162): “Bài kiểm tra … khóa lại trước khi chạy” reads like an exam that is locked, rather than a research test whose specification is fixed before it is conducted.  
  Proposed fix: Phép kiểm tra được ghi thành văn bản và chốt trước khi thực hiện.
- **F21** (major, segment 164): “Các bài kiểm tra … trước lần chạy xác nhận” obscures that it is the research tests and their decision rules that are set before the confirmation run.  
  Proposed fix: Các phép kiểm tra, định nghĩa và quy tắc xác định đạt hay không đạt được ấn định trước khi tiến hành đợt kiểm tra xác nhận, cùng với mức hiệu ứng nhỏ nhất đáng quan tâm. Khi có thể, bản ghi được đóng dấu thời gian trên Bitcoin.
- **F22** (major, segment 172): “Mức chậm lại của ngày cuối” makes the day sound like the thing that slowed, rather than the time when Bitcoin added blocks more slowly.  
  Proposed fix: Mức chậm lại khi thêm khối vào ngày cuối trước khi điều chỉnh độ khó<a class="perm" href="#last-day-slowdown" aria-label="Link to Last-day slowdown before a reset">#</a>
- **F23** (major, segment 173): “Mức chậm lại của ngày cuối” leaves what slowed unclear and does not match the corrected measure heading.  
  Proposed fix: Liên kết đến Mức chậm lại khi thêm khối vào ngày cuối trước khi điều chỉnh độ khó
- **F24** (major, segment 181): “Chúng sẽ triệt tiêu lẫn nhau” leaves it unclear whether the miners or their actions cancel out. The limitation is that the effects cancel in the network-wide measure.  
  Proposed fix: Chỉ số này phản ánh toàn mạng. Nếu các thợ đào khác nhau có những hành động trái ngược nhau, tác động của các hành động đó sẽ triệt tiêu lẫn nhau.
- **F25** (major, segment 201): “Tuổi trung bình khi chi tiêu” can stand alone as the average age of people when they spend. The measure is the age of bitcoin coins when they are spent.  
  Proposed fix: Tuổi trung bình của coin bitcoin khi được chi tiêu<a class="perm" href="#age-at-spending" aria-label="Link to Mean age at spending">#</a>
- **F26** (major, segment 202): The accessible label “Tuổi trung bình khi chi tiêu” likewise does not say what is aged and does not match the corrected heading.  
  Proposed fix: Liên kết đến Tuổi trung bình của coin bitcoin khi được chi tiêu
- **F27** (major, segment 206): “Chiều cao khối khi chi tiêu” and “chiều cao khối khi tạo ra” leave the actions without a clear subject. The two heights refer to the blocks in which each coin was spent and created, not to the creation of those blocks as such.  
  Proposed fix: Với mỗi coin được dùng hết trong giai đoạn đó, chúng tôi lấy chiều cao của khối mà trong đó coin được chi tiêu, trừ đi chiều cao của khối mà trong đó coin được tạo ra, rồi chia cho 144 (số khối trong một ngày). Mỗi coin có trọng số như nhau.
- **F28** (critical, segment 212): “Trong cả giai đoạn đó” omits the explicit 2014–25 period from the Vietnamese title.  
  Proposed fix: Replace the bracketed title with “[Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu nhiều hơn coin chứa ít bitcoin, nhưng mức chênh lệch giảm về cuối giai đoạn]”.
- **F29** (major, segment 235): The divisor inside the inline formula was changed from “1,000” to “1.000.” Numeric localization must not alter inline code.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F30** (major, segment 249): The divisor inside the inline formula was changed from “10,000” to “10.000.” Numeric localization must not alter inline code.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F31** (critical, segment 302): “Trong cả giai đoạn đó” omits the explicit 2014–25 period from the Vietnamese title.  
  Proposed fix: Replace the bracketed title with “[Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu nhiều hơn coin chứa ít bitcoin, nhưng mức chênh lệch giảm về cuối giai đoạn]”.
- **F32** (major, segment 317): “Tốc độ chi tiêu theo số lượng” can suggest speed and leaves the counting unit unspecified. The measure is a rate based on the number of existing bitcoin coins, not their total bitcoin amount.  
  Proposed fix: Tỷ lệ chi tiêu theo số coin bitcoin hiện có<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F33** (major, segment 318): “Tốc độ chi tiêu theo số lượng” does not clearly distinguish a coin-count rate from speed and does not match the corrected heading.  
  Proposed fix: Liên kết đến Tỷ lệ chi tiêu theo số coin bitcoin hiện có
- **F34** (major, segment 326): “Tỷ lệ trên mỗi coin ban đầu” can sound like a separate rate for each coin. The denominator is the count of coins present at the start of the quarter.  
  Proposed fix: Mỗi coin chỉ có thể được chi tiêu một lần, nên tỷ lệ này được tính trên số coin có ở đầu quý, chứ không phải là số lượt chi tiêu lặp lại. Không tính các coin được tạo ra và chi tiêu trong cùng quý.
- **F35** (major, segment 331): “Tốc độ chi tiêu theo giá trị” can suggest speed weighted by market price. The measure is a rate weighted by the amount of bitcoin in the existing coins.  
  Proposed fix: Tỷ lệ chi tiêu theo lượng bitcoin trong các coin hiện có<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F36** (major, segment 332): “Tốc độ chi tiêu theo giá trị” leaves the weighting unit unclear and does not match the corrected heading.  
  Proposed fix: Liên kết đến Tỷ lệ chi tiêu theo lượng bitcoin trong các coin hiện có
- **F37** (critical, segment 336): “40% … sẽ được chi tiêu trong một năm với nhịp độ ấy” can read as a forecast. The English gives a conditional interpretation of an annualized rate, not a prediction.  
  Proposed fix: Giá trị 0,4 nghĩa là nếu nhịp độ đó giữ nguyên suốt một năm thì 40% lượng bitcoin trong các coin đó sẽ được chi tiêu.
- **F38** (major, segment 345): “Chưa phân định” is not the fixed result label and can suggest that two categories have not been distinguished, rather than that the evidence did not settle the result.  
  Proposed fix: Được ủng hộ, chưa xác định và bị loại trừ<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F39** (major, segment 346): “Chưa phân định” does not match the glossary’s result label or the corrected heading.  
  Proposed fix: Liên kết đến Được ủng hộ, chưa xác định và bị loại trừ
- **F40** (major, segment 348): “Quá nhỏ để đáng kể” can be read as a statement about statistical significance. The label refers to an effect below the size set as worth caring about.  
  Proposed fix: Các nhãn đơn giản cho kết quả kiểm tra: đáp ứng tiêu chí kiểm tra của chúng tôi, chúng tôi không thể xác định, hoặc hiệu ứng quá nhỏ để đáng quan tâm.
- **F41** (major, segment 350): “Chưa phân định” replaces the fixed result label, while “dữ liệu không thể giải quyết” does not clearly say that the available data could not settle the result.  
  Proposed fix: Được ủng hộ: kết quả đáp ứng quy tắc chúng tôi đã ghi lại trước khi thực hiện phép kiểm tra. Chưa xác định: khoảng ước lượng quá rộng hoặc cắt qua ngưỡng, nên dữ liệu không đủ để kết luận. Bị loại trừ: toàn bộ khoảng ước lượng nằm dưới mức hiệu ứng nhỏ nhất đáng quan tâm.
- **F42** (major, segment 352): “Chưa phân định” is not the fixed label. “Chúng tôi không thể biết” can also imply that the effect is unknowable, rather than that this test did not determine it.  
  Proposed fix: Kết quả «chưa xác định» không có nghĩa là không có hiệu ứng. Nó có nghĩa là chúng tôi không thể xác định được từ dữ liệu này.
- **F43** (major, segment 378): “Dải đó nắm giữ” and “dải đã chi tiêu” make a size category sound like an owner or spender. The denominator is the amount in coins in the category; the numerator is the amount moved from those coins.  
  Proposed fix: Lấy số sats được chi tiêu trong một năm từ các coin thuộc nhóm, chia cho số sats có trong các coin của nhóm tính bình quân mỗi ngày. Chỉ số vòng quay bằng 10 nghĩa là số sats được chi tiêu từ nhóm trong năm gấp mười lần lượng sats bình quân đó. Điều này không có nghĩa là mỗi coin được chuyển mười lần.
- **F44** (critical, segment 384): “Trong cả giai đoạn đó” omits the explicit 2014–25 period from the Vietnamese title.  
  Proposed fix: Replace the bracketed title with “[Trong giai đoạn 2014–25, coin chứa nhiều bitcoin được chi tiêu nhiều hơn coin chứa ít bitcoin, nhưng mức chênh lệch giảm về cuối giai đoạn]”.
- **F45** (major, segment 391): “Giữ khóa của bitcoin của một người” can make the keys sound like a property of the coins themselves. The wallet holds the keys that let the person use their bitcoin.  
  Proposed fix: Một ứng dụng hoặc thiết bị lưu các khóa cho phép một người sử dụng bitcoin của mình và gửi giao dịch của người đó. Một người có thể có nhiều ví.

## Could not verify

- Whether the bracketed Vietnamese study titles match the titles on the corresponding Vietnamese study pages; those pages were not supplied.
- Whether “spent more” in the title repeated in segments 90, 130, 212, 302 and 384 is meant to refer to frequency alone. The supplied English title does not specify that, so the proposed fix preserves the broader comparison.
