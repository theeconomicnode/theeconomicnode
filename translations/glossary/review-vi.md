# Translation review: /vi/glossary/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `153a7e368b4451fd0402aa4d4055188f9399a86ddc7a863895a92d5f6dfe732a`; 23688 tokens in, 6277 out; about $0.06.

## Verdict

Only after the fixes below. The translation adds a causal claim to a counterfactual measure, makes the duration of a difficulty period sound fixed, and alters three formulas that must be preserved verbatim.

## Findings

- **F1** (major, segment 2): “Cách chúng tôi tính chính xác” reads as how the calculations are performed accurately. “Exactly how we count them” promises a precise description of the method, not accuracy of the calculations.  
  Proposed fix: Replace “cách chúng tôi tính chính xác” with “cách tính cụ thể mà chúng tôi sử dụng”.
- **F2** (major, segment 5): “Cách chúng tôi tính chính xác” puts the emphasis on calculating accurately rather than explaining exactly how the measures are counted.  
  Proposed fix: Giải thích bằng lời đơn giản ý nghĩa của các thước đo và từ khóa của chúng tôi, đồng thời nêu cụ thể cách chúng tôi tính các thước đo đó. Có thể trích dẫn bất kỳ mục nào bằng liên kết của mục đó.
- **F3** (major, segment 29): “Coin lâu năm” implies coins that are years old. “Older coins” is comparative and does not set a minimum age.  
  Proposed fix: Một tốc độ chi tiêu giữ cố định cơ cấu tuổi của các coin, để việc có nhiều coin có tuổi cao hơn không làm cho mức chi tiêu có vẻ thấp hơn.
- **F4** (critical, segment 31): “Mức chi tiêu chỉ do thay đổi cơ cấu tuổi” adds a causal attribution. The English defines a counterfactual spending level obtained by holding each age band's rate fixed while the age mix changes.  
  Proposed fix: Replace the sentence defining “Chỉ-theo-tuổi” with: “Chỉ-theo-tuổi là mức chi tiêu chúng tôi sẽ thấy nếu mỗi dải tuổi giữ nguyên tốc độ chi tiêu của giai đoạn 2013–16 trong khi cơ cấu tuổi thay đổi.”
- **F5** (critical, segment 44): “Một chu kỳ độ khó kéo dài hai tuần” makes two weeks sound like the actual duration. Here “two-week” is nominal: the measure uses one difficulty period, whose elapsed time is measured from the block timestamps.  
  Proposed fix: Tốc độ các khối xuất hiện trong một chu kỳ độ khó (khoảng hai tuần). Bitcoin nhắm tới 144 khối mỗi ngày.
- **F6** (major, segment 89): The separators in “100.000.000” and both instances of “10.000” were localized inside the inline formula. The Vietnamese number convention applies to prose, not to code that must remain unchanged.  
  Proposed fix: <code class="f">value_sats × close_usd ÷ 100,000,000, classed &lt;100, 100–10,000, &gt;10,000</code>
- **F7** (major, segment 188): “1.000 sats” changes the notation inside inline code that must remain unchanged.  
  Proposed fix: <code class="f">count(amount mod 1,000 sats = 0) ÷ counted outputs</code>
- **F8** (major, segment 202): “10.000 sats” changes the notation inside inline code that must remain unchanged.  
  Proposed fix: <code class="f">count(amount mod 10,000 sats = 0) ÷ counted outputs</code>
- **F9** (major, segment 320): “Mức phí trên mỗi đơn vị không gian khối” omits “offered,” leaving the metric sounding like a general per-unit price rather than a summary of the rates offered for block space.  
  Proposed fix: Chỉ số cho biết các mức phí được đưa ra cho mỗi đơn vị không gian khối, chứ không cho biết tổng phí mà bất kỳ người dùng nào đã trả. Các phân vị được tính theo số giao dịch, không gán trọng số theo kích thước giao dịch.

## Could not verify

Nothing listed.
