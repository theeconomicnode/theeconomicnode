# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `544f1597f9daf08b0464c15aaaaa7dfb4c21e73c045dabe775eae21f7bed3334`; 7521 tokens in, 7912 out; about $0.05.

## Verdict

Only after the fixes below. The translation narrows one limitation of timestamping, leaves the scope of the update’s verification claim unclear, and misstates the issue date of a reference.

## Findings

- **F1** (minor, segment 1): 「検定」 drops “our” in the standalone title, making the title sound like a general explanation rather than a description of the project's own practice.  
  Proposed fix: 結果を見る前に、私たちの検定にタイムスタンプを付ける理由
- **F2** (minor, segment 4): 「検定」 drops “our” in the heading. Match the corrected page title.  
  Proposed fix: 結果を見る前に、私たちの検定にタイムスタンプを付ける理由
- **F3** (major, segment 5): 「どのように判定するかを正確に書き留め」 can make “exactly” describe the accuracy of the writing rather than the precision with which the judgment procedure is specified.  
  Proposed fix: その結果をどのような手順と基準で判定するのかを明確に定めて書き留め
- **F4** (minor, segment 7): 「結果の種類を示すラベルも付かず」 says no label is displayed or attached. The English says the note is not assigned a result type.  
  Proposed fix: 結果の種類も割り当てられず
- **F5** (major, segment 9): 「年ごと、……script の種類ごとに分けていけば」 can read as a series of subdivisions. The English uses “or”: each is an alternative way of splitting the ledger.  
  Proposed fix: 年、出力（アウトプット）の大きさ、一日の中の時刻（一時間刻み）、script の種類のいずれかで分けると、何かしら意外に見えるものが出てきます。
- **F6** (minor, segment 9): 「期間」 fixes “window” as a time period, whereas the English does not explicitly restrict the window to time.  
  Proposed fix: パターンが最も強く見える分析範囲、しきい値、比較グループを選んでしまいやすくなります。
- **F7** (minor, segment 14): 「何を一つの観察として数えるか」 can sound like counting acts of observation rather than specifying what constitutes one observation in the data.  
  Proposed fix: 使用するデータの厳密な指定：ブロックの範囲、何を一件の観測として扱うか、何を除外するか
- **F8** (minor, segment 24): 「二つのコマンドを使います。」 states the number of commands but does not explicitly introduce the commands that follow, as the English colon does.  
  Proposed fix: 証明を確認するには、OpenTimestamps クライアントで次の二つのコマンドを使います。
- **F9** (major, segment 27): 「この文書のファイルそのもの」 can suggest proof about a particular copy of the file. “This exact document” concerns the document in its exact form.  
  Proposed fix: この文書が、現在とまったく同じ形で、遅くともある時点までに存在していたことを証明します。
- **F10** (minor, segment 27): 「検定は結果より前に」 is an awkward comparison between a test and a result. The comparison is between when the tests were fixed and when the results existed.  
  Proposed fix: 研究の結果がその時点より前には存在し得なかったのであれば、結果が出る前に検定が固定されていたことになります。
- **F11** (critical, segment 29): 「確認データを」 adds an object to “nobody looked early” and narrows the limitation to looking at the confirming data. The English does not exclude, for example, looking at results early.  
  Proposed fix: <b>誰も事前に見ていなかったこと。</b>
- **F12** (minor, segment 30): 「私たちの防御策は、…を約束している点です」 is an unnatural construction. The commitment itself is the safeguard.  
  Proposed fix: この問題への対策として、「ヌル（効果なし）」「より限定的」「結論なし」の結果を<a href="/research/">研究登録簿</a>で公開し、各研究のプロトコルをその研究と一緒に公開することを約束しています。
- **F13** (minor, segment 36): 「その結果が通過すべきものとされていた検定」 is a mechanical rendering of “the tests it was meant to pass” that obscures the pass/fail relationship.  
  Proposed fix: 公開された結果を、その結果について合格が求められていた検定と比較したりする
- **F14** (major, segment 36): 「これらの照合が可能になります」 resolves “That happens with the first study” as referring only to the opportunity to check. The English leaves open whether “that” refers to the checks or to the first opportunity to perform them.  
  Proposed fix: この二つを確認する段階は、最初の研究が公開されるときです。
- **F15** (minor, segment 36): 「従ったかどうかの記載と、逸脱があればその一覧」 presents the statement and list as separate items. In the English, the statement itself lists any deviations.  
  Proposed fix: 各研究には、そのプロトコル、証明ファイル、およびプロトコルに厳密に従ったかどうかを明記し、逸脱があればすべて列挙した説明を含めます。
- **F16** (minor, segment 38): 「2026 年 12 月 10 日」 uses spaces not present in the glossary's Japanese date format.  
  Proposed fix: <b>2026年12月10日の更新：</b>
- **F17** (minor, segment 38): 「（「ビットコイン建てで価格を付ける人はいるのか？」）」 uses parentheses and quotation marks instead of the square brackets required for translated titles of the project's pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [ビットコイン建てで価格を付ける人はいるのか？]
- **F18** (major, segment 38): 「誰でもビットコインに照らして検証できます」 omits the object of “check them.” This can be read as saying the study itself can be verified against Bitcoin, rather than the protocol, amendment and proof files.  
  Proposed fix: これにより、誰でも、確認プロトコル、その修正、両方の証明ファイルをビットコインに照らして確認できます。
- **F19** (critical, segment 40): 「2000 年 2 月（一・二月合併号）」 dates the issue to February and adds that it was a combined issue. The citation gives the period “January–February 2000,” not a separate February publication date.  
  Proposed fix: <i>NLM Technical Bulletin</i>、2000年1月～2月。
- **F20** (minor, segment 41): 「2005 年 7 月 1 日」 uses spaces not present in the glossary's Japanese date format.  
  Proposed fix: 2005年7月1日以降
- **F21** (minor, segment 56): 「結果を見る前に検定にタイムスタンプを付ける理由」 drops “our” in the bracketed title translation. Keep it consistent with segments 1 and 4.  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [結果を見る前に、私たちの検定にタイムスタンプを付ける理由]. 方法ノート. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- The two OpenTimestamps command lines introduced in segment 24 are not included in the supplied segments, so their preservation and the first/second references in segment 25 could not be checked against the commands themselves.
