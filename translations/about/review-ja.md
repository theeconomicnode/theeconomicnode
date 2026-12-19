# Translation review: /ja/about/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `b50ec75fbce7e7bcbb9836b6c8a39c6369db3595054f4132b655e772aae21298`; 8396 tokens in, 4885 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear what the ledger does not show and that AI systems write most of the research code, not merely run it. Two ambiguous references in the English also need author confirmation.

## Findings

- **F1** (major, segment 9): 「中央の権威」 can be read as centralized prestige or recognized expertise. Here, “a central authority” means a body that administers the monetary system.  
  Proposed fix: 通常は中央の管理主体に依拠しています。
- **F2** (major, segment 10): 「人やその理由」 leaves it unclear whose reasons the record does not show. The English specifically distinguishes what the ledger records from who transacted and why.  
  Proposed fix: 記録に示されるのはコイン、金額、手数料、タイミングであり、取引した人が誰か、なぜ取引したのかは示されません。
- **F3** (major, segment 14): 「コード……の大部分は AI システムが行い」 does not clearly say that AI systems write most of the code; 「行う」 can be read as referring to running it.  
  Proposed fix: <b>AI 主導、人間が承認</b><span>分析、コードの作成、原稿の下書き、レビューの大部分は AI システムが担い、人間の編集者が問いを選び、公開物を一つひとつ承認します。</span>
- **F4** (major, segment 19): 「私たちが何ではないか」 is an unnatural interrogative that obscures the heading's function: introducing activities and services that the project does not provide.  
  Proposed fix: 私たちの活動に含まれないもの
- **F5** (major, segment 24): 「コード」 in the list of work done by AI systems leaves code writing and code execution indistinguishable. The English includes writing the code among the work predominantly done by AI systems.  
  Proposed fix: 研究作業の大部分（分析、コードの作成、原稿の下書き、再現、レビュー）は AI システムが行い

## Could not verify

- Segment 27: “how to verify one” does not explicitly identify what is verified. The translation chooses the timestamp; the English could also refer to the timestamped protocol or its proof.
- Segment 33: “an early-stage investor in Bitcoin and technology companies” could mean investment in Bitcoin itself and in technology companies, or investment in Bitcoin companies and technology companies. The Japanese most naturally reads as the former.
