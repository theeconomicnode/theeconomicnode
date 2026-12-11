# Translation review: /zh/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-11; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `5f88fb3e4c9f2b0f5d6879d255b23a7756475671a4c588e8a5a106206a572e1c`; 6788 tokens in, 4736 out; about $0.03.

## Verdict

仅在完成以下修正后，才适合标明为译文发布。主要需要明确第 36 段所说的是外部核验，并在第 38 段准确传达被引研究标题中的计价含义。

## Findings

- **F1** (minor, segment 1): “所用的检验”把“our tests”表述为采用的检验，没有直接保留原文的归属关系。  
  Proposed fix: 我们为什么在查看结果之前为自己的检验加盖时间戳
- **F2** (minor, segment 4): 重复出现的标题仍用“所用的检验”代替“our tests”。  
  Proposed fix: 我们为什么在查看结果之前为自己的检验加盖时间戳
- **F3** (minor, segment 36): “尚未实际展示”容易让人以为只是还没有公开展示材料；“Not yet demonstrated”在本段指程序尚未得到项目外人员的核验。  
  Proposed fix: <b>尚未得到外部验证：</b>
- **F4** (major, segment 38): “用比特币定价”没有明确说明比特币是标示价格的单位；“price in bitcoin”问的是价格是否以比特币表示，而不是定价时是否使用比特币。  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [有人以比特币计价吗？]
- **F5** (minor, segment 40): “2000年一月至2月”在同一月份范围内混用了汉字数字和阿拉伯数字。  
  Proposed fix: 2000年1月至2月
- **F6** (minor, segment 41): “开始让受试者入组”容易读成开始允许受试者入组；“began enrolling”指试验实际开始纳入受试者。  
  Proposed fix: 该要求适用于2005年7月1日或之后开始纳入受试者的试验。
- **F7** (minor, segment 56): 引文方括号中的中文标题同样用“所用的检验”代替了“our tests”，应与第 1、4 段的修正一致。  
  Proposed fix: Why we timestamp our tests before looking at the results [我们为什么在查看结果之前为自己的检验加盖时间戳]

## Could not verify

- 第 9 段的“output size”未说明是指输出金额还是输出的序列化字节数；“输出大小”保留了这一歧义，无法根据所给材料进一步确定。
- 第 24 至 25 段提到的两条 OpenTimestamps 命令未随材料提供，无法核对命令原文是否在译文中原样保留。
