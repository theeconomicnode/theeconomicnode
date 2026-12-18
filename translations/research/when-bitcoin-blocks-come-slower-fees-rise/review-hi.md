# Translation review: /hi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `21c6a759af3d224fd7e49f76060b1fa0391247783450892ddcaa0970e5e3bff1`; 28417 tokens in, 7641 out; about $0.07.

## Verdict

Only after the fixes below. The Hindi needs to preserve what the two concentration scenarios actually do, how the pre-set rule limits the reported conclusion, and what the fee-floor analysis and timestamp caveat do and do not say.

## Findings

- **F1** (major, segment 2): “भरावट और पूल संकेंद्रण का असर” can be read as an unresolved question about their direct effect on fees. The shorthand in the English refers to whether they change the fee response to slower blocks.  
  Proposed fix: ब्लॉक की भरावट और पूल संकेंद्रण से यह प्रतिक्रिया बदलती है या नहीं: अनसुलझा।
- **F2** (critical, segment 87): “(यह विश्लेषण इसे बिल्कुल स्थापित नहीं करता)” adds an emphatic judgment that is not in the English. The source limits what the estimate shows without adding a separate, absolute-sounding assessment of the analysis.  
  Proposed fix: इससे यह नहीं पता चलता कि शुल्क प्रतिक्रिया नहीं दे सकते थे या कि शुल्क के उस न्यूनतम स्तर पर टिके रहने की वजह से प्रतिक्रिया लगभग शून्य रही।
- **F3** (major, segment 101): “उन ब्लॉकों को पूलों से जोड़ने के दो परिदृश्यों” says unidentified blocks are assigned to pools. The scenarios instead count those blocks as coming from separate miners or from one miner; they do not match those blocks to identified pools.  
  Proposed fix: और क्षमता सीमित करने के एक परखने योग्य पूर्वानुमान की जाँच करता है: पूल संकेंद्रण अधिक होने पर प्रतिक्रिया ज़्यादा मज़बूत होगी। जिन ब्लॉकों का पूल पता नहीं चला, उन्हें माइनरों को आवंटित करने के दो परिदृश्यों में यह जाँच की गई। सवाल अनसुलझा रहा।
- **F4** (major, segment 135): “अंतराल वृत्ताकार मूविंग-ब्लॉक बूटस्ट्रैप हैं” identifies the intervals as the bootstrap itself rather than saying how the intervals were calculated.  
  Proposed fix: अंतराल वृत्ताकार मूविंग-ब्लॉक बूटस्ट्रैप की पर्सेंटाइल विधि से निकाले गए हैं (हर खंड में 8 जोड़े; 2,000 पुनर्नमूने)।
- **F5** (critical, segment 137): “H2 और H1b उसे स्पष्ट करते हैं” makes qualification sound like clarification, and “साथ ... भी बताया गया है” makes H1b sound like a separate result merely listed alongside the conclusion. The English says the pre-set rule limits what can be concluded and that H1b qualifies the relationship that is reported.  
  Proposed fix: नतीजों की व्याख्या के लिए पहले से तय नियम के तहत (H3 अनसुलझा: निष्कर्ष को संबंध और भरावट तक सीमित रखें; H2 और H1b तय करते हैं कि इनके बारे में क्या कहा जा सकता है), भरावट वाला वाक्य हटा दिया गया है क्योंकि H2 समर्थित नहीं है। निष्कर्ष ब्लॉक आपूर्ति और शुल्क दरों के बीच के संबंध तक सीमित है, इस विशिष्टता के साथ कि पहले से तय तुलना में सस्ते छोर पर प्रतिक्रिया अधिक मज़बूत पाई गई (समर्थित परिणाम H1b)। भरावट को निष्कर्ष के रूप में रिपोर्ट नहीं किया गया है।
- **F6** (major, segment 140): “पहले ही जाँचे जा चुके डेटा” can suggest that the data had already undergone a formal check. The source distinguishes earlier exploration from the later pre-specified checks and uses the glossary term for that distinction.  
  Proposed fix: ये पहले से खोजे गए डेटा पर पूर्व-निर्धारित जाँचें हैं, अलग रखे गए डेटा से पुष्टि नहीं।
- **F7** (critical, segment 143): “पुष्ट ब्लॉकों से बाहर होने पर” can suggest that transactions are removed after confirmation. The selection mechanism in the English is that low-fee transactions fail to make it into the blocks being measured, which can raise p10 even if bids do not change.  
  Proposed fix: अगर कम शुल्क वाले लेनदेन पुष्ट ब्लॉकों में शामिल नहीं हो पाते, तो ब्लॉक का p10 बढ़ सकता है, भले ही किसी ने अपनी बोली न बदली हो। इसलिए बोली और चयन, दोनों संभावित तंत्र हैं।
- **F8** (critical, segment 178): “लगभग दो घंटे तक क्रम से बाहर हो सकते हैं” can mean the timestamps remain out of order for about two hours. The two hours refer to the size of the discrepancy between timestamps, not how long the condition lasts.  
  Proposed fix: ब्लॉक के टाइमस्टैम्प माइनर तय करते हैं। ब्लॉकों के क्रम में बाद के किसी ब्लॉक का टाइमस्टैम्प पहले के किसी ब्लॉक के टाइमस्टैम्प से लगभग दो घंटे तक पीछे हो सकता है। यह अंतर दो सप्ताह की अवधि के मुकाबले छोटा है।
- **F9** (major, segment 185): “भीड़, कीमत और SegWit अपनाने के मुकाबले दैनिक शुल्क दरों का अनुमान” reads as a direct comparison of fee rates with those quantities. The English describes estimating fee rates in relation to those explanatory variables.  
  Proposed fix: 2016–2021 के लिए आँकते हैं कि दैनिक शुल्क दरों का नेटवर्क की भीड़, बिटकॉइन की कीमत और SegWit अपनाए जाने से क्या संबंध है
- **F10** (major, segment 186): “उन ब्लॉकों को पूलों से जोड़ने के दो परिदृश्यों” incorrectly describes the two scenarios as matching unidentified blocks to pools rather than counting them under alternative miner assignments.  
  Proposed fix: और क्षमता सीमित करने के एक परखने योग्य पूर्वानुमान की जाँच करता है: पूल संकेंद्रण अधिक होने पर प्रतिक्रिया ज़्यादा मज़बूत होगी। जिन ब्लॉकों का पूल पता नहीं चला, उन्हें माइनरों को आवंटित करने के दो परिदृश्यों में यह जाँच की गई। सवाल अनसुलझा रहा।
- **F11** (major, segment 193): “पूर्व शोध जाँचें” can mean earlier checks of this study. The audit entry is about checks of prior research.  
  Proposed fix: पहले के शोध की जाँच: शुरुआत में चरण A, फ़्रीज़ करने से पहले क्षमता सीमित करने पर चरण B

## Could not verify

- Segment 167: The English does not unambiguously say how to classify a mixed case in which one concentration bound is opposite to the prediction and the other shows no material interaction. The Hindi chooses the reading that both bounds must fall in the same class; the P020 protocol text was not supplied to verify that choice.
- The destination pages were not supplied, so I could not verify whether internal link text such as segment 124 is an official page title subject to the English-title-plus-bracketed-translation rule or descriptive navigation text.
