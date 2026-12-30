# Translation review: /de/podcast/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `23cd37c56d7419a6091d45e3b7875a5f7279fdf9ff33e842ad031f8678335835`; 16209 tokens in, 5082 out; about $0.04.

## Verdict

Publish as a labelled translation only after the fixes below. The fee headline blurs a comparison of shares, and the headline about large coins can be read as reporting an absolute decline rather than a narrowing gap.

## Findings

- **F1** (major, segment 2): „Einer offengelegten KI-Stimme“ makes it sound as though the voice itself was made public. The disclosure is that the narration uses AI.  
  Proposed fix: Hören Sie sich veröffentlichte Studien von The Economic Node im Originalwortlaut an. Eine als solche gekennzeichnete KI-Stimme liest die Studien vor; Transkripte stehen zur Verfügung.
- **F2** (critical, segment 12): „Tragen … weit mehr Gebühren als Wert“ can mean that the fees exceed the value of the coins. The finding compares the share of fees attributable to small coins with their share of the value.  
  Proposed fix: Auf kleine Bitcoin-Coins entfällt ein weit größerer Anteil an den Gebühren als am Gesamtwert
- **F3** (major, segment 12): „Kleine Coins“ is the first use of „Coins“ on the page but does not explain that a coin is a separate piece of bitcoin, not a whole bitcoin or a separate currency.  
  Proposed fix: At first use, write „kleine Bitcoin-Coins (einzelne Teilbeträge von Bitcoin)“.
- **F4** (major, segment 14): „Ausgegeben“ first appears without the required gloss. A reader can take the question to be about purchases or payments rather than movements on the blockchain.  
  Proposed fix: Wurde Bitcoin nach einer Stunde häufiger als üblich ausgegeben (also auf der Blockchain bewegt, nicht unbedingt als Zahlung)?
- **F5** (major, segment 16): „Bitcoins Miner könnten gemeinsam bremsen“ drops the object of „slow it down“. It can mean that the miners could cut back their own activity, without saying what they could slow down.  
  Proposed fix: Bitcoins Miner könnten das Netzwerk gemeinsam verlangsamen. Haben sie das getan?
- **F6** (critical, segment 18): „Zuletzt weniger“ can mean that fewer large coins were spent, or that they were spent less often in absolute terms. „Less so lately“ refers to a smaller difference, not necessarily a decline in spending frequency.  
  Proposed fix: 2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch gegen Ende des Zeitraums war der Unterschied geringer
- **F7** (major, segment 19): „Mehr oder weniger ausgegeben“ naturally reads as a comparison of the amount of bitcoin spent. The English headline is ambiguous on its own, but the linked study’s URL points to spending frequency.  
  Proposed fix: If the headline refers to frequency, use „Wird Bitcoin heute häufiger oder seltener ausgegeben als früher?“

## Could not verify

- Whether segment 19’s headline refers to spending frequency or the amount of bitcoin spent. The link path suggests frequency, but the study text was not provided.
- Whether the podcast’s link labels match the canonical English titles of the linked studies. The linked pages were not provided.

## Minimal-diff review, 2026-12-28

Segments [12, 16] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The title in segment 12 needs to make clear that “tiny” refers to the amount of bitcoin in each coin. Segment 16 has no critical or major issues.

- **F8** (major, segment 12): “winzige Coins” leaves a standalone reader to guess what is tiny. “Bitcoin” modifies “Signaturen,” but the title does not explain that the coins are separate pieces of bitcoin containing very small amounts.  
  Proposed fix: Replace the linked title with “Würden neue Bitcoin-Signaturen mehr kosten, als in Coins (einzelnen Stücken Bitcoin) mit sehr kleinem Betrag steckt?”

## Minimal-diff review, 2026-12-29

Segments [12] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The German title is faithful, but it needs to be part of the study link.

- **F9** (major, segment 12): The German title, “[Eine Adresse erhält zweimal Bitcoin: Stimmen die Dollarwerte überein?]”, sits outside the study link. Readers cannot click the German title, and the link text on its own is English-only.  
  Proposed fix: <a class="pt" href="/research/repeated-bitcoin-amounts-keep-their-dollar-value-more-often/">An address gets bitcoin twice: do the dollar values match? [Eine Adresse erhält zweimal Bitcoin: Stimmen die Dollarwerte überein?]</a>
