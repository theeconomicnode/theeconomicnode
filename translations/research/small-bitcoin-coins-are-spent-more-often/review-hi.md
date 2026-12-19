# Translation review: /hi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f7da7402e2f95d7ae88acb4b8a9e1879c17aebd751c3789de42ec5a271c627de`; 41066 tokens in, 10772 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi blurs the aggregate movement finding in the headline, states a conditional aging estimate as an established explanation, and turns a question about fee conditions into a causal question. Several passages also need corrections to how they describe the comparison, the statistical procedure, or the published materials.

## Findings

- **F1** (major, segment 1): “ज़्यादा चलते हैं” and “कुल बिटकॉइन कम चलता है” can read as greater or lesser use or acceptance as currency. The headline is about coin movement and contrasts small coins with Bitcoin in aggregate.  
  Proposed fix: छोटे बिटकॉइन सिक्कों की आवाजाही बढ़ी; कुल मिलाकर बिटकॉइन की आवाजाही घटी
- **F2** (critical, segment 2): “उम्र का हिस्सा अनसुलझा है” does not say what remains unresolved: how much of the aggregate decline is attributable solely to the coins having aged. The standalone description also drops “bitcoin” from “small bitcoin coins.”  
  Proposed fix: छोटे बिटकॉइन सिक्के (0.01 BTC से कम) अब 2013-16 में उतनी ही उम्र के सिक्कों की तुलना में ज़्यादा बार खर्च होते हैं। कुल मिलाकर बिटकॉइन कम खर्च होता है; इस गिरावट में कितना हिस्सा सिर्फ़ सिक्कों के पुराने होने की वजह से है, यह अभी तय नहीं है।
- **F3** (major, segment 4): “सिक्के ज़्यादा चलते हैं; कुल बिटकॉइन कम चलता है” can be read as a claim about acceptance or use as currency rather than movement.  
  Proposed fix: छोटे बिटकॉइन सिक्कों की आवाजाही बढ़ी; कुल मिलाकर बिटकॉइन की आवाजाही घटी
- **F4** (major, segment 5): “लगातार कम हाथ बदल रहा है” can suggest that Bitcoin is passing through fewer hands, rather than changing hands less often. “एक मिली-जुली तस्वीर” also loses the contrast with that account.  
  Proposed fix: आपने शायद पढ़ा हो कि बिटकॉइन का हाथ बदलना लगातार कम होता जा रहा है। ब्लॉकचेन इससे ज़्यादा मिली-जुली तस्वीर दिखाती है।
- **F5** (critical, segment 13): “व्याख्या करता है” states as fact what the English gives as a conditional estimate: older coins alone “would explain” about half.  
  Proposed fix: अगर सिर्फ़ सिक्कों के पुराने होने का असर गिना जाए, तो इस गिरावट का लगभग आधा हिस्सा उसी से समझाया जाएगा, लेकिन अनुमान की सीमा 39% से 96% तक है।
- **F6** (critical, segment 38): “चार तिमाहियों के रन” can be read as rerunning the test on a four-quarter window. The alternative changes the length of the groups of consecutive quarters used to calculate the interval, not the test windows.  
  Proposed fix: अगर हम अंतराल की गणना लगातार दो तिमाहियों के समूहों के बजाय लगातार चार तिमाहियों के समूहों से करते, तो उसकी निचली सीमा 0.042 होती और नतीजा अनसुलझा रहता।
- **F7** (major, segment 38): “मिलाकर एक कर रहे हों” adds a specific mechanism to the hypothesis: that several small coins are consolidated into exactly one. The English only says wallets might be gathering small coins together more often.  
  Proposed fix: हो सकता है कि वॉलेट छोटे सिक्कों को ज़्यादा बार एक साथ समेट रहे हों।
- **F8** (major, segment 124): “कई सिक्कों को मिलाकर एक करना” narrows the accounting caveat to consolidation into a single coin. The English does not specify the number of resulting coins.  
  Proposed fix: Replace “कई सिक्कों को मिलाकर एक करना” with “कई सिक्कों को एक साथ समेटना”.
- **F9** (critical, segment 139): “क्या शुल्क की स्थितियाँ इस पर असर डालती हैं कि वे कब चलते हैं?” asks whether fees cause a change in when coins move. The English asks whether fee conditions change when the coins move, without positing that causal direction.  
  Proposed fix: किस तरह के लेनदेन छोटे सिक्कों को पहले से ज़्यादा बार खर्च करते हैं, और क्या उन सिक्कों की आवाजाही के समय शुल्क की स्थितियों में बदलाव होता है?
- **F10** (critical, segment 146): “उस आकार और उम्र के ज़्यादा सिक्के साल में खर्च हुए” can mean a higher raw count. The definition concerns the share of the coins in that size and age group that are spent in a year.  
  Proposed fix: एक सिक्का सिर्फ़ एक बार खर्च हो सकता है, इसलिए “ज़्यादा बार खर्च” का मतलब है कि उस आकार और उम्र के सिक्कों का बड़ा हिस्सा एक साल में खर्च हुआ।
- **F11** (major, segment 163): “अपनी उम्र के अनुमान से” sounds like an estimate of the coins’ age. The comparator is the spending frequency predicted from their age.  
  Proposed fix: क्या 2022 के बाद सबसे छोटे आकार-वर्गों के सिक्कों के टर्नओवर में हुई वृद्धि और छोटे सिक्कों का उनकी उम्र के आधार पर अनुमानित दर से ज़्यादा बार खर्च होना एक ही बदलाव है?
- **F12** (critical, segment 178): “सिर्फ़-उम्र पर आधारित अनुमान M” describes a prediction based on age in general. The named counterfactual allows only the age mix to change and keeps the reference hazards fixed, as the formula shows.  
  Proposed fix: Replace “एक सिर्फ़-उम्र पर आधारित अनुमान M (इस तिमाही का आयु-मिश्रण × H)” with “केवल आयु-मिश्रण में बदलाव के आधार पर लगाए गए अनुमान M (इस तिमाही का आयु-मिश्रण × H)”.
- **F13** (critical, segment 180): “सीमाएँ … तय की गईं … जबकि निर्णय के पैमाने … थे” makes the thresholds set after exploration sound distinct from the decision cutoffs. The disclosure is that the listed cutoffs themselves were chosen after the exploratory estimates were seen.  
  Proposed fix: प्रोटोकॉल में ही बताया गया है कि लगभग 0.7, 0.85 और +0.18 के अन्वेषणात्मक अनुमान देखने के बाद निर्णय की सीमाएँ क्रमशः 0.5, 0.75 और +0.05 तय की गईं।
- **F14** (major, segment 182): “डेटा हर आउटपुट है” can read as saying that each observation in the bootstrap is an output. The point is that the underlying data cover every output, while the intervals reflect which quarters enter the comparison.  
  Proposed fix: ये अंतराल दिखाते हैं कि नतीजे किन तिमाहियों को शामिल किया गया है, इस पर निर्भर करते हैं; डेटा में सभी आउटपुट शामिल हैं।
- **F15** (major, segment 215): “जल्दी खर्च होकर तेज़ी से घूमने वाले आउटपुट” implies that the same outputs continue moving after they are spent. The proxy counted outputs that were created just after the quarter started and then spent quickly.  
  Proposed fix: प्रॉक्सी ने हर तिमाही की शुरुआत के ठीक बाद बने और जल्द ही खर्च हो गए आउटपुट को गिनकर दर का स्तर लगभग दोगुना कर दिया।
- **F16** (critical, segment 221): “स्टॉक और खर्च को जोड़ते हैं” can mean adding stock to spending. The method pools the stock and spend data separately across the base quarters to calculate the reference hazards and age mix.  
  Proposed fix: आधार हैज़र्ड और आयु-मिश्रण निकालने के लिए आधार अवधि की सभी तिमाहियों के स्टॉक और खर्च के आँकड़े अलग-अलग समेकित किए जाते हैं।
- **F17** (critical, segment 228): “उसका एक्सपोज़र उसके खर्च से तीन दिन पहले खत्म हो गया था” places the exposure cutoff three days before the spending itself. The three days are the difference between the end of the exposure period and the end of the period through which spends were counted.  
  Proposed fix: और यह कि आख़िरी तिमाही के लिए एक्सपोज़र की अवधि, खर्च गिनने की अवधि से तीन दिन पहले खत्म हो गई थी।
- **F18** (major, segment 254): “लोडर-सुधारित सहयोगी रन … अपने आउटपुट के साथ” identifies the published companion as a run rather than a separate set of loader-corrected data accompanied by its output.  
  Proposed fix: लोडर-सुधारित डेटा का एक अलग संस्करण (जिसमें 2009 में हुए खर्च घटाए गए हैं; संस्करण 2.1) और उससे मिला आउटपुट
- **F19** (major, segment 273): “पहले रन की बिन-स्टार्ट तारीख़” reads like a date attached to the run or bin. The review identified a rule for assigning creation times to coins.  
  Proposed fix: संस्करण 2 के रूप में पहली बार प्रकाशित: सटीक तिमाही-शुरुआत डेटा पर बनाया गया। बाहरी समीक्षा में पाया गया था कि पहले रन में सिक्कों के बनने का समय उनके बिन की शुरुआत मानने से कुछ नए बने सिक्के तिमाही की शुरुआत के स्टॉक में गिने गए थे।
- **F20** (major, segment 301): In the Hindi rendering of the quoted headline, “ज़्यादा चलते हैं” and “कुल बिटकॉइन कम चलता है” can refer to acceptance or use as currency rather than movement.  
  Proposed fix: Keep the English headline and replace its bracketed translation with [छोटे सिक्कों की आवाजाही बढ़ी, जबकि कुल मिलाकर बिटकॉइन की आवाजाही घटी].
- **F21** (major, segment 305): “पहले रन की तारीख़-निर्धारण” suggests the date of the first run was being determined. The alternative is the method used in that run to date outputs.  
  Proposed fix: Replace “पहले रन की तारीख़-निर्धारण” with “पहले रन में आउटपुट के बनने का समय तय करने का तरीका”.

## Could not verify

- Segment 193 follows the local English wording, but I could not resolve the intended direction of its “instead of” comparison: the sentence attributes the move from 0.74 to 0.54 to bin-start dating, while segments 152 and 274 attribute that move to replacing bin-start dating with exact quarter-start counts.
- The supplied segments allow comparison of link text, URLs, and chart text, but not verification of the linked files, archives, or rendered charts.
