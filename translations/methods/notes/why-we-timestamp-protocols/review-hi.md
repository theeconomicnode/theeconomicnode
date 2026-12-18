# Translation review: /hi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8dfd72a4bd5755c8f08a3f0953877d463360eeda4568dd5c7878c41a50bf65e8`; 9687 tokens in, 3167 out; about $0.03.

## Verdict

Only after the fixes below. The standalone title should make clear that the note is about the project’s own tests, and the limitation section should distinguish what the timestamp establishes about the document from what it cannot establish about the researchers’ actions.

## Findings

- **F1** (major, segment 1): “परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं” omits both “we” and “our.” As a standalone title, it can read as a general explanation rather than an account of the project’s own practice.  
  Proposed fix: नतीजे देखने से पहले हम अपने परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं
- **F2** (critical, segment 29): “दस्तावेज़ के उस संस्करण को एक समय से जोड़ता है” describes a link to a particular time rather than what the timestamp establishes: that the exact version existed by that time. It can also be read as pinpointing when the version came into existence.  
  Proposed fix: टाइमस्टैम्प यह साबित करता है कि दस्तावेज़ का ठीक वही संस्करण उस समय तक मौजूद था; यह साबित नहीं करता कि हमने क्या किया।

## Could not verify

- Segments 24–25 refer to two OpenTimestamps commands, but the command block was not supplied, so its preservation could not be checked.
- Segment 9 does not specify whether “output size” means the amount of bitcoin in an output or its size in bytes. The Hindi preserves that ambiguity.
