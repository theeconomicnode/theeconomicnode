# Translation review: /de/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2bf3aae36017b50fd90aec5596554112f1c5e4de4a7c706b82e0851ed86d5504`; 8066 tokens in, 1971 out; about $0.02.

## Verdict

Only after the fixes below. The main issues are a narrowed use case and wording that could mislead readers about how the image is captured or what the Markdown example shows.

## Findings

- **F1** (major, segment 5): „eine Vorlesung“ narrows “lecture” to an academic lecture; the English also covers lectures outside a university setting.  
  Proposed fix: Replace „eine Vorlesung“ with „einen Vortrag“.
- **F2** (major, segment 17): „von einer Webseite ausgeschnitten“ can be read as cutting the image itself. “Cropped from a web page” refers to capturing the chart as part of a page excerpt, not trimming the chart.  
  Proposed fix: Replace „von einer Webseite ausgeschnitten“ with „als Ausschnitt einer Webseite übernommen“.
- **F3** (major, segment 24): „Sein erster Block“ can be read as the first block of the Python script itself. The example is the first Markdown block the script outputs.  
  Proposed fix: Der erste ausgegebene Markdown-Block, bei „…“ gekürzt:

## Could not verify

- Segment 33: The supplied English does not specify which quantity falls in “bitcoin-round amounts falling.” The German likewise leaves that unspecified.
