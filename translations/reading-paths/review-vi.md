# Translation review: /vi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `973b258f9928526edb3d1f03506507071acb8c656201defdd4879f46fbb7520f`; 14244 tokens in, 7680 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to distinguish amounts that are round from amounts that were deliberately rounded, state that the 2.7-per-100 figure is the excess above chance, and preserve the limits and historical scope of the findings.

## Findings

- **F1** (major, segment 2): The standalone description tangles the findings and their limits in “xem nghiên cứu của chúng tôi tìm thấy và không thể cho thấy gì,” instead of giving each its own clear question.  
  Proposed fix: Bạn mới ghé trang? Hãy bắt đầu với một câu hỏi đơn giản về tiền, chẳng hạn bitcoin được chi tiêu hay để dành, rồi xem các nghiên cứu của chúng tôi đã phát hiện được gì và không thể cho thấy điều gì.
- **F2** (critical, segment 6): “Chúng tôi nói rõ sổ ghi đó không cho chúng tôi biết điều gì” can read as saying that the public record tells the researchers nothing. The English says the researchers identify what the record cannot tell them.  
  Proposed fix: và chúng tôi nói rõ những điều mà hồ sơ công khai đó không thể cho chúng tôi biết.
- **F3** (major, segment 8): The filter label “Chuỗi cho thấy gì” leaves “Chuỗi” unidentified. A newcomer can read it as a sequence of studies rather than Bitcoin’s blockchain.  
  Proposed fix: Chuỗi khối Bitcoin cho thấy gì
- **F4** (major, segment 11): “Các quy tắc có được giữ” can ask whether the rules are kept in place, rather than whether they are still followed when breaking them pays.  
  Proposed fix: Các quy tắc có còn được tuân thủ khi vi phạm lại có lợi không?
- **F5** (major, segment 16): “Số tiền bitcoin được đặt theo đơn vị tiền tệ nào?” does not clearly distinguish the currency in which the amount is recorded from the currency used to set it.  
  Proposed fix: <a href="#dollars">Các khoản ghi bằng bitcoin được ấn định theo đồng tiền nào?</a>
- **F6** (major, segment 17): “Mỗi nghiên cứu tự đứng vững” can sound like an endorsement of the strength of each study. In context, the English says that the studies do not depend on one another as steps in a proof.  
  Proposed fix: Mỗi nghiên cứu có thể được xem xét riêng, không cần dựa vào các nghiên cứu khác trong lộ trình.
- **F7** (major, segment 20): “Các đồng coin … có kích cỡ nào” can suggest different cryptocurrencies or the physical size of coins. The English is about how much bitcoin each observed coin contains.  
  Proposed fix: Chúng tôi không quan sát được con người, mà chỉ quan sát được các khoản bitcoin được ghi nhận riêng trên mạng: chúng được chuyển đi thường xuyên đến đâu và mỗi khoản chứa bao nhiêu bitcoin.
- **F8** (major, segment 30): “Các đơn vị tròn chính của bitcoin” makes it sound as though the units themselves are round. The standalone finding needs to convey that the amounts are compared with the principal round-number benchmarks in bitcoin.  
  Proposed fix: Trong các số tiền nhỏ ghi trên mạng Bitcoin, số tiền tròn khi tính bằng đô la hiện gặp nhiều hơn số tiền rơi vào các mốc tròn chính khi tính bằng bitcoin. Lý do chủ yếu là số tiền tròn theo bitcoin đã hiếm hơn nhiều.
- **F9** (major, segment 33): “Số tiền bitcoin được đặt theo đơn vị tiền tệ nào?” does not clearly distinguish the currency in which the amount is recorded from the currency used to set it.  
  Proposed fix: Các khoản ghi bằng bitcoin được ấn định theo đồng tiền nào?
- **F10** (critical, segment 34): “Không phải bằng chứng” can deny any evidentiary value, whereas “not proof” says the clue is not enough to establish what anyone was thinking or what anything cost.  
  Proposed fix: Số tiền tròn là manh mối về đồng tiền dùng để ấn định số tiền đó, nhưng không đủ để khẳng định người ta đã nghĩ gì hay bất cứ thứ gì có giá bao nhiêu.
- **F11** (major, segment 36): “Đo mức độ thường xuyên các số tiền tròn theo đô la và tròn theo bitcoin” does not clearly express two separate frequencies and can be read as measuring amounts that are round in both currencies at once.  
  Proposed fix: Nghiên cứu đo tần suất số tiền có giá trị tròn khi tính bằng đô la và tần suất số tiền có giá trị tròn khi tính bằng bitcoin.
- **F12** (critical, segment 38): “Được làm tròn” describes a rounding operation. The title asks in which currencies the recorded amounts have round values, not whether someone or something rounded them.  
  Proposed fix: [Số tiền ghi trên mạng Bitcoin có giá trị tròn khi tính theo những đồng tiền nào?]
- **F13** (critical, segment 39): “2,7 trên mỗi 100 … là số tròn theo đô la Mỹ vượt quá mức ngẫu nhiên” can be read as the total share of round-dollar amounts, with “vượt quá mức ngẫu nhiên” as a qualifier. The figure counts only the excess over what chance would predict, and most of that excess is below $3,000.  
  Proposed fix: Trong các khoản dưới 10.000 USD ghi trên mạng Bitcoin, cứ 100 khoản thì có thêm khoảng 2,7 khoản tròn theo đô la Mỹ so với mức dự kiến do ngẫu nhiên. Phần vượt này chủ yếu nằm ở các khoản dưới 3.000 USD; dấu vết tương tự ở euro, nhân dân tệ, yên và bảng Anh rất ít hoặc không có.
- **F14** (critical, segment 41): “Không phải bằng chứng” can turn “not proof” into a denial that the pattern is evidence at all. The tangle “hay người hay phần mềm” also obscures the unresolved question of who or what selected the dollar.  
  Proposed fix: Số tiền tròn theo đô la là manh mối về đồng tiền dùng để ấn định số tiền đó, nhưng không đủ để khẳng định đó là đồng tiền nào. Những số tiền này không cho thấy người gửi sống ở đâu, họ nhẩm tính bằng đồng tiền nào, hay liệu đô la là do con người hay phần mềm chọn.
- **F15** (major, segment 44): “Người dùng nhỏ có cuối cùng phải trả nhiều hơn phần của mình không?” obscures the question of whether small users end up bearing more than a fair share of fees. “Phần của mình” can sound like an assigned amount rather than a fair share.  
  Proposed fix: Liệu cuối cùng người dùng nhỏ lẻ có phải gánh phần phí lớn hơn mức công bằng không?
- **F16** (critical, segment 45): “Khi các khối bitcoin xuất hiện chậm hơn, phí cao hơn” can stand alone as a general rule. “Came” and “were” frame it as a historical association.  
  Proposed fix: [Phí đã ở mức cao hơn vào những lúc các khối Bitcoin xuất hiện chậm hơn]
- **F17** (major, segment 48): The untranslated “pool đào” and “một pool đào” leave a general reader without a clear referent for a key limitation: deliberately unused block space might not be visible in the totals if only one mining group did it.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Nghiên cứu không thể cho thấy rằng các nhóm đào không bao giờ cố ý để trống một phần chỗ trong khối. Nếu chỉ một nhóm đào làm vậy, điều đó không nhất thiết thể hiện trong các số liệu tổng hợp này.
- **F18** (major, segment 50): “Các coin nhỏ” can mean minor cryptocurrencies when this line is read on its own. The study is about coins containing small amounts of bitcoin.  
  Proposed fix: Nghiên cứu cho thấy các khoản chứa ít bitcoin được chi tiêu thường xuyên đến đâu.
- **F19** (major, segment 52): “Các quy tắc có được giữ” can ask whether the rules are kept in place, rather than whether they are still followed when breaking them pays.  
  Proposed fix: Các quy tắc có còn được tuân thủ khi vi phạm lại có lợi không?
- **F20** (major, segment 54): “Phải cư xử đúng mực” suggests proper manners or moral conduct. In context, “behave” refers to following Bitcoin’s rules.  
  Proposed fix: Các quy tắc của Bitcoin đòi hỏi những thợ đào ẩn danh đang cạnh tranh với nhau phải làm đúng quy định.
- **F21** (major, segment 55): “Đợt đặt lại độ khó” sounds like one particular reset. The English title refers to the recurring mechanism and the incentive it creates.  
  Proposed fix: [Cơ chế đặt lại độ khó đào Bitcoin khiến việc lách quy tắc trở nên hấp dẫn với thợ đào. Không có dấu hiệu họ đã làm vậy]
- **F22** (critical, segment 56): “Không chậm đi đáng kể” can be read as a statement about statistical significance. “Did not meaningfully slow” is about whether the slowdown was large enough to matter in practice.  
  Proposed fix: nhịp xuất hiện của các khối không chậm đi đến mức có ý nghĩa thực tế
- **F23** (major, segment 58): “Một pool đơn lẻ” leaves it unclear to a general reader that the limitation covers one mining group as well as one individual miner.  
  Proposed fix: <b>Điều nghiên cứu không cho thấy:</b> Nghiên cứu không thể loại trừ khả năng một thợ đào hoặc một nhóm đào tự mình thao túng, hay khả năng có tác động dưới các ngưỡng chúng tôi đặt ra từ trước.
- **F24** (critical, segment 59): “Khi các khối bitcoin xuất hiện chậm hơn, phí cao hơn” can stand alone as a general rule. “Came” and “were” frame it as a historical association.  
  Proposed fix: [Phí đã ở mức cao hơn vào những lúc các khối Bitcoin xuất hiện chậm hơn]

## Could not verify

Nothing listed.
