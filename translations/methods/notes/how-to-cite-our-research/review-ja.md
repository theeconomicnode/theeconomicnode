# Translation review: /ja/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7df13ce98a0f29b241d419ca54f391ccc74559c9955dac0802fc41d70472ffa2`; 17300 tokens in, 5619 out; about $0.09.

## Verdict

Only after the fixes below. The Japanese should distinguish direct quotation from citing a source, correctly identify what each part of the citation key refers to, and describe the rounding finding as an observed pattern rather than a rounding operation.

## Findings

- **F1** (major, segment 1): 「どのように引用すればよいですか？」 collapses “quote or cite” into one action. The title no longer explicitly covers both quoting material directly and citing the study as a source.  
  Proposed fix: 私たちの研究から直接引用したり、研究を出典として示したりするには、どうすればよいですか？
- **F2** (major, segment 4): 「どのように引用すればよいですか？」 drops the distinction between direct quotation and citing the study as a source.  
  Proposed fix: 私たちの研究から直接引用したり、研究を出典として示したりするには、どうすればよいですか？
- **F3** (major, segment 5): 「報告書、レポート」 reads as two general terms for reports and loses the explicit reference to a school assignment in “a school paper.”  
  Proposed fix: 記事、報告書、学校の課題レポート、投稿などで
- **F4** (major, segment 9): 「同じバージョン、同じ数字、同じ但し書きで見つけられる」 makes the version, numbers and qualifications sound like means of finding the study rather than details readers will find unchanged. 「を例に」 also omits that the same example is used throughout the note.  
  Proposed fix: 私たちの研究を踏まえた論文、記事、投稿、報告書を書いていますか。どの研究にも、研究全体、そのデータ、番号付きの各知見について、そのままコピーできる引用表記が付いています。読者はその引用表記をたどれば、あなたが読んだものと同じバージョンを見つけ、同じ数字と但し書きを確認できます。このノートでは、研究 <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [ビットコイン建ての価格はあるのでしょうか、それともすべてドル建てなのでしょうか] を一貫して例に使い、引用表記の使い方を示します。
- **F5** (critical, segment 19): 「1 と v14 はバージョン 1.4 を表す」 assigns both parts of the key to the version. The first part is the study number; only v14 identifies version 1.4.  
  Proposed fix: キーには研究番号とバージョンが含まれます。この例では、1 が研究番号、v14 がバージョン 1.4 を表します。そのため、後のバージョンでは別のキーになり、古い引用が知らないうちに新しい数字を指すことはありません。
- **F6** (critical, segment 25): 「ビットコインの端数丸めの減少」 sounds like a decline in the practice of rounding off fractions. The finding is that amounts were less often round when expressed in bitcoin, not that someone performed fewer rounding operations.  
  Proposed fix: その研究では、ビットコイン建てで切りのよい金額の割合が低下したことが、番号付きの知見の一つです。この知見には<a href="/research/does-anyone-price-in-bitcoin/#finding-F2">専用のリンク</a>があります。
- **F7** (major, segment 32): 「正確なバージョン用」 can imply a correct version rather than a particular version. 「継続中の作業」 suggests unfinished work, which changes when readers are told to use the all-versions DOI: it is for referring to the study across versions, not for indicating that work is still in progress.  
  Proposed fix: 一つはその特定のバージョンを指し、もう一つは常に最新版に行き着く「全バージョン」用です。主張が特定の数字に左右されるとき（ほとんどの場合そうです）は、バージョン DOI を引用してください。全バージョン DOI は、特定のバージョンではなく、複数のバージョンを通じて一つの研究として言及するときに限り使ってください。
- **F8** (major, segment 33): 「データのダウンロード」 reads as the act of downloading, but the sentence is listing archived materials.  
  Proposed fix: ダウンロード用のデータ
- **F9** (major, segment 35): 「10,000 sats」 is the first appearance of the unit on the page, but it lacks the required gloss. A reader unfamiliar with Bitcoin cannot place the unit used in either comparison.  
  Proposed fix: 10,000 sats（sats は sat の複数形で、sat はビットコインの一億分の一に当たる単位です）
- **F10** (major, segment 37): 「お釣りや、同じトランザクションにまとめられた送金も含まれます」 can be read as counting transfers themselves, obscuring the distinction this paragraph is meant to teach. The glossary spelling is also 「おつり」.  
  Proposed fix: 私たちの指標が数えているのはトランザクションの出力です。おつりの出力や、同じトランザクションにまとめられた送金に対応する出力も含めて数えています。
- **F11** (major, segment 55): The bracketed title 「私たちの研究は、どのように引用すればよいですか？」 repeats the loss of the distinction between directly quoting and citing. The English title should remain unchanged.  
  Proposed fix: The Economic Node (2026). How do you quote or cite one of our studies? [私たちの研究から直接引用したり、研究を出典として示したりするには、どうすればよいですか？]. ガイド. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The linked study page was not supplied, so the exact wording displayed for “Cite this study” and any localized label for the “does not show” line could not be checked.
- The BibTeX examples and the Python snippet and output referred to in the prose were not included in the supplied segments.

## Minimal-diff review, 2026-12-28

Segments [19, 25] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 25 specifies a measure that the English does not name.

- **F12** (critical, segment 25): 「ビットコインで切りのよい金額の割合の低下」 says that the proportion of round amounts declined. The English says only “the decline in bitcoin rounding”; it does not specify a proportion.  
  Proposed fix: Replace 「ビットコインで切りのよい金額の割合の低下」 with 「ビットコイン建てで切りのよい金額が見られる傾向が弱まったこと」.

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 19 misidentifies what the two parts of the citation key refer to.

- **F13** (critical, segment 19): 「1とv16がバージョン1.6を表します」 says both parts denote version 1.6. In the English, 1 is the study number and only v16 denotes version 1.6.  
  Proposed fix: Replace 「（1とv16がバージョン1.6を表します）」 with 「（1は研究番号を、v16はバージョン1.6を表します）」.

## Minimal-diff review, 2026-12-31

Segments [19, 25] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 19 must distinguish the study number from the version marker.

- **F14** (critical, segment 19): 「1とv16がバージョン1.6を表します」 says both parts denote version 1.6. In the English, 1 is the study number and v16 denotes version 1.6.  
  Proposed fix: キーには、研究番号（この例では1）と、バージョンを示す部分（バージョン1.6の場合はv16）が含まれるため
