# Translation review: /ja/work-with-us/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-27; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `32942eabdc47eef55ca2a3422efa803d4c7a61bab8f1ec5bda72cad506241bc1`; 18789 tokens in, 10604 out; about $0.07.

## Verdict

Only after the fixes below. The Japanese changes the page’s purpose in the title, drops qualifications about possible risks and the use of confidential data, and introduces material ambiguities in the publication rules and the sample findings.

## Findings

- **F1** (major, segment 1): 「お問い合わせ」 means “Contact us.” As a standalone title, it presents the page as a general contact page rather than an invitation to commission work.  
  Proposed fix: ビットコイン経済に関する調査・助言のご依頼
- **F2** (major, segment 2): 「ビットコイン市場と経済の仕組みについて」 names broad topics but does not say that the research investigates how the markets and economic mechanisms work.  
  Proposed fix: ビットコインの市場がどう動き、その経済の仕組みがどう機能するかを、独立した立場で研究しています。公開ブロックチェーンのデータを使った独自調査をご依頼いただけます。
- **F3** (major, segment 3): 「お問い合わせ」 labels the heading as general contact rather than an invitation to engage the research team.  
  Proposed fix: ビットコイン経済に関する調査・助言のご依頼
- **F4** (critical, segment 4): 「弱点やリスクがどこにあるか」 treats the weak points and risks as established, dropping “may be.” In 「それがどう変化しているか」, 「それ」 can also point to the risks or activity rather than Bitcoin.  
  Proposed fix: 市場や価格がどう動くか、ビットコイン上でどのような活動が行われているか、どこに弱点やリスクがあり得るか、そしてビットコインがどう変化しているかを扱います。
- **F5** (critical, segment 5): 「適切で範囲に合意できる場合」 requires only that agreement on scope be possible. The English requires actual agreement, in the scope, to use the client’s confidential data.  
  Proposed fix: 私たちは、オンチェーン（ビットコインのブロックチェーン上）の証拠を使って調査します。お客様ご自身の機密データは、その使用が適切であり、調査範囲を定める際に使用について合意した場合に使います。
- **F6** (major, segment 6): 「データ、指標、公表済みの分析を使った問い」 makes those materials part of how the question was framed, rather than materials the team can use to investigate it.  
  Proposed fix: すでにお持ちのデータ、指標、公表済みの分析を使って問いを調査し、根拠となる証拠が何を裏づけられるかをお伝えできます。
- **F7** (major, segment 6): 「書面の範囲に」 suggests the extent of the document, and 「公表されたとおりに結果を評価」 can suggest following a published evaluation procedure rather than assessing the published result as it stands.  
  Proposed fix: 元のデータや手法が入手できない場合は、再構築するのか、再現するのか、それとも公表済みの結果をそのまま評価するのかを、調査範囲を定める書面に明記します。
- **F8** (major, segment 8): 「独立した証拠に基づく答え」 makes the evidence independent. In the English, the answers are independent and evidence-based.  
  Proposed fix: ビットコインの経済について、証拠に基づく独立した答えを求める個人や組織が対象です。
- **F9** (major, segment 12): 「使用（コインが使われること）」 is circular. It defines neither “coin” at first use nor “spending” as movement on the blockchain that need not be a payment. 「問いを独自の研究として行います」 also makes the question, rather than the study, the thing carried out.  
  Proposed fix: 手数料、コイン（ビットコインの個別のまとまり）の使用（ブロックチェーン上での移動を指し、必ずしも支払いではありません）、供給、市場構造など、ビットコイン経済に関する問いを独自に研究します。
- **F10** (major, segment 14): 「チェーンに対する私たち自身の分析」 leaves the first bare use of 「チェーン」 unexplained and makes the object of analysis harder to identify than in the surrounding Bitcoin context.  
  Proposed fix: チェーン（ビットコインのブロックチェーン）を私たち自身で分析し、調査範囲を定める際に使用に合意した場合はその他のデータも使って検証します。証拠が何を裏づけ、何を捉えきれず、何を示せないかをお伝えします。
- **F11** (major, segment 14): 「それらとどう連携できるか」 suggests integration or coordination with external tools. The link is about using the reader’s existing data or metrics in the investigation.  
  Proposed fix: <a href="/work-with-us/your-metrics/">そのデータや指標を調査にどう活用できるかをご覧ください</a>。
- **F12** (major, segment 17): 「推測したこと」 can mean guesses, the same word used for the guesses disclaimed in segment 72. Here the English distinguishes direct observation from inference.  
  Proposed fix: 直接観察したことと、観察結果から推論したことは分けて扱い、ブロックチェーンでは答えられない点を明記します。
- **F13** (major, segment 19): 「書面の範囲に双方が署名」 makes it sound as though the parties sign the extent of a document. They sign the document that sets the scope and records the fixed fee and delivery date.  
  Proposed fix: 調査範囲を定め、固定料金と納品日を明記した書面に双方が署名するまで、作業は開始しません。
- **F14** (major, segment 22): 「手法は短い方法ノートに記します」 says the note documents only the method, leaving out the bounded set of measures from the documented setup.  
  Proposed fix: 明確に定めた一つの問いに、一つの手法と厳密に限定した指標を使って答えます。使用する手法と指標は、短い方法ノートに明記します。
- **F15** (major, segment 25): 「難易度のリセット前に減速」 can suggest that difficulty is cleared or reset to an initial value, and does not make clear that the slowdown concerns mining.  
  Proposed fix: <span class="who">研究者</span>「採掘難易度が調整される前に、マイナーの採掘ペースは落ちますか？」
- **F16** (major, segment 33): 「額の大きいコイン」 drops Bitcoin from a question the reader may encounter on its own. 「コインほど…ロックを使う」 also makes the coins the users of the locks rather than the objects being examined.  
  Proposed fix: <span class="who">企業</span>「ビットコインのコインは、金額が大きいほど、複数の鍵を使うロックが設定されている割合が高いのでしょうか。その関係はこれまでどう変わってきましたか？」
- **F17** (major, segment 41): 「ドルのキリのよい値により近く並びますか」 suggests amounts arranged in a sequence and obscures the comparison of how close the converted amounts are to round values in each currency.  
  Proposed fix: <span class="who">研究者</span>「ビットコインの金額を各通貨に換算したとき、切りのよい金額への近さは、他の通貨よりドルのほうが大きいのでしょうか？」
- **F18** (critical, segment 42): 「過去の何年で」 does not clearly ask for a count of qualifying years. The question is how many past years had fees that would have covered the next cut in a counterfactual comparison, not which year a cut was actually covered or how long coverage took.  
  Proposed fix: <span class="who">ファンド</span>「ビットコインでは、マイナーに支払われるブロック補助金（新規のビットコイン）がおよそ四年ごとに削減されます。過去の各年の手数料を次回の削減分に充てると仮定すると、その削減分を補えた年はいくつありますか？」
- **F19** (major, segment 45): 「依頼された研究の問いの例」 can present the sample as a question actually commissioned by a client. The English describes it as an example of the kind of question commissioned research addresses, without establishing the sample’s provenance.  
  Proposed fix: サンプル報告書 · 依頼研究で扱う問いの例
- **F20** (major, segment 46): 「額の大きいコイン」 omits Bitcoin from the featured question, and 「コインほど…鍵の構成を使う」 turns an observable locking arrangement into something the coins actively use.  
  Proposed fix: <strong>「ビットコインのコインは、金額が大きいほど、より複雑な鍵の構成でロックされていることが多いのでしょうか。その関係は時間とともにどう変わっていますか？」</strong>
- **F21** (major, segment 47): 「コインの大きさ」 can be read as physical or data size, especially beside a technical reference to lock arrangements. The relationship is with the amount in each coin.  
  Proposed fix: そのため、コインの金額とロックの構成との間に観察できる関係を調べるものであり、個人や機関が保有分をどう守っているかを直接測るものではありません。
- **F22** (critical, segment 49): 「複数の鍵によるロックは約1ビットコインまで増え」 can report a rise in the number of locks rather than in the share of coins showing one. 「ドル建ての額」 can also imply that the coins were denominated in dollars, rather than grouped by their value in dollars.  
  Proposed fix: コインの金額をビットコインで表すと、複数の鍵によるロックが見られたコインの割合は、約1ビットコインまでは金額とともに上がり、それを超えると横ばいになりました。2020–22年には、0.1〜1ビットコインのコインの23.7%にこの種のロックが見られたのに対し、0.01ビットコイン未満のコインでは4.1%でした。ドル換算額で見ると、10,000–100,000ドルのグループでこの割合が最も高くなりました（2020–22年は28.9%）。
- **F23** (critical, segment 51): 「見えにくくなることがある」 says some locks may be harder to see. “Can hide” says they may not be observable at all, which is why the measured gap cannot establish a decline in use.  
  Proposed fix: 2023–25年には差が縮まりましたが、新しい形式のコインではマルチシグのロックの一部が観察できないことがあるため、この変化をマルチシグの利用が減ったという測定結果として読むことはできません。
- **F24** (major, segment 55): 「動画による…通話」 can suggest a recorded video. The deliverable is a live call, with a choice of audio or video.  
  Proposed fix: ご希望に応じて、報告書の内容をご説明する30分の音声通話またはビデオ通話も含まれます。通話によって結論が変わることはありません。
- **F25** (major, segment 62): 「知見を…拒否」 can mean the client is not allowed to disagree, rather than that the client lacks veto power. 「結論をあらかじめ決めたがる」 narrows the refusal policy to clients who want to decide the conclusion themselves, rather than anyone seeking a predetermined answer.  
  Proposed fix: 以下のどちらの場合も、依頼者には手法や知見を変更したり、差し止めたりする権限はありません。依頼者があらかじめ決まった答えを求める案件はお断りします。
- **F26** (critical, segment 63): In 「結果を引用または公に利用」 and 「公に述べたり、その成果を引用したり」, the public qualifier does not clearly cover citation. A reader could take a private citation to trigger immediate publication or loss of confidentiality.  
  Proposed fix: 依頼者がそれより早く、結果を公の場で引用または利用した場合は、直ちに公表します。お客様の身元と商業上の情報は秘密として扱います。依頼者の名前は出さず、依頼に関する情報として公表するのは、依頼研究であることと納品日だけです。ただし、お客様が依頼したことを公に明かしたり、その成果を公に引用したりした場合は、お客様の関与を伏せておくことはできません。
- **F27** (critical, segment 64): 「データを受け取る前に書面の範囲に記録」 leaves it unclear that both the choice of route and its documentation must happen before any client data is accepted, not just before receiving the confidential material on which the study relies.  
  Proposed fix: 依頼者からデータを一切受け取る前に、どちらの扱いを適用するかを私たちが決め、調査範囲を定める書面に記録します。
- **F28** (major, segment 64): 「公開データの研究」 can mean research about the public data itself. The reserved right is to study the same question using public data.  
  Proposed fix: 私たちは引き続き、依頼者の機密情報を使わず、自らの手法と証拠に基づき、公開データを用いて同じ問いを独自に研究できます。
- **F29** (critical, segment 67): 「私たちが公表する知見」 points to findings the team publishes or will publish. The assurance is that private advisory work does not change findings already published.  
  Proposed fix: 助言業務は依頼研究とは別のものであり、私たちの公表済みの知見を変えることはありません。
- **F30** (major, segment 70): 「この仕事に含まれないもの」 makes the link sound like a list of omitted deliverables. It points to a section about what the work does not constitute.  
  Proposed fix: 詳細：調査範囲、規模ごとの内容、この業務が監査・認証などに当たらないこと
- **F31** (major, segment 82): 「拡張報告書」 reads like the name of an upgraded or expanded version of an existing report. The deliverable is a longer report whose scope is tailored to the question and analytical work.  
  Proposed fix: 問いと分析作業に合わせて範囲を定めた、より長い報告書
- **F32** (major, segment 96): 「手法一つ」 preserves the number of methods but drops the requirement that the method be stated.  
  Proposed fix: 定義された問い一つ、明示された手法一つ、厳密に限定した指標
- **F33** (major, segment 99): 「音声または動画」 can be read as audio or recorded video rather than two formats for the optional call.  
  Proposed fix: 希望に応じた30分の通話（音声通話またはビデオ通話）
- **F34** (major, segment 103): 「この仕事に含まれないもの」 frames the section as scope exclusions. The English says the service is not an audit, certification, assurance or rating, rather than merely saying those items are not included.  
  Proposed fix: この業務は監査・認証などではありません
- **F35** (critical, segment 104): 「他者が拠り所とする意見」 describes an opinion others do rely on, rather than one signed for them to rely on. 「活動を示せるとも主張しません」 shifts the second disclaimer from not claiming to establish off-chain activity as fact to not claiming the ability to show it.  
  Proposed fix: 他の人や組織が判断の根拠とするための意見書には署名しません。また、ブロックチェーンに表れないオフチェーンの活動を、事実として確定したとは主張しません。

## Could not verify

- Whether the sample report was actually commissioned by a client. Segment 45 does not establish that.
