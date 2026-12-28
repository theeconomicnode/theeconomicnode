# Translation review: /zh/about/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2469ce530f2003ee2decd61fd9677d76c88815500eb9115de3776c863cebc27a`; 10976 tokens in, 967 out; about $0.03.

Segments reviewed this round: [19, 47] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fix below. Segment 47 weakens the distinction between what has been built and what has been demonstrated. Segment 19 has no critical or major problem.

## Findings

- **F1** (critical, segment 47): “实际结果已经表明了什么” shifts the third category from what has been demonstrated to what the results indicate. Results can indicate something without demonstrating it.  
  Proposed fix: 我们把三件事分开：哪些已经设计好，哪些已经建成，哪些已经得到验证。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 26, 34, 37, 44, 45, 46, 48] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The changed segments need to distinguish results that found nothing from missing results, specify what the timestamp instructions verify, and accurately describe attribution, founder approval and the project's current status.

- **F2** (major, segment 24): “该证明会显示时间” does not identify what was dated, and “说明如何验证” drops the object of verification. Readers should be able to tell that the proof dates the timestamping of the plan and that the methods explain how to verify such a proof.  
  Proposed fix: 若我们还在比特币的公开账本上为检验方案留下带日期的证明（时间戳），该证明会显示方案何时加盖了时间戳；<a href="/methods/timestamps/">时间戳记录</a>列出每项已发布研究所用的检验方案，并注明其时间戳是在分析运行之前还是之后加盖的。<a href="/methods/">我们的方法</a>说明如何验证这样的时间戳证明。
- **F3** (major, segment 26): “没有发现的结果” can mean results that were not found, rather than results from tests that found nothing. This affects both the heading and the list.  
  Proposed fix: <b>即使检验没有发现所考察的现象，结果也会发布。</b><a href="/research/">研究登记册</a>列出所有结果，包括未发现所考察现象的结果、范围更窄的结果和无定论的结果。
- **F4** (major, segment 37): “注明我们所用的数据和前人的研究” says the project identifies what it used, not that it credits the sources. “前人的研究” also narrows “earlier work” to research by others.  
  Proposed fix: 并注明所用数据和既有工作的出处。
- **F5** (major, segment 44): “在每份材料发布前予以批准” can imply that the founder signs off on each individual material, including the independent review, rather than approving each publication.  
  Proposed fix: 由创始人选定研究问题，每次发布均由创始人批准；
- **F6** (critical, segment 48): “已经得到验证” presents the work as verified. In this list of project milestones, “has been demonstrated” says what has been shown in practice, without claiming verification.  
  Proposed fix: 我们区分三种情况：哪些已经设计，哪些已经建成，哪些已在实践中展示过。
- **F7** (major, segment 48): “全节点、数据扫描和锁定的检验方案如今都在运行” makes the locked plans sound like running software. The status claim is that the node operates, scans are carried out, and the plans are in use.  
  Proposed fix: 目前，全节点正在运行，数据扫描正在进行，锁定的检验方案也已投入使用。

## Minimal-diff review, 2026-12-28

Segments [5, 24, 26, 34, 37, 44, 45, 46, 48] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The changed segments need corrections to what the timestamp shows, how results and review procedures are described, and what the project says it has demonstrated.

- **F8** (major, segment 24): “该证明会显示时间” does not say which event the proof dates, and “说明如何验证” drops the object of verification. The English refers to when the proof was put on the ledger and how to verify such a timestamp.  
  Proposed fix: 若我们还在比特币的公开账本上为检验方案留下带日期的证明（即时间戳），该证明会显示它何时被记入账本；<a href="/methods/timestamps/">时间戳记录</a>列出每项已发布研究所用的检验方案，并注明其时间戳是在用于确认结果的那次运行之前还是之后。<a href="/methods/">我们的方法</a>说明如何核验这种时间戳。
- **F9** (major, segment 26): “没有发现的结果” can mean results that have not been discovered. The English means the tests found nothing, but their results are still published.  
  Proposed fix: <b>即使未发现所查现象，也会发布检验结果。</b><a href="/research/">研究登记册</a>列出每一项结果，包括检验未发现所查现象的结果、范围更窄的结果和无定论的结果。
- **F10** (major, segment 37): “注明我们所用的数据和前人的研究” promises to identify the materials, not clearly to credit their sources. “前人的研究” also narrows “earlier work” to research by other people.  
  Proposed fix: 并注明所用数据和既有工作的来源。
- **F11** (major, segment 44): “每份材料发布前” shifts the scope of the founder’s approval from every publication to every individual piece of material.  
  Proposed fix: 由创始人选定研究问题，并批准每一项发布
- **F12** (major, segment 45): “检验……确定” can mean the tests were chosen before the run without saying they were locked in. “Tests fixed” describes a pre-run commitment, not just a selection.  
  Proposed fix: <b>可核查的方法</b><span>检验方案在用于确认结果的分析运行开始前锁定，随后由另外的 AI 审查者对这些检验提出质疑。</span>
- **F13** (critical, segment 48): “已经得到验证” makes the project’s third status category one of validation. “What has been demonstrated” says what has been shown in practice, without claiming a separate verification step.  
  Proposed fix: 我们区分三类：已经设计的、已经建成的，以及已经实际展示的。
- **F14** (major, segment 48): “锁定的检验方案如今都在运行” makes the plans sound like processes that execute. The English means the locked plans are currently in use, while the full node and data scans are running.  
  Proposed fix: 目前，全节点和数据扫描都在运行，锁定的检验方案也已投入使用。
