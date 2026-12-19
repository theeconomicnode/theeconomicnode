# Translation review: /hi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `abb18f4758eeda4850522ed5bc7a1439e74a254643d24124303706f9fab67b69`; 9691 tokens in, 4581 out; about $0.03.

## Verdict

Only after the fixes below. The translation should distinguish a decline from a lower frequency, preserve the distinction between contradictory evidence and refutation, and identify what is deposited before the DOIs appear.

## Findings

- **F1** (major, segment 5): “वही सीमाएँ व स्पष्टीकरण” turns “the same qualifications” into limits and explanations. The English refers to the conditions and limits that qualify the study’s claims, not to explanatory material in general.  
  Proposed fix: वही संस्करण, वही संख्याएँ और दावों पर लागू वही शर्तें और सीमाएँ।
- **F2** (critical, segment 23): “बिटकॉइन में गोल राशियों का कम बार मिलना” says that round amounts occur less often, but does not say that their frequency declined. It can be read as a comparison with another currency or benchmark rather than as a decline.  
  Proposed fix: उस अध्ययन में, बिटकॉइन में गोल राशियाँ मिलने की दर में गिरावट उसके क्रमांकित निष्कर्षों में से एक है, जिसका <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">अपना लिंक</a> है।
- **F3** (critical, segment 25): “खंडित” and “उसका खंडन करता है” suggest that the finding has been refuted. “Contradicted” and “contradicts” say that a later study produced a conflicting result, not that it definitively disproved the original finding.  
  Proposed fix: Replace “खंडित” with “जिसके विपरीत परिणाम मिले” and “या उसका खंडन करता है” with “या उसके विपरीत परिणाम देता है”.
- **F4** (major, segment 31): In “वे जमा होते ही दिखने लगते हैं”, “वे” refers to the DOIs, making it sound as though the DOIs are deposited. The English says that the DOIs appear once the study is deposited.  
  Proposed fix: नया अध्ययन जमा होते ही उसके DOI दिखने लगते हैं, आमतौर पर प्रकाशन के एक दिन के भीतर; तब तक, उद्धरण में संस्करण वाला वेब पता ही स्थिर संदर्भ है।

## Could not verify

- The sample citation entries introduced in segments 16 and 20 and the Python snippet and sample output referenced in segments 26–27 were not supplied.
- In segment 34, the English “They” does not unambiguously identify whether it refers to the studies or to the adversarial reviews. The translation explicitly chooses the reviews.
