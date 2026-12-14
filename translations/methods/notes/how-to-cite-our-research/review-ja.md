# Translation review: /ja/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-14; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `322bb064976db00c431826854f79c04af37396c426fddbc98999dbc978539a14`; 8100 tokens in, 4916 out; about $0.03.

## Verdict

Only after the fixes below. The translation repeatedly calls ready-made bibliographic references quoted passages, and several passages change how readers may understand the study’s methods, finding statuses, or measurements.

## Findings

- **F1** (major, segment 2): 「引用文」 means a quoted passage, not a ready-made bibliographic reference. 「番号付きの知見」 also leaves out the explicit option to cite one numbered finding on its own.  
  Proposed fix: ビットコインの研究について書くなら。研究そのもの、そのデータ、または番号付きの知見を一つだけ引用する方法を、すぐ使える引用表記、BibTeX・RIS ファイル、知見へのリンクとともに紹介します。
- **F2** (major, segment 5): 「そのままコピーできる引用文」 describes copyable excerpts rather than ready-to-copy references for the study, its data, and each finding.  
  Proposed fix: 各研究には、研究全体、そのデータ、番号付きの各知見について、そのままコピーできる引用表記が用意されています。
- **F3** (major, segment 9): 「生成する引用文」 suggests that the version appears in a generated excerpt. The English says that every generated bibliographic reference identifies the version.  
  Proposed fix: そのため、私たちが生成する引用表記にはすべてバージョンが記されています。ご自身で引用する場合にも、バージョンを明記してください。
- **F4** (major, segment 11): 「すぐ使える引用文」 makes the heading sound as though each study page supplies excerpts to quote, rather than references ready to copy.  
  Proposed fix: 各研究ページにある、すぐ使える引用表記
- **F5** (major, segment 12): 「三つのスタイル…の引用文」 identifies what the section and copy button provide as quoted text, rather than the same bibliographic reference in three styles.  
  Proposed fix: 記事の後にある折りたたまれた <b>Cite this study</b>［この研究を引用する］の節には、三つのスタイル（簡易形式、APA、Chicago）の引用表記、それをコピーするボタン、そして二つのファイルがあります。
- **F6** (critical, segment 16): 「バージョン1.0なら 1 と v10」 makes both parts of the key sound as though they are determined by the version. The first 1 identifies study #1; only v10 identifies version 1.0.  
  Proposed fix: キーには研究番号とバージョンが含まれます。この例では、1 が研究番号、v10 がバージョン1.0 を表します。後のバージョンには別のキーが付くので、古い参照がいつの間にか新しい数字を指すことはありません。
- **F7** (critical, segment 23): 「検定」 and 「検定済みの結果」 imply formal statistical hypothesis testing. The English defines confirmatory findings by testing against a prediction and decision rules set before the test, without specifying that kind of test.  
  Proposed fix: 引用するときはラベルが重要です。<b>確認的</b>な知見は、確認のための検証を行う前に定めた予測と判定ルールに照らして検証したものです。関連データを調べる前に検証の手順を設計したかどうかは、別に記載しています。<b>探索的</b>な知見は、事前の確認設計なしに気づいたり調べたりしたものです。<b>解釈的</b>な知見は、結果が何を意味するかについての私たちの読み取りです。解釈を検証した結果であるかのように引用することは、慎重な研究が誤って引用される最もよくあるパターンです。
- **F8** (critical, segment 24): 「知見が当てはまる条件が限定されたり」 narrows “qualifies the finding” to restricting the conditions under which it applies. A later study can also qualify a finding by adding a caveat without narrowing those conditions.  
  Proposed fix: 状態は現在の評価であり、後続研究でその知見が再現されたり、その知見に留保が付いたり、その知見に反する結果が得られたりすると変わります。
- **F9** (major, segment 25): 「すぐ使える引用文」 blurs the distinction between two separate things in the facts file: the verbatim wording of the finding and the ready-made reference for citing it.  
  Proposed fix: ラベル、状態、リンク、すぐ使える引用表記とともに
- **F10** (major, segment 29): 「正確なバージョン用」 can suggest the correct version rather than one specific version. 「継続中の仕事として」 can suggest that the all-versions DOI is for unfinished work, rather than for referring to the study as a whole across versions.  
  Proposed fix: 登録されると、研究には二つの DOI が付きます。一つは特定のバージョンを指し、もう一つは常に最新版を指す「全バージョン」用の DOI です。議論が特定の数字に依拠する場合（ほとんど常にそうです）は、そのバージョンの DOI を引用してください。「全バージョン」の DOI は、特定の版ではなく、版を重ねていく研究全体を指す場合にだけ使ってください。
- **F11** (major, segment 30): 「引用文にある」 places the stable web address in a quotation rather than in the bibliographic reference.  
  Proposed fix: それまでは、引用表記に記載されたバージョン付きのウェブアドレスが安定した参照先です。
- **F12** (critical, segment 32): 「ドル建てで切りのよい金額」 can be read as saying that the outputs were denominated in dollars. The finding compares how often amounts are round when expressed in dollars with how often they are multiples of the stated sats increments; it does not establish the currency in which prices were set.  
  Proposed fix: 研究#1では、少額の出力（アウトプット）のうち、ドルに換算すると切りのよい金額になるものの割合は、10,000 sats の倍数に当たるものの割合より高いものの、1,000 sats の倍数に当たるものの割合を上回ってはいません。
- **F13** (critical, segment 33): 「プロトコルに照らして検定し」 claims formal statistical hypothesis testing, whereas “tested against protocols fixed in advance” does not specify that narrower method.  
  Proposed fix: 私たちの研究は、事前に固定したプロトコルに照らして検証し、データとコードとともに公開し、研究の主張を疑い、弱点を探すレビューで点検しています。

## Could not verify

- The BibTeX entries introduced in segments 15 and 19, and the five-line Python example and its output introduced in segments 25 and 26, were not supplied.
