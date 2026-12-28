# Translation review: /hi/questions/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `b6a229565396d8b953b3976d5321fd8dbe548519a33ee541c588406a3b426f1f`; 14273 tokens in, 8625 out; about $0.06.

## Verdict

Only after the fixes below. The Hindi needs to distinguish blockchain movement from payment, clarify several comparisons and their units, and preserve the distinction between fees assigned to coins and fees paid by people.

## Findings

- **F1** (major, segment 2): “बिटकॉइन को पैसे के रूप में देखने वाले सीधे प्रश्न” makes the questions sound as though they adopt a viewpoint, rather than naming their subject. The fragment “अध्ययन ने क्या पाया और क्या स्थापित नहीं करता” also makes it unclear what the answers explain about the study’s limits.  
  Proposed fix: पैसे के रूप में बिटकॉइन के बारे में सीधे-सादे प्रश्न। हर उत्तर केवल हमारे प्रकाशित परीक्षणों पर आधारित है और बताता है कि अध्ययन में क्या पाया गया और उससे क्या स्थापित नहीं होता।
- **F2** (major, segment 9): “बड़े बिटकॉइन-चरणों” and “छोटे चरणों” read as stages, not increments in bitcoin amounts. This obscures what was compared with round dollar figures.  
  Proposed fix: ब्लॉकचेन यह नहीं बता सकता कि किसी चीज़ की कीमत किस मुद्रा में तय की गई थी। बस एक कमज़ोर संकेत मिला: 2025 में 100 डॉलर से कम की राशियों में, डॉलर में गोल आँकड़ों पर आने वाली राशियाँ बिटकॉइन की बड़ी तय इकाइयों के पूरे गुणज पर आने वाली राशियों से ज़्यादा आम थीं। बिटकॉइन की छोटी तय इकाइयों के गुणजों से तुलना करने पर ऐसा नहीं था।
- **F3** (major, segment 12): “कम खर्च होता है” is the first use of “spent” and has no required gloss. On its own, the question reads as asking whether people use bitcoin less for purchases.  
  Proposed fix: <a href="/questions/bitcoin-spent-less/">क्या बिटकॉइन पहले की तुलना में कम खर्च होता है (यहाँ ‘खर्च होना’ यानी ब्लॉकचेन पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो)?</a>
- **F4** (major, segment 13): At first use, “छोटे सिक्के” neither identifies bitcoin nor explains that a coin is a separate piece of bitcoin. In the second sentence, “एक छोटा हिस्सा खर्च हुआ” reads as an assertion that the share was small; the English states that it was smaller than in the comparison period.  
  Proposed fix: हाल में छोटे बिटकॉइन सिक्के (बिटकॉइन के अलग-अलग टुकड़े) 2013 से 2016 के दौरान उतनी ही उम्र के छोटे सिक्कों के मुकाबले थोड़ी ज़्यादा बार खर्च हुए। लेकिन 2016 से 2017 के मुकाबले हर साल कुल बिटकॉइन का कम हिस्सा खर्च हुआ।
- **F5** (major, segment 16): In the standalone question, “सिक्के … तेज़ चलते हैं” can suggest that the coins circulate or are accepted as currency, rather than that they move on the blockchain faster.  
  Proposed fix: <a href="/questions/big-coins-move-faster/">क्या बड़े बिटकॉइन सिक्के छोटे सिक्कों के मुकाबले ब्लॉकचेन पर ज़्यादा तेज़ी से आगे भेजे जाते हैं?</a>
- **F6** (critical, segment 17): “100 या उससे ज़्यादा वाले सिक्कों” does not say what 100 measures. The threshold is the amount of bitcoin in each coin, not a count of coins. The comparison is also a ratio of spending frequencies.  
  Proposed fix: बारह वर्षों में, 100 बिटकॉइन या उससे ज़्यादा की राशि वाले सिक्कों में शामिल बिटकॉइन सबसे छोटे सिक्कों में शामिल बिटकॉइन के मुकाबले लगभग 39 गुनी दर से खर्च हुआ।
- **F7** (major, segment 17): “बड़े सिक्के तेज़ चले” can read as a statement about currency circulation rather than movement on the blockchain.  
  Proposed fix: फिर भी बड़े बिटकॉइन सिक्के ज़्यादा तेज़ी से आगे भेजे गए।
- **F8** (major, segment 21): “जगह की प्रति इकाई सामान्य शुल्क” obscures the measure: a typical observed fee for a unit of space in a block, not a standard charge. “लेनदेन के जत्थे” also uses a term usually applied to groups of people.  
  Proposed fix: 2016 से 2024 तक, जब बिटकॉइन में कम ब्लॉक (लेनदेन के समूह) बने, तब ब्लॉक में जगह की हर इकाई के लिए आम तौर पर लगने वाला शुल्क ज़्यादा था। हम तय नहीं कर सके कि ऐसा क्यों था।
- **F9** (major, segment 24): “कठिनाई समायोजन से छेड़छाड़” suggests tampering with the mechanism itself. The English asks whether miners use the mechanism to influence the adjustment to their advantage.  
  Proposed fix: <a href="/questions/miners-difficulty-clock/">क्या बिटकॉइन माइनर ब्लॉक खोजने की कठिनाई में होने वाले बदलाव को अपने फ़ायदे के लिए प्रभावित करते हैं?</a>
- **F10** (major, segment 25): “धीमापन … जो मायने रखने लायक बड़ी हो” garbles the meaningful-size qualifier, and “अलग-थलग धीमापन” does not clearly describe slowdowns on isolated occasions.  
  Proposed fix: बिटकॉइन में हर दो हफ़्ते में ब्लॉक खोजने की कठिनाई समायोजित होती है। ऐसी 235 अवधियों में हमें ब्लॉक बनने की रफ़्तार में औसतन इतनी बड़ी कमी नहीं मिली कि वह मायने रखे। इससे इक्का-दुक्का मौकों पर रफ़्तार कम होने या किसी माइनर के अकेले कार्रवाई करने की संभावना से इनकार नहीं किया जा सकता।
- **F11** (major, segment 28): “छह पुष्टियों” does not tell a standalone Hindi reader what is being confirmed. The question is about confirmations of a Bitcoin transaction.  
  Proposed fix: <a href="/questions/six-confirmations/">क्या लोग बिटकॉइन पर किसी लेनदेन की छह पुष्टियाँ होने तक इंतज़ार करते हैं?</a>
- **F12** (major, segment 29): “यह ज़्यादातर फीका पड़ गया” leaves it unclear what faded. It was the excess in the number of coins spent around the one-hour mark, not the overall number spent.  
  Proposed fix: ब्लॉकचेन यह नहीं दिखा सकता कि किसी ने इंतज़ार किया या नहीं। 2015 से 2018 के दौरान, आने के लगभग एक घंटे (छह से सात ब्लॉक) बाद, उस समय से ठीक पहले या ठीक बाद के मुकाबले ज़्यादा बिटकॉइन सिक्के खर्च हुए। बाद में यह बढ़त काफ़ी हद तक मिट गई। यह गिनती सिक्कों की है, लोगों की नहीं।
- **F13** (critical, segment 33): “यूरो, येन, पाउंड या युआन के लिए यह बहुत कम था” can refer to the overall frequency of round amounts. What was much smaller was the excess above the frequency expected from nearby amounts.  
  Proposed fix: 2020 से नवंबर 2026 तक, 10,000 डॉलर से कम की राशियों में, आसपास की राशियों से लगाए गए अनुमान के मुकाबले हर 100 में लगभग 2.7 ज़्यादा राशियाँ डॉलर में गोल आँकड़ों पर थीं। यूरो, येन, पाउंड या युआन में गोल आँकड़ों के लिए यह बढ़त कहीं कम थी। यह इन मुद्राओं के इस्तेमाल की रैंकिंग नहीं है।
- **F14** (major, segment 36): “सिक्के मल्टीसिग का इस्तेमाल … करते हैं” presents coins as users of a tool and leaves “मल्टीसिग” unexplained in the standalone question. The question concerns how often coins of different sizes are locked to several keys.  
  Proposed fix: <a href="/questions/multisig-by-coin-size/">क्या बड़े बिटकॉइन सिक्कों को छोटे सिक्कों के मुकाबले ज़्यादा बार एक साथ कई डिजिटल कुंजियों से लॉक किया जाता है (मल्टीसिग)?</a>
- **F15** (critical, segment 37): “चार गुना से ज़्यादा बार आगे थे” describes a lead without clearly identifying the ratio. The share locked to several keys among mid-sized coins was more than four times the corresponding share among tiny coins. “यह सुरक्षा नहीं दिखाता” also fails to state plainly that the measurement does not tell us about safety.  
  Proposed fix: 2017 से 2025 तक, मध्यम आकार के बिटकॉइन सिक्कों में एक साथ कई कुंजियों से लॉक किए गए सिक्कों का अनुपात बहुत छोटे सिक्कों में ऐसे सिक्कों के अनुपात के चार गुने से ज़्यादा था। बाद में आए एक प्रकार के सिक्के में यह बात छिपी हो सकती है। यह गिनती सिक्कों की है, लोगों की नहीं। इससे सुरक्षा के बारे में पता नहीं चलता।
- **F16** (critical, segment 41): “सिक्कों के हिस्से … शुल्क आए” can imply that the coins received fees, and “शुल्क किन्हें सौंपे गए” suggests recipients. The finding is about how the study assigned fees to coin groups, not who received or paid them.  
  Proposed fix: 2025 की गणना में बिटकॉइन के लगभग 57% शुल्क 0.01 बिटकॉइन से कम राशि वाले सिक्कों को आवंटित किए गए, जबकि उस साल कुल बिटकॉइन का आधे प्रतिशत से भी कम हिस्सा उन सिक्कों में था। इससे पता चलता है कि शुल्क किन सिक्कों के हिस्से में गिने गए, यह नहीं कि उन्हें किसने चुकाया।
- **F17** (major, segment 47): “वॉलेट हरकत करता है” suggests that the wallet itself moves or acts. The question is about bitcoin moving out of an old wallet.  
  Proposed fix: <span>जब किसी पुराने बिटकॉइन वॉलेट से बिटकॉइन आगे भेजे जाते हैं, तो क्या इसका मतलब है कि कोई उन्हें बेच रहा है?</span><span class="qst qst-in-progress">परीक्षण जारी है</span>
- **F18** (major, segment 48): “हाल्विंग” is an unexplained transliteration. A standalone Hindi reader cannot tell what was halved or how that event relates to the question about fees.  
  Proposed fix: <span>क्या ब्लॉक बनाने पर मिलने वाले नए बिटकॉइन की मात्रा आधी होने (हाल्विंग) के बाद शुल्क बिटकॉइन की सुरक्षा का खर्च उठा सकते हैं?</span><span class="qst qst-planned">योजना में</span>

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [17, 37, 44, 45, 55, 56] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The changed Hindi segments need to distinguish spending rates from counts, preserve the hypothetical upgrade question, and state the modeled fee comparison and its scope clearly.

- **F19** (critical, segment 17): “लगभग 39 गुना ज़्यादा बार” can be read as an added 39-fold difference or as a comparison of raw spend counts. The English says that the spending rate for the bitcoin in the larger coins was about 39 times the rate for the bitcoin in the smallest coins.  
  Proposed fix: बारह वर्षों में, 100 बिटकॉइन या उससे ज़्यादा वाले सिक्कों में मौजूद बिटकॉइन के खर्च होने की दर, सबसे छोटे सिक्कों में मौजूद बिटकॉइन के खर्च होने की दर की लगभग 39 गुनी थी।
- **F20** (major, segment 17): “ये बड़े सिक्के तेज़ चले” can sound like faster transfer processing, rather than the larger coins being moved sooner.  
  Proposed fix: फिर भी ये बड़े सिक्के छोटे सिक्कों की तुलना में जल्दी आगे भेजे गए।
- **F21** (critical, segment 37): “कई कुंजियों का नाम लेने वाला ताला” reads like a lock that speaks the names of keys, rather than a spending condition that lists them. “चार गुना से ज़्यादा बार दिखा” can also read as a comparison of raw counts instead of how often the condition was visible within each size group.  
  Proposed fix: 2017 से 2025 तक, मध्यम आकार के सिक्कों में खर्च करने की ऐसी शर्त, जिसमें कई कुंजियाँ दर्ज थीं, बहुत छोटे सिक्कों की तुलना में चार गुने से अधिक दर पर दिखाई दी। नए प्रकार के सिक्के में ऐसी शर्त छिपी रह सकती है।
- **F22** (major, segment 37): “यह सुरक्षा नहीं दिखाता” is opaque about the limitation: the count does not tell readers how safe the coins were.  
  Proposed fix: इस गिनती से सिक्कों की सुरक्षा का पता नहीं चलता।
- **F23** (critical, segment 44): “कर देगा” turns the hypothetical “would” into a future-tense question, and “सिक्कों को ... महँगा” can sound like a rise in the price of the coins rather than in the cost of spending them. “क्वांटम अपग्रेड” also leaves a standalone reader guessing what would be upgraded and why.  
  Proposed fix: <a href="/questions/new-signatures-small-coins/">क्या क्वांटम कंप्यूटरों से बचाव के लिए Bitcoin में बदलाव करने पर उसके छोटे सिक्कों को खर्च करना बहुत महँगा पड़ता?</a>
- **F24** (major, segment 45): “आप किसी सिक्के को खर्च कर सकते हैं” can mean that spending is technically possible. Here the signature proves authorization to spend.  
  Proposed fix: हस्ताक्षर साबित करता है कि आपको किसी सिक्के को खर्च करने का अधिकार है।
- **F25** (critical, segment 45): “तय शुल्क कीमत” does not identify the fixed fee rate and can be read as a fixed total fee. “लगभग आधे” loses the implication that the share was just under half, and “शुल्क को उनमें मौजूद मूल्य से ज़्यादा” does not clearly compare the cost of spending each affected coin with that coin’s own value.  
  Proposed fix: तय शुल्क दर वाले मॉडल में, सबसे कम जगह लेने वाले प्रस्तावित हस्ताक्षर का इस्तेमाल करने पर Bitcoin के आधे से कुछ कम सिक्कों में से हर एक को खर्च करने का शुल्क उसके अपने मूल्य से ज़्यादा पड़ता है। ये सभी सिक्के बहुत छोटे हैं।
- **F26** (major, segment 55): The standalone question uses “फेड” without identifying the institution, and “बिटकॉइन ऊपर जाएगा” leaves the outcome implicit. The question is whether rate cuts by the U.S. central bank would raise bitcoin’s price.  
  Proposed fix: <span>क्या अमेरिकी केंद्रीय बैंक (फेड) की ब्याज दरों में कटौती से बिटकॉइन की कीमत बढ़ेगी?</span><span class="qst qst-out-of-scope">हम इसका अध्ययन नहीं करते</span>
- **F27** (major, segment 56): “किसी तय कीमत” conveys a fixed price but drops its role as a target. The question asks whether bitcoin will reach a price set as a target.  
  Proposed fix: <span>क्या बिटकॉइन की कीमत इस साल पहले से तय लक्ष्य तक पहुँचेगी?</span><span class="qst qst-out-of-scope">हम इसका अध्ययन नहीं करते</span>
