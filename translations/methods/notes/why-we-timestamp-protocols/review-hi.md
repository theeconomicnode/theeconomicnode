# Translation review: /hi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-17; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3e5c6a50da886acca623ff44f1c9d33b975a72e3eba38c6a2a89fb35b01b0f99`; 9665 tokens in, 3217 out; about $0.03.

## Verdict

Only after the fixes below. The title should identify whose tests are being timestamped, and the note should distinguish looking at data too early from seeing the protocol, and not yet being able to check a proof from checking it and finding a mismatch.

## Findings

- **F1** (major, segment 1): “परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं” drops both “we” and “our,” making the standalone title read as a general question rather than one about the project's own practice.  
  Proposed fix: नतीजे देखने से पहले हम अपने परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं
- **F2** (major, segment 10): “दशकों से पहले से” blurs two separate time references: advance registration is the practice, and decades is how long that practice has existed.  
  Proposed fix: क्लिनिकल ट्रायल का अग्रिम पंजीकरण दशकों से होता आया है:
- **F3** (critical, segment 29): “कि किसी ने पहले नहीं देखा” can be read as saying no one had previously seen the document. The limitation is that a timestamp cannot establish that nobody looked at the data too early.  
  Proposed fix: <b>कि किसी ने समय से पहले डेटा नहीं देखा।</b>
- **F4** (critical, segment 36): “किसी प्रोटोकॉल को उसके प्रमाण से नहीं मिला पाया है” can imply that an outsider tried to match a protocol to its proof and failed. The English says that, because no study had been published, outsiders had not yet had the opportunity to make either check.  
  Proposed fix: <b>अभी तक प्रदर्शित नहीं:</b> अभी तक कोई अध्ययन प्रकाशित नहीं हुआ है, इसलिए परियोजना से बाहर किसी को अब तक न तो किसी प्रोटोकॉल को उसके प्रमाण से मिलाकर जाँचने का मौका मिला है, न किसी प्रकाशित नतीजे की तुलना उन परीक्षणों से करने का मौका मिला है जिन्हें उसे पास करना था।

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 are not included in the supplied segments, so their preservation could not be checked.
