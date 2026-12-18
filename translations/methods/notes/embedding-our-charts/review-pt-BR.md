# Translation review: /pt/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3051d1758e2dd76b7cf1fe7de6f0c1228ac6ded11275560a9273fdee59eb3838`; 7789 tokens in, 2207 out; about $0.02.

## Verdict

Only after the fix below. The description of the embed controls can be read as telling readers to create a clickable link rather than display the chart on their own page.

## Findings

- **F1** (major, segment 11): “Para linkar a mesma imagem a partir da sua própria página” can mean adding a hyperlink that takes readers to the image. In context, both controls are for displaying the same hosted image on the reader’s own page.  
  Proposed fix: <b>Copy image URL</b> e <b>Copy HTML embed code</b>, para exibir a mesma imagem na sua própria página usando o URL da imagem;

## Could not verify

- The credit band, full HTML embed snippet, Python script, Markdown output and full conversion command are not included in the supplied segments.
- Segment 32 does not specify whether the decline concerns the count or the share of outputs with bitcoin-round amounts. The chart and its measure are not supplied.
