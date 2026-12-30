# Translation review: /de/subscribe/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f03bf362939275023baecc5075033a6bcd9a3ac82f809bd853588c0b7c45d33f`; 12241 tokens in, 1011 out; about $0.03.

## Verdict

Only after the fix below. The German version should preserve the English source’s explicit statement about which version is official.

## Findings

- **F1** (major, segment 21): “Die englische Version ist die maßgebliche” says the English version takes precedence, but does not state that it is the official version.  
  Proposed fix: Die englische Version ist die offizielle Fassung.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [2, 4, 7, 17] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The podcast description should make clear that the AI-generated voice reads the published text itself.

- **F2** (major, segment 17): “Nach ihrem veröffentlichten Text” can suggest a narration based on the published text rather than a reading of the text itself.  
  Proposed fix: Eine KI-generierte Stimme liest den veröffentlichten Wortlaut jeder Studie vor. <a href="/podcast/">Über den Podcast</a>.

## Minimal-diff review, 2026-12-30

Segments [2, 4] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The description narrows one promise and omits another, and the body turns an open comparison about Bitcoin spending into a question specifically about frequency.

- **F3** (critical, segment 2): “Keine Kursprognosen” rules out price forecasts, but “price views” includes other assessments of the price. It also omits the promise never to send trading signals.  
  Proposed fix: Wir verschicken weder Einschätzungen zum Bitcoin-Kurs noch Handelssignale.
- **F4** (major, segment 2): In the standalone description, “ausgegeben wird” lacks the required first-use gloss. Readers could take it to mean that the newsletter measures purchases rather than movements of bitcoin.  
  Proposed fix: jeden Montag eine kurze E-Mail dazu, wie Bitcoin ausgegeben wird (also weiterbewegt wird, nicht unbedingt als Zahlung) und was Gebühren kosten.
- **F5** (major, segment 4): “Erkenntnis für Erkenntnis” reads as one insight at a time rather than one research finding at a time. The fixed term for a research finding is “Befund”.  
  Proposed fix: Geld durch Bitcoin verstehen, Befund für Befund.
- **F6** (major, segment 4): “seltener ausgegeben” makes frequency the measure, but “spent less” does not specify whether the comparison concerns frequency or how much bitcoin was moved. The first use of “ausgegeben” in the body also needs the movement gloss so that readers do not infer purchases.  
  Proposed fix: etwa ob Bitcoin weniger ausgegeben wird als früher (mit „ausgegeben“ ist gemeint, dass Bitcoin weiterbewegt wird, nicht unbedingt als Zahlung).
