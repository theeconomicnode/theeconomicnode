# Translation review: /vi/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `37c6d82bbed792a3f72da0188b4d7df7b287ae737fd63c8b71b0cdbccaf612f5`; 8051 tokens in, 3758 out; about $0.03.

## Verdict

Only after the fixes below. The Vietnamese needs to preserve the distinction between slides and presentations, state the chart trend without implying that the amounts themselves fell, and keep the scope of the study’s caveat clear.

## Findings

- **F1** (major, segment 1): “Bài thuyết trình” refers to a presentation as a whole; the English title specifically says the charts can be inserted into slides.  
  Proposed fix: Đưa biểu đồ của chúng tôi lên website hoặc vào trang chiếu của bạn
- **F2** (major, segment 2): “Bài thuyết trình” replaces “slides” in a list of formats for reusing charts.  
  Proposed fix: Cách đưa biểu đồ từ một nghiên cứu về Bitcoin lên website hoặc vào bản tin, trang chiếu hay bản in.
- **F3** (major, segment 4): The repeated heading uses “bài thuyết trình” for “slides,” losing the reference to the material the chart is inserted into.  
  Proposed fix: Đưa biểu đồ của chúng tôi lên website hoặc vào trang chiếu của bạn
- **F4** (major, segment 5): “Bài giảng hoặc bài thuyết trình” lists two kinds of presentations rather than preserving the distinction between a lecture and slides.  
  Proposed fix: Bạn muốn dùng một biểu đồ từ một nghiên cứu của chúng tôi cho website, bài viết, bản tin, bài giảng hoặc trang chiếu?
- **F5** (critical, segment 7): “Không mang loại kết quả” does not clearly communicate that the note has no result-type designation, a separate disclosure from reporting no result.  
  Proposed fix: Ghi chú này không báo cáo kết quả nào, không được gán loại kết quả và không được tính là một nghiên cứu.
- **F6** (major, segment 14): “SVG nhúng” can be read as an SVG already embedded in the listing. “Embed SVG” here is the SVG supplied for embedding elsewhere.  
  Proposed fix: tệp SVG dùng để nhúng
- **F7** (major, segment 24): “Trong bài thuyết trình” broadens a heading specifically about putting images in slides and in print.  
  Proposed fix: Trong trang chiếu và bản in
- **F8** (critical, segment 28): “Những điều phát hiện này không cho thấy” makes the caveat apply only to the individual finding. The English does not impose that restriction, and segment 32 gives the caveat in terms of all results in the study.  
  Proposed fix: Mỗi nghiên cứu còn có một thẻ phát hiện: một hình ảnh duy nhất với con số chính, dòng nêu những điều không thể kết luận từ các kết quả của nghiên cứu và phần ghi nguồn.
- **F9** (major, segment 30): “Khi bạn đưa ảnh vào trang của mình” makes the hosting behavior sound conditional on embedding the image on the reader’s own page. The English condition is simply that the image is linked by its address.  
  Proposed fix: Khi được liên kết qua địa chỉ ảnh, hình ảnh được tải từ trang của chúng tôi, nên hiển thị đúng như chúng tôi công bố.
- **F10** (critical, segment 32): “Các khoản tiền tròn theo bitcoin đang giảm” reads as a decline in the monetary values themselves and can suggest the decline is ongoing. The English describes a chart trend for bitcoin-round amounts without specifying in this sentence exactly which statistic falls. The glossary term for “amount” is “số tiền.”  
  Proposed fix: Biểu đồ chính của nghiên cứu cho thấy xu hướng giảm đối với các số tiền tròn khi tính bằng bitcoin
- **F11** (major, segment 32): “Liên kết hoặc trích dòng đó” leaves it unclear that the reader should link to the caveat, rather than turn the caveat itself into a link to something else.  
  Proposed fix: Khi dùng biểu đồ để ủng hộ một lập luận, việc dẫn liên kết đến dòng lưu ý đó hoặc trích dẫn dòng đó giúp lập luận không vượt quá những gì bằng chứng cho thấy.
- **F12** (major, segment 44): “Mục lục” suggests a table of contents for this note. “Index” labels the note’s entry in the research register.  
  Proposed fix: Danh mục
- **F13** (major, segment 47): The bracketed title again uses “bài thuyết trình” where the cited English title specifies slides.  
  Proposed fix: The Economic Node (2026). Put our charts on your website or in your slides [Đưa biểu đồ của chúng tôi lên website hoặc vào trang chiếu của bạn]. Ghi chú phương pháp. https://theeconomicnode.com/methods/notes/embedding-our-charts/

## Could not verify

- The precise statistic that falls in segment 32: the supplied English does not say whether it is a count, a share, or another measure, and the underlying chart was not supplied.
- Whether the live interface uses the English control labels retained in segments 9–13.
- The credit-band text and the HTML, Python, Markdown, and conversion examples introduced by the supplied prose were not included in the segments.
