# Translation review: /de/terms/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `efb18b01906fda3a2c1b655c3a65d8e085bf2cfa3792fde49af114f03899f3c0`; 12239 tokens in, 1968 out; about $0.02.

## Verdict

Only after the fixes below. The translation narrows the financial-advice disclaimer and leaves several terms about reuse, warranty and third-party sites open to misreading.

## Findings

- **F1** (major, segment 2): In the standalone description, „YouTube-App“ omits the app’s publishing function and can be read as referring to the YouTube app for viewers.  
  Proposed fix: Die Bedingungen für die Nutzung der Website, der Forschung, der E-Mail-Updates und der App zur Veröffentlichung auf YouTube von The Economic Node.
- **F2** (critical, segment 5): „Anlageberatung“ narrows “financial advice” to investment advice. The English disclaimer covers financial advice more broadly.  
  Proposed fix: Nichts hier ist Finanzberatung.
- **F3** (major, segment 5): „wenn Sie uns nennen“ can mean merely mentioning The Economic Node rather than giving credit for the reused material. „ohne Nachfrage“ does not clearly say that users need not ask for permission to reuse the data.  
  Proposed fix: Sie dürfen unsere Texte und Diagramme wiederverwenden, wenn Sie uns als Quelle nennen. Unsere Daten dürfen Sie wiederverwenden, ohne uns um Erlaubnis zu fragen.
- **F4** (major, segment 8): „wie Sie uns nennen“ can mean what name to call The Economic Node, rather than how to attribute the reused material.  
  Proposed fix: Unsere <a href="/licence/">Lizenzseite</a> erklärt, welche Anforderungen die einzelnen Lizenzen stellen und wie Sie uns als Quelle angeben.
- **F5** (major, segment 8): „als Ihre eigene Marke zu dienen“ can be read as barring use only as the reader’s brand itself. “As your own branding” also covers using the name or design as part of the reader’s brand identity.  
  Proposed fix: Unser Name und unser Design sind nicht für die Nutzung als Teil Ihres eigenen Markenauftritts lizenziert.
- **F6** (major, segment 10): „Befunde tragen die Einschränkungen“ obscures that the limitations stated in each study apply to its findings.  
  Proposed fix: Für die Befunde gelten die in der jeweiligen Studie genannten Einschränkungen.
- **F7** (major, segment 12): „wie besehen“ can suggest that the reader has inspected the materials. “As is” refers to the condition in which they are provided, without implying any inspection.  
  Proposed fix: Die Website, die Forschung, die Daten und der Code werden im vorliegenden Zustand und ohne Gewähr jeglicher Art bereitgestellt.
- **F8** (major, segment 18): „wir kontrollieren sie nicht“ can mean that The Economic Node does not check the linked sites. The English says it has no control over them.  
  Proposed fix: Links zu anderen Websites dienen als Verweis; auf diese Websites haben wir keinen Einfluss.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [2, 5, 8] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The standalone description should clearly identify all four resources as belonging to The Economic Node, and the reuse summary should state plainly that readers need not ask permission to reuse the data.

- **F9** (major, segment 2): The trailing “von The Economic Node” can be read as modifying only the app. In the English, The Economic Node is the provider of all four resources.  
  Proposed fix: Die Nutzungsbedingungen von The Economic Node für seine Website, seine Forschung, seine E-Mail-Updates und seine App zur Veröffentlichung auf YouTube.
- **F10** (major, segment 5): The elliptical “und unsere Daten ohne Nachfrage” does not clearly state a separate permission to reuse the data without asking. “Nachfrage” can mean a follow-up inquiry rather than a request for permission.  
  Proposed fix: <b>Kurz gesagt:</b> Das Lesen ist kostenlos und erfordert kein Konto. Sie dürfen unsere Texte und Diagramme wiederverwenden, wenn Sie uns als Quelle angeben. Unsere Daten dürfen Sie wiederverwenden, ohne uns um Erlaubnis zu fragen. Nichts hier ist Finanzberatung.
