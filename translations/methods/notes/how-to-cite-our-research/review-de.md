# Translation review: /de/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e15eb1a0af3375a89c44e2e91ff9ad73dd4ac7cc90343800209177bf1d80b733`; 9035 tokens in, 3657 out; about $0.03.

## Verdict

Publish only after the fixes below. The translation omits the finding links from the description, alters an exact version identifier, and blurs distinctions about what a finding measures and what a confirmatory test establishes.

## Findings

- **F1** (major, segment 2): The list ends with „BibTeX- und RIS-Dateien“ and omits „finding links“, one of the resources the description promises.  
  Proposed fix: Sie schreiben über eine Bitcoin-Studie? So zitieren Sie die Studie, ihre Daten oder einen ihrer nummerierten Befunde – mit fertigen Zitierangaben, BibTeX- und RIS-Dateien sowie Links zu den Befunden.
- **F2** (major, segment 9): „Version 1,0“ changes the exact version identifier shown in the citation example. This is a published label, not a decimal quantity to localize.  
  Proposed fix: Replace „Version 1,0“ with „Version 1.0“.
- **F3** (major, segment 16): „Version 1,0“ changes the version label that the example explicitly maps to the BibTeX key component „v10“.  
  Proposed fix: Replace „(1 und v10 für Version 1,0)“ with „(1 und v10 für Version 1.0)“.
- **F4** (critical, segment 22): „Rückgang runder Beträge in Bitcoin“ reads as a decline in the number of round amounts. The English identifies F2 as a decline in rounding in bitcoin, without saying that the absolute count fell.  
  Proposed fix: In der Beispielstudie ist der Rückgang der Rundung in Bitcoin der Befund F2, zu finden unter <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">#finding-F2</a>.
- **F5** (critical, segment 23): „Vor dem bestätigenden Test“ can imply that the test confirmed the prediction. The English defines the finding by the test procedure and the timing of the decision rules, not by the outcome.  
  Proposed fix: Ein <b>konfirmatorischer</b> Befund wurde anhand einer Vorhersage und von Entscheidungsregeln geprüft. Die Vorhersage und die Regeln wurden festgelegt, bevor der Test zur Bestätigung durchgeführt wurde.
- **F6** (major, segment 24): „Im Widerspruch stehend“ says only that there is a conflict; it does not convey the direction of the status label „contradicted“: other evidence contradicted the finding.  
  Proposed fix: Der <b>Status</b> eines Befunds (etwa „gestützt“, „eingeschränkt“ oder „widersprochen“) ist etwas anderes als die Version der Studie.
- **F7** (major, segment 34): „Unsere Maße zählen“ obscures what is being counted, and „gebündelte Überweisungen“ can suggest a narrower class of payment transfers where the English says only „batched transfers“. This matters in a passage that explicitly distinguishes outputs from payments.  
  Proposed fix: Für unsere Messgrößen zählen wir Transaktions-Outputs, darunter Wechselgeld-Outputs und Outputs gebündelter Transfers.
- **F8** (major, segment 49): The ready-to-copy citation retains the English title but omits the bracketed German title required for citations of the project's own pages. It also leaves the publication-type label „Methods note“ in English instead of using „Methodennotiz“.  
  Proposed fix: The Economic Node (2026). Cite our research in your paper or article [So zitieren Sie unsere Forschung in Ihrer Arbeit oder Ihrem Artikel]. Methodennotiz. https://theeconomicnode.com/methods/notes/how-to-cite-our-research/

## Could not verify

- The BibTeX and dataset examples, the five lines of Python, and the sample output are referenced but not included in the supplied segments.
