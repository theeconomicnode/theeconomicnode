# Translation review: /hi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-16; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2e9b8fb72ad01af7921899a7d2f8e51f7dc819506395d7fe8e6f25410ec2e498`; 9629 tokens in, 4655 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to distinguish when results existed from when researchers examined them, what a timestamp proves, and how the project classifies results after a protocol change.

## Findings

- **F1** (critical, segment 1): “नतीजों से पहले” says the timestamp comes before the results, rather than before the researchers look at them. The title also omits “our.”  
  Proposed fix: नतीजे देखने से पहले हम अपने परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं
- **F2** (critical, segment 10): “नतीजे दोहराए न जा सकने” implies that the results could not be replicated. The English says that attempts to replicate them failed, not that replication was impossible.  
  Proposed fix: कई प्रकाशित नतीजे अध्ययनों को दोहराने पर फिर नहीं मिले। इसके बाद मनोविज्ञान में पूर्व-पंजीकरण को बड़े पैमाने पर अपनाया गया:
- **F3** (critical, segment 10): “केवल 36% में ऐसे नतीजे मिले” makes 36% the share of replications that obtained significant results. In the English, “did” refers back to “reported”: both percentages refer to what the studies reported.  
  Proposed fix: तो मूल अध्ययनों में से 97% ने सांख्यिकीय रूप से महत्वपूर्ण नतीजे बताए थे, लेकिन दोहराए गए अध्ययनों में से केवल 36% ने ऐसे नतीजे बताए [3, 4]।
- **F4** (major, segment 14): “ब्लॉक की सीमा” can mean a limit on a single block, rather than the range of blocks included in the study.  
  Proposed fix: सटीक डेटा: किस ब्लॉक से किस ब्लॉक तक का डेटा लिया जाएगा, किसे एक अवलोकन माना जाएगा, और किसे बाहर रखा जाएगा;
- **F5** (major, segment 15): “कई परीक्षण चलाने के लिए किया जाने वाला सुधार” sounds like a fix needed to run the tests, rather than a statistical adjustment applied because several tests are run.  
  Proposed fix: परीक्षण, सीमा-मान और एक साथ कई परीक्षण चलाने पर लागू होने वाला सांख्यिकीय समायोजन;
- **F6** (critical, segment 27): “एक निश्चित समय तक मौजूद था” can mean the document remained in existence until that time. The proof establishes that it existed no later than that time, not that it remained in existence until then.  
  Proposed fix: यह साबित करता है कि ठीक यही दस्तावेज़ किसी निश्चित समय पर या उससे पहले मौजूद था।
- **F7** (major, segment 29): “टाइमस्टैम्प दस्तावेज़ को तय करता है” makes it sound as though the timestamp determines the document itself. The English says it fixes the document version, not the researchers’ conduct.  
  Proposed fix: टाइमस्टैम्प दस्तावेज़ के उस संस्करण को एक समय से जोड़ता है, हमारे व्यवहार को नहीं।
- **F8** (critical, segment 30): “शून्य, अधिक सीमित और अनिर्णायक नतीजे” can be read as promising to publish numerically zero results. “Null” is a named result type, which the glossary renders as “शून्य परिणाम (null).”  
  Proposed fix: इसके विरुद्ध हमारा बचाव यह प्रतिबद्धता है कि हम शून्य परिणाम (null), अधिक सीमित नतीजे और अनिर्णायक नतीजे <a href="/research/">शोध रजिस्टर</a> में प्रकाशित करेंगे, और हर अध्ययन का प्रोटोकॉल अध्ययन के साथ जारी करेंगे।
- **F9** (critical, segment 33): “दोबारा खोजपरक (exploratory) का लेबल लगाया जाता है” can imply that an existing exploratory label is reapplied. The English requires changing the affected analysis’s classification to exploratory.  
  Proposed fix: नतीजे देखे जाने के बाद किया गया कोई भी बदलाव दर्ज किया जाता है, और प्रभावित विश्लेषण का लेबल बदलकर ‘खोजपरक’ (exploratory) कर दिया जाता है।
- **F10** (critical, segment 35): “किसी पुष्टि वाले नतीजे की जाँच से पहले” can refer to one unspecified result. The English explicitly says the amendment was written and timestamped before any confirming result was examined.  
  Proposed fix: एक प्रोटोकॉल में पहले ही संशोधन करना पड़ा। संशोधन अलग फ़ाइल में लिखा गया और उस पर अलग से टाइमस्टैम्प लगाया गया। ये दोनों काम पुष्टि वाले किसी भी नतीजे की जाँच से पहले हुए।
- **F11** (critical, segment 39): “उस बाद की तारीख तक मौजूद था” can mean the protocol remained in existence until that date. The late proof establishes only that it existed no later than that date.  
  Proposed fix: वह प्रमाण केवल यह दिखाता है कि प्रोटोकॉल उस बाद की तारीख को या उससे पहले मौजूद था।

## Could not verify

- The two OpenTimestamps commands referred to in segments 24–25 were not supplied, so their text and order could not be checked.
