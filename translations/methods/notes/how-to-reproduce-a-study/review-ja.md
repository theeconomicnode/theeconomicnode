# Translation review: /ja/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `e05d15071aa20d493c34a16ffe8bcf7fc6684db689c3f6aaa4064832a70c567a`; 16149 tokens in, 5120 out; about $0.08.

## Verdict

Only after the fixes below. The translation should make clear what is reproduced, that the example covers twelve tables and charts in total, and which statements describe hypothetical outcomes.

## Findings

- **F1** (major, segment 5): 「私たちの数字をそのまま信じず、作り直してみてください」 can sound like an invitation to make up replacement figures. The English asks readers to reproduce the figures by running the published code.  
  Proposed fix: 私たちの数字をそのまま信じるのではなく、自分で計算し直してみてください。
- **F2** (critical, segment 6): 「公開した十二の表とグラフ」 can be read as twelve tables plus an unspecified number of charts. Twelve is the combined total.  
  Proposed fix: 「公開した十二の表とグラフをダウンロードします。そのうえで、十二すべてを」を「公開した表とグラフを合わせて十二点ダウンロードします。そのうえで、その十二点すべてを」に置き換えます。
- **F3** (major, segment 14): 「検定を実行したデータ」 narrows “the data the tests were run on” to data used for formal statistical tests. The English does not specify that kind of test.  
  Proposed fix: あなたがダウンロードしたデータが、研究のテストに使われたデータと同じであること。
- **F4** (major, segment 22): 「検定結果」 makes “test results” specifically the results of formal statistical tests, a restriction not present in the English.  
  Proposed fix: テスト結果
- **F5** (major, segment 24): 「検定コード」 and 「検定に使ったもの」 both narrow the study's tests to formal statistical tests.  
  Proposed fix: 「検定コードの指紋」を「テスト用コードの指紋」に、「検定に使ったものと同じテーブル」を「テストに使ったものと同じテーブル」に置き換えます。
- **F6** (critical, segment 24): 「変わっていれば、指紋はまったく違うものになります」 reads as a general rule. The English asks the reader to imagine that one count in this particular table had been different and states what the fingerprint would then have been.  
  Proposed fix: 仮にこのテーブルのカウント値が一つでも変わっていたとすれば、指紋はまったく異なる値になるはずです。
- **F7** (major, segment 26): 「検定スクリプト」 and 「検定にタイムスタンプを付ける理由」 imply formal statistical hypothesis testing where the English says only “test script” and “tests.”  
  Proposed fix: 「研究の検定スクリプト」を「研究のテスト用スクリプト」に、リンク後の「[検定にタイムスタンプを付ける理由]」を「[テストにタイムスタンプを付ける理由]」に置き換えます。
- **F8** (critical, segment 29): 「再構築できなくなった公開グラフは一週間以内に見つかります」 phrases detection within a week as a categorical assurance. The English gives it as the consequence if a published chart were to stop rebuilding.  
  Proposed fix: 仮に公開済みのグラフを再構築できなくなった場合は、一週間以内にその問題が見つかることになります。
- **F9** (major, segment 34): 「作り直している研究」 can suggest that the study itself is being revised or conducted again. The English refers to reproducing its published results from the existing materials, not to conducting a new study.  
  Proposed fix: このページでは、この研究の結果を再現する手順を一つずつ示しています。

## Could not verify

- The destination pages were not supplied, so their official titles and the consistency of the bracketed translations across pages could not be checked.
- The script and sample output introduced in segments 20–21 were not included, so those blocks could not be reviewed.
