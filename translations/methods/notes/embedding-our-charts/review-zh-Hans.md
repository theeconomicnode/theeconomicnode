# Translation review: /zh/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `aff93e185c05de28259ef84710f4b19d4f1aae043557a9138b07b8e3ed115475`; 7827 tokens in, 2545 out; about $0.02.

## Verdict

Yes. The supplied segments are faithful enough to publish as a labelled translation. No critical or major discrepancies were found.

## Findings

None.

## Could not verify

- The chart and its axis labels were not supplied, so I could not verify whether “bitcoin-round amounts falling” in segment 32 refers to a falling count or a falling share.
- The live interface was not supplied, so I could not verify that the labels in segments 9–13 match the controls readers will see.
- The credit-band text and the HTML, Python, Markdown, and command-line examples introduced in segments 16 and 19–25 were not included in the review material.

## Minimal-diff review, 2026-12-28

Segments [1, 3, 4, 5, 6, 8, 9, 10, 29, 38, 41, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation needs to distinguish attribution from source information, preserve the guide’s focus on reuse, and retain the English title in the citation.

- **F1** (major, segment 9): “需注明出处” can be read as requiring only a source link or reference. “With credit” requires attribution, rendered as “署名” elsewhere on the page.  
  Proposed fix: （可自由重复使用，但须注明作者）
- **F2** (major, segment 10): “出处信息” describes source information rather than the attribution already built into the image. This can make readers think the image identifies its source but does not credit its creator.  
  Proposed fix: 署名已包含在图片中，因此无需另行添加。
- **F3** (major, segment 29): “三行出处说明” describes all three lines as source notes rather than as the full attribution information. The surrounding text identifies the licence as part of that information.  
  Proposed fix: 底部完整列有三行署名信息
- **F4** (major, segment 41): “如何使用我们研究成果” can mean how to apply the results. “Reusing our research” identifies the guide as about reusing published material.  
  Proposed fix: <span class="badge b-guide">指南</span> 关于如何重复使用我们研究成果的指南，并非实证发现
- **F5** (major, segment 53): The citation replaces the English title with “你可以把我们的图表用在你的网站或幻灯片中吗？”. Citations to the project’s own pages must keep the exact English title and give the translation in square brackets.  
  Proposed fix: The Economic Node (2026). Can you use our charts on your website or in slides? [你可以把我们的图表用在你的网站或幻灯片中吗？]. 指南. https://theeconomicnode.com/methods/notes/embedding-our-charts/
