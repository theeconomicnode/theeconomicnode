# Translation review: /hi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `fc03686bee47170ab68b41801b3e1a493ad7d31ac1fe4d19686f2ff280193ead`; 32045 tokens in, 12062 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi needs clearer wording for several standalone chart texts and corrections where it changes a measurement, a test rule, or the strength of a conclusion.

## Findings

- **F1** (major, segment 2): “सस्ते छोर” does not tell a standalone reader that the comparison is between fee rates. “भरावट और पूल संकेंद्रण का असर” leaves both factors unexplained and can imply a direct effect on fees, rather than a change in how fee rates responded to block arrivals.  
  Proposed fix: 2016–2024 में बिटकॉइन के ब्लॉक आने की रफ़्तार कम होने पर शुल्क दरें बढ़ीं और रफ़्तार बढ़ने पर घटीं। सबसे बड़ा बदलाव सबसे कम शुल्क दर वाले लेनदेन में दिखा। यह तय नहीं हो सका कि ब्लॉकों के ज़्यादा भरे होने या माइनिंग के कुछ ही पूलों में सिमटने से शुल्क दरों की यह प्रतिक्रिया बदली या नहीं।
- **F2** (major, segment 5): “माइनर जुड़ने या बंद होने” makes it sound as if the miners themselves shut down, rather than switching off their equipment. “गति खिसकती है” also obscures that the rate moves away from its target.  
  Proposed fix: नेटवर्क का लक्ष्य प्रतिदिन 144 ब्लॉक है, लेकिन जैसे-जैसे माइनर जुड़ते हैं या अपनी मशीनें बंद करते हैं, ब्लॉक आने की रफ़्तार लक्ष्य से कम या ज़्यादा हो जाती है। इसलिए हर दिन लेनदेन के लिए उपलब्ध जगह घटती-बढ़ती रहती है।
- **F3** (major, segment 21): “एक अवधि से दूसरी अवधि में खिसकती है” can mean that supply is moved from one period to another. The chart shows that supply varied across periods.  
  Proposed fix: बिटकॉइन के ब्लॉकों की आपूर्ति हर अवधि में एक जैसी नहीं रही
- **F4** (major, segment 22): “दो सप्ताह की कठिनाई अवधि” can sound like two weeks of hardship rather than a cycle in Bitcoin's mining rules.  
  Proposed fix: माइनिंग की कठिनाई के हर दो-सप्ताह वाले चक्र में प्रतिदिन आए ब्लॉक, 2016–2024
- **F5** (major, segment 23): “अवधियाँ प्रतिदिन लगभग 104 से 175 ब्लॉक के बीच रहीं” attaches the range to the periods themselves rather than to the daily block rate in those periods. “कठिनाई अवधि” also obscures what defines those periods.  
  Proposed fix: बिटकॉइन के ब्लॉकों की आपूर्ति और शुल्क दरें: 2016 से 2024 तक माइनिंग की कठिनाई के हर दो-सप्ताह वाले चक्र में प्रतिदिन आए ब्लॉकों की संख्या का रेखा-चार्ट। इसकी तुलना प्रतिदिन 144 ब्लॉक के लक्ष्य से की गई है। इन चक्रों में ब्लॉक आने की दर लगभग 104 से 175 ब्लॉक प्रतिदिन रही।
- **F6** (major, segment 24): “नियम जिन प्रतिदिन 144 ब्लॉक का लक्ष्य रखते हैं” is an incomplete construction that obscures what the dashed line marks.  
  Proposed fix: टूटी रेखा बिटकॉइन के नियमों का लक्ष्य दिखाती है: प्रतिदिन 144 ब्लॉक।
- **F7** (major, segment 25): “अवधियाँ प्रतिदिन लगभग 104 से 175 ब्लॉक के बीच रहीं” attaches the range to the periods themselves rather than to their daily block rate. “कठिनाई अवधि” also obscures what defines those periods.  
  Proposed fix: बिटकॉइन के ब्लॉकों की आपूर्ति और शुल्क दरें: 2016 से 2024 तक माइनिंग की कठिनाई के हर दो-सप्ताह वाले चक्र में प्रतिदिन आए ब्लॉकों की संख्या का रेखा-चार्ट। इसकी तुलना प्रतिदिन 144 ब्लॉक के लक्ष्य से की गई है। इन चक्रों में ब्लॉक आने की दर लगभग 104 से 175 ब्लॉक प्रतिदिन रही।
- **F8** (major, segment 26): “नियम जिन प्रतिदिन 144 ब्लॉक का लक्ष्य रखते हैं” is an incomplete construction that obscures what the dashed line marks.  
  Proposed fix: टूटी रेखा बिटकॉइन के नियमों का लक्ष्य दिखाती है: प्रतिदिन 144 ब्लॉक।
- **F9** (major, segment 27): “एक दो सप्ताह की अवधि” can be read as a period of one or two weeks, rather than one two-week period per point.  
  Proposed fix: रेखा पर हर बिंदु माइनिंग की कठिनाई में दो बदलावों के बीच की दो सप्ताह की एक अवधि दिखाता है।
- **F10** (major, segment 33): “एक दो सप्ताह की अवधि” can be read as a period of one or two weeks. The change is from one two-week period to the next.  
  Proposed fix: दो सप्ताह की एक अवधि से अगली अवधि तक का बदलाव: 241 जोड़े, 2016–2024
- **F11** (major, segment 34): “प्रति दिन ब्लॉकों में बदलाव” can mean daily changes to the blocks themselves, rather than a change in the daily block count between periods. “बिंदु ... झुकते हैं” does not clearly describe the trend across the dots.  
  Proposed fix: बिटकॉइन के ब्लॉकों की आपूर्ति और शुल्क दरें: 2016 से 2024 तक माइनिंग की कठिनाई के लगातार चक्रों के 241 जोड़ों का बिंदु-चार्ट। क्षैतिज अक्ष पर प्रतिदिन आने वाले ब्लॉकों की संख्या में बदलाव है; दाईं ओर कम ब्लॉक यानी धीमी रफ़्तार है। ऊर्ध्वाधर अक्ष पर माध्यिका शुल्क दर में बदलाव है। बिंदुओं का रुझान बाएँ से दाएँ ऊपर की ओर है: जब ब्लॉक आने की रफ़्तार कम हुई, तब माध्यिका शुल्क दर बढ़ी।
- **F12** (major, segment 38): “प्रति दिन ब्लॉकों में बदलाव” can mean daily changes to blocks rather than a change in the number of blocks per day.  
  Proposed fix: क्षैतिज अक्ष: प्रतिदिन आने वाले ब्लॉकों की संख्या में बदलाव; दाईं ओर कम ब्लॉक। ऊर्ध्वाधर अक्ष: माध्यिका शुल्क दर में बदलाव।
- **F13** (major, segment 40): “प्रति दिन ब्लॉकों में बदलाव” can mean daily changes to the blocks themselves, rather than a change in the daily block count between periods. “बिंदु ... झुकते हैं” does not clearly describe the trend across the dots.  
  Proposed fix: बिटकॉइन के ब्लॉकों की आपूर्ति और शुल्क दरें: 2016 से 2024 तक माइनिंग की कठिनाई के लगातार चक्रों के 241 जोड़ों का बिंदु-चार्ट। क्षैतिज अक्ष पर प्रतिदिन आने वाले ब्लॉकों की संख्या में बदलाव है; दाईं ओर कम ब्लॉक यानी धीमी रफ़्तार है। ऊर्ध्वाधर अक्ष पर माध्यिका शुल्क दर में बदलाव है। बिंदुओं का रुझान बाएँ से दाएँ ऊपर की ओर है: जब ब्लॉक आने की रफ़्तार कम हुई, तब माध्यिका शुल्क दर बढ़ी।
- **F14** (major, segment 52): “शुल्क बाज़ार का सस्ता छोर सबसे ज़्यादा बढ़ा” can read as growth in the size of that market segment. What rose most was its fee rate.  
  Proposed fix: बिटकॉइन में सबसे सस्ते लेनदेन की शुल्क दरें सबसे ज़्यादा बढ़ीं
- **F15** (major, segment 66): “जगह का जानबूझकर प्रतिबंध” sounds like a ban rather than miners deliberately making less block space available. “2027 का उपयोग करेगी” also fails to name the data the new check will use.  
  Proposed fix: सामान्य प्रतिस्पर्धा और माइनरों का जानबूझकर लेनदेन के लिए कम जगह उपलब्ध कराना, दोनों मोटे तौर पर एक जैसा पैटर्न दिखा सकते हैं। इन्हें अलग करने के लिए हमने दो पूर्वानुमानों का परीक्षण किया। अंतिम परीक्षण के नियम तय करने से पहले हम इन्हीं वर्षों के डेटा की खोजबीन कर चुके थे। अंतिम परीक्षण में उन्हीं नियमों को उसी डेटा पर परखा गया; यह ऐसे डेटा पर स्वतंत्र परीक्षण नहीं था जिसे पहले नहीं देखा गया था। पहले न देखे गए डेटा पर पहली जाँच 2027 की अवधियों के डेटा से होगी।
- **F16** (major, segment 69): “भरावट और संकेंद्रण: कोई भी सवाल तय नहीं हुआ” leaves a standalone reader with two unexplained labels and no clear question about fees.  
  Proposed fix: ब्लॉक कितने भरे थे और माइनिंग कितने कम पूलों में सिमटी थी: शुल्क दरों की प्रतिक्रिया पर दोनों का असर अनसुलझा रहा
- **F17** (major, segment 71): “सामान्य शुल्क प्रतिक्रिया के हिस्से के रूप में 95% अंतरालों वाला” obscures what is plotted relative to the usual response. “कोई भी अंतराल अपना सवाल तय नहीं करता” does not clearly state the conclusion.  
  Proposed fix: बिटकॉइन के ब्लॉकों की आपूर्ति और शुल्क दरें: बिंदु-चार्ट में शुल्क दरों की प्रतिक्रिया में बदलाव सामान्य प्रतिक्रिया के अनुपात में दिखाया गया है, 95% अंतरालों के साथ। -25% से +25% तक का क्षेत्र छायांकित है। चार्ट में अधिक भरे ब्लॉक और माइनिंग-पूल संकेंद्रण की निचली और ऊपरी सीमा वाले माप दिखाए गए हैं। इन अंतरालों से दोनों में से किसी सवाल का जवाब तय नहीं हुआ।
- **F18** (major, segment 77): “सामान्य शुल्क प्रतिक्रिया के हिस्से के रूप में 95% अंतरालों वाला” obscures what is plotted relative to the usual response. “कोई भी अंतराल अपना सवाल तय नहीं करता” does not clearly state the conclusion.  
  Proposed fix: बिटकॉइन के ब्लॉकों की आपूर्ति और शुल्क दरें: बिंदु-चार्ट में शुल्क दरों की प्रतिक्रिया में बदलाव सामान्य प्रतिक्रिया के अनुपात में दिखाया गया है, 95% अंतरालों के साथ। -25% से +25% तक का क्षेत्र छायांकित है। चार्ट में अधिक भरे ब्लॉक और माइनिंग-पूल संकेंद्रण की निचली और ऊपरी सीमा वाले माप दिखाए गए हैं। इन अंतरालों से दोनों में से किसी सवाल का जवाब तय नहीं हुआ।
- **F19** (critical, segment 87): “(यह विश्लेषण इसे बिल्कुल स्थापित नहीं करता)” adds an emphatic assertion absent from the English. The source states the two conclusions that the estimate does not establish, without this extra emphasis.  
  Proposed fix: इससे न तो यह पता चलता है कि शुल्क प्रतिक्रिया नहीं दे सकते थे, न यह कि न्यूनतम सीमा के कारण प्रतिक्रिया सपाट रही।
- **F20** (critical, segment 96): “प्रतिबंध के उलट दिशा दिखाई” suggests the check showed the opposite of restriction itself. The English says it pointed in the direction opposite to what the restriction hypothesis predicts.  
  Proposed fix: संकेंद्रण पर हमारा परीक्षण अनसुलझा रहा। समय के बीतने को ध्यान में रखने वाली एक अतिरिक्त जाँच ने उस दिशा के उलट संकेत दिया जिसकी उम्मीद तब होती अगर माइनर जानबूझकर जगह सीमित कर रहे होते।
- **F21** (critical, segment 101): “उन ब्लॉकों को पूलों से जोड़ने के दो परिदृश्यों” says the study assigned unidentified blocks to pools. The two scenarios instead counted each such block as a separate miner or counted them all as one separate miner.  
  Proposed fix: और यह अध्ययन जगह सीमित करने से जुड़ा एक परखने योग्य पूर्वानुमान जाँचता है: माइनिंग-पूल संकेंद्रण अधिक होने पर प्रतिक्रिया ज़्यादा मज़बूत होगी। इसके लिए उन ब्लॉकों को गिनने के दो तरीके अपनाए गए जिनके पूल की पहचान नहीं हो सकी। सवाल अनसुलझा रहा।
- **F22** (major, segment 108): “किसी दुर्लभ चीज़ की आपूर्ति कड़ी होती है” obscures the economic question: how much the price rises when the supply of an already scarce good tightens.  
  Proposed fix: अगर आप बिटकॉइन इस्तेमाल नहीं करते, तो व्यापक सवाल पुराना है: जब पहले से सीमित मात्रा में उपलब्ध किसी चीज़ की आपूर्ति और घटती है, तो उसकी कीमत कितनी बढ़ती है?
- **F23** (critical, segment 136): “H2 और H1b उसे स्पष्ट करते हैं” turns a rule that qualifies the conclusion into mere clarification. “जिसके साथ ... भी बताया गया है” then presents the supported cheap-end result as an accompanying detail rather than a qualification of the conclusion.  
  Proposed fix: पहले से तय व्याख्या-नियम के तहत (H3 अनसुलझा हो तो निष्कर्ष को संबंध और ब्लॉकों के भरे होने तक सीमित रखें; H2 और H1b के अनुसार निष्कर्ष पर ज़रूरी सीमाएँ लगाएँ), ब्लॉकों के भरे होने वाला वाक्य हटा दिया गया है, क्योंकि H2 समर्थित नहीं है। निष्कर्ष ब्लॉक आपूर्ति और शुल्क दरों के बीच का संबंध है, इस विशेषता के साथ कि सबसे कम शुल्क दर वाले लेनदेन में प्रतिक्रिया अधिक मज़बूत थी। इस विशेषता की पूर्व-निर्धारित जाँच (H1b) का परिणाम समर्थित था। ब्लॉक कितने भरे थे, इसे निष्कर्ष के रूप में रिपोर्ट नहीं किया गया है।
- **F24** (major, segment 139): “पहले ही जाँचे जा चुके डेटा” can imply prior formal testing. The disclosure distinguishes prior exploration from the subsequent pre-specified checks and from confirmation on separate data.  
  Proposed fix: ये ऐसे डेटा पर की गई पूर्व-निर्धारित जाँचें हैं जिसकी पहले ही खोजबीन की गई थी; ये अलग रखे गए डेटा से पुष्टि नहीं हैं।
- **F25** (critical, segment 149): “प्रतिदिन ब्लॉक के हर लॉग पॉइंट पर ... हिली” obscures that the coefficient is for a change in the daily block count between consecutive periods, not for its level.  
  Proposed fix: 2016–2024 में, माइनिंग की कठिनाई की लगातार दो अवधियों के बीच प्रतिदिन आने वाले ब्लॉकों की संख्या के लॉग में हर एक पॉइंट की वृद्धि पर ब्लॉकों की माध्यिका शुल्क दर के लॉग में -2.89 पॉइंट का बदलाव आया (-3.62 से -1.82), बिटकॉइन की कीमत के प्रतिफल को ध्यान में रखने के बाद।
- **F26** (major, segment 151): “अनिर्णीत” makes the same formal “Unresolved” decision look like a different label from “अनसुलझा” in the decision table. “अधिक भरी अवधियों” also suggests that the periods themselves are full, rather than having a greater share of full blocks.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">निष्कर्ष 3</a> · वर्गीकरण · <b>अनसुलझा</b></span><br>भरे ब्लॉकों के अधिक अनुपात वाली अवधियों की ढलान में से कम अनुपात वाली अवधियों की ढलान घटाने पर मिला अंतर, माध्यिका ढलान के हिस्से के रूप में: -49% (-144% से +14%)।
- **F27** (major, segment 152): “अनिर्णीत” in the badge and sentence makes the formal “Unresolved” decision look different from the “अनसुलझा” decision for the same test in the table.  
  Proposed fix: बैज में <b>अनसुलझा</b> लिखें और अंतिम खंड रखें: “पहले से तय नियम के अनुसार कुल मिलाकर अनसुलझा।”
- **F28** (critical, segment 166): “दोनों मापों पर असर विपरीत दिशा का हो या दोनों पर” explicitly requires both measures to fall in the same class. The English does not explicitly say whether one result in each of the two named classes also qualifies. The translation should not settle that rule without confirmation.  
  Proposed fix: कुल मिलाकर “असमर्थित” केवल तब, जब दोनों सीमाओं पर नतीजा विपरीत दिशा या मायने रखने लायक अंतःक्रिया न होने का हो; अन्यथा अनसुलझा।
- **F29** (critical, segment 171): “ढलान के हर को स्थिर मानते हैं” says the denominator of the slope is fixed. The slope itself is the denominator treated as fixed when calculating the concentration intervals.  
  Proposed fix: संकेंद्रण के अंतराल निकालते समय हर में इस्तेमाल की गई ढलान को स्थिर माना गया है।
- **F30** (major, segment 177): “लगभग दो घंटे तक क्रम से बाहर” can be read as how long the timestamps stay out of order. The English gives the maximum approximate discrepancy in the recorded times.  
  Proposed fix: ब्लॉकों के टाइमस्टैम्प माइनर तय करते हैं। दर्ज समय का क्रम लगभग दो घंटे तक आगे-पीछे हो सकता है, जो दो सप्ताह की अवधि की तुलना में छोटा अंतर है।
- **F31** (major, segment 181): “वे सब एक अलग माइनर” does not clearly distinguish counting all unidentified blocks as one miner from counting each as a separate miner. The wording beginning “दोनों में से कोई गलत लेबल वाले टैग” also makes it hard to see which two attribution problems neither scenario addresses.  
  Proposed fix: निचली सीमा: हर बिना टैग वाले या बेमेल ब्लॉक को एक अलग माइनर का माना जाता है। ऊपरी सीमा: ऐसे सभी ब्लॉकों को एक ही माइनर का माना जाता है, जिसे ज्ञात पूलों से अलग गिना जाता है। ये सशर्त आवंटन परिदृश्य हैं, वास्तविक संकेंद्रण की सीमाएँ नहीं। बिना टैग वाले ब्लॉकों को सबसे बड़े ज्ञात पूल के खाते में रखने पर आँकड़ा अधिक होता। इनमें से कोई भी तरीका न तो गलत लेबल वाले टैग का हिसाब रखता है, न एक ही नियंत्रण में चलने वाले पूलों का। पूलों के नाम प्रकाशित नहीं किए जाते।
- **F32** (critical, segment 185): “उन ब्लॉकों को पूलों से जोड़ने के दो परिदृश्यों” says the study assigned unidentified blocks to pools. The two scenarios instead counted each such block as a separate miner or counted them all as one separate miner.  
  Proposed fix: और यह अध्ययन जगह सीमित करने से जुड़ा एक परखने योग्य पूर्वानुमान जाँचता है: माइनिंग-पूल संकेंद्रण अधिक होने पर प्रतिक्रिया ज़्यादा मज़बूत होगी। इसके लिए उन ब्लॉकों को गिनने के दो तरीके अपनाए गए जिनके पूल की पहचान नहीं हो सकी। सवाल अनसुलझा रहा।

## Could not verify

- Segment 166: The supplied material does not establish whether P020 classifies a mixed pair—one bound in the opposite direction and the other with no material interaction—as “not supported.” Confirm against the frozen protocol before making the Hindi rule explicit.
