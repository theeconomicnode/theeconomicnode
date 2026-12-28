# Translation review: /vi/independence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bcc7ccf5c7eda4520994f8d30b1c7a3b68695a5bfd935ce9d02d25487928b23d`; 14241 tokens in, 7240 out; about $0.05.

## Verdict

Only after the fixes below. The translation changes several parts of the policy, including what triggers early publication, what clients can change after seeing findings, which conflicts must be disclosed, and what the project discloses about advisory work.

## Findings

- **F1** (major, segment 1): “Chính sách độc lập” can read as a policy that is itself independent, rather than a policy about independence. The distinction matters when the title appears on its own.  
  Proposed fix: Chính sách về tính độc lập
- **F2** (major, segment 2): “Nhu cầu của độc giả” limits “audience demand” to readers, excluding people who follow the research in other formats, such as audio.  
  Proposed fix: Cách The Economic Node giữ cho hoạt động nghiên cứu của mình độc lập với nhà tài trợ, khách hàng, lợi ích cá nhân và nhu cầu của công chúng theo dõi dự án.
- **F3** (major, segment 3): The heading “Chính sách độc lập” repeats the title’s ambiguity about whether independence describes the policy or is its subject.  
  Proposed fix: Chính sách về tính độc lập
- **F4** (major, segment 6): “Kết luận do nhà bảo trợ đặt hàng” narrows the rule to conclusions explicitly commissioned by sponsors. The section rules out paying for a conclusion, not just placing an explicit order for one.  
  Proposed fix: Không nhận tài trợ để đổi lấy kết luận
- **F5** (major, segment 7): “Một cuộc điều tra” suggests a formal inquiry rather than research into a question. “Dập một kết quả” is not a clear way to say that an unfavorable result cannot be kept from publication.  
  Proposed fix: Nhà tài trợ hoặc khách hàng có thể đề xuất một câu hỏi hoặc tài trợ cho việc nghiên cứu một vấn đề. Họ không thể chọn phương pháp, thay đổi một phát hiện hay ngăn việc công bố; họ cũng không thể mua một kết luận hay ngăn công bố một kết quả bất lợi.
- **F6** (major, segment 10): “Một cuộc điều tra” suggests a formal inquiry, and “một bản tóm tắt” makes a briefing specifically a written summary, which the English does not require.  
  Proposed fix: Khách hàng có thể trả tiền cho chúng tôi để thực hiện công việc nghiên cứu, chẳng hạn như tìm hiểu một vấn đề, cung cấp thông tin tóm lược hoặc kiểm tra một nhận định.
- **F7** (critical, segment 12): In “trích dẫn hoặc dùng kết quả công khai sớm hơn,” “công khai” can describe the result rather than the client’s action, or apply only to use and not to citation. The trigger is either public citation or public use before the six months are up.  
  Proposed fix: Nếu trước khi hết thời hạn 6 tháng, khách hàng công khai trích dẫn hoặc sử dụng kết quả, chúng tôi sẽ công bố kết quả ngay.
- **F8** (major, segment 13): “Một cuộc điều tra” again suggests a formal inquiry, potentially narrowing which research is covered by the private-data rule.  
  Proposed fix: Nếu việc nghiên cứu một vấn đề phụ thuộc đáng kể vào dữ liệu riêng của khách hàng, kết quả sẽ được giữ kín: chúng tôi hoàn toàn không công bố kết quả đó và không bao giờ trình bày công việc này như một nghiên cứu đã được công bố.
- **F9** (critical, segment 13): “Khách hàng không thể thay đổi sau khi xem các phát hiện” omits what the client cannot change. The specific restriction is that the client cannot switch the agreed publication route after seeing the findings.  
  Proposed fix: Trước khi tiếp nhận bất kỳ dữ liệu nào, chúng tôi ghi rõ trong văn bản xác định phạm vi công việc cách xử lý nào sẽ được áp dụng. Khách hàng không thể thay đổi cách xử lý đó sau khi xem các phát hiện.
- **F10** (major, segment 15): “Các hợp đồng tư vấn” makes the exception apply to contracts rather than advisory engagements, which are the work arrangements themselves.  
  Proposed fix: Công việc cố vấn được thực hiện riêng và giữ kín; quy tắc này không áp dụng cho công việc đó (xem Xung đột lợi ích bên dưới).
- **F11** (major, segment 16): “Mẫu báo cáo” specifies reports where the English just says “samples.” “Cách một hợp đồng vận hành” points to how a contract operates rather than how the work is carried out.  
  Proposed fix: Xem <a href="/review/">Work With Us</a> [Làm việc cùng chúng tôi] để biết quy mô công việc, xem các mẫu và tìm hiểu cách chúng tôi triển khai công việc.
- **F12** (major, segment 17): “Tài trợ bảo đảm” suggests funding backed by a guarantee rather than underwriting the costs of the research.  
  Proposed fix: Nhà bảo trợ và tài trợ trang trải chi phí nghiên cứu
- **F13** (major, segment 19): “Cuộc điều tra” suggests a formal inquiry in both places, obscuring that the distinction is between support for the research program and funding to investigate one specific question.  
  Proposed fix: Chúng tôi ưu tiên các khoản hỗ trợ chung cho chương trình nghiên cứu hơn các khoản tài trợ để nghiên cứu một vấn đề riêng lẻ, nhằm tránh tạo ấn tượng rằng một nhà bảo trợ đã trả tiền để có được một kết luận. Khoản tài trợ để nghiên cứu một vấn đề cụ thể tuân theo các quy tắc trong mục “Công việc được trả phí” ở trên.
- **F14** (major, segment 21): “Không xem bản nháp” describes not viewing a draft rather than not being allowed to review it. “Phát hiện sớm” can mean findings made early, whereas the rule denies sponsors advance access to findings.  
  Proposed fix: Nhà bảo trợ không có quyền phủ quyết, không được tham gia rà soát bản thảo, không được biết trước các phát hiện hay tiếp nhận các phát hiện được giữ kín, và không được tiếp cận tài liệu làm việc riêng của chúng tôi.
- **F15** (major, segment 23): “Sẽ nói rõ điều đó” points back to the sponsor having paid and can be read as a promise to disclose sponsor funding specifically. The English says the study discloses that it was paid work.  
  Proposed fix: Nghiên cứu do nhà bảo trợ trả phí sẽ ghi rõ đây là công việc được trả phí và được công bố 6 tháng sau khi giao, như các công việc được trả phí khác.
- **F16** (major, segment 24): “Âm thanh nghiên cứu” can be read as sound recorded or examined in the research, rather than audio content accompanying the study.  
  Proposed fix: Tên và biểu trưng của nhà bảo trợ không bao giờ xuất hiện trên các trang nghiên cứu, trong dữ liệu, trên biểu đồ hay trong nội dung âm thanh của nghiên cứu.
- **F17** (critical, segment 26): “Có thể ảnh hưởng một cách hợp lý” makes reasonableness describe how the interest might exert influence. The English makes it the threshold for judging whether the interest could exert influence at all.  
  Proposed fix: Chúng tôi công bố các xung đột lợi ích trọng yếu: những lợi ích mà có cơ sở hợp lý để cho rằng chúng có thể ảnh hưởng đến một nghiên cứu cụ thể, cách diễn giải nghiên cứu đó hoặc một khuyến nghị.
- **F18** (critical, segment 27): “Có đô la không phải là xung đột” says owning dollars is not a conflict at all. The comparison in English carries over both “in itself” and “material.”  
  Proposed fix: Sở hữu bitcoin tự nó không phải là xung đột lợi ích trọng yếu đối với nghiên cứu về Bitcoin, cũng như việc nắm giữ đô la tự nó không phải là xung đột lợi ích trọng yếu đối với nghiên cứu về đồng đô la.
- **F19** (major, segment 28): “Các hợp đồng tư vấn” limits the rule to contracts and does not clearly cover both advisory and consulting work. “Xung đột của chúng được thỏa thuận” reads as though the conflicts themselves are negotiated.  
  Proposed fix: Công việc cố vấn và tư vấn được thực hiện tách biệt với chương trình nghiên cứu công khai và không bao giờ được trình bày như nghiên cứu đã công bố. Trước khi bắt đầu công việc, các bên thống nhất về phạm vi, yêu cầu bảo mật và các vấn đề xung đột lợi ích.
- **F20** (critical, segment 28): “Một hợp đồng … sẽ được công bố” promises publication of the contract. The English requires disclosure of the engagement, not publication of the agreement itself.  
  Proposed fix: Nếu chúng tôi nhận công việc cố vấn hoặc tư vấn từ một khách hàng hoạt động trong lĩnh vực mà một nghiên cứu đề cập, chúng tôi công bố cùng nghiên cứu đó thông tin về việc có nhận công việc này.
- **F21** (major, segment 30): “Các hiệu chỉnh” suggests technical adjustments rather than published corrections, and “các câu chuyện phổ biến” suggests popular stories rather than widely accepted accounts or interpretations.  
  Proposed fix: Chúng tôi công bố những kết quả không cho thấy gì, những phát hiện có phạm vi hẹp hơn và các bản đính chính, kể cả những phát hiện trái với các cách diễn giải phổ biến.
- **F22** (critical, segment 31): “Chỉ vì” adds “solely.” It leaves room for commercial appeal, political convenience or likely attention to influence the strength of a conclusion as long as it is not the only reason.  
  Proposed fix: Chúng tôi không bao giờ tăng mức độ khẳng định của một kết luận vì kết luận đó hấp dẫn về mặt thương mại, thuận tiện về mặt chính trị hay có khả năng thu hút sự chú ý.
- **F23** (major, segment 32): “Nhu cầu của độc giả” narrows “audience demand” to demand from readers. The English uses the broader “audience” here and reserves “readers” for the next sentence about who can suggest questions.  
  Proposed fix: Nhu cầu của công chúng theo dõi dự án không bao giờ làm thay đổi phương pháp, đánh giá hay kết luận.
- **F24** (major, segment 34): “Bán dữ liệu sớm hơn” can mean selling older data or selling data sooner, rather than selling early access. “Dữ liệu đặc quyền” does not clearly convey data to which access is privileged.  
  Proposed fix: Chúng tôi không bao giờ bán quyền tiếp cận dữ liệu sớm, cũng không bán dữ liệu chi tiết hơn hay dữ liệu chỉ dành cho người có quyền tiếp cận đặc biệt.
- **F25** (critical, segment 37): “Cá nhân” drops “private,” broadening the promise to all individuals. “Công ty tư nhân” can be read as a private-sector company or a specific legal form, rather than a non-public company as contrasted with “công ty đại chúng” in the next sentence.  
  Proposed fix: Chúng tôi không bao giờ xác định danh tính của cá nhân không phải là người của công chúng hay của công ty không đại chúng, cũng không xác định địa chỉ chưa được công bố của bất kỳ ai.
- **F26** (major, segment 37): “Lượng nắm giữ đã công bố” suggests only disclosed quantities. The English refers to companies’ disclosed holdings, not just the amounts they hold.  
  Proposed fix: Chúng tôi không liên kết các tài sản mà công ty công bố đang nắm giữ với những địa chỉ chưa được công bố.
- **F27** (critical, segment 37): After “Chúng tôi đếm lượt truy cập bằng GoatCounter,” the subjectless “không dùng cookie và không lưu dữ liệu cá nhân” can read as a promise about the project as a whole. In English both statements specifically describe GoatCounter.  
  Proposed fix: Chúng tôi dùng <a href="https://www.goatcounter.com/">GoatCounter</a> để đếm lượt truy cập và tìm hiểu những trang và liên kết nào đưa độc giả đến. GoatCounter không dùng cookie và không lưu dữ liệu cá nhân.

## Could not verify

- The linked Work With Us page was not supplied, so I could not verify its official Vietnamese title or whether all the samples it offers are reports.

## Minimal-diff review, 2026-12-28

Segments [12, 13, 27, 28, 31, 37] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to state the publication, access and privacy commitments unambiguously, and preserve the strength of the English in segment 31.

- **F28** (major, segment 12): “Mức 6 tháng” describes the six months as a level rather than a fixed period, and “thay đổi nó” leaves the object of the restriction unnecessarily vague.  
  Proposed fix: Thời hạn 6 tháng áp dụng như nhau cho mọi khách hàng và mọi loại công việc, và được ấn định trước khi công việc bắt đầu. Khách hàng không thể thay đổi thời hạn này, cũng không thể thay đổi, trì hoãn hay phủ quyết một phát hiện.
- **F29** (critical, segment 12): In “công khai trích dẫn hoặc dùng kết quả sớm hơn,” “công khai” can be read as qualifying only citation. The English requires either early citation or early use to be public before it triggers immediate publication.  
  Proposed fix: Nếu khách hàng trích dẫn hoặc sử dụng kết quả một cách công khai trước khi hết thời hạn này, chúng tôi công bố ngay.
- **F30** (major, segment 13): “Ghi lại trường hợp nào áp dụng trong phạm vi công việc bằng văn bản” can mean recording which case applies within the scope of the work, rather than specifying the applicable publication route in the written scope itself.  
  Proposed fix: Trước khi tiếp nhận bất kỳ dữ liệu nào, chúng tôi ghi rõ trong văn bản xác định phạm vi công việc phương án nào được áp dụng. Khách hàng không thể thay đổi phương án đó sau khi xem các phát hiện.
- **F31** (major, segment 13): “Nghiên cứu dữ liệu công khai của riêng mình” can be read as studying the project's own public data. In the English, the study is the project's own; the data need only be public.  
  Proposed fix: Chúng tôi vẫn được tự do tự thực hiện một nghiên cứu về cùng câu hỏi bằng dữ liệu công khai, không sử dụng thông tin của khách hàng.
- **F32** (major, segment 27): “Phán quyết” suggests a judicial or adjudicative ruling, not the study's verdict.  
  Proposed fix: Lợi ích cá nhân không bao giờ làm thay đổi phương pháp, kết quả đánh giá hay kết luận.
- **F33** (major, segment 28): “Các hợp đồng tư vấn” collapses advisory and consulting work into one label and narrows engagements to formal contracts. “Xung đột của chúng” can mean disputes involving those contracts rather than conflicts of interest.  
  Proposed fix: Các công việc cố vấn và tư vấn tách biệt với chương trình nghiên cứu công khai và không bao giờ được giới thiệu là nghiên cứu đã công bố; phạm vi công việc, các yêu cầu về bảo mật và các vấn đề về xung đột lợi ích được thống nhất trước khi công việc bắt đầu.
- **F34** (critical, segment 28): “Khách hàng tư vấn không bao giờ xem” describes what clients do not look at, rather than making clear that the project never lets advisory clients see unpublished findings or the data behind them.  
  Proposed fix: Khách hàng thuê chúng tôi cố vấn không bao giờ được xem các phát hiện chưa công bố hay dữ liệu làm cơ sở cho các phát hiện đó
- **F35** (critical, segment 31): “Có khả năng thu hút chú ý” says a conclusion could attract attention. The English says it is likely to attract attention.  
  Proposed fix: Chúng tôi không bao giờ đưa ra kết luận mạnh hơn vì kết luận đó hấp dẫn về mặt thương mại, thuận lợi về mặt chính trị hay có nhiều khả năng thu hút sự chú ý.
- **F36** (critical, segment 37): “Nhận diện” can mean identifying someone internally rather than disclosing their identity. “Cá nhân riêng tư” does not clearly name the protected group, and “công ty tư nhân” can include private-sector public companies or suggest a specific legal form. The English distinguishes non-public from public companies.  
  Proposed fix: Chúng tôi không bao giờ tiết lộ danh tính của cá nhân không phải là nhân vật công chúng hoặc của công ty không phải là công ty đại chúng, cũng không bao giờ tiết lộ địa chỉ chưa được công bố của bất kỳ ai.
