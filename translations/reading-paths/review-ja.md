# Translation review: /ja/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `32924bd1f498a6f59245c25de0d2c7e9060885659edff87bb0e20cf77330b5cc`; 14743 tokens in, 7024 out; about $0.05.

## Verdict

Only after the fixes below. The translation overstates the dollar-rounding result, weakens a statement about what the studies can establish, and turns a comparison of fee rates into a claim about how they vary with block speed.

## Findings

- **F1** (critical, segment 2): 「分からないこと」 can mean what is not yet known. The English specifically says what the studies cannot show.  
  Proposed fix: 初めての方へ。「ビットコインは使われるのか、貯められるのか」といった、お金についての素朴な問いから始め、私たちの研究で何が分かったのか、また、その研究からは何を判断できないのかをご覧ください。
- **F2** (major, segment 6): 「ビットコインに詳しくなくても」 says detailed knowledge is unnecessary but leaves open whether readers need some prior knowledge. The English says they do not.  
  Proposed fix: ビットコインについて事前に何も知らなくても、読み進められます。
- **F3** (major, segment 7): 「リーディングパス」 is an unexplained label in a navigation prompt. It does not tell a general reader that they can find a guide to which studies to read.  
  Proposed fix: 研究を読むためのガイドを探す
- **F4** (major, segment 8): 「チェーンが示すもの」 leaves the subject of the filter unclear to a reader who does not already know that 「チェーン」 refers to Bitcoin’s public record.  
  Proposed fix: Replace only the button text 「チェーンが示すもの」 with 「ビットコインの公開記録から分かること」.
- **F5** (major, segment 17): 「パス」 does not plainly identify the reading guide, and 「証明された手順の連なり」 sounds like a validated procedure. The point is that the suggested order is not a sequence in which each study proves a step needed by the next.  
  Proposed fix: <b>ガイドの使い方。</b>番号は読む順番の目安であり、一つずつ証明を積み重ねる順番を示すものではありません。各研究はそれぞれ独立しています。
- **F6** (major, segment 20): 「どのくらいの大きさか」 leaves open whether size means the amount of bitcoin or the size of the data. The English refers to the amount in each coin.  
  Proposed fix: 私たちに見えるのは人ではなくコインだけです。コインがどのくらいの頻度で動き、それぞれにどれだけのビットコインが含まれているかが分かります。
- **F7** (critical, segment 39): 「偶然では説明できない形で米ドルで切りのよいものは100件につき約2.7件」 presents the figure as a count of amounts that can individually be ruled out as chance. It is an estimated excess over the number expected by chance. 「その多く」 also leaves unclear that most of that excess is below the lower threshold.  
  Proposed fix: 10,000米ドル未満に相当するビットコインの金額では、米ドルに換算すると切りのよい金額が、偶然にそうなると見込まれる件数より100件あたり約2.7件多く、その超過分の大半は3,000米ドル未満に相当する金額に見られます。ユーロ、人民元、円、ポンドでは、このような傾向はほとんど、またはまったく見られません。
- **F8** (critical, segment 41): 「何を基準に考えているか」 broadens the limitation to the sender’s general frame of reference and loses the specific point that the data do not reveal which currency the sender thinks in.  
  Proposed fix: 送り手がどこに住んでいるか、どの通貨を基準に金額を考えているか、ドルを選んだのが人かソフトウェアかは、これでは分かりません。
- **F9** (major, segment 44): 「自分の取り分以上」 suggests paying more than the share users receive, rather than bearing a disproportionate share of the fee burden.  
  Proposed fix: 小口の利用者は、手数料を不相応に多く負担することになるのでしょうか。
- **F10** (major, segment 50): 「小さなコイン」 can be read as small in size rather than low in bitcoin amount. In a section on fees and limited block space, that can be mistaken for a claim about data size.  
  Proposed fix: <b>このガイドに入っている理由：</b>少額のコインがどのくらいの頻度で使われるかを示しています。使うたびに手数料がかかりますが、この研究は手数料を測っていません。
- **F11** (major, segment 55): 「マイニング難易度のリセット」 can suggest that difficulty is restored to an initial setting. The standalone title refers to a difficulty adjustment.  
  Proposed fix: ［マイナーにはビットコインの採掘難易度の調整を操作する誘因があるが、実際にそうした兆候はない］
- **F12** (critical, segment 56): 「記録された時刻のずれ」 can describe ordinary timestamp discrepancies. The English reports how little the recorded times were shifted, not how accurate the timestamps were.  
  Proposed fix: ブロックの生成ペースに意味のある低下は見られず、記録された時刻がずらされた幅もごくわずかでした。
- **F13** (major, segment 57): 「二週間ごとの難易度のリセット」 can be read as a return to a starting difficulty every two weeks. The study tests whether miners manipulated the periodic adjustment.  
  Proposed fix: <b>このガイドに入っている理由：</b>マイナーが協力して、二週間ごとの採掘難易度の調整を操作したかどうかを検証しています。
- **F14** (critical, segment 60): 「遅いときほど」 says that the slower blocks came, the higher the fee rate. The English only says fee rates were higher when blocks came more slowly; it does not assert a graded relationship.  
  Proposed fix: ブロックが生成されるペースが遅かったときは、手数料率が高くなっていました。
- **F15** (major, segment 62): 「一致するパス」 does not tell readers what their search failed to find. 「パス」 can be read as a technical path rather than a reading guide.  
  Proposed fix: 検索条件に合うガイドはありません。もっと短い言葉でお試しいただくか、<a href="/contact/">知りたいことをお知らせください</a>。
- **F16** (major, segment 68): 「一つずつ、新しい発見を。」 turns the way the project builds understanding—one finding at a time—into a separate promotional fragment about new discoveries. It also replaces the fixed term 「知見」.  
  Proposed fix: ビットコインを通じて、一つひとつの知見からお金への理解を深めます。新しい研究はメールでお届けします。<a href="/feed.xml">RSS</a>や<a href="/subscribe/">当サイトのほかの配信チャンネル</a>でもお読みいただけます。

## Could not verify

- Whether the separately translated tooltip attributes in segments 9–11 are inserted into the rendered buttons in segment 8.
