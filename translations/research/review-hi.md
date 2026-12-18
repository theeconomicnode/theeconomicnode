# Translation review: /hi/research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `0b4ac7b3dc769c41d88d1cf462ef8e065bcbda2af80bce2b78793a67f5aa06fc`; 5684 tokens in, 2178 out; about $0.02.

## Verdict

Only after the fixes below. The translation needs to distinguish null results from numerical zero, previously explored data from data that were merely found, and aggregate datasets from comprehensive ones. It also needs to clarify what the register makes available and how each study identifies the evidence for when its protocol was fixed.

## Findings

- **F1** (critical, segment 4): “शून्य और अधिक सीमित परिणाम” can be read as results with a numerical value of zero and omits the glossary’s explicit null-result label.  
  Proposed fix: हम जो कुछ भी प्रकाशित करते हैं उसकी प्रामाणिक सूची, जिसमें शून्य परिणाम (null) और अधिक सीमित परिणाम भी शामिल हैं।
- **F2** (major, segment 4): “हर अध्ययन का अपना पृष्ठ उसका वर्तमान संस्करण बताता है” says the page identifies the current version. The English says the current version itself is available on that page.  
  Proposed fix: हर अध्ययन का वर्तमान संस्करण उसी के पृष्ठ पर उपलब्ध है, और सुधार नीचे सूचीबद्ध हैं।
- **F3** (major, segment 6): “प्रोटोकॉल के विरुद्ध परखा गया है” can read as testing in opposition to the protocol, rather than using the protocol as the standard for the test.  
  Proposed fix: मूल अनुभवजन्य निष्कर्ष, जिन्हें रन से पहले तय किए गए प्रोटोकॉल को कसौटी बनाकर परखा गया है।
- **F4** (critical, segment 16): “पहले से खोजा गया डेटा” can mean data that had already been found. The distinction is whether the data had already been explored or had been held out.  
  Proposed fix: <b>सवाल और एक छोटा उत्तर,</b> साथ में परिणाम का प्रकार, जो बताता है कि परीक्षण में उस डेटा का उपयोग किया गया जिसकी पहले ही पड़ताल की जा चुकी थी या उस डेटा का जिसे अलग रखा गया था।
- **F5** (major, segment 18): “जहाँ हमारे पास है वहाँ” leaves the condition implicit, and “अध्ययन बताता है कि कौन सा” does not clearly say that the study identifies which of the two sources it uses as evidence.  
  Proposed fix: <b>पद्धति और उसका फ़्रीज़ किया गया प्रोटोकॉल।</b> इसमें परीक्षण, पास/फ़ेल के नियम और इस बात का साक्ष्य शामिल है कि वे कब तय किए गए थे। अगर हमारे पास रन से पहले लगाया गया Bitcoin टाइमस्टैम्प है, तो वही साक्ष्य दिया जाता है; नहीं तो हमारा आंतरिक रिकॉर्ड दिया जाता है। अध्ययन में बताया जाता है कि इन दोनों में से किसका इस्तेमाल किया गया है।
- **F6** (critical, segment 19): “वह जो कोई परिणाम नहीं दिखाता” can mean what no result shows. The English refers to what the particular result does not show.  
  Proposed fix: <b>साक्ष्य हमें क्या नहीं बता सकता:</b> परिभाषाएँ, सीमाएँ और वे बातें जो उस परिणाम से पता नहीं चलतीं।
- **F7** (major, segment 20): “समग्र डेटासेट” can mean comprehensive or complete datasets. The English specifies datasets containing aggregated data.  
  Proposed fix: <b>डेटा और कोड।</b> समेकित डेटासेट और वह कोड जो हर चार्ट और तालिका को दोबारा बनाता है।
- **F8** (major, segment 22): “अध्ययन पर” can be read as ‘about the study’ rather than identifying the study page as one of the two places where dated corrections appear.  
  Proposed fix: <b>सुधार,</b> तारीख़ के साथ, अध्ययन के पृष्ठ पर और नीचे दी गई सूची में।

## Could not verify

Nothing listed.
