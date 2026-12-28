# Translation review: /de/independence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `fba2f126ab987c779e29cf820efdc493531c2ccab28a99320d1ad786a8091128`; 13912 tokens in, 4484 out; about $0.04.

## Verdict

Only after the fixes below. The material discrepancies concern what sponsors can see, what commissioned clients pay for, which data the project never sells, and which companies it may name.

## Findings

- **F1** (major, segment 5): “Das Projekt finanziert sich heute selbst” can imply that the project covers its costs from its own revenue. “Self-funded today” describes the source of its funding, not whether it is financially self-sustaining.  
  Proposed fix: Das Projekt wird derzeit aus eigenen Mitteln finanziert, und wir legen offen, dass sein Gründer Bitcoin besitzt.
- **F2** (major, segment 6): “Gekauften” means “bought” and suggests a corrupt bargain. The English heading says “sponsored,” not “bought.”  
  Proposed fix: Keine gesponserten Schlussfolgerungen
- **F3** (major, segment 14): “Keine Bewertung” denies that the report makes an assessment at all, even though the preceding sentence says it assesses the evidence. The English rules out a rating specifically.  
  Proposed fix: Ein in Auftrag gegebener Bericht ist eine Einschätzung der Belege. Er ist kein Audit, keine Zertifizierung, kein Rating und keine Anlageberatung.
- **F4** (major, segment 17): “Förderer” names another group of funders. “Underwriting” names the financial support itself.  
  Proposed fix: Sponsoren und finanzielle Förderung
- **F5** (major, segment 19): “Damit kein Sponsor den Anschein erwecken kann” makes the sponsor the source of the impression. The English gives a broader reason for preferring general support: to avoid the impression that a sponsor paid for a conclusion, regardless of who creates that impression.  
  Proposed fix: Wir bevorzugen allgemeine Unterstützung für das Forschungsprogramm gegenüber der Finanzierung einer einzelnen Untersuchung, damit nicht der Eindruck entstehen kann, ein Sponsor habe für eine Schlussfolgerung bezahlt.
- **F6** (major, segment 21): “Keine Durchsicht von Entwürfen” can mean that sponsors do not receive a review of the drafts. The policy says sponsors do not get to review drafts themselves.  
  Proposed fix: Sponsoren dürfen keine Entwürfe prüfen.
- **F7** (major, segment 21): “Keine frühen … Befunde” can mean no preliminary findings. The English rules out giving sponsors findings ahead of time, even if those findings are already final.  
  Proposed fix: Sie erhalten weder Befunde vorab noch vertrauliche Befunde.
- **F8** (critical, segment 28): In “das veröffentlichte Ergebnis sagt, dass es bezahlt wurde,” “es” points to “Ergebnis.” This makes the disclosure say that the result was paid for, rather than that the research work was paid for.  
  Proposed fix: Bei der Veröffentlichung des Ergebnisses geben wir an, dass die Arbeit bezahlt wurde, und nennen das Datum der Übergabe.
- **F9** (critical, segment 34): “Frühere … Daten” reads as older data, not data made available ahead of public release. “Bevorrechtigte Daten” also fails to make clear that the privilege is access to the data.  
  Proposed fix: Wir verkaufen weder vorzeitigen Zugang zu Daten noch detailliertere Daten oder Daten, die nur einem bevorzugten Kreis zugänglich sind.
- **F10** (critical, segment 37): “Private Unternehmen” commonly means private-sector companies in German, which can include publicly traded companies. That changes the scope of the privacy promise and makes it overlap with the next sentence’s exception.  
  Proposed fix: Wir identifizieren weder Privatpersonen noch Unternehmen, deren Anteile nicht öffentlich gehandelt werden, noch unveröffentlichte Adressen, gleich wem sie gehören. Unternehmen, deren Anteile öffentlich gehandelt werden, können anhand ihrer eigenen öffentlichen Angaben genannt werden, und wir verknüpfen die veröffentlichten Bestände von Unternehmen nicht mit unveröffentlichten Adressen.

## Could not verify

- Whether “Mit uns arbeiten” is the approved German title of the linked “Work With Us” page in segment 16; the destination page’s title was not supplied.

## Minimal-diff review, 2026-12-28

Segments [5, 14, 28, 37] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. Segments 5 and 14 need no material changes.

- **F11** (major, segment 28): „Konflikte werden … vereinbart“ reads as if the parties agree to the conflicts themselves, rather than agreeing before work starts on how to handle conflicts of interest.  
  Proposed fix: Vor Beginn der Arbeit wird vereinbart, was der Auftrag umfasst, was vertraulich bleibt und wie mit Interessenkonflikten umgegangen wird.
- **F12** (major, segment 28): „Beratungskunden“, „Kunde“ and „Kundendaten“ switch away from „Auftraggeber“, the term used in the surrounding disclosure rules. That makes it unclear whether the final sentence protects the same clients as the general paid-work rule.  
  Proposed fix: Use „Auftraggeber von Beratungsleistungen“, „ein Auftrag für einen Auftraggeber, der …“, „private Daten des Auftraggebers“ and „Sonst wird nichts über den Auftraggeber offengelegt.“
- **F13** (major, segment 37): „Wir veröffentlichen nur Aggregate“ leaves the privacy guarantee unclear to a general reader: „Aggregate“ can suggest machinery rather than data combined into summaries.  
  Proposed fix: Wir veröffentlichen nur zusammengefasste Daten.
- **F14** (major, segment 37): „welche Seiten und Links Leser bringen“ can be read as asking which pages and links readers bring, rather than which pages and links send readers to the site.  
  Proposed fix: um zu erfahren, über welche Seiten und Links Leserinnen und Leser zu uns gelangen.
