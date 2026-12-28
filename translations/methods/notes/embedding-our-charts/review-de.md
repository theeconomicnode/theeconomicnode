# Translation review: /de/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `9569f4917c3836affae6a6731fa80a88fb8f1e8b7dd89f20d1ef54d0808c05b8`; 15220 tokens in, 2987 out; about $0.06.

## Verdict

Only after the fixes below. The German needs to restore the reader’s website in the standalone title, preserve the references to the example study, and clarify the instructions about attribution and use of the caveat.

## Findings

- **F1** (major, segment 1): “auf Website” drops “your” and reads as an incomplete phrase in the standalone title.  
  Proposed fix: Können Sie unsere Diagramme auf Ihrer Website oder in Folien nutzen?
- **F2** (major, segment 6): “das Hauptdiagramm einer Studie” makes the source any study; “that study” refers to the particular study used in the example.  
  Proposed fix: das Hauptdiagramm der betreffenden Studie
- **F3** (major, segment 29): “den drei Quellenzeilen vollständig am unteren Rand” makes “vollständig” read as describing the placement of the lines rather than saying that their text appears in full.  
  Proposed fix: Das ergibt ein Bild des Hauptdiagramms dieser Studie mit 1.200 mal 1.604 Pixeln. Am unteren Rand stehen alle drei Quellenzeilen in voller Länge; bei einer Druckbreite von sechs Zoll sind sie etwa so groß wie normaler Fließtext.
- **F4** (major, segment 35): “Wenn ein Diagramm ein Argument stützen soll” makes the condition the intended use of the chart. The English refers to a chart actually being used to support an argument.  
  Proposed fix: Wenn ein Diagramm zur Stützung eines Arguments verwendet wird
- **F5** (major, segment 38): “Ihre Diagramme” can be read as “your charts” after the linked question title. The English refers to the cited study’s charts.  
  Proposed fix: Die Diagramme dieser Studie dienen auf dieser Seite als Beispiele.

## Could not verify

- Whether the quoted control labels match the labels displayed to German-language users.
- Whether “Was dies nicht zeigt” and the caveat quoted in segment 35 match the wording on the cited German study page.
- Whether the decline described in segment 35 concerns a count, a share, or another measure: the English phrase “bitcoin-round amounts falling” does not specify, and the chart was not supplied.

## Minimal-diff review, 2026-12-28

Segments [29] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 29 is faithful enough to publish as a labelled translation.

None.
