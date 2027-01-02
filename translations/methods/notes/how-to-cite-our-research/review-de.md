# Translation review: /de/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `15b3198ab7010f52e23b03d7767dbd3c1dee2a7b78dcf1eedb82072e684b3cd0`; 16601 tokens in, 5385 out; about $0.09.

## Verdict

Only after the fixes below. The German should distinguish quoting from citing, make the standalone description clearer, and correct wording that could mislead readers about versioning, how to use the BibTeX file, and where to find a study’s limitations.

## Findings

- **F1** (major, segment 1): The title reduces “quote or cite” to “zitieren,” leaving readers to infer that the guide covers both quoting a study verbatim and giving it as a source.  
  Proposed fix: Wie zitieren Sie wörtlich aus einer unserer Studien oder geben sie als Quelle an?
- **F2** (major, segment 2): In the standalone description, “Studie, Daten” does not explicitly identify the data as belonging to the study, and “Befundlinks” reads like an internal label rather than telling readers where the links go.  
  Proposed fix: Schreiben Sie über eine Bitcoin-Studie? So zitieren Sie die Studie, ihre Daten oder einen einzelnen nummerierten Befund – mit fertigen Quellenangaben, BibTeX- und RIS-Dateien sowie Links zu den Befunden.
- **F3** (major, segment 4): “Wie zitieren Sie eine unserer Studien?” does not preserve the heading’s explicit distinction between quoting words and citing a source.  
  Proposed fix: Wie zitieren Sie wörtlich aus einer unserer Studien oder geben sie als Quelle an?
- **F4** (major, segment 9): “Dieselben Vorbehalte” suggests reservations about the findings. “The same qualifications” refers to the limitations or conditions that qualify what the findings say.  
  Proposed fix: dieselbe Version, dieselben Zahlen und dieselben Einschränkungen
- **F5** (major, segment 10): “Bis zur Evidenz zurückverfolgen” obscures the practical point: the citation lets readers find the evidence that supports the finding.  
  Proposed fix: Wenn Sie einen Befund in einem Artikel, einem Bericht, einer Präsentation oder einem Beitrag verwenden, können Ihre Leserinnen und Leser anhand der Quellenangabe nachvollziehen, auf welche Belege sich der Befund stützt.
- **F6** (major, segment 12): “Auch wenn es Version 2 inzwischen gibt” can sound as though version 2 is already available. The English uses version 2 to illustrate what happens after a later version appears.  
  Proposed fix: „Version 1.0“ zeigt Ihren Leserinnen und Lesern, welche Zahlen Sie gesehen haben, auch dann noch, wenn Version 2 vorliegt.
- **F7** (major, segment 19): “Nehmen Sie die Datei in Ihr Literaturverzeichnis auf” can be read as an instruction to list the BibTeX file itself as a reference. The file is the source of the bibliography entry; the command cites the study.  
  Proposed fix: Binden Sie die Datei als Datenquelle für Ihr Literaturverzeichnis ein und zitieren Sie die Studie mit <code>\cite{economicnode1v14}</code>.
- **F8** (major, segment 28): “Die „does not show“-Zeile (zeigt nicht)” does not clearly explain what the line contains, and “holen sie … heraus” can refer to that line alone. The English says the code retrieves the listed information for F2.  
  Proposed fix: Die Faktendatei jeder Studie, <code>/data/&lt;study&gt;/facts.json</code>, enthält jeden Befund im Wortlaut mit Kennzeichnung, Status, Link und einer fertigen Zitierangabe. Sie enthält außerdem eine Zeile dazu, was die Studie nicht zeigt. Die folgenden fünf Zeilen Python lesen diese Angaben für Befund F2 der Beispielstudie aus:
- **F9** (major, segment 30): “Die „does not show“-Zeile” leaves the practical instruction in unexplained English: readers should quote the line that says what the study does not show.  
  Proposed fix: Wenn Sie eine Zahl zitieren, zitieren Sie am einfachsten auch die Zeile dazu, was die Studie nicht zeigt. So vermeiden Sie, dass Ihre Leserinnen und Leser aus der Zahl mehr schließen, als die Studie stützt.
- **F10** (major, segment 35): “10.000-Sat-Schritten” and “1.000-Sat-Schritten” do not use the fixed unit spelling or explain it at first use. Readers unfamiliar with sats cannot place the two increments being compared with dollar rounding.  
  Proposed fix: <b>Die Einschränkung weglassen.</b> Die Studie stellt fest, dass Outputs mit kleinen Beträgen in Dollar häufiger rund sind als in Schritten von 10.000 sats, aber nicht häufiger als in Schritten von 1.000 sats. Ein sat ist ein Hundertmillionstel eines Bitcoins. Wer nur die erste Hälfte des Befunds zitiert, kehrt einen Teil des Ergebnisses um.
- **F11** (major, segment 55): The bracketed German title, “Wie zitieren Sie eine unserer Studien?”, omits the same distinction between quoting and citing as the page title. The citation should use the corrected German title without changing the English one.  
  Proposed fix: [Wie zitieren Sie wörtlich aus einer unserer Studien oder geben sie als Quelle an?]

## Could not verify

- Whether “Cite this study” is the exact heading shown to German readers in segments 5, 10 and 15, and whether the bracketed German study title in segments 5, 9 and 40 matches the title on the linked page.
- The BibTeX and dataset examples introduced in segments 18 and 22, and the Python example and its output introduced in segments 28 and 29, were not included.

## Minimal-diff review, 2026-12-28

Segments [9, 19, 35] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Yes. Segments 9, 19 and 35 are faithful enough to publish as a labelled translation. No critical or major fixes are needed.

None.

## Minimal-diff review, 2026-12-30

Segments [19] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Ja. Segment 19 kann ohne Korrekturen als Teil der gekennzeichneten Übersetzung veröffentlicht werden.

None.
