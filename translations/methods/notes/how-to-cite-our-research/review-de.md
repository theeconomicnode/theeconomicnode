# Translation review: /de/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `fb1466e1cb6ab701438d2194e21c79d78ca1dd8858c9bf37f5f7b74258a13ce6`; 13189 tokens in, 3569 out; about $0.03.

## Verdict

Only after the fixes below. The standalone description should make clear whose data and findings can be cited, and the two passages about round amounts should distinguish what was measured from an act of rounding or a separate class of dollar-denominated outputs.

## Findings

- **F1** (major, segment 2): In the standalone description, “Studie, Daten oder einen nummerierten Befund” leaves the relationship between the study and its data implicit. The shorthand “Befundlinks” also makes it less clear that readers get links to individual findings.  
  Proposed fix: Schreiben Sie über eine Bitcoin-Studie? So zitieren Sie die Studie, ihre Daten oder einen einzelnen nummerierten Befund – mit fertigen Zitierangaben, BibTeX- und RIS-Dateien sowie Links zu den einzelnen Befunden.
- **F2** (major, segment 23): “Rückgang der Rundung in Bitcoin” can read as a decline in the act of rounding. The finding concerns how often amounts were round when expressed in Bitcoin, not how often someone rounded them.  
  Proposed fix: Einer der nummerierten Befunde dieser Studie ist, dass Beträge in Bitcoin seltener rund waren. Der Befund ist über <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">einen eigenen Link</a> erreichbar.
- **F3** (major, segment 33): “kleine Outputs in Dollar häufiger rund sind” can be read as referring to small outputs denominated in dollars. The study compares the same Bitcoin output amounts expressed in dollars and assessed against two step sizes in sats.  
  Proposed fix: Die Studie stellt fest: Bei kleinen Outputs sind die Beträge in Dollar gerechnet häufiger rund als in Bitcoin bei Schritten von 10.000 sats, aber nicht häufiger als bei Schritten von 1.000 sats.

## Could not verify

- Whether “Cite this study” matches the visible section label on German study pages (segments 8 and 13).
- The citation entries, Python example and example output introduced in segments 16, 20 and 26–27 were not supplied.
