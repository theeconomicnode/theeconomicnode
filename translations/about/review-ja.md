# Translation review: /ja/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `fc8e628bba9244eb7d6d8b2e35b4de8687f8d3727aa524ec9b842f800023d6ce`; 6791 tokens in, 6441 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the exact scope of the AI-review and editorial-independence disclosures, and clarify what Bitcoin behaviour the project studies and which proposals it welcomes.

## Findings

- **F1** (major, segment 4): 「観察可能な歴史、構造、行動」 does not say whose behaviour is observed, and 「行動」 can suggest people's actions. The English refers to Bitcoin's own history, structure and behaviour as a system.  
  Proposed fix: これは、ビットコインの観察可能な履歴、構造、挙動をもとに、ビットコインを通貨・経済システムとして研究するものです。
- **F2** (critical, segment 24): 「レビューは、別の開発元の AI システムが担当します」 assigns reviewing as a whole to the separate developer's systems. The English says that those systems perform reviews, not that they perform every review.  
  Proposed fix: 研究作業の大部分（分析、コード作成、原稿作成、再現、レビュー）は AI システムが行い、別の開発元の AI システムによるレビューも受けます。
- **F3** (critical, segment 24): 「使用したモデルの名称が明記されています」 says the model names are stated clearly, but does not preserve the commitment to identify the exact models used. A model-family name alone could satisfy the Japanese wording.  
  Proposed fix: 各研究の資料には、実際に使用したモデルを正確に特定できる名称が記載されています。
- **F4** (critical, segment 35): 「商品やサービスを販売しません」 extends the no-sale commitment from the products investigated to services generally within the scope of the investigation, even when those services are not offered as products.  
  Proposed fix: The Economic Node は、金融、取引所、カストディ、分析の各分野で、自らが調査対象とする商品を販売しません。
- **F5** (critical, segment 35): 「方法、知見、公開を左右することは決してありません」 can be read as a guarantee that funders and clients never sway these matters. The English rules out their control, not every form of influence.  
  Proposed fix: 資金提供者やクライアントは問いを提案したり調査に資金を提供したりできますが、方法、知見、公開に関する決定権を持つことは決してありません。
- **F6** (major, segment 36): 「厳選した」 adds a claim of stringent selection to the neutral 'selected professional engagements.'  
  Proposed fix: 案件を選んで専門業務も引き受けています
- **F7** (major, segment 36): 「その仕事に関連する提案」 most readily refers to the professional engagements just listed, narrowing the invitation. The English refers to proposals relevant to The Economic Node's work.  
  Proposed fix: The Economic Node の活動に関連する提案を歓迎します。

## Could not verify

- Segment 33: 'an early-stage investor in Bitcoin and technology companies' could mean investment in Bitcoin itself and in technology companies, or investment in Bitcoin companies and technology companies. 「ビットコインやテクノロジー企業への」 favors the first reading; the intended scope cannot be verified from the supplied text.
