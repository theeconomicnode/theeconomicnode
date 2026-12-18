# Translation review: /hi/research/small-bitcoin-coins-are-spent-more-often/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a85980ee820423291daa29e566464b4b50b4e64e28c80bc6633df70aa59c9bce`; 40135 tokens in, 11777 out; about $0.10.

## Verdict

Only after the fixes below. The Hindi needs to distinguish more frequent spending of small coins from a lower total amount spent, preserve the uncertainty around the aging result, and state the statistical rules and validation limits unambiguously.

## Findings

- **F1** (major, segment 1): “ज़्यादा चलते हैं; कुल बिटकॉइन कम चलता है” does not clearly distinguish the frequency of small-coin movement from the total amount of bitcoin moving.  
  Proposed fix: छोटे बिटकॉइन सिक्के ज़्यादा बार खर्च होते हैं; कुल मिलाकर कम बिटकॉइन खर्च होता है
- **F2** (major, segment 2): “छोटे सिक्के” omits “bitcoin,” and “इसमें कितना सिर्फ़ उम्र से, अनसुलझा” leaves the unresolved share of the slowdown grammatically incomplete.  
  Proposed fix: छोटे बिटकॉइन सिक्के (0.01 BTC से कम) अब उतनी ही उम्र के सिक्कों की तुलना में ज़्यादा बार खर्च होते हैं जितनी बार वे 2013-16 में खर्च होते थे। कुल मिलाकर कम बिटकॉइन खर्च होता है; इस गिरावट का कितना हिस्सा सिर्फ़ सिक्कों के पुराने होने से समझाया जा सकता है, यह तय नहीं है।
- **F3** (major, segment 4): “ज़्यादा चलते हैं; कुल बिटकॉइन कम चलता है” does not clearly distinguish the frequency of small-coin movement from the total amount of bitcoin moving.  
  Proposed fix: छोटे बिटकॉइन सिक्के ज़्यादा बार खर्च होते हैं; कुल मिलाकर कम बिटकॉइन खर्च होता है
- **F4** (critical, segment 13): “समझा सकते हैं” presents about half as a possible explanation rather than the estimate under the aging-only comparison. The 39%–96% range supplies the uncertainty.  
  Proposed fix: <b>आंशिक रूप से इसलिए कि सिक्के पुराने हो गए, पर कितना, यह हम नहीं बता सकते:</b> अगर केवल सिक्कों के पुराने होने का असर देखें, तो उससे खर्च में आई गिरावट का लगभग आधा हिस्सा समझ में आएगा, लेकिन अनुमान की सीमा 39% से 96% है।
- **F5** (major, segment 14): “वॉलेटों के बीच की चाल” obscures the disclosure that moving bitcoin between wallets owned by the same person counts as spending.  
  Proposed fix: एक ही मालिक के अपने वॉलेटों के बीच बिटकॉइन भेजना भी खर्च माना जाता है।
- **F6** (critical, segment 18): “12 साल के निचले स्तर” does not clearly identify 12 years as the comparison period over which the reported level was the lowest.  
  Proposed fix: पिछले 12 साल के सबसे निचले स्तर पर पहुँच गई थी।
- **F7** (critical, segment 20): “सौ-मिलियनवाँ हिस्सा” is an opaque rendering of the unit conversion.  
  Proposed fix: (एक sat एक बिटकॉइन के सौ मिलियन बराबर हिस्सों में से एक है)
- **F8** (major, segment 23): “0.01 से 1 BTC से कम के सिक्के” does not clearly state that the middle class includes 0.01 BTC and excludes 1 BTC.  
  Proposed fix: कम से कम 0.01 BTC लेकिन 1 BTC से कम मूल्य वाले सिक्के
- **F9** (major, segment 26): “सिक्कों को एक-एक करके गिनने पर मिले अवशेष” makes the plotted statistic sound like a remainder from counting coins, not a difference in the count-based spending rate relative to the reference.  
  Proposed fix: 2014 से 2026 तक, सिक्के के आकार के अनुसार गिनती-आधारित खर्च-दर का संदर्भ दर से अंतर दिखाने वाला रेखा चार्ट: 0.01 BTC से कम के सिक्कों का अंतर 2018 से शून्य से ऊपर है और 2023–25 में लगभग +0.18 है; बड़े सिक्कों का अंतर शून्य के पास या उससे नीचे है।
- **F10** (major, segment 31): “सिक्कों को एक-एक करके गिनने पर मिले अवशेष” makes the plotted statistic sound like a remainder from counting coins, not a difference in the count-based spending rate relative to the reference.  
  Proposed fix: 2014 से 2026 तक, सिक्के के आकार के अनुसार गिनती-आधारित खर्च-दर का संदर्भ दर से अंतर दिखाने वाला रेखा चार्ट: 0.01 BTC से कम के सिक्कों का अंतर 2018 से शून्य से ऊपर है और 2023–25 में लगभग +0.18 है; बड़े सिक्कों का अंतर शून्य के पास या उससे नीचे है।
- **F11** (critical, segment 38): “अपनी उम्र से अनुमानित दर” omits “alone” from the baseline for the 0.05-per-year test condition.  
  Proposed fix: परीक्षण में यह भी ज़रूरी था कि सभी आकारों के सिक्कों को एक साथ लेकर, हर सिक्के को अलग गिनने पर, उनकी खर्च-दर केवल उनकी उम्र के आधार पर अनुमानित दर से प्रति सिक्का सालाना कम से कम 0.05 अधिक हो।
- **F12** (major, segment 52): “व.” does not clearly identify the chart label's unit as years.  
  Proposed fix: 8+ साल 25%
- **F13** (major, segment 53): “व.” does not clearly identify the chart label's unit as years.  
  Proposed fix: 4–8 साल 14%
- **F14** (major, segment 54): “व.” does not clearly identify the chart label's unit as years.  
  Proposed fix: 2–4 साल 11%
- **F15** (major, segment 55): “व.” does not clearly identify the chart label's unit as years.  
  Proposed fix: 1–2 साल 12%
- **F16** (major, segment 56): “मा.” does not clearly identify the chart label's unit as months.  
  Proposed fix: 3–12 महीने 23%
- **F17** (major, segment 57): “मा.” does not clearly identify the chart label's unit as months.  
  Proposed fix: 3 महीने से कम 15%
- **F18** (major, segment 64): “सिर्फ़ उम्र बढ़ने वाला पूर्वानुमान” can sound like a prediction that only age will increase. The line predicts the spending rate using aging as the only change.  
  Proposed fix: सिर्फ़ सिक्कों के पुराने होने के आधार पर अनुमानित खर्च-दर 0.79 से घटकर 0.60 हो जाती है
- **F19** (major, segment 69): “सिर्फ़ उम्र बढ़ने वाला पूर्वानुमान” can sound like a prediction that only age will increase. The line predicts the spending rate using aging as the only change.  
  Proposed fix: सिर्फ़ सिक्कों के पुराने होने के आधार पर अनुमानित खर्च-दर 0.79 से घटकर 0.60 हो जाती है
- **F20** (critical, segment 99): “इससे सुस्ती बड़ी और पुराने होते सिक्कों के कारण ज़्यादा साफ़ दिखी: लगभग तीन-चौथाई” leaves it unclear what three quarters refers to and whether the first run made the slowdown look larger or actually made it larger.  
  Proposed fix: इससे खर्च में आई गिरावट असल से बड़ी दिखी, और सिक्कों के पुराने होने का असर भी ज़्यादा साफ़ दिखा: ऐसा लगा कि गिरावट का लगभग तीन-चौथाई हिस्सा इसी वजह से था।
- **F21** (critical, segment 100): In “352,633 बिटकॉइन ऐसे शामिल थे जो अब मौजूद नहीं थे, जो अब तक बने कुल बिटकॉइन से भी ज़्यादा है,” the comparison reads as if the 352,633 BTC alone exceeded all bitcoin created. The technical account identifies the inflated stock total as what exceeded issuance.  
  Proposed fix: इसलिए 2010 से आगे के हर कुल योग में 352,633 ऐसे बिटकॉइन शामिल थे जो अब मौजूद नहीं थे। इस वजह से हर कुल योग अब तक बनाए गए सारे बिटकॉइन की राशि से भी ज़्यादा था।
- **F22** (major, segment 114): “मा.” does not clearly identify the chart label's unit as months.  
  Proposed fix: 3 महीने से कम
- **F23** (major, segment 115): “मा.” does not clearly identify the chart label's unit as months.  
  Proposed fix: 3–12 महीने
- **F24** (major, segment 116): “व.” does not clearly identify the chart label's unit as years.  
  Proposed fix: 1–2 साल
- **F25** (major, segment 117): “व.” does not clearly identify the chart label's unit as years.  
  Proposed fix: 2–4 साल
- **F26** (major, segment 118): “व.” does not clearly identify the chart label's unit as years.  
  Proposed fix: 4–8 साल
- **F27** (major, segment 119): “व.” does not clearly identify the chart label's unit as years.  
  Proposed fix: 8+ साल
- **F28** (major, segment 124): “सिक्कों को एक साथ जमा करना” can mean saving or depositing coins. Here it is the consolidation of coins that counts as movement without necessarily being a payment.  
  Proposed fix: और कई सिक्कों को मिलाकर एक करना, सब गिने जाते हैं।
- **F29** (major, segment 131): “पुराने सिक्के नए दिखते हैं” can suggest new issuance. The point is that an internal move makes the coins appear younger in the age measure.  
  Proposed fix: जब कोई बड़ा कस्टोडियन अपने ही सिक्के स्थानांतरित करता है, तो पुराने सिक्के कम उम्र के दिखते हैं।
- **F30** (major, segment 134): “लोग ज़्यादा बचा या रोक रहे हैं” can read as people blocking bitcoin movement. The English reports an interpretation about saving or holding bitcoin.  
  Proposed fix: जब कम बिटकॉइन की आवाजाही होती है, तो अक्सर इसका मतलब यह निकाला जाता है कि लोग ज़्यादा बचत कर रहे हैं या ज़्यादा बिटकॉइन अपने पास रख रहे हैं।
- **F31** (critical, segment 136): “यह तय नहीं हो सका कि हिस्सा कम से कम आधा था या नहीं” replaces the unresolved size of the share with the answer to a specific threshold question not stated in this recap.  
  Proposed fix: पहले रन के अनुसार गिरावट की मुख्य वजह सिक्कों का पुराना होना था। हर अवधि की शुरुआत में ठीक-ठीक गिनने पर कि कौन-से सिक्के मौजूद थे, यह अनुमान घटकर लगभग आधा रह गया, लेकिन यह तय नहीं हो सका कि हिस्सा कितना बड़ा था।
- **F32** (critical, segment 137): “बिटकॉइन के पूरे इतिहास में” claims exhaustive historical coverage. “Across Bitcoin's history” describes a comparison across different points in that history.  
  Proposed fix: यह अध्ययन बिटकॉइन के इतिहास में अलग-अलग समय पर समान उम्र के सिक्कों की तुलना करता है।
- **F33** (major, segment 139): “क्या शुल्क की स्थितियाँ इस पर असर डालती हैं कि वे कब चलते हैं?” commits to a causal question about fees influencing timing. The English can instead ask whether fee conditions change at the times when the coins move.  
  Proposed fix: If the temporal reading is intended: किस तरह के लेनदेन छोटे सिक्कों को पहले से ज़्यादा बार खर्च करते हैं, और क्या इन सिक्कों की आवाजाही के समय शुल्क की स्थितियाँ बदलती हैं?
- **F34** (major, segment 159): “हर आकार के स्टॉक के सापेक्ष आकार के अनुसार टर्नओवर” obscures the denominator: turnover for each size class is measured relative to that same class's stock.  
  Proposed fix: वह अध्ययन हर आकार-वर्ग का टर्नओवर उसी वर्ग के स्टॉक के सापेक्ष मापता है
- **F35** (major, segment 178): “आउटपुट को एक-एक करके गिनने पर मिले अवशेष” describes a remainder obtained by counting, not the count-based spending-rate residual.  
  Proposed fix: H3: 2023–25 में आउटपुट की गिनती पर आधारित खर्च-दर का अवशेष +0.13 (+0.05 से +0.21)
- **F36** (critical, segment 180): “अंतराल 25% की सीमा को पार करता है” can mean that the interval exceeds the threshold. The result is unresolved because the interval includes declines on both sides of 25%.  
  Proposed fix: स्थिर आयु-मिश्रण पर खर्च-दर लगभग 18% कम है, और अंतराल में 25% से कम और उससे अधिक, दोनों तरह की गिरावट शामिल है
- **F37** (major, segment 180): “पहला रन ... एक सुधार रिकॉर्ड से बदल दिया गया है” can suggest that the original run was modified. The correction supersedes it as the basis for the result; both records are published.  
  Proposed fix: बिन-स्टार्ट प्रॉक्सी पर पहला रन अब नतीजे का आधार नहीं है; उसकी जगह सटीक तिमाही-शुरुआत डेटा पर आधारित सुधार रिकॉर्ड इस्तेमाल किया गया है। दोनों प्रकाशित हैं।
- **F38** (critical, segment 183): “2,776 कुंजियाँ अलग हैं” can mean there are 2,776 distinct keys, rather than discrepancies for 2,776 keys. “यह पास नहीं है” can also read as a verdict on the check rather than an explanation of what the field reports.  
  Proposed fix: और 2,776 कुंजियों के लिए स्कैन और स्नैपशॉट के नतीजे अलग हैं (स्कैन का <code>validation_ok</code> फ़ील्ड इन अंतरों की गिनती बताता है; यह जाँच में सफल होने का संकेत नहीं है)।
- **F39** (critical, segment 204): “गिनने पर मिला अवशेष” obscures the rate being tested, and “बड़े अवशेष वाले से” blurs whether the comparator is the larger residual or the size class itself.  
  Proposed fix: H3: (a) 2023–25 में आउटपुट की गिनती पर आधारित खर्च-दर का अवशेष ≥ 0.05; (b) &lt; 0.01 BTC वाले आउटपुट का अवशेष, 0.01–1 BTC और 1+ BTC वर्गों के अवशेषों में जो अधिक है, उससे ≥ 0.05 अधिक है।
- **F40** (critical, segment 215): “हमारे सत्यापित कर सके सबसे हाल के पहले वाले ब्लॉक” is grammatically broken and does not clearly say which block supplies the cutoff used to calculate the final quarter's rate.  
  Proposed fix: और दर की गणना में इस्तेमाल की गई अवधि अब 11 दिसंबर, 01:44 UTC पर खत्म होती है। यह ब्लॉक 979,718 से पहले के उस सबसे हालिया ब्लॉक का समय है जिसे हम सत्यापित कर सके; ब्लॉक 979,718 उसी दिन बाद में आया
- **F41** (major, segment 223): “0.01 से 1 BTC से कम” does not clearly express the inclusive lower bound and exclusive upper bound of the middle size class.  
  Proposed fix: <b>आकार-वर्ग (H3):</b> 0.01 BTC से कम; कम से कम 0.01 BTC लेकिन 1 BTC से कम; 1 BTC या ज़्यादा। वर्ग आउटपुट के अपने मूल्य से तय होता है।
- **F42** (major, segment 225): “What survives the alternatives” is left untranslated, so the Hindi version does not tell readers what the new table covers.  
  Proposed fix: और 2.3 में जोड़ी गई "वैकल्पिक तरीकों में कौन-से निष्कर्ष टिकते हैं" तालिका के साथ
- **F43** (critical, segment 228): “कोई आउटपुट किस तिमाही में आता था” makes the validation limit sound like uncertainty about an output's calendar quarter. The limit concerns whether outputs were correctly included in the stock at the start of a quarter.  
  Proposed fix: स्नैपशॉट से की गई जाँच यह स्थापित नहीं करती कि तिमाही की शुरुआत में मौजूद स्टॉक में सही आउटपुट शामिल किए गए थे
- **F44** (major, segment 230): “आंतरिक चालें” suggests tactics rather than internal movements of coins. The English does not ascribe a strategy to the intermediaries.  
  Proposed fix: क्योंकि स्टॉक का बड़ा हिस्सा मध्यस्थों के पास है, और उनके आंतरिक स्थानांतरणों से सिक्कों की उम्र बचत से असंबंधित कारणों से या तो फिर शून्य हो जाती है या बनी रहती है।
- **F45** (major, segment 230): “योग्य तिमाही-शुरुआत आउटपुट” can read as outputs created at quarter start. The novelty claim is about eligible outputs already present at quarter start.  
  Proposed fix: जो काम हमने पढ़े, उनमें से किसी ने भी तिमाही की शुरुआत में मौजूद और पात्रता मानदंड पूरे करने वाले आउटपुट की खर्च-दर में दीर्घकालीन गिरावट पर संदर्भ-आधारित आयु-मानकीकरण लागू नहीं किया
- **F46** (critical, segment 231): “बिटकॉइन के पूरे इतिहास में” claims exhaustive historical coverage. The English describes a comparison across different points in Bitcoin's history.  
  Proposed fix: यह अध्ययन बिटकॉइन के इतिहास में अलग-अलग समय पर समान उम्र के सिक्कों की तुलना करता है।
- **F47** (major, segment 261): “मूल्य खर्च-वेग” is unclear as a measure label. It should tell readers that the rate is based on the amount spent, as opposed to the count-based rate in segment 262.  
  Proposed fix: <a href="/methods/measures/#value-velocity-existing-stock">मौजूदा स्टॉक की राशि-आधारित खर्च-दर</a> <span class="muted">(संस्करण 1)</span>
- **F48** (major, segment 281): “विरोधी विश्वसनीयता समीक्षा” can suggest a review by opponents or a review opposed to credibility. The disclosed method was to challenge the claims to assess their credibility.  
  Proposed fix: (एक समीक्षा जिसमें दावों को चुनौती देकर उनकी विश्वसनीयता परखी गई, और एक रेफ़री-शैली की समीक्षा)
- **F49** (major, segment 297): “उसमें जो शर्तें थीं” suggests formal conditions. The edit moved or retained the qualifications on the finding, not conditions of the test.  
  Proposed fix: निष्कर्ष के साथ दी गई सीमाएँ और सावधानियाँ &quot;30 सेकंड में&quot; और लेख में बनी हुई हैं।
- **F50** (major, segment 301): “छोटे सिक्के ज़्यादा चलते हैं, जबकि कुल बिटकॉइन कम चलता है” obscures the frequency-versus-total-amount contrast in the quoted headline.  
  Proposed fix: [छोटे सिक्के ज़्यादा बार खर्च होते हैं, जबकि कुल मिलाकर कम बिटकॉइन खर्च होता है]
- **F51** (major, segment 305): “What survives the alternatives” is left untranslated, and “इस पृष्ठ पर पढ़े गए हर स्रोत” says the sources were read on this page rather than that the page now explains how the result relates to each source the authors read.  
  Proposed fix: Use &quot;वैकल्पिक तरीकों में कौन-से निष्कर्ष टिकते हैं&quot; for the table title. Replace the sentence about sources with: अब हर उस स्रोत के लिए जिसे हमने पढ़ा, यह भी बताया गया है कि इस अध्ययन का नतीजा उससे कैसे जुड़ता है (रिलीज़ जाँच 29, शोध सूची में दिखाई गई)।

## Could not verify

- Segment 100: The English does not explicitly name the subject of “more than all the bitcoin ever created.” Segments 178, 228 and 289 support reading it as the inflated stock total, not the 352,633 BTC added in error.
- Segment 139: The English does not settle whether “change when they move” asks about fee conditions at the time of movement or about fees changing the timing of movement. The authors should confirm the intended reading.
- Segment 193: The English says “at the start of their 1,000-block bin instead of exactly at quarter starts” but gives the 0.74-to-0.54 change that the surrounding material attributes to moving from the proxy to the exact method. The Hindi follows the English ordering; the intended direction in this sentence needs confirmation.
- The linked pages, archives, review records, data, code and rendered charts were not provided for independent verification.
