# Translation review: /hi/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `02a73abb8b70b396862b06ef7af8ee42a13a8c3c3ba46100699303c8b25363af`; 8443 tokens in, 6193 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to distinguish statistical significance from economic importance, clarify what the reported ratios and BTC thresholds refer to, and make clear what a test can and cannot establish.

## Findings

- **F1** (major, segment 2): “परीक्षण की पहचान-क्षमता तय करते हैं” suggests that the studies set the test’s detection capability, rather than specifying what the design can detect.  
  Proposed fix: सांख्यिकीय रूप से वास्तविक परिणाम काफ़ी क्यों नहीं है: हम अपने अध्ययनों में डेटा देखने से पहले कैसे तय करते हैं कि सबसे छोटा कौन-सा प्रभाव मायने रखेगा, और कैसे बताते हैं कि परीक्षण किस प्रभाव का पता लगा सकता है।
- **F2** (critical, segment 5): “सांख्यिकीय रूप से सार्थक” uses the same word as the note’s label for an economically meaningful effect. Here the English gives the statistical classification only.  
  Proposed fix: Replace “सांख्यिकीय रूप से सार्थक” with “सांख्यिकीय रूप से महत्वपूर्ण”.
- **F3** (major, segment 5): “Bitcoin को समझने का तरीका बदल दे” describes a change in understanding, but drops whether the finding should change how anyone understands Bitcoin.  
  Proposed fix: यह नहीं बताता कि अंतर इतना बड़ा है या नहीं कि किसी को Bitcoin के बारे में अपनी समझ बदलनी चाहिए।
- **F4** (major, segment 9): “कोई बड़ी आबादी नहीं होती जिससे वह निकाला गया हो” leaves it unclear what was drawn and makes “आबादी” sound like a population of people. The point is that the coin count is not a sample drawn from a larger statistical population.  
  Proposed fix: जब कोई अध्ययन ब्लॉकचेन पर हर कॉइन की गिनती करता है, तो ऐसी कोई व्यापक सांख्यिकीय समष्टि नहीं होती जिससे यह डेटा नमूने के तौर पर लिया गया हो: 2015 और 2025 के बीच का अंतर बस वही अंतर है।
- **F5** (major, segment 10): “क्या यह है?” does not clearly ask whether the effect exists, and “सांख्यिकीय रूप से वास्तविक होने से अधिक होना चाहिए” leaves the contrast with statistical reality unclear.  
  Proposed fix: इससे असली सवाल “क्या यह प्रभाव मौजूद है?” से बदलकर “क्या यह इतना बड़ा है कि मायने रखे?” हो जाता है। किसी परिणाम का सिर्फ़ सांख्यिकीय रूप से वास्तविक होना काफ़ी नहीं है।
- **F6** (major, segment 13): “इसे सवाल से चुना जाता है” obscures the basis for choosing the threshold: it is determined by the research question, not derived from the data.  
  Proposed fix: यह सीमा शोध के सवाल के आधार पर तय की जाती है, डेटा के आधार पर नहीं।
- **F7** (major, segment 15): “उसी कारण से मायने रखता है जिस कारण परीक्षणों को पहले से तय करना” leaves the comparison grammatically incomplete in Hindi.  
  Proposed fix: इन्हें पहले से तय करना उसी वजह से महत्वपूर्ण है जिस वजह से परीक्षणों को पहले से तय करना महत्वपूर्ण है (<a href="/methods/notes/why-we-timestamp-protocols/">हम अपने परीक्षणों पर टाइमस्टैम्प क्यों लगाते हैं</a>):
- **F8** (major, segment 15): “जो प्रभाव हमें संयोग से मिला” can suggest that the effect was a chance finding. The English refers to whatever effect the analysis happened to find, without attributing it to chance.  
  Proposed fix: जवाब दिखने के बाद यह मान लेना बहुत आसान है कि हमें जो प्रभाव मिला, ठीक उतने आकार का प्रभाव ही मायने रखता है।
- **F9** (major, segment 15): The citation “Does anyone price in bitcoin?” omits the bracketed Hindi title required for citations to the project’s own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई bitcoin में कीमतें तय करता है?]
- **F10** (major, segment 17): The citation “Big bitcoin coins move faster, but the gap has narrowed” omits the bracketed Hindi title required for citations to the project’s own pages.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [बड़े bitcoin कॉइन ज़्यादा तेज़ी से स्थानांतरित होते हैं, लेकिन अंतर घटा है]
- **F11** (critical, segment 17): “आकार के अंतर” can make the <b>2 गुना</b> threshold sound like a threshold for the coins’ sizes themselves. The study compares spending rates by coin size and tests how that gap changes between periods. “क्या यह तीन अवधियों में बदला” also leaves the between-period comparison unclear.  
  Proposed fix: Replace the text after the study title with: “यह देखता है कि अलग-अलग आकार के कॉइन में रखा bitcoin कितनी तेज़ी से खर्च होता है और क्या खर्च होने की यह दर 2014–19, 2020–22 और 2023–25 की अवधियों के बीच बदली। अवधियों की तुलना वाले परीक्षण ने कॉइन के आकार के अनुसार खर्च होने की दर के अंतर और उस अंतर में अवधियों के बीच आए बदलाव, दोनों के लिए सार्थक प्रभाव <b>2 गुना</b> तय किया। प्रोटोकॉल इसकी वजह एक पंक्ति में बताता है: इससे छोटे अंतर इस बात को नहीं बदलेंगे कि पाठक को अलग-अलग आकार के कॉइन के व्यवहार का वर्णन कैसे करना चाहिए।”
- **F12** (critical, segment 19): “कॉइन आकारों के बीच का ... अनुपात” reads as a ratio of the coin sizes themselves. “सबसे ऊँची और सबसे नीची अवधि” does not identify the fitted ratios used to select the periods, and “अंतर 8.3” can be read as a subtraction rather than a multiplicative comparison.  
  Proposed fix: सबसे बड़े और सबसे छोटे कॉइन के टर्नओवर का फ़िट किया गया अनुपात 2014–19 में लगभग 54, 2020–22 में 38 और 2023–25 में 6.5 था। परीक्षण में देखा गया कि सबसे अधिक अनुपात वाली अवधि का अनुपात सबसे कम अनुपात वाली अवधि के अनुपात से कम से कम 2 गुना है या नहीं। इसका आकलन अंतराल के निचले सिरे के आधार पर किया गया। इन दोनों अनुपातों का भागफल 8.3 था, जिसका अंतराल 5.9 से 11.3 था।
- **F13** (critical, segment 20): “10,000 BTC या उससे अधिक पर बने थे” does not clearly say that the threshold is the amount held in each coin at creation. “यह अधिकतम 47.2% घटा” also leaves the quantity reduced implicit.  
  Proposed fix: दूसरे परीक्षण में देखा गया कि सबसे बड़े कॉइन, यानी वे कॉइन जिनमें बनाए जाने के समय 10,000 BTC या उससे अधिक थे, विश्लेषण से हटाने पर क्या 2020–22 में 100+ BTC वाले कॉइन का टर्नओवर कम से कम आधा घट जाएगा। टर्नओवर में अधिकतम 47.2% की कमी आई।
- **F14** (major, segment 20): “परीक्षण को ‘समर्थित नहीं’ बताया गया” can suggest that the test itself lacked support, rather than that the result did not support the proposed reduction. “ऊपर नहीं गोल किया जाता” obscures the rule against rounding a near miss up to the threshold.  
  Proposed fix: यह बड़ा प्रभाव है और तय सीमा के क़रीब है, लेकिन सीमा 50% थी। इसलिए दर्ज किया गया कि परीक्षण के नतीजे ने कम से कम आधी कमी की बात का समर्थन नहीं किया। सीमा से थोड़ा नीचे रह गए परिणाम को बाद में राउंड करके सीमा तक नहीं पहुँचाया जाता।
- **F15** (major, segment 22): “शून्य परिणाम” omits the glossary’s “(null)” and can be read as a measured effect of zero, precisely the interpretation the rule rules out.  
  Proposed fix: हमारा नियम है कि अगर परीक्षण ऐसे प्रभाव का पता नहीं लगा सकता जो मायने रखे, तो शून्य परिणाम (null) को “बता नहीं सकते” के रूप में दर्ज किया जाता है, कभी “कोई प्रभाव नहीं” के रूप में नहीं।
- **F16** (major, segment 24): “आबादी की गिनती” normally suggests counting people. Here the label identifies a design that counts the full statistical population of coins rather than sampling it.  
  Proposed fix: <b>पूरी सांख्यिकीय समष्टि की गिनती।</b>
- **F17** (major, segment 24): “आकार-अनुपात लगभग 8 से 100 से अधिक तक” can be read as ratios of coin sizes rather than ratios of turnover by coin size. “विफलता” can also suggest the procedure failed, rather than that it failed to find an effect.  
  Proposed fix: प्रोटोकॉल में दर्ज है कि अन्वेषण में देखे गए प्रभाव—कॉइन के आकार के अनुसार टर्नओवर के अनुपात, जो लगभग 8 से लेकर 100 से भी ऊपर तक थे—2 गुना से कहीं अधिक थे। इसलिए अगर परीक्षण में प्रभाव नहीं मिलता, तो उससे भी जानकारी मिलती।
- **F18** (major, segment 25): “उसका परीक्षण उन्हीं सीमाओं से तय हुआ” can mean that the bounds determined the design of the test. They determined how its result was decided. “सीमाओं से हल नहीं हुआ” does not clearly name the pre-specified outcome in which the bounds do not permit a decision.  
  Proposed fix: उस अध्ययन में सबसे बड़े कॉइन के स्टॉक का सटीक आँकड़ा ज्ञात नहीं है, केवल उसकी सीमाएँ ज्ञात हैं। इसलिए परीक्षण का परिणाम उन्हीं सीमाओं के आधार पर तय किया गया, और “सीमाओं के आधार पर निर्णय नहीं हो सका” को संभावित परिणाम के रूप में पहले से प्रोटोकॉल में दर्ज किया गया था।
- **F19** (critical, segment 27): “प्रकाशित करने लायक जानकारी नहीं” can mean there is no information worth publishing. The English says the result may be informative but not informative enough to publish.  
  Proposed fix: “परिणाम प्रकाशन के लिए पर्याप्त जानकारी नहीं देता” भी एक वैध परिणाम है।
- **F20** (major, segment 29): “विवेकपूर्ण निर्णय” endorses the choices as judicious. “Judgment calls” says they depend on judgment, not that they are necessarily wise.  
  Proposed fix: ये सीमाएँ पहले से तय की जाती हैं और निर्णय लेने वाले के आकलन पर निर्भर करती हैं। ये सार्वभौमिक स्थिरांक नहीं हैं, और किसी पाठक के पास दूसरी सीमा पसंद करने का वाजिब कारण हो सकता है।
- **F21** (major, segment 40): “हर प्रकाशन के साथ” can suggest that the note accompanies each publication. The English says it is listed alongside the other publications in the register.  
  Proposed fix: यह नोट बाकी सभी प्रकाशनों के साथ <a href="/research/#methods-notes">शोध रजिस्टर</a> में सूचीबद्ध है।
- **F22** (major, segment 41): “उद्धरण” labels a quotation or citation but does not tell readers that the following line is the recommended citation form.  
  Proposed fix: इस तरह उद्धृत करें

## Could not verify

Nothing listed.
