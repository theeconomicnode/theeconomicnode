# Translation review: /hi/work-with-us/sample-standard/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `788eaa68611a99086531ffc29bb95efc4e471991d7c4ea31c4955a2491c58126`; 19379 tokens in, 10957 out; about $0.07.

## Verdict

Only after the fixes below. The Hindi needs to distinguish the coins counted from financial expenditure, preserve the limits on what the observed locks establish, and clarify the test outcomes and sample split. The chart text also needs to make clear that the study observed which keys were listed, not which keys signed.

## Findings

- **F1** (major, segment 1): “मानक जाँच नमूना” is a difficult noun stack, and “बहु-कुंजी लॉक” leaves the main subject of the standalone title in technical shorthand.  
  Proposed fix: मानक जाँच का नमूना: बड़े बिटकॉइन सिक्के और कई कुंजियों वाले लॉक
- **F2** (critical, segment 2): “प्रमाण … हमारा प्रकाशित अध्ययन है” can present the published study as proof rather than as the source of the evidence.  
  Proposed fix: इस रिपोर्ट में इस्तेमाल किया गया साक्ष्य सार्वजनिक ब्लॉकचेन पर किए गए हमारे अपने प्रकाशित अध्ययन से आता है।
- **F3** (major, segment 3): “कमीशन शोध” does not clearly convey that a client commissioned the work; it can read as research about a commission or commission payments.  
  Proposed fix: The Economic Node · ग्राहक के अनुरोध पर किया गया शोध
- **F4** (major, segment 6): The gloss for “खर्च होने” relies on “चेन,” which is not explained at its first use. A new reader needs that gloss to distinguish movement on the blockchain from payment.  
  Proposed fix: खर्च होने (यानी चेन या ब्लॉकचेन पर आगे भेजे जाने; ज़रूरी नहीं कि यह भुगतान हो)
- **F5** (major, segment 8): “कुल होल्डिंग” and “अपनी होल्डिंग” obscure a central scope distinction: the record shows individual coins, not each owner's total bitcoin or how those holdings are secured.  
  Proposed fix: ब्लॉकचेन अलग-अलग सिक्कों को दर्ज करता है। वह यह दर्ज नहीं करता कि उनके मालिक कौन हैं या किसके पास कुल कितना बिटकॉइन है। इसलिए इस रिपोर्ट में सिक्कों को उनके खर्च होने पर मापा गया है; यह नहीं देखा गया है कि लोग या संस्थान अपने पास मौजूद बिटकॉइन को कैसे सुरक्षित रखते हैं।
- **F6** (major, segment 9): “जाँच के आकार” suggests physical dimensions rather than the available scopes of commissioned work.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">मूल अध्ययन पढ़ें</a> · <a href="/work-with-us/#sizes">जाँच के दायरे के विकल्प देखें</a>
- **F7** (major, segment 15): “अकेले खर्च हुए सिक्कों में … दिखाने वालों” does not clearly identify the denominator: coins spent in transactions in which no other coin was spent.  
  Proposed fix: मुख्य तुलना: जिन लेनदेनों में सिर्फ़ एक सिक्का खर्च हुआ, उनमें खर्च हुए सिक्कों में से कितने प्रतिशत पर बहु-कुंजी लॉक दिखा। बहुत छोटे सिक्के 0.01 बिटकॉइन से कम के हैं; मध्यम आकार के सिक्के 0.1 से 1 बिटकॉइन के हैं।
- **F8** (major, segment 19): “अंकों में” can read as scores or unspecified points in a table label. The gap is in percentage points.  
  Proposed fix: अंतर, प्रतिशत अंकों में
- **F9** (major, segment 20): “कई कुंजियों वाला लॉक” loses “naming”: the chart title should identify the keys listed in the lock, not imply that several keys actually signed.  
  Proposed fix: बिटकॉइन पर तीनों अवधियों में कई कुंजियाँ दर्ज करने वाले लॉक बहुत छोटे सिक्कों की तुलना में मध्यम आकार के सिक्कों पर अधिक बार दिखे
- **F10** (major, segment 21): “कई कुंजियों वाला लॉक था” omits that the several keys were named in the lock, which is what the chart counts.  
  Proposed fix: हर 100 सिक्कों में कितनों के लॉक में कई कुंजियाँ दर्ज थीं: बहुत छोटे और मध्यम आकार के सिक्कों की तुलना
- **F11** (major, segment 22): The standalone alt text opens with “अकेले खर्च हुए … बहु-कुंजी लॉक दिखाने वालों,” which leaves both the one-coin transaction restriction and the lock feature unclear without the article.  
  Proposed fix: बार चार्ट दिखाता है कि जिन लेनदेनों में सिर्फ़ एक बिटकॉइन सिक्का खर्च हुआ, उनमें खर्च हुए सिक्कों में से कितने प्रतिशत पर ऐसा लॉक दिखा जिसमें कई कुंजियाँ दर्ज थीं।
- **F12** (major, segment 26): “कई कुंजियों वाला” drops that the keys were listed in the lock, and the standalone fragment “अकेले खर्च हुए सिक्के” does not clearly say that only one coin was spent per included transaction.  
  Proposed fix: बहुत छोटे बिटकॉइन सिक्कों पर ऐसा लॉक कम ही दिखा जिसमें कई कुंजियाँ दर्ज थीं। मध्यम आकार के सिक्कों पर ऐसा लॉक 2017 से 2025 तक अधिक बार दिखा। 2023–25 में एक नया प्रारूप कुछ लॉक छिपा सकता है। यह सिक्कों की गिनती है, लोगों या संपत्ति की नहीं। गिनती में 17 दिसंबर 2025 तक सिर्फ़ वे सिक्के शामिल हैं जो ऐसे लेनदेनों में खर्च हुए जिनमें एक ही सिक्का खर्च हुआ।
- **F13** (major, segment 31): “अकेले खर्च हुए सिक्कों में … दिखाने वालों” leaves the transaction-level restriction implicit in the question that defines the study's scope.  
  Proposed fix: जिन लेनदेनों में सिर्फ़ एक सिक्का खर्च हुआ, उनमें खर्च हुए सिक्कों में बहु-कुंजी लॉक दिखने की हिस्सेदारी सिक्के के आकार के हिसाब से कितनी अलग थी, और एक अवधि से अगली अवधि में कैसे बदली?
- **F14** (major, segment 32): “प्रमाण” can label the material as proof, whereas this heading identifies the evidence used.  
  Proposed fix: साक्ष्य
- **F15** (major, segment 37): “अकेले खर्च हुआ एक सिक्का (एकल-सिक्का खर्च)” can be read as an expense of one coin. This label needs to define the unit as a coin spent in a transaction in which no other coin was spent.  
  Proposed fix: ऐसे लेनदेन में खर्च हुआ एक सिक्का जिसमें कोई दूसरा सिक्का खर्च नहीं हुआ (एकल-सिक्का खर्च)
- **F16** (major, segment 39): “उन खर्चों की हिस्सेदारी” can be read as a share of expenditure rather than the proportion of the qualifying observations that showed the lock.  
  Proposed fix: इन सिक्कों में से उन सिक्कों की हिस्सेदारी जिन पर बहु-कुंजी (मल्टीसिग) लॉक दिखा
- **F17** (major, segment 42): “हम ‘सुरक्षित’ को … निर्णय नहीं मानते” uses a word meaning safe for “secured,” blurring the distinction between applying a lock and judging how safe it is.  
  Proposed fix: यहाँ “लॉक से सुरक्षित किए जाने” का मतलब यह नहीं है कि हमने आँका कि लॉक कितना सुरक्षित है।
- **F18** (major, segment 48): “सीमाएँ” can mean limitations. The appendix reference here is to the thresholds used in the analysis.  
  Proposed fix: स्कैन, तय सीमा-मान और जाँचें <a href="#s-appendix">तकनीकी परिशिष्ट</a> में हैं।
- **F19** (major, segment 50): “बहु-कुंजी-लॉक की हिस्सेदारी” can be understood as a share of locks, rather than the share of coins showing that kind of lock.  
  Proposed fix: मध्यम आकार के सिक्कों में बहु-कुंजी लॉक दिखने की हिस्सेदारी अधिक थी
- **F20** (critical, segment 51): “पहला परीक्षण … सही निकला” says that the test itself proved correct. The finding is that the result met the first test's criterion in each period.  
  Proposed fix: अध्ययन के पहले परीक्षण की कसौटी तीनों अवधियों में से हर एक में पूरी हुई।
- **F21** (critical, segment 58): “स्पष्ट रूप से जारी नहीं रहा” can mean that the pattern clearly stopped. The English says the evidence did not show a clear continuation.  
  Proposed fix: 1 बिटकॉइन से ऊपर यह पैटर्न जारी रहने का कोई स्पष्ट संकेत नहीं मिला।
- **F22** (critical, segment 58): “खर्च कम हैं” can mean that little was spent. The limitation is a small number of observations, not a low amount of expenditure.  
  Proposed fix: 100 बिटकॉइन या अधिक वाले समूह में खर्च हुए सिक्कों की संख्या कम है, इसलिए उसके आँकड़ों का वज़न कम है।
- **F23** (major, segment 60): “बहु-कुंजी खर्च को एक-कुंजी खर्च जैसा” can read as two kinds of expenditure. The point is that the lock on a spent coin can appear to list one key when it is actually a multi-key lock.  
  Proposed fix: Taproot एक नया सिक्का प्रारूप है। इसमें बहु-कुंजी लॉक वाला सिक्का खर्च होने पर एक-कुंजी लॉक वाला दिख सकता है। इसलिए 2023–25 की हिस्सेदारियाँ निचली सीमाएँ हैं।
- **F24** (critical, segment 72): “4.2 गुना अधिक” can be read as an increment over the tiny-coin rate. The reported figures are ratios to that rate, not increments.  
  Proposed fix: 2017–19 में मध्यम आकार के सिक्कों में बहु-कुंजी लॉक दिखने की दर बहुत छोटे सिक्कों की दर की 4.2 गुनी थी (95% अंतराल 3.4 से 5.0), 2020–22 में 5.8 गुनी (5.2 से 6.3) और 2023–25 में 23.7 गुनी (20.0 से 28.4)।
- **F25** (critical, segment 72): “इसलिए बड़ा है कि” drops “only,” which explicitly attributes the large ratio to the fall in the tiny-coin share.  
  Proposed fix: 2023–25 का अनुपात सिर्फ़ इसलिए बड़ा है कि बहुत छोटे सिक्कों में बहु-कुंजी लॉक दिखने की हिस्सेदारी घटकर 0.5% रह गई।
- **F26** (critical, segment 74): “परीक्षण पूरा करने के लिए” suggests the test could not be completed. It was the gap that was too small to meet the test criterion.  
  Proposed fix: यह अंतर परीक्षण की कसौटी पर खरा उतरने के लिए बहुत छोटा था।
- **F27** (critical, segment 76): “बहुत छोटे सिक्के 18.4% और मध्यम आकार के सिक्के 15.9% तक पहुँचते” does not identify what the percentages measure. They are the hypothetical multi-key shares within the two groups.  
  Proposed fix: अगर 2023–25 में खर्च हुए हर ऐसे Taproot सिक्के में बहु-कुंजी लॉक छिपा होता जिसका लॉक एक-कुंजी वाला दिखा, तो बहु-कुंजी लॉक वाले सिक्कों की हिस्सेदारी बहुत छोटे सिक्कों में 18.4% और मध्यम आकार के सिक्कों में 15.9% होती।
- **F28** (critical, segment 76): “नतीजा असली बदलाव नहीं, मापन की सीमा को दर्शा सकता है” can be read as ruling out a real change. The English offers a measurement limit as a possible explanation, without ruling out a real change.  
  Proposed fix: इसलिए संभव है कि 2023–25 का नतीजा किसी वास्तविक बदलाव की जगह मापन की सीमा को दर्शाता हो।
- **F29** (major, segment 77): “यह प्रमाण” can mean “this proof.” The heading concerns the limits of the available evidence, not of a proof.  
  Proposed fix: 4. इस साक्ष्य से क्या स्थापित नहीं किया जा सकता
- **F30** (major, segment 78): “सिक्का होल्डिंग नहीं है” buries the main limitation in an unexplained loanword: one recorded coin does not represent an owner's holdings.  
  Proposed fix: <strong>स्वामित्व और मालिक के पास मौजूद कुल बिटकॉइन।</strong> एक सिक्का किसी मालिक के पास मौजूद कुल बिटकॉइन के बराबर नहीं माना जा सकता। एक मालिक के पास कई सिक्के हो सकते हैं, और कोई एक्सचेंज या वॉलेट सेवा कई लोगों की ओर से सिक्के खर्च कर सकती है।
- **F31** (critical, segment 79): “पैटर्न बना सकते थे” can describe a past capability. The English offers a possible explanation for the observed pattern.  
  Proposed fix: सेवाओं और वॉलेट सॉफ़्टवेयर से यह पैटर्न बन सकता है, भले ही किसी ने बड़ी राशियों के लिए ज़्यादा सख़्त लॉक न चुने हों।
- **F32** (critical, segment 82): “खर्च कम हैं” can mean that expenditure was low. The figures carry little weight because the group contains few observed spends.  
  Proposed fix: 100 बिटकॉइन से ऊपर के समूह में खर्च हुए सिक्कों की संख्या कम है, इसलिए उसके अलग-अलग आँकड़ों का वज़न कम है।
- **F33** (critical, segment 82): “बाक़ी 100 में से 99” can be read as 99 drawn from a separate set of 100 remaining observations. The tests used the 99 left out of each original 100.  
  Proposed fix: इसके बाद पुष्टिकारी परीक्षण हर 100 में से शेष 99 पर चलाए गए।
- **F34** (major, segment 84): “ऐसा प्रमाण चाहिए” can make the requirement sound like proof. The proposed research needs evidence that can distinguish service-controlled coins from other coins.  
  Proposed fix: इसके लिए ऐसा साक्ष्य चाहिए जिससे सेवाओं के नियंत्रण वाले सिक्कों को अन्य सिक्कों से अलग पहचाना जा सके। केवल ब्लॉकचेन से ऐसा साक्ष्य भरोसेमंद ढंग से नहीं मिल सकता।
- **F35** (critical, segment 87): “बहुत छोटी हिस्सेदारी” can mean a small share rather than the share for tiny coins. The wording also leaves unclear that the 50% comparison is between shares, not coin sizes.  
  Proposed fix: मध्यम आकार के सिक्कों की हिस्सेदारी बहुत छोटे सिक्कों की हिस्सेदारी की कम से कम दोगुनी होनी चाहिए, अंतराल बराबरी दर्शाने वाले मान से पूरी तरह ऊपर होने चाहिए, और 1 बिटकॉइन से ऊपर के किसी भी आकार-समूह की हिस्सेदारी मध्यम आकार के सिक्कों की हिस्सेदारी से 50% या अधिक ऊँची नहीं होनी चाहिए।
- **F36** (major, segment 88): “खर्चों को … गिना गया” can read as counting expenses. The scan counted spent coins and grouped those observations by coin size and period.  
  Proposed fix: <strong>फ़्रीज़ किया गया स्कैन।</strong> 1 जनवरी 2013 से 17 दिसंबर 2025 तक खर्च हुए सिक्कों की गिनती सार्वजनिक ब्लॉकचेन के एक फ़्रीज़ किए गए स्कैन से की गई। उन्हें सिक्के के आकार के छह समूहों और चार अवधियों में बाँटा गया।
- **F37** (critical, segment 89): “अलग रखे गए 100 में से 99” can imply that 100 were held out and 99 of those were tested. The held-out portion was itself 99 in 100.  
  Proposed fix: परीक्षण अन्वेषण के लिए इस्तेमाल न किए गए हिस्से पर चलाए गए, यानी हर 100 में से बाकी 99 पर।
- **F38** (critical, segment 89): “दोनों नतीजे एक समान बताए गए” can say that the two outcomes were the same. The English says they were reported in the same manner.  
  Proposed fix: दोनों नतीजों को एक ही तरीके से रिपोर्ट किया गया।
- **F39** (major, segment 93): “रिपोर्ट किए गए नतीजे … दोबारा चलाया गया रन हैं” equates the results with the run instead of saying that the reported results came from the rerun.  
  Proposed fix: रिपोर्ट में वे नतीजे दिए गए हैं जो अध्ययन का विश्लेषण प्रोटोकॉल के अपने रैंडम सीड के साथ दोबारा चलाने पर मिले।
- **F40** (major, segment 94): “अंतराल … दोबारा नहीं चलाए जा सकते” obscures the reproducibility limitation: the intervals cannot be recalculated from the package alone.  
  Proposed fix: स्कैन से मिली हर दिन की गिनती प्रकाशित नहीं की गई है, इसलिए केवल इस पैकेज से अंतरालों की दोबारा गणना नहीं की जा सकती।
- **F41** (major, segment 97): “कमीशन शोध” does not clearly say that the client commissioned the work, and “क्लाइंट … निश्चित फीस पर” does not state plainly that the client paid the fixed fee.  
  Proposed fix: ग्राहक के अनुरोध पर सार्वजनिक रूप से उपलब्ध डेटा से किया गया शोध, जिसमें सार्वजनिक ब्लॉकचेन का डेटा भी शामिल है, रिपोर्ट सौंपने के छह महीने बाद प्रकाशित किया जाता है, चाहे नतीजा कुछ भी हो। ग्राहक का नाम कभी प्रकाशित नहीं किया जाता। यदि ग्राहक इससे पहले सार्वजनिक रूप से नतीजे का हवाला देता है या उसका उपयोग करता है, तो हम नतीजा तुरंत प्रकाशित करते हैं। भुगतान किसने किया: ग्राहक ने वह तय शुल्क दिया जिस पर काम शुरू होने से पहले लिखित सहमति हुई थी। ग्राहक क्या नहीं कर सकता था: हमारे काम करने का तरीका चुनना, हमारे निष्कर्ष बदलना या हमें उन्हें प्रकाशित करने से रोकना।
- **F42** (major, segment 98): “आकार और काम कैसे चलता है” does not tell readers that the link explains the available investigation scopes and how a client engagement works.  
  Proposed fix: यह निवेश, कानूनी, लेखा या सुरक्षा संबंधी सलाह नहीं है। <a href="/work-with-us/">जाँच के दायरे के विकल्प और ग्राहक के साथ काम करने की प्रक्रिया देखें</a>।

## Could not verify

- The linked Work With Us page was not supplied, so its exact Hindi labels for the investigation options could not be checked.
