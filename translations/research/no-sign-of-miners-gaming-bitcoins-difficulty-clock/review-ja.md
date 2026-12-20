# Translation review: /ja/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `6cd56d0628516f9bd9879cba8c6e9b9035c9c7e551609071cd9f3b77f7c8f9fb`; 33968 tokens in, 8392 out; about $0.08.

## Verdict

Only after the fixes below. The title and several chart texts are less clear in Japanese than in English, and the translation needs to preserve the scope of the study’s limitations and the distinction between evidence against coordination and a categorical claim that it did not occur.

## Findings

- **F1** (major, segment 1): 「マイナーを誘うが、動いた兆しはない」 leaves a standalone reader guessing what miners have an incentive to do and what action the study looked for.  
  Proposed fix: ビットコインのマイナーには、難易度調整を利用してその後の採掘を楽にする誘因があります。そのために行動した兆しはありません
- **F2** (major, segment 4): 「マイナーを誘惑しますが、実際に動いた兆しはありません」 does not make clear what action miners have an incentive to take.  
  Proposed fix: ビットコインのマイナーには、難易度調整を利用してその後の採掘を楽にする誘因があります。そのために行動した兆しはありません
- **F3** (major, segment 8): 「ブロックは意味のあるほど遅くならず」 does not clearly identify the pace of block generation, and 「時刻もほとんど押し上げられていませんでした」 does not tell a standalone reader which way the recorded times shifted.  
  Proposed fix: ブロックの生成ペースに意味のある低下はなく、ブロックに記録された時刻が後の時刻へずれた幅もごく小さいものでした。
- **F4** (critical, segment 14): 「単発の操作」 limits the caveat to one-off manipulation. “Isolated manipulation” can include more than one isolated occurrence.  
  Proposed fix: 個別の事例に限られる操作
- **F5** (major, segment 30): In the standalone alt text, 「最終日の減速」 does not say what slowed, and 「最後のタイムスタンプの押し上げ」 does not plainly say that the last block’s recorded time shifted later.  
  Proposed fix: ビットコインの採掘難易度の調整：各推定値を、意味のある最小の効果に対する割合で示した点と区間のグラフです。確認に使った期間では、各期間の最終日のブロック生成ペースの低下は +1.6%（−0.7% から +3.9%）、最後のブロックに記録された時刻（タイムスタンプ）の後方向へのずれは +74 秒（+18 秒から +132 秒）でした。先に探索した残り半分の期間では、それぞれ −0.8% と −48 秒でした。破線は 100% を示します。
- **F6** (major, segment 36): The repeated alt text has the same unclear measurement labels: 「最終日の減速」 and 「最後のタイムスタンプの押し上げ」.  
  Proposed fix: ビットコインの採掘難易度の調整：各推定値を、意味のある最小の効果に対する割合で示した点と区間のグラフです。確認に使った期間では、各期間の最終日のブロック生成ペースの低下は +1.6%（−0.7% から +3.9%）、最後のブロックに記録された時刻（タイムスタンプ）の後方向へのずれは +74 秒（+18 秒から +132 秒）でした。先に探索した残り半分の期間では、それぞれ −0.8% と −48 秒でした。破線は 100% を示します。
- **F7** (major, segment 68): 「目安として表示」 can make the 5% line sound like a benchmark for judging the plotted daily values. It is the separate test’s threshold, shown to give a sense of scale.  
  Proposed fix: 5% = 検定の基準（縦軸の尺度を示すために表示）
- **F8** (major, segment 74): The repeated 「目安として表示」 can likewise be read as a benchmark for judging the plotted values rather than a visual reference for scale.  
  Proposed fix: 5% = 検定の基準（縦軸の尺度を示すために表示）
- **F9** (major, segment 79): 「目安としてのみ示しています」 does not specify that the threshold is shown only for scale. The distinction matters because the descriptive chart and the test measure different things.  
  Proposed fix: 5% の破線は検定の基準で、この図では縦軸の尺度を示すためだけに表示しています。
- **F10** (major, segment 134): 「隣り合う期間が一緒に動く」 can sound as though the periods themselves shift. The limitation concerns measurements in neighboring periods varying together, which would make the actual uncertainty greater than shown.  
  Proposed fix: <b>隣り合う期間の指標の関連。</b>区間の計算では、各期間を独立とみなしています。隣り合う期間の指標が連動するなら、実際の不確かさは、ここで示した区間が表すよりもやや大きくなります。
- **F11** (critical, segment 150): 「この版では変更しません」 recasts the statement that results through the cutoff are fixed as a promise not to edit this edition. The English states that the results through that date are fixed and then separately explains how later versions would be handled.  
  Proposed fix: 2026年12月12日までの結果は確定しています。
- **F12** (critical, segment 181): 「対象期間中にはありませんでした」 turns the English’s elliptical interpretation into a categorical statement that coordination did not occur. Read with the “Unresolved” label and the evidence statement in segment 128, the source supports an interpretation about what was found, not a declaration of absence.  
  Proposed fix: 難易度調整をめぐる、経済的に意味のある体系的な協調は認められませんでした。
- **F13** (major, segment 244): 「あと数回の半減期を経たあと」 can be read as several time periods elapsing. The English counts halving events.  
  Proposed fix: 2026 年の条件では現れず、ブロック報酬の半減がさらに数回起きた後に初めて現れるとしています。

## Could not verify

- Whether each chart is marked as page-only or shared, and how its translated text appears in the rendered chart. The supplied segments do not include chart metadata or images.
