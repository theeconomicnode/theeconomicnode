# Translation review: /vi/methods/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-26; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `25dc705dba2dedd25e8eb1e9e94592f0520d5883b154b69b9d905467792502e7`; 18629 tokens in, 9586 out; about $0.07.

## Verdict

Only after the fixes below. The translation omits a publication disclosure, misstates who conducts the reviews, and changes what the timestamp and statistical checks establish. It also needs to distinguish the movement of bitcoin from a transfer between owners.

## Findings

- **F1** (major, segment 2): The standalone description omits “criticisms” from the list of what is published. “AI cố bác bỏ” also leaves out the reviewer role and does not say what the reviewers try to challenge.  
  Proposed fix: Cách chúng tôi kiểm tra các phát hiện về Bitcoin: chúng tôi ghi lại từng phép kiểm tra và đóng dấu thời gian cho phép kiểm tra đó; các mô hình AI làm nhiệm vụ rà soát tìm cách bác bỏ phép kiểm tra; chúng tôi công bố dữ liệu, mã nguồn, ý kiến phê bình và các đính chính.
- **F2** (critical, segment 5): “Kết quả nào sẽ chứng tỏ chúng tôi sai” can read as a prediction. The English specifies in advance what result would show the researchers were wrong if they obtained it.  
  Proposed fix: Trước khi thực hiện một nghiên cứu, chúng tôi ghi rõ sẽ đo gì và kết quả nào, nếu thu được, sẽ chứng tỏ chúng tôi sai.
- **F3** (critical, segment 6): “Người khác” and “Những người rà soát riêng biệt” identify the reviewers as people, contradicting the explicit disclosure that they are AI models, not humans.  
  Proposed fix: <b>Các mô hình AI khác tìm cách bác bỏ nghiên cứu.</b> Mỗi nghiên cứu được rà soát riêng bởi các mô hình AI, không phải con người, để tìm những điểm có thể bác bỏ. Chúng tôi công bố các ý kiến phê bình và câu trả lời của mình cùng với nghiên cứu.
- **F4** (major, segment 11): “Thử bác bỏ nó” sounds like disproving a claim. The step is to argue against pursuing the question before doing the research.  
  Proposed fix: <b>Chọn một câu hỏi đáng nghiên cứu,</b> rồi trước hết thử lập luận vì sao không nên theo đuổi câu hỏi đó.
- **F5** (major, segment 14): “Để người khác thử thách và dựng lại” suggests that other people both challenge and rebuild the study. The English assigns the challenge to AI reviewers and says separately that every chart is rebuilt from the released data.  
  Proposed fix: <b>Đưa nghiên cứu ra rà soát và dựng lại biểu đồ.</b> Các mô hình AI làm nhiệm vụ rà soát tìm cách bác bỏ nghiên cứu. Chúng tôi công bố các ý kiến phê bình và câu trả lời của mình; mọi biểu đồ đều được dựng lại từ dữ liệu đã công bố.
- **F6** (major, segment 20): “Một mô hình” makes the observed pattern sound like a model. “Cộng toàn bộ hoạt động” makes it sound as though the activity itself is added up rather than considering whether the small per-transaction difference matters across all the activity.  
  Proposed fix: Một kết quả không chỉ cần thuyết phục về mặt thống kê. Một quy luật quan sát được có thể rất khó là do ngẫu nhiên mà vẫn quá nhỏ để thay đổi bức tranh kinh tế. Ví dụ, một chênh lệch rất nhỏ trên mỗi giao dịch có thể vẫn không đáng kể ngay cả khi tính trên toàn bộ hoạt động trong nghiên cứu.
- **F7** (critical, segment 22): “Có thể được hoàn thành” says earlier studies can be completed under earlier standards, rather than that they may already have been. “Đã qua những kiểm tra nào” can also suggest checks they passed, rather than checks they received.  
  Proposed fix: Các nghiên cứu trước đây có thể đã được hoàn thành theo những tiêu chuẩn trước đó. Trang của từng nghiên cứu nêu rõ nghiên cứu đó đã được kiểm tra theo những cách nào và còn thiếu những bước nào so với quy trình hiện nay.
- **F8** (major, segment 23): “Thử thách” and “thử bác bỏ câu hỏi” make the step sound like refuting the question. The following criteria are reasons the question may not be worth pursuing.  
  Proposed fix: <b>Xem xét lại câu hỏi.</b> Trước khi bắt tay vào nghiên cứu, chúng tôi thử lập luận vì sao không nên theo đuổi câu hỏi này. Câu hỏi có sai, không đáng quan tâm hay đã được trả lời ở nơi khác không?
- **F9** (critical, segment 26): “Nếu phép kiểm tra không phát hiện được một hiệu ứng có ý nghĩa” can mean the test simply did not detect an effect in this run. The English condition is that the test lacks the sensitivity to detect an economically meaningful effect. “Kết quả rỗng” also drops the glossary’s “(null)”, leaving the label open to an empty-data reading.  
  Proposed fix: Nếu phép kiểm tra không đủ nhạy để phát hiện một hiệu ứng có ý nghĩa về kinh tế, kết quả rỗng (null) được báo cáo là “không thể xác định”, không bao giờ là “không có hiệu ứng”.
- **F10** (critical, segment 26): “Đã tồn tại vào ngày đó” gives a date on which the plan existed. The timestamp establishes that the plan already existed no later than that date, not that it originated on that date.  
  Proposed fix: Khi đó, bất kỳ ai cũng có thể xác minh rằng kế hoạch đã tồn tại chậm nhất vào ngày đó, trước khi có kết quả.
- **F11** (major, segment 26): “Một kiểm tra được cố định trước” is not the glossary term and obscures the distinction between a pre-specified check on already explored data and confirmation on fresh data.  
  Proposed fix: Khi đó, kết quả là từ một kiểm tra định trước trên dữ liệu đã khám phá, chứ không phải từ việc xác nhận trên dữ liệu mới.
- **F12** (critical, segment 28): “Vẫn đúng ... không còn đúng” turns a finding’s robustness under alternative choices into a judgment that it is true or false. “Kết luận chính” also replaces the specific reference to the headline.  
  Proposed fix: Nghiên cứu nêu rõ phát hiện đứng vững, yếu đi hay không đứng vững với từng lựa chọn, ngay cả khi điều đó làm cho nhận định trong tiêu đề bớt mạnh.
- **F13** (critical, segment 30): “Những người rà soát riêng biệt” makes the heading promise human reviewers, contradicting the disclosure that the review is by an AI model and no outside human expert has reviewed a study.  
  Proposed fix: <b>Rà soát phản biện bằng AI của một nhà phát triển khác.</b>
- **F14** (major, segment 34): “Chưa đủ thông tin để xuất bản” suggests that information or materials are missing. The English says that a result can legitimately be rejected because it does not tell us enough.  
  Proposed fix: “Kết quả không có đủ giá trị thông tin để xuất bản” là một kết quả chính đáng.
- **F15** (critical, segment 40): “Một người di chuyển” and “việc người này chuyển sang người khác” describe people moving, not the distinction between a coin moving and bitcoin changing owners. The first “coin” also lacks the required explanation that a coin is one separate piece of bitcoin.  
  Proposed fix: <b>Một coin bitcoin (một phần bitcoin riêng biệt) di chuyển không nhất thiết có nghĩa là bitcoin đổi chủ.</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [Trên mạng Bitcoin, coin chứa nhiều bitcoin di chuyển nhanh hơn, nhưng chênh lệch đã thu hẹp] đo tần suất coin được chi tiêu (di chuyển, không nhất thiết trả cho ai). Một coin cũng có thể được chuyển giữa các ví của cùng một chủ sở hữu, nên nghiên cứu báo cáo việc coin di chuyển, chứ không phải việc bitcoin đổi chủ.
- **F16** (major, segment 41): “Một mô hình không phải là nguyên nhân” says that a model is not a cause. The English contrasts an observed pattern with a causal explanation.  
  Proposed fix: <b>Một quy luật quan sát được không phải là nguyên nhân.</b>
- **F17** (major, segment 43): “Mỗi số bị khóa” makes a number, rather than the recorded amount, the thing locked by a script. This changes the definition of an output.  
  Proposed fix: Sổ cái công khai của Bitcoin ghi lại các <b>đầu ra (output)</b>: các số tiền được ghi nhận trên mạng Bitcoin tại một thời điểm, mỗi khoản được khóa bằng một điều kiện (một script).
- **F18** (major, segment 45): “Chẳng hạn khi một khối đến” can read as when the observation is made, rather than identifying the block’s arrival time as an example of what is observed.  
  Proposed fix: <b>Dữ liệu nút:</b> thông tin quan sát trực tiếp trên sổ cái công khai của Bitcoin hoặc trong giao thức của Bitcoin, chẳng hạn thời điểm một khối đến.
- **F19** (major, segment 49): “Thúc đẩy một câu hỏi” suggests promoting the question. The condition is that the outside data clearly help make progress on answering it.  
  Proposed fix: Chúng tôi chỉ dùng dữ liệu bên ngoài khi dữ liệu đó rõ ràng giúp trả lời một câu hỏi về nền kinh tế Bitcoin, không bao giờ dùng dữ liệu đó để thay thế Bitcoin làm đối tượng nghiên cứu và chỉ dùng khi giấy phép cho phép.
- **F20** (major, segment 49): “Không bao giờ xác định cá nhân hay công ty tư nhân” reads as a promise not to determine who they are. In this disclosure, the contrast is with naming public companies: the project does not reveal the identities of private individuals or private companies.  
  Proposed fix: Chúng tôi không bao giờ tiết lộ danh tính của cá nhân hoặc công ty tư nhân, và không bao giờ gắn bất kỳ ai với một địa chỉ mà chính họ chưa công bố.
- **F21** (major, segment 51): “Các mô hình đã biết” limits the novelty rule to known models. The English applies it to known patterns, including ones observed in data.  
  Proposed fix: Chúng tôi không tuyên bố mình là người đầu tiên nếu tổng quan tài liệu không ủng hộ tuyên bố đó, và không trình bày những quy luật đã biết như những khám phá mới.
- **F22** (major, segment 53): “Bài thảo luận” does not clearly identify working papers, and “các nguồn gần nhất” can be read as the most recent sources rather than the most closely related ones.  
  Proposed fix: Chúng tôi tìm kiếm trong các tài liệu học thuật, các bản thảo nghiên cứu (working papers) và các nghiên cứu của ngành, rồi đọc toàn văn những nguồn liên quan sát nhất.
- **F23** (major, segment 59): “Khi tài liệu mới ảnh hưởng đến cách diễn giải” can require an actual effect on the interpretation. The English calls for a new version when new literature bears on the interpretation, even if the interpretation itself does not change.  
  Proposed fix: Một nghiên cứu có <b>phiên bản mới</b> bất cứ khi nào một phát hiện, một con số đã công bố, một biểu đồ hoặc cách diễn giải thay đổi, hoặc khi có công trình mới liên quan đến cách diễn giải.
- **F24** (major, segment 60): “Từ kho lưu của nó” sounds like the study has its own repository. The DOIs are associated with the study’s deposit in Zenodo, which is the repository.  
  Proposed fix: Mỗi nghiên cứu đã xuất bản còn có các mã định danh vĩnh viễn (DOI) gắn với hồ sơ lưu trữ của nghiên cứu trên <a href="https://zenodo.org/">Zenodo</a>, một kho lưu trữ mở dành cho nghiên cứu.
- **F25** (major, segment 62): “Phản bác nghiên cứu của chúng tôi” asks readers to argue against the study. The English invites them to submit a challenge when something looks wrong or incomplete; readers need not dispute the whole study.  
  Proposed fix: <a href="/challenge/">gửi ý kiến phản bác về nghiên cứu của chúng tôi</a>
- **F26** (major, segment 66): “Xem phản bác nghiên cứu của chúng tôi” can read as a link to an existing rebuttal. The link is an invitation for readers to raise their own objection.  
  Proposed fix: Chúng tôi muốn nghe ý kiến của bạn. Xem cách <a href="/challenge/">gửi ý kiến phản bác về nghiên cứu của chúng tôi</a>.

## Could not verify

- The destination pages were not supplied. I could not verify whether the link texts in segment 8 are page titles or descriptive calls to action, or whether the quoted Vietnamese heading in segment 51 matches the heading used on study pages.
- In segment 35, the English is ambiguous about whether “or its research outcome” names another source of labels or another type of label. The linked glossary entry was not supplied.
