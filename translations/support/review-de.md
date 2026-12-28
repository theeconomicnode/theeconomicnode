# Translation review: /de/support/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `03c5d3a8b15a9ba46fb8d0db0a3a0b150914bbf342b2a8b55130b4596ea6394a`; 12514 tokens in, 2395 out; about $0.02.

## Verdict

Only after the fixes below. The German should distinguish the Bitcoin payment options for readers unfamiliar with them, preserve what the English says about funding and checkout, and make clear that Lightning payments are instant—not that readers are being asked to pay immediately.

## Findings

- **F1** (major, segment 2): The standalone description leaves “Lightning” unexplained at first use. A reader unfamiliar with it cannot tell that it is another way to pay with bitcoin, not a separate currency.  
  Proposed fix: Unterstützen Sie unabhängige Forschung zur Wirtschaft von Bitcoin: per Karte, direkt mit Bitcoin oder über Lightning, ein Zahlungsnetzwerk für Bitcoin. Keine Mitgliedschaft, kein besonderer Zugang.
- **F2** (major, segment 4): “Beiträge unterstützen die Veröffentlichung” reads as funding the act of publishing, whereas “the publication” here refers to the publication whose findings remain independent.  
  Proposed fix: Helfen Sie mit, unabhängige Forschung zu Bitcoin als Wirtschaftssystem zu finanzieren. Beiträge kommen der Publikation The Economic Node zugute und haben keinen Einfluss auf ihre Befunde.
- **F3** (major, segment 11): “Sichere Bezahlung über Stripe” identifies Stripe as the payment provider but does not say that Stripe hosts the checkout page itself.  
  Proposed fix: Sie bezahlen sicher auf einer von Stripe betriebenen Zahlungsseite. Stripe sendet Ihnen den Beleg. Einen Monatsbeitrag können Sie jederzeit beenden.
- **F4** (major, segment 12): “Auf der Blockchain” uses the glossary term but omits the required first-use gloss. A newcomer may not understand what distinguishes this payment option from Lightning.  
  Proposed fix: Bitcoin <span>— auf der Blockchain, dem öffentlichen Transaktionsregister von Bitcoin</span>
- **F5** (major, segment 16): The first visible use of “Lightning” in the page body leaves the payment option unexplained. The gloss in the search description is not necessarily visible to readers of the page.  
  Proposed fix: Bitcoin <span>— über das Lightning-Zahlungsnetzwerk</span>
- **F6** (major, segment 17): “Zahlen Sie sofort” reads as an instruction to pay right now. The English describes how quickly the payment goes through, not when the reader should initiate it.  
  Proposed fix: Mit einem Lightning-Wallet zahlen Sie in Echtzeit.
- **F7** (major, segment 20): “Es gibt keine Mitgliedschaft und keinen besonderen Zugang” can be read as saying that neither exists at all. In context, the English says that a contribution does not provide either.  
  Proposed fix: Beiträge unterstützen unabhängige Forschung. Mit einem Beitrag sind weder eine Mitgliedschaft noch ein besonderer Zugang verbunden. Wie wir Finanzierung und Befunde trennen: unsere <a href="/independence/">Unabhängigkeitsrichtlinie</a>.

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [11, 20] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. The two revised segments are faithful enough to publish as a labelled German translation.

None.
