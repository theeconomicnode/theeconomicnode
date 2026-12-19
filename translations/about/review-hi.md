# Translation review: /hi/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `e2e8d2243838c4155b0533e0cd39b7aaac5584561f9ad409b0883919f3fbc9d1`; 8101 tokens in, 3973 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to clarify what is directly observed, which model information is disclosed, and what outside work the project takes on.

## Findings

- **F1** (major, segment 7): “वे अर्थशास्त्र के लिए अधिक व्यापक रूप से क्या सुझा सकते हैं” can read as recommendations for economics rather than as tentative implications of the evidence for economics more broadly.  
  Proposed fix: अर्थशास्त्र के व्यापक संदर्भ में उनसे क्या संकेत मिल सकते हैं
- **F2** (major, segment 10): In “और जिसे … अवलोकन से देखा गया है,” the singular “जिसे” can attach to the monetary system or to the record. The English contrasts observed transaction information with self-reported information.  
  Proposed fix: इससे Bitcoin उन गिने-चुने मौद्रिक तंत्रों में से एक बन जाता है जिनके सभी पुष्ट लेनदेन किसी नमूने के बजाय एक संपूर्ण सार्वजनिक रिकॉर्ड में दर्ज हैं। इन लेनदेनों की जानकारी अवलोकन से मिलती है, न कि लोगों की अपनी रिपोर्टों से।
- **F3** (major, segment 10): “लोग या उनके कारण नहीं” does not clearly say that the record reveals neither the people behind the transactions nor their reasons for making them.  
  Proposed fix: रिकॉर्ड में सिक्के, राशियाँ, शुल्क और समय दिखते हैं, लेकिन यह नहीं दिखता कि लेनदेन किसने किए या क्यों किए।
- **F4** (major, segment 24): “सटीक मॉडलों के नाम” can mean the names of accurate models. The English says the materials identify precisely which models were used, not that the models themselves were accurate.  
  Proposed fix: हर अध्ययन की शोध सामग्री में इस्तेमाल किए गए मॉडलों के ठीक-ठीक नाम दिए जाते हैं।
- **F5** (major, segment 27): “इसे कैसे सत्यापित करें” points to a specific item or to the record just mentioned. The English “verify one” says the methods explain how to verify an individual instance, most likely a timestamp.  
  Proposed fix: If “one” means a timestamp: <a href="/methods/">हमारे तरीके</a> बताते हैं कि किसी टाइमस्टैम्प को कैसे सत्यापित करें।
- **F6** (major, segment 36): “कुछ सीमित काम भी करता है” can describe work that is limited in scope. The English limits the number of engagements, not the scope of each engagement.  
  Proposed fix: The Economic Node अपने शोध पर आधारित पेशेवर काम भी लेता है, लेकिन कम संख्या में:
- **F7** (major, segment 36): “औपचारिक रूप से सौंपी गई जाँचें” adds a formality requirement and can sound like internally assigned investigations. The English refers to investigations commissioned by clients.  
  Proposed fix: ग्राहकों के अनुरोध पर उनके लिए की जाने वाली जाँचें
- **F8** (major, segment 36): In “किसी संगठन के अपने उपयोग के लिए अपने प्रकाशित मापों के एकबारगी एक्सट्रैक्ट,” the second “अपने” can make the published measures sound like the client organization's. The English refers to The Economic Node's measures and offers extracts on a one-off basis.  
  Proposed fix: साथ ही किसी संगठन के अपने उपयोग के लिए परियोजना के प्रकाशित मापों से एक बार उपलब्ध कराए जाने वाले डेटा के अंश।

## Could not verify

- Segment 27: “one” most likely refers to a timestamp, but the supplied text does not establish whether the intended referent is a timestamp or a protocol.
