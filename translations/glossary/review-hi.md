# Translation review: /hi/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `93177ee86d44466487b6a7f3e508a537d5390dcc1c21c59fe4459bb3d86b9811`; 23762 tokens in, 5706 out; about $0.05.

## Verdict

Only after the fixes below. The Hindi needs to make clear what is resampled, what is divided by elapsed days, and which unit measures block space.

## Findings

- **F1** (critical, segment 18): “ऐतिहासिक डेटा के लगातार खंडों से दोबारा नमूने लेकर” says that samples are drawn from the stretches of historical data. The English says that the stretches themselves are resampled.  
  Proposed fix: हमारे अध्ययनों में यह उन मानों का दायरा है जो डेटा से मेल खाते हैं। यह दायरा ऐतिहासिक डेटा के लगातार खंडों को दोबारा नमूने के तौर पर चुनकर बनाया जाता है। इसका मतलब यह नहीं है कि वास्तविक मान के इस दायरे में होने की संभावना 95% है।
- **F2** (critical, segment 46): “ब्लॉकों के बीच के 2,015 अंतर … दिनों से भाग दिए गए” reads as though the individual gaps are divided by elapsed days. The numerator is the number of gaps, 2,015, not their durations.  
  Proposed fix: 2,016 ब्लॉक वाली पूरी कठिनाई अवधि के लिए, ब्लॉकों के बीच के अंतरालों की संख्या (2,015) को पहले और आख़िरी ब्लॉक के टाइमस्टैम्प के बीच बीते दिनों की संख्या से भाग देते हैं।
- **F3** (critical, segment 316): In “शुल्क दरें sats प्रति वर्चुअल बाइट में हैं, जो ब्लॉक जगह की एक इकाई है,” the relative clause can attach to the entire fee-rate unit. A virtual byte measures block space; sats per virtual byte measures the fee rate.  
  Proposed fix: शुल्क दरें sats प्रति वर्चुअल बाइट में मापी जाती हैं। वर्चुअल बाइट ब्लॉक में जगह मापने की एक इकाई है।

## Could not verify

- Whether the Hindi accessibility labels provided as separate attribute segments are applied on the rendered page.
