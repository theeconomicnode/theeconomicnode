# Translation review: /hi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `1c953db000293ccb44cc5ae232309573e7bea9105d8f2871cba71c6b74533a2a`; 32125 tokens in, 11244 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi generally preserves the numerical results and the study’s main limitations, but several standalone texts obscure what was measured, and the technical summary makes a qualification of the finding sound like a condition for accepting it.

## Findings

- **F1** (major, segment 2): “सबसे ज़्यादा सस्ती दरों पर” does not clearly say what changed most. “पूल संकेंद्रण का असर” is opaque on its own and leaves out the specific unresolved question: whether fuller blocks or concentration made the fee-rate response stronger.  
  Proposed fix: 2016 से 2024 तक, बिटकॉइन में ब्लॉक कम बार आए तो लेनदेन की शुल्क दरें बढ़ीं, और ज़्यादा बार आए तो घटीं। सबसे बड़ा बदलाव कम शुल्क दरों वाले लेनदेन में दिखा। यह तय नहीं हो सका कि ब्लॉक भरे होने पर या कुछ बड़े माइनिंग समूहों के ज़्यादातर ब्लॉक खोजने पर शुल्क दरों में बदलाव और बड़ा था या नहीं।
- **F2** (major, segment 13): “डेटा ने दोनों में से किसी को तय नहीं किया” sounds as if the data did not select either question, rather than failing to settle either one.  
  Proposed fix: आँकड़ों से किसी भी सवाल का जवाब तय नहीं हो सका।
- **F3** (major, segment 22): “हर दो सप्ताह की कठिनाई अवधि” does not tell a standalone reader what defines the period. It can read as a period of hardship rather than the interval between mining difficulty adjustments.  
  Proposed fix: 2016–2024 में माइनिंग की कठिनाई के दो समायोजनों के बीच की हर दो-सप्ताह की अवधि में प्रतिदिन आए ब्लॉकों की संख्या
- **F4** (major, segment 23): The standalone alt text leaves “कठिनाई अवधि” unexplained, obscuring what each point on the chart represents.  
  Proposed fix: बिटकॉइन की ब्लॉक आपूर्ति और शुल्क दरें: रेखा-चार्ट में 2016 से 2024 तक, माइनिंग की कठिनाई के दो समायोजनों के बीच की हर दो-सप्ताह की अवधि में प्रतिदिन आए ब्लॉकों की संख्या की तुलना प्रतिदिन 144 ब्लॉक के लक्ष्य से की गई है। अलग-अलग अवधियों में यह संख्या लगभग 104 से 175 ब्लॉक प्रतिदिन रही।
- **F5** (major, segment 25): The duplicate standalone alt text also leaves “कठिनाई अवधि” unexplained.  
  Proposed fix: बिटकॉइन की ब्लॉक आपूर्ति और शुल्क दरें: रेखा-चार्ट में 2016 से 2024 तक, माइनिंग की कठिनाई के दो समायोजनों के बीच की हर दो-सप्ताह की अवधि में प्रतिदिन आए ब्लॉकों की संख्या की तुलना प्रतिदिन 144 ब्लॉक के लक्ष्य से की गई है। अलग-अलग अवधियों में यह संख्या लगभग 104 से 175 ब्लॉक प्रतिदिन रही।
- **F6** (major, segment 32): In a standalone title, “धीमे ब्लॉक” can describe slow processing of individual blocks rather than blocks arriving less often.  
  Proposed fix: जब बिटकॉइन ब्लॉक कम बार आए, तब शुल्क ज़्यादा थे
- **F7** (major, segment 34): “स्कैटर चार्ट”, “लगातार कठिनाई अवधियों” and “दाईं ओर कम (धीमे)” make the standalone description hard to decode: the dots represent pairs of periods, and farther right means fewer blocks per day relative to the preceding period.  
  Proposed fix: बिटकॉइन की ब्लॉक आपूर्ति और शुल्क दरें: 2016 से 2024 तक माइनिंग की कठिनाई के समायोजनों के बीच की लगातार अवधियों के 241 जोड़े बिंदुओं के रूप में दिखाए गए हैं। क्षैतिज अक्ष प्रतिदिन आए ब्लॉकों की संख्या में बदलाव दिखाता है: दाईं ओर जाने पर पिछली अवधि के मुकाबले कम ब्लॉक। ऊर्ध्वाधर अक्ष माध्यिका शुल्क दर में बदलाव दिखाता है। बिंदुओं का रुझान दाईं ओर ऊपर जाता है: जब ब्लॉक कम बार आए, तब माध्यिका शुल्क दर बढ़ी।
- **F8** (major, segment 40): The duplicate alt text has the same opaque chart terms and does not plainly explain the comparison behind “दाईं ओर कम (धीमे)”.  
  Proposed fix: बिटकॉइन की ब्लॉक आपूर्ति और शुल्क दरें: 2016 से 2024 तक माइनिंग की कठिनाई के समायोजनों के बीच की लगातार अवधियों के 241 जोड़े बिंदुओं के रूप में दिखाए गए हैं। क्षैतिज अक्ष प्रतिदिन आए ब्लॉकों की संख्या में बदलाव दिखाता है: दाईं ओर जाने पर पिछली अवधि के मुकाबले कम ब्लॉक। ऊर्ध्वाधर अक्ष माध्यिका शुल्क दर में बदलाव दिखाता है। बिंदुओं का रुझान दाईं ओर ऊपर जाता है: जब ब्लॉक कम बार आए, तब माध्यिका शुल्क दर बढ़ी।
- **F9** (major, segment 54): In standalone Hindi, “सबसे सस्ता दसवाँ हिस्सा” and “सबसे महँगा दसवाँ हिस्सा” leave the denominator unclear. A reader could take them to mean tenths of the transaction count rather than tenths of block space ranked by fee rate.  
  Proposed fix: बिटकॉइन की ब्लॉक आपूर्ति और शुल्क दरें: बिंदुओं और 95% अंतरालों वाला चार्ट दिखाता है कि प्रतिदिन 10% कम ब्लॉक आने पर शुल्क दर कितनी अधिक थी। ब्लॉक की जगह के सबसे सस्ते दसवें हिस्से में +79% (46% से 104%), माध्यिका शुल्क दर पर +36% (21% से 46%), और ब्लॉक की जगह के सबसे महँगे दसवें हिस्से में +16% (8% से 24%)।
- **F10** (major, segment 58): The duplicate alt text also leaves it unclear what the cheapest and dearest tenths are tenths of.  
  Proposed fix: बिटकॉइन की ब्लॉक आपूर्ति और शुल्क दरें: बिंदुओं और 95% अंतरालों वाला चार्ट दिखाता है कि प्रतिदिन 10% कम ब्लॉक आने पर शुल्क दर कितनी अधिक थी। ब्लॉक की जगह के सबसे सस्ते दसवें हिस्से में +79% (46% से 104%), माध्यिका शुल्क दर पर +36% (21% से 46%), और ब्लॉक की जगह के सबसे महँगे दसवें हिस्से में +16% (8% से 24%)।
- **F11** (major, segment 62): “शुल्क दरों का सबसे सस्ता दसवाँ हिस्सा सबसे ज़्यादा बढ़ा” makes the tenth itself sound as if it grew. The percentages describe increases in the fee rates at those parts of the market.  
  Proposed fix: सबसे सस्ते दसवें हिस्से में शुल्क दर सबसे ज़्यादा बढ़ी, लगभग 79%; सबसे महँगे दसवें हिस्से में सबसे कम, लगभग 16%।
- **F12** (major, segment 65): “दो सवाल जिन्हें डेटा ने तय नहीं किया” can mean the questions themselves were not decided on, rather than that the data did not answer them.  
  Proposed fix: दो सवाल जिनके जवाब आँकड़ों से तय नहीं हो सके
- **F13** (major, segment 69): “दोनों में से कोई सवाल तय नहीं हुआ” again obscures the distinction between choosing a question and reaching a conclusion about it.  
  Proposed fix: ब्लॉक कितने भरे थे और माइनिंग कितने कम पूलों में सिमटी थी: दोनों सवालों के जवाब तय नहीं हो सके
- **F14** (major, segment 71): “सामान्य शुल्क प्रतिक्रिया के हिस्से के रूप में 95% अंतरालों वाला डॉट चार्ट” does not clearly attach the scale to the estimates, and “कोई भी अंतराल अपना सवाल तय नहीं करता” obscures the inconclusive result.  
  Proposed fix: बिटकॉइन की ब्लॉक आपूर्ति और शुल्क दरें: बिंदुओं और 95% अंतरालों वाला चार्ट। अनुमान सामान्य शुल्क प्रतिक्रिया के अनुपात में दिखाए गए हैं: अधिक भरे ब्लॉकों के लिए और माइनिंग पूल के संकेंद्रण की निचली व ऊपरी सीमा के लिए। −25% से +25% तक का क्षेत्र छायांकित है। किसी भी अंतराल से संबंधित सवाल का जवाब तय नहीं होता।
- **F15** (major, segment 77): The duplicate alt text has the same unclear scale and opaque wording for the unresolved results.  
  Proposed fix: बिटकॉइन की ब्लॉक आपूर्ति और शुल्क दरें: बिंदुओं और 95% अंतरालों वाला चार्ट। अनुमान सामान्य शुल्क प्रतिक्रिया के अनुपात में दिखाए गए हैं: अधिक भरे ब्लॉकों के लिए और माइनिंग पूल के संकेंद्रण की निचली व ऊपरी सीमा के लिए। −25% से +25% तक का क्षेत्र छायांकित है। किसी भी अंतराल से संबंधित सवाल का जवाब तय नहीं होता।
- **F16** (major, segment 86): “शुल्क की न्यूनतम सीमा” can suggest a rule-imposed minimum. The floor here is the low level wallets commonly pay.  
  Proposed fix: 2024 के बाद: शुल्क दरों का प्रचलित न्यूनतम स्तर
- **F17** (major, segment 101): “ब्लॉकों को माइनरों में बाँटने” sounds like actually distributing blocks, not assigning them for measurement. The trailing “जिसने” also obscures that the test left the specific prediction unresolved.  
  Proposed fix: यह अध्ययन 2016 से 2024 तक की हर दो-सप्ताह की अवधि में शुल्क बाज़ार के तीन स्तरों पर आपूर्ति और शुल्क के बीच का संबंध मापता है। यह जगह सीमित करने से जुड़े एक परखने योग्य पूर्वानुमान की भी जाँच करता है: माइनिंग पूलों में संकेंद्रण अधिक होने पर शुल्क की प्रतिक्रिया ज़्यादा मज़बूत होगी। इसके लिए जिन ब्लॉकों के पूल की पहचान नहीं हो सकी, उन्हें माइनरों के खाते में गिनने के दो तरीके अपनाए गए। जाँच से इस सवाल का जवाब तय नहीं हो सका।
- **F18** (major, segment 104): “न्यूनतम शुल्क सीमा शुल्क दरों को और नीचे जाने से रोकती है” reads as a hard prohibition. The question is about what happens when rates are pinned to the commonly paid floor.  
  Proposed fix: जब शुल्क दरें प्रचलित न्यूनतम स्तर पर अटक जाती हैं, तो ब्लॉक में कितनी जगह खाली रहती है, और उस स्तर से ज़्यादा शुल्क कौन देता है?
- **F19** (major, segment 111): “बड़ा लेनदेन” can mean a transfer of more money. The comparison is about how much block space the transaction occupies, not the amount sent.  
  Proposed fix: जो लेनदेन ब्लॉक में ज़्यादा जगह लेता है, वह उसी शुल्क दर पर कुल मिलाकर ज़्यादा शुल्क देता है।
- **F20** (major, segment 121): “अपना अलग रनर” leaves a general reader unable to tell what will be prepared separately for the 2027 test.  
  Proposed fix: 2027 की अवधियों पर परीक्षण चलाने के लिए अलग स्क्रिप्ट होगी। स्क्रिप्ट और नियम उन अवधियों के आँकड़े देखने से पहले तय किए जाएँगे। परीक्षण एक नए, दिनांकित संस्करण में प्रकाशित होगा और यह संस्करण भी बना रहेगा।
- **F21** (critical, segment 136): “H2 और H1b उस पर शर्तें लगाते हैं” and “की शर्त लगी है” turn qualifications of the conclusion into conditions on whether the relationship holds. H1b is a supported result that specifies where the response was stronger; it is not a condition on the support for the relationship.  
  Proposed fix: पहले से तय व्याख्या-नियम के अनुसार, H3 अनसुलझा रहने पर निष्कर्ष को संबंध और ब्लॉक की भरावट तक सीमित रखना था, और H2 तथा H1b के नतीजों के अनुसार उसे और स्पष्ट करना था। H2 समर्थित नहीं है, इसलिए भरावट वाला वाक्य हटा दिया गया है। निष्कर्ष आपूर्ति और शुल्क दरों के बीच का संबंध है, इस स्पष्टीकरण के साथ कि शुल्क बाज़ार के सस्ते छोर पर प्रतिक्रिया ज़्यादा मज़बूत थी। यह H1b का पहले से निर्दिष्ट और समर्थित परिणाम है। भरावट को निष्कर्ष के रूप में रिपोर्ट नहीं किया गया है।
- **F22** (major, segment 142): “पुष्ट ब्लॉकों से बाहर होने” can sound like transactions are removed after confirmation. The alternative mechanism is that lower-fee transactions are not selected for inclusion in the first place.  
  Proposed fix: अगर कम शुल्क वाले लेनदेन ब्लॉकों में शामिल नहीं होते, तो ब्लॉक का p10 बढ़ सकता है, भले ही किसी ने अपनी बोली न बदली हो। इसलिए बोली में बदलाव और लेनदेन का चयन, दोनों संभावित तंत्र हैं।
- **F23** (major, segment 144): The dangling “कुछ ज़्यादातर सस्ते छोर पर” leaves it unclear what acts mainly at the cheap end. The English refers to some of the listed alternative mechanisms.  
  Proposed fix: इनमें से कुछ का असर मुख्यतः कम शुल्क दरों वाले हिस्से में पड़ सकता है।
- **F24** (major, segment 184): “भीड़, कीमत और SegWit अपनाने के मुकाबले दैनिक शुल्क दरों का अनुमान” reads as a comparison of fee-rate levels with unlike quantities, rather than an estimate of how fee rates relate to congestion, price and SegWit adoption.  
  Proposed fix: 2016–2021 के लिए दैनिक शुल्क दरों का लेनदेन की भीड़, बिटकॉइन की कीमत और SegWit को अपनाने के स्तर से क्या संबंध था, इसका अनुमान लगाते हैं
- **F25** (major, segment 185): As in segment 101, “ब्लॉकों को माइनरों में बाँटने” confuses statistical assignment with actual distribution, and “जिसने” obscures what left the question unresolved.  
  Proposed fix: यह अध्ययन 2016 से 2024 तक की हर दो-सप्ताह की अवधि में शुल्क बाज़ार के तीन स्तरों पर आपूर्ति और शुल्क के बीच का संबंध मापता है। यह जगह सीमित करने से जुड़े एक परखने योग्य पूर्वानुमान की भी जाँच करता है: माइनिंग पूलों में संकेंद्रण अधिक होने पर शुल्क की प्रतिक्रिया ज़्यादा मज़बूत होगी। इसके लिए जिन ब्लॉकों के पूल की पहचान नहीं हो सकी, उन्हें माइनरों के खाते में गिनने के दो तरीके अपनाए गए। जाँच से इस सवाल का जवाब तय नहीं हो सका।

## Could not verify

- The supplied segments do not include chart images or page_only metadata, so I could not verify which chart variants are shared or how their labels appear in the rendered charts.
