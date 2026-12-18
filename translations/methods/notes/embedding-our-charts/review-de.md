# Translation review: /de/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `d7f03c8a02cae5b2507311e0e6035f5c91d3c3524577cafdff52f75e61d257ad`; 7862 tokens in, 3137 out; about $0.02.

## Verdict

Only after the fixes below. The translation can be published once it corrects what the chart shows, makes the HTML compatibility condition explicit, and distinguishes embedding an image from linking to it.

## Findings

- **F1** (major, segment 5): “Preist jemand in Bitcoin?” uses “preisen,” which in German means to praise, not to set prices. The bracketed title should ask whether anyone sets prices in Bitcoin.  
  Proposed fix: [Legt jemand Preise in Bitcoin fest?]
- **F2** (major, segment 11): “Dasselbe Bild von Ihrer eigenen Seite aus zu verlinken” suggests adding a clickable link to the image. The controls are for displaying the same remotely hosted image on the reader’s own page.  
  Proposed fix: <b>Copy image URL</b> und <b>Copy HTML embed code</b>, um dasselbe Bild über seine URL auf Ihrer eigenen Seite einzubinden;
- **F3** (major, segment 14): “Eingebettetem SVG” describes an SVG that is already embedded. The list refers to the SVG provided for embedding.  
  Proposed fix: mit Bild, SVG zum Einbetten, Snippet, Daten, Bildunterschrift, Alternativtext, Quellenangabe, Lizenz und der Zeile „Was dies nicht zeigt“ der Studie.
- **F4** (critical, segment 19): In “auf jeder Seite und in jedem Publikationswerkzeug, das HTML akzeptiert,” the HTML condition applies only to the publishing tool. The translation thus promises compatibility with any page, even one that does not accept HTML.  
  Proposed fix: Es funktioniert überall, wo HTML akzeptiert wird, ob auf einer Webseite oder in einem Publikationswerkzeug, und braucht weder Skript noch Tracking.
- **F5** (major, segment 30): “Ein über seine Adresse verlinktes Bild” can mean an ordinary hyperlink to the image. The distinction here is between displaying an image loaded from the project’s website and using a downloaded copy that cannot change.  
  Proposed fix: Wenn Sie ein Bild über seine URL einbinden, wird es von unserer Website ausgeliefert und erscheint daher so, wie wir es veröffentlichen.
- **F6** (critical, segment 32): “Beträge in runden Bitcoin-Werten abnehmen” reads as a decline in the size of the amounts. The finding concerns a decline in the occurrence of outputs with amounts that are round in Bitcoin, not a decline in the amounts themselves. The English sentence does not specify whether the chart shows a count or a share.  
  Proposed fix: Das Hauptdiagramm der Studie zeigt einen Rückgang bei Outputs mit Beträgen, die in Bitcoin ausgedrückt rund sind, doch „kein Ergebnis hier zeigt, dass Waren oder Dienstleistungen in Dollar oder in Bitcoin bepreist werden.“

## Could not verify

- Whether the chart in segment 32 plots a count or a share of outputs with Bitcoin-round amounts; the chart and its axis labels were not supplied.
- The credit band and the HTML, Markdown and conversion examples introduced by the prose were not included in the supplied segments. The rendered interface was also not supplied, so the control labels could not be checked against it.
