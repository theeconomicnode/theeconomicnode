# Translation review: /de/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `acf8808f57d8f1322eabab915602a326965180f537df38584b0e83efe5410e19`; 7956 tokens in, 1205 out; about $0.01.

## Verdict

Only after the fix below. The page description omits two points stated in the English.

## Findings

- **F1** (major, segment 2): The description ends with “Veröffentlichung von Nullergebnissen”. It omits that narrower claims are also published and that the note explains why these practices matter.  
  Proposed fix: Wie unsere Bitcoin-Studien mit Vorhersagen umgehen, die scheitern oder sich nur in engerer Form bestätigen: feste Entscheidungsregeln, die Veröffentlichung von Nullergebnissen und engeren Aussagen – und warum all das wichtig ist.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The German should distinguish movements on the blockchain from payments, make clear what the study left on the page, and state both the rounding comparison and the result that contradicted the prediction unambiguously.

- **F2** (major, segment 6): At the first supplied use of „ausgegeben“, the required gloss is missing. A general reader may understand this as payment rather than movement on the blockchain.  
  Proposed fix: Die Daten zeigten das Gegenteil: Bitcoin in großen Beträgen wurde häufiger ausgegeben als Bitcoin in kleinen Beträgen. „Ausgegeben“ heißt hier: auf der Blockchain, dem öffentlichen Bitcoin-Register, weiterbewegt, nicht unbedingt als Zahlung.
- **F3** (major, segment 6): In „und sie steht weiterhin auf der Seite“, „sie“ can refer back to „die Studie“ rather than „die gescheiterte Vorhersage“. The point is that the failed prediction remains on the study page.  
  Proposed fix: Die Studie berichtete, dass die Vorhersage falsch war. Die Vorhersage steht weiterhin auf der Seite.
- **F4** (major, segment 18): „Coins“ appears in the cited title and then in „Coins kleinerer Größe“ without a definition. A reader may take a Coin to mean one whole bitcoin rather than a separate piece of bitcoin of any size.  
  Proposed fix: Ihr erster eingefrorener Test sagte dasselbe für Bitcoin voraus: Coins (einzelne Stücke Bitcoin beliebiger Größe) mit kleinerem Betrag würden häufiger ausgegeben als solche mit größerem Betrag.
- **F5** (major, segment 22): „Gemessen an exakten Vielfachen … liegt die Dollar-Rundung … vorn“ can sound as if amounts were rounded to dollars and that rounding was measured against a benchmark. The study instead compares how often recorded amounts were already round under the dollar and bitcoin definitions.  
  Proposed fix: Bei kleinen Outputs im Jahr 2025 sind runde Dollarbeträge häufiger als Beträge, die exakte Vielfache von 10.000 sats sind. Gelten stattdessen Vielfache von 1.000 sats als rund in Bitcoin, sind nach diesem feineren Bitcoin-Maß runde Beträge in Bitcoin weiterhin häufiger als runde Beträge in Dollar.
- **F6** (major, segment 22): „10.000 sats“ is the first supplied use of „sats“, but the unit is not defined. Without the gloss, a general reader cannot place either threshold.  
  Proposed fix: At the first mention, use „10.000 sats (ein sat ist ein Hundertmillionstel eines Bitcoins)“.
- **F7** (major, segment 34): „deren erste Vorhersage das Gegenteil ergab“ attributes the opposite outcome to the prediction itself. It was the observed result that went in the opposite direction from the prediction.  
  Proposed fix: In dieser Studie zeigten die Daten das Gegenteil dessen, was die erste Vorhersage erwarten ließ.
