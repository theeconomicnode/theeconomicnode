# Translation review: /ja/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-13; brief sha256 `ceeb0ffa96756eafffb4420bea8d2091e0d551219f9e4754c50366f84359f87d`; translation sha256 `db6b33edc3fbe0208b33ebbcd4070bae790976cf4c2fa8e111ec729be834551f`; 6790 tokens in, 4668 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish dollar-converted amounts from dollar denomination, identify the columns and units used in the calculations, and state clearly which outputs are counted and which limitations apply to reuse.

## Findings

- **F1** (major, segment 5): 「その裏付けとなるデータ」 presents the data as corroborating the study. “The data behind it” identifies the data on which the study is based without making that additional claim.  
  Proposed fix: 私たちが公開するすべての研究には、その研究の基になったデータが付いており、どんな目的にも無料で使えます。
- **F2** (major, segment 15): 「書かれた当時の数字」 identifies the figures by when the code was written. The English identifies them by the dataset version the code was written to use, regardless of when it was written.  
  Proposed fix: バージョン1を指すコードは、対象としていたバージョン1の数字を返し続けます。
- **F3** (critical, segment 17): 「列が二種類あります」 says there are two types of columns that need care. The English says two columns.  
  Proposed fix: 注意が必要な列が2つあります。
- **F4** (critical, segment 18): 「10,000以上の列の合計」 does not specify that 10,000 is a threshold in sats for the unit each column represents. It can be read as referring to the number of columns or to their counts.  
  Proposed fix: 「10,000 satsの倍数」は、10,000 sats以上の単位に対応する列の件数を合計したもので、「1,000 satsの倍数」はそれに <code>btc_round_1000</code> の件数を加えたものです。
- **F5** (major, segment 19): 「ドル建ての切りのよさ」 can be read as roundness in amounts denominated in dollars. The calculation instead uses the dollar-converted values of Bitcoin outputs.  
  Proposed fix: ドル換算額が切りのよい値に近い割合は、偶然その値に近づく分を差し引いて補正します。
- **F6** (critical, segment 22): In F1, 「3.9%がドル建てで切りがよく」 can be read as saying that 3.9% of the outputs were dollar-denominated and had round amounts. The finding concerns roundness after conversion to dollars, not the currency in which the amounts were originally set.  
  Proposed fix: ドル換算で切りのよい金額に該当する割合は3.9%（偶然の分を差し引いた値）で、10,000 sats単位で切りのよい出力の割合は2.0%でした。
- **F7** (major, segment 29): 「研究の完全な再現手順」 says the notebook contains instructions for reproducing the study. The English says the complete reproduction itself is published as a notebook.  
  Proposed fix: ノートブックがよければ、研究全体を再現する <a href="https://jupyter.org/">Jupyter</a> ノートブックも公開しており、データセットの README からリンクしています。
- **F8** (critical, segment 34): 「お釣りを含む出力を数え」 can be read as saying the table counts only outputs that contain change. The English says that change outputs are included among the outputs counted.  
  Proposed fix: このテーブルでは、お釣り用の出力も含めて出力を数え
- **F9** (major, segment 34): 「それを基に作るもの」 leaves the referent unclear after mentioning the study and its section. The caveat applies to anything built from the data.  
  Proposed fix: 研究の「示していないこと」の節にある限界は、このデータを基に作るものすべてに当てはまります。

## Could not verify

- The Python, DuckDB SQL, and R code blocks are not included, so their preservation in the translation could not be checked.
- The cited study’s Japanese text is not supplied, so the exact heading corresponding to “What it doesn't show” could not be checked.
