# Translation review: /ja/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-10; brief sha256 `5e23b63afadfccd658fb979ff7aa043b20006c2b3b6522204983a1487143f5ea`; translation sha256 `c7d5f7f4c0fb3b1ab27b186b7d540ffcca1b6f42392cc1e752380f4997483048`; 6320 tokens in, 8039 out; about $0.05.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between what the timestamp proves and what it merely helps verify, the limits on outside verification, and the exact commitments about when protocols and amendments are written, timestamped and disclosed.

## Findings

- **F1** (critical, segment 5): 「後からいくらでも説明がつきます」 adds that explanations can be supplied at will or without limit. The English says only that a pattern can almost always be explained afterward.  
  Proposed fix: データの中に見つかったパターンには、ほとんどの場合、後から説明をつけることができます。
- **F2** (minor, segment 5): In 「それをどう判定するか」, 「それ」 can refer to the data. The English refers to judging the result.  
  Proposed fix: その結果をどのように判定するかを正確に書き留め
- **F3** (minor, segment 7): 「結果の種類も持たず」 sounds as though the note itself possesses a kind of result. The English says that no result-type label is assigned to it.  
  Proposed fix: 結果の種類を示すラベルも付かず
- **F4** (minor, segment 9): 「出力」 and 「スクリプト」 depart from the fixed forms 「出力（アウトプット）」 and 「script」.  
  Proposed fix: 「出力の大きさごと」を「出力（アウトプット）の大きさごと」に、「スクリプトの種類ごと」を「script の種類ごと」に変更します。
- **F5** (major, segment 9): 「時間帯ごと」 allows broad periods such as morning or evening. The English specifies the hour of the day.  
  Proposed fix: 一日の中の時刻を一時間刻みで区分して
- **F6** (critical, segment 9): 「選びがちです」 claims that researchers tend to make this choice. The English says the choice is easy to make, even unintentionally, not that it is usually made.  
  Proposed fix: 結果が見えてから検定を選ぶと、意図しなくても、パターンが最も強く見える期間、しきい値、比較グループを選んでしまいやすくなります。
- **F7** (critical, segment 10): 「発表済みの結果の多く」 can imply a large share of all published results. “Many published results” specifies a large number, not a proportion.  
  Proposed fix: 心理学では、公表された結果が数多く再現できなかったことを受けて、事前登録が広く採用されました。
- **F8** (major, segment 14): 「正確なデータ」 means accurate data. “The exact data” means precisely which data will be used, as specified by the range, observation criteria and exclusions.  
  Proposed fix: 使用するデータの厳密な指定：ブロックの範囲、何を一つの観察として数えるか、何を除外するか
- **F9** (minor, segment 15): 「同時に行うことに対する補正」 can sound as though the correction is for executing tests at the same moment. The point is that multiple tests are conducted together.  
  Proposed fix: 検定、しきい値、および複数の検定をまとめて行う場合の補正
- **F10** (critical, segment 25): 「それを証明している」 says the block proves the fingerprint. The English describes the block as attesting to the fingerprint; the preceding steps describe the proof that connects the two.  
  Proposed fix: 一つ目は指紋を表示し、二つ目はどのビットコインのブロックがその指紋の裏付けとなっているかを確認します。
- **F11** (minor, segment 27): 「知らされない変更」 leaves it unclear what is not communicated and to whom. “Silent changes” means changes made without notice.  
  Proposed fix: また、告知せずに行われた変更も検出できるようになります。
- **F12** (critical, segment 29): 「誰も早く見ていないこと」 can sound like nobody looked quickly and leaves the cutoff unclear. The limitation is that a timestamp cannot show that nobody saw the confirming data before the protocol was fixed.  
  Proposed fix: <b>プロトコルを固定する前に、誰も確認データを見ていなかったこと。</b>
- **F13** (minor, segment 30): 「うまくいったものだけ」 leaves the number unstated. The example specifies publishing just one of several timestamped protocols.  
  Proposed fix: 複数のプロトコルにタイムスタンプを付け、うまくいった一つだけを公開することもできます。
- **F14** (minor, segment 30): 「ヌル」 omits the required glossary wording 「ヌル（効果なし）」, which segment 16 uses.  
  Proposed fix: 「ヌル（効果なし）」「より限定的」「結論なし」の結果も<a href="/research/">研究登録簿</a>で公開すること
- **F15** (minor, segment 31): 「検定が良いものだったこと」 reads like a literal translation rather than a statement about the suitability of the tests.  
  Proposed fix: <b>検定が適切だったこと。</b>
- **F16** (major, segment 33): 「独自のタイムスタンプを持つ新しい修正文書」 can suggest a special kind of timestamp or a revised replacement document. The English calls for a new amendment that is itself timestamped, not an edit to the frozen file.  
  Proposed fix: 訂正が必要な場合は、確認結果を調べる前に、日付を記した新たな修正を作成し、その修正自体にタイムスタンプを付けます。
- **F17** (major, segment 33): 「探索的なものとして表示し直します」 can sound like a change in how the analysis is displayed. The English explicitly requires relabelling it as exploratory.  
  Proposed fix: 結果を見た後に行った変更はすべて記録し、影響を受けた分析には「探索的」というラベルを付け直します。
- **F18** (critical, segment 35): 「確認データを調べる前の2026年12月に」 attaches the timing condition to December as a whole. The English dates the writing and timestamping to December and says both took place before the respective studies’ confirming data was examined.  
  Proposed fix: <b>完了：</b>最初の研究群の確認プロトコルは2026年12月に作成し、タイムスタンプを付けました。いずれも、それぞれの研究の確認データを調べる前に行いました。
- **F19** (major, segment 35): 「単独でタイムスタンプを付けました」 can mean the researchers did it unaided. “On its own” refers to the separate amendment file being timestamped in its own right.  
  Proposed fix: 修正は別のファイルとして作成し、そのファイル自体にタイムスタンプを付けました。
- **F20** (critical, segment 35): 「確認結果を調べる前」 does not make explicit the “any” in “before any confirming results were examined,” the condition attached to both writing and timestamping the amendment.  
  Proposed fix: この作成とタイムスタンプの付与も、確認結果を一つも調べていない段階で行いました。
- **F21** (critical, segment 36): 「できた例はまだありません」 reports an absence of instances, not that outsiders have not yet been in a position to check. 「最初の研究から」 also leaves the publication milestone implicit. Within the same passage, 「それが通過すべきだった検定」 obscures the comparison with the tests set for judging whether the result passed.  
  Proposed fix: <b>まだ示されていないこと：</b>研究はまだ一件も公開されていないため、プロジェクト外の人は、プロトコルをその証明と照合したり、公開された結果を合否の判定に用いることになっていた検定と照合したりすることがまだできません。最初の研究が公開されると、これらの照合が可能になります。
- **F22** (critical, segment 36): 「プロトコルどおりに進めたかどうか」 does not explicitly retain “exactly” in the required disclosure of protocol adherence.  
  Proposed fix: プロトコルに厳密に従ったかどうかの記載と、逸脱があればその一覧
- **F23** (minor, segment 37): 「私たちの方法の仕組み」 reads like a calque. The link points readers to an explanation of how the research is conducted.  
  Proposed fix: 各研究がたどる全過程については<a href="/methods/">私たちの研究方法の解説</a>をご覧ください。
- **F24** (minor, segment 46): The complete licence statement ending in 「MIT。」 drops the required polite sentence register.  
  Proposed fix: 本文は <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>、ノート内のコードは MIT です。<a href="/licence/">詳細</a>
- **F25** (minor, segment 49): 「引用」 can label a quotation. “Cite as” introduces the format readers should use to cite this note.  
  Proposed fix: 引用形式

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their transcription and formatting could not be checked.
