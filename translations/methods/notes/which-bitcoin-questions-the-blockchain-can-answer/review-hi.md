# Translation review: /hi/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `3dba0489f78a21c65f6f5b03f0a5a03555dcc0da6eba2c170c9b3aebc54ab1eb`; 10508 tokens in, 6251 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the scope of the public record, state the conditions for linking outside evidence more clearly, and correct the wording of the round-dollar result and its measurement limitation.

## Findings

- **F1** (critical, segment 2): “Bitcoin के रिकॉर्ड” drops “public,” expanding the scope beyond the public record. “अध्ययन से पहले” loses the specific timing before study design, and “ऑन-चेन दावे पर” does not explicitly retain “any.”  
  Proposed fix: Bitcoin के सार्वजनिक रिकॉर्ड से किन सवालों के जवाब मिल सकते हैं और किनके नहीं, इसे समझने की चार श्रेणियाँ; हम अध्ययन की रूपरेखा तय करने से पहले इनका उपयोग कैसे करते हैं, और किसी भी ऑन-चेन दावे पर इन्हें कैसे लागू करें।
- **F2** (major, segment 25): “एक-दूसरे से अलग-थलग नहीं हैं” suggests that the categories are interrelated. The English makes the more specific point that they are not mutually exclusive.  
  Proposed fix: ये चारों श्रेणियाँ ऐसी नहीं हैं कि एक के लागू होने पर बाकी लागू न हो सकें: जैसा कि अंत के उदाहरण दिखाते हैं, एक ही सवाल पर एक साथ कई सीमाएँ लागू हो सकती हैं।
- **F3** (major, segment 27): “दोनों पक्षों के बीच वास्तव में क्या गया” introduces exactly two distinct parties. The English says only that the transaction does not record what changed hands.  
  Proposed fix: वह यह दर्ज नहीं करता कि उसे किसने, क्यों या कहाँ से भेजा, या वास्तव में क्या हस्तांतरित हुआ।
- **F4** (major, segment 29): “स्वतंत्र समर्थन चाहिए” can sound like a requirement for outside endorsement. The requirement is for independent evidence supporting the specific link to on-chain activity.  
  Proposed fix: लेकिन ऐसे सबूत को चेन की किसी खास गतिविधि से जोड़ने के लिए उस संबंध के समर्थन में स्वतंत्र साक्ष्य चाहिए। ऐसा संबंध स्थापित करना संभव नहीं भी हो सकता, और निजी व्यक्तियों या निजी कंपनियों के लिए ऐसा कभी नहीं किया जाता।
- **F5** (critical, segment 32): “नमूना लेने के उतार-चढ़ाव का दोनों के बीच के अंतर पर इतना असर पड़ता है” specifically attributes the unreliable difference to sampling fluctuations. The English states that the two sets are sampled separately and that the difference is too noisy to trust, without identifying a specific source of the noise.  
  Proposed fix: क्योंकि बनाए गए और खर्च हुए कॉइन के नमूने अलग-अलग लिए जाते हैं और उनके बीच के अंतर का अनुमान इतना अस्थिर है कि उस पर भरोसा नहीं किया जा सकता।
- **F6** (major, segment 34): “मौजूदा डेटा से ऐसा जवाब निकालने की कोशिश करने के बजाय” describes avoiding an attempt to answer from existing data, but loses the specific point about not drawing more from the data than it can support.  
  Proposed fix: और जब किसी सवाल के लिए और डेटा चाहिए, तो मौजूदा डेटा जितना बता सकता है उससे आगे जाने के बजाय हम स्कैन की योजना बनाते हैं।
- **F7** (major, segment 37): “पिछले प्रतीक्षारत लेनदेन” can be read as earlier transactions that are still pending. The archived records concern transactions that were waiting for confirmation at the time, regardless of what happened later.  
  Proposed fix: इसलिए बाद में उनका अध्ययन करने के लिए उन लेनदेन का अलग से संग्रहीत डेटा चाहिए जो उस समय पुष्टि की प्रतीक्षा में थे।
- **F8** (major, segment 38): “के लेबलों के साथ चलता है” can imply that all three labels are applied together to the same claim. The English places “external dataset” alongside the other labels in the classification.  
  Proposed fix: और उस पर आधारित हर दावे पर <b>बाहरी डेटासेट</b> (external dataset) का लेबल लगाते हैं। यह उसी वर्गीकरण का हिस्सा है जिसमें <b>नोड डेटा</b> (node data) और <b>प्रॉक्सी</b> (proxy; व्यवहार का अनुमान लगाने के लिए इस्तेमाल किया जाने वाला अप्रत्यक्ष माप) के लेबल हैं।
- **F9** (critical, segment 40): “छोटे आउटपुट का 5.5% डॉलर में गोल था” uses a literal word for physical roundness and does not clearly identify the percentage as a share of outputs whose dollar amounts were round. “अपेक्षित मात्रा” can also be read as a dollar amount rather than the expected share due to chance.  
  Proposed fix: 2025 में सबसे कम मूल्य उतार-चढ़ाव वाले दिनों में छोटे आउटपुट में से 5.5% की राशि डॉलर में राउंड थी (संयोग से राउंड होने का अपेक्षित अनुपात घटाने के बाद); सबसे ज़्यादा मूल्य उतार-चढ़ाव वाले दिनों में यह अनुपात 1.2% था।
- **F10** (critical, segment 40): “शायद ऐसा किया जा सके” adds a hedge to the English statement that hourly or block-level prices could separate the two effects.  
  Proposed fix: दैनिक कीमतों से दोनों को पूरी तरह अलग नहीं किया जा सकता; हर घंटे या हर ब्लॉक की कीमतें उपलब्ध हों तो दोनों को पूरी तरह अलग किया जा सकता है।
- **F11** (major, segment 43): “दूसरी सीमाओं पर सिर्फ़ संदेह होता है” can mean that the limits themselves are doubted. The English says the team suspects that those limits exist, based on how the data is generated.  
  Proposed fix: कुछ अन्य सीमाओं के मौजूद होने की सिर्फ़ आशंका होती है, इस आधार पर कि डेटा कैसे तैयार होता है।
- **F12** (major, segment 47): “स्वतंत्र समर्थन चाहिए” can mean outside endorsement rather than independent evidence supporting the link to specific chain records.  
  Proposed fix: लेकिन उस बाहरी साक्ष्य को चेन के किसी खास रिकॉर्ड से जोड़ने के लिए उस संबंध के समर्थन में स्वतंत्र साक्ष्य चाहिए, और ऐसा संबंध स्थापित करना अक्सर संभव नहीं होता।
- **F13** (major, segment 48): “उससे पहले की बोली” reads as a single earlier bid. The English says that studying the bidding process that preceded the fee paid requires archived mempool data.  
  Proposed fix: शुल्क चुकाए जाने से पहले की बोली लगाने की प्रक्रिया का अध्ययन करने के लिए संग्रहीत mempool डेटा चाहिए (तीसरी तरह की सीमा)।
- **F14** (critical, segment 52): “यह हर सीमा की पूरी सूची नहीं है” can read as saying there is no complete list for each individual limit. The disclosure is that the note does not list all limits.  
  Proposed fix: यह सभी सीमाओं की संपूर्ण सूची नहीं है।

## Could not verify

Nothing listed.
