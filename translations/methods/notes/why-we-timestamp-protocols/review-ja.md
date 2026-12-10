# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `e773864df9e8eecda2db22092f38c4998511f4f4f55c6ca7a8df60dee90537ac`; 6431 tokens in, 8296 out; about $0.05.

## Verdict

Only after the fixes below. The translation should preserve the full scope of the timestamp limitation, distinguish alternative analytical choices from cumulative ones, and state the rules for classifying results and correcting protocols as the English does.

## Findings

- **F1** (minor, segment 1): 「検定に」 omits “our,” making the title read as a general explanation rather than an account of the project's own tests.  
  Proposed fix: 結果を見る前に、私たちの検定にタイムスタンプを付ける理由
- **F2** (minor, segment 4): As in segment 1, 「検定に」 omits “our.”  
  Proposed fix: 結果を見る前に、私たちの検定にタイムスタンプを付ける理由
- **F3** (major, segment 7): 「結果の種類を示すラベルも付かず」 says that no label is displayed. “Carries no result type” says that no result type is assigned.  
  Proposed fix: 結果の種類も割り当てられず
- **F4** (major, segment 9): 「年ごと、……script の種類ごとに分けていけば」 can read as a series of subdivisions. The English lists alternative ways to split the ledger.  
  Proposed fix: 年、出力（アウトプット）の大きさ、一日の中の時刻（一時間刻み）、または script の種類で台帳を分けると、何かしら意外に見えるものが出てきます。
- **F5** (minor, segment 9): 「期間、しきい値、比較グループを選んで」 leaves the three choices as a joint list rather than preserving the explicit “or.”  
  Proposed fix: 結果が見えてから検定を選ぶと、意図しなくても、パターンが最も強く見える期間やしきい値、あるいは比較グループを選んでしまいやすくなります。
- **F6** (critical, segment 9): 「正当化できても」 can be read as “even if they are defensible.” The English states that each choice is defensible on its own.  
  Proposed fix: 一つひとつの選択は、単独で見れば正当化できます。しかし、組み合わせると、雑音を「知見」に変えてしまうことがあります。
- **F7** (major, segment 10): 「ことを受けて」 makes the replication failures the stated reason for adoption. The English says adoption followed the failures without explicitly asserting causation.  
  Proposed fix: 心理学では、公表された結果が数多く再現されなかった後、事前登録が広く採用されました。
- **F8** (minor, segment 14): 「何を一つの観察として数えるか」 can sound like counting acts of observation. The item defines what qualifies as one observation in the analysis.  
  Proposed fix: 何を一件の観測として扱うか
- **F9** (minor, segment 27): 「検定は結果より前に固定されていた」 leaves the time comparison awkwardly attached to the results themselves. The preceding condition makes clear that the comparison is with when the results came into existence.  
  Proposed fix: 検定は結果が出る前に固定されていたことになります。
- **F10** (critical, segment 29): 「誰も確認データを事前に見ていないこと」 adds 「確認データ」 as the sole object of premature inspection. The English leaves the object unstated and does not limit the disclaimer to looking at the confirming data itself.  
  Proposed fix: <b>誰も事前に見ていなかったこと。</b>
- **F11** (minor, segment 31): 「独立した異議申し立て」 can sound like a separate objection rather than a challenge made from an independent position.  
  Proposed fix: そのために技術レビューと、独立した立場からの異議申し立てがあります。
- **F12** (major, segment 33): 「訂正が必要な場合は」 frames the rule as applying when a correction is necessary. The English specifies how a correction is made, without that qualification.  
  Proposed fix: 訂正する際は、確認結果を調べる前に、日付を記した新たな修正を作成し、その修正自体にタイムスタンプを付けます。
- **F13** (minor, segment 50): The Japanese title in brackets omits “our,” as in segments 1 and 4. It should match the corrected Japanese title while retaining the English title.  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [結果を見る前に、私たちの検定にタイムスタンプを付ける理由]. 方法ノート. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- Segments 24–25 refer to two OpenTimestamps commands, but the command lines were not included in the supplied segments, so their preservation could not be checked.
- In segment 36, “That happens with the first study” could refer to the opportunity for outside verification or to verification actually taking place. The translation takes the former reading; the supplied English does not settle the distinction.
