# Translation review: /hi/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `f03ff70f3d80319150163861c26ed6a1ddfe78c5c7225f673c039548e8ad9e44`; 8075 tokens in, 6413 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to restore the annual turnover units, distinguish observed results from hypothesis classifications, and clarify what is compared in the rounding tests. The cited titles also need their required Hindi translations.

## Findings

- **F1** (major, segment 2): The description ends at “सीमित दावे” and omits “and why they matter.”  
  Proposed fix: Add “और ये क्यों मायने रखते हैं” at the end of the description.
- **F2** (critical, segment 2): “सीमित दावे” means limited claims, dropping the comparison in “narrower claims.”  
  Proposed fix: प्रकाशित शून्य परिणाम (null) और अधिक सीमित दावे
- **F3** (major, segment 11): “परिणाम टिकता है” can mean that the result persists. The label means that the prediction holds, but only in a form narrower than the question asked.  
  Proposed fix: <b>पुष्ट, अधिक सीमित:</b> पूर्वानुमान सही निकलता है, लेकिन केवल ऐसे रूप में जिसका दायरा सवाल से अधिक सीमित है।
- **F4** (major, segment 16): “Big bitcoin coins move faster, but the gap has narrowed” is a cited title from the project's own site. The English is correctly retained, but the required Hindi title in square brackets is missing.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [बड़े bitcoin कॉइन ज़्यादा तेज़ी से स्थानांतरित होते हैं, लेकिन अंतर घटा है]
- **F5** (critical, segment 17): “लगभग 1.1 गुना प्रति वर्ष” and “लगभग 45 गुना” read as fold changes. Both figures are turnover frequencies per year, not multipliers relative to a baseline.  
  Proposed fix: सबसे छोटे वर्ग में साल में लगभग 1.1 बार से लेकर सबसे बड़े वर्ग में साल में लगभग 45 बार तक
- **F6** (critical, segment 17): “उलटी दिशा में असमर्थित” attaches the direction to the classification. Both hypotheses were classified as not supported, and the observed relationships ran opposite to the predictions.  
  Proposed fix: दोनों परिकल्पनाओं को असमर्थित बताया गया; दोनों मामलों में देखा गया रुझान पूर्वानुमान के उलट था।
- **F7** (critical, segment 18): “आकार का अंतर” can mean a difference in the sizes themselves. The follow-up asks whether the observed gap between coin-size groups persists when the mix of transaction kinds is held constant.  
  Proposed fix: क्या कॉइन के आकार के अनुसार दिखने वाला अंतर तब भी बना रहता है जब लेनदेन के प्रकारों का मिश्रण स्थिर रखा जाए (बना रहता है, हालाँकि घटता है)
- **F8** (major, segment 20): “Does anyone price in bitcoin?” is a cited title from the project's own site. The required Hindi title in square brackets is missing.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई bitcoin में कीमत तय करता है?]
- **F9** (critical, segment 20): “डॉलर में गोल होना आगे है” obscures what was counted, and “1,000 sats के गुणजों के मुक़ाबले … bitcoin अब भी आगे है” can read as though bitcoin is being compared with its own multiples. The multiples define what counts as round in bitcoin; the comparison is with how often amounts are round in dollars.  
  Proposed fix: 10,000 sats के ठीक गुणजों को bitcoin में राउंड मानने पर, 2025 में छोटे आउटपुट की राशियाँ bitcoin की तुलना में डॉलर में अधिक बार राउंड पाई गईं। लेकिन bitcoin के लिए 1,000 sats के गुणजों का अधिक बारीक पैमाना लेने पर, ये राशियाँ अब भी डॉलर की तुलना में bitcoin में अधिक बार राउंड पाई गईं।
- **F10** (major, segment 21): “यह शर्त” makes the qualification sound like a condition imposed on the test. The one-sentence finding instead states what the finer measure shows.  
  Proposed fix: इसके बजाय उसका परिणाम प्रकार "पुष्ट, अधिक सीमित" है, और एक ही वाक्य में दिए गए निष्कर्ष में यह बात स्पष्ट की गई है: "bitcoin के अधिक बारीक पैमाने पर bitcoin अब भी आगे है।"
- **F11** (critical, segment 23): “उसे ऊपर नहीं गोल किया जाता” makes the test or its classification the thing being rounded. It is the measured reduction that is not rounded up to meet the threshold.  
  Proposed fix: परीक्षण को असमर्थित बताया जाता है; मापी गई कमी को ऊपर की ओर राउंड करके कसौटी पूरी नहीं मानी जाती।
- **F12** (major, segment 25): “कुछ काम करने तक डेटा को काटते रहना” does not clearly convey trying different subsets until a test meets its criterion.  
  Proposed fix: <b>डेटा को अलग-अलग हिस्सों में बाँटकर तब तक परखते रहना, जब तक कोई परीक्षण कसौटी पर खरा न उतर जाए।</b>
- **F13** (major, segment 25): In “जो चलाने से पहले फ़्रीज़ किया जाता है … और उसे अनुवर्ती परीक्षण के रूप में बताया जाता है,” both references can point to the protocol. The protocol is frozen before the new test is run; the new test is what is reported as a follow-up.  
  Proposed fix: हर नए सवाल के लिए अलग प्रोटोकॉल होता है। उस सवाल की जाँच शुरू होने से पहले प्रोटोकॉल फ़्रीज़ किया जाता है और उसमें दर्ज होता है कि अन्वेषण में पहले से क्या देखा जा चुका था। उस जाँच को मूल परीक्षण के रूप में नहीं, बल्कि अनुवर्ती परीक्षण के रूप में रिपोर्ट किया जाता है।
- **F14** (major, segment 28): “वही एकमात्र प्रयास था जो दिखाया गया” reads as if the finding itself was an attempt. The distinction is between a finding that survived repeated attempts and a finding for which only one attempt was shown.  
  Proposed fix: पाठक यह नहीं बता सकते कि कोई निष्कर्ष कई प्रयासों के बाद भी कायम रहा या उसे परखने का केवल एक प्रयास दिखाया गया।
- **F15** (major, segment 44): The citation lacks the required bracketed Hindi title and leaves the publication type as “Methods note” instead of using the fixed label “पद्धति नोट.”  
  Proposed fix: The Economic Node (2026). What we do when a prediction turns out wrong [जब कोई पूर्वानुमान गलत निकलता है तो हम क्या करते हैं]. पद्धति नोट। https://theeconomicnode.com/methods/notes/what-happens-when-a-hypothesis-fails/

## Could not verify

Nothing listed.
