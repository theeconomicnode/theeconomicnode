# Translation review: /de/privacy/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `819265181b0c26c89ef180d21ce2c2c1050cd88741612cc2035ac0cf0ae68278`; 14203 tokens in, 4244 out; about $0.04.

## Verdict

Only after the fixes below. The German needs to make clear which companies the study does not identify, who uses the YouTube app, what Google data it handles, and that readers can make requests about individual items of stored data.

## Findings

- **F1** (major, segment 20): “veröffentlichen nur Aggregate” uses a German noun that commonly refers to machinery and does not clearly tell readers that only summarized data is published.  
  Proposed fix: Unsere Studien nutzen öffentliche Daten der Bitcoin-Blockchain und veröffentlichen nur zusammengefasste Daten.
- **F2** (critical, segment 20): “private Unternehmen” can mean all privately owned companies, including listed ones. That blurs the English distinction and makes the promise conflict with the following clause about “börsennotierte Unternehmen”.  
  Proposed fix: Replace “private Unternehmen” with “nicht börsennotierte Unternehmen”.
- **F3** (critical, segment 22): “Nur wir nutzen sie, um auf unserem eigenen Kanal zu veröffentlichen” can mean that only the project uses the app for that particular channel, leaving open whether others use it for other purposes. The English excludes all other users.  
  Proposed fix: Die App wird ausschließlich von uns genutzt, und zwar zum Veröffentlichen von Videos auf unserem eigenen YouTube-Kanal.
- **F4** (critical, segment 24): “Zugangsberechtigung” names the permission to access the channel, not the credential used to obtain access. The distinction matters because this sentence identifies the only Google data the app handles and what is stored encrypted.  
  Proposed fix: Die App verarbeitet keine Google-Daten außer dem Zugangsnachweis für unseren eigenen Kanal. Dieser wird als verschlüsseltes Geheimnis aufbewahrt und ausschließlich zum Hochladen unserer Videos verwendet.
- **F5** (critical, segment 28): “alles einzusehen, zu berichtigen oder zu löschen” can read as an all-or-nothing request. “Anything we hold about you” also covers a request about a single item.  
  Proposed fix: Wenn Sie etwas einsehen, berichtigen oder löschen lassen möchten, das wir über Sie gespeichert haben, etwa ein Abonnement oder eine von Ihnen gesendete E-Mail, schreiben Sie an <a href="mailto:research@theeconomicnode.com">research@theeconomicnode.com</a>.

## Could not verify

Nothing listed.
