# Translation review: /zh/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `17108f1e6fa555f6b43233d4bebfc82c036f2204a16dbc53c1a9f21e66763512`; 6335 tokens in, 5021 out; about $0.03.

## Verdict

Only after the fixes below. The translation sometimes makes an empirical outcome sound like proof and obscures distinctions between a prediction, a test, and its result classification.

## Findings

- **F1** (critical, segment 1): “被证明是错的” says the prediction was proved wrong. “Turns out wrong” describes what the test showed without claiming proof.  
  Proposed fix: 发现预测有误时，我们怎么做
- **F2** (critical, segment 4): “被证明是错的” again elevates an empirical outcome to proof.  
  Proposed fix: 发现预测有误时，我们怎么做
- **F3** (critical, segment 5): “被证实的预测” presents the prediction as established to be true rather than as confirmed under the study’s decision rule. It also loses the glossary term “已确认”.  
  Proposed fix: 未成立的预测能告诉我们一些已确认的预测无法告诉我们的事。
- **F4** (major, segment 10): “结果按原文满足” leaves it unclear what must be taken as written. The English says the pre-stated rule itself is applied as written.  
  Proposed fix: <b>已确认：</b>以事先写明的规则原文为准，结果符合该规则。
- **F5** (major, segment 11): “结果成立” makes it sound as though the test result itself is valid only in a limited form. What holds in a more limited form is the proposition being tested.  
  Proposed fix: <b>已确认，范围更窄：</b>所检验的判断成立，但成立的范围比原问题所问的更有限。
- **F6** (major, segment 16): “首项检验事先冻结了规则” identifies this as the study’s first test overall. The English identifies it as the first among the tests whose rules were frozen.  
  Proposed fix: 这项研究中首个规则已冻结的检验对比特币作出了同样的预测，即金额较小的币会比金额较大的币更常被花费。
- **F7** (major, segment 19): “成立但范围更窄的预测” can describe a prediction that was itself narrower. The English says the prediction held only within a narrower scope.  
  Proposed fix: 一个只在更窄范围内成立的预测
- **F8** (major, segment 25): In “不会在其他年份、大小或子集中搜索，直到某一个通过为止”, “某一个” appears to refer to a year, size, or subset, and the scope of the negation is unclear. The prohibition is on searching those alternatives to find a version of the test that passes.  
  Proposed fix: 检验未通过后，不会为了找出能通过检验的情形，就在其他年份、金额区间或数据子集中反复搜寻。
- **F9** (major, segment 26): “把一个弱检验称为无效结果” labels the test itself as a result. The prohibition is on classifying the outcome as null when the test lacked the ability to detect an effect large enough to matter.  
  Proposed fix: <b>在检验能力不足时，把结果判为无效结果。</b>
- **F10** (critical, segment 44): “当预测被证明是错的” repeats the stronger proof claim in the translated citation title. The authoritative English title should remain unchanged.  
  Proposed fix: The Economic Node (2026). What we do when a prediction turns out wrong [发现预测有误时，我们怎么做]. 方法说明. https://theeconomicnode.com/methods/notes/what-happens-when-a-hypothesis-fails/

## Could not verify

Nothing listed.
