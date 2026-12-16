# Translation review: /ja/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `e186d3d2f55ce013ef81c1f93111b8c3791b4b48edda14bb7b88853b73a26347`; 6765 tokens in, 6587 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the limits on what the evidence supports, who performs the reviews, the timing of disclosures, and the strict experience threshold.

## Findings

- **F1** (critical, segment 7): 「私たちがそう言えるようになる前に」 makes 「そう」 point back to the preceding suggestion. The English identifies a separate category: claims that cannot be made without evidence from other monetary systems.  
  Proposed fix: そして、他の通貨システムからの証拠がなければ主張できないことです。
- **F2** (major, segment 9): 「貨幣を通じて協調する」 makes money the means of coordination. In the English, the handling of money is itself what people coordinate without anyone in charge.  
  Proposed fix: 2009年以来、ビットコインによって、世界中の人々が、全体を取り仕切る者なしに、互いに協調して貨幣を扱えるようになりました。
- **F3** (major, segment 10): 「貨幣を組織する」 does not communicate what people do with money; it reads as if they were organizing the currency itself rather than arranging how they manage it.  
  Proposed fix: 中央の管理主体がルールを定めない状況で、人々がどのようにお金を貯め、使い、管理するのか、そしてそれが貨幣そのものについて何を示すのかを観察できる、まれな機会です。
- **F4** (critical, segment 17): 「検証可能」 strengthens 'inspectable': it says the process can be verified, whereas the English says it is designed so others can examine it.  
  Proposed fix: このプロセスは、外部の人がその内容を点検できるように設計されています。
- **F5** (major, segment 19): 「私たちではないもの」 reads as 'things that are not us,' rather than introducing the activities and services the project does not provide.  
  Proposed fix: 私たちが行わないこと
- **F6** (critical, segment 24): 「別の独立した開発元の AI システムも加わります」 adds both an assertion of independence and the implication that those systems merely join other reviewers. The English says that reviews are performed by AI systems from a second, separate developer, without specifying who else reviews.  
  Proposed fix: レビューは、別の開発元の AI システムが担当します。
- **F7** (major, segment 24): 「使用したモデルが正確に記載されています」 stresses the accuracy of the reporting without making clear that the materials identify exactly which models were used.  
  Proposed fix: 各研究の研究資料には、使用したモデルの名称を一つずつ明記しています。
- **F8** (major, segment 25): 「私たちを確認する方法」 can be read as how to verify the team's identity. The section is about checking the project's claims about how it works.  
  Proposed fix: 私たちの研究の進め方を確かめるには
- **F9** (critical, segment 27): 「その証明がいつかを示します」 leaves unclear what event the proof dates. It is the application of the Bitcoin timestamp, not the creation of the proof or the confirming run.  
  Proposed fix: ビットコイン上でもタイムスタンプを付けた場合は、その証明でタイムスタンプを付けた時点が分かります。
- **F10** (major, segment 29): The heading 「ヌルの結果」 omits the glossary's 「効果なし」, leaving the standalone result label open to being read as missing or invalid data rather than a null result.  
  Proposed fix: <b>ヌル（効果なし）の結果も公開します。</b>
- **F11** (major, segment 30): 「ファイルが本当に私たちのものか」 asks whether the file belongs to the project. The English asks whether the file came from the project.  
  Proposed fix: 誰でも<a href="/verify/">ファイルが本当に私たちから提供されたものかを確認</a>できます。
- **F12** (critical, segment 33): 「十年以上」 includes exactly ten years. 'More than ten years' excludes it.  
  Proposed fix: オンチェーン研究で十年を超える経験があり
- **F13** (critical, segment 34): 「業務の依頼を受ける前」 can mean before a request is even received. The English ties disclosure to the engagement, not to receipt of the request.  
  Proposed fix: 研究に関係する利害は、その研究のページで読者に開示し、クライアントには業務を開始する前に開示します。
- **F14** (major, segment 35): 「金融、取引所、カストディ、分析の製品」 can make the no-sales policy sound limited to manufactured or software products, leaving out financial products and services covered by the English.  
  Proposed fix: The Economic Node は、調査対象としている金融・取引所・カストディ・分析分野の商品やサービスを販売しません。
- **F15** (major, segment 36): 「その指標」 can refer to the client organisation's measures. The English says that the organisation receives a custom extract or feed of The Economic Node's measures for its own use.  
  Proposed fix: また、組織が自ら利用できるよう、The Economic Node の指標データを要望に応じて一度だけ抽出したり、継続的に保守し、文書化したデータフィードとして提供したりすることもできます。

## Could not verify

- Segment 10: The linked note's formal title is not supplied. The English anchor reads as a description, so it is not clear whether the glossary rule for citing the project's own page titles applies here.
- Segment 27: The English 'verify one' does not unambiguously identify what is verified: the timestamp, its proof, or the protocol.
