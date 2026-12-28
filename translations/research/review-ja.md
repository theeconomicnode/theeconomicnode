# Translation review: /ja/research/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `a197400798bb3a914d81b5a696de1fced3f0dd8a09a5ae587d83ab4f25b2e0b2`; 12682 tokens in, 4554 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish completed testing from a promise to test, explain what makes data held out, and state clearly which requirements apply to methods notes.

## Findings

- **F1** (major, segment 2): 「トランザクションコスト」 is an unexplained technical compound in a standalone description. A general reader may not recognize it as the costs of making Bitcoin transactions.  
  Proposed fix: ビットコインの貨幣としての構造、経済的な振る舞い、トランザクション（取引）にかかる費用、使われ方の変化を扱う実証研究を、知見・データ・コードとともにご覧いただけます。
- **F2** (major, segment 4): 「期待より小さかった結果」 suggests specifically that an effect or numerical result was smaller than expected. The English more broadly includes cases where the study found less than expected.  
  Proposed fix: 新しい順に並べています。何も見つからなかった場合や、得られた結果が予想を下回った場合も掲載しています。
- **F3** (major, segment 6): 「現在の版が記され」 can mean that the page merely identifies the current version. The English says the current version itself is on the study page.  
  Proposed fix: 各研究のページには最新版を掲載しており、訂正は下に一覧で示しています。
- **F4** (critical, segment 8): 「検証します」 describes a general practice or a future step. The English says the published findings have already been tested against a protocol fixed before the run.  
  Proposed fix: 実行前に固定したプロトコルに照らして検証した、独自の実証的な知見です。
- **F5** (critical, segment 19): 「取っておいたデータ」 could include data that were explored and then saved. The distinction is whether the data had already been explored or had been kept out of that exploration.  
  Proposed fix: <b>問いと短い答え。</b>結果の種類も示します。これにより、検証にすでに探索したデータを使ったのか、探索には使わずに取っておいたデータを使ったのかが分かります。
- **F6** (major, segment 21): 「ビットコインのタイムスタンプ」 can be read as a timestamp belonging to Bitcoin itself. The English refers to a timestamp made using Bitcoin as evidence of when the study’s tests and rules were fixed.  
  Proposed fix: ビットコインを使って実行前に付けたタイムスタンプがあればそれを、なければ私たちの内部記録を証拠として示し、どちらを用いたかを各研究に明記します。
- **F7** (major, segment 26): 「この一覧の対象外」 can mean that methods notes are excluded from the listing. The English says they do not have to meet the requirements in the checklist.  
  Proposed fix: 方法ノートには、ここに挙げた要件は適用しません。
- **F8** (critical, segment 26): 「そのノート自体に記載がある場合」 can mean that the protocol, data or code must be written out in the note. The English condition is that the note itself say that it includes those materials.  
  Proposed fix: プロトコル、データ、コードを含めるのは、その旨を方法ノート自体に明記している場合に限ります。
- **F9** (major, segment 29): 「プロトコルの指紋、実際の日付、ビットコインのタイムスタンプが実行の前か後か」 leaves the technical metaphor unexplained and the dates unattached. The ledger records a value identifying each protocol, the dates associated with that protocol, and whether the timestamp was made using Bitcoin before or after the run.  
  Proposed fix: 公開のプロトコル台帳には、公開済みの各研究について、プロトコルを識別する値（フィンガープリント）、そのプロトコルに関する実際の日付、ビットコインを使ってタイムスタンプを付けたのが実行前か実行後かを記載しています。

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [4, 8, 10, 12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segment 4 narrows the description of which results are listed, and segment 8 repeats the description of the findings without the protocol requirement in its first sentence.

- **F10** (major, segment 4): 「期待より小さかった結果」 makes “found less than we expected” sound specifically like a smaller measured result. The English leaves open what fell short of expectations.  
  Proposed fix: 新しい順に並べ、何も見つからなかった場合や、予想したほどには見つからなかった場合の結果も載せています。
- **F11** (major, segment 8): 「独自の実証的な知見。」 presents the findings without qualification before the next sentence describes them again. The English gives a single description: the original empirical findings were tested against a protocol fixed before the run.  
  Proposed fix: 実行前に固定したプロトコルに照らして検証した、独自の実証的な知見です。
