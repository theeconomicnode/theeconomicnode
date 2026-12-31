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

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. Several entries change what is counted or compared, including the share of fees, the denominator for revealed multisig, and the threshold for input costs. The altered inline formulas also need to be restored.

- **F73** (major, segment 193): “Tỷ lệ phí” can be read as a fee rate. The heading compares the share of total fees assigned to a coin-size group with the share of bitcoin in that group.  
  Proposed fix: Replace the heading text before the link with: Tỷ số giữa tỷ trọng phí quy cho từng nhóm coin và tỷ trọng bitcoin chứa trong nhóm đó, phân nhóm theo giá trị coin
- **F74** (major, segment 194): The link label repeats “Tỷ lệ phí,” which can be read as a fee rate rather than a share of total fees.  
  Proposed fix: Liên kết đến mục “Tỷ số giữa tỷ trọng phí quy cho từng nhóm coin và tỷ trọng bitcoin chứa trong nhóm đó, phân nhóm theo giá trị coin”
- **F75** (critical, segment 196): “1 trong mỗi 100 khoản phí” counts individual fees rather than referring to a share of the total fee amount. “Nhóm đồng coin nắm giữ” also makes coins act as holders instead of saying how much bitcoin the group contains.  
  Proposed fix: Nếu cứ 100 bitcoin thì có 1 bitcoin nằm trong một nhóm coin, bạn có thể kỳ vọng cứ 100 phần tổng phí thì có 1 phần được quy cho nhóm đó. Con số này cho biết phần phí thực tế gấp bao nhiêu lần mức kỳ vọng đó: 100 nghĩa là gấp 100 lần.
- **F76** (critical, segment 198): “Trong toàn bộ bitcoin” drops the qualification “held” from the denominator, and “giá trị chứa trong coin” does not make clear that the value measured at each block end is the value in unspent coins.  
  Proposed fix: Với mỗi năm dương lịch: lấy tỷ trọng phí giao dịch trong năm được phân bổ cho các coin có giá trị dưới 0,01 bitcoin, chia cho tỷ trọng của các coin đó trong tổng lượng bitcoin nằm trong các coin chưa chi tiêu. Phí của mỗi giao dịch được phân bổ cho các coin được chi tiêu trong giao dịch đó, theo tỷ lệ giá trị của từng coin. Giá trị bitcoin nằm trong các coin chưa chi tiêu được tính vào cuối mỗi khối rồi lấy trung bình trong năm.
- **F77** (major, segment 202): “Tính việc coin nằm yên” can sound like a measure of inactivity or coin age. The contrast is between coin spending and the value in unspent coins, not between people's spending and saving behavior.  
  Proposed fix: Một coin không phải là chủ sở hữu, và phí thuộc về giao dịch. Vế phí tính hoạt động chi tiêu coin trên chuỗi, còn vế kia tính giá trị nằm trong các coin chưa chi tiêu; vì vậy, tỷ số này không phải là số phí mỗi người phải trả.
- **F78** (major, segment 204): “Gánh phí nhiều hơn hẳn so với giá trị” personifies the coins and can be read as saying that the fee exceeds the value of a small coin. The title compares shares.  
  Proposed fix: Keep the English link unchanged and replace the bracketed translation with: [Trên Bitcoin, tỷ trọng phí quy cho các coin có giá trị nhỏ cao hơn nhiều so với tỷ trọng bitcoin mà các coin này chiếm]
- **F79** (critical, segment 312): “Tỷ lệ multisig được lộ ra” suggests the proportion of multisig cases that are revealed. The denominator is all coins spent on their own in the size group. The heading also omits “bitcoin” alongside “coin.”  
  Proposed fix: Replace the heading text before the link with: Trong số coin bitcoin được chi tiêu riêng lẻ, tỷ lệ có điều kiện khóa hiện rõ là đa chữ ký, theo nhóm giá trị
- **F80** (critical, segment 313): The link label “Tỷ lệ multisig được lộ ra” repeats the wrong denominator.  
  Proposed fix: Liên kết đến mục “Trong số coin bitcoin được chi tiêu riêng lẻ, tỷ lệ có điều kiện khóa hiện rõ là đa chữ ký, theo nhóm giá trị”
- **F81** (major, segment 315): “Khóa nêu nhiều khóa” uses the same word for the spending condition and the keys listed in it, obscuring the distinction the definition is meant to explain.  
  Proposed fix: Trong mỗi nhóm theo giá trị, chỉ số này là tỷ lệ coin có điều kiện khóa liệt kê nhiều khóa ký, tính trong số các coin được chi tiêu riêng lẻ. Điều kiện khóa là quy tắc phải được đáp ứng thì coin mới được chi tiêu.
- **F82** (critical, segment 317): “2-của-2, 2-của-3 hoặc mẫu m-của-n” does not convey that the first number is the number of keys required out of the second. The wording should also make clear that the classifier classifies the revealed spending condition.  
  Proposed fix: Với mỗi giai đoạn và mỗi nhóm giá trị, xét tất cả các lần chi tiêu riêng lẻ một coin. Tính tỷ lệ số lần có điều kiện khóa hiện rõ và được bộ phân loại đã đóng băng của nghiên cứu xếp vào loại đa chữ ký (multisig: cần 2 trong số 2 khóa, 2 trong số 3 khóa, hoặc một mẫu khác cần m trong số n khóa).
- **F83** (critical, segment 321): “Một coin không phải là phần bitcoin của một người” can mean that a coin cannot form part of someone's bitcoin. The limitation is that an observed coin does not represent a person's holdings. “Khóa được ghi” and “khóa đã ký” also blur the distinction between the written condition and the keys used to sign.  
  Proposed fix: Replace the first sentence with “Phép đo đọc điều kiện khóa được ghi lại, chứ không đếm số khóa dùng để ký.” Replace the last sentence with “Một coin không đại diện cho lượng bitcoin mà một người nắm giữ, và phép đo chỉ quan sát được các coin đã được chi tiêu.”
- **F84** (major, segment 323): “Khóa yêu cầu nhiều khóa hơn” asks whether more keys are required to sign, whereas the English asks about locks with more keys listed. A lock can list more keys without requiring more signatures.  
  Proposed fix: Keep the English link unchanged and replace the bracketed translation with: [Các coin Bitcoin có giá trị lớn hơn có điều kiện khóa liệt kê nhiều khóa ký hơn không?]
- **F85** (critical, segment 329): “Có bao nhiêu đồng” can be read as asking for an amount of currency rather than a count of coins. “Số lượng mà riêng may rủi cũng tạo ra” also makes the chance count sound like an observed number rather than an expectation.  
  Proposed fix: Cứ 100 coin được tính, có bao nhiêu coin có giá trị gần một số tiền tròn (chẳng hạn 500 hoặc 5.000) tính theo một đơn vị tiền tệ nhất định, sau khi trừ đi số coin dự kiến có giá trị như vậy chỉ do ngẫu nhiên?
- **F86** (critical, segment 335): “Loại các con số giống đô la” says that dollar-like numbers are removed, not that coins near round dollar values are set aside. “Ước lượng ngẫu nhiên” can also mean an estimate that is itself random rather than an estimate of what chance alone would produce.  
  Proposed fix: Việc loại ra các coin có giá trị gần một số tiền tròn tính bằng đô la làm mất một phần khoảng giá trị được xét cho từng đơn vị tiền tệ. Ước lượng số coin dự kiến do ngẫu nhiên đã tính đến phần bị loại này.
- **F87** (major, segment 393): “Chi phí thêm vào” does not say what the coins are added to, and the heading uses “coin” without “bitcoin.”  
  Proposed fix: Replace the heading text before the link with: Tỷ lệ coin bitcoin có chi phí thêm làm đầu vào giao dịch cao hơn giá trị chứa trong coin
- **F88** (major, segment 394): The link label repeats “chi phí thêm vào” without identifying the transaction input or naming bitcoin.  
  Proposed fix: Liên kết đến mục “Tỷ lệ coin bitcoin có chi phí thêm làm đầu vào giao dịch cao hơn giá trị chứa trong coin”
- **F89** (critical, segment 396): “Có giá trị tối đa bằng” can be read as a statement about a coin's maximum value rather than a cutoff applied to its observed value. “Được định giá” suggests repricing the bitcoin instead of calculating input fees, and “tỷ lệ mới vượt ngưỡng” leaves unclear which side of the cutoff the newly counted coins are on.  
  Proposed fix: Với mỗi loại chữ ký và mức phí: từ tập đầu ra chưa chi tiêu tại một khối, tính tỷ lệ coin có giá trị không lớn hơn phí thêm một đầu vào thuộc loại chữ ký đó vào giao dịch (mức phí nhân với kích thước ảo của đầu vào). Chi phí thêm mỗi coin làm đầu vào được tính theo một mức phí cố định. Phép đo cũng tính phần trong tổng lượng bitcoin chứa trong các coin đó và tỷ lệ coin mới rơi vào diện giá trị không lớn hơn phí so với trường hợp tính chi phí cho mọi coin theo loại Taproot hoặc theo loại chữ ký hiện tại của từng coin.
- **F90** (critical, segment 398): The repeated definition has the same cutoff and comparison problems: “giá trị tối đa bằng,” “được định giá” and “tỷ lệ mới vượt ngưỡng” do not clearly distinguish observed coin value from calculated input fees or identify the newly qualifying coins.  
  Proposed fix: Với mỗi loại chữ ký và mức phí: từ tập đầu ra chưa chi tiêu tại một khối, tính tỷ lệ coin có giá trị không lớn hơn phí thêm một đầu vào thuộc loại chữ ký đó vào giao dịch (mức phí nhân với kích thước ảo của đầu vào). Chi phí thêm mỗi coin làm đầu vào được tính theo một mức phí cố định. Phép đo cũng tính phần trong tổng lượng bitcoin chứa trong các coin đó và tỷ lệ coin mới rơi vào diện giá trị không lớn hơn phí so với trường hợp tính chi phí cho mọi coin theo loại Taproot hoặc theo loại chữ ký hiện tại của từng coin.
- **F91** (major, segment 400): The required inline formula was translated, including “share(scheme, fee rate)” and the snapshot description. Inline code must be kept verbatim.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F92** (critical, segment 402): “Kích thước chữ ký là bản nháp và cách chi tiêu là giả định” obscures two limitations: the signature sizes are provisional, and the spending transaction's layout is assumed, not people's spending behavior.  
  Proposed fix: Replace “một mức giá phí cố định; kích thước chữ ký là bản nháp và cách chi tiêu là giả định” with “một mức phí cố định; kích thước chữ ký theo thông số dự thảo và cấu trúc giả định của giao dịch dùng để chi tiêu coin”.
- **F93** (major, segment 404): The Vietnamese link text replaces the required English title. “Chữ ký Bitcoin mới có tốn hơn” also leaves the hypothetical comparison implicit.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Nếu dùng các chữ ký mới cho Bitcoin, chi phí có cao hơn giá trị chứa trong các coin rất nhỏ không?]
- **F94** (major, segment 422): “Ở sáu hoặc bảy khối” and “các độ tuổi hai bên dự đoán” obscure what is measured: the elapsed number of blocks since creation and the expected spend count based on neighboring block ages.  
  Proposed fix: Số coin được chi tiêu sau sáu hoặc bảy khối kể từ khi được tạo ra vượt mức dự kiến bao nhiêu, tính bằng điểm phần trăm. Mức dự kiến được tính từ số coin được chi tiêu ở hai mốc liền kề trước và sau.
- **F95** (major, segment 424): “Số lượng mà độ tuổi năm và tám dự đoán” makes the ages themselves the predictors and leaves the block unit implicit. “Độ tuổi placebo” is an untranslated label for the comparison ages.  
  Proposed fix: Với mỗi năm hoặc tháng, tính phần vượt của số lượt chi tiêu ở mốc sáu và bảy khối kể từ khi coin được tạo ra, so với số lượt dự kiến dựa trên số liệu ở mốc năm và tám khối. Sau đó trừ phần vượt tương tự đo ở các mốc đối chứng 4, 9, 10 và 11 khối. Mốc đối chứng là mốc mà số lượt chi tiêu không được kỳ vọng tập trung bất thường.
- **F96** (critical, segment 428): “3 đến 4 điểm” leaves the unit unspecified; the measure is in percentage points. “Một bên chi tiêu tự động lớn” can describe the size of the actor rather than the scale of its automated spending.  
  Proposed fix: Đây là các lượt chi tiêu coin, không phải các quyết định. Kết quả phụ thuộc vào mức tham chiếu: cách tính thứ hai cho mức thấp hơn 3 đến 4 điểm phần trăm trong giai đoạn 2022 đến 2025. Một bên có hoạt động chi tiêu tự động ở quy mô lớn có thể tạo ra sự tập trung như vậy, và giá trị coin không phải là giá trị khoản thanh toán.
- **F97** (major, segment 450): “Từng output” leaves the transaction-output term in English despite the glossary and the page's established “đầu ra.” This term identifies what the bins for the totals are applied to.  
  Proposed fix: Các tổng số được tính theo cùng bốn nhóm, nhưng từng đầu ra được xếp nhóm theo giá trị đô la của chính nó.
- **F98** (major, segment 452): The thousands separators were localized inside inline code. The code must retain its original text.  
  Proposed fix: <code class="f">round amount × close_usd, binned &lt;3,000; 3,000–10,000; 10,000–30,000; ≥30,000 dollars</code>
- **F99** (critical, segment 454): “Chênh nhau tới 1%” can sound like a reported discrepancy of 1%, whereas the English gives an upper bound. “Output” also drops the established Vietnamese term for the unit being compared.  
  Proposed fix: Số tiền tròn được tính và giá trị của chính từng đầu ra chênh nhau không quá 1%, nên hai vế của tỷ số không giống nhau.
- **F100** (major, segment 527): “Ở đầu rẻ, ở giữa hoặc ở đầu đắt” is a literal rendering that does not clearly identify positions in a price range. “Trong khoảng hai tuần” can also be read as approximately two weeks rather than a two-week measurement period.  
  Proposed fix: Mức giá điển hình của không gian trong khối Bitcoin trong một giai đoạn hai tuần, xét ở mức thấp, mức giữa hoặc mức cao.
- **F101** (major, segment 533): “Đầu rẻ và đầu đắt” and “được tính nặng hơn” obscure how the cutoffs work: each transaction contributes according to the block space it occupies, not its bitcoin value.  
  Proposed fix: Các ngưỡng giá thấp và cao được xác định theo lượng không gian khối mà các giao dịch chiếm, nên giao dịch chiếm nhiều chỗ hơn có trọng số lớn hơn trong phép tính.

## Minimal-diff review, 2026-12-28

Segments [2, 30, 43, 93, 94, 100, 102, 105, 106, 120, 164, 171, 186, 193, 194, 196, 198, 224, 232, 233, 241, 246, 247, 268, 284, 312, 313, 314, 317, 321, 329, 335, 343, 357, 371, 396, 398, 402, 421, 422, 428, 442, 454, 459, 499, 500, 504, 517, 527, 542, 544, 550] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The Vietnamese citations omit the study period, several measure definitions blur what is counted or compared, and some limitations and labels need clearer wording. The Taproot sentence also needs clarification before its Vietnamese wording can be finalized.

- **F102** (major, segment 30): “Tốc độ” suggests speed rather than a spending rate. “Chỉ-theo-tuổi” also obscures that the age mix is the only thing that changes in this calculation.  
  Proposed fix: Chúng tôi chia các coin thành các nhóm tuổi và lấy giai đoạn 2013–16 làm mốc. Mức chi tiêu khi chỉ thay đổi cơ cấu tuổi là mức chúng tôi sẽ quan sát được nếu tỷ lệ chi tiêu của từng nhóm giữ nguyên như trong giai đoạn 2013–16, còn cơ cấu tuổi thay đổi. Mức chi tiêu với cơ cấu tuổi cố định được tính bằng tỷ lệ chi tiêu thực tế của từng nhóm và cơ cấu tuổi của giai đoạn 2013–16. Phần còn lại là phần dư.
- **F103** (major, segment 43): “Một cách tắt” reads like a way to turn something off, not a shortcut for dating coins.  
  Proposed fix: Một cách làm tắt để xác định thời điểm tạo coin mà nghiên cứu về chi tiêu của chúng tôi ban đầu sử dụng rồi thay thế.
- **F104** (critical, segment 102): “Trong cả giai đoạn nghiên cứu” omits 2014–25 from the Vietnamese title, and “được chi tiêu nhiều hơn” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [Trong giai đoạn 2014–25, coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn coin có giá trị nhỏ, nhưng gần đây chênh lệch đã thu hẹp]
- **F105** (major, segment 120): “Chưa tiêu” and “dùng hết nó” can make this definition sound as though the bitcoin balance is used up. The transaction uses up the output, even when the bitcoin stays with the sender.  
  Proposed fix: Về mặt kỹ thuật, đó là một đầu ra (output) chưa chi tiêu của giao dịch. Một coin được tính là đã chi tiêu khi một giao dịch dùng đầu ra đó làm đầu vào, kể cả khi bitcoin được chuyển vào chính ví của người gửi hoặc quay lại dưới dạng tiền thừa.
- **F106** (critical, segment 164): “Trong cả giai đoạn nghiên cứu” omits 2014–25 from the Vietnamese title, and “được chi tiêu nhiều hơn” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [Trong giai đoạn 2014–25, coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn coin có giá trị nhỏ, nhưng gần đây chênh lệch đã thu hẹp]
- **F107** (major, segment 193): “Tỷ lệ phí” can mean a fee rate. The heading names a ratio of two shares: the group's share of fees and its share of bitcoin.  
  Proposed fix: Tỷ số giữa tỷ trọng phí và tỷ trọng bitcoin của từng nhóm coin phân theo giá trị
- **F108** (major, segment 194): “Tỷ số giữa tỷ trọng phí quy cho từng nhóm coin và tỷ trọng bitcoin chứa trong nhóm đó, phân nhóm theo giá trị coin” does not match the visible heading. The link label should name the same section as the heading.  
  Proposed fix: Liên kết đến mục “Tỷ số giữa tỷ trọng phí và tỷ trọng bitcoin của từng nhóm coin phân theo giá trị”
- **F109** (major, segment 241): “Nó nhìn thấy toàn mạng” can suggest that the measure sees what individual miners do. The limitation is that it measures the network as a whole, so opposing effects can cancel out.  
  Proposed fix: Phép đo phản ánh kết quả chung của toàn mạng. Nếu các thợ đào khác nhau làm những việc ngược nhau, tác động của họ sẽ triệt tiêu lẫn nhau.
- **F110** (major, segment 268): “Loại tiền thật” suggests a contrast with counterfeit or illegitimate money, rather than the actual currency being studied as opposed to the placebo comparisons.  
  Proposed fix: Việc cho kết quả cao hơn cả 16 đối chứng giả tự nó không phải là một phép kiểm định ý nghĩa thống kê, vì không có gì bảo đảm các đối chứng này hoạt động giống đồng tiền thực tế đang được xét.
- **F111** (critical, segment 284): “Trong cả giai đoạn nghiên cứu” omits 2014–25 from the Vietnamese title, and “được chi tiêu nhiều hơn” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [Trong giai đoạn 2014–25, coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn coin có giá trị nhỏ, nhưng gần đây chênh lệch đã thu hẹp]
- **F112** (major, segment 312): “Được chi tiêu riêng lẻ” introduces a sample description not stated in the English heading and does not clearly mean a transaction that spends exactly one coin. The heading is about multisig identified from the revealed lock, grouped by coin value.  
  Proposed fix: Tỷ lệ có điều kiện khóa được nhận diện là đa chữ ký, theo nhóm giá trị coin bitcoin
- **F113** (major, segment 313): The link label repeats the ambiguous “coin bitcoin được chi tiêu riêng lẻ” from the heading. It should match the corrected heading.  
  Proposed fix: Liên kết đến mục “Tỷ lệ có điều kiện khóa được nhận diện là đa chữ ký, theo nhóm giá trị coin bitcoin”
- **F114** (major, segment 317): “Các lần chi tiêu riêng lẻ một coin” does not clearly specify transactions that spend exactly one coin. “Cần … khóa” also leaves out that the threshold is for signatures from those keys and is a property of the revealed lock, not a count of keys that actually signed.  
  Proposed fix: Với mỗi giai đoạn và mỗi nhóm giá trị, xét các lượt chi tiêu trong đó giao dịch chỉ chi tiêu một coin. Tính tỷ lệ các lượt mà điều kiện khóa lộ ra được bộ phân loại đã cố định của nghiên cứu xếp vào loại đa chữ ký (multisig: cần chữ ký của 2 trong số 2 khóa, của 2 trong số 3 khóa, hoặc theo một mẫu khác cần chữ ký của m trong số n khóa).
- **F115** (critical, segment 371): “Tỷ lệ … vượt quá mức sẽ có nếu chỉ do may rủi” can be read as the observed share, with the extra observation that it exceeds chance. The measure is the excess after subtracting the share expected by chance.  
  Proposed fix: Tỷ lệ coin có giá trị tính bằng đô la gần một số tiền tròn như $20, sau khi trừ đi tỷ lệ dự kiến nếu chỉ do ngẫu nhiên.
- **F116** (critical, segment 396): “Mức phí” does not distinguish the per-byte rate from the fee it produces. “Phần trong tổng lượng bitcoin chứa trong các coin đó” can also make the denominator the bitcoin in the qualifying coins rather than all bitcoin.  
  Proposed fix: Với mỗi loại chữ ký và mỗi mức phí trên mỗi byte ảo, dùng tập đầu ra chưa chi tiêu tại một khối để tính tỷ lệ coin có giá trị không lớn hơn phí thêm một đầu vào thuộc loại đó vào giao dịch. Phí này bằng mức phí trên mỗi byte ảo nhân với kích thước ảo của đầu vào; chi phí đầu vào của mỗi coin được tính ở một mức phí cố định trên mỗi byte ảo. Phép đo cũng tính tỷ trọng mà các coin đó chiếm trong tổng lượng bitcoin và tỷ lệ coin mới rơi vào nhóm có giá trị không lớn hơn phí, so với trường hợp tính chi phí cho mọi coin như đối với Taproot hoặc theo loại chữ ký hiện tại của từng coin.
- **F117** (critical, segment 398): “Mức phí” blurs the per-byte rate and the resulting fee; “mỗi coin được định giá” suggests valuing the coin rather than calculating its input cost. “Tỷ lệ trên toàn bộ bitcoin mà các coin đó chứa” obscures the denominator, and “mới vượt ngưỡng” suggests crossing above the cutoff when the qualifying condition is value at most equal to the fee.  
  Proposed fix: Với mỗi loại chữ ký và mỗi mức phí trên mỗi byte ảo, dùng tập đầu ra chưa chi tiêu tại một khối để tính tỷ lệ coin có giá trị không lớn hơn phí thêm một đầu vào thuộc loại đó vào giao dịch. Phí này bằng mức phí trên mỗi byte ảo nhân với kích thước ảo của đầu vào; chi phí đầu vào của mỗi coin được tính ở một mức phí cố định trên mỗi byte ảo. Phép đo cũng tính tỷ trọng mà các coin đó chiếm trong tổng lượng bitcoin và tỷ lệ coin mới rơi vào nhóm có giá trị không lớn hơn phí, so với trường hợp tính chi phí cho mọi coin như đối với Taproot hoặc theo loại chữ ký hiện tại của từng coin.
- **F118** (critical, segment 402): “Một mức phí cố định” can be read as a fixed total fee. The limitation is that the calculation uses one fixed fee rate per virtual byte.  
  Proposed fix: một mức phí cố định trên mỗi byte ảo
- **F119** (critical, segment 422): “Hai mốc liền kề trước và sau” introduces exactly two reference ages and says they are immediately adjacent. The English specifies ages on either side, not a fixed count of two.  
  Proposed fix: Mức dự kiến được tính từ số coin được chi tiêu ở các độ tuổi trước và sau khoảng sáu đến bảy khối.
- **F120** (critical, segment 428): “Cách tính thứ hai cho mức thấp hơn” can mean that the second calculation gives a lower finding. The English specifically says that the second baseline is 3 to 4 percentage points lower.  
  Proposed fix: Kết quả phụ thuộc vào mức tham chiếu: mức tham chiếu thứ hai thấp hơn 3 đến 4 điểm phần trăm trong giai đoạn 2022 đến 2025.
- **F121** (critical, segment 442): “Trong cả giai đoạn nghiên cứu” omits 2014–25 from the Vietnamese title, and “được chi tiêu nhiều hơn” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [Trong giai đoạn 2014–25, coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn coin có giá trị nhỏ, nhưng gần đây chênh lệch đã thu hẹp]
- **F122** (major, segment 504): “Dữ liệu không thể giải quyết” leaves the unresolved status unclear. It means that the data did not allow a conclusion because the estimated range was too wide or crossed the threshold.  
  Proposed fix: Chưa xác định: khoảng ước lượng quá rộng hoặc cắt qua ngưỡng, nên không thể kết luận từ dữ liệu.
- **F123** (major, segment 517): “Không cần một cơ quan trung tâm” says a central body is not needed, leaving open whether one exercises authority. The English describes order arising in the absence of central authority.  
  Proposed fix: Trật tự hình thành mà không có một bên nắm quyền điều hành tập trung.
- **F124** (major, segment 542): “Nhóm kích cỡ” leaves ‘size’ sounding like a physical dimension. The grouping is by the bitcoin value of each coin.  
  Proposed fix: Lượng bitcoin được chi tiêu từ một nhóm coin phân theo giá trị trong một năm, chia cho lượng bitcoin có trong nhóm đó. Mức 10 nghĩa là lượng bitcoin được chi tiêu từ nhóm gấp mười lần lượng bitcoin trong nhóm.
- **F125** (critical, segment 550): “Trong cả giai đoạn nghiên cứu” omits 2014–25 from the Vietnamese title, and “được chi tiêu nhiều hơn” can be read as a greater amount of bitcoin rather than more frequent spending.  
  Proposed fix: [Trong giai đoạn 2014–25, coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn coin có giá trị nhỏ, nhưng gần đây chênh lệch đã thu hẹp]

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193, 335] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The glossary heading blurs two separate measures, the definition leaves several inclusion rules open to misreading, and the inline formula was translated rather than preserved.

- **F126** (major, segment 180): “Phần vượt của các số tiền lặp lại giữ giá trị đô la và giữ lượng bitcoin” sounds like an excess in the amounts themselves and suggests that the same amounts retain both values. The heading names two separate shares measured against their chance levels.  
  Proposed fix: Chênh lệch so với mức ngẫu nhiên khi giá bitcoin biến động: tỷ lệ các cặp số tiền lặp lại có giá trị tính bằng đô la Mỹ gần như không đổi và tỷ lệ có lượng bitcoin gần như không đổi<a class="perm" href="#recurring-amount-dollar-excess" aria-label="Link to Dollar-kept and bitcoin-kept excess of repeated amounts through price swings">#</a>
- **F127** (major, segment 181): “Phần vượt của các số tiền lặp lại giữ giá trị đô la và giữ lượng bitcoin” carries the same ambiguity into the standalone link label: it does not distinguish the two shares or what they exceed.  
  Proposed fix: Liên kết đến mục “Chênh lệch so với mức ngẫu nhiên khi giá bitcoin biến động: tỷ lệ các cặp số tiền lặp lại có giá trị tính bằng đô la Mỹ gần như không đổi và tỷ lệ có lượng bitcoin gần như không đổi”
- **F128** (critical, segment 183): “Các chuỗi lặp lại tới cùng một script nhận” makes the series itself sound repeated. “Đầu ra được tính trên 1.000 sats” does not clearly apply the strict threshold to each output; “thay đổi logarit tuyệt đối” does not clearly identify the absolute value of the log change; and “đầu ra được tính liên tiếp” can make consecutiveness refer to the counting rather than to the outputs in each pair.  
  Proposed fix: Với mỗi chuỗi trong đó cùng một script nhận xuất hiện ở nhiều đầu ra (gồm từ 4 đến 500 đầu ra được tính, mỗi đầu ra có số tiền lớn hơn 1.000 sats, cách nhau ít nhất bảy ngày theo quy tắc trượt; số sats hầu như không đổi khi giá ổn định: trung vị của trị tuyệt đối của mức thay đổi trên thang logarit không quá 0,02, tính trên ít nhất hai cặp có biến động giá dưới 5%), chọn các cặp gồm hai đầu ra liền kề trong chuỗi đầu ra được tính sao cho giá đóng cửa hằng ngày của BTC/USD tăng ít nhất 20% hoặc giảm ít nhất 16,67% giữa hai đầu ra (|Δlog p| ≥ log 1,2).
- **F129** (critical, segment 185): The opening repeats the ambiguous wording from segment 183: “các chuỗi lặp lại tới cùng một script nhận”, “đầu ra được tính trên 1.000 sats”, “thay đổi logarit tuyệt đối” and “đầu ra được tính liên tiếp” obscure what recurs, what the threshold applies to, how the log change is measured and which outputs are paired.  
  Proposed fix: Replace the first sentence with: Với mỗi chuỗi trong đó cùng một script nhận xuất hiện ở nhiều đầu ra (gồm từ 4 đến 500 đầu ra được tính, mỗi đầu ra có số tiền lớn hơn 1.000 sats, cách nhau ít nhất bảy ngày theo quy tắc trượt; số sats hầu như không đổi khi giá ổn định: trung vị của trị tuyệt đối của mức thay đổi trên thang logarit không quá 0,02, tính trên ít nhất hai cặp có biến động giá dưới 5%), chọn các cặp gồm hai đầu ra liền kề trong chuỗi đầu ra được tính sao cho giá đóng cửa hằng ngày của BTC/USD tăng ít nhất 20% hoặc giảm ít nhất 16,67% giữa hai đầu ra (|Δlog p| ≥ log 1,2).
- **F130** (critical, segment 185): “Số sats giữ trong khoảng 0,5%” and “giá trị USD giữ trong khoảng 2%” do not say clearly that these are maximum differences between the two outputs, not levels around 0.5% and 2%.  
  Proposed fix: Phía bitcoin: tỷ lệ các cặp như vậy có số sats chênh nhau không quá 0,5%; phía đô la: trong số các cặp còn lại, tỷ lệ có giá trị tính bằng USD chênh nhau không quá 2%.
- **F131** (major, segment 185): “Đây là mức ngẫu nhiên” follows the description of the shared price-move group, making that group sound like the chance level. The chance level is the mean across permutations. “Điểm phần trăm trên số cặp biến động” can also be read as dividing percentage points by the pair count rather than reporting a difference in shares for the qualifying pairs.  
  Proposed fix: Với mỗi tỷ lệ, lấy tỷ lệ quan sát được trừ đi mức ngẫu nhiên, tức trung bình của chính tỷ lệ đó qua 100 hoán vị. Mỗi hoán vị xáo trộn các mức thay đổi giá giữa các cặp trong cùng một tầng, xác định theo năm dương lịch, tuổi chuỗi, khoảng thời gian giữa hai đầu ra và nhóm biến động giá. Mọi biến động giá đạt ngưỡng nêu trên đều thuộc cùng một nhóm. Chênh lệch được biểu thị bằng điểm phần trăm cho tập các cặp có biến động giá đạt ngưỡng.
- **F132** (major, segment 187): The inline code was changed: “share”, “mean_perm”, “price” and the trailing note were translated, and decimal separators were localized. The inline formula must remain verbatim.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F133** (critical, segment 189): “Giữ nguyên giá trị đô la” can suggest deliberate preservation, while “những số tiền không có gì làm thay đổi” describes the absence of a cause. The English distinguishes an observed stable dollar value from anyone’s thinking and says that the bitcoin category includes amounts that did not change at all.  
  Proposed fix: Việc giá trị tính bằng đô la vẫn gần như không đổi không cho thấy người ta suy nghĩ bằng đô la, và phía bitcoin bao gồm cả những số tiền có lượng bitcoin hoàn toàn không đổi.
- **F134** (major, segment 335): “Không đại diện cho lượng bitcoin mà một người nắm giữ” turns the distinction between a coin and a holding into a claim about what a coin represents, and narrows holdings to those of an individual.  
  Proposed fix: Một coin không đồng nghĩa với một khoản bitcoin được nắm giữ, và phép đo chỉ quan sát được các coin đã được chi tiêu.
