# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `544f1597f9daf08b0464c15aaaaa7dfb4c21e73c045dabe775eae21f7bed3334`; 7521 tokens in, 7488 out; about $0.04.

## Verdict

Only after the fixes below. The reference in segment 40 changes a two-month date range into a February date, and the wording about what the timestamp proves and what outsiders had been able to verify needs to preserve the English distinctions.

## Findings

- **F1** (minor, segment 1): 「検定にタイムスタンプを付ける理由」 reads as a general title; the English identifies this as the authors’ practice for their own tests.  
  Proposed fix: 私たちが結果を見る前に検定にタイムスタンプを付ける理由
- **F2** (minor, segment 4): As in segment 1, 「検定にタイムスタンプを付ける理由」 leaves the authors’ role implicit.  
  Proposed fix: 私たちが結果を見る前に検定にタイムスタンプを付ける理由
- **F3** (major, segment 9): 「年ごと、…種類ごとに分けていけば」 can read as progressively subdividing the data by all the listed criteria. The English presents them as alternatives.  
  Proposed fix: 年別、出力（アウトプット）の大きさ別、一日のうちの時間帯別（一時間ごと）、あるいは script の種類別に分けると、何かしら意外に見えるものが出てきます。
- **F4** (minor, segment 9): 「正当化できても、積み重なると」 can make the defensibility sound hypothetical and the effect cumulative over time. The English says each choice is defensible on its own, but the choices can produce the effect in combination.  
  Proposed fix: 一つひとつの選択はそれ自体として正当化できますが、組み合わせると雑音を「知見」に変えてしまうことがあります。
- **F5** (major, segment 10): 「公的登録システム」 describes official status without making public access clear. 「公開され」 then describes making the system public rather than opening the registry.  
  Proposed fix: 米国の公開登録簿 ClinicalTrials.gov は2000年に開設され [1]、
- **F6** (minor, segment 25): In 「どのビットコインのブロック」, 「どの」 can initially be read as modifying 「ビットコイン」. The command identifies which block, not which Bitcoin.  
  Proposed fix: 一つ目は指紋を表示し、二つ目はビットコインのどのブロックがその指紋の裏付けとなっているかを確認します。
- **F7** (critical, segment 27): 「この文書のファイルそのもの」 shifts the emphasis to the file itself. The claim is that the document existed in exactly the form presented, not that a particular copy of the file existed.  
  Proposed fix: この文書が、ここで示しているものとまったく同じ形で、遅くともある時点までに存在していたことを証明します。
- **F8** (critical, segment 29): 「確認データを」 restricts the limitation to early viewing of the confirming data. The English leaves the object of “looked early” unstated.  
  Proposed fix: <b>誰も事前に見ていなかったこと。</b>
- **F9** (minor, segment 33): 「訂正が必要な場合は」 adds a necessity condition. The English specifies the form and timing of a correction.  
  Proposed fix: 訂正は、確認結果を調べる前に、日付を記した新たな修正として作成し、その修正自体にタイムスタンプを付けます。
- **F10** (critical, segment 36): 「まだできません」 states a present inability. The English specifically says that, up to that point, no one outside the project had been in a position to perform either check.  
  Proposed fix: 研究はまだ一件も公開されていないため、プロジェクト外で、プロトコルをその証明と照合したり、公開された結果を、その結果が通過すべき検定と比較したりできた人は、これまで一人もいません。
- **F11** (minor, segment 38): 「2026 年 12 月 10 日」 does not follow the glossary’s unspaced Japanese date format.  
  Proposed fix: <b>2026年12月10日の更新：</b>
- **F12** (minor, segment 38): 「（「ビットコイン建てで価格を付ける人はいるのか？」）」 uses parentheses and quotation marks rather than the square brackets required for a translated title of the project’s own page.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [ビットコイン建てで価格を付ける人はいるのか？]
- **F13** (major, segment 38): 「誰でもビットコインに照らして検証できます」 leaves out what can be checked and can be read as saying the whole study is verifiable against Bitcoin. “Them” refers to the protocol, amendment and proof files just listed.  
  Proposed fix: これにより、誰でも確認プロトコル、修正、両方の証明ファイルをビットコインに照らして検証できます。
- **F14** (critical, segment 40): 「2000 年 2 月（一・二月合併号）」 gives February as the publication month and adds a combined-issue description. The citation gives January–February 2000 as the date range.  
  Proposed fix: <i>NLM Technical Bulletin</i>、2000年1–2月。
- **F15** (minor, segment 41): 「2005 年 7 月 1 日」 does not follow the glossary’s unspaced Japanese date format. 「以降」 correctly includes July 1 and should remain.  
  Proposed fix: 2005年7月1日以降
- **F16** (minor, segment 56): The Japanese title in brackets repeats the omission in segments 1 and 4. Keep it aligned with the corrected title, without changing the English citation title.  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [私たちが結果を見る前に検定にタイムスタンプを付ける理由]. 方法ノート. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- The two command lines referred to in segments 24–25 are not included, so their preservation cannot be checked.
- In segment 36, “That happens with the first study” could mean that the checks occur then or that they first become possible then. The Japanese takes the latter reading.
