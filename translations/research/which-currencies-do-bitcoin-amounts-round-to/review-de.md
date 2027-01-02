# Translation review: /de/research/which-currencies-do-bitcoin-amounts-round-to/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `1f5985b84d8325ed37978609b9fbfa69fe7f5ef2806885fc90af94bae2a8b626`; 14729 tokens in, 2687 out; about $0.06.

Segments reviewed this round: [79, 106, 120, 145, 155, 373] (flagged last round or edited since; the others had no finding and were not changed).

## Verdict

Only after the fixes below. Segment 120 misstates which criterion only the euro result met, and segment 106 omits the date range from the German translation of the linked study title.

## Findings

- **F1** (major, segment 106): “Im Zeitraum des Titels” makes German readers look back to the English title for the study period instead of translating “In 2014–25” directly.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, doch zuletzt war der Unterschied kleiner]
- **F2** (critical, segment 120): “diese Untergrenze erreicht der Euro …; keine andere Zelle erreicht sie” says no other group reached the 0,1-percentage-point floor alone. The reported result is that only this euro group cleared both the floor and all 16 comparison values, as segment 155 makes explicit.  
  Proposed fix: Nur der Euro-Überschuss bei Beträgen unter 10 Tsd. $ in 2023–26 (0,19 Prozentpunkte, 95-%-Intervall 0,12 bis 0,27) lag sowohl über allen 16 Vergleichswerten als auch über der Untergrenze von 0,1 Prozentpunkten.

## Could not verify

- Whether the required first-use glosses appear at the first occurrence on the page cannot be verified from the supplied excerpts.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 6, 7, 8, 12, 15, 16, 24, 25, 27, 33, 39, 53, 66, 114, 310, 311, 312, 315, 334, 339, 368] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The German description drops a key limitation and does not clearly say that all five currencies were compared at round figures. Several chart texts also need to distinguish the measured excess from the exchange rates used to check it.

- **F3** (critical, segment 2): The description omits “Who chose is unknown.” On its own, it no longer carries the English limitation that the study cannot identify who chose the currency.  
  Proposed fix: Add: „Wer die Währung festgelegt hat, ist nicht bekannt.“
- **F4** (critical, segment 2): In “bei runden Dollar- als bei Euro-, Yen-, Pfund- oder Yuan-Werten,” the second “bei” leaves “runden” attached only to dollar figures. The English compares round figures in all five currencies.  
  Proposed fix: „2020 bis November 2026: Bitcoin-Beträge unter 10.000 $ häuften sich bei runden Dollarwerten weit stärker als bei runden Werten in Euro, Yen, Pfund oder Yuan.“
- **F5** (major, segment 7): “Den Dollar haben wir klar gefunden” sounds as though the researchers found dollars themselves. What they found was a clear concentration at round dollar figures.  
  Proposed fix: „Bei runden Dollarbeträgen zeigte sich eine deutliche Häufung:“
- **F6** (major, segment 24): “In welcher Währung Waren ausgepreist waren” points to the currency shown on price labels. The English limitation concerns the currency in which the prices were set, whether or not it was displayed.  
  Proposed fix: „Es besagt nicht, dass Bitcoin-Nutzer Amerikaner sind. Auch lässt sich daraus nicht ablesen, in welcher Einheit jemand denkt oder in welcher Währung die Preise von Waren festgelegt wurden.“
- **F7** (major, segment 39): “Die 0,19 beim Euro … übertrafen aber alle 16 Wechselkurse” reads as a comparison with the exchange rates themselves, rather than with the excesses obtained using those rates.  
  Proposed fix: „Der Überschuss von 0,19 beim Euro war klein, lag aber über den Ergebnissen aller 16 Wechselkurse, die wir zur Kontrolle erfunden haben.“
- **F8** (critical, segment 39): “3 seiner 16 erfundenen Kurse ergaben ebenso viel” reads as three exact ties. In this check, the three rates yielded an excess at least as high as the yuan’s observed excess, as the German wording in segments 27 and 33 makes clear.  
  Proposed fix: „Beim Yuan war das anders: 3 der 16 für den Yuan erfundenen Kurse ergaben einen mindestens ebenso hohen Überschuss wie die gemessenen 0,15.“
- **F9** (major, segment 310): In the standalone title, “kamen in Bitcoin … vor” can be read as saying the round dollar amounts were denominated in Bitcoin. The claim is about how often Bitcoin amounts matched round dollar figures.  
  Proposed fix: „Bitcoin-Beträge entsprachen in jedem Jahr häufiger als erwartet runden Dollarbeträgen wie 50 $“
- **F10** (major, segment 311): “Häufigkeit … gegenüber unmittelbar benachbarten Werten” compares a frequency with values, rather than with the frequency at nearby values. “Unmittelbar” also makes the comparison sound restricted to the immediately adjacent values.  
  Proposed fix: „Häufigkeit von Beträgen bei runden Dollarwerten im Vergleich zu ihrer Häufigkeit knapp darüber und darunter, nach Jahr, 2020 bis November 2026“
- **F11** (major, segment 312): “Weil die Methode den Euro in diesen Jahren verzerrt” makes the currency itself sound like the thing being distorted. The limitation concerns the measured excess at round euro figures.  
  Proposed fix: „Die Linie für runde Eurobeträge bleibt unter 0,4. Die Werte für 2020 bis 2022 lassen sich nicht deuten, weil die Methode den gemessenen Überschuss bei runden Eurobeträgen in diesen Jahren verzerrt.“
- **F12** (major, segment 315): “Weil die Methode den Euro in diesen Jahren verzerrt” makes the currency itself sound like the thing being distorted. The limitation concerns the measured excess at round euro figures.  
  Proposed fix: „Die Linie für runde Eurobeträge bleibt unter 0,4. Die Werte für 2020 bis 2022 lassen sich nicht deuten, weil die Methode den gemessenen Überschuss bei runden Eurobeträgen in diesen Jahren verzerrt.“
- **F13** (major, segment 334): “Yuan und Yen übertrafen ihre erfundenen Kurse nicht, und das Pfund lag unter seinen” reads as comparing currencies with exchange rates. The chart compares the measured excesses with the excesses obtained using the invented rates.  
  Proposed fix: „Beim Yuan und beim Yen lag der gemessene Überschuss nicht über allen Ergebnissen der jeweils erfundenen Wechselkurse. Beim Pfund lag der gemessene Wert unter den Ergebnissen der für das Pfund erfundenen Wechselkurse.“
- **F14** (major, segment 339): “Yuan und Yen übertrafen ihre erfundenen Kurse nicht, und das Pfund lag unter seinen” reads as comparing currencies with exchange rates. The chart compares the measured excesses with the excesses obtained using the invented rates.  
  Proposed fix: „Beim Yuan und beim Yen lag der gemessene Überschuss nicht über allen Ergebnissen der jeweils erfundenen Wechselkurse. Beim Pfund lag der gemessene Wert unter den Ergebnissen der für das Pfund erfundenen Wechselkurse.“
- **F15** (major, segment 368): “Geldtheorie” narrows “monetary economics” to monetary theory, rather than naming the field as a whole.  
  Proposed fix: „Die Frage, mit welchem Geld Menschen rechnen, ist die Frage nach der Recheneinheit und steht im Zentrum der Geldökonomik.“
- **F16** (critical, segment 368): “Damit vereinbar, dass manche Beträge in Dollar festgelegt worden sein könnten” adds a hedge inside the compatibility claim. The English says the finding is consistent with some amounts having been set in dollars; it does not assert that they were.  
  Proposed fix: „Der Befund ist damit vereinbar, dass manche Beträge in Dollar festgelegt wurden – sei es vom Sender oder von der Software.“

## Minimal-diff review, 2026-12-29

Segments [103] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 103 is faithful enough to publish as part of the labelled German translation.

None.

## Minimal-diff review, 2027-01-01

Segments [107, 380, 381] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The German rendering of the linked study title omits the period covered by the finding.

- **F17** (critical, segment 107): The bracketed translation, “Große Bitcoin-Coins wurden häufiger ausgegeben, zuletzt war der Unterschied aber geringer”, omits “In 2014–25”. The dates appear in the English link text but not in the German rendering, leaving the scope of the finding unstated in German.  
  Proposed fix: [2014–25 wurden große Bitcoin-Coins häufiger ausgegeben, zuletzt war der Unterschied aber geringer]
