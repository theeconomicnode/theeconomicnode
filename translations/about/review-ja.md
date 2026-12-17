# Translation review: /ja/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `cbbff62965645f276b1a4993392e1cbef53ed8585311c036baf3944fba3e5a05`; 8410 tokens in, 4042 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to preserve the scope of the evidence, the distinction between AI drafting and human approval, and the project-wide scope of the exclusions.

## Findings

- **F1** (major, segment 7): 「ビットコインの証拠」 can read as evidence for Bitcoin rather than evidence drawn from Bitcoin. 「経済学全般」 also suggests relevance to economics as a whole, whereas “more widely” leaves the reach of the possible implications open.  
  Proposed fix: 各研究では、ビットコインから得られた証拠によって確かに言えること、その証拠が経済学のより広い範囲にどのような示唆を与えうるか、そして、他の通貨システムからの証拠がなければ主張できないことを区別します。
- **F2** (major, segment 14): 「執筆」 describes writing generally rather than drafting, and 「すべての公開を承認します」 makes the act of release, rather than each individual publication, the object of human approval.  
  Proposed fix: <b>AI 主導、人間が承認</b><span>分析、コードの作成、原稿の下書き、レビューの大部分は AI システムが担い、人間の編集者が問いを選び、公開物を一つひとつ承認します。</span>
- **F3** (major, segment 19): 「私たちの研究と区別すべきもの」 frames the exclusions as distinctions from the research alone. “What we are not” applies to the project itself, not just its research.  
  Proposed fix: 私たちが行わないこと
- **F4** (major, segment 24): 「執筆」 attributes writing generally to AI in the accountability disclosure, whereas the English identifies the narrower task of drafting.  
  Proposed fix: （分析、コードの作成、原稿の下書き、再現、レビュー）

## Could not verify

- Segment 33: “an early-stage investor in Bitcoin and technology companies” can mean bitcoin itself and technology companies, or Bitcoin companies and technology companies. 「ビットコインやテクノロジー企業への」 follows the former reading; the supplied text does not settle which was intended.
