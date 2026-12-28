# Translation review: /de/ai/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7b6124464fa841e7d569a75528424c3edd28aff71c0d104c5ed39cc562d7c556`; 13088 tokens in, 3759 out; about $0.03.

## Verdict

Only after the fixes below. The German description loses the economic focus of the research and blurs the distinction between quoting a finding and citing its source. The setup instructions also need to make the free-account limit and the use of a custom server explicit.

## Findings

- **F1** (major, segment 2): “unserer Bitcoin-Forschung” makes the standalone description sound as if the project researches Bitcoin generally; the English specifies Bitcoin economics.  
  Proposed fix: Replace “mit unserer Bitcoin-Forschung” with “mit unserer Forschung zur Ökonomie von Bitcoin”.
- **F2** (major, segment 2): “Befunde samt Grenzen zu zitieren” collapses two actions: quoting findings with their limitations and providing source citations.  
  Proposed fix: um Studien zu durchsuchen, Befunde zusammen mit ihren Einschränkungen zu zitieren und die zugehörigen Quellen anzugeben.
- **F3** (critical, segment 10): “einen eigenen Connector hinzufügen” can mean that free accounts may add a custom connector without making clear that they are limited to one.  
  Proposed fix: Mit einem kostenlosen Konto können Sie höchstens einen benutzerdefinierten Connector hinzufügen.
- **F4** (major, segment 11): “eigene Verbindungen” and especially “einen eigenen MCP-Server” can imply that users must provide their own server. The English tells them to add a custom connection to the server at the supplied address.  
  Proposed fix: <b>ChatGPT</b> (Web, in Tarifen, die benutzerdefinierte Verbindungen zulassen): Fügen Sie einen benutzerdefinierten MCP-Server hinzu, fügen Sie die Adresse ein und wählen Sie die Option ohne Authentifizierung. <a href="https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt">Anleitung von ChatGPT</a>.
- **F5** (major, segment 18): “kleinen Coins” lacks the required first-use gloss and can be read as referring to small cryptocurrencies rather than separate pieces of bitcoin containing small amounts.  
  Proposed fix: „Zeige mir die Zeilen für 2025 aus den Daten, die der Studie zu kleinen Bitcoin-Coins (einzelnen Bitcoin-Stücken mit kleinem Betrag) zugrunde liegen.“
- **F6** (major, segment 22): “was er nicht zeigt, und seine Einschränkungen” assigns both qualifications to a finding. The English “it” is ambiguous, but the list is framed around each study and can refer to what the study does not show and to its limitations.  
  Proposed fix: Replace “, was er nicht zeigt, und seine Einschränkungen” with “ sowie Angaben dazu, was nicht gezeigt wird und welche Einschränkungen gelten”.

## Could not verify

- Segment 5: The supplied material does not show whether the study page displays “Ask your AI” or a localized German button label.

## Minimal-diff review, 2026-12-28

Segments [10] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 10 is faithful enough to publish as a labelled translation. “Höchstens einen” conveys the one-connector limit implied by the English in this context.

None.
