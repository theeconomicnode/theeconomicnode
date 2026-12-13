# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `55d8fb6f39ee92276653f1babed872f669cc409b03e4ca9c333bcbe4f8be3ccb`; 7573 tokens in, 4059 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to identify the run as the execution of the study’s tests, distinguish a lack of outside verification from a lack of practical use, and preserve the time bound on what the late timestamp proves.

## Findings

- **F1** (major, segment 2): “确认运行” can be read as confirming that something runs, rather than carrying out the study’s tests to check the result.  
  Proposed fix: 为什么我们在按确认方案执行检验之前，要先写明每项研究将采用哪些检验，并在比特币上为这份书面记录加盖时间戳；这能证明什么；以及我们在哪些地方做得还不够。
- **F2** (major, segment 17): “确认运行只进行一次” does not clearly say that it is the execution of the tests under the written protocol that takes place only once.  
  Proposed fix: 探索过程中看到的任何现象都被视为候选观察，而不是发现。用于确认结果的检验按书面方案执行，且只执行一轮。理想情况下，这一轮检验使用此前无人查看过的数据。在我们迄今的研究中，使用的是我们已经探索过的数据，因此这属于对已探索过的数据进行的预先设定检验，而不是使用留出数据的确认。每项研究都对此作了说明。
- **F3** (major, segment 36): “尚未实际展示” can suggest that the procedure has not yet been put into practice. The limitation is that people outside the project have not yet been able to check the evidence.  
  Proposed fix: <b>尚不能由项目外人员核验：</b>
- **F4** (major, segment 39): The repeated bare term “运行” leaves unclear what event the timestamps are compared with and what cannot start until the timestamp is confirmed. The event is the execution of the study’s tests under the protocol, not a generic software run.  
  Proposed fix: Replace “在运行前十秒” with “在按方案执行检验前十秒”, “在运行之后” with “在执行检验之后”, “在运行之前还是之后” with “在执行检验之前还是之后”, and “运行无法开始” with “不能开始执行检验”.
- **F5** (critical, segment 39): “在那个较晚的日期已经存在” places the document’s existence on that date without explicitly preserving the limit in “by that later date”: the proof establishes a latest possible date, not an exact date of origin.  
  Proposed fix: 这份证明只能说明，该方案最迟在那个较晚的日期就已存在。

## Could not verify

- The two OpenTimestamps commands mentioned in segments 24–25 were not supplied, so their exact text and order could not be checked.
