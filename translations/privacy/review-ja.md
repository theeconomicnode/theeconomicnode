# Translation review: /ja/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ec40cc2f434e616fa6118976c2637da89c2e0c32677c92c8e0f7e0cefac1cf75`; 14726 tokens in, 4484 out; about $0.04.

## Verdict

Only after the fixes below. The translation changes the scope of several privacy disclosures and does not clearly identify The Economic Node’s own YouTube publishing app in the standalone description and section heading.

## Findings

- **F1** (major, segment 2): 「それを処理する事業者」 limits “who processes it” to business operators. The bare 「YouTubeアプリ」 also drops “our” and can be read as referring to YouTube’s own app when the description appears on its own.  
  Proposed fix: The Economic Nodeが読者、購読者、連絡をくださった方について収集する情報（ごくわずかです）、その情報を誰が処理するか、そして当プロジェクトのYouTube投稿用アプリがGoogleのデータをどう使うかを説明します。
- **F2** (critical, segment 4): 「その目的にだけ使います」 makes a blanket promise about how the information is used. “And only for that” limits the purpose for which the information is shared, not all uses of it.  
  Proposed fix: これらの情報は、サイトの運営と当サイトからのメール配信のためにのみ、それらを担うサービスと共有します。
- **F3** (major, segment 9): 「見るのは合計だけです」 leaves unclear who sees only totals after the preceding sentences describe what the counting service records. The English makes that assurance specifically about what The Economic Node sees.  
  Proposed fix: Cookieは設定されません。購読した場合でも、予想がメールアドレスにひも付けられることはありません。当サイトが確認するのは集計結果だけです。
- **F4** (major, segment 10): 「翻訳がない場合」 says the fallback applies when no translation exists. “Where there is none” refers specifically to the absence of The Economic Node’s reviewed translation.  
  Proposed fix: ブラウザの言語が当サイトの翻訳先の言語である場合、英語のページに、当サイトのレビュー済み翻訳があればその翻訳を、なければGoogleによる機械翻訳を案内する短い表示が出ることがあります。
- **F5** (major, segment 14): 「どのページから購読されたか」 omits “of our pages,” leaving it unclear whether signup records include specific pages on other sites as well as the referring site’s name.  
  Proposed fix: 登録の際には、どの経路から読者が来るかを把握するため、当サイトのどのページから購読したかを記録し、別のサイトや当サイトの投稿から来た場合は、そのサイトの名前も記録します。
- **F6** (critical, segment 20): 「個人」 drops the qualification in “private individuals,” broadening the non-identification promise to all individuals. 「非公開の企業」 can also sound as if the company itself is undisclosed, rather than identifying the counterpart to 「上場企業」 in the next sentence.  
  Proposed fix: 私人や非上場企業を特定することはなく、誰のものであっても、未公開のアドレスを特定することはありません。
- **F7** (major, segment 21): 「YouTube公開アプリ」 can be read as an app made public by or on YouTube. “Our YouTube publishing app” identifies the project’s own app and says that it is used to publish to YouTube.  
  Proposed fix: 当プロジェクトのYouTube投稿用アプリ
- **F8** (major, segment 25): 「限定的な使用の要件」 reads as a generic description and obscures “Limited Use” as the name of a specific set of requirements in Google’s policy.  
  Proposed fix: 「Limited Use（制限付き使用）」の要件

## Could not verify

Nothing listed.
