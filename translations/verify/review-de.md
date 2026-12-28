# Translation review: /de/verify/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `c73a120ec422ce3e6e6a73e16f4f82b31d46a1b09b7e69203de9e27c34ad0f95`; 12613 tokens in, 2232 out; about $0.02.

## Verdict

Only after the fixes below. The search description needs to identify which files the page covers, and the verification instructions must distinguish a successful check from one that can merely be performed.

## Findings

- **F1** (major, segment 2): “Die Datei einer Studie” omits the three types of files covered: data, code and the study protocol. “Öffentlichen Schlüssel” also omits that this is the signing key.  
  Proposed fix: Wie Sie mit unserem öffentlichen Signaturschlüssel prüfen, ob eine Datei mit den Daten, dem Code oder dem Protokoll einer Studie tatsächlich von The Economic Node stammt und nicht verändert wurde.
- **F2** (critical, segment 7): “Eine Liste, die sich bestätigen lässt” says the list can be verified. The English requires the list to pass verification before a matching fingerprint establishes that the file came from The Economic Node unchanged.  
  Proposed fix: Eine Datei, deren Fingerabdruck in einer Liste steht, deren Signaturprüfung erfolgreich war, stammt unverändert von uns.
- **F3** (major, segment 14): “Zusammen mit <code>allowed_signers</code> herunter” can be read as an instruction to download <code>allowed_signers</code> from the study’s materials page as well. The English specifies that the study files go in the same folder as <code>allowed_signers</code>.  
  Proposed fix: Laden Sie <code>SHA256SUMS</code>, <code>SHA256SUMS.sig</code> und die Dateien, die Sie prüfen möchten, von der Seite mit den Forschungsmaterialien der Studie herunter. Speichern Sie sie im selben Ordner wie <code>allowed_signers</code> und führen Sie dann Folgendes aus:
- **F4** (major, segment 16): “Jede heruntergeladene Datei sollte <code>OK</code> anzeigen” makes the file itself appear to display the status. <code>OK</code> is the expected check result for each file.  
  Proposed fix: Für jede heruntergeladene Datei sollte bei der Prüfung <code>OK</code> angezeigt werden.

## Could not verify

- The command blocks introduced in segments 14 and 15 were not supplied, so their preservation could not be checked.

## Minimal-diff review, 2026-12-28

Segments [7] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 7 is faithful enough to publish as a labelled translation; no critical or major fixes are needed.

None.
