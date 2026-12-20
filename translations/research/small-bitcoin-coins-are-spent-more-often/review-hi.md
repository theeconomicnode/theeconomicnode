# Translation review: /hi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `3cd5450767533c8005fad337e57d6c5d75b68d7cae00e086e6ba3fb7c115699e`; 39785 tokens in, 11663 out; about $0.10.

## Verdict

Only after the fixes below. The Hindi generally preserves the study’s results, but the title and some headings blur recorded bitcoin movement with spending, the description obscures what remains unresolved, and several chart and methods segments make it too easy to misread the measure, comparison period, or decision rule.

## Findings

- **F1** (major, segment 1): “छोटे सिक्के” does not identify the coins as bitcoin in a standalone title. “खर्च हुए” and “खर्च हुआ” replace recorded movement with wording that can imply economic spending.  
  Proposed fix: छोटे बिटकॉइन सिक्कों की आवाजाही ज़्यादा बार हुई; कुल मिलाकर कम बिटकॉइन की आवाजाही हुई
- **F2** (critical, segment 2): “उम्र का हिस्सा अनसुलझा है” does not say what remains unresolved: how much of the decline in overall spending can be explained simply by the coins having got older. The standalone description also calls the small coins only “छोटे सिक्के,” without naming bitcoin.  
  Proposed fix: छोटे बिटकॉइन सिक्के (0.01 BTC से कम) 2013-16 में उतनी ही उम्र के सिक्कों की तुलना में ज़्यादा बार खर्च होते हैं। कुल मिलाकर कम बिटकॉइन खर्च होता है; इस गिरावट का कितना हिस्सा सिर्फ़ सिक्कों के पुराने हो जाने से समझाया जा सकता है, यह तय नहीं है।
- **F3** (major, segment 4): Both instances of “खर्च” turn the headline’s movement measures into spending. The headline needs to distinguish how often small coins moved from how much bitcoin moved overall.  
  Proposed fix: छोटे बिटकॉइन सिक्कों की आवाजाही ज़्यादा बार हुई; कुल मिलाकर कम बिटकॉइन की आवाजाही हुई
- **F4** (major, segment 5): “कुल मिलाकर कम बिटकॉइन खर्च होता है” drops the opening paragraph’s distinction between small coins being spent more often and less bitcoin moving in aggregate.  
  Proposed fix: जबकि कुल मिलाकर कम बिटकॉइन की आवाजाही होती है।
- **F5** (major, segment 38): “चार तिमाहियों के रन” can be read as rerunning the test on just four quarters rather than calculating the uncertainty range using four-quarter blocks. “मिलाकर एक” also adds a single resulting coin to a hypothesis that only says wallets may gather small coins together more often.  
  Proposed fix: अगर हम अंतराल की गणना दो लगातार तिमाहियों के समूहों की जगह चार लगातार तिमाहियों के समूहों से करते, तो निचली सीमा 0.042 होती और नतीजा अनसुलझा रहता। […] हो सकता है कि वॉलेट छोटे सिक्कों को पहले से ज़्यादा बार एक साथ इकट्ठा कर रहे हों।
- **F6** (major, segment 39): “कम बिटकॉइन खर्च हुआ” replaces “Less bitcoin moves” with wording that a reader can take to mean less economic spending.  
  Proposed fix: कम बिटकॉइन की आवाजाही हुई और सिक्के पुराने हो गए
- **F7** (major, segment 43): “रंगीन परतों वाला चार्ट” drops the fact that this is a stacked area chart. The alt text describes the colors but not how the plotted areas are arranged.  
  Proposed fix: Replace “रंगीन परतों वाला चार्ट” with “क्षेत्र-चार्ट, जिसमें रंगीन परतें एक के ऊपर एक रखी गई हैं”.
- **F8** (major, segment 51): “रंगीन परतों वाला चार्ट” again omits that the areas are stacked, a feature the English alt text identifies.  
  Proposed fix: Replace “रंगीन परतों वाला चार्ट” with “क्षेत्र-चार्ट, जिसमें रंगीन परतें एक के ऊपर एक रखी गई हैं”.
- **F9** (critical, segment 61): “0.79 से घटकर 0.60 होती, यानी असल में हुई गिरावट का लगभग 54%” can attach 54% to the resulting rate of 0.60. It is the modeled fall, not the resulting rate, that is about 54% of the observed fall.  
  Proposed fix: तब सालाना दर 0.79 से घटकर 0.60 हो जाती। यह गिरावट असल में हुई गिरावट की लगभग 54% होती।
- **F10** (critical, segment 82): “2016–17 से 2023–25 तक की सुस्ती” reads as a slowdown throughout one span. The statistic compares the annual share spent in two separate periods, 2016–17 and 2023–25.  
  Proposed fix: बिंदु-चार्ट: मौजूदा सिक्कों में रखे बिटकॉइन के सालाना खर्च हुए हिस्से में 2016–17 और 2023–25 के बीच जो गिरावट आई, उसका कितना हिस्सा सिर्फ़ सिक्कों के पुराने होने से समझाया जा सकता है। चार्ट में परीक्षण के 27 तरीके हैं, जो उम्र के समूह बनाने के तरीके के अनुसार तीन पंक्तियों में दिखाए गए हैं: तीन महीने से कम पुराने सिक्कों को अलग रखने पर 53–60%, छह महीने से कम पुराने सिक्कों को अलग रखने पर 47–51%, और एक साल से कम पुराने सभी सिक्कों को साथ रखने पर 37–43%। आधे का निशान टूटी रेखा से दिखाया गया है।
- **F11** (critical, segment 88): “2016–17 से 2023–25 तक की सुस्ती” again makes the comparison between two periods sound like a slowdown measured throughout a single span.  
  Proposed fix: बिंदु-चार्ट: मौजूदा सिक्कों में रखे बिटकॉइन के सालाना खर्च हुए हिस्से में 2016–17 और 2023–25 के बीच जो गिरावट आई, उसका कितना हिस्सा सिर्फ़ सिक्कों के पुराने होने से समझाया जा सकता है। चार्ट में परीक्षण के 27 तरीके हैं, जो उम्र के समूह बनाने के तरीके के अनुसार तीन पंक्तियों में दिखाए गए हैं: तीन महीने से कम पुराने सिक्कों को अलग रखने पर 53–60%, छह महीने से कम पुराने सिक्कों को अलग रखने पर 47–51%, और एक साल से कम पुराने सभी सिक्कों को साथ रखने पर 37–43%। आधे का निशान टूटी रेखा से दिखाया गया है।
- **F12** (major, segment 101): “पुराने सिक्के पहले से ज़्यादा खर्च होते हैं” can be read as more old coins being spent or old coins being spent more often. This section describes a larger share of the bitcoin held in old coins being spent per year, not a count of coins.  
  Proposed fix: पुराने सिक्कों में रखे बिटकॉइन का पहले से बड़ा हिस्सा हर साल खर्च हुआ
- **F13** (major, segment 103): The standalone chart title “पुराने सिक्के पहले से ज़्यादा खर्च होते हैं” sounds like a coin-count or frequency result rather than a result about the share of bitcoin spent.  
  Proposed fix: पुराने सिक्कों में रखे बिटकॉइन का पहले से बड़ा हिस्सा हर साल खर्च हुआ
- **F14** (critical, segment 124): “कई सिक्कों को मिलाकर एक करना” narrows the measurement disclosure to moves that produce exactly one coin. The English says gathering coins together counts, without specifying the number of resulting coins.  
  Proposed fix: एक ही मालिक के अपने वॉलेटों के बीच बिटकॉइन भेजना, भेजने वाले को लौटा बिटकॉइन (चेंज) और सिक्कों को एक साथ इकट्ठा करना, सब गिने जाते हैं।
- **F15** (major, segment 130): “सीधा पाठ” sounds like a reference to the literal wording of a text rather than a straightforward interpretation of the results. The distinction matters in the introduction to the counterargument.  
  Proposed fix: नतीजे की सीधी व्याख्या यह है कि छोटे सिक्के पहले के उतनी ही उम्र के सिक्कों की तुलना में ज़्यादा बार खर्च होते हैं।
- **F16** (critical, segment 144): “सिक्के पुराने होते जा रहे हैं” asserts a continuing trend. The English attributes part of the observed slowdown to the coins getting older without claiming that the stock is still aging.  
  Proposed fix: यहाँ, मौजूदा सिक्कों से होने वाले खर्च में आई गिरावट का एक हिस्सा बस इसलिए था कि सिक्के पुराने हो गए थे।
- **F17** (critical, segment 147): “उस आकार और उम्र के ज़्यादा सिक्के साल में खर्च हुए” can mean a higher absolute count. “More of the coins of that size and age” refers to a greater fraction of the coins in that group being spent.  
  Proposed fix: एक सिक्का सिर्फ़ एक बार खर्च हो सकता है, इसलिए “ज़्यादा बार खर्च” का मतलब है कि उस आकार और उम्र के सिक्कों में से एक साल में खर्च होने वाले सिक्कों का अनुपात ज़्यादा था।
- **F18** (major, segment 164): “अपनी उम्र के अनुमान से ज़्यादा बार” makes age itself sound like the quantity being estimated. The comparison is with the spending rate predicted from the coins’ age.  
  Proposed fix: क्या 2022 के बाद सबसे छोटे आकार-वर्गों के सिक्कों के टर्नओवर में हुई बढ़ोतरी और छोटे सिक्कों का उनकी उम्र के आधार पर अनुमानित दर से ज़्यादा बार खर्च होना एक ही बदलाव है?
- **F19** (critical, segment 177): In “परिकल्पनाओं, सीमाओं या परीक्षण-अवधियों,” “सीमाओं” can mean study limitations or interval bounds. The disclosure specifically says the test’s decision thresholds did not change.  
  Proposed fix: यह इनपुट डेटा का सुधार था; प्रोटोकॉल, परिकल्पनाएँ, निर्णय के लिए तय सीमा-मान और परीक्षण में तुलना की गई अवधियाँ नहीं बदलीं।
- **F20** (major, segment 181): “डेटा हर आउटपुट है” obscures the contrast between coverage and uncertainty: the data include every output, while the intervals describe dependence on particular quarters. “जो अनसुलझा पढ़ा जाएगा” also leaves it unclear that the four-quarter choice makes the H3 result unresolved, not the lower bound itself.  
  Proposed fix: ये अंतराल दिखाते हैं कि नतीजे किन तिमाहियों को शामिल किया जाता है, इस पर निर्भर हैं; डेटा में हर आउटपुट शामिल है। H3 ब्लॉक की लंबाई पर निर्भर है: शर्त (a) की निचली सीमा एक-तिमाही ब्लॉकों के साथ 0.063, फ़्रीज़ किए गए दो-तिमाही ब्लॉकों के साथ 0.052 और चार-तिमाही ब्लॉकों के साथ 0.042 है। चार-तिमाही ब्लॉक इस्तेमाल करने पर H3 का नतीजा अनसुलझा रहता।
- **F21** (critical, segment 183): “सीमाएँ उसके बाद तय की गईं” leaves unspecified what was chosen after the exploratory results had been seen. The English identifies the decision thresholds, not the uncertainty bounds or the scope of the study.  
  Proposed fix: अन्वेषण के दौरान मुख्य सालाना श्रृंखला की तालिका बनाई जा चुकी थी, और निर्णय के सीमा-मान उसके बाद तय किए गए।
- **F22** (major, segment 214): “सालाना किए गए तिमाही दरों” does not clearly explain that quarterly rates were converted to annual rates before averaging. “जल्दी खर्च होकर तेज़ी से घूमने वाले आउटपुट” also suggests that the same output kept moving after it was spent.  
  Proposed fix: इन अवधियों के आँकड़े उन तिमाही दरों के औसत हैं जिन्हें सालाना दर में बदला गया था। ये किसी एक स्टॉक को साल भर देखकर निकाली गई दरें नहीं हैं। पहले रन के प्रॉक्सी में उन्हीं अवधियों की दरें 1.85 और 1.06 थीं। प्रॉक्सी ने हर तिमाही की शुरुआत के ठीक बाद बने और जल्द खर्च हो गए आउटपुट को गिन लिया, जिससे दरें लगभग दोगुनी हो गईं।
- **F23** (major, segment 220): “अगले कम उम्र वाले वर्ग का हैज़र्ड उधार लेता है (प्राथमिक आधार में 8+ साल वाला वर्ग)” can identify the 8+ group as the younger donor. It is the group that borrows the hazard in the primary base period.  
  Proposed fix: जिस आयु-वर्ग में आधार स्टॉक का 0.5% से कम हिस्सा हो, उसके लिए उससे ठीक कम उम्र वाले वर्ग का हैज़र्ड इस्तेमाल किया जाता है। मुख्य आधार अवधि में 8+ साल वाला वर्ग ऐसा ही वर्ग है।
- **F24** (critical, segment 226): “परिकल्पनाओं, सीमाओं या परीक्षण-अवधियों” again leaves unclear that the pre-set decision thresholds, rather than general limitations or bounds, were unchanged.  
  Proposed fix: यह इनपुट डेटा का सुधार था; प्रोटोकॉल, परिकल्पनाएँ, निर्णय के लिए तय सीमा-मान और परीक्षण में तुलना की गई अवधियाँ नहीं बदलीं।
- **F25** (critical, segment 227): “सीमाएँ” can be read as study limitations or, in this paragraph, confidence bounds. The correction record says the decision thresholds were unchanged.  
  Proposed fix: प्रोटोकॉल, परिकल्पनाएँ, निर्णय के लिए तय सीमा-मान और परीक्षण में तुलना की गई अवधियाँ नहीं बदलीं।
- **F26** (major, segment 229): “Bitcoin की चेन को एक्सचेंजों और अन्य मध्यस्थों से जोड़ा” can sound as if the researchers connected the blockchain itself to those services. The cited work linked recorded activity to exchanges and intermediaries; the 75% figure concerns economically meaningful volume.  
  Proposed fix: Replace the wording after “(2021)” through the 75% clause with “ने बिटकॉइन की ब्लॉकचेन पर दर्ज गतिविधि का संबंध एक्सचेंजों और अन्य मध्यस्थों से पहचाना: ब्लॉकचेन पर दर्ज कुल मात्रा का लगभग 90% आर्थिक रूप से अर्थपूर्ण लेनदेन से जुड़ा नहीं था, और आर्थिक रूप से अर्थपूर्ण लेनदेन की मात्रा का लगभग 75% एक्सचेंजों या ऐसे ही मध्यस्थों से जुड़ा था”.
- **F27** (critical, segment 245): “सीमाओं” does not identify the decision thresholds in the audit-trail disclosure about what stayed fixed when the code was rerun.  
  Proposed fix: (इनपुट डेटा का सुधार; प्रोटोकॉल, परिकल्पनाएँ, निर्णय के लिए तय सीमा-मान और परीक्षण में तुलना की गई अवधियाँ नहीं बदलीं)

## Could not verify

- The supplied segments do not show how the chart text renders or which charts are designated page-only.
