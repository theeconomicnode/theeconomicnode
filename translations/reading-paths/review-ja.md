# Translation review: /ja/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a1f4ed0c683b472dd9ee59828de1f80ae5c2f300c539b61c4028813c05c56cdc`; 9771 tokens in, 8403 out; about $0.05.

## Verdict

Only after the fixes below. The Japanese changes some comparisons and limitations, and several passages obscure what was measured.

## Findings

- **F1** (major, segment 2): 「研究を短くまとめた一覧」 reads as a list of condensed studies. The English says the list itself is short.  
  Proposed fix: お金としてのビットコインに関する問いから始めましょう。各リーディングパスでは、その問いに関わる当サイトの研究を短い一覧にし、それぞれが見いだしたことと示していないことを添えています。
- **F2** (critical, segment 5): 「示していないこと」 means what the studies do not show, not what they cannot show. This weakens the limitation.  
  Proposed fix: 下の問いから一つ選び、関連する研究と、各研究が見いだしたこと、各研究では示せないことをご覧ください。
- **F3** (major, segment 13): 「どちらで数えている」 does not make clear that the question is which currency people use as the unit for reckoning amounts, not what they count.  
  Proposed fix: <a href="#dollars">人々はビットコインとドルのどちらを単位にして金額を計算しているのか？</a>
- **F4** (critical, segment 17): 「よく動く」 means the small coins move often, whereas the English says they move more often.  
  Proposed fix: ［ビットコインでは少額のコインがより頻繁に動く一方、全体では動く頻度が下がっている］
- **F5** (critical, segment 18): 「古いコインが増えた」 introduces an increase in the number of old coins. The unresolved question is how much of the overall decline can be explained by coins simply being older.  
  Proposed fix: ビットコイン全体で使われる頻度が下がったうち、単にコインが古くなったことでどの程度説明できるかは、まだ分かっていません。
- **F6** (critical, segment 20): 「三か月ごとの期間」 describes a three-month cadence without clearly saying that each observation window lasts three months. 「当サイトの研究」 can also make this study-specific limitation sound site-wide.  
  Proposed fix: <b>示していないこと：</b>この研究では、各三か月間の開始時点で存在するコインだけを追跡し、その期間中に作られたコインは対象に含めていません。
- **F7** (major, segment 21): 「速く動く」 describes the coins as fast without making the comparison in “move faster” explicit.  
  Proposed fix: ［ビットコインでは額の大きいコインのほうが頻繁に動くが、その差は縮まった］
- **F8** (critical, segment 22): 「2014–19年以降」 can be read as dating the start of a trend after 2014–19, rather than using 2014–19 as the reference period for the size of the gap.  
  Proposed fix: その差は2014–19年の期間と比べて大きく縮まりました。
- **F9** (critical, segment 26): 「ビットコインの主な区切りのよい単位よりも、ドルで区切りのよい金額であることのほうが多い」 compares units with a frequency. Both sides should count amounts that meet the respective roundness criterion. 「少なくなった」 can also be read as a fall in the absolute count rather than in how common those amounts are.  
  Proposed fix: ビットコインのネットワークに記録された金額のうち、少額のものでは、現在、ドルで区切りのよい金額のほうが、ビットコインの主な区切りのよい単位に合う金額よりも多くなっています。主な理由は、ビットコインで区切りのよい金額が以前よりはるかにまれになったことです。
- **F10** (major, segment 29): 「どちらで数えている」 does not make clear that the question is which currency people use as the unit for reckoning amounts, not what they count.  
  Proposed fix: 人々はビットコインとドルのどちらを単位にして金額を計算しているのか？
- **F11** (critical, segment 32): 「ビットコインの主な区切りのよい単位よりも、ドルで区切りのよい金額であることのほうが多い」 compares units with a frequency. Both sides should count amounts that meet the respective roundness criterion. 「少なくなった」 can also be read as a fall in the absolute count rather than in how common those amounts are.  
  Proposed fix: ビットコインのネットワークに記録された金額のうち、少額のものでは、現在、ドルで区切りのよい金額のほうが、ビットコインの主な区切りのよい単位に合う金額よりも多くなっています。主な理由は、ビットコインで区切りのよい金額が以前よりはるかにまれになったことです。
- **F12** (major, segment 38): 「ブロックが遅くなる」 can suggest slower processing of individual blocks. The title refers to blocks being produced less frequently.  
  Proposed fix: ［ビットコインのブロック生成の間隔が長くなると、手数料が上がる］
- **F13** (critical, segment 39): 「ブロックが10%遅く来た」 can read as an individual block arriving late, rather than a 10% slower block pace. 「トランザクションがいちばん大きく動きました」 makes the transactions themselves move; the change was in their fee rates.  
  Proposed fix: 2016年から2024年の間に、ブロックの生成ペースが10%遅いとき、典型的な手数料率は約36%高く、最も安いトランザクションで手数料率の上昇が最も大きくなりました。
- **F14** (major, segment 40): 「ブロックがいつもより遅く来た」 can suggest that individual blocks arrived late. The finding concerns a slower-than-usual pace of block production.  
  Proposed fix: <b>このパスに入っている理由：</b>ブロックの生成ペースが通常より遅いときに手数料率が上がり、その上昇が最も安いトランザクションで最も大きかったことを示しています。
- **F15** (critical, segment 41): 「空きを留保する」 can mean reserving space for later use. The limitation concerns pools deliberately leaving some block space unused.  
  Proposed fix: <b>示していないこと：</b>マイニングプールがブロックの容量の一部を意図的に空けておくことは決してない、とは示せません。また、一つのプールがそうしても、その影響がこれらの集計値に表れるとは限りません。
- **F16** (critical, segment 42): 「よく動く」 means the small coins move often, whereas the English says they move more often.  
  Proposed fix: ［ビットコインでは少額のコインがより頻繁に動く一方、全体では動く頻度が下がっている］
- **F17** (critical, segment 43): 「古いコインが増えた」 introduces an increase in the number of old coins. The unresolved question is how much of the overall decline can be explained by coins simply being older.  
  Proposed fix: ビットコイン全体で使われる頻度が下がったうち、単にコインが古くなったことでどの程度説明できるかは、まだ分かっていません。
- **F18** (critical, segment 45): 「三か月ごとの期間」 describes a three-month cadence without clearly saying that each observation window lasts three months. 「当サイトの研究」 can also make this study-specific limitation sound site-wide.  
  Proposed fix: <b>示していないこと：</b>この研究では、各三か月間の開始時点で存在するコインだけを追跡し、その期間中に作られたコインは対象に含めていません。
- **F19** (critical, segment 49): 「マイニングのリセット」 can suggest that mining itself resets, and 「実行している兆候はない」 can be read as no sign that miners carry out the reset. The title says there is no sign that miners act on the incentive to manipulate the difficulty reset.  
  Proposed fix: ［マイナーにはビットコインのマイニング難易度のリセットを操作する誘因があるが、実際にそうした兆候はない］
- **F20** (critical, segment 50): 「二週間ごとの期間235回」 makes 235 sound like a count of recurrences rather than the number of two-week periods examined. 「目立って」 means noticeably, whereas “meaningfully” concerns whether the slowdown was substantive.  
  Proposed fix: 2009年以降の二週間の区間を235件調べましたが、マイナーが共同で操作した兆候は見つかりませんでした。難易度のリセット前にブロックの生成ペースが実質的に低下することはなく、記録された時刻もごくわずかしかずらされていませんでした。
- **F21** (major, segment 51): 「難易度のリセットを曲げた」 is an unclear literal rendering of “bend.” The test concerns whether the miners jointly manipulated the reset.  
  Proposed fix: <b>このパスに入っている理由：</b>マイナーが協力して、二週間ごとの難易度リセットを操作したかどうかを検証しています。
- **F22** (major, segment 53): 「ブロックが遅くなる」 can suggest slower processing of individual blocks. The title refers to blocks being produced less frequently.  
  Proposed fix: ［ビットコインのブロック生成の間隔が長くなると、手数料が上がる］
- **F23** (critical, segment 54): 「ブロックが10%遅く来た」 can read as an individual block arriving late, rather than a 10% slower block pace. 「トランザクションがいちばん大きく動きました」 makes the transactions themselves move; the change was in their fee rates.  
  Proposed fix: 2016年から2024年の間に、ブロックの生成ペースが10%遅いとき、典型的な手数料率は約36%高く、最も安いトランザクションで手数料率の上昇が最も大きくなりました。
- **F24** (critical, segment 56): 「空きを留保する」 can mean reserving space for later use. The limitation concerns pools deliberately leaving some block space unused.  
  Proposed fix: <b>示していないこと：</b>マイニングプールがブロックの容量の一部を意図的に空けておくことは決してない、とは示せません。また、一つのプールがそうしても、その影響がこれらの集計値に表れるとは限りません。
- **F25** (major, segment 59): 「パスは増えます」 says the number of paths grows. The English says an existing path grows as a new study is added.  
  Proposed fix: 新しい研究が公開されると、該当するパスにその研究が加わります。
- **F26** (major, segment 60): 「足りない問いはありますか？」 can sound like a question about whether there are enough questions. The reader is being asked whether a question they want to ask is missing from the list.  
  Proposed fix: 一覧にない問いはありますか？<a href="/contact/">どんなことを尋ねたいか、お知らせください。</a>

## Could not verify

- Segments 39 and 54 do not define whether “10% slower” is computed from the block-arrival rate or the time between blocks, or how “cheapest transactions” are classified. The proposed wording does not select a definition.
