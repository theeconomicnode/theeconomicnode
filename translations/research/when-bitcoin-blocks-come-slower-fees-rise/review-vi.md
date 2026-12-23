# Translation review: /vi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d0e892422e9013c1e575d4b84bfa68075278210e4a6be42dba2ba730134cb24f`; 42671 tokens in, 14317 out; about $0.23.

## Verdict

Only after the fixes below. The translation needs to distinguish fees per unit of block space from total fees, make the chart comparisons and uncertainty labels clear on their own, and preserve the limits on what the tests establish.

## Findings

- **F1** (critical, segment 2): “Khối đầy hay thợ đào lớn: chưa xác định” drops what remains unsettled: whether full blocks or big miners matter to the observed relationship. “Phí Bitcoin theo đơn vị chỗ” also leaves the unit unclear in a standalone description.  
  Proposed fix: Trong giai đoạn 2016–2024, phí trên mỗi đơn vị dung lượng khối Bitcoin tăng khi các lô giao dịch (khối) được tạo chậm hơn và giảm khi chúng được tạo nhanh hơn. Mức tăng và giảm lớn nhất nằm ở phần dung lượng có phí thấp nhất. Chưa xác định được liệu các khối đầy hay các thợ đào lớn có ảnh hưởng đến mối liên hệ này hay không.
- **F2** (critical, segment 10): “Khi Bitcoin tạo khối chậm hơn thì phí cao hơn” makes the lead finding read like an if–then rule. The English explicitly says the two went together. “Phí ở phần rẻ nhất của không gian khối” also obscures the plain reference to the lowest fees.  
  Proposed fix: <b>Từ năm 2016 đến năm 2024, việc Bitcoin tạo khối chậm hơn đi kèm với mức phí cao hơn, và các mức phí thấp nhất tăng nhiều nhất.</b>
- **F3** (major, segment 14): “Một phần mười chỗ rẻ nhất của khối” can mean a tenth of the space that is already cheapest, rather than the cheapest tenth of all block space. The same issue applies to the dearest tenth.  
  Proposed fix: <b>Các mức phí thấp nhất tăng nhiều nhất:</b> cao hơn khoảng 79% ở phần dung lượng chiếm một phần mười khối có mức phí thấp nhất, so với 16% ở phần một phần mười có mức phí cao nhất. Ngay cả cận dưới của mỗi <a href="#evidence">khoảng ước lượng</a> cũng lớn hơn không.
- **F4** (major, segment 21): “Xu hướng” can be read as a trend in fees over time. The English describes a past relationship between successive periods and explicitly distinguishes it from a forecast.  
  Proposed fix: Replace “đây là một xu hướng đã quan sát được trong quá khứ” with “đây là một mối liên hệ quan sát được trong quá khứ” and “Đó là một xu hướng, không phải dự báo” with “Đó là một mối liên hệ quan sát được, không phải dự báo”.
- **F5** (major, segment 23): In a standalone chart title, “Bitcoin chạy chậm hơn 10%” can be read as software or transaction processing taking longer. The percentage refers to fewer blocks per day.  
  Proposed fix: Khi Bitcoin tạo ít hơn 10% số khối mỗi ngày, mức phí điển hình cao hơn khoảng 36%
- **F6** (major, segment 25): In standalone alt text, “tỷ lệ phí” does not say what the fee is measured against, and “khoảng 95%” can be read as “about 95%” rather than an interval at the 95% level.  
  Proposed fix: Số khối Bitcoin và phí trên mỗi đơn vị dung lượng khối: biểu đồ cột cho thấy mức phí này cao hơn bao nhiêu trong các giai đoạn hai tuần có ít khối mỗi ngày hơn 10% so với giai đoạn liền trước, từ năm 2016 đến năm 2024. Mỗi cột có một khoảng ước lượng 95%: phần có phí thấp nhất +79% (46% đến 104%), mức phí điển hình ở giữa +36% (21% đến 46%), phần có phí cao nhất +16% (8% đến 24%).
- **F7** (major, segment 30): The duplicate alt text again uses “tỷ lệ phí” without its unit and “khoảng 95%” without identifying it as an estimate interval.  
  Proposed fix: Số khối Bitcoin và phí trên mỗi đơn vị dung lượng khối: biểu đồ cột cho thấy mức phí này cao hơn bao nhiêu trong các giai đoạn hai tuần có ít khối mỗi ngày hơn 10% so với giai đoạn liền trước, từ năm 2016 đến năm 2024. Mỗi cột có một khoảng ước lượng 95%: phần có phí thấp nhất +79% (46% đến 104%), mức phí điển hình ở giữa +36% (21% đến 46%), phần có phí cao nhất +16% (8% đến 24%).
- **F8** (major, segment 35): “Ước lượng đã khớp mô hình” reads as estimates that matched a model, rather than estimates obtained by fitting it. “Khoảng mà chúng tôi tin ở mức 95%” is also unclear about what the lines display.  
  Proposed fix: Các con số là ước lượng từ mô hình thống kê, sau khi tính đến biến động giá. Các đường mảnh biểu thị khoảng ước lượng ở mức 95%.
- **F9** (major, segment 39): Read on its own, “Khoảng 95%” can mean “About 95%,” not a 95% interval.  
  Proposed fix: Khoảng ước lượng 95%
- **F10** (major, segment 48): “Đánh dấu một phần mười chỗ rẻ nhất” does not clearly distinguish the fee-rate cutoff from a fee measured within that tenth. “Lấy giá trị điển hình trên các khối” leaves the quantity being summarized unclear.  
  Proposed fix: Ở đây, chúng tôi lấy ngưỡng phí phân cách một phần mười dung lượng có phí thấp nhất của mỗi khối với phần còn lại, rồi lấy giá trị điển hình của ngưỡng đó qua các khối. Đây là một ngưỡng, không phải mức phí trung bình.
- **F11** (major, segment 51): “Khi mạng chạy chậm hơn” can refer to network performance or transaction delays in this standalone chart title. The 78-of-124 count is about periods with fewer blocks per day.  
  Proposed fix: Mức phí điển hình của Bitcoin tăng trong 78 trên 124 giai đoạn hai tuần có ít khối mỗi ngày hơn giai đoạn liền trước
- **F12** (major, segment 52): “Hai tuần của Bitcoin” is a literal calque that leaves a standalone reader guessing what each dot compares.  
  Proposed fix: Mỗi chấm so sánh số khối Bitcoin mỗi ngày và mức phí điển hình giữa một giai đoạn hai tuần và hai tuần liền trước, 2016–2024
- **F13** (major, segment 53): “Các giai đoạn càng chậm” makes the periods themselves sound slower and does not tell a standalone reader how to interpret position on the chart.  
  Proposed fix: Chấm càng xa về bên phải thì số khối Bitcoin mỗi ngày càng giảm so với giai đoạn liền trước.
- **F14** (major, segment 67): “Xu hướng trung bình” suggests a trend over time. The orange line summarizes the relationship between block production and fee rates; time is not the horizontal axis.  
  Proposed fix: Đường màu cam: mối liên hệ trung bình giữa số khối mỗi ngày và mức phí. 3 cặp nằm ngoài phạm vi hiển thị được vẽ ở mép biểu đồ.
- **F15** (major, segment 68): The duplicate alt text again says “các giai đoạn càng chậm” rather than explaining that dots farther right represent larger declines in blocks per day.  
  Proposed fix: Chấm càng xa về bên phải thì số khối Bitcoin mỗi ngày càng giảm so với giai đoạn liền trước.
- **F16** (major, segment 81): “Xu hướng trung bình” again makes the fitted relationship sound like a time trend.  
  Proposed fix: Đường màu cam: mối liên hệ trung bình giữa số khối mỗi ngày và mức phí. 3 cặp được vẽ ở mép biểu đồ.
- **F17** (major, segment 82): “Các chấm nghiêng lên” sounds as though the individual dots are tilted. The English describes the upward pattern formed by their positions.  
  Proposed fix: Các chấm tạo thành một dải chếch lên về phía bên phải.
- **F18** (major, segment 87): “Pool” is introduced without saying what it is, and “giá dao động mạnh” adds a magnitude qualifier to “a price swing.”  
  Proposed fix: Việc thợ đào hoặc nhóm khai thác (pool) hạn chế dung lượng dành cho giao dịch cũng có thể làm phí tăng và ảnh hưởng trước tiên đến các giao dịch có mức phí thấp nhất. Một yếu tố tác động đồng thời đến hoạt động khai thác và nhu cầu, chẳng hạn hoạt động đột ngột tăng lên khi giá biến động, cũng có thể tạo ra mối liên hệ giữa hai yếu tố này.
- **F19** (critical, segment 88): “Chưa xác định được câu trả lời cho cả hai câu hỏi” can mean the data did not answer both questions, leaving open that it answered one. “Did not settle either” says neither question was settled.  
  Proposed fix: Dữ liệu chưa cho phép trả lời dứt khoát câu hỏi nào trong hai câu hỏi này.
- **F20** (major, segment 101): “Các chu kỳ của 2027, vốn chưa ai thấy” makes the calendar periods themselves the thing nobody has seen. The limitation is that nobody has seen the data from those periods.  
  Proposed fix: Khi kiểm định bằng dữ liệu chưa ai xem từ các chu kỳ của năm 2027, liệu phí có còn tăng khi các khối được tạo chậm hơn không?
- **F21** (critical, segment 112): “Có thể ít có khả năng thay đổi” can mean a low probability of any change. The English says the amount of response may have been limited near the floor.  
  Proposed fix: Mức phí ở giữa thị trường phần lớn nằm ở mức sàn (mức phí trên mỗi đơn vị dung lượng thấp nhất quan sát được trong dữ liệu). Ở mức đó, phí có thể chỉ còn ít dư địa để thay đổi theo nguồn cung.
- **F22** (major, segment 116): “Bộ chạy riêng” does not clearly identify a separate script for the new test, and “trước khi thấy các giai đoạn đó” sounds like seeing calendar periods rather than examining their data.  
  Proposed fix: Phép kiểm định trên dữ liệu các chu kỳ năm 2027 sẽ có tập lệnh riêng và các quy tắc được ấn định trước khi xem dữ liệu của các chu kỳ đó. Phép kiểm định này sẽ được công bố trong một phiên bản mới có ghi ngày, còn phiên bản hiện tại vẫn được giữ lại.
- **F23** (critical, segment 129): “Khoảng 95% từ 21% đến 46%” can make 95% sound like an approximate estimate rather than the level attached to the interval with endpoints 21% and 46%.  
  Proposed fix: (khoảng ước lượng 95%: từ 21% đến 46%)
- **F24** (major, segment 132): “Kết quả không đồng nhất” suggests heterogeneous effects rather than a mix of supported and unresolved hypotheses. “Một phân tích trên cùng lịch sử đã đóng băng” can also attach the freeze to the historical data rather than to the analysis.  
  Proposed fix: Replace “Kết quả không đồng nhất:” with “Một số giả thuyết được ủng hộ, một số vẫn chưa xác định:”. Replace “Một phân tích trên cùng lịch sử đã đóng băng (P020), không mù và không phải xác nhận bằng dữ liệu giữ lại: mọi khối đã được xem xét trong phần khám phá.” with “Đây là một phân tích (P020) đã được đóng băng và sử dụng lại dữ liệu lịch sử đã khảo sát; đây không phải phép kiểm định mù hay xác nhận bằng dữ liệu giữ lại, vì mọi khối đều đã được xem xét ở giai đoạn thăm dò.”
- **F25** (critical, segment 136): “Không có dữ liệu dành riêng để xác nhận” can be read as saying no data have been set aside at all. The disclosure is about this run: it was not a confirmation on held-out data. “Bộ chạy cho một năm” also obscures what must be versioned, tested and timestamped.  
  Proposed fix: Replace the heading with “<b>Không phải phép kiểm định mù, cũng không phải xác nhận bằng dữ liệu giữ lại:</b>”. Replace “Bộ chạy cho một năm” with “Tập lệnh kiểm định dành cho dữ liệu của một năm”.
- **F26** (critical, segment 137): “Điều sẽ làm thay đổi cách đọc kinh tế” presents “would change” as a future effect without stating the condition. These are thresholds for a hypothetical change in interpretation.  
  Proposed fix: Các ngưỡng này dựa trên mức tác động mà nếu đạt tới thì cách diễn giải về mặt kinh tế sẽ thay đổi, nhưng chúng không được đặt ra trong điều kiện mù.
- **F27** (major, segment 139): “Mọi thứ tự giữa p10 và trung vị” does not clearly convey the distinction between testing a contrast and merely ranking point estimates.  
  Proposed fix: H1b chỉ kiểm định chênh lệch giữa p10 và p90 (nhận định p10 cao hơn hay thấp hơn trung vị chỉ dựa trên so sánh các ước lượng điểm).
- **F28** (major, segment 141): “Sàn giao dịch gộp lô” reads as exchanges combining existing batches, not batching transactions. “Lượng một khối chứa” leaves out what can change: how much transaction data fits in a block.  
  Proposed fix: Mức phí mặc định của ví và việc điều chỉnh mức phí, việc các sàn giao dịch gộp nhiều giao dịch vào một lô và nhu cầu sử dụng dịch vụ, việc tăng phí và chọn gói giao dịch, cũng như các thay đổi giao thức như SegWit, đều có thể làm thay đổi cơ cấu mức phí của các giao dịch được xác nhận hoặc lượng dữ liệu giao dịch có thể đưa vào một khối. Một số yếu tố trong đó chủ yếu ảnh hưởng đến phân khúc phí thấp.
- **F29** (critical, segment 142): “Không lớp nào thay đổi” says the classes themselves did not change. The audit found that no result needed to change its assigned class.  
  Proposed fix: Vì vậy, quy tắc của giao thức về tỷ lệ 2,5% lượt lấy mẫu lại cho kết quả không xác định không được kích hoạt, và không kết quả nào phải đổi phân loại.
- **F30** (major, segment 146): “Tỷ lệ phí trung vị của khối” sounds like the median fee rate of a particular block. The reported coefficient compares period measures built from block statistics; “trên mỗi điểm log số khối mỗi ngày” also obscures that the denominator is a change between periods.  
  Proposed fix: Trong giai đoạn 2016–2024, khi so sánh các chu kỳ độ khó liên tiếp và kiểm soát lợi suất giá, mức phí trung vị tính theo khối thay đổi -2,89 điểm log ứng với mỗi điểm log thay đổi của số khối mỗi ngày (-3,62 đến -1,82).
- **F31** (critical, segment 153): “Đếm các khối không có nhãn ... là các thợ đào riêng” conflates blocks with miners and does not explicitly say that the first scenario assigns each untagged block to a different miner.  
  Proposed fix: Chúng tôi gán các khối không có nhãn theo hai cách: coi mỗi khối là do một thợ đào khác nhau tìm ra, hoặc coi tất cả các khối đó là do cùng một thợ đào tìm ra. Đây là các kịch bản gán khối, không phải các cận của độ tập trung thực tế.
- **F32** (critical, segment 156): “Có ít hơn 100 khối với ít nhất hai giao dịch” does not clearly attach the two-transaction minimum to each of the 100 qualifying blocks.  
  Proposed fix: Loại các chu kỳ có khoảng thời gian không dương hoặc không có đủ 100 khối đạt điều kiện, tức là mỗi khối có ít nhất hai giao dịch.
- **F33** (critical, segment 159): “Trung vị của cửa sổ (0,095)” leaves the statistic to which 0,095 refers unspecified. It is the median full-block share within the test window.  
  Proposed fix: Ngưỡng chia các chu kỳ thành hai nhóm đầy hơn và ít đầy hơn được cố định tại trung vị của tỷ lệ khối đầy trong giai đoạn kiểm định (0,095).
- **F34** (critical, segment 160): “Mỗi khối ... là một thợ đào riêng” and “tất cả chúng là một thợ đào” equate blocks with miners. These are hypothetical assignments of block production to miners, not identifications.  
  Proposed fix: Cận dưới: coi mỗi khối không có thẻ hoặc có thẻ không khớp với danh sách là do một thợ đào khác nhau tìm ra. Cận trên: coi tất cả các khối đó là do cùng một thợ đào riêng biệt tìm ra.
- **F35** (critical, segment 191): “Các khoảng độ tập trung” can make the reported ranges sound like intervals for concentration itself. They are intervals for the estimated concentration interaction.  
  Proposed fix: Các khoảng ước lượng cho tương tác với độ tập trung được tính với độ dốc ở mẫu số được giữ cố định.
- **F36** (major, segment 197): “Tháng Tám” spells out a month that the English gives in digits. “Ngân hàng Canada” also translates the institutional name in the linked citation instead of retaining it.  
  Proposed fix: Use “tháng 8 và tháng 11 năm 2017” and keep the citation as “Brown, Chiu và Koeppl (Bank of Canada, 2022)”.
- **F37** (critical, segment 197): “Không phải một độ co giãn cầu đã được xác định” does not clearly preserve the econometric distinction between calculating a reciprocal and identifying demand elasticity from a research design.  
  Proposed fix: (nghịch đảo của nó, khoảng 0,35, chỉ là kết quả của phép tính số học, không phải độ co giãn của cầu được nhận dạng từ thiết kế nghiên cứu)
- **F38** (major, segment 198): “Độ tập trung của pool” can be read as concentration within an individual pool. The test concerns how concentrated block production is across mining pools.  
  Proposed fix: “một dự đoán có thể kiểm định của giả thuyết hạn chế dung lượng khối: mức phí phản ứng mạnh hơn với nguồn cung khi việc tạo khối tập trung hơn vào một số nhóm khai thác”
- **F39** (major, segment 217): “Mỗi khối chứa một lượng giới hạn” leaves the quantity unnamed immediately after “gửi bitcoin,” so it can be read as a cap on the amount of bitcoin in a block rather than on block capacity.  
  Proposed fix: Dung lượng của mỗi khối có giới hạn
- **F40** (critical, segment 220): “Số khối ... mỗi ngày trong từng giai đoạn hai tuần” can read as a plot of individual daily counts. Each plotted value is a blocks-per-day rate for an entire two-week period.  
  Proposed fix: Số khối Bitcoin trung bình mỗi ngày trong từng giai đoạn hai tuần, 2016–2024. Mỗi khối là một lô giao dịch; Bitcoin thêm khoảng một khối sau mỗi mười phút.
- **F41** (critical, segment 231): “Không phải bằng chứng rằng” says the association is not evidence of causation. The English makes the narrower statement that it is not proof of causation.  
  Proposed fix: Đây là một mối liên hệ, không chứng minh rằng việc các khối được tạo chậm hơn đã làm mức phí tăng.
- **F42** (major, segment 233): “Tỷ lệ phí đánh dấu một phần mười” does not say what the cutoff separates. “Tỷ lệ phí cho một phần mười đắt nhất” can then sound like a fee averaged over that tenth.  
  Proposed fix: Chúng tôi đo phản ứng tại ba điểm: ngưỡng phí phân cách một phần mười dung lượng có phí thấp nhất của mỗi khối với phần còn lại (một ngưỡng, không phải mức trung bình), mức phí ở giữa và ngưỡng phí tương ứng với một phần mười dung lượng có phí cao nhất.
- **F43** (critical, segment 235): “Không quan sát được” says the researchers could not observe the listed items. The English says they did not observe them, without asserting that observation was impossible.  
  Proposed fix: Chúng tôi không quan sát các mức phí được đề nghị, các giao dịch đang chờ hay thời gian chờ, nên đây là những khả năng, không phải phát hiện
- **F44** (major, segment 242): “Các chấm kèm khoảng chúng tôi tin ở mức 95%” does not clearly tell a standalone reader that the dots are estimates and the ranges express their uncertainty.  
  Proposed fix: Các chấm biểu thị ước lượng, kèm khoảng ước lượng 95%, cho giai đoạn 2016–2024. Không khoảng nào cho phép kết luận rằng phí Bitcoin tăng nhiều hơn khi các khối (lô giao dịch) đầy hơn hoặc khi một vài thợ đào lớn tạo ra phần lớn số khối.
- **F45** (major, segment 248): The duplicate alt text again uses “khoảng chúng tôi tin ở mức 95%” without clearly identifying what the dots and intervals represent.  
  Proposed fix: Các chấm biểu thị ước lượng, kèm khoảng ước lượng 95%, cho giai đoạn 2016–2024. Không khoảng nào cho phép kết luận rằng phí Bitcoin tăng nhiều hơn khi các khối (lô giao dịch) đầy hơn hoặc khi một vài thợ đào lớn tạo ra phần lớn số khối.
- **F46** (major, segment 258): As a column heading, “Khoảng 95%” can be read as “About 95%” rather than as the interval level.  
  Proposed fix: Khoảng ước lượng 95%
- **F47** (major, segment 269): “Kết quả phẳng” is an opaque calque and can suggest fees stayed flat over time. It refers to the estimated near-zero response to the pace of block production.  
  Proposed fix: Các số đếm này không cho thấy phí không thể phản ứng, cũng không cho thấy mức sàn là nguyên nhân khiến phản ứng ước tính của phí với nhịp tạo khối gần bằng không.
- **F48** (major, segment 271): “Các chấm nghiêng từ dưới bên trái lên trên bên phải” describes the dots as tilted rather than describing their collective arrangement.  
  Proposed fix: Nhìn chung, các chấm tạo thành một dải từ góc dưới bên trái lên góc trên bên phải: nhịp tạo khối chậm hơn đi kèm với mức phí cao hơn.
- **F49** (critical, segment 273): “Không phải một nguyên nhân hay một phản ứng giá đã được đo” can sound as though fee rates were not measured. The limitation is that measuring co-movement did not measure a price response to a change in supply or establish a cause.  
  Proposed fix: Điều đó phù hợp với tình trạng khan hiếm dung lượng khối, nhưng nghiên cứu chỉ cho thấy một mối liên hệ: nó không xác định nguyên nhân và không đo được giá phản ứng ra sao trước thay đổi của nguồn cung.
- **F50** (major, segment 275): “Giá dao động mạnh” adds strength not present in “a price swing,” narrowing the example of a possible common influence to large price moves.  
  Proposed fix: chẳng hạn khi hoạt động đột ngột tăng lên trong lúc giá biến động
- **F51** (major, segment 276): “Độ tập trung của pool” again suggests concentration within a pool, while “chỉ theo hướng ngược với việc hạn chế” is unclear about what the extra check pointed against: the restriction prediction.  
  Proposed fix: Replace “liệu tác động có lớn dần theo độ tập trung của pool hay không” with “liệu tác động có mạnh hơn khi việc tạo khối tập trung hơn vào một số nhóm khai thác hay không”. Replace “chỉ theo hướng ngược với việc hạn chế” with “cho kết quả theo chiều ngược với dự đoán về việc hạn chế dung lượng khối”.
- **F52** (critical, segment 309): “Mọi khối đến 979.892” leaves 979.892 open to being read as a total count. The English refers to the last block height included.  
  Proposed fix: Thống kê theo từng khối được thu thập bằng mã thu thập đã đóng băng (mọi khối đến chiều cao khối 979.892)

## Could not verify

- The official title of the linked methods note in segments 95 and 151 was not supplied. The English link text and URL slug differ, so the exact English title and bracketed Vietnamese title required for a formal citation cannot be checked from these segments.
- Segment 186 does not unambiguously specify whether one opposite-direction scenario and one scenario with no material interaction together qualify as “not supported.” The referenced protocol would be needed to settle that reading.
