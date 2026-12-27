# Translation review: /vi/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `dcc4c394f3f94efa3ff78f9018becedc6a376b82e2be86103e22bcad6fca1338`; 39322 tokens in, 13827 out; about $0.22.

## Verdict

Only after the fixes below. Several definitions blur what is counted, the translated study title about larger coins loses both the study period and the narrowing of the gap, and some passages change how readers would interpret a result or its limitations.

## Findings

- **F1** (major, segment 2): In this standalone description, “từ khóa” suggests search keywords rather than the key terms the research uses and the glossary defines.  
  Proposed fix: Giải thích bằng lời đơn giản các thước đo và thuật ngữ chính chúng tôi dùng trong nghiên cứu về Bitcoin: ý nghĩa, cách tính chính xác từng thước đo, giới hạn và cách trích dẫn từng mục.
- **F2** (major, segment 4): “Đếm từng thước đo” says the measures themselves are counted, rather than that the glossary explains what and how each measure counts.  
  Proposed fix: Giải thích bằng lời đơn giản các từ dùng trong những nghiên cứu về Bitcoin của chúng tôi, kèm cách tính chính xác từng thước đo. Bạn có thể liên kết đến bất kỳ mục nào.
- **F3** (major, segment 8): At first use on this page, “Chi tiêu” has no gloss and ordinarily means spending money on something. Here it covers transfers that need not be payments.  
  Proposed fix: Replace the visible spending button label with “Chi tiêu (chuyển bitcoin, không nhất thiết là thanh toán)”, leaving the button tags and attributes unchanged.
- **F4** (major, segment 25): “Tốc độ chi tiêu chuẩn hóa theo tuổi” can read as spending standardized by people's ages. The ages are those of bitcoin coins.  
  Proposed fix: Tỷ lệ chi tiêu chuẩn hóa theo tuổi của coin bitcoin<a class="perm" href="#age-standardized-spending-rate" aria-label="Link to Age-standardized spending rate">#</a>
- **F5** (major, segment 26): The accessible label “chuẩn hóa theo tuổi” leaves whose age is meant unclear.  
  Proposed fix: Liên kết đến Tỷ lệ chi tiêu chuẩn hóa theo tuổi của coin bitcoin
- **F6** (major, segment 28): “Coin cũ và coin mới” is the first prose use of “coin,” but it does not explain that each coin is a separate piece of bitcoin, not a whole bitcoin or a type of currency.  
  Proposed fix: Một cách so sánh mức chi tiêu giữa các năm trên cùng cơ sở. Cách này giữ nguyên tỷ trọng của các coin có tuổi cao và các coin có tuổi thấp (mỗi coin là một phần bitcoin riêng lẻ), để việc có nhiều coin cũ hơn không bị hiểu nhầm là mức chi tiêu giảm.
- **F7** (major, segment 30): “Chỉ-theo-tuổi” does not identify what is allowed to change, and “là các tốc độ thực tế với cơ cấu tuổi” can read as a list of rates rather than one measure computed using a fixed mix. These are the same two calculations named in segment 198.  
  Proposed fix: Chúng tôi chia coin thành các nhóm tuổi và lấy giai đoạn 2013–16 làm cơ sở. Mức chi tiêu khi chỉ cơ cấu tuổi thay đổi là mức chúng tôi sẽ thấy nếu từng nhóm giữ nguyên tỷ lệ chi tiêu của giai đoạn 2013–16 trong khi cơ cấu tuổi thay đổi. Mức chi tiêu với cơ cấu tuổi cố định được tính từ tỷ lệ chi tiêu thực tế của các nhóm và cơ cấu tuổi của giai đoạn 2013–16. Phần còn lại là phần dư.
- **F8** (major, segment 43): In “các coin mà nghiên cứu … dùng lúc đầu rồi thay thế,” the relative clause reads as though the study initially used and then replaced the coins. It replaced the shortcut.  
  Proposed fix: Một cách rút gọn để xác định thời điểm tạo coin, được dùng lúc đầu trong nghiên cứu của chúng tôi về chi tiêu rồi được thay thế bằng cách khác.
- **F9** (major, segment 93): “Tiền thối” is not the fixed term for a change output and makes this heading look separate from “tiền thừa,” the name used for the same output elsewhere on the page.  
  Proposed fix: Tiền thừa<a class="perm" href="#change" aria-label="Link to Change">#</a>
- **F10** (major, segment 94): “Tiền thối” in the accessible label does not match the fixed term for a change output.  
  Proposed fix: Liên kết đến Tiền thừa
- **F11** (major, segment 100): “Tiền thối” changes the name of the output, and “đã tiêu” can be read as money actually paid out. This limitation is about how the coin is counted even when its bitcoin mostly stays with the same owner.  
  Proposed fix: Do có tiền thừa, coin vẫn được tính là đã chi tiêu ngay cả khi phần lớn lượng bitcoin trong coin đó vẫn thuộc về cùng một chủ sở hữu.
- **F12** (critical, segment 102): “Trong những năm đó” drops 2014–25 and depends on outside context. “Nhưng gần đây ít hơn” can mean large coins themselves were spent less recently, rather than that the difference between large and smaller coins narrowed. The translated title also omits bitcoin.  
  Proposed fix: Replace the bracketed translation with “[Trong giai đoạn 2014–25, các coin bitcoin lớn được chi tiêu thường xuyên hơn các coin nhỏ hơn, nhưng gần đây chênh lệch đó đã thu hẹp.]”
- **F13** (major, segment 105): “Kiểm tra ngày yên ả” sounds like a check of the days themselves and does not refer clearly to the defined category “Ngày yên ắng.”  
  Proposed fix: Loại C1 (kiểm tra trên các ngày yên ắng)<a class="perm" href="#class-c1" aria-label="Link to Class C1 (calm-day check)">#</a>
- **F14** (major, segment 106): “Kiểm tra ngày yên ả” in the accessible label obscures that the test uses the days defined as “Ngày yên ắng.”  
  Proposed fix: Liên kết đến Loại C1 (kiểm tra trên các ngày yên ắng)
- **F15** (critical, segment 108): “Đáp án ra cùng năm như trước” can mean the answer was produced in the same calendar year. C1 means that the year identified by the count did not change.  
  Proposed fix: Một nhãn từ nghiên cứu đầu tiên của chúng tôi. Chúng tôi đếm lại chỉ với những ngày giá bitcoin ổn định. C1 nghĩa là phép đếm lại xác định cùng một năm đô la vượt lên như lần trước.
- **F16** (critical, segment 110): “Năm giao nhau” suggests a year when the measures were equal, whereas the rule identifies a crossover into a dollar lead. “Được xác nhận trong những ngày yên ả” can also place the act of confirmation on those days rather than identify the data used, and it renames the defined calm-day category.  
  Proposed fix: Theo &quot;Quy tắc cho trang&quot; trong bản sửa đổi giao thức: &quot;C1: Y_calm bằng Y_frozen&quot; nghĩa là &quot;Có thể nêu năm đô la vượt lên và ghi rõ rằng năm đó đã được xác nhận bằng dữ liệu của các ngày yên ắng&quot;. Y_frozen là năm đô la vượt lên theo kết quả của các phép kiểm tra đã được đóng băng; Y_calm là năm đầu tiên mà kể từ đó, mọi năm sau đều có kết quả &quot;đô la dẫn trước&quot; khi chỉ xét các ngày yên ắng. Các loại còn lại là C2 (vượt lên sớm hơn khi chỉ xét các ngày yên ắng), C3 (vượt lên muộn hơn hoặc không vượt lên khi chỉ xét các ngày yên ắng) và C4 (không xác định được).
- **F17** (major, segment 115): “Coin (đầu ra giao dịch)” omits bitcoin from the heading, leaving the loanword open to the ordinary reading of a coin or a cryptocurrency.  
  Proposed fix: Coin bitcoin (đầu ra giao dịch)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F18** (major, segment 116): The accessible label “Coin (đầu ra giao dịch)” likewise does not identify the coin as a piece of bitcoin.  
  Proposed fix: Liên kết đến Coin bitcoin (đầu ra giao dịch)
- **F19** (major, segment 120): “1.000 sats” is the first use of sats and gives a study exclusion threshold without explaining the unit.  
  Proposed fix: Các coin dưới 1.000 sats bị loại khỏi các nghiên cứu của chúng tôi (một sat là một phần trăm triệu của một bitcoin).
- **F20** (major, segment 127): “Kích cỡ coin” can suggest physical size, and the heading does not say bitcoin. The classification is by the dollar value of a single bitcoin coin.  
  Proposed fix: Nhóm coin bitcoin theo giá trị (đô la Mỹ)<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F21** (major, segment 128): The accessible label repeats “kích cỡ coin” without identifying the bitcoin coin or the basis of classification clearly.  
  Proposed fix: Liên kết đến Nhóm coin bitcoin theo giá trị (đô la Mỹ)
- **F22** (major, segment 134): “100.000.000” and “10.000” localize separators inside protected inline code. The Vietnamese formatting belongs in prose, not in this formula.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F23** (critical, segment 146): “Việc làm tròn theo bitcoin” suggests actively rounding amounts rather than counting amounts that meet the roundness rule. “Bên cạnh kết quả chính” loses the requirement to state the 1,000-sat result next to the headline, and “xu hướng vẫn giữ nguyên” claims the trend is unchanged, not just that it still holds.  
  Proposed fix: Theo bảng &quot;Cách phân loại kết quả&quot; của giao thức: &quot;Đã xác nhận, hẹp hơn&quot; áp dụng khi &quot;T2, T5 đạt; T3 không đạt&quot;. Hệ quả được ghi như sau: &quot;Đô la chỉ dẫn trước khi xác định số tiền tròn theo bitcoin với bước từ 10.000 sats trở lên; kết quả với bước 1.000 sats được nêu ngay cạnh tiêu đề. Xu hướng vẫn đứng vững.&quot;
- **F24** (major, segment 153): “Vòng quay theo số lượng, theo dải kích cỡ” does not say what is counted. It can be read as turnover by quantity of bitcoin rather than by number of coins.  
  Proposed fix: Vòng quay tính theo số coin bitcoin trong từng nhóm kích cỡ<a class="perm" href="#count-turnover" aria-label="Link to Count turnover by size band">#</a>
- **F25** (major, segment 154): “Theo số lượng” in the accessible label does not identify coins as the unit being counted.  
  Proposed fix: Liên kết đến Vòng quay tính theo số coin bitcoin trong từng nhóm kích cỡ
- **F26** (major, segment 158): “Số coin chưa tiêu trung bình mà dải đó chiếm mỗi ngày” describes an amount the band accounts for, rather than plainly identifying the denominator as the count of unspent coins in that band.  
  Proposed fix: Lấy số coin bị dùng hết mỗi năm chia cho số coin chưa được chi tiêu bình quân mỗi ngày trong nhóm. Mẫu số là trung bình của các mức bình quân ngày tính riêng cho từng năm.
- **F27** (critical, segment 164): “Trong những năm đó” omits 2014–25, and “gần đây ít hơn” leaves the wrong impression that the spending rate itself necessarily fell, rather than that the gap narrowed. The translated title does not name bitcoin.  
  Proposed fix: Replace the bracketed translation with “[Trong giai đoạn 2014–25, các coin bitcoin lớn được chi tiêu thường xuyên hơn các coin nhỏ hơn, nhưng gần đây chênh lệch đó đã thu hẹp.]”
- **F28** (major, segment 171): “Bitcoin làm việc thêm khối khó hơn hoặc dễ hơn” can be parsed as Bitcoin itself working harder or more easily. The point is that the network changes how difficult it is to add blocks.  
  Proposed fix: Khoảng hai tuần một lần (2.016 khối), Bitcoin điều chỉnh độ khó của việc thêm khối, tăng hoặc giảm dựa trên các dấu thời gian ghi trên khối. Chúng tôi gọi cơ chế này là đồng hồ độ khó.
- **F29** (major, segment 186): “Đo phí dưới dạng mức phí” does not distinguish the fee paid from the fee rate calculated per unit of space.  
  Proposed fix: Chúng tôi đo phí theo đơn giá: số sats trả cho mỗi đơn vị không gian khối mà giao dịch chiếm (sats trên mỗi byte ảo).
- **F30** (major, segment 193): “Tốc độ chi tiêu cơ cấu cố định (fixed-mix)” leaves the fixed quantity unclear and appends an unexplained English label. It is the age mix of the bitcoin coins that stays fixed in the calculation.  
  Proposed fix: Tỷ lệ chi tiêu với cơ cấu tuổi cố định của coin bitcoin<a class="perm" href="#fixed-mix-velocity" aria-label="Link to Fixed-mix velocity">#</a>
- **F31** (major, segment 194): “Cơ cấu cố định (fixed-mix)” in the accessible label does not say which mix is fixed.  
  Proposed fix: Liên kết đến Tỷ lệ chi tiêu với cơ cấu tuổi cố định của coin bitcoin
- **F32** (major, segment 198): “Chỉ do già đi” presents M as the coins growing old rather than a calculation in which only the age mix changes. “Fixed-mix” is left untranslated here, obscuring its connection to the fixed-mix calculation in segment 30.  
  Proposed fix: Theo giao thức: &quot;F với cơ cấu tuổi cố định (cơ cấu tuổi của giai đoạn cơ sở × tỷ lệ chi tiêu của từng nhóm tuổi trong quý này)&quot;, cùng với &quot;A thực tế&quot; và &quot;M khi chỉ cơ cấu tuổi thay đổi (cơ cấu tuổi của quý này × H)&quot;, sử dụng &quot;các tỷ lệ chi tiêu H và cơ cấu tuổi của giai đoạn cơ sở&quot;. Hazard là tỷ lệ chi tiêu của một nhóm tuổi.
- **F33** (critical, segment 210): “Đã tồn tại vào ngày đó” states existence on that date without preserving the timestamp's explicit latest-date bound, “existed by that date.”  
  Proposed fix: Khi có thể, chúng tôi còn ghi bằng chứng về kế hoạch lên sổ ghi công khai của Bitcoin để cho thấy kế hoạch đã tồn tại chậm nhất vào ngày đó (một dấu thời gian).
- **F34** (major, segment 218): “Mức chậm lại của ngày cuối trước kỳ đặt lại” suggests a day slowing down and a reset period. The measure is about slower block arrivals on the last day before a difficulty adjustment.  
  Proposed fix: Mức chậm lại của nhịp thêm khối trong ngày cuối trước khi điều chỉnh độ khó<a class="perm" href="#last-day-slowdown" aria-label="Link to Last-day slowdown before a reset">#</a>
- **F35** (major, segment 219): “Của ngày cuối trước kỳ đặt lại” repeats the unclear subject and reset reference in the accessible label.  
  Proposed fix: Liên kết đến Mức chậm lại của nhịp thêm khối trong ngày cuối trước khi điều chỉnh độ khó
- **F36** (critical, segment 227): In “chúng sẽ triệt tiêu lẫn nhau,” the pronoun can refer to the miners themselves. The limitation is that opposite effects would cancel in a network-wide measure.  
  Proposed fix: Thước đo này phản ánh toàn mạng. Nếu các thợ đào khác nhau làm những việc có tác động trái chiều, các tác động đó sẽ triệt tiêu lẫn nhau trong số liệu toàn mạng.
- **F37** (major, segment 232): “Trước kỳ đặt lại” suggests a separate reset period rather than the difficulty adjustment event. “Dấu thời gian cuối” also leaves unclear that the timestamp is on the last block.  
  Proposed fix: Độ lệch dấu thời gian của khối cuối trước khi điều chỉnh độ khó<a class="perm" href="#timestamp-shift" aria-label="Link to Last-timestamp shift before a reset">#</a>
- **F38** (major, segment 233): The accessible label repeats “dấu thời gian cuối trước kỳ đặt lại,” without identifying the last block or the difficulty adjustment.  
  Proposed fix: Liên kết đến Độ lệch dấu thời gian của khối cuối trước khi điều chỉnh độ khó
- **F39** (major, segment 247): “Giá trị đối chứng theo tỷ giá khớp” calls the controls individual values rather than mock currencies with matched exchange-rate movements. “Loại tiền placebo” does not explain the concept in Vietnamese.  
  Proposed fix: Tiền tệ giả lập dùng làm đối chứng (có tỷ giá biến động như tiền tệ thật)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F40** (major, segment 248): The accessible label likewise calls the controls values and leaves “placebo” unexplained.  
  Proposed fix: Liên kết đến Tiền tệ giả lập dùng làm đối chứng (có tỷ giá biến động như tiền tệ thật)
- **F41** (critical, segment 252): “16 giá trị đối chứng” makes the 16 controls sound like scalar values. “Phần vượt của số tiền tròn” can also mean the amount by which individual sums exceed a threshold. The comparison is between the same excess-roundness measure computed under the real currency and under each of the 16 mock currencies.  
  Proposed fix: Theo giao thức: &quot;16 đồng tiền đối chứng có tỷ giá biến động tương ứng (tỷ giá của chính đồng tiền đó × các hằng số cố định được chọn sao cho không số tròn nào quy đổi ra gần một số tròn khác)&quot;. Phần vượt của tỷ lệ số tiền tròn tính theo đồng tiền thật được so sánh với cùng thước đo tính riêng theo từng đồng trong 16 đồng tiền đối chứng.
- **F42** (major, segment 254): “Vượt qua cả 16 placebo” can sound like passing 16 tests, rather than getting a higher measure than all 16 mock-currency controls. That distinction is the point of the limitation.  
  Proposed fix: Việc đồng tiền thật có kết quả cao hơn cả 16 đồng tiền đối chứng tự nó không phải là một kiểm định ý nghĩa thống kê, vì không có gì bảo đảm các đồng tiền đối chứng có đặc tính giống đồng tiền thật.
- **F43** (major, segment 256): “Năm mươi đô la” does not preserve the source title's numerically written example, “$50,” in the bracketed translation.  
  Proposed fix: Replace the bracketed translation with “[Các số tiền bằng bitcoin có khớp với những mốc tròn tính bằng đô la, chẳng hạn $50, không?]”
- **F44** (major, segment 259): “Tuổi trung bình khi chi tiêu” reads as people's average age when they spend. The measured age is that of each bitcoin coin.  
  Proposed fix: Tuổi trung bình của coin bitcoin khi được chi tiêu<a class="perm" href="#age-at-spending" aria-label="Link to Mean age at spending">#</a>
- **F45** (major, segment 260): “Tuổi trung bình khi chi tiêu” in the accessible label does not identify what has aged.  
  Proposed fix: Liên kết đến Tuổi trung bình của coin bitcoin khi được chi tiêu
- **F46** (critical, segment 270): “Trong những năm đó” omits 2014–25, and “gần đây ít hơn” obscures that the difference between larger and smaller coins narrowed. The translated title also omits bitcoin.  
  Proposed fix: Replace the bracketed translation with “[Trong giai đoạn 2014–25, các coin bitcoin lớn được chi tiêu thường xuyên hơn các coin nhỏ hơn, nhưng gần đây chênh lệch đó đã thu hẹp.]”
- **F47** (major, segment 301): “Một số nguyên lần nghìn sats” is unclear about the qualifying amounts. It means exact multiples of one thousand sats.  
  Proposed fix: Tỷ lệ coin có số tiền là bội số của một nghìn sats. Một sat là một phần trăm triệu của một bitcoin.
- **F48** (major, segment 305): “1.000” changes the separator in protected inline code.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F49** (critical, segment 315): “Số tiền tròn 10.000 sats” can be read as exactly 10,000 sats, contrary to both the examples and the rule. The numerator includes all exact multiples.  
  Proposed fix: Tỷ lệ coin có số tiền là bội số của 10.000 sats, chẳng hạn đúng 50.000 hoặc 120.000 sats. Một sat là một phần trăm triệu của một bitcoin.
- **F50** (major, segment 319): “10.000” changes the separator in protected inline code.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F51** (critical, segment 329): “Mức chỉ riêng may rủi sẽ cho” uses a future-like construction without making the chance-only condition explicit. The subtracted share is what would be expected under chance alone.  
  Proposed fix: Tỷ lệ coin có giá trị tính bằng đô la gần một số tròn như $20, sau khi trừ tỷ lệ dự kiến nếu việc gần số tròn chỉ là do ngẫu nhiên.
- **F52** (critical, segment 372): “Trong những năm đó” replaces 2014–25 with a reference that cannot stand alone. “Gần đây ít hơn” does not say the gap narrowed, and the translated title does not name bitcoin.  
  Proposed fix: Replace the bracketed translation with “[Trong giai đoạn 2014–25, các coin bitcoin lớn được chi tiêu thường xuyên hơn các coin nhỏ hơn, nhưng gần đây chênh lệch đó đã thu hẹp.]”
- **F53** (major, segment 387): “Theo số lượng (các coin hiện có)” does not clearly name the unit counted, and its use of “coin” in a heading omits bitcoin.  
  Proposed fix: Tỷ lệ chi tiêu tính theo số coin bitcoin hiện có<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F54** (major, segment 388): The accessible label does not explicitly distinguish a count of bitcoin coins from a quantity of bitcoin.  
  Proposed fix: Liên kết đến Tỷ lệ chi tiêu tính theo số coin bitcoin hiện có
- **F55** (major, segment 401): “Theo giá trị” can suggest a fiat valuation and the heading omits bitcoin. This measure weights by the amount of bitcoin in the existing coins, not their dollar value or their count.  
  Proposed fix: Tỷ lệ chi tiêu tính theo lượng bitcoin trong các coin hiện có<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F56** (major, segment 402): “Theo giá trị” in the accessible label leaves the basis of weighting unclear.  
  Proposed fix: Liên kết đến Tỷ lệ chi tiêu tính theo lượng bitcoin trong các coin hiện có
- **F57** (critical, segment 406): “Trung bình của các quý” does not specify that the quarterly rates are averaged. The wording “40% … sẽ được chi tiêu … với nhịp độ ấy” also leaves the condition implicit, so the annualized example can read as a forecast.  
  Proposed fix: Với mỗi quý ba tháng: 4 × (số sats được chi tiêu trong quý từ các coin đã tồn tại vào đầu quý) ÷ (số sats trong những coin đó). Chỉ số cho nhiều năm là trung bình của các chỉ số theo quý trong giai đoạn đó. Giá trị 0,4 nghĩa là nếu giữ nguyên nhịp độ ấy trong một năm thì 40% lượng bitcoin trong các coin đó sẽ được chi tiêu.
- **F58** (major, segment 415): “Chưa phân định” can suggest a draw or a classification not yet assigned. The fixed label for a test that the data could not settle is “chưa xác định.”  
  Proposed fix: Được ủng hộ, chưa xác định và bị loại trừ<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F59** (major, segment 416): “Chưa phân định” in the accessible label does not use the fixed result label “chưa xác định.”  
  Proposed fix: Liên kết đến Được ủng hộ, chưa xác định và bị loại trừ
- **F60** (major, segment 420): “Chưa phân định … dữ liệu không thể giải quyết” obscures that this is a defined outcome: the interval does not let the researchers settle the question.  
  Proposed fix: Chưa xác định: khoảng ước lượng quá rộng hoặc cắt qua ngưỡng, nên dữ liệu không đủ để đưa ra kết luận.
- **F61** (major, segment 422): “Chưa phân định” breaks the connection between the fixed outcome label and its limitation: unresolved does not mean no effect.  
  Proposed fix: Kết quả chưa xác định không đồng nghĩa với không có hiệu ứng. Điều đó có nghĩa là chúng tôi không thể xác định được từ dữ liệu.
- **F62** (major, segment 428): “Lãnh địa” ordinarily means a physical territory or someone’s sphere of control, not a subject category in a research register.  
  Proposed fix: Mảng nghiên cứu<a class="perm" href="#territory" aria-label="Link to Territory">#</a>
- **F63** (major, segment 429): “Lãnh địa” in the accessible label points to the wrong kind of category.  
  Proposed fix: Liên kết đến Mảng nghiên cứu
- **F64** (major, segment 431): “Lãnh địa nghiên cứu” gives the five subject categories a territorial meaning absent from “research areas.”  
  Proposed fix: Một trong năm mảng nghiên cứu mà chúng tôi dùng để phân loại mọi nghiên cứu.
- **F65** (major, segment 433): “Trỗi dậy” suggests an uprising or a rise to prominence, not order arising without central direction. “Năm lãnh địa” also misnames the five subject categories.  
  Proposed fix: Use “Năm mảng nghiên cứu và mô tả tương ứng:” for the introduction and “Sự hình thành trật tự và phối hợp: &quot;Trật tự hình thành mà không cần cơ quan điều hành trung tâm.&quot;” for the fourth category.
- **F66** (major, segment 435): “Lãnh địa” obscures that the limitation concerns an internal classification, not an established field of economics.  
  Proposed fix: Mảng nghiên cứu là một nhóm do chúng tôi đặt ra trong sổ đăng ký nghiên cứu. Đó không phải là một lĩnh vực của kinh tế học và không cho biết gì về kết quả của một nghiên cứu.
- **F67** (major, segment 443): “Giao dịch có mức phí thấp nhất” can mean transactions with the lowest total fees. The prose also leaves “ở giữa” unattached. The comparison ranks transactions by what they paid per unit of block space.  
  Proposed fix: Trong một chu kỳ hai tuần, mức phí trả trên mỗi đơn vị không gian khối ở ba mốc: nhóm một phần mười số giao dịch có đơn giá thấp nhất, mức ở giữa hoặc nhóm một phần mười có đơn giá cao nhất.
- **F68** (major, segment 455): “Vòng quay theo giá trị” can suggest turnover in dollars. The value measure is weighted by the amount of bitcoin, in contrast to the count measure.  
  Proposed fix: Vòng quay tính theo lượng bitcoin trong từng nhóm kích cỡ<a class="perm" href="#value-turnover" aria-label="Link to Value turnover by size band">#</a>
- **F69** (major, segment 456): The accessible label “theo giá trị” does not say that the measure uses amounts of bitcoin, not fiat value.  
  Proposed fix: Liên kết đến Vòng quay tính theo lượng bitcoin trong từng nhóm kích cỡ
- **F70** (major, segment 458): “Nó đã chi tiêu gấp mười lần lượng nó có” casts the size group as a spender. The example compares quantities of bitcoin observed in the group, not spending by an actor.  
  Proposed fix: Lượng bitcoin được chi tiêu từ một nhóm kích cỡ trong một năm, chia cho lượng bitcoin trong nhóm đó. Mức 10 nghĩa là lượng bitcoin được chi tiêu từ nhóm trong một năm gấp mười lần lượng bitcoin trong nhóm.
- **F71** (major, segment 460): “Dải đó nắm giữ” and “dải đã chi tiêu” make a size band act as a holder and spender. The numerator and denominator are quantities in a classification, and the example does not describe what an owner did.  
  Proposed fix: Số sats được chi tiêu từ nhóm trong một năm, chia cho số sats bình quân mỗi ngày trong nhóm. Vòng quay 10 nghĩa là số sats được chi tiêu từ nhóm trong một năm gấp mười lần số sats bình quân mỗi ngày trong nhóm. Điều đó không có nghĩa là mỗi coin đã di chuyển mười lần.
- **F72** (critical, segment 466): “Trong những năm đó” drops 2014–25, and “gần đây ít hơn” can mean less spending rather than a narrower difference between large and smaller coins. The translated title also omits bitcoin.  
  Proposed fix: Replace the bracketed translation with “[Trong giai đoạn 2014–25, các coin bitcoin lớn được chi tiêu thường xuyên hơn các coin nhỏ hơn, nhưng gần đây chênh lệch đó đã thu hẹp.]”

## Could not verify

- Whether the translated section headings, quoted protocol labels and research-area names match their established Vietnamese wording on the linked studies, protocols and research register. Those texts were not supplied.
- Whether the rendered page provides the complete set of 36 entries and whether the letter index, filters, permanent links and citation buttons work. The supplied segments show their text and markup, not their runtime behavior.
