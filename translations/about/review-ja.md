# Translation review: /ja/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f6f89ddceca241d738904fd24951492eece9a50104b367f8e676745a876e8084`; 8395 tokens in, 3715 out; about $0.03.

## Verdict

Only after the fixes below. The translation misplaces the distinction between observed and self-reported data, and changes how the page describes what the project is, who controls its research, and what work it takes on for clients.

## Findings

- **F1** (major, segment 10): In 「ビットコインは、…一つで、自己申告ではなく観察によるものです」, the second predicate reads as a description of Bitcoin itself. The English distinguishes observed transaction data from self-reported data.  
  Proposed fix: そのためビットコインは、確認済みのすべてのトランザクションが、標本ではなく完全な公開記録に載っている数少ない貨幣システムの一つです。その記録のデータは、自己申告ではなく観察に基づいています。
- **F2** (major, segment 19): 「私たちが目指さないもの」 means what the project does not aspire to. The English heading states what the project is not and introduces categorical exclusions, not goals.  
  Proposed fix: 私たちの活動に含まれないこと
- **F3** (major, segment 35): 「資金提供者やクライアントの意向で決まることは一切ありません」 says decisions are not based on funders’ or clients’ wishes. The English makes a distinct governance commitment: funders and clients do not control methods, findings or publication.  
  Proposed fix: 資金提供者やクライアントは問いを提案したり調査に資金を提供したりできますが、方法、知見、公開を左右する権限は一切ありません。
- **F4** (major, segment 36): 「委託研究」 recasts commissioned investigations as commissioned research, blurring the distinction the paragraph draws between client engagements and the independent public research program.  
  Proposed fix: 委託調査

## Could not verify

- Segment 27: The English does not explicitly identify what “one” refers to in “verify one.” The translation takes it to mean a timestamp.
- Segment 33: “Bitcoin and technology companies” can mean bitcoin itself plus technology companies, or Bitcoin companies plus technology companies. The translation takes the former reading; the supplied text does not establish which was intended.
