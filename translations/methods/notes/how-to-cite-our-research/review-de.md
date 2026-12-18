# Translation review: /de/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a0c2967c675086fe042dc63d64089e9342dc3edcfa03b06570bc2f18a91d450f`; 8984 tokens in, 6836 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish bibliographic citations from quotations, preserve the exact version identifiers, and correct the wording of the confirmation procedure and finding statuses.

## Findings

- **F1** (major, segment 1): „in Ihrer Arbeit“ drops the explicit alternative „or article“.  
  Proposed fix: So zitieren Sie unsere Forschung in Ihrer Arbeit oder Ihrem Artikel
- **F2** (major, segment 2): „einen Befund“ omits that the finding is numbered. „fertigen Zitaten“ describes ready-made quotations rather than ready-to-use bibliographic citations.  
  Proposed fix: Sie schreiben über eine Bitcoin-Studie? So zitieren Sie die Studie, ihre Daten oder einen einzelnen nummerierten Befund – mit fertigen Zitierangaben, BibTeX- und RIS-Dateien und Links zu den Befunden.
- **F3** (major, segment 4): „in Ihrer Arbeit“ drops the explicit alternative „or article“.  
  Proposed fix: So zitieren Sie unsere Forschung in Ihrer Arbeit oder Ihrem Artikel
- **F4** (major, segment 5): „kopierfertige Zitate“ promises text excerpts to copy, rather than bibliographic citations for the study, data and findings.  
  Proposed fix: Zu jeder Studie gibt es kopierfertige Zitierangaben: für die ganze Studie, für ihre Daten und für jeden nummerierten Befund.
- **F5** (major, segment 5): „Preist jemand in Bitcoin?“ uses „preisen“, which means to praise or extol, not to set a price.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [Legt jemand Preise in Bitcoin fest?]
- **F6** (major, segment 9): „jedes von uns erzeugte Zitat“ refers to a generated quotation rather than a generated bibliographic citation.  
  Proposed fix: Deshalb nennt jede von uns erzeugte Zitierangabe die Version, und Ihre sollte das auch tun:
- **F7** (critical, segment 9): „Version 1,0“ changes the exact version identifier. The dot in „1.0“ separates version components; it is not a decimal separator. „längst“ also adds that version 2 has existed for a long time.  
  Proposed fix: „Version 1.0“ zeigt den Lesenden, welche Zahlen Sie gesehen haben, auch wenn Version 2 inzwischen vorliegt.
- **F8** (major, segment 11): „Fertige Zitate“ suggests ready-made quotations, not bibliographic citations.  
  Proposed fix: Fertige Zitierangaben auf jeder Studienseite
- **F9** (major, segment 12): „das Zitat in drei Stilen“ suggests a quotation rather than a bibliographic citation formatted in three styles.  
  Proposed fix: Nach dem Artikel enthält der eingeklappte Abschnitt <b>Cite this study</b> die Zitierangabe in drei Formaten (eine einfache Form, APA und Chicago), eine Schaltfläche zum Kopieren und zwei Dateien:
- **F10** (critical, segment 16): „v10 für Version 1,0“ changes the version identifier that the BibTeX key refers to.  
  Proposed fix: (1 und v10 für Version 1.0)
- **F11** (major, segment 17): „Literaturwerkzeuge, die aus dem Browser speichern“ is an opaque calque: it does not clearly identify reference-management tools that save bibliographic information from the browser.  
  Proposed fix: Literaturverwaltungsprogramme, die Quellenangaben direkt aus dem Browser speichern können, etwa über den <a href="https://www.zotero.org/download/connectors">Zotero Connector</a>, übernehmen daher Titel, Autor, Datum, Version und Berichtsnummer, ohne dass Sie etwas tippen müssen.
- **F12** (critical, segment 20): „ein Zitat ist also rechtlich nicht vorgeschrieben“ can be read as saying that no verbatim quotation is required. The disclosure is that CC0 does not legally require a source citation. „ein Zitat von Version 1“ repeats the confusion later in the segment.  
  Proposed fix: Unsere Datensätze werden unter <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a> veröffentlicht; eine Quellenangabe ist daher rechtlich nicht vorgeschrieben. Wir bitten trotzdem darum, denn nur so können Ihre Leserinnen und Leser genau die Tabelle finden, die Sie verwendet haben. Die Versionen der Datensätze folgen denen der Studie: Daten unter einer Adresse mit <code>/v1/</code> ändern sich nie, und ein überarbeiteter Datensatz erhält einen neuen Pfad, sodass eine Quellenangabe für Version 1 weiterhin zutrifft.
- **F13** (major, segment 22): „der Rückgang beim Runden in Bitcoin“ reads as a decline in the act of rounding, rather than a decline in the occurrence of round Bitcoin amounts.  
  Proposed fix: In der Beispielstudie ist der Rückgang der Häufigkeit runder Bitcoin-Beträge der Befund F2, zu finden unter <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a>.
- **F14** (critical, segment 23): „gegen eine Vorhersage und Entscheidungsregeln geprüft“ obscures that the rules were used to assess the finding. „vor dem bestätigenden Test“ can imply that the test actually confirmed it; the English defines the procedure, not the outcome.  
  Proposed fix: Ein <b>konfirmatorischer</b> Befund wurde anhand einer Vorhersage und zugehöriger Entscheidungsregeln geprüft. Die Vorhersage und die Regeln wurden vor der Durchführung des Bestätigungstests festgelegt.
- **F15** (critical, segment 24): „widerlegt“ and „widerlegt“ in the later verb list make „contradicted“ and „contradicts“ stronger: a later finding can conflict with an earlier finding without disproving it.  
  Proposed fix: Der <b>Status</b> eines Befunds (etwa ob er gestützt wird, eingeschränkt wird oder im Widerspruch zu anderen Ergebnissen steht) ist etwas anderes als die Version der Studie. Die Version legt den veröffentlichten Bericht fest: seine Zahlen und seine Befunde, wie sie zuerst formuliert wurden, und diese ändern sich nie. Der Status ist die aktuelle Einschätzung und ändert sich, wenn eine spätere Studie den Befund repliziert, ihn einschränkt oder ihm widerspricht.
- **F16** (major, segment 24): „Ein Zitat kennzeichnet also Version und Befund“ assigns version and finding identification to the quotation rather than to the bibliographic citation.  
  Proposed fix: Eine Zitierangabe benennt also die Version und den Befund;
- **F17** (major, segment 25): „einem fertigen Zitat“ suggests that the facts file supplies a text excerpt in addition to the finding itself. The additional field is a ready-made bibliographic citation.  
  Proposed fix: Die Faktendatei jeder Studie, <code>/data/&lt;study&gt;/facts.json</code>, enthält jeden Befund im Wortlaut mit Kennzeichnung, Status, Link und einer fertigen Zitierangabe, dazu die „does not show“-Zeile (zeigt nicht) der Studie.
- **F18** (major, segment 29): „Forschungsrepositorium des CERN“ does not state CERN's role as operator. „Die Hinterlegung … ist … noch nicht eingeschaltet“ also leaves unclear what has not been activated: the automated deposit process, not an individual deposit.  
  Proposed fix: Unsere Studien sollen auf <a href="https://zenodo.org/">Zenodo</a> hinterlegt werden, einem offenen Forschungsrepositorium, das vom CERN betrieben wird. Die automatische Hinterlegung ist noch nicht aktiviert. Daher hat noch keine Studie einen DOI.
- **F19** (major, segment 30): „die versionierte Webadresse im Zitat“ places the stable URL in the quoted text rather than in the bibliographic citation.  
  Proposed fix: Bis dahin dient die versionierte Webadresse in der Zitierangabe als stabile Referenz.
- **F20** (major, segment 33): „durch gegnerische Prüfungen kontrolliert“ implies reviews by opponents rather than reviews designed to challenge the research and expose weaknesses.  
  Proposed fix: Unsere Studien werden nach vorab festgelegten Protokollen geprüft, mit ihren Daten und ihrem Code veröffentlicht und in kritischen Prüfungen gezielt auf Schwachstellen untersucht.
- **F21** (major, segment 33): „ein Zitat sollte das nicht nahelegen“ makes the warning about quotations rather than about how the study is cited.  
  Proposed fix: Das ist kein Peer-Review einer Fachzeitschrift. Die Zitierweise sollte auch nicht den Eindruck erwecken, die Studie habe ein solches Peer-Review durchlaufen.
- **F22** (major, segment 34): „Unsere Maße zählen … darunter Wechselgeld und gebündelte Überweisungen“ is an opaque calque and can make the transfers themselves sound like counted units. The count is of outputs, including those for change and batched transfers.  
  Proposed fix: Wir zählen Transaktionsoutputs. Dazu gehören auch Wechselgeldoutputs und Outputs aus gebündelten Transfers.
- **F23** (major, segment 36): „Korrekturen … werden … behoben“ says the corrections themselves are fixed, obscuring the assurance that errors in the citation guidance are handled like other errors.  
  Proposed fix: Wenn eine Zitationsdatei fehlerhaft oder unvollständig ist, <a href="/contact/">sagen Sie es uns</a>: Fehler in den Angaben dazu, wie Sie uns zitieren können, beheben wir wie alle anderen Fehler.
- **F24** (major, segment 47): „Mit jeder Veröffentlichung … aufgeführt“ can mean that the note is listed again whenever something is published. The English says it is listed alongside all other publications.  
  Proposed fix: Zusammen mit allen anderen Veröffentlichungen im <a href="/research/#methods-notes">Forschungsregister</a> aufgeführt
- **F25** (major, segment 49): The citation omits the required bracketed German translation of the project's own page title and leaves the publication type „Methods note“ in English instead of using the fixed label „Methodennotiz“.  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [So zitieren Sie unsere Forschung in Ihrer Arbeit oder Ihrem Artikel]. Methodennotiz. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The citation examples introduced in segments 15 and 19 and the Python snippet and output introduced in segments 25–26 are not included in the supplied material.
- The supplied material does not show whether the study page displays the section label „Cite this study“ in English or uses a localized label.
