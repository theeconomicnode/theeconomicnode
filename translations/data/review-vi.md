# Translation review: /vi/data/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `29f48c971a56cf796404410a9cbc7bfc360218879d9b6d0379570bb845dfe2de`; 26541 tokens in, 12822 out; about $0.09.

## Verdict

Only after the fixes below. The translation misstates the comparison between fee share and value share, drops the 2014–25 scope from a study title, and makes a narrowing gap sound like a decline in spending. Several dataset definitions and qualifications also need correction before publication.

## Findings

- **F1** (critical, segment 8): “mang nhiều phí hơn hẳn giá trị của chúng” reads as saying that the fees exceed the coins’ value in absolute terms. The finding compares their share of total fees with their share of total value.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value</a> [Trên Bitcoin, các coin (phần bitcoin riêng lẻ) có giá trị thấp chiếm tỷ trọng trong tổng phí cao hơn hẳn tỷ trọng của chúng trong tổng giá trị bitcoin]
- **F2** (critical, segment 9): “mang nhiều hơn phần phí của chúng” does not identify the benchmark for the fee share: the same coins’ share of total value.  
  Proposed fix: <strong>Câu hỏi.</strong> Trên Bitcoin, các coin có giá trị dưới 0,01 bitcoin có chiếm tỷ trọng trong tổng phí cao hơn tỷ trọng của chúng trong tổng giá trị bitcoin không?
- **F3** (major, segment 10): “đã chi tiêu” lacks the required first-use gloss and can be read as payment. “giao dịch của nó” also obscures which transaction’s fee is allocated to which outputs.  
  Proposed fix: <strong>Điều được đo.</strong> Các coin đã được chi tiêu (tức các đầu ra (output) giao dịch đã được di chuyển, không nhất thiết để thanh toán), phân theo nhóm giá trị; phí của mỗi giao dịch được phân bổ cho các coin được chi tiêu trong giao dịch đó theo tỷ lệ giá trị của từng coin; một tỷ số cho mỗi năm dương lịch
- **F4** (major, segment 32): “khóa với nhiều khóa” uses the same word for the lock and the keys, so the standalone title can be read as asking whether the coins have more locks.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys?</a> [Các coin bitcoin có giá trị cao hơn có cơ chế khóa dùng nhiều chìa khóa hơn không?]
- **F5** (critical, segment 33): “có thường xuyên có khóa chỉ định nhiều khóa hơn” shifts the comparison to how many keys are named. The English asks whether a lock naming several keys occurs more often among higher-value coins.  
  Proposed fix: <strong>Câu hỏi.</strong> Ở các coin bitcoin có giá trị cao hơn, cơ chế khóa chỉ định nhiều chìa khóa có xuất hiện thường xuyên hơn không?
- **F6** (major, segment 63): “nhiều coin cùng kích cỡ hơn” can mean more coins all of the same size, rather than an increase among coins of a given value. “khóa multisig” leaves the type of lock unexplained.  
  Proposed fix: Sau khi một vụ trộm bitcoin hoặc một lỗi ví được đưa tin rộng rãi, số coin ở một mức giá trị nhất định được chuyển vào cơ chế khóa đa chữ ký có tăng lên không, và thay đổi đó có kéo dài không?
- **F7** (major, segment 64): “mô hình kích cỡ trong các khóa multisig” can sound like a pattern in the size of the locks themselves. The pattern is how often multisig appears at different coin values.  
  Proposed fix: Bao nhiêu phần trong sự khác biệt về mức độ xuất hiện của khóa đa chữ ký giữa các nhóm giá trị coin bitcoin đến từ các sàn giao dịch và các dịch vụ khác giữ coin cho nhiều người?
- **F8** (major, segment 66): “Họ đã làm vậy chưa?” asks whether the miners have done it yet, rather than whether they did so in the past.  
  Proposed fix: <a href="/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/">Bitcoin&#x27;s miners could slow it down together. Did they?</a> [Thợ đào Bitcoin có thể cùng nhau làm chậm mạng lưới. Họ có làm vậy không?]
- **F9** (major, segment 67): “mang thời gian muộn hơn mức đáng có” does not clearly distinguish a later time recorded in a block from a block arriving late.  
  Proposed fix: <strong>Câu hỏi.</strong> Các khối gần cuối mỗi chu kỳ hai tuần có ghi dấu thời gian muộn hơn dự kiến không?
- **F10** (major, segment 87): “định thời điểm cho khối hoặc dấu thời gian” treats assigning a timestamp as timing the timestamp itself. “lần đặt lại” does not identify what is reset.  
  Proposed fix: Quanh mỗi đợt điều chỉnh độ khó hai tuần một lần, có sự khác biệt nào giữa các nhóm đào về cách chọn thời điểm đưa ra khối hoặc cách đặt dấu thời gian mà số trung bình toàn mạng không cho thấy không?
- **F11** (major, segment 88): “dịch chuyển nhỏ về phía trước” is ambiguous about the direction of the timestamp shift. The English means that the recorded time is pushed later.  
  Proposed fix: Điều gì khiến dấu thời gian cuối cùng của một chu kỳ bị đẩy muộn hơn một chút: phần mềm đào, đồng hồ của nhóm đào hay nguyên nhân khác?
- **F12** (critical, segment 90): “Bitcoin đôi khi chạy chậm” reads as a general statement about Bitcoin. The English title asks about fees on past occasions when Bitcoin ran slowly.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">Bitcoin sometimes ran slow. Did its fees go up when it did?</a> [Đã có lúc Bitcoin chạy chậm. Phí giao dịch có tăng vào những lúc đó không?]
- **F13** (major, segment 92): “mức phí phân vị” can be read as a percentile of total fees. The percentiles are of the fee per virtual byte, calculated within each block before taking period medians. This is also the first use of “sats” without a gloss.  
  Proposed fix: <strong>Điều được đo.</strong> Các chu kỳ độ khó đủ 2.016 khối; số khối mỗi ngày; với từng phân vị thứ 10, 50 và 90 của mức phí trên mỗi byte ảo, lấy trung vị trong chu kỳ của các giá trị tính riêng cho từng khối trên tất cả giao dịch trong khối (đơn vị: sats trên mỗi byte ảo; một sat là một phần trăm triệu bitcoin); thay đổi lôgarit giữa các chu kỳ liên tiếp
- **F14** (critical, segment 99): “số chu kỳ độ khó” reads as a count of difficulty periods, not the index of the particular period.  
  Proposed fix: số thứ tự của chu kỳ độ khó (chiều cao khối ÷ 2.016)
- **F15** (critical, segment 109): “mỗi khối … là một thợ đào” identifies a block as a miner instead of assigning it to one. “tất cả là một thợ đào” can also be read as assigning all blocks, rather than only untagged or unmatched blocks, to one miner.  
  Proposed fix: chỉ số Herfindahl tính trên các khối trong chu kỳ, phân theo nhóm đào đã xác định: cận dưới (coi mỗi khối không gắn thẻ hoặc không ghép được với nhóm đào là do một thợ đào riêng tạo ra) và cận trên (coi tất cả các khối không gắn thẻ hoặc không ghép được đó là do cùng một thợ đào tạo ra)
- **F16** (critical, segment 111): “mỗi khối … là một thợ đào” confuses a block with its miner. “tất cả” does not clearly restrict the upper-bound assignment to untagged or unmatched blocks.  
  Proposed fix: chỉ số Herfindahl tính trên các khối trong chu kỳ, phân theo nhóm đào đã xác định: cận dưới (coi mỗi khối không gắn thẻ hoặc không ghép được với nhóm đào là do một thợ đào riêng tạo ra) và cận trên (coi tất cả các khối không gắn thẻ hoặc không ghép được đó là do cùng một thợ đào tạo ra)
- **F17** (major, segment 115): “mức phí phân vị” can be read as a percentile of fee amounts rather than fee rates. The wording also obscures that the two-transaction minimum applies to each block.  
  Proposed fix: với từng phân vị thứ 10, 50 và 90 của mức phí tính bằng sats trên mỗi byte ảo, lấy trung vị của các giá trị tính riêng cho từng khối trong chu kỳ có ít nhất hai giao dịch
- **F18** (major, segment 117): “mức phí phân vị” does not clearly identify what is ranked within each block: the fee per virtual byte, not the fee amount.  
  Proposed fix: với từng phân vị thứ 10, 50 và 90 của mức phí tính bằng sats trên mỗi byte ảo, lấy trung vị của các giá trị tính riêng cho từng khối trong chu kỳ có ít nhất hai giao dịch
- **F19** (major, segment 119): “mức phí phân vị” does not clearly identify the per-block percentiles as percentiles of fee rates rather than fee amounts.  
  Proposed fix: với từng phân vị thứ 10, 50 và 90 của mức phí tính bằng sats trên mỗi byte ảo, lấy trung vị của các giá trị tính riêng cho từng khối trong chu kỳ có ít nhất hai giao dịch
- **F20** (critical, segment 121): “Được kiểm tra trên các chu kỳ của năm 2027” can read as a test already performed. The English proposes testing on periods not yet observed.  
  Proposed fix: Nếu kiểm tra bằng dữ liệu từ các chu kỳ năm 2027 mà chưa ai quan sát được, liệu phí có còn tăng khi các khối xuất hiện thưa hơn không?
- **F21** (major, segment 122): “mức thấp nhất từng thấy” does not identify the floor as a fee rate, and “đưa ra điều gì” leaves the reader without a clear question about what above-floor transactions offer.  
  Proposed fix: Khi phí ở mức sàn (mức phí trên mỗi byte ảo thấp nhất quan sát được), còn bao nhiêu không gian khối chưa được sử dụng, và các giao dịch vượt sàn chào mức phí trên mỗi byte ảo là bao nhiêu?
- **F22** (critical, segment 124): The bracketed title omits “In 2014–25.” “gần đây thì ít hơn” can mean that large coins were spent less recently, rather than that the difference in spending frequency between large and small coins narrowed.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [Trong giai đoạn 2014–25, các coin bitcoin có giá trị cao được chi tiêu (di chuyển) thường xuyên hơn các coin có giá trị thấp, nhưng khoảng cách này đã thu hẹp gần đây]
- **F23** (critical, segment 127): “được giữ lại” can mean that the 2026 data were retained in the main analysis, rather than kept separate as held-out data.  
  Proposed fix: <strong>Giai đoạn.</strong> Dữ liệu về các lượt di chuyển từ ngày 1 tháng 1 năm 2014 đến ngày 31 tháng 12 năm 2025, chia thành ba giai đoạn (2014–19, 2020–22, 2023–25); dữ liệu từ ngày 1 tháng 1 năm 2026 đến ngày 8 tháng 12 năm 2026 được giữ riêng, không đưa vào phân tích chính
- **F24** (major, segment 141): “tổng trên … của (chiều cao khối chi tiêu − chiều cao khối tạo ra)” obscures that the difference is calculated separately for each spent output and then summed.  
  Proposed fix: cộng, cho từng đầu ra đã được chi tiêu, hiệu (chiều cao của khối ghi nhận việc chi tiêu đầu ra − chiều cao của khối ghi nhận việc tạo đầu ra)
- **F25** (major, segment 148): “các coin nhỏ nhất tăng tốc” can be read as faster transfers or processing. The surrounding study question concerns how often these coins were spent.  
  Proposed fix: Sau năm 2022, các coin có giá trị thấp nhất được chi tiêu thường xuyên hơn là vì điều kiện về phí cho phép chúng được di chuyển, hay vì cách chúng được tạo ra?
- **F26** (major, segment 150): On its own, “Bitcoin được chi tiêu” can be read as bitcoin used to pay for things. The title is about bitcoin being moved, whether or not it was a payment.  
  Proposed fix: <a href="/research/small-bitcoin-coins-are-spent-more-often/">Is bitcoin spent more or less than it used to be?</a> [Lượng bitcoin được chi tiêu (tức được di chuyển, không nhất thiết để thanh toán) nhiều hơn hay ít hơn so với trước đây?]
- **F27** (major, segment 152): “theo trọng số giá trị (sats) và theo số lượng” does not clearly say that the second velocity measure is also weighted, by output count rather than value.  
  Proposed fix: tốc độ chi tiêu tính theo năm, với hai cách tính trọng số: theo giá trị (sats) và theo số lượng đầu ra
- **F28** (critical, segment 153): “2026 đến 11 tháng 12 mô tả” does not clearly label the partial 2026 data as descriptive rather than part of the comparison windows.  
  Proposed fix: <strong>Giai đoạn.</strong> Các quý từ năm 2012 đến năm 2026; giai đoạn cơ sở 2013–16; giai đoạn đầu 2016–17; giai đoạn sau 2023–25; có báo cáo kết quả cho giai đoạn 2020–22; dữ liệu năm 2026 đến ngày 11 tháng 12 dùng để mô tả
- **F29** (major, segment 163): “từ đầu ô con thời điểm tạo” can be read as referring to a spreadsheet cell. The age is calculated from the beginning of the time interval containing the output’s creation time.  
  Proposed fix: từ mốc bắt đầu của khoảng thời gian con chứa thời điểm tạo đầu ra
- **F30** (major, segment 165): “từ đầu ô con thời điểm tạo” does not identify the start of the creation-time interval as the reference point for age.  
  Proposed fix: từ mốc bắt đầu của khoảng thời gian con chứa thời điểm tạo đầu ra
- **F31** (major, segment 167): “các bậc sats từ 0 đến 2” omits that these are decimal orders of magnitude, not arbitrary group labels.  
  Proposed fix: (0-2: các bậc độ lớn theo hệ thập phân của giá trị tính bằng sats, từ bậc 0 đến bậc 2)
- **F32** (major, segment 177): “các tệp theo ô” sounds like files organized by spreadsheet cell rather than by data bin. “ảnh chụp đầy đủ” sounds like a photograph and obscures what remains to be reconciled at node level.  
  Proposed fix: được tổng hợp từ cùng các tệp dữ liệu phân nhóm. Các cột không đổi; 3.499 hàng (một hàng của quý 1 năm 2010 chỉ tồn tại do lỗi này). Lượng tồn không còn vượt quá lượng phát hành theo lịch. &quot;Loader-corrected&quot; chỉ có nghĩa như vậy: việc đối chiếu ở cấp nút về ranh giới giữa các quý, các đầu ra trước đó và bản chụp đầy đủ trạng thái dữ liệu (xem Validation) vẫn chưa hoàn tất.
- **F33** (major, segment 186): “từ đầu ô con thời điểm tạo” obscures the time interval used as the reference point for age.  
  Proposed fix: từ mốc bắt đầu của khoảng thời gian con chứa thời điểm tạo đầu ra
- **F34** (major, segment 188): “từ đầu ô con thời điểm tạo” does not convey that the calculation starts at the beginning of the output’s creation-time interval.  
  Proposed fix: từ mốc bắt đầu của khoảng thời gian con chứa thời điểm tạo đầu ra
- **F35** (major, segment 190): “các bậc sats từ 0 đến 2” leaves out that the bands are decimal orders of magnitude.  
  Proposed fix: (0-2: các bậc độ lớn theo hệ thập phân của giá trị tính bằng sats, từ bậc 0 đến bậc 2)
- **F36** (major, segment 200): “lúc chúng di chuyển” leaves “chúng” open to being read as the transactions. It refers to the small coins being moved.  
  Proposed fix: Trong những loại giao dịch nào, các coin nhỏ được chi tiêu thường xuyên hơn trước, và điều kiện về phí có thay đổi khi các coin đó được di chuyển không?
- **F37** (critical, segment 205): “không phải coinbase” applies the exclusion to the output itself rather than to its originating transaction. “tỷ lệ tròn theo đô la” can mean a percentage rounded in dollars, rather than the share of outputs with values near round dollar amounts.  
  Proposed fix: <strong>Điều được đo.</strong> Các đầu ra giao dịch có giá trị từ 1.000 sats trở lên (loại các đầu ra OP_RETURN và các đầu ra thuộc giao dịch coinbase, tức giao dịch ghi phần thưởng cho thợ đào trong mỗi khối); tỷ lệ đầu ra có giá trị gần mức tròn tính bằng đô la (sau khi hiệu chỉnh phần trùng hợp ngẫu nhiên) và tỷ lệ đầu ra có giá trị là bội số của 10.000 hoặc 1.000 sats
- **F38** (major, segment 216): “giá đóng cửa USD” can be read as the closing price of the dollar. The output is valued at the day’s closing price of bitcoin in USD.  
  Proposed fix: giá trị đầu ra quy đổi theo giá đóng cửa của bitcoin tính bằng USD trong ngày đó: nhỏ dưới $100, vừa từ $100 đến $10.000, lớn trên $10.000
- **F39** (major, segment 218): “đơn vị bitcoin tròn lớn nhất đúng bằng số sats đó” does not clearly distinguish the largest unit that divides an output’s value from the output value itself.  
  Proposed fix: đầu ra có giá trị chia hết cho đơn vị tương ứng nhưng không chia hết cho đơn vị nào lớn hơn trong danh sách (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000 sats)
- **F40** (major, segment 220): “đơn vị bitcoin tròn lớn nhất đúng bằng số sats đó” obscures that the class is based on exact divisibility by the largest applicable unit.  
  Proposed fix: đầu ra có giá trị chia hết cho đơn vị tương ứng nhưng không chia hết cho đơn vị nào lớn hơn trong danh sách (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000 sats)
- **F41** (major, segment 222): “đơn vị bitcoin tròn lớn nhất đúng bằng số sats đó” does not say that the output value is a multiple of the unit, rather than equal to it.  
  Proposed fix: đầu ra có giá trị chia hết cho đơn vị tương ứng nhưng không chia hết cho đơn vị nào lớn hơn trong danh sách (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000 sats)
- **F42** (major, segment 224): “đơn vị bitcoin tròn lớn nhất đúng bằng số sats đó” leaves the divisibility rule for assigning an output to this column unclear.  
  Proposed fix: đầu ra có giá trị chia hết cho đơn vị tương ứng nhưng không chia hết cho đơn vị nào lớn hơn trong danh sách (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000 sats)
- **F43** (major, segment 226): “đơn vị bitcoin tròn lớn nhất đúng bằng số sats đó” obscures the distinction between the output value and the largest listed unit that divides it.  
  Proposed fix: đầu ra có giá trị chia hết cho đơn vị tương ứng nhưng không chia hết cho đơn vị nào lớn hơn trong danh sách (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000 sats)
- **F44** (major, segment 228): “đơn vị bitcoin tròn lớn nhất đúng bằng số sats đó” does not clearly state that column membership is based on exact multiples.  
  Proposed fix: đầu ra có giá trị chia hết cho đơn vị tương ứng nhưng không chia hết cho đơn vị nào lớn hơn trong danh sách (1.000; 10.000; 100.000; 1.000.000; 10.000.000; 100.000.000 sats)
- **F45** (critical, segment 232): “tỷ lệ đô la ròng” reads like a share of dollars. The formula gives the share of outputs near round dollar amounts after correction for chance.  
  Proposed fix: tỷ lệ đầu ra có giá trị gần mức tròn tính bằng đô la sau khi hiệu chỉnh phần trùng hợp ngẫu nhiên = (usd_near − usd_bg / 2) / n
- **F46** (major, segment 236): “phép kiểm tra làm tròn bitcoin” can sound like a test that rounds values, rather than a test for already-round values. “có kể cùng một câu chuyện không” does not clearly ask whether the result is similar.  
  Proposed fix: Nếu dùng một phép kiểm tra xem giá trị tính bằng bitcoin có tròn hay không, với tiêu chí thay đổi theo số tiền, thì kết quả có tương tự không?

## Could not verify

- The English in segments 218, 220, 222, 224, 226 and 228 ends mid-sentence at “adds bt.” The Vietnamese supplies “cột btc_round_1000”; the exact completion must be checked against the full English source.
- The heading referred to as “Validation” in segment 177 was not supplied, so its exact spelling in the Vietnamese version could not be checked.

## Minimal-diff review, 2026-12-28

Segments [6, 9, 10, 11, 12, 13, 19, 21, 25, 27, 31, 33, 35, 39, 41, 45, 47, 49, 53, 55, 65, 68, 69, 73, 96, 126, 129, 153, 154, 155, 162, 172, 174, 178, 180, 182, 187, 188, 190, 210, 211, 214, 215, 216, 226, 228, 230, 240, 249, 251, 253, 263, 267, 279] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation changes or obscures several measurement definitions, blurs two hypothetical questions, and drops the study period from a translated title.

- **F47** (major, segment 9): The linked title replaces the authoritative English title instead of retaining it and adding the Vietnamese title in brackets. “Coin siêu nhỏ” also sounds more promotional than “tiny coins.”  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold?</a> [Nếu dùng chữ ký Bitcoin mới, chi phí đưa một coin bitcoin rất nhỏ vào giao dịch có vượt quá giá trị của coin đó không?]
- **F48** (critical, segment 10): “Chữ ký Bitcoin mới có làm cho…” can be read as a question about what new signatures already do. “Would” asks what would happen if they were used.  
  Proposed fix: <strong>Câu hỏi.</strong> Nếu dùng chữ ký Bitcoin mới, việc thêm một coin nhỏ vào giao dịch sẽ tốn nhiều hơn giá trị của coin đó hay không?
- **F49** (critical, segment 11): “Mỗi coin được định giá bằng một mức phí cố định” makes the fixed fee sound like the coin’s assigned value. The fee is the cost assigned to adding one more input, not the value the coin contains.  
  Proposed fix: mỗi coin được tính với một mức phí cố định cho việc thêm coin đó làm một đầu vào nữa
- **F50** (major, segment 11): “Theo hình dạng và nhóm” suggests physical shape and leaves the grouping criterion unstated. “Band” refers to a value band.  
  Proposed fix: các số tiền đầu ra đã ghi nhận, phân theo dạng và theo khoảng giá trị
- **F51** (critical, segment 69): “Chuyển các coin cũ sang chữ ký mới sẽ tốn…” frames the move as a future event. The English asks about the cost if the move were made.  
  Proposed fix: Nếu chuyển các coin cũ sang chữ ký mới, chi phí một lần cho mỗi coin sẽ là bao nhiêu?
- **F52** (major, segment 73): In “các coin mà giao dịch của nó chi tiêu theo tỷ lệ với giá trị,” “nó” has no clear referent, and “theo tỷ lệ với giá trị” can modify the spending rather than the fee allocation. Each transaction’s fee is allocated to the coins it spends in proportion to their values.  
  Proposed fix: <strong>Điều được đo.</strong> Các coin (đầu ra (output) giao dịch đã chi tiêu, tức đã được di chuyển, không nhất thiết để thanh toán), phân theo nhóm giá trị; phí của mỗi giao dịch được phân bổ cho các coin đã được chi tiêu trong giao dịch đó theo tỷ trọng giá trị của từng coin; một tỷ số cho mỗi năm dương lịch
- **F53** (major, segment 96): “Có khóa chỉ định nhiều khóa xuất hiện thường xuyên hơn” obscures both the distinction between a lock and its keys and what is more frequent. The question is whether higher-value coins more often have this kind of lock.  
  Proposed fix: <strong>Câu hỏi.</strong> Ở các coin bitcoin có giá trị lớn hơn, cơ chế khóa chỉ định nhiều khóa mật mã có phổ biến hơn không?
- **F54** (major, segment 126): “Khóa multisig” leaves the reader question with unexplained English jargon. “Một vụ trộm Bitcoin hay lỗi ví được công bố rộng rãi” can also be read as applying the publicity condition only to the wallet flaw.  
  Proposed fix: Sau khi một vụ trộm bitcoin hoặc một lỗi ví được đưa tin rộng rãi, số coin ở một mức giá trị nhất định được chuyển vào các khóa đa chữ ký có tăng lên không, và thay đổi đó có kéo dài không?
- **F55** (critical, segment 155): “Phân vị được tính theo trọng lượng khối” can suggest using each block’s total weight as a weight across blocks. The fee-rate percentiles are calculated within each block over the weight of its transactions; the median of each percentile is then taken across the period.  
  Proposed fix: <strong>Điều được đo.</strong> các chu kỳ độ khó đủ 2.016 khối; số khối mỗi ngày; trung vị theo chu kỳ của từng phân vị thứ 10, 50 và 90 của mức phí tính bằng sats trên mỗi byte ảo (tính các phân vị trong từng khối theo trọng số là trọng lượng của từng giao dịch, không tính giao dịch coinbase, tức giao dịch ghi phần thưởng khối cho thợ đào); thay đổi lôgarit giữa các chu kỳ liên tiếp
- **F56** (critical, segment 172): “Theo nhóm đào đã ghép” sounds as though mining pools were merged, rather than blocks being matched to pools. “Thuộc về” also presents the assignments of untagged or unmatched blocks as known, when they are assumptions used to calculate the bounds.  
  Proposed fix: chỉ số Herfindahl của các khối trong chu kỳ, phân theo nhóm khai thác được xác định cho từng khối: cận dưới (coi mỗi khối không có thẻ hoặc không ghép được với nhóm khai thác nào là của một thợ đào riêng) và cận trên (coi tất cả các khối đó là của cùng một thợ đào)
- **F57** (critical, segment 174): “Theo nhóm đào đã ghép” sounds as though mining pools were merged, rather than blocks being matched to pools. “Thuộc về” also presents the assignments of untagged or unmatched blocks as known, when they are assumptions used to calculate the bounds.  
  Proposed fix: chỉ số Herfindahl của các khối trong chu kỳ, phân theo nhóm khai thác được xác định cho từng khối: cận dưới (coi mỗi khối không có thẻ hoặc không ghép được với nhóm khai thác nào là của một thợ đào riêng) và cận trên (coi tất cả các khối đó là của cùng một thợ đào)
- **F58** (critical, segment 178): In “các khối của chu kỳ (có ít nhất hai giao dịch),” the minimum can be read as applying to the period rather than each block. The final “tính bằng sats” also splits the full unit, sats per virtual byte.  
  Proposed fix: trung vị theo chu kỳ của từng phân vị thứ 10, 50 và 90 của mức phí tính bằng sats trên mỗi byte ảo, với các phân vị được tính riêng cho mỗi khối có ít nhất hai giao dịch
- **F59** (critical, segment 180): In “các khối của chu kỳ (có ít nhất hai giao dịch),” the minimum can be read as applying to the period rather than each block. The final “tính bằng sats” also splits the full unit, sats per virtual byte.  
  Proposed fix: trung vị theo chu kỳ của từng phân vị thứ 10, 50 và 90 của mức phí tính bằng sats trên mỗi byte ảo, với các phân vị được tính riêng cho mỗi khối có ít nhất hai giao dịch
- **F60** (critical, segment 182): In “các khối của chu kỳ (có ít nhất hai giao dịch),” the minimum can be read as applying to the period rather than each block. The final “tính bằng sats” also splits the full unit, sats per virtual byte.  
  Proposed fix: trung vị theo chu kỳ của từng phân vị thứ 10, 50 và 90 của mức phí tính bằng sats trên mỗi byte ảo, với các phân vị được tính riêng cho mỗi khối có ít nhất hai giao dịch
- **F61** (critical, segment 187): The Vietnamese title omits “In 2014–25.” It also says “được chi tiêu nhiều hơn,” which can mean a larger amount was spent rather than that larger coins were spent more often, as segment 188 clarifies.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [Trong giai đoạn 2014–25, các coin bitcoin có giá trị lớn được chi tiêu thường xuyên hơn, nhưng gần đây chênh lệch đã thu hẹp]
- **F62** (critical, segment 214): “Lượng bitcoin hiện có được chi tiêu ít hơn” can describe less frequent spending rather than a smaller amount of existing bitcoin being spent. “Thường xuyên hơn so với độ tuổi” reads as a comparison between frequency and age, rather than a difference in frequency after accounting for age.  
  Proposed fix: <strong>Câu hỏi.</strong> Trong số bitcoin hiện có, lượng được chi tiêu đã giảm so với trước. Vậy vì sao các coin nhỏ lại được chi tiêu thường xuyên hơn khi tính đến độ tuổi của chúng?
- **F63** (major, segment 230): “Các bậc thập phân của sats” can be read as decimal places or fractions of a sat. The codes label value bands by order of magnitude in sats.  
  Proposed fix: dưới 1.000 sats (0-2: các bậc độ lớn từ 0 đến 2 theo cơ số mười, tính bằng sats)
- **F64** (critical, segment 240): In the outstanding validation limitation, “ảnh chụp đầy đủ” sounds like an image or screenshot rather than a full data snapshot. “Vẫn còn tồn đọng” also leaves it unclear whether the reconciliation itself is incomplete.  
  Proposed fix: &quot;Loader-corrected&quot; chỉ có nghĩa như vậy: việc đối chiếu ở cấp nút đối với các mốc ranh giới giữa các quý, các đầu ra trước đó và bản ghi đầy đủ về trạng thái dữ liệu tại thời điểm chụp (xem Validation) vẫn chưa hoàn tất.
- **F65** (major, segment 253): “Các bậc thập phân của sats” can be read as decimal places or fractions of a sat. The codes label value bands by order of magnitude in sats.  
  Proposed fix: dưới 1.000 sats (0-2: các bậc độ lớn từ 0 đến 2 theo cơ số mười, tính bằng sats)

## Minimal-diff review, 2026-12-28

Segments [70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 70 is faithful enough to publish as a labelled translation. This verdict applies only to the changed segment.

None.
