# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `958eae5a11ef6d12996a2fd46dd7fa887e751f5ce125d33cdabaafef694c52b7`; 6419 tokens in, 7391 out; about $0.04.

## Verdict

Only after the fixes below. The translation should state the limitations and verification criteria as precisely as the English, particularly what counts as a candidate observation, what a timestamp cannot establish about early access, and which tests a published result was meant to pass.

## Findings

- **F1** (minor, segment 1): 「結果を見る前に検定にタイムスタンプを付ける理由」 reads as a general explanation and drops the title's reference to the authors' own tests.  
  Proposed fix: 結果を見る前に、私たちの検定にタイムスタンプを付ける理由
- **F2** (minor, segment 4): As in the page title, 「検定に」 omits “our” and makes the heading more generic than the English.  
  Proposed fix: 結果を見る前に、私たちの検定にタイムスタンプを付ける理由
- **F3** (minor, segment 5): 「正確に書き留め」 puts the emphasis on recording accurately. “Exactly how” says that the written procedure specifies precisely how the result will be judged.  
  Proposed fix: その結果の判定方法を細部まで書き留め
- **F4** (minor, segment 7): 「結果の種類を示すラベルも付かず」 says there is no label displaying a result type. The English says the note has no result type, not merely that none is displayed.  
  Proposed fix: 結果を報告せず、結果の種類も割り当てられず、研究としては数えません。
- **F5** (minor, segment 9): 「期間」 limits “window” to time, whereas the English leaves the kind of interval unspecified.  
  Proposed fix: パターンが最も強く見える区間、しきい値、比較グループを選んでしまいやすくなります。
- **F6** (minor, segment 9): 「積み重なると」 suggests a buildup of choices. The English contrasts what is defensible individually with what those choices can do in combination.  
  Proposed fix: 一つひとつの選択は単独なら正当化できますが、組み合わせると雑音を「知見」に変えてしまうことがあります。
- **F7** (critical, segment 17): 「すべて知見ではなく」 allows a “not all are findings” reading. The English excludes treating any exploratory observation as a finding.  
  Proposed fix: 初期の探索は別のデータで行います。そこで見つかったものは、知見としては扱わず、すべて候補観察として扱います。
- **F8** (minor, segment 21): 「その根」 is a literal rendering of “its root”; 「ルート」 is the recognizable Japanese technical term in the Merkle tree context.  
  Proposed fix: そのルートをビットコインのトランザクションに記録します。
- **F9** (critical, segment 27): 「この文書のこの版」 can be read as identifying a version or edition. The proof concerns the exact file, not everything designated as that version.  
  Proposed fix: この文書のファイルそのものが、ある時点までに存在していたことを証明します。
- **F10** (critical, segment 29): 「誰も早く見ていないこと」 can suggest that nobody looked quickly and leaves the object unstated. The limitation is that the timestamp cannot establish that nobody examined the confirming data ahead of time.  
  Proposed fix: <b>誰も確認データを事前に見ていないこと。</b>
- **F11** (minor, segment 30): 「すべてのプロトコルを公開したこと」 leaves the publisher unstated. The limitation is specifically that the timestamp cannot show that the authors published every protocol.  
  Proposed fix: <b>私たちがすべてのプロトコルを公開したこと。</b>
- **F12** (minor, segment 31): 「独立した異議申し立て」 can read as a standalone objection rather than scrutiny from an independent party or position.  
  Proposed fix: そのために、技術レビューと独立した立場からの異議申し立てがあります。
- **F13** (minor, segment 35): 「最初の研究群」 omits whose first studies these were and can suggest a formally grouped set of studies.  
  Proposed fix: 私たちの最初の研究の確認プロトコルは2026年12月に作成し、タイムスタンプを付けました。いずれも、それぞれの研究の確認データを調べる前に行いました。
- **F14** (critical, segment 36): 「合否の判定に用いることになっていた検定」 says the tests were intended to judge pass or fail. The English specifies the tests the result was meant to pass, without claiming that it passed them.  
  Proposed fix: 公開された結果を、その結果が通過すべきものとされていた検定と比較したりする
- **F15** (minor, segment 50): The bracketed Japanese title 「結果を見る前に検定にタイムスタンプを付ける理由」 drops “our” and should match the corrected page title. Keep the English title unchanged.  
  Proposed fix: The Economic Node (2026). Why we timestamp our tests before looking at the results [結果を見る前に、私たちの検定にタイムスタンプを付ける理由]. 方法ノート. https://theeconomicnode.com/methods/notes/why-we-timestamp-protocols/

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their text and order could not be checked.
- Segment 9 does not specify whether “output size” refers to monetary amount or serialized size. The Japanese leaves that distinction open as well.
