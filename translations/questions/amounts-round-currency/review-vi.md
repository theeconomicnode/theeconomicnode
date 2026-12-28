# Translation review: /vi/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `463ae38ff8ea719f34e77db26235b63fc9ace444265ef4b0ca8857f78b87dbcb`; 11878 tokens in, 3975 out; about $0.03.

## Verdict

Only after the fixes below. The description omits the comparison that defines the main finding, and the body needs to distinguish the estimated comparison, the observed excess, and what that excess suggests.

## Findings

- **F1** (major, segment 1): The standalone title “Các khoản Bitcoin có trông như được đặt theo đô la không?” does not clearly identify monetary amounts or convey that their values appear to have been set in dollars. “Được đặt theo” is particularly unclear in Vietnamese.  
  Proposed fix: Số tiền bằng bitcoin có vẻ được ấn định theo đô la không?
- **F2** (critical, segment 2): “Cứ 100 khoản có thêm khoảng 2,7 khoản tròn theo đô la” omits “than nearby amounts would give.” Without that benchmark, readers cannot tell what the extra 2.7 per 100 are extra relative to.  
  Proposed fix: Từ năm 2020 đến tháng 11 năm 2026, trong các số tiền bằng bitcoin có giá trị dưới 10.000 đô la, cứ 100 trường hợp thì có thêm khoảng 2,7 trường hợp có giá trị tròn tính bằng đô la so với mức ước tính từ các số tiền gần những mốc tròn đó.
- **F3** (major, segment 5): As in the title, “Các khoản Bitcoin có trông như được đặt theo đô la không?” leaves unclear what is being set and what “được đặt theo” means.  
  Proposed fix: Số tiền bằng bitcoin có vẻ được ấn định theo đô la không?
- **F4** (major, segment 6): “Được chi tiêu” is used without the required first-use gloss. In ordinary Vietnamese it suggests expenditure, but here it means a coin was moved, not necessarily paid to anyone.  
  Proposed fix: Coin là một phần bitcoin riêng lẻ đang chờ được chi tiêu (tức là được di chuyển, không nhất thiết là được trả cho ai).
- **F5** (critical, segment 8): “Có nhiều hơn khoảng 2,7 khoản” can be read as a count above roughly 2.7 rather than an excess of about 2.7 per 100. “Mức mà các khoản ngay trên và ngay dưới cho thấy” also leaves unclear that the comparison is with an estimate based on amounts immediately above and below the round values.  
  Proposed fix: Từ năm 2020 đến tháng 11 năm 2026, trong các số tiền bằng bitcoin có giá trị dưới 10.000 đô la, cứ 100 trường hợp thì có thêm khoảng 2,7 trường hợp có giá trị tròn tính bằng đô la (chẳng hạn 50 đô la) so với mức ước tính từ các số tiền ngay trên và ngay dưới những mốc tròn đó. Với euro, yên, bảng Anh và nhân dân tệ, mức chênh lệch này nhỏ hơn nhiều.
- **F6** (major, segment 10): “Một ứng dụng có thể đã chọn đô la thay cho một người” can mean that the app chose on a person's behalf. The English contrasts two possible choosers: an app and a person.  
  Proposed fix: Chúng tôi không thể biết ai đã chọn những số tiền đó, và có thể đô la là lựa chọn của một ứng dụng chứ không phải của một người.
- **F7** (critical, segment 12): “Số tiền tròn theo đô la nhiều hơn” can refer to larger amounts rather than more occurrences of round amounts than expected. “Cho thấy … có thể” also shifts the hedge: the English says the excess suggests that some amounts were set in dollars, not that it shows this was possible.  
  Proposed fix: Việc các số tiền tròn tính bằng đô la xuất hiện nhiều hơn mức ước tính gợi ý rằng con người hoặc phần mềm đã ấn định một số khoản theo đô la.
- **F8** (major, segment 13): The bracketed Vietnamese study title omits “like $50?” The example remains in the English link text but is missing for readers relying on the translation.  
  Proposed fix: [Số tiền bằng bitcoin có khớp với các mốc tròn tính bằng đô la, chẳng hạn 50 đô la, không?]

## Could not verify

- Segment 2: The English ends mid-word at “Far less for eu”. Segment 8 supports the comparison for both the euro and the yen, but the supplied description does not establish which currencies its final sentence was meant to name.

## Minimal-diff review, 2026-12-28

Segments [2, 12, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The search description needs to make the comparison clear on its own, and the offer copy needs to clarify who does the testing, what the analysis covers, and what the link leads to.

- **F9** (critical, segment 2): “So với mức các khoản lân cận cho ra” makes the comparison sound like a count directly observed among neighboring records. The English compares the observed count of round dollar amounts with the count that would be expected from values just above and below the round figures. “Số tròn đô la” also obscures what is being counted in the standalone description.  
  Proposed fix: Từ năm 2020 đến tháng 11 năm 2026, trong các khoản Bitcoin dưới 10.000 đô la, cứ 100 khoản thì số khoản có số tiền tròn theo đô la nhiều hơn khoảng 2,7 khoản so với mức ước tính từ các khoản có giá trị ngay trên và ngay dưới các mốc tròn đó.
- **F10** (major, segment 13): “Bạn có muốn kiểm tra điều này” asks whether the reader wants to do the testing, rather than whether they want it done for them. “Một cách cắt dữ liệu khác” is an opaque calque that does not clearly convey a differently defined group of data.  
  Proposed fix: Bạn có muốn chúng tôi kiểm tra điều này với dữ liệu từ một giai đoạn khác hoặc với một nhóm dữ liệu được xác định theo cách khác không?
- **F11** (major, segment 14): “Các phân tích chỉ trả lời một câu hỏi trên chuỗi khối” can suggest that the question is answered on the blockchain. The English identifies the public Bitcoin blockchain as the data source and limits each analysis to one question. The deliverables should also clearly list the short methods note, data, and code separately.  
  Proposed fix: Chúng tôi dùng dữ liệu từ chuỗi khối (blockchain) Bitcoin công khai để phân tích từng câu hỏi riêng. Mỗi gói phân tích tập trung gồm một câu hỏi và một phương pháp được nêu rõ. Khi bàn giao kết quả, chúng tôi gửi kèm một ghi chú phương pháp ngắn, dữ liệu và mã.
- **F12** (major, segment 15): “Xem các quy mô” is an opaque rendering of “See the sizes”: it does not tell Vietnamese readers that the link shows the available sizes of commissioned analyses.  
  Proposed fix: <a href="/work-with-us/">Xem các lựa chọn về quy mô phân tích và các câu hỏi mẫu</a>
