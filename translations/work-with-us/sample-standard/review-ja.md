# Translation review: /ja/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `34b86c5095882e41fcd2f70aba439d1751a0d86962a9c26910e17ebbf9bc131d`; 19799 tokens in, 11167 out; about $0.08.

## Verdict

Only after the fixes below. Several passages turn a bitcoin amount into a count of coins. The translation also needs to distinguish comparisons between size groups from changes over time, and visible lock patterns from actual key use.

## Findings

- **F1** (major, segment 1): 「複数鍵ロック」 is an unexplained compound in a standalone title. It does not tell a general reader what makes the lock multi-key.  
  Proposed fix: 標準調査のサンプル：額の大きいビットコインのコインと、複数の鍵を指定するロック
- **F2** (major, segment 2): The standalone description uses 「ビットコインのコインが大きさによって」 without explaining what a coin is or that its size is the amount of bitcoin it contains. A reader could take it to mean a whole bitcoin.  
  Proposed fix: 標準調査の報告書サンプルです。クライアントは、コイン（ビットコインの個別のひとまとまり）に含まれるビットコインの量によって、どのようなロックが使われているかを尋ねます。根拠となるのは、公開ブロックチェーンを分析した当方の公表済みの研究です。
- **F3** (major, segment 5): 「額の大きいコインほど、…ロックを使う傾向」 drops “Bitcoin” from the heading and makes the coins the users of the locks.  
  Proposed fix: 額の大きいビットコインのコインほど、複数の鍵を指定するロックが使われている割合は高いのでしょうか？
- **F4** (critical, segment 12): 「0.1〜1コイン」 counts coins instead of specifying how much bitcoin each coin contains. 「割合が高くなりました」 can also read as an increase over time rather than a higher share within each period.  
  Proposed fix: <strong>1. 中程度のコインでは、複数の鍵を指定するロックがより高い割合で見られました。</strong>検証した三つの期間すべてで、複数の鍵を指定するロックが見られた割合は、0.01ビットコイン未満のコインよりも、0.1〜1ビットコインのコインのほうが高い値でした。
- **F5** (critical, segment 13): 「見えにくくなる」 weakens the measurement limitation: the English says newer formats can hide some locks, not merely make them harder to see.  
  Proposed fix: 新しい形式のコインでは、複数の鍵を指定するロックの一部が見えなくなることがあるため、差が縮まったことは、こうしたロックの使用が減ったことを測定した結果ではありません。
- **F6** (major, segment 15): 「単独コインの使用」 sounds like use of a type of coin called a 「単独コイン」. “Single-coin” describes how the coins were spent, not what kind of coin they were.  
  Proposed fix: 主な比較：単独で使われたコインのうち、複数の鍵を指定するロックが見られた割合。極小のコインは0.01ビットコイン未満、中程度のコインは0.1〜1ビットコインです。
- **F7** (critical, segment 20): 「割合が高くなりました」 makes the standalone chart title sound as though the share increased. The finding is that it was higher for mid-sized coins than for tiny coins in each period.  
  Proposed fix: ビットコインでは、三つの期間すべてで、極小のコインよりも中程度のコインで、複数の鍵を指定するロックが高い割合で見られました
- **F8** (major, segment 22): The standalone alt text omits “Bitcoin” from 「単独で使われたコイン」, and its final sentence weakens “may hide” to 「見えにくくなっているかもしれません」. The limitation is that some locks may not have been visible at all.  
  Proposed fix: 単独で使われたビットコインのコインのうち、複数の鍵を指定するロックが見られた割合を示す棒グラフ。極小のコイン（0.01ビットコイン未満）：2017〜2019年は5.0%、2020〜2022年は4.1%、2023〜2025年は0.5%。中程度のコイン（0.1〜1ビットコイン）：同じ順に21.0%、23.7%、11.1%。2023〜2025年には、新しい形式のコインでは一部のロックが見えていなかったかもしれません。
- **F9** (major, segment 26): The standalone caption starts with 「極小のコイン」 and never identifies them as Bitcoin coins. 「それがより多く見られました」 can also suggest a larger absolute count rather than a higher share.  
  Proposed fix: ビットコインの極小のコインでは、複数の鍵を指定するロックはほとんど見られませんでした。2017年から2025年にかけて、そうしたロックが見られた割合は中程度のコインのほうが高い値でした。2023〜25年は、新しい形式のために一部のロックが見えていなかったかもしれません。人や富ではなく、2025年12月17日までに単独で使われたコインを数えています。
- **F10** (major, segment 29): 「より複雑な鍵の構成を使うのは、額の大きいコインのほうでしょうか」 omits Bitcoin and asks which coins use complex arrangements rather than whether those arrangements are more common among larger Bitcoin coins.  
  Proposed fix: 「額の大きいビットコインのコインほど、より複雑な鍵の構成が使われている割合は高いのでしょうか。その関係は時間とともにどう変わっていますか？」
- **F11** (major, segment 31): 「単独コインの使用」 obscures which observations the question is about: cases where a coin was spent on its own.  
  Proposed fix: 単独で使われたコインのうち、複数の鍵を指定するロックが見られた割合は、コインの大きさによってどう異なり、ある期間から次の期間へとどう変わりましたか？
- **F12** (major, segment 37): The parenthetical 「単独コインの使用」 introduces a misleading label at the definition of the unit of analysis. It is the spend that involves just one coin; 「単独コイン」 is not a coin type.  
  Proposed fix: 単独で使われたコイン（コイン1個だけが使われたケース）
- **F13** (major, segment 39): 「複数の鍵（マルチシグ）」 attaches the technical name to the keys themselves. “Multisig” describes the lock.  
  Proposed fix: そうして単独で使われたコインのうち、複数の鍵を指定するロック（マルチシグ）が見られた割合
- **F14** (critical, segment 43): 「0.1〜1コイン」 makes the first test compare against a count of coins rather than the group containing 0.1 to 1 bitcoin per coin.  
  Proposed fix: 一つ目は、最小のグループから0.1〜1ビットコインのコインのグループにかけて、割合が上がるかどうかを調べる検証です。
- **F15** (major, segment 46): 「単独コインの使用を分類しました」 presents the object of classification as uses of a coin type, not observations involving coins spent on their own.  
  Proposed fix: <strong>公開ブロックチェーンをスキャンし、単独で使われたコインを分類しました。</strong>分類の基準は、コインの大きさ、期間、各コインで見られたロックです。
- **F16** (critical, segment 47): 「ロックを見えにくくする」 understates why Taproot is an alternative measurement case: it can make a multi-key lock unobservable.  
  Proposed fix: <strong>結果を検証しました。</strong>各期間に加え、コインの大きさをビットコインではなくドルで測る場合や、複数の鍵を指定するロックが見えなくなることのある新しい形式（Taproot）を考慮する場合についても検証しました。
- **F17** (critical, segment 50): 「割合が高くなりました」 describes a rise, not the higher share reported for the mid-sized group. The heading also leaves out Bitcoin.  
  Proposed fix: ビットコインでは、中程度のコインで複数の鍵を指定するロックがより高い割合で見られました
- **F18** (critical, segment 51): 「0.1〜1コインの21.0%」 attaches 21.0% to a count of coins rather than to the group whose individual coins contain 0.1 to 1 bitcoin. 「検証は…成り立ちました」 also makes the test itself, rather than the prediction it tested, sound as though it held.  
  Proposed fix: 2017〜19年には、0.1〜1ビットコインのコインの21.0%に複数の鍵を指定するロックが見られ、0.01ビットコイン未満のコインでは5.0%でした。2020〜22年の割合は23.7%と4.1%、2023〜25年は11.1%と0.5%でした。研究の一つ目の検証で調べた予測は、三つの期間すべてで成り立ちました。
- **F19** (major, segment 52): 「単独コインの使用」 obscures the denominator in the table heading, and the heading does not identify Bitcoin as the subject.  
  Proposed fix: 単独で使われたビットコインのコインのうち、複数の鍵を指定するロックが見られた割合（コインの大きさ別・期間別）
- **F20** (critical, segment 58): 「1〜10コイン」 changes the size group of 1 to 10 bitcoin per coin into a count of 1 to 10 coins.  
  Proposed fix: 1〜10ビットコインのコインでロックが見られた割合は、中程度のコインでの割合に近く、それより大きいグループでは概して低い値でした。
- **F21** (critical, segment 60): 「複数の鍵による使用が一つの鍵による使用に見える」 can be read as a comparison of how many keys actually signed. The limitation concerns what kind of lock the spend appears to show.  
  Proposed fix: 新しいコインの形式であるTaprootでは、複数の鍵を指定するロックが使われていても、コインが使われたときに鍵を一つだけ指定するロックのように見えることがあります。そのため、2023〜25年の割合は下限です。
- **F22** (major, segment 63): 「単独コインの使用」 obscures what is counted. The heading should identify Bitcoin and distinguish the denominator from the grouping variable, the coin’s dollar value on the day.  
  Proposed fix: 単独で使われたビットコインのコインのうち、複数の鍵を指定するロックが見られた割合（コインのその日のドル換算額別）
- **F23** (critical, segment 72): 「極小のコインの、2017〜19年が4.2倍」 leaves the denominator of the ratios unclear. 「極小のコインの割合が0.5%に下がった」 can likewise be read as a drop in the prevalence of tiny coins, rather than a drop in the share of tiny coins showing a multi-key lock.  
  Proposed fix: <strong>比率。</strong>複数の鍵を指定するロックが見られた割合は、中程度のコインでは極小のコインに比べ、2017〜19年に4.2倍（95%区間3.4〜5.0）、2020〜22年に5.8倍（5.2〜6.3）、2023〜25年に23.7倍（20.0〜28.4）でした。研究は、意味のある差とみなす条件を、比率が少なくとも2であることと定めていました。2023〜25年の比率が大きいのは、極小のコインでこうしたロックが見られた割合が0.5%に下がったためです。この期間の比率が大きいからといって、パターンが強まったわけではありません。
- **F24** (critical, segment 75): 「1〜10コイン」 and 「10〜100コイン」 are counts, not amounts of bitcoin per coin. 「この最後の数値0.30」 also calls 0.30 the last value even though it is the second value listed for the last size group.  
  Proposed fix: <strong>中程度より上。</strong>1〜10ビットコインのコインでの割合は、三つの期間で中程度のコインの割合の1.06倍、1.03倍、0.96倍で、上限は1.0〜1.2付近でした。10〜100ビットコインのコインでは0.6〜0.8倍でした。100ビットコイン以上のコインでは1.01倍、0.30倍、0.79倍でした。この最後のグループの2020〜22年の比率（0.30）の区間は0.21〜0.42でした。
- **F25** (critical, segment 76): 「Taprootによる一つの鍵の使用」 obscures that the scenario starts with spends observed as one-key spends. The percentages are shares within the size groups, and 「差がないことを含みます」 should say explicitly that the interval includes zero. Finally, 「パターンは変わりません」 suggests no change at all; the English says the pattern still holds under the scenario.  
  Proposed fix: <strong>Taprootの仮定シナリオ。</strong>このシナリオは上限を見る感度テストであり、隠れていたロックの数の推定ではなく、逆転を確立するものでもありません。2023〜25年に、Taprootで鍵が一つだけのように見えた使用のすべてで、実際には複数の鍵を指定するロックが隠れていたとすると、そのようなロックの割合は極小のコインで18.4%、中程度のコインで15.9%に達することになります。その差は−2.6パーセントポイントで、区間は−8.1〜2.4パーセントポイントと、差がないことを示すゼロを含みます。したがって、2023〜25年の結果は、実際の変化ではなく測定の限界を反映しているかもしれません。2017〜2022年については、この仮定を置いても同じパターンが見られます。
- **F26** (critical, segment 78): 「コインは保有ではありません」 contrasts a coin with the act of holding. The limitation is that a single recorded coin does not represent an owner's holdings.  
  Proposed fix: <strong>所有と総保有量。</strong>コイン1個は、所有者の保有分全体を表すものではありません。一人の所有者が複数のコインを保有することも、取引所やウォレットサービスが多くの人に代わってコインを使うこともあります。
- **F27** (critical, segment 81): 「ビットコイン全体の割合」 drops “held” and leaves the denominator of the limitation unclear.  
  Proposed fix: <strong>一度も使われていないコイン。</strong>数えているのは使われたコインだけなので、この割合は保有されているビットコイン全体に対する割合ではありません。
- **F28** (critical, segment 82): 「複数の鍵として数え」 suggests that the classifier counts keys. It counts the one-of-many lock pattern as a multi-key pattern. The Bitcoin term “script” must also remain unchanged.  
  Proposed fix: <strong>技術メモ。</strong>分類器は、複数の鍵のうち一つで足りるパターンも、複数の鍵を指定するロックとして数えます。一方、Taprootのscriptの一種は検出しません。
- **F29** (major, segment 84): 「観察された大きさのパターン」 can mean the distribution of coin sizes rather than the observed relationship between size and lock type. 「コインを管理する」 also loses the distinction between services that hold coins for people and the service-controlled coins that the proposed investigation would need to identify.  
  Proposed fix: さらなる調査では、コインの大きさと観察されたロックの種類との関係が、多くの人に代わってコインを保有する取引所などのサービスとどの程度関連しているかを調べられるかもしれません。そのためには、サービスが管理するコインとそれ以外のコインを分けられる証拠が必要ですが、ブロックチェーンだけでは確実には得られません。この問いは、この研究では検証していません。
- **F30** (critical, segment 87): 「どの大きさのコインも、中程度のコインより50%以上上がらない」 makes the criterion sound as though the coins or their value must not rise. The 50% threshold compares multi-key-lock shares. 「区間が差なしを上回り」 should also make clear that the entire interval is above the no-difference value.  
  Proposed fix: <strong>実行の前に固定した検証。</strong>中程度のコインの割合が極小のコインの割合の少なくとも二倍で、区間全体が差なしを示す値を上回り、かつ、1ビットコインを超えるどのグループでも、複数の鍵を指定するロックが見られた割合が中程度のコインの割合を50%以上上回らないこと。書面のプロトコルのタイムスタンプ記録の日付は2026年12月19日で、実行より前です。研究は2026年12月22日に公表されました。
- **F31** (major, segment 94): 「区間は…再実行できません」 treats the intervals as something that can be run. The limitation is that their calculation cannot be reproduced from the package alone. 「チェーン」 also needs to be identified as the blockchain on first use.  
  Proposed fix: スキャンが書き出した日ごとの件数は公表されていないため、パッケージだけでは区間を再計算できません。コードとフルノードがあれば、チェーン（ブロックチェーン）のデータからスキャン全体を再実行できます。
- **F32** (major, segment 96): 「任意の30分の通話」 can read as any 30-minute call rather than a call the client may choose to have.  
  Proposed fix: 数字は公表済みの研究のものです。クライアント向け報告書には、コード、データの抜粋、出典が付きます。ご希望に応じて30分の通話も行います。報告書には、ブロックチェーンでは答えられない点も明記します。
- **F33** (critical, segment 97): 「早い時期に」 leaves the trigger for immediate publication vague. “Sooner” means before the stated six-month publication point.  
  Proposed fix: 納品から六か月が経つ前にクライアントが結果を公に引用または使用した場合は、直ちに公表します。

## Could not verify

Nothing listed.
