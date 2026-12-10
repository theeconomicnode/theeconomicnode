# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `8662f5b03f00b08384c554de059ea8ed68d23e8ebdfbf9a0514d9a92fa018e60`; 5756 tokens in, 6144 out; about $0.04.

## Verdict

Only after the fixes below. The translation should preserve the distinction between a note that has no result type and one that merely does not display a label, state explicitly that the amendment was written as a separate file, and describe the outstanding limitation as a lack of external verification rather than a lack of public presentation.

## Findings

- **F1** (major, segment 7): “不标注结果类型” says the note does not display a result-type label. “Carries no result type” says there is no result type assigned to the note.  
  Proposed fix: It should read “它说明我们如何工作，不报告任何结果，也没有结果类型，不计作一项研究。”
- **F2** (minor, segment 9): “一天中所处的小时” is a calque that leaves it unclear what is situated in the hour. The English means grouping the data by hour of day.  
  Proposed fix: Replace “一天中所处的小时” with “日内时段（按小时划分）”.
- **F3** (minor, segment 10): “实证研究的标准防线” is a literal rendering of “the standard defence” that reads unnaturally here. It refers to the standard way of guarding against the problem just described.  
  Proposed fix: Replace “实证研究的标准防线是预注册” with “在实证研究中，防止这一问题的标准做法是预注册”.
- **F4** (major, segment 14): “什么算作一个观测单位” asks what qualifies as an observation unit. The English asks what counts as an individual observation, not just what unit is observed.  
  Proposed fix: Replace “什么算作一个观测单位” with “什么算作一条观测”.
- **F5** (minor, segment 24): “只需” adds a claim of ease or minimal effort. The English states the number of commands without saying “only.”  
  Proposed fix: 用 OpenTimestamps 客户端核验一份证明需要执行两条命令：
- **F6** (minor, segment 28): “我们也不声称它能” leaves “能” dangling before the colon, making the sentence read like a literal translation. The English refers to the ability to prove the three points that follow.  
  Proposed fix: 时间戳不能证明以下三点，我们也不声称它能证明这些：
- **F7** (major, segment 35): “其中一份方案已经作过一次必要的修订” foregrounds a completed revision to the protocol itself. The English first says that one protocol needed an amendment, then reports how that amendment was recorded.  
  Proposed fix: Replace “其中一份方案已经作过一次必要的修订” with “其中一份方案已出现需要修订的情况”.
- **F8** (major, segment 35): “该修订单独成文” says the amendment was written separately, but does not say it was written as a separate file. That distinction matters because the original protocol file is frozen.  
  Proposed fix: Replace “该修订单独成文并单独加盖时间戳” with “该修订写成一份单独的文件，并单独加盖了时间戳”.
- **F9** (critical, segment 36): “尚未对外展示” frames the limitation as a lack of public presentation. “Not yet demonstrated” concerns the fact that no one outside the project has yet been able to verify the procedure against the published materials.  
  Proposed fix: <b>尚未得到外部验证：</b>
- **F10** (major, segment 36): “事先规定该结果须通过的检验” makes passing sound mandatory for a published result. “The tests it was meant to pass” describes the tests the result was intended to pass, without making passage a requirement for publication.  
  Proposed fix: Replace “也无法将已发表的结果与事先规定该结果须通过的检验进行比较” with “也无法将已发表的结果与该结果原定要通过的检验进行比较”.

## Could not verify

- Segments 24–25 refer to two OpenTimestamps commands, but the command lines themselves are not included, so their literal text and order could not be checked.
- Segment 9 does not specify whether “output size” refers to the amount of an output or its size in bytes. “输出大小” preserves that ambiguity.
