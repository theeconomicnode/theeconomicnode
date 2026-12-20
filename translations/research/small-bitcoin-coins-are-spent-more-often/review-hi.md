# Translation review: /hi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `92925c832217559df4158fa511b9ac6a1d257b056c2a3b7405d289803df3a76c`; 39557 tokens in, 10311 out; about $0.09.

## Verdict

Only after the fixes below. The translation strengthens the estimate of how much aging explains, obscures what several charts measure, and changes or blurs some methodological disclosures. The Hindi title and search description also need to distinguish how often small coins were spent from how much bitcoin was spent overall.

## Findings

- **F1** (major, segment 1): “ज़्यादा चलते हैं” and “कुल बिटकॉइन कम चलता है” do not distinguish spending frequency for small coins from the amount of bitcoin spent overall. The standalone title can read as two claims about frequency or speed.  
  Proposed fix: छोटे बिटकॉइन सिक्के ज़्यादा बार खर्च होते हैं; कुल मिलाकर कम बिटकॉइन खर्च होता है
- **F2** (major, segment 2): “छोटे सिक्के” leaves the standalone description dependent on knowing what BTC means, and “उम्र का हिस्सा अनसुलझा है” does not say that the unresolved question is how much of the decline is explained by the coins having grown older.  
  Proposed fix: छोटे बिटकॉइन सिक्के (0.01 BTC से कम) 2013-16 में उसी उम्र के सिक्कों की तुलना में ज़्यादा बार खर्च होते हैं। कुल मिलाकर कम बिटकॉइन खर्च होता है; इस गिरावट का कितना हिस्सा सिक्कों के पुराने हो जाने से समझाया जा सकता है, यह तय नहीं है।
- **F3** (major, segment 4): “कुल बिटकॉइन कम चलता है” repeats the title’s ambiguity about whether the result concerns the frequency of movement or the amount moved.  
  Proposed fix: छोटे बिटकॉइन सिक्के ज़्यादा बार खर्च होते हैं; कुल मिलाकर कम बिटकॉइन खर्च होता है
- **F4** (major, segment 5): The unexplained “चेन” in the opening does not clearly identify the blockchain record, and “कुल बिटकॉइन कम चलता हो” blurs the contrast between the frequency of small-coin spending and the overall amount spent.  
  Proposed fix: आपने पढ़ा होगा कि बिटकॉइन अब लगातार कम बार हाथ बदल रहा है। ब्लॉकचेन का रिकॉर्ड कुछ अलग तस्वीर दिखाता है। छोटे सिक्के (बिटकॉइन के अलग-अलग टुकड़े) पहले के दौर में उसी उम्र के सिक्कों की तुलना में ज़्यादा बार खर्च होते हैं, जबकि कुल मिलाकर कम बिटकॉइन खर्च होता है। इस गिरावट की एक वजह शायद बस यह है कि सिक्के पुराने हो गए हैं।
- **F5** (critical, segment 13): “व्याख्या करता है” states that aging explains about half of the slowdown. The English says it “would explain” about half under the aging-only comparison; the range does not settle that share.  
  Proposed fix: Replace the text after </b> with: अगर सिर्फ़ सिक्कों की उम्र बदली होती, तो अनुमान के मुताबिक खर्च में आई गिरावट का लगभग आधा हिस्सा इससे समझाया जा सकता था। लेकिन अनुमान की सीमा 39% से 96% तक है।
- **F6** (major, segment 20): “उसका कितना बिटकॉइन” can refer to each individual coin, which is spent whole, rather than the aggregate bitcoin in the starting set. “वॉलेटों के बीच की चाल” also obscures the inclusion of transfers between wallets.  
  Proposed fix: Use “फिर हम गिनते हैं कि शुरुआत में मौजूद उन सिक्कों में रखे कुल बिटकॉइन में से कितना उन तीन महीनों में खर्च हुआ, और उसे सालाना दर में बदलते हैं।” For the last sentence, use “एक ही मालिक के अपने वॉलेटों के बीच बिटकॉइन भेजना भी खर्च में गिना जाता है।”
- **F7** (major, segment 25): “हर साल प्रति सिक्का अतिरिक्त खर्च” can mean an extra amount spent per coin. The chart measures the difference in the number of times coins were spent, per coin per year.  
  Proposed fix: प्रति सिक्का साल में खर्च की संख्या में अंतर, 2013–16 में उसी उम्र के सिक्कों की तुलना में; सिक्के के आकार के अनुसार, 2014 से 2026
- **F8** (major, segment 26): “गिनती-आधारित खर्च-दर के अवशेष (संदर्भ दर से अंतर)” remains opaque as standalone alt text: it does not make clear that this is a count of spends compared with the earlier rate for coins of the same age.  
  Proposed fix: 2014 से 2026 का रेखा चार्ट: सिक्के के आकार के हिसाब से, प्रति सिक्का सालाना खर्च की संख्या की तुलना उसी उम्र के सिक्कों की पहले की दर से की गई है। 0.01 BTC से कम वाले सिक्कों का अंतर 2018 से शून्य से ऊपर रहा और 2023–25 में लगभग +0.18 था। बड़े सिक्कों का अंतर शून्य के पास या उससे नीचे रहा।
- **F9** (major, segment 31): “खर्च-दर के अवशेष (संदर्भ दर से अंतर)” does not explain the spending count or what the reference rate represents to a reader encountering the alt text alone.  
  Proposed fix: 2014 से 2026 का रेखा चार्ट: सिक्के के आकार के हिसाब से, प्रति सिक्का सालाना खर्च की संख्या की तुलना उसी उम्र के सिक्कों की पहले की दर से की गई है। 0.01 BTC से कम वाले सिक्कों का अंतर 2018 से शून्य से ऊपर रहा और 2023–25 में लगभग +0.18 था। बड़े सिक्कों का अंतर शून्य के पास या उससे नीचे रहा।
- **F10** (major, segment 39): “कम बिटकॉइन चलता है” is a literal rendering that obscures the amount-based result in the heading introducing it.  
  Proposed fix: कम बिटकॉइन खर्च हुआ और सिक्के पुराने हो गए
- **F11** (major, segment 43): “मूल्य के हिस्से का उम्र के अनुसार स्टैक्ड एरिया चार्ट” leaves the standalone alt text hard to decode, and “सिक्कों के पास ... मूल्य का 21%” does not clearly state that the denominator is the bitcoin held in all eligible existing coins.  
  Proposed fix: रंगीन परतों वाला चार्ट दिखाता है कि 2012 से 2026 तक मौजूदा सिक्कों में रखा बिटकॉइन उम्र के हिसाब से कैसे बँटा था। हर तिमाही की शुरुआत में मौजूद 1,000 sats या उससे ज़्यादा के सिक्के गिने गए। चार या उससे ज़्यादा साल पुराने सिक्कों में इस बिटकॉइन का 21% हिस्सा 2016 में और 39% हिस्सा 2025 में था।
- **F12** (major, segment 51): “स्टैक्ड एरिया चार्ट” and “सिक्कों के पास ... मूल्य” obscure what the standalone chart description plots and what the percentages are shares of.  
  Proposed fix: रंगीन परतों वाला चार्ट दिखाता है कि 2012 से 2026 तक मौजूदा सिक्कों में रखा बिटकॉइन उम्र के हिसाब से कैसे बँटा था। हर तिमाही की शुरुआत में मौजूद 1,000 sats या उससे ज़्यादा के सिक्के गिने गए। चार या उससे ज़्यादा साल पुराने सिक्कों में इस बिटकॉइन का 21% हिस्सा 2016 में और 39% हिस्सा 2025 में था।
- **F13** (major, segment 64): “मूल्य-वेलॉसिटी” and “स्थिर उम्र-मिश्रण” leave a standalone Hindi reader without a clear account of what was measured or what was held fixed.  
  Proposed fix: 2012 से 2026 तक मौजूदा सिक्कों में रखे बिटकॉइन के सालाना खर्च का हिस्सा दिखाने वाली तीन रेखाएँ: वास्तविक दर 2016–17 में लगभग 0.99 से घटकर 2023–25 में 0.63 रह गई; सिर्फ़ सिक्कों के पुराने होने से अनुमानित दर 0.79 से घटकर 0.60 रह गई; उम्र के हिसाब से सिक्कों का बँटवारा वही रखने पर दर में कम गिरावट दिखी।
- **F14** (major, segment 67): “स्थिर उम्र-मिश्रण” is an opaque calque for the chart comparison. It does not clearly say that the distribution of coins across ages is held fixed, rather than the age of each coin.  
  Proposed fix: उम्र के हिसाब से सिक्कों का बँटवारा बदले बिना
- **F15** (major, segment 69): “मूल्य-वेलॉसिटी” and “स्थिर उम्र-मिश्रण” obscure the measured share and the fixed-distribution comparison in the duplicated alt text.  
  Proposed fix: 2012 से 2026 तक मौजूदा सिक्कों में रखे बिटकॉइन के सालाना खर्च का हिस्सा दिखाने वाली तीन रेखाएँ: वास्तविक दर 2016–17 में लगभग 0.99 से घटकर 2023–25 में 0.63 रह गई; सिर्फ़ सिक्कों के पुराने होने से अनुमानित दर 0.79 से घटकर 0.60 रह गई; उम्र के हिसाब से सिक्कों का बँटवारा वही रखने पर दर में कम गिरावट दिखी।
- **F16** (major, segment 72): “स्थिर उम्र-मिश्रण” does not clearly label the comparison in which the distribution across coin ages is held fixed.  
  Proposed fix: उम्र के हिसाब से सिक्कों का बँटवारा बदले बिना
- **F17** (major, segment 104): “हर ग्रिडलाइन अपने नीचे वाली से दस गुना है” can be read as describing the spacing or size of the lines, rather than the values they mark on the scale.  
  Proposed fix: Replace the parenthetical with “(हर ग्रिडलाइन का मान उसके ठीक नीचे वाली ग्रिडलाइन के मान का दस गुना है)”
- **F18** (major, segment 105): “रखे गए मूल्य से भाग देने के लॉग-स्केल रेखा चार्ट” is a broken construction that leaves both the ratio and the scale hard to understand in standalone alt text.  
  Proposed fix: रेखाएँ दिखाती हैं कि 2013–16, 2017–21 और 2022–25 में, सिक्कों की उम्र के हिसाब से, उनमें रखे बिटकॉइन का कितना हिस्सा हर साल खर्च हुआ। पैमाने पर हर ग्रिडलाइन का मान उसके ठीक नीचे वाली ग्रिडलाइन के मान का दस गुना है। चार से आठ साल पुराने सिक्कों में यह हिस्सा 2013–16 में लगभग 2% प्रति वर्ष और 2022–25 में 22% था।
- **F19** (major, segment 113): “भाग देने के लॉग-स्केल रेखा चार्ट” leaves the measured fraction and the meaning of the scale unclear in the duplicated alt text.  
  Proposed fix: रेखाएँ दिखाती हैं कि 2013–16, 2017–21 और 2022–25 में, सिक्कों की उम्र के हिसाब से, उनमें रखे बिटकॉइन का कितना हिस्सा हर साल खर्च हुआ। पैमाने पर हर ग्रिडलाइन का मान उसके ठीक नीचे वाली ग्रिडलाइन के मान का दस गुना है। चार से आठ साल पुराने सिक्कों में यह हिस्सा 2013–16 में लगभग 2% प्रति वर्ष और 2022–25 में 22% था।
- **F20** (critical, segment 124): “बिटकॉइन की ऑन-चेन मात्रा का लगभग 90%” can be read as 90% of the bitcoin supply on the blockchain. The estimate concerns the volume moved on the blockchain.  
  Proposed fix: बिटकॉइन की ब्लॉकचेन पर स्थानांतरित कुल मात्रा का लगभग 90% आर्थिक रूप से अर्थपूर्ण लेनदेन से जुड़ा नहीं है।
- **F21** (major, segment 128): “दायरे” can mean the scope of the analysis. The disclosure says that the numerical ranges, along with the alternative ways of running the test, were new in the final run.  
  Proposed fix: अंतिम रन में नई चीज़ें थीं: परीक्षण चलाने के दूसरे तरीके और अनुमानों की संख्यात्मक सीमाएँ।
- **F22** (major, segment 139): “शुल्क की स्थितियाँ इस पर असर डालती हैं कि वे कब चलते हैं” selects a causal reading: fees affect when coins move. The English can instead ask whether fee conditions change when the coins move.  
  Proposed fix: If the intended question is about fee conditions at the time of spending, use “किस तरह के लेनदेन में छोटे सिक्के पहले से ज़्यादा बार खर्च होते हैं, और जब ये सिक्के खर्च होते हैं, तो क्या शुल्क की स्थिति बदलती है?” If the authors intend the causal reading, retain the current second clause.
- **F23** (major, segment 144): “एक निश्चित उम्र के सिक्के कम खर्च होते हैं” loses the explicit “less often” and can be read as a question about how much bitcoin gets spent rather than spending frequency.  
  Proposed fix: इससे हम दो अलग सवाल पूछ सकते हैं: क्या किसी निश्चित उम्र के सिक्के पहले से कम बार खर्च होते हैं, और क्या सिक्के पुराने हो गए हैं?
- **F24** (major, segment 177): “सिर्फ़-उम्र पर आधारित अनुमान M” sounds like a generic age-based estimate. M specifically predicts what would happen if the age distribution changed but the reference spending rates by age did not.  
  Proposed fix: Replace “एक सिर्फ़-उम्र पर आधारित अनुमान M (इस तिमाही का आयु-मिश्रण × H)” with “सिर्फ़ सिक्कों के पुराने होने का असर बताने वाले अनुमान M (इस तिमाही का आयु-मिश्रण × H)”
- **F25** (critical, segment 179): “सीमाएँ ... तय की गईं ... जबकि निर्णय के पैमाने ... थे” can make the thresholds set after exploration sound distinct from the decision cutoffs. The disclosed cutoffs are the thresholds chosen after seeing the exploratory estimates.  
  Proposed fix: निर्णय की सीमाएँ 0.5, 0.75 और +0.05 तब तय की गईं जब लगभग 0.7, 0.85 और +0.18 के अन्वेषणात्मक अनुमान देखे जा चुके थे। यह बात प्रोटोकॉल में ही बताई गई है।
- **F26** (critical, segment 182): “यदि इससे कुछ ठोस बदलता है” substitutes a concrete or definite change for a material change, blurring the stated condition for issuing a new version.  
  Proposed fix: यदि इस मिलान से कोई महत्वपूर्ण बदलाव होता है, तो नया संस्करण जारी किया जाएगा।
- **F27** (major, segment 226): “कुछ ठोस नहीं बदला” suggests that no definite change was observed. The English says that deducting the 2009 spends made no material difference, not that nothing changed.  
  Proposed fix: 2009 में हुए खर्च को भी घटाने वाले एक अलग से चिह्नित रूपांतर से कोई महत्वपूर्ण बदलाव नहीं आया (H1 0.54, H2 0.81)।
- **F28** (critical, segment 227): “उसके खर्च से तीन दिन पहले” can mean the exposure ended three days before spending took place. The discrepancy was between the end of the exposure period used in the denominator and the end of the period through which spending was counted.  
  Proposed fix: और यह भी कि आख़िरी तिमाही की दर के लिए इस्तेमाल की गई अवधि उस तारीख़ से तीन दिन पहले समाप्त हो गई थी, जहाँ तक खर्च गिने गए थे।
- **F29** (critical, segment 230): “बिटकॉइन के पूरे इतिहास में” makes the scope exhaustive. The English says the study compares coins of the same age across Bitcoin’s history, not that the comparison covers its entire history.  
  Proposed fix: यह अध्ययन बिटकॉइन के इतिहास में अलग-अलग समय पर उतनी ही उम्र के सिक्कों की तुलना करता है।
- **F30** (critical, segment 250): “यदि इससे कुछ ठोस बदलता है” blurs the stated versioning condition. The criterion is whether the reconciliation changes anything material.  
  Proposed fix: पूरा नहीं हुआ। यदि इस मिलान से कोई महत्वपूर्ण बदलाव होता है, तो नया संस्करण जारी किया जाएगा।
- **F31** (major, segment 253): “एक लोडर-सुधारित सहयोगी रन” describes a rerun, not the companion data being listed as a downloadable research material.  
  Proposed fix: लोडर में सुधार के बाद का पूरक डेटा (2009 में हुआ खर्च घटाया गया; संस्करण 2.1) और उसका आउटपुट

## Could not verify

- Segment 100: “more than all the bitcoin ever created” can grammatically modify either 352,633 bitcoin or the inflated total. Segments 177 and 227 support the Hindi reading that the comparison applies to the total.
- Segment 139: The supplied English does not settle whether “change when they move” means that fee conditions differ at the time of spending or that fee conditions alter the timing of spending.
- Segment 192: The Hindi follows the literal English direction of the comparison, but segments 99, 153 and 197–199 describe the move from 0.74 to 0.54 as the result of replacing the bin-start proxy with exact quarter-start data. The intended wording of segment 192 cannot be settled from that sentence alone.
