# Translation review: /de/contact/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `088ccc542191c0aa34916294c658074ac9e683745fa9f2e8ab77d4540003377b`; 12077 tokens in, 3424 out; about $0.03.

## Verdict

Only after the fixes below. The German text misstates or obscures who funds the research, what funders can buy, and what data The Economic Node publishes.

## Findings

- **F1** (critical, segment 6): “Die Forschung finanziert sich selbst” suggests that the research generates enough revenue to pay for itself. The English says the project funds the research from its own resources.  
  Proposed fix: <b>Wer die Forschung derzeit finanziert:</b> Wir finanzieren unsere Forschung aus eigenen Mitteln. Niemand hat für ein Ergebnis bezahlt.
- **F2** (critical, segment 7): “Die Entscheidung zu veröffentlichen” can be read as publishing the decision itself rather than deciding to publish. “Schlagzeile” also narrows the guarantee to prominent headlines rather than headlines generally.  
  Proposed fix: <b>Was niemand kaufen kann:</b> einen Befund, eine Überschrift oder die Entscheidung für eine Veröffentlichung.
- **F3** (critical, segment 14): “Freie Forschungsunterstützung” does not convey that the support must come without conditions; it can be read as support that is freely available or free of charge.  
  Proposed fix: Vorschläge für Forschungsförderung ohne Auflagen, institutionelle Finanzierung und Zuschüsse.
- **F4** (major, segment 21): “Zu verfolgen” can suggest pursuing or monitoring people rather than tracing them. “Wir veröffentlichen nur Aggregate” uses unexplained technical jargon that obscures the assurance that only grouped data are published, not individual records.  
  Proposed fix: Identifizierung oder Nachverfolgung von Personen, Unternehmen oder Adressen. Wir veröffentlichen nur zusammengefasste Daten, keine Einzeldaten.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The link to the project’s own page needs the German title alongside the English one.

- **F5** (major, segment 18): “Work With Us” appears only in English, omitting the required German title in square brackets that identifies the page for German readers.  
  Proposed fix: <a href="/work-with-us/">Work With Us</a> [Mit uns arbeiten]

## Minimal-diff review, 2026-12-28

Segments [6, 14, 18] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The three revised segments preserve the English meaning, but the link to the project’s paid research page needs its German title alongside the English title.

- **F6** (major, segment 18): The link label “Work With Us” gives only the English title. It omits the required German title and does not match the nearby German heading “Mit uns arbeiten”.  
  Proposed fix: <a href="/work-with-us/">Work With Us [Mit uns arbeiten]</a>
