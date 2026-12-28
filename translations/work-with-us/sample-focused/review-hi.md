# Translation review: /hi/work-with-us/sample-focused/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `70e2089fa0f634a0819abe3dfddc67f27ce8259e4d6df7f07761ec8a8ff252fb`; 16301 tokens in, 10128 out; about $0.07.

## Verdict

Only after the fixes below. The Hindi obscures the reset and several measures, and it needs to distinguish the study’s evidence from proof and the reproduction of published results from an independent check of the blockchain.

## Findings

- **F1** (major, segment 1): “केंद्रित विश्लेषण नमूना” is an unnatural noun stack, and “कठिनाई रीसेट” does not tell a standalone reader that the difficulty of mining is being set again.  
  Proposed fix: केंद्रित विश्लेषण का नमूना: माइनर और माइनिंग की कठिनाई का दोबारा निर्धारण
- **F2** (major, segment 2): “कठिनाई रीसेट” is opaque in a standalone description, and “प्रमाण” can make the published study sound like proof rather than the source of evidence.  
  Proposed fix: केंद्रित विश्लेषण रिपोर्ट का नमूना: एक ग्राहक पूछता है कि माइनिंग की कठिनाई दोबारा तय होने से पहले माइनरों की गति घटती है या नहीं, और अगर घटती है, तो कितनी। इस रिपोर्ट के लिए साक्ष्य हमारे अपने प्रकाशित अध्ययन से लिए गए हैं।
- **F3** (major, segment 3): “कमीशन शोध” can be read as research about a commission or a fee, rather than research a client requests.  
  Proposed fix: The Economic Node · ग्राहक के अनुरोध पर किया गया शोध
- **F4** (major, segment 4): “कमीशन किए गए शोध प्रश्न” makes it sound as if the client ordered a question rather than research to answer one.  
  Proposed fix: केंद्रित विश्लेषण · नमूना रिपोर्ट · ऐसे प्रश्न का उदाहरण जिसकी जाँच ग्राहक ने करवाई
- **F5** (major, segment 5): “शोध प्रश्न कमीशन करने” obscures what the client requests, and “आकार” in the link does not identify the available sizes of the commissioned projects.  
  Proposed fix: The Economic Node की केंद्रित विश्लेषण रिपोर्ट का एक उदाहरण। यह दिखाता है कि किसी प्रश्न की जाँच करवाने पर ग्राहक को क्या मिलता है। ग्राहक और परियोजना काल्पनिक हैं; जिस अध्ययन पर रिपोर्ट आधारित है, वह और उसके निष्कर्ष वास्तविक हैं। <a href="/work-with-us/">देखें कि छोटे-बड़े कामों के लिए क्या विकल्प हैं और काम कैसे होता है</a>।
- **F6** (major, segment 6): “ग्राहक ने जो प्रश्न कमीशन किया” says the question itself was commissioned, rather than its investigation.  
  Proposed fix: वह प्रश्न जिसकी जाँच ग्राहक ने करवाई
- **F7** (major, segment 7): “एक उद्योग के रूप में माइनरों के पास … प्रोत्साहन दिखता है” obscures that the apparent incentive is for the industry as a whole, not a statement about the motive of any individual miner.  
  Proposed fix: ऐसा लगता है कि माइनिंग की कठिनाई दोबारा तय होने से पहले गति घटाने में माइनिंग उद्योग का सामूहिक फ़ायदा है। क्या माइनर ऐसा करते हैं, और अगर हाँ, तो उनकी गति कितनी घटती है?
- **F8** (major, segment 10): “कमीशन शोध” obscures which work the publication policy covers. “क्लाइंट, … निश्चित फीस पर” also leaves the funding disclosure awkwardly incomplete: the client paid the fixed fee agreed in writing before work began.  
  Proposed fix: सार्वजनिक रूप से उपलब्ध डेटा, जिसमें सार्वजनिक ब्लॉकचेन भी शामिल है, का इस्तेमाल करके ग्राहक के अनुरोध पर किया गया शोध रिपोर्ट सौंपने के छह महीने बाद प्रकाशित किया जाता है, नतीजा चाहे जो भी हो। ग्राहक का नाम कभी नहीं बताया जाता। … भुगतान किसने किया: ग्राहक ने वह निश्चित शुल्क दिया जो काम शुरू होने से पहले लिखित रूप में तय किया गया था।
- **F9** (critical, segment 14): In “धीमेपन का, या इतने बाद के दर्ज समय का, कोई संकेत नहीं मिला जो मायने रखे”, the size qualification appears to apply only to the recorded times. The English does not rule out a slowdown of any size; it says neither effect was large enough to matter on average. The wording also risks suggesting that the times were recorded later, rather than that the recorded values were later.  
  Proposed fix: पूरे नेटवर्क का औसत देखने पर हमें ऐसा कोई संकेत नहीं मिला कि गति में कमी या दर्ज समय का बाद की ओर बदलाव इतना बड़ा था कि वह मायने रखे। इससे यह नहीं कहा जा सकता कि किसी भी माइनर या समूह ने कभी ऐसा नहीं किया।
- **F10** (critical, segment 17): “चेन का स्वतंत्र पाठ” does not clearly disclose that the blockchain records were not independently read.  
  Proposed fix: प्रकाशित ब्लॉक समयों पर फ़्रीज़ किया गया कोड दोबारा चलाने से नतीजों की फ़ाइल प्रकाशित फ़ाइल से बाइट-दर-बाइट मेल खाई; यहाँ चेन (ब्लॉकचेन) के रिकॉर्ड स्वतंत्र रूप से नहीं पढ़े गए।
- **F11** (critical, segment 18): “दो-साप्ताहिक” can be read as twice a week rather than every two weeks. “औसत अंतिम दिन” makes the averaging unclear, and “हर खंड का अंतिम ब्लॉक … 74 सेकंड” reads as a 74-second shift in every stretch, whereas segment 43 makes clear that 74 seconds is the average.  
  Proposed fix: संक्षेप में: प्रश्न यह है कि क्या माइनर हर दो हफ़्ते में होने वाले कठिनाई समायोजन से ठीक पहले मिलकर अपनी गति घटाते हैं। ऐसा करने में फ़ायदा है, क्योंकि कम गति वाली अवधि से हर माइनर के लिए माइनिंग आसान हो जाती है। जिन 235 अवधियों को हमने परखा, उनमें अंतिम दिन की गति उससे पहले के पाँच दिनों की तुलना में औसतन 1.6% कम थी, अवधि के बीच में की गई वैसी ही तुलना का अंतर घटाने के बाद। इन अवधियों के अंतिम ब्लॉक का दर्ज समय औसतन 74 सेकंड बाद का था: अपेक्षित समय दोनों ओर के अंतरालों से निकाला गया और इस अंतर में से अवधि के बाकी ब्लॉकों के लिए उसी माप का औसत घटाया गया। हमने पहले से तय किया था कि 5% और 600 सेकंड वे सबसे छोटे प्रभाव होंगे जो मायने रखते।
- **F12** (major, segment 19): “प्रभाव आकारों के सामने” is an opaque calque in alt text, and the repeated “बनाम” does not make clear that 5% and 600 seconds are the values set in advance, not competing estimates.  
  Proposed fix: दो नतीजों की तुलना पहले से तय मानों से की गई है। अंतिम दिन की गति 1.6% कम थी (अंतराल −0.7% से +3.9%); पहले से तय मान 5% था। अंतिम ब्लॉक का दर्ज समय अपेक्षा से 74 सेकंड बाद का था (अंतराल 18 से 132 सेकंड); पहले से तय मान 600 सेकंड था।
- **F13** (major, segment 29): “बिंदीदार रेखा” describes a dotted line; the English identifies a dashed line.  
  Proposed fix: बिंदु: अनुमान। पट्टी: अंतराल। डैश वाली रेखा: पहले से तय सबसे छोटा प्रभाव जो मायने रखता। पूरे नेटवर्क के औसत।
- **F14** (major, segment 31): “ब्लॉक धीमेपन, या बाद के दर्ज समय, दिखाते हैं … और कितनी?” obscures what slows down, whether the recorded time itself is later, and what is being quantified.  
  Proposed fix: <strong>प्रश्न।</strong> क्या दो हफ़्ते की हर अवधि के अंत के करीब ब्लॉक बनने की गति में कमी या ब्लॉकों में दर्ज समय का बाद की ओर बदलाव दिखता है, जिससे अगली बार कठिनाई तय होने पर माइनिंग आसान हो जाती? अगर ऐसा है, तो गति कितनी घटी या दर्ज समय कितना बदला? इसे पूरे नेटवर्क के औसत पर परखा गया, किसी एक माइनर के लिए नहीं।
- **F15** (major, segment 32): “प्रमाण” can imply proof, and “अध्ययन ने उसके फ़्रीज़ किए प्रोटोकॉल, कोड और डेटा के साथ पढ़ा” does not clearly attribute the protocol, code and data to the published study.  
  Proposed fix: <strong>साक्ष्य।</strong> सार्वजनिक ब्लॉकचेन के रिकॉर्ड, जिन्हें हमारे अपने प्रकाशित अध्ययन में पढ़ा गया, और उस अध्ययन का फ़्रीज़ किया गया प्रोटोकॉल, कोड और डेटा। किसी वास्तविक परियोजना में हम ग्राहक के साथ दायरा तय करते हैं और निर्धारित करते हैं कि सार्वजनिक डेटा से क्या स्थापित किया जा सकता है।
- **F16** (critical, segment 33): “नवंबर 2026 के अंत तक” can imply coverage through the end of the month. The English only specifies a cutoff in late November.  
  Proposed fix: <strong>अवधि।</strong> दिसंबर 2009 से नवंबर 2026 के आख़िरी दिनों तक, दो हफ़्ते की हर दूसरी अवधि (470 पात्र अवधियों में से 235)।
- **F17** (critical, segment 34): “रुझान के सामने” obscures the comparison with the five-day trend. “अंतिम ब्लॉक में जाने वाले अंतराल और उससे निकलने वाले अंतराल” does not clearly identify the two time gaps used in the calculation.  
  Proposed fix: <strong>माप।</strong> अंतिम दिन की गति की तुलना उससे पहले के पाँच दिनों के रुझान से की गई (इस माप में एक दिन 144 ब्लॉक का है)। इसमें से अवधि के बीच में की गई वैसी ही तुलना का अंतर घटाया गया। दूसरा माप अंतिम ब्लॉक के दर्ज समय में बदलाव का था, सेकंड में: पिछले ब्लॉक से अंतिम ब्लॉक तक के समयांतराल और अंतिम ब्लॉक से अगले ब्लॉक तक के समयांतराल के अंतर का आधा लिया गया। फिर उसमें से उसी अवधि के बाकी ब्लॉकों के लिए इसी माप का औसत घटाया गया।
- **F18** (critical, segment 36): “परखे गए डेटा के चलने से पहले” obscures the order of operations: the protocol fixed the tests and thresholds before the analysis was run on the test data. “दर्ज समय पर 600 सेकंड” also fails to say that 600 seconds is the size of the shift.  
  Proposed fix: <strong>फ़्रीज़ किया गया प्रोटोकॉल पढ़ा</strong>, जिसमें परीक्षण वाले डेटा पर विश्लेषण चलाने से पहले ही परीक्षण और मायने रखने वाले सबसे छोटे प्रभाव तय कर दिए गए थे: अंतिम दिन गति में 5% की कमी या अंतिम ब्लॉक के दर्ज समय में 600 सेकंड का बदलाव।
- **F19** (critical, segment 43): “दर्ज समय पर … दबाव” suggests pressure being applied rather than a measured shift in the recorded time. The parenthetical also makes it unclear that the gaps on either side define the expected time and that the comparison is adjusted using the other blocks.  
  Proposed fix: <strong>दर्ज समय में इतना बड़ा बदलाव नहीं कि वह मायने रखे।</strong> किसी अवधि के अंतिम ब्लॉक का दर्ज समय औसतन अपेक्षा से 74 सेकंड बाद का था। अपेक्षित समय उसके दोनों ओर के अंतरालों से निकाला गया और इसमें से अवधि के बाकी ब्लॉकों के लिए उसी माप का औसत घटाया गया। अंतराल 18 से 132 सेकंड था। पहले से तय 600 सेकंड का मान इस अंतराल की ऊपरी सीमा से काफ़ी ऊपर है।
- **F20** (critical, segment 52): “प्रमाण नहीं है” can mean only that the other half is not proof, leaving open its use as evidence. The English excludes it as evidence and shows it for comparison.  
  Proposed fix: नियम फ़्रीज़ किए जाने से पहले डेटा के दूसरे आधे हिस्से पर विश्लेषण चलाया गया था। उसे तुलना के लिए दिखाया गया है; वह साक्ष्य नहीं है।
- **F21** (major, segment 53): “वर्षों का एक समूह अंतिम दिन धीमा दिखा” makes the group of years itself sound slow. The observation concerns the last-day pace of the stretches in that group. “उसी नेट माप” also obscures that the two figures use the same adjusted measure.  
  Proposed fix: <strong>वर्षों के एक समूह में अंतिम दिन ब्लॉक बनने की गति कम दिखी।</strong> 2018 से 2021 की अवधियों में, उसी समायोजित माप पर, अंतिम दिन की गति परखे गए आधे हिस्से में 5.1% कम थी (49 अवधियाँ) और दूसरे आधे हिस्से में 0.8% कम थी।
- **F22** (critical, segment 54): “पैदा कर सकती थीं” can read as a past, unrealized possibility. The English offers software or pool practices as a possible explanation for a small shift, without saying whether they caused it.  
  Proposed fix: किसी के घड़ी का समय बदले बग़ैर भी, अवधि के अंत में माइनिंग सॉफ़्टवेयर या पूलों में अपनाए जाने वाले तौर-तरीकों से दर्ज समय में थोड़ा बदलाव आ सकता है।
- **F23** (critical, segment 58): “चेन से स्वतंत्र पुनर्निर्माण” can mean a reconstruction independent of the chain. The limitation is that the authors did not independently reconstruct the data from the chain.  
  Proposed fix: हमने प्रकाशित पैकेज दोबारा चलाया; चेन के रिकॉर्ड से डेटा स्वतंत्र रूप से नए सिरे से तैयार नहीं किया।
- **F24** (major, segment 59): “यह प्रमाण” can describe the material as proof, whereas the heading introduces the limits of what the evidence can tell us.  
  Proposed fix: 6. इन साक्ष्यों से क्या पता नहीं चलता
- **F25** (major, segment 64): “पूल का पीछा करे” suggests chasing pools rather than tracking each pool separately across the same periods. In “हर ब्लॉक किस पूल ने माइन किया, जिसे इस रिपोर्ट ने उपयोग नहीं किया”, the relative pronoun also obscures that it was the pool-attribution data that the report did not use.  
  Proposed fix: पहले से तय किया गया ऐसा परीक्षण जो उन्हीं अवधियों के दौरान अलग-अलग माइनिंग पूलों का अध्ययन करे। इसके लिए ऐसा डेटा चाहिए जो बताए कि हर ब्लॉक किस पूल ने माइन किया। इस रिपोर्ट में उस डेटा का इस्तेमाल नहीं हुआ। कोई पूल एक अकेला माइनर नहीं होता, इसलिए अगर पूलों के स्तर पर कोई पैटर्न मिलता, तो भी उसकी सावधानी से व्याख्या करनी पड़ती।
- **F26** (critical, segment 68): “ब्लॉकों की तारीख़ गलत लिखते हैं” narrows the untested scenario to incorrect calendar dates. In context, the limitation concerns incorrect times recorded in blocks, whether or not the calendar date changes.  
  Proposed fix: यह रिपोर्ट उस प्रस्तावित हमले की जाँच नहीं करती जिसमें अधिकांश कंप्यूटिंग शक्ति वाले माइनर ब्लॉकों में गलत समय दर्ज करते हैं। यह भी नहीं परखती कि नियमों में प्रस्तावित बदलाव उस हमले को रोक पाता या नहीं।

## Could not verify

Nothing listed.
