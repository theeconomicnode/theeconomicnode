# Translation review: /vi/reading-paths/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8a146039d2911f2d42fe420830840f118c4e9f398219eec22c9134b101df0ede`; 9413 tokens in, 5562 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish individual coins by the amount of bitcoin they contain, preserve the comparator in the round-amount finding, and keep the typical fee rate separate from the result for the cheapest transactions.

## Findings

- **F1** (major, segment 2): “Liệt kê các nghiên cứu … về câu hỏi đó, kết quả và giới hạn” omits that the list is short, narrows relevant studies to studies specifically about the question, and replaces what each study does not show with general limitations.  
  Proposed fix: Bắt đầu từ một câu hỏi về Bitcoin với vai trò là tiền. Mỗi lộ trình gồm một danh sách ngắn các nghiên cứu của chúng tôi có liên quan đến câu hỏi đó, nêu rõ từng nghiên cứu phát hiện được gì và không cho thấy điều gì.
- **F2** (major, segment 16): “Có kích cỡ ra sao” can be read as physical or data size. Here size is the amount of bitcoin in a coin.  
  Proposed fix: Nhưng tần suất các coin di chuyển và số tiền trong mỗi coin cho biết khá nhiều điều.
- **F3** (major, segment 17): “Các đồng bitcoin nhỏ” does not clearly identify individual coins containing a small amount of bitcoin; “đồng bitcoin” can instead be read as the currency unit.  
  Proposed fix: Replace the bracketed translation with [Các coin chứa ít bitcoin di chuyển nhiều hơn; xét chung, bitcoin di chuyển ít hơn].
- **F4** (major, segment 18): “Các đồng bitcoin nhỏ” leaves the basis for the size classification unclear. The finding concerns coins containing small amounts of bitcoin.  
  Proposed fix: Các coin chứa ít bitcoin được chi tiêu thường xuyên hơn mức ghi nhận trước đây ở các coin cùng độ tuổi, trong khi xét chung, bitcoin được chi tiêu ít hơn; vẫn chưa rõ bao nhiêu trong mức giảm đó chỉ là do các coin có tuổi đời cao hơn.
- **F5** (major, segment 21): “Các đồng bitcoin lớn” does not make clear that the coins are large by the amount of bitcoin they contain.  
  Proposed fix: Replace the bracketed translation with [Các coin chứa nhiều bitcoin di chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp].
- **F6** (major, segment 22): “Các đồng coin lớn” and “các đồng coin nhỏ” can be read as categories of cryptocurrencies rather than groups of individual coins distinguished by how much bitcoin they contain.  
  Proposed fix: Tính theo lượng nắm giữ, bitcoin trong các coin chứa nhiều bitcoin được chi tiêu thường xuyên hơn nhiều so với bitcoin trong các coin chứa ít bitcoin, nhưng chênh lệch đã thu hẹp mạnh kể từ giai đoạn 2014–19.
- **F7** (major, segment 23): “Có kích cỡ khác nhau” can suggest differences in data size rather than differences in the amount of bitcoin in each coin.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu so sánh tần suất chi tiêu giữa các nhóm coin chứa lượng bitcoin khác nhau.
- **F8** (critical, segment 26): “Các đơn vị chính dùng để xét độ tròn theo bitcoin” describes units used for an analytical procedure. The comparison is specifically with amounts that are round in Bitcoin’s main round units.  
  Proposed fix: Các số tiền nhỏ được ghi trên mạng Bitcoin hiện thường là số tròn theo đô la hơn là số tròn theo các đơn vị tròn chính của bitcoin, chủ yếu vì số tiền tròn theo bitcoin đã trở nên hiếm hơn nhiều.
- **F9** (critical, segment 32): “Các đơn vị chính dùng để xét độ tròn theo bitcoin” describes units used for an analytical procedure. The comparison is specifically with amounts that are round in Bitcoin’s main round units.  
  Proposed fix: Các số tiền nhỏ được ghi trên mạng Bitcoin hiện thường là số tròn theo đô la hơn là số tròn theo các đơn vị tròn chính của bitcoin, chủ yếu vì số tiền tròn theo bitcoin đã trở nên hiếm hơn nhiều.
- **F10** (critical, segment 39): “Đơn giá này” points back to the typical fee rate, making the final clause sound like another claim about that same statistic. The 36% applies to the typical rate; the largest change was among the cheapest transactions.  
  Proposed fix: Từ năm 2016 đến 2024, khi các khối xuất hiện chậm hơn 10%, đơn giá phí điển hình cao hơn khoảng 36%; nhóm giao dịch rẻ nhất có mức thay đổi về đơn giá phí lớn nhất.
- **F11** (major, segment 42): “Các đồng bitcoin nhỏ” does not clearly identify individual coins containing a small amount of bitcoin; “đồng bitcoin” can instead be read as the currency unit.  
  Proposed fix: Replace the bracketed translation with [Các coin chứa ít bitcoin di chuyển nhiều hơn; xét chung, bitcoin di chuyển ít hơn].
- **F12** (major, segment 43): “Các đồng bitcoin nhỏ” leaves the basis for the size classification unclear. The finding concerns coins containing small amounts of bitcoin.  
  Proposed fix: Các coin chứa ít bitcoin được chi tiêu thường xuyên hơn mức ghi nhận trước đây ở các coin cùng độ tuổi, trong khi xét chung, bitcoin được chi tiêu ít hơn; vẫn chưa rõ bao nhiêu trong mức giảm đó chỉ là do các coin có tuổi đời cao hơn.
- **F13** (major, segment 44): “Các đồng coin nhỏ” commonly suggests small cryptocurrencies. Here it means individual coins containing small amounts of bitcoin, which is why the study offers another angle on small amounts.  
  Proposed fix: <b>Vì sao nghiên cứu này nằm trong lộ trình:</b> Nghiên cứu nói về các coin chứa ít bitcoin, một góc nhìn khác về các số tiền nhỏ. Nghiên cứu này không xem xét phí.
- **F14** (major, segment 50): “Hầu như không bị chỉnh lệch” can be read as saying that changes to recorded times were rare. “Barely pushed” describes the small size of the shift, not how often it happened.  
  Proposed fix: Replace “các thời điểm được ghi lại hầu như không bị chỉnh lệch” with “các thời điểm được ghi lại chỉ bị dịch đi rất ít”.
- **F15** (critical, segment 54): “Đơn giá này” points back to the typical fee rate, making the final clause sound like another claim about that same statistic. The 36% applies to the typical rate; the largest change was among the cheapest transactions.  
  Proposed fix: Từ năm 2016 đến 2024, khi các khối xuất hiện chậm hơn 10%, đơn giá phí điển hình cao hơn khoảng 36%; nhóm giao dịch rẻ nhất có mức thay đổi về đơn giá phí lớn nhất.

## Could not verify

Nothing listed.
