# Translation review: /de/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `96e2bf2927b056582f63743f6dec1839499bee832d3cf8321c097dcbbb399ae0`; 7629 tokens in, 6620 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the scope of the observable evidence, distinguish AI reviews from other checks, and state the publication and funding safeguards unambiguously. The investment disclosure also needs clarification before publication.

## Findings

- **F1** (critical, segment 4): In “anhand seiner beobachtbaren Geschichte, Struktur und seines Verhaltens,” the repeated possessive puts “Verhalten” outside the scope of “beobachtbaren.” The English limits the study to what is observable in all three areas.  
  Proposed fix: The Economic Node betreibt empirische Bitcoin-Ökonomie: die Untersuchung von Bitcoin als Geld- und Wirtschaftssystem anhand dessen, was sich an seiner Geschichte, seiner Struktur und seinem Verhalten beobachten lässt.
- **F2** (critical, segment 7): “Was die Bitcoin-Belege festlegen” says what the evidence stipulates or sets, not what it establishes. This obscures the contrast with what the evidence merely suggests.  
  Proposed fix: Jede Studie hält drei Dinge auseinander: was sich anhand der Belege zu Bitcoin nachweisen lässt, was diese Belege für die Ökonomie im weiteren Sinne nahelegen könnten und wofür wir Belege aus anderen Geldsystemen bräuchten, bevor wir es sagen könnten.
- **F3** (major, segment 9): “Ohne eine verantwortliche Instanz” can imply that no one bears responsibility. “No one in charge” is about who has authority over the system, not who is accountable.  
  Proposed fix: Seit 2009 ermöglicht Bitcoin Menschen weltweit, sich in Geldfragen abzustimmen, ohne dass jemand das Sagen hat, und jede Transaktion in seinem Hauptbuch ist öffentlich, mit einem Zeitstempel versehen und von unserem eigenen Full Node aus überprüfbar.
- **F4** (major, segment 13): “Das von unserem eigenen Full Node gelesen wird” makes the node the reader. The English identifies the node as the source from which the project reads the ledger.  
  Proposed fix: <b>Offene Infrastruktur</b><span>Die Forschung beginnt mit dem öffentlichen Bitcoin-Hauptbuch, das wir über unseren eigenen Full Node auslesen.</span>
- **F5** (major, segment 16): “Offene Ergebnisse” narrows the heading to findings, although “open outputs” covers the study and its accompanying materials. “Mit … den Prüfungen” also fails to distinguish the published review reports from the checks themselves.  
  Proposed fix: <b>Offen zugängliche Studien und Begleitmaterialien</b><span>Jede Studie wird zusammen mit ihrem Analysecode, den aggregierten Daten, den Prüfberichten und unseren Antworten veröffentlicht.</span>
- **F6** (major, segment 17): “Protokolle, Code, aggregierte Daten, Prüfungen und Befunde” leaves readers unable to distinguish the documented reviews from the empirical tests. The English specifically lists the reviews.  
  Proposed fix: Protokolle, Code, aggregierte Daten, Reviews und Befunde sind dokumentiert
- **F7** (critical, segment 17): “Vor der Freigabe … genehmigt” can read as approval before another approval. The disclosure is that the human editor approves every publication before it appears.  
  Proposed fix: und jede Veröffentlichung wird vor ihrem Erscheinen von einem menschlichen Redakteur genehmigt.
- **F8** (critical, segment 24): “Wobei die Prüfungen von KI-Systemen eines zweiten, getrennten Entwicklers stammen” uses the same term as the final sentence’s “Prüfungen.” This can assign all checks to the second developer’s systems; the English assigns only the reviews to them.  
  Proposed fix: Der größte Teil der Forschungsarbeit (Analyse, Code, Entwürfe, Reproduktion und Reviews) wird von KI-Systemen erledigt. Die Reviews übernehmen KI-Systeme eines zweiten, vom ersten getrennten Entwicklers. In den Forschungsmaterialien jeder Studie ist genau angegeben, welche Modelle verwendet wurden. Der Gründer und Forschungsleiter entscheidet auch über die ihm vorgelegten Fragen zum Forschungsdesign. Jede Studie führt auf, welche Kontrollen tatsächlich durchgeführt wurden.
- **F9** (critical, segment 24): “Genehmigt jede Veröffentlichung vor der Freigabe” does not clearly say that the founder’s approval comes before public release.  
  Proposed fix: Unser Gründer und Forschungsleiter wählt die Forschungsfragen aus, genehmigt jede Veröffentlichung vor ihrem Erscheinen und ist für das verantwortlich, was wir veröffentlichen.
- **F10** (major, segment 28): The heading “Korrekturen offen” can mean that corrections are still pending. “Corrections in the open” means they are documented publicly.  
  Proposed fix: <b>Öffentlich dokumentierte Korrekturen.</b>
- **F11** (major, segment 31): In “sobald sie hinterlegt ist,” “sie” can refer to the DOI rather than the study. It is the deposit of the study that triggers display of the DOI.  
  Proposed fix: Sobald die Studie bei Zenodo hinterlegt ist, erscheint ihre DOI auf der Seite der Studie.
- **F12** (critical, segment 33): “Als Frühphaseninvestor in Bitcoin- und Technologieunternehmen tätig war” commits to investments in companies only. The English also permits a reading that includes a direct early investment in Bitcoin. It states that the founder has this experience without saying the activity has ended.  
  Proposed fix: If both categories are companies, use “und Erfahrung als Frühphaseninvestor in Bitcoin- und Technologieunternehmen hat.” If Bitcoin itself is meant, use “und Erfahrung als früher Investor in Bitcoin und als Frühphaseninvestor in Technologieunternehmen hat.”
- **F13** (critical, segment 34): “Beteiligungen” narrows the current financial-interest disclosure to ownership stakes. “Investments” does not specify the type of holding.  
  Proposed fix: Der Gründer hält Bitcoin sowie Anlagen in Unternehmen mit Bitcoin-Bezug.
- **F14** (major, segment 35): “Börsenprodukte” can be read as exchange-traded investment products rather than products offered by or used on exchanges. The translation should make clear which product category the project says it does not sell.  
  Proposed fix: The Economic Node verkauft keine der von ihm untersuchten Produkte aus den Bereichen Finanzen, Handelsplattformen, Verwahrung oder Analyse.
- **F15** (critical, segment 35): “Uneingeschränkte Unterstützung” can mean wholehearted or unlimited support, rather than support without conditions. “Forschungsförderung” also broadens “research grants” to research support generally.  
  Proposed fix: Das Projekt begrüßt Unterstützung ohne Auflagen, Forschungszuschüsse und institutionelle Finanzierung.
- **F16** (critical, segment 35): “Die sie betreffen könnten” says the conflicts could concern the study. The English disclosure applies when the conflicts could influence the study.  
  Proposed fix: Wesentliche Interessenkonflikte werden zusammen mit der Studie offengelegt, die sie beeinflussen könnten.

## Could not verify

- Segment 27: “verify one” does not explicitly identify the object of verification. The German “eines” points to a protocol; the English could instead mean its timestamp or proof.
- Segment 33: The English alone does not resolve whether “Bitcoin” refers to a direct investment in Bitcoin or modifies “companies.”
- Segment 36: The English “These” could refer to custom data cuts alone or to both custom data cuts and professional engagements. If both are meant, name both in German: “Diese Aufträge und individuellen Datenausschnitte sind vom unabhängigen öffentlichen Forschungsprogramm getrennt.”
