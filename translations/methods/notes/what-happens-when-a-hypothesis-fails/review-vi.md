# Translation review: /vi/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `60e3076c0e03acd443861f3a35b20ad95967d6cfcbf02d96eeee6e0a1cb1d3d0`; 8282 tokens in, 5446 out; about $0.04.

## Verdict

Only after the fixes below. The translation omits the description’s commitment to publishing null results and narrower claims, and it needs to clarify what was fixed before the follow-up tests and what the coin-size comparisons measure.

## Findings

- **F1** (major, segment 2): “Quy tắc cố định, kết quả rỗng (null), nhận định hẹp hơn” drops both what the rules are for (making decisions) and the point that the null results and narrower claims are published.  
  Proposed fix: Cách các nghiên cứu về Bitcoin của chúng tôi xử lý những dự đoán không đứng vững hoặc chỉ đứng vững trong phạm vi hẹp hơn: các quy tắc ra quyết định cố định, việc công bố kết quả rỗng (null) và các nhận định hẹp hơn, cùng lý do những điều này quan trọng.
- **F2** (major, segment 11): “Kết quả đứng vững” says that the result holds. The label means that the prediction holds, but only within a narrower scope than the question asked about.  
  Proposed fix: <b>Đã xác nhận, hẹp hơn:</b> dự đoán đứng vững, nhưng chỉ trong phạm vi hẹp hơn phạm vi mà câu hỏi đặt ra.
- **F3** (major, segment 16): “Phép kiểm định đóng băng” can read as a kind of test rather than a test that was frozen. “Coin có kích cỡ nhỏ hơn” also leaves unclear that the comparison is by the amount of BTC in each coin, not its physical or data size.  
  Proposed fix: Trong phép kiểm định đầu tiên đã được đóng băng, nghiên cứu đưa ra dự đoán tương tự cho bitcoin: những coin chứa ít BTC hơn sẽ được chi tiêu thường xuyên hơn những coin chứa nhiều BTC hơn.
- **F4** (major, segment 17): “Kích cỡ coin” and “nhóm kích cỡ” leave the measured variable unclear. The eight bands are based on how much BTC each coin contains; both turnover and age at spending are compared against that amount.  
  Proposed fix: Tốc độ luân chuyển tăng dần qua cả tám nhóm phân theo lượng BTC trong mỗi coin, từ khoảng 1,1 lần mỗi năm ở nhóm có lượng BTC thấp nhất đến khoảng 45 lần mỗi năm ở nhóm có lượng BTC cao nhất; tuổi của coin tại thời điểm được chi tiêu giảm khi lượng BTC trong coin tăng.
- **F5** (critical, segment 18): In “mỗi câu được kiểm định theo quy tắc riêng, được cố định và ghi lại”, the second passive phrase can attach to “mỗi câu”. The English explicitly says that the rules—not just the questions—were fixed and recorded before each follow-up test.  
  Proposed fix: Từ dự đoán đó, chúng tôi đặt ra hai câu hỏi mới. Mỗi câu hỏi được kiểm định theo quy tắc riêng. Các quy tắc đó được ấn định và ghi lại trước khi tiến hành phép kiểm định tương ứng, và giao thức nêu rõ mọi điều đã quan sát được trong giai đoạn khám phá.
- **F6** (major, segment 18): “Khoảng cách theo kích cỡ” can be read as a gap in coin size itself. The follow-up measures whether the turnover gap across coins containing different amounts of BTC persists.  
  Proposed fix: Liệu chênh lệch về tốc độ luân chuyển theo lượng BTC trong mỗi coin có còn tồn tại khi giữ cố định cơ cấu các loại giao dịch hay không (có, dù chênh lệch giảm), và chênh lệch đó có thay đổi theo thời gian hay không (đã thu hẹp mạnh kể từ năm 2023)?
- **F7** (major, segment 23): “Loại bỏ những coin lớn nhất” does not specify that the removed coins were the ones containing the most BTC. That is a separate detail from the 100 BTC threshold defining the group whose turnover was measured.  
  Proposed fix: Trong nghiên cứu về lượng BTC trong mỗi coin, việc loại bỏ những coin chứa nhiều BTC nhất đã làm giảm tốc độ luân chuyển của các coin từ 100 BTC trở lên trong giai đoạn 2020–22 nhiều nhất là 47,2%, so với ngưỡng 50% đã nêu trước.
- **F8** (major, segment 25): “Có gì đó hiệu quả” suggests practical effectiveness, rather than a test passing its rule. The body’s “chỉ để tìm” describes a motive, while the English rules out a specific procedure: searching other slices after a failure until one passes.  
  Proposed fix: <b>Chia dữ liệu theo nhiều cách cho đến khi tìm được trường hợp đạt tiêu chí.</b> Sau một phép kiểm định không đạt, chúng tôi không tiếp tục thử các năm, các mức quy mô hoặc các tập con khác cho đến khi tìm được một trường hợp đạt tiêu chí.
- **F9** (major, segment 27): “Điều không hiệu quả” suggests something proved ineffective in practice. The heading is about publishing results when predictions did not hold.  
  Proposed fix: Vì sao công bố kết quả khi dự đoán không đứng vững

## Could not verify

Nothing listed.
