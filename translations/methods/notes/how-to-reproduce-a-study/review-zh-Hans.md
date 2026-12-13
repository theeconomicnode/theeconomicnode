# Translation review: /zh/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `a5c2d225ffc1111fa8cf58e1b694fe2b2721bb1266646f9c1a344851375d0903`; 6024 tokens in, 3479 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between reproducing published outputs and independently replicating a study, and clarify where to find the materials and what the automated checks do.

## Findings

- **F1** (major, segment 2): “你不必轻信我们的数字” frames accepting the numbers as gullibility. The English says readers can verify the numbers rather than rely on trust alone.  
  Proposed fix: 你不必仅凭对我们的信任就接受这些数字：
- **F2** (major, segment 5): “你不必轻信我们的数字” again suggests gullibility rather than saying that readers need not rely on trust alone.  
  Proposed fix: 你不必仅凭对我们的信任就接受这些数字。
- **F3** (major, segment 7): “重复使用我们研究成果” can make the guide sound as though it is about reusing the findings or finished products, rather than reusing the research, including its published data and code.  
  Proposed fix: <b>方法说明：本指南介绍如何复用我们的研究，并非报告实证发现。</b>
- **F4** (major, segment 12): “复制” and “复制结果” suggest copying. Replication here means independently reconstructing the data from the blockchain with separate code and checking whether the same answer is obtained.  
  Proposed fix: Use <b>独立复验：</b> for the label and “我们的<a href="/challenge/">质疑页面</a>说明了如何向我们提交独立复验的结果。” for the final sentence.
- **F5** (major, segment 15): “第3部分” points readers to the third section rather than to the page’s designated layer 3.  
  Proposed fix: 每项研究的材料都发布在该研究页面的第3层：
- **F6** (major, segment 17): “在第一次下载失败时停止” can be read as stopping only if the first download fails. The script stops at the first failure, whichever download fails.  
  Proposed fix: 任何一次下载失败，脚本都会立即停止，因此缺失或无法访问的文件绝不会被误判为一致：
- **F7** (major, segment 21): “每日表格” can suggest a table issued each day. The fingerprint is for one data table organized by day.  
  Proposed fix: 第一行的长数字是这张按日组织的数据表的 SHA-256 指纹。
- **F8** (major, segment 23): “在每日表格上运行” repeats the ambiguity about a table issued each day. In “方案在查看确认数据之前就已固定的同一份代码,” the word order also obscures the key point that the code was fixed by the protocol before anyone examined the confirming data.  
  Proposed fix: 重建脚本以这张按日组织的数据表为输入，运行研究的检验脚本。这份检验代码在确认数据被查看之前就已由方案确定。随后，重建脚本根据检验结果生成页面上的表格和图表。
- **F9** (major, segment 26): “不联网的文件夹” assigns the network restriction to the folder rather than to the check. “每当有人提议修改……时运行” gives the trigger but does not say that the check runs on the proposed changes.  
  Proposed fix: 检查在新建的文件夹中运行，运行时无法访问网络。每项针对研究或其构建工具的拟议变更都要经过这项检查；每次更新网站前也会运行检查。即使没有任何变化，检查也会在每周一运行。
- **F10** (critical, segment 30): “这些需要复制和论证” can make the limitation sound as though copying and argument are enough. The English calls for independent replication and argument, not another copy of the published materials.  
  Proposed fix: 要判断数据提取是否正确、研究的解释是否成立，需要独立复验和论证；我们欢迎这两种工作。
- **F11** (major, segment 33): “重复使用我们研究成果” again risks narrowing the publication label to reuse of findings or finished products, rather than reuse of the research.  
  Proposed fix: <span class="badge b-methods-note">方法说明</span> 本指南介绍如何复用我们的研究，并非报告实证发现

## Could not verify

- The script and its example output introduced in segments 17 and 18 were not included, so those blocks could not be checked.
