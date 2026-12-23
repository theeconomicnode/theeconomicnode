# Translation review: /ja/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `22313229a5e25ba81e83c2bf9a91c58407f15e2a66343e303a4a65f975d9e982`; 15714 tokens in, 6546 out; about $0.10.

## Verdict

Only after the fixes below. The Japanese changes who is said to run the project, when client disclosures are made, what control funders have, and how strongly the project characterizes its evidence. It also omits the first-use explanation of what a bitcoin coin is.

## Findings

- **F1** (critical, segment 5): 「一人の創設者です」 identifies the operator as a founder but does not clearly say that exactly one person runs the project. The count in “One person, the founder” applies to the people running it.  
  Proposed fix: 運営しているのは、創設者一人です。
- **F2** (major, segment 6): 「その重みはご自身で判断してください」 tells readers to make a judgment. “You can weigh that yourself” leaves it up to readers how much weight to give the disclosure.  
  Proposed fix: この点をどの程度重視するかは、ご自身で判断できます。
- **F3** (major, segment 7): 「売りつけようとしていますか」 implies pushing an unwanted sale. The English asks whether the project is trying to sell bitcoin at all, not merely whether it uses pushy sales tactics.  
  Proposed fix: <b>読者にビットコインを売ろうとしているのですか。</b>
- **F4** (major, segment 16): 「別の第二の開発元」 obscures the relationship between the developers. The point is that the reviewing AI comes from a developer separate from the one that supplies the AI used in the research.  
  Proposed fix: 研究をレビューする AI システムは、調査に使う AI システムとは別の開発元のものです。
- **F5** (major, segment 18): 「オンチェーン（ブロックチェーン上の記録）の研究を十年を超えて続けてきた」 says the founder has continuously studied the records themselves for over ten years. The English gives the length of the founder’s on-chain research experience without asserting that it was uninterrupted.  
  Proposed fix: オンチェーン（ブロックチェーン上）のデータを用いた研究で十年を超える経験があり
- **F6** (critical, segment 19): 「契約の前に」 makes the disclosure deadline depend on a contract. “Before an engagement” applies to the client assignment itself, whether or not there is a formal contract.  
  Proposed fix: 研究に関係する利害は、その研究のページで読者に開示し、クライアントには案件を引き受ける前に開示します。
- **F7** (critical, segment 20): 「方法、知見、公開を左右することは一切ありません」 can be read as ruling out any influence on those matters. The English rules out control, while expressly allowing funders and clients to propose questions or fund an investigation.  
  Proposed fix: 資金提供者やクライアントは問いを提案したり調査に資金を提供したりできますが、方法、知見、公開について決定を下すことはありません。
- **F8** (major, segment 21): 「公開している指標を一回限りで抽出」 can read as selecting whole indicators. The offer is to provide one-off extracts from the published measures for an organization’s own use.  
  Proposed fix: 組織が自ら利用するために、公開済みの指標データの一部を抽出し、単発で提供することもあります。
- **F9** (major, segment 35): 「その記録は、自己申告ではなく観察に基づいています」 makes the public record sound like a compilation based on observations. The English contrasts directly observable transaction records with self-reported data.  
  Proposed fix: トランザクションは自己申告に頼らず、その公開記録から直接観察できます。
- **F10** (major, segment 35): The first occurrence of 「コイン」 has no required gloss. A general reader may take it to mean whole bitcoins rather than separate pieces of bitcoin of any size.  
  Proposed fix: コイン（量を問わず、個別に記録されるビットコインのまとまり）
- **F11** (critical, segment 39): 「証拠が立証すること」 turns what the Bitcoin evidence establishes into what it proves, adding a proof claim the English does not make.  
  Proposed fix: ビットコインから得られた証拠に基づいて言えること

## Could not verify

- Segment 18: “early-stage investor in Bitcoin and technology companies” can group Bitcoin itself with technology companies as separate investments, or refer to Bitcoin companies and technology companies. The supplied text does not settle the grouping.
- Segment 24: “verify one” does not explicitly name what is verified. The Japanese assumes it means a timestamp.
