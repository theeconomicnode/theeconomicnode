# Translation review: /ja/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c1e1c0854edce11142a4d906068bf53ac9d60d60348c8d52259989f340cd296b`; 41666 tokens in, 8331 out; about $0.08.

## Verdict

Only after the fixes below. The Japanese needs to preserve the age-only comparison, make the BTC-weighted denominator clear, and distinguish descriptive figures and possible explanations from tested findings.

## Findings

- **F1** (critical, segment 2): 「その低下のどれだけが高齢化によるものか」 drops “just” and does not name what aged. The unresolved question is how much of the decline the change in coin ages alone explains.  
  Proposed fix: ビットコイン全体では使われる割合が下がっていますが、その低下のどれだけをコインの年齢構成の変化だけで説明できるかは、まだ分かっていません。
- **F2** (major, segment 16): 「使われにくくなった」 can suggest that coins became harder to spend. “Less spending” describes a decline in use, not increased difficulty.  
  Proposed fix: コインが使われる頻度が下がったのでしょうか。それとも、コインが単に古くなったのでしょうか？
- **F3** (major, segment 39): 「四年以上経ったコインが既存のコインのビットコインに占める割合」 names coins as the numerator and BTC as the denominator. The 21% and 39% are shares of the BTC amount, not of the coin count.  
  Proposed fix: 既存のコインに含まれるビットコインの総量のうち、作成から四年以上経ったコインに含まれる分は、2016 年には約 21%、2025 年には 39% でした。
- **F4** (major, segment 67): 「傾向を示すため」 gives the partial-year figures the specific purpose of showing a trend. The English says only that they are descriptive and not part of the test.  
  Proposed fix: 白抜きの点：2026 年12月11日までの集計値で、検定には含めていません。網掛け：検定で比較した期間。
- **F5** (major, segment 126): 「なぜ結果はこう見えるのか？」 asks for the reason directly, losing the tentative framing of “Why might the results look this way?”  
  Proposed fix: <b>このような結果になる理由として、何が考えられますか？</b>
- **F6** (major, segment 127): 「という説明のほかに」 presents a change in the types of small coins as an additional explanation. “Rather than” makes the point that a change in the mix could produce the result without comparable coins being spent sooner.  
  Proposed fix: 小口のコインについては、同じ種類のコインが以前より早く使われるようになったのではなく、作られる小口のコインの種類が変わったために、この結果が出た可能性があります（たとえば、ウォレットがお釣りを返す方法の変化や、データを運ぶコイン）。
- **F7** (major, segment 136): 「後の数か月」 can be read as the next few months after the initial weeks. “Its later months” refers more generally to a later part of the coin’s first year, without specifying a span of a few months.  
  Proposed fix: コインが作られてから最初の一年のうち、使われる時期は、最初の数週間から、作成後もっと月日がたった時期へと移ったのでしょうか？
- **F8** (major, segment 180): 「傾向を示すため」 attributes a trend-showing purpose to the 2026 figures. “2026 is descriptive” limits their role to reporting what was observed.  
  Proposed fix: 2026 年の数値は観測された内容を示すもので、検定には含めていません。

## Could not verify

- Segment 99: The English leaves the attachment of “more than all the bitcoin ever created” unclear. The Japanese takes it to mean that each starting total exceeded cumulative issuance at that point, consistent with segments 174, 224 and 285.
- Segment 189: Read literally, “instead of” puts the switch from exact quarter starts to bin-start dating, while the stated figures and the chronology in segments 98, 174 and 270 indicate the reverse. The Japanese follows that chronology; the intended wording of this English sentence needs author confirmation.
