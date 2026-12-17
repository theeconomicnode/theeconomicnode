# Translation review: /ja/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `4593e8e52de825e10941c32615018f9dc3b9ef68a34c0c07201b0784f1a5b171`; 8371 tokens in, 5788 out; about $0.04.

## Verdict

Only after the fixes below. The Japanese needs to preserve what readers can verify, distinguish what the project is not from what it does not do, and match the English commitments on disclosure timing and editorial independence.

## Findings

- **F1** (major, segment 10): 「中央の権威がルールを定めないとき」 can read as a situation in which an existing central authority refrains from setting the rules. The English describes a system in which no central authority sets them.  
  Proposed fix: 「中央の権威がルールを定めないとき」を「ルールを定める中央機関がない状況で」に変更します。
- **F2** (major, segment 15): 「確認できる方法」 can mean methods for checking something rather than methods that can themselves be checked. 「検証は…固定され」 also obscures that the tests themselves are fixed before the confirming run.  
  Proposed fix: <b>検証可能な方法</b><span>テストの内容は確認のための実行前に固定し、その後、別の AI レビュアーが批判的に検討します。</span>
- **F3** (major, segment 19): 「私たちが行わないこと」 introduces activities the project does not undertake. “What we are not” instead distinguishes the research from market signals, conventional on-chain analytics, and investment advice.  
  Proposed fix: 私たちの研究と区別すべきもの
- **F4** (major, segment 27): 「実行前に固定された検証」 refers to verification in general rather than to the specific tests fixed before the run.  
  Proposed fix: <b>実行前に固定したテスト</b>
- **F5** (major, segment 27): 「検証方法」 leaves the object of verification unstated. In context, “verify one” refers to verifying an individual protocol timestamp, not to checking the study in general.  
  Proposed fix: 個々のタイムスタンプの検証方法は、<a href="/methods/">私たちの方法</a>で説明しています。
- **F6** (critical, segment 34): 「業務を引き受ける前」 specifically promises disclosure before accepting an assignment. “Before an engagement” does not specify acceptance as the cutoff.  
  Proposed fix: 研究に関連する利害関係は、その研究のページで読者に開示し、業務に先立ってクライアントにも開示します。
- **F7** (critical, segment 35): 「決定権を持つことは決してありません」 rules out formal decision-making authority, but it does not rule out funders or clients controlling methods, findings, or publication in practice. The English rules out control itself.  
  Proposed fix: 資金提供者やクライアントは問いを提案したり調査に資金を提供したりできますが、方法、知見、公開が資金提供者やクライアントの意向で決まることは一切ありません。
- **F8** (major, segment 36): 「指標の特注データ」 does not make clear that the offer is a tailored selection of data from the project's own measures, rather than bespoke measures. 「維持・文書化されたフィード」 also obscures the distinction between a one-off extract and a feed that is kept up over time.  
  Proposed fix: また、組織が自ら利用できるよう、The Economic Node の指標データから要望に応じた範囲を選び、一回限りの抽出データ、または継続的に維持管理され、文書化されたデータフィードとして用意することもできます。

## Could not verify

- Segment 33: “an early-stage investor in Bitcoin and technology companies” can refer to investing in bitcoin itself and in technology companies, or to investing in Bitcoin companies and technology companies. The Japanese takes the first reading; the supplied text does not establish which was intended.
