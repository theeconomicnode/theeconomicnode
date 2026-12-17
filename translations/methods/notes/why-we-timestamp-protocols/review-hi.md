# Translation review: /hi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `83d630e8a39ff7fb52ee35a499b82e5a999bc6d7be0ca4fda1ee352821158f37`; 9675 tokens in, 3561 out; about $0.03.

## Verdict

Only after the fixes below. The title should identify whose practice the note describes, and the wording about confirmation results and evidence should preserve the scope of the safeguards and the limits of what was verified.

## Findings

- **F1** (major, segment 1): “परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं” can read as a general question about why people timestamp tests. The English explicitly says “we” and “our tests,” framing the note as an explanation of the project's own practice.  
  Proposed fix: नतीजे देखने से पहले हम अपने परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं
- **F2** (critical, segment 33): “पुष्टि वाले नतीजे” can mean results that support the hypothesis. The deadline applies before any results from the confirming run are examined, whether or not they support the hypothesis.  
  Proposed fix: सुधार एक नया, तारीख वाला संशोधन होता है, जिसका अपना टाइमस्टैम्प होता है और जो पुष्टि के लिए किए गए रन के नतीजों की जाँच से पहले किया जाता है।
- **F3** (critical, segment 35): “पुष्टि वाले किसी भी नतीजे” can narrow the timing claim to results that support the hypothesis. The English says that the amendment was written and timestamped before any result from the confirming run was examined.  
  Proposed fix: ये दोनों काम पुष्टि के लिए किए गए रन के किसी भी नतीजे की जाँच से पहले हुए।
- **F4** (major, segment 39): “किस तरह का प्रमाण” reuses the word for the Bitcoin proof earlier in the paragraph. The English switches to the broader “evidence,” which also covers an internal dated record that does not independently prove the protocol was frozen before the run.  
  Proposed fix: हर अध्ययन बताता है कि उसके पास किस तरह का साक्ष्य है।

## Could not verify

- The two OpenTimestamps commands mentioned in segments 24–25 are not included, so their preservation in the translation could not be checked.
