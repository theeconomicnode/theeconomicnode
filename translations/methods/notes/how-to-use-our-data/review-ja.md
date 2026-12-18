# Translation review: /ja/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e7ddde1943e3a2279950c977d82aace3817de801800a214381cbe3559f6cada2`; 8926 tokens in, 4077 out; about $0.03.

## Verdict

Only after the fixes below. The Japanese should make clear that readers can investigate their own questions, avoid adding specificity to the study’s decision rules, and state explicitly which payments the table cannot observe.

## Findings

- **F1** (major, segment 2): 「自分の問いを試せます」 sounds like testing the question itself. The English invites readers to use the data to investigate a question they come up with.  
  Proposed fix: 自分で立てた問いの答えをデータから探せます。
- **F2** (major, segment 5): 「自分の問いを試してみたい」 repeats the ambiguity in segment 2: the question is what the reader investigates, not what they test.  
  Proposed fix: 研究の基になった数字を自分で見たり、自分で立てた問いの答えをデータから探したりしてみたいと思いませんか。
- **F3** (major, segment 36): 「研究の検定」 implies formal statistical tests. The English says only that the study’s tests were fixed before the confirming run.  
  Proposed fix: 研究で行うテストの内容は、確認のための分析を実行する前に固定されていました。
- **F4** (major, segment 36): 「ドル換算で切りのよい出力の割合が初めて比較対象を上回る年」 specifies the measure used by the decision rule. The English says only “the year in which dollars first lead” and leaves the rule’s details to the protocol.  
  Proposed fix: ドル側が初めて優勢になる年を判定するルールなど、研究自体の判定ルールはそのプロトコルにあります。
- **F5** (critical, segment 37): 「Lightning やカストディアルの支払いは見えません」 can be read as saying the table cannot observe Lightning at all. The English limitation concerns payments: those made over Lightning and those made through custodial services.  
  Proposed fix: Lightning での支払いや、カストディアルサービスを介した支払いは、このテーブルでは把握できません。

## Could not verify

- The code examples are not included in the supplied segments, so their preservation could not be checked.
- The study protocol is not supplied, so the specific measure added to the decision-rule description in segment 36 could not be verified.
- The Japanese study page is not supplied, so the cross-reference 「示していないこと」 could not be checked against its actual section heading.
