# Translation review: /ja/terms/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `da4e67d03f4432262a877bafbb21c04f99790d30e7510aacbff6e990e070f811`; 12427 tokens in, 3209 out; about $0.03.

## Verdict

Only after the fixes below. The Japanese narrows the scope of the terms in the title and of the financial-advice disclaimer in the summary. It also makes some of the attribution, branding and correction terms less clear than the English.

## Findings

- **F1** (major, segment 1): 「サイトの利用規約」 adds 「サイトの」, making the standalone title sound as if the terms cover only the website. They also cover research reuse, email updates and the YouTube publishing app.  
  Proposed fix: 利用規約
- **F2** (major, segment 2): 「YouTube公開アプリ」 does not clearly say that the app is used to publish videos to YouTube. In the standalone description it can be read as an app released by YouTube.  
  Proposed fix: The Economic Nodeのウェブサイト、研究、メールでのお知らせ、YouTubeへの動画投稿用アプリの利用規約です。
- **F3** (major, segment 5): 「当サイトのクレジットを示せば」 makes the website, rather than The Economic Node, the party to credit and does not clearly tell readers how to satisfy the reuse condition.  
  Proposed fix: 文章とチャートは、出典としてThe Economic Nodeを明記すれば再利用できます。データの再利用には、許可を求める必要はありません。
- **F4** (critical, segment 5): 「ここに書かれていること」 limits the financial-advice disclaimer to written material. “Nothing here” also covers non-text material such as charts and data.  
  Proposed fix: ここで提供する内容はいずれも、金融上の助言ではありません。
- **F5** (major, segment 8): 「それぞれが何を求めるか、どうクレジットを示すか」 leaves the requirements and the party to credit implicit. The English says the page explains what each license requires and how to credit The Economic Node.  
  Proposed fix: 各ライセンスの要件と、The Economic Nodeを出典として示す方法は、<a href="/licence/">ライセンスのページ</a>で説明しています。
- **F6** (major, segment 8): 「当サイトの名前とデザインは、…使うことをライセンスしていません」 narrows “our name and design” to the website's and makes the name and design the grammatical agents granting the license.  
  Proposed fix: The Economic Nodeの名称とデザインを、ご自身のブランドとして使用することは許諾していません。
- **F7** (major, segment 10): 「公開した内容に誤りがあれば」 adds an if-then commitment to correct published material whenever it contains an error. The English describes how corrections are made public, not what triggers them.  
  Proposed fix: 公開済みの研究の訂正は、新しい版を公開する形で行います。
- **F8** (major, segment 10): 「判断は、ご自身のものです」 reads like a statement of ownership. The English says the decision rests with the reader.  
  Proposed fix: 当プロジェクトの研究を利用する場合も、判断を下すのはご自身です。
- **F9** (major, segment 15): 「YouTube公開アプリ」 drops “Our” and leaves it unclear whether the heading refers to the project's app for posting videos or an app released by YouTube.  
  Proposed fix: 当プロジェクトのYouTube動画投稿用アプリ
- **F10** (major, segment 18): 「それらを管理していません」 can refer to the links themselves. The English disclaimer concerns the external sites the links lead to.  
  Proposed fix: 他のサイトへのリンクは参考として掲載していますが、リンク先のサイトは当プロジェクトの管理下にはありません。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [5] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fixes below. The two reuse permissions should state plainly who must be credited and when no permission is needed.

- **F11** (major, segment 5): 「当サイトのクレジットを示せば」 can read as displaying the site's own credits rather than crediting The Economic Node as the source of the reused text and charts.  
  Proposed fix: 当サイトの文章とチャートは、出典としてThe Economic Nodeを明記すれば再利用できます。
- **F12** (major, segment 5): 「データは断りなく再利用できます」 leaves ownership implicit and can be read as waiving advance notice rather than explicitly saying readers need not ask permission to reuse the site's data.  
  Proposed fix: 当サイトのデータは、許可を求めずに再利用できます。
