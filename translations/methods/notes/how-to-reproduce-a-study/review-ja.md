# Translation review: /ja/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `514fbdf676011adc4ac8903780508b6d8476170f0abd41e0696201e35cd2b25f`; 6828 tokens in, 3354 out; about $0.02.

## Verdict

Only after the fixes below. The translation should make clear what readers can submit after a replication, which fingerprints the study records, and that the automatic check itself runs without network access.

## Findings

- **F1** (major, segment 12): 「追試を私たちに送る」 literally asks readers to send the act of replication, rather than a report of it.  
  Proposed fix: 追試の報告を私たちに送る方法は、<a href="/challenge/">異議申し立てページ</a>に書いてあります。
- **F2** (major, segment 21): 「検定コードと使用した外部の価格ファイルの指紋」 can be read as saying that study.json records the test code itself and only the price files’ fingerprints. The English says it records fingerprints of both.  
  Proposed fix: 検定コードの指紋、使用した外部の価格ファイルの指紋、そして走査したブロックの範囲（0から979,414まで）も併せて記録しています。
- **F3** (major, segment 26): 「ネットワークなしの新しいフォルダー」 makes the lack of network access sound like a property of the folder rather than a condition under which the check runs.  
  Proposed fix: このチェックは、研究やその研究を構築するツールへの変更が提案されるたびに、サイトを更新する前には毎回、また何も変わっていなくても毎週月曜日に、新しいフォルダーで、ネットワーク接続のない環境で実行されます。

## Could not verify

- The script and sample output referred to in segments 17–18 were not supplied, so their preservation in the translation could not be checked.
