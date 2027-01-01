# Translation review: /hi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `8a4af7607de0e0236e91f0969a8402c02003e766a1fe95479d67d99503c87fc2`; 53497 tokens in, 20237 out; about $0.31.

## Verdict

Only after the fixes below. The Hindi translation sometimes makes a change in spending frequency sound like a change in coin size, transfer speed, or total spending. It also changes several material qualifications, including the scope of the 2026 check and what the bound for the largest coins applies to.

## Findings

- **F1** (critical, segment 1): “ज़्यादा खर्च हुए, अब कम” can mean that less bitcoin was spent recently or that large coins are now spent less often than small ones. The finding is that large coins were spent more often, but the gap narrowed.  
  Proposed fix: 2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, पर हाल के वर्षों में दरों का अंतर घटा
- **F2** (critical, segment 2): “कहीं ज़्यादा खर्च हुए” does not specify frequency and can be read as a greater amount spent. “चलने की दर” can mean movement speed rather than how often a coin moves.  
  Proposed fix: क्या बिटकॉइन के सिक्के का आकार संकेत देता है कि वह कितनी बार आगे भेजा जाता है? 2014–2025 में बड़े सिक्कों के खर्च होने की दर छोटे सिक्कों से कहीं अधिक थी, लेकिन दोनों दरों का अनुपात लगभग 54 गुना से घटकर 2023–25 में 6.5 गुना रह गया।
- **F3** (critical, segment 4): “ज़्यादा खर्च हुए, अब कम” leaves out the comparison with small coins and can imply that the ordering reversed, rather than that the gap narrowed.  
  Proposed fix: 2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, पर हाल के वर्षों में दरों का अंतर घटा
- **F4** (major, segment 5): “नोट का आकार” suggests the physical dimensions of a note. The cash comparison concerns its denomination.  
  Proposed fix: नकद में नोट का मूल्य एक संकेत देता है।
- **F5** (major, segment 6): The first-use explanation of “खर्च” depends on “चेन”, which has not yet been explained. That leaves newcomers without the key distinction between recorded movement and payment.  
  Proposed fix: सिक्का वह बिटकॉइन है जो अभी खर्च नहीं हुआ है (यानी चेन पर—बिटकॉइन के सार्वजनिक रिकॉर्ड में—आगे नहीं भेजा गया है; आगे भेजना ज़रूरी नहीं कि भुगतान हो):
- **F6** (major, segment 11): In the standalone finding, “अंतर” is initially unnamed, and “बड़े सिक्के अपने छोटे सिक्कों” makes the small coins sound as though they belong to the large ones. The comparison is between size groups for equal amounts of bitcoin.  
  Proposed fix: <b>हाल के वर्षों में बिटकॉइन के बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर घटा। फिर भी, बारह वर्षों की पूरी अवधि में, बिटकॉइन की बराबर मात्रा की तुलना करने पर बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए।</b>
- **F7** (major, segment 16): “बड़े सिक्के अब शांत हैं” can suggest inactivity in a standalone bullet; the claim is a lower frequency, not that movement stopped.  
  Proposed fix: बिटकॉइन के बड़े सिक्के अब कम बार खर्च होते हैं। दिसंबर 2026 की शुरुआत तक, बिटकॉइन की मात्रा के अनुपात में उनकी दर लगभग 18 बार सालाना थी, जैसी हाल के वर्षों में रही थी।
- **F8** (major, segment 23): “नोट का आकार छपते समय तय हो जाता है” makes the contrast sound like physical dimensions versus a bitcoin amount. The fixed property of the note here is its denomination.  
  Proposed fix: नोट का मूल्य छपते समय तय हो जाता है। सिक्के का आकार उसमें मौजूद बिटकॉइन की राशि है, जो लेनदेन से तय होती है। इसमें भेजने वाले के अपने वॉलेट में चेंज के रूप में लौटाई गई राशि भी शामिल है।
- **F9** (major, segment 24): The standalone title “बड़े सिक्के छोटे सिक्कों से…” does not identify Bitcoin. A Hindi reader can take it to be about ordinary cash coins and purchases.  
  Proposed fix: बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, पर दरों का अंतर घटा
- **F10** (major, segment 25): The standalone subtitle “सबसे बड़े सिक्के…” does not identify Bitcoin; “आठ आकारों के आधार पर अनुमानित” is also left dangling rather than clearly qualifying the frequency ratio.  
  Proposed fix: बिटकॉइन के सबसे बड़े सिक्कों के खर्च होने की दर सबसे छोटे सिक्कों की दर की कितनी गुनी थी—आठ आकारों के आँकड़ों से अनुमान
- **F11** (major, segment 26): “सिक्कों का खर्च” suggests expenditure, “फ़िट किया गया अंतर” is opaque in standalone alt text, and “2020–22 के वर्ष इस पर निर्भर करते हैं” incorrectly makes the years themselves depend on the method.  
  Proposed fix: बिटकॉइन के सिक्कों के खर्च होने की दर, आकार के अनुसार: दो पट्टियाँ आठ आकारों के आँकड़ों से निकला अनुमान दिखाती हैं। सबसे बड़े सिक्कों की दर सबसे छोटे सिक्कों की दर की 2014–19 में लगभग 54 गुनी और 2023–25 में 6.5 गुनी थी। 2020–22 का नतीजा इस पर निर्भर करता है कि अंतर कैसे मापा जाए।
- **F12** (major, segment 29): “सिक्कों का खर्च” suggests expenditure, “फ़िट किया गया अंतर” is unexplained, and the method affects the result for “2020–22”, not the years themselves.  
  Proposed fix: बिटकॉइन के सिक्कों के खर्च होने की दर, आकार के अनुसार: दो पट्टियाँ आठ आकारों के आँकड़ों से निकला अनुमान दिखाती हैं। सबसे बड़े सिक्कों की दर सबसे छोटे सिक्कों की दर की 2014–19 में लगभग 54 गुनी और 2023–25 में 6.5 गुनी थी। 2020–22 का नतीजा इस पर निर्भर करता है कि अंतर कैसे मापा जाए।
- **F13** (major, segment 32): “आठों आकारों से गुज़रती एक रेखा” suggests that the line passes through all eight observed values, rather than that it was fitted using all eight groups.  
  Proposed fix: ये अनुमान आठों आकार-समूहों के आँकड़ों पर बैठाई गई रेखा से निकले हैं, केवल सबसे बड़े और सबसे छोटे समूह के आँकड़ों से नहीं।
- **F14** (major, segment 35): “फ़िट किया गया अंतर … रखी गई मात्रा” does not clearly tell the reader that the table gives an estimated ratio of frequencies normalized by the amount of bitcoin.  
  Proposed fix: अनुमानित दर-अनुपात: सबसे बड़े बनाम सबसे छोटे सिक्के (मौजूद बिटकॉइन की मात्रा के अनुपात में कितनी गुनी दर)
- **F15** (critical, segment 38): “सिक्कों के आकार एक-दूसरे के क़रीब आए” says the sizes themselves converged. Their spending rates converged, and the change was not confined to the largest groups.  
  Proposed fix: 2022 के बाद अलग-अलग आकार के सिक्कों के खर्च होने की दरें एक-दूसरे के क़रीब आईं, और बदलाव सिर्फ़ सबसे बड़े सिक्कों तक सीमित नहीं था।
- **F16** (major, segment 39): “सिक्के धीमे हुए” can mean that transfers took longer. The fractional comparison is of spending frequency.  
  Proposed fix: 0.01 से 1 बिटकॉइन तक के सिक्के कम बार खर्च हुए। 2023–25 में उनके खर्च होने की दर 2014–19 की दर के पाँचवें हिस्से से एक-तिहाई के बीच थी।
- **F17** (major, segment 40): “सबसे छोटे सिक्के तेज़ हुए” suggests faster movement rather than more frequent spending.  
  Proposed fix: सबसे छोटे सिक्कों के खर्च होने की दर साल में एक बार से कम से बढ़कर लगभग दो बार हो गई।
- **F18** (major, segment 41): “धीमे हुए” can refer to transfer speed, and “सिक्के … 17 बार पर आ गए” leaves the annual spending rate unnamed.  
  Proposed fix: सबसे बड़े सिक्कों के खर्च होने की दर भी घटी। 100 बिटकॉइन या उससे बड़े सिक्कों की दर 2014–19 में सालाना 44 बार और 2020–22 में सालाना 74 बार थी; बाद में यह घटकर सालाना 17 बार रह गई।
- **F19** (major, segment 42): “बहुत अलग-अलग मात्रा में” can refer to different quantities of bitcoin. Here it is the difference in spending frequency that varied.  
  Proposed fix: हर अवधि में सबसे बड़े सिक्के सबसे छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन उनकी दर कितनी गुनी थी, यह अवधि के अनुसार काफ़ी बदला।
- **F20** (major, segment 43): The standalone chart title says only “बड़े सिक्के”; it does not identify Bitcoin, and “उतनी ही बार” can be read as an equal total count for the partial year rather than a comparable rate.  
  Proposed fix: 8 दिसंबर तक के 2026 के आँकड़ों में बड़े बिटकॉइन सिक्कों के खर्च होने की दर हाल के वर्षों जैसी थी
- **F21** (major, segment 44): “100 या अधिक बिटकॉइन के सिक्के, रखे गए प्रति बिटकॉइन” obscures both the size cutoff for each coin and the rate denominator.  
  Proposed fix: चार अवधियों में 100 बिटकॉइन या उससे बड़े सिक्कों के खर्च होने की सालाना दर, उन सिक्कों में मौजूद प्रति बिटकॉइन के हिसाब से
- **F22** (major, segment 45): “हर साल कितनी बार” and “2026 का आँकड़ा 18.0” can read as counts for individual calendar years. The chart compares annual rates across periods, and the 2026 data, not the year itself, were held back.  
  Proposed fix: चार्ट में बिटकॉइन के सबसे बड़े सिक्कों (100 बिटकॉइन या उससे बड़े) के खर्च होने की सालाना दर दिखाई गई है, बिटकॉइन की बराबर मात्रा की तुलना करके। 2026 में 8 दिसंबर तक के आँकड़ों से निकली सालाना दर 18.0 है, जो 2023–25 की 16.8 की दर के क़रीब है। हमने 2026 के आँकड़े काम के अंत तक अलग रखे थे।
- **F23** (major, segment 47): “2026 … पूरे वर्ष के हिसाब से बढ़ाया गया” makes it sound as though the period or data coverage was extended. It is the rate that was expressed on a full-year basis.  
  Proposed fix: 2026 में 8 दिसंबर तक के आँकड़ों से निकाली गई सालाना दर; ये आँकड़े परीक्षण से पहले नहीं देखे गए थे।
- **F24** (major, segment 48): “हर साल कितनी बार” and the bare partial-year figure “18.0” can be read as actual counts. The figure is an annual rate; it was the 2026 data that were kept aside.  
  Proposed fix: चार्ट में बिटकॉइन के सबसे बड़े सिक्कों (100 बिटकॉइन या उससे बड़े) के खर्च होने की सालाना दर दिखाई गई है, बिटकॉइन की बराबर मात्रा की तुलना करके। 2026 में 8 दिसंबर तक के आँकड़ों से निकली सालाना दर 18.0 है, जो 2023–25 की 16.8 की दर के क़रीब है। हमने 2026 के आँकड़े काम के अंत तक अलग रखे थे।
- **F25** (major, segment 50): “पूरे वर्ष के हिसाब से बढ़ाया गया” does not say what was scaled and can suggest additional coverage after December 8.  
  Proposed fix: 2026 में 8 दिसंबर तक के आँकड़ों से निकाली गई सालाना दर।
- **F26** (major, segment 51): “खोखला बिंदु 2026 है … पूरे वर्ष के हिसाब से बढ़ाया गया” identifies the dot with a year or an extended period rather than the annualized rate based on partial-year data.  
  Proposed fix: खाली गोला 2026 में 8 दिसंबर तक के आँकड़ों से निकाली गई सालाना दर दिखाता है।
- **F27** (major, segment 55): “पूरे वर्ष के हिसाब से” can be read as full-year coverage. The row contains a full-year rate calculated from data ending December 8.  
  Proposed fix: 2026 में 8 दिसंबर तक (उपलब्ध आँकड़ों से निकाली गई सालाना दर)
- **F28** (critical, segment 59): “मतलब यह नहीं कि” can be read as rejecting a change in habits, not saying that a change is not necessary to explain the narrowing. “अपने वॉलेट” also restricts the alternative to operators managing their own wallets.  
  Proposed fix: अंतर घटने से यह ज़रूरी नहीं कि धारकों की आदतें बदली हों। यह भी संभव है कि कुछ बड़े संचालकों ने वॉलेट सँभालने का तरीक़ा बदला हो और अंतर इसलिए घटा हो।
- **F29** (critical, segment 60): “इनमें से किसने क्या किया” implies that the analysis cannot distinguish among a known set of actors. It cannot identify who did either activity at all.  
  Proposed fix: यह दो वर्षों की तुलना है, इसलिए इससे पता नहीं चलता कि बदलाव कब हुआ, न ही यह पता चलता है कि बिटकॉइन किसने खर्च किया या किसने रखा।
- **F30** (critical, segment 67): “किसी आकार बैंड का मालिक कौन है या वह क्यों चलता है” makes the band itself something that is owned and moves. The limitation concerns who holds coins in a band and why those coins move.  
  Proposed fix: हम नहीं बता सकते कि किसी आकार बैंड के सिक्के किसके पास हैं या वे क्यों आगे भेजे जाते हैं, और हम किसी की पहचान करने की कोशिश नहीं करते।
- **F31** (critical, segment 69): “उन्हें शुरू … करने वाले लेनदेन” substitutes initiating off-record payments for funding them. This changes which on-chain transactions can appear.  
  Proposed fix: बिटकॉइन के मुख्य रिकॉर्ड से बाहर किए गए भुगतान, जैसे Lightning Network (बिटकॉइन के ऊपर बना भुगतान नेटवर्क) पर किए गए भुगतान, एक-एक करके नहीं दिखते। केवल वे लेनदेन दिख सकते हैं जिनसे उन भुगतानों के लिए बिटकॉइन उपलब्ध कराया जाता है या उनका निपटान होता है।
- **F32** (major, segment 74): “तेज़ हुए” and “चलने दिया” make the question sound as though it concerns transfer speed. It concerns why the smallest coins were spent more often.  
  Proposed fix: क्या 2022 के बाद सबसे छोटे सिक्के इसलिए ज़्यादा बार खर्च हुए कि उस समय के शुल्कों पर उन्हें आगे भेजना संभव था, या इसकी वजह उनके बनाए जाने का तरीक़ा था?
- **F33** (major, segment 77): “unspent transaction output” is left entirely in English in a general-reader definition. It is not the unchanged acronym UTXO; the glossary supplies Hindi terms for both transaction and output.  
  Proposed fix: (तकनीकी शब्दों में, “लेनदेन का अब तक खर्च न हुआ आउटपुट”।)
- **F34** (critical, segment 103): “जेनेसिस से अब तक” can make stock sound like a single total through the present, rather than a running balance for each day and band.  
  Proposed fix: हर बैंड का स्टॉक पहले ब्लॉक से उस दिन तक बनाए गए सिक्कों और sats के कुल में से उस दिन तक खर्च हुए सिक्कों और sats का कुल घटाकर निकाला जाता है।
- **F35** (critical, segment 103): “2026 से 8 दिसंबर तक” makes 2026 the start of a range ending on a date of unspecified year. The held-out data are from 2026 up to December 8 of that year.  
  Proposed fix: 2026 में 8 दिसंबर तक के डेटा अलग रखे गए
- **F36** (major, segment 103): “ढलान का 7 गुना, का exp” obscures the order of operations, and “अंतिम-बैंड अनुपात” sounds like a statistic for just the last band rather than the ratio between the two end bands.  
  Proposed fix: H2 सबसे बड़े और सबसे छोटे बैंड का फ़िट किया गया अनुपात (b1–b8 में ln टर्नओवर की ढलान को 7 से गुणा करके उसका exp) 53.9, 38.5 और 6.5 था, अधिकतम/न्यूनतम 8.3 (5.9–11.3), समर्थित (दोनों सिरों के बैंड का प्रत्यक्ष अनुपात b8/b1: 65.8, 114.5, 8.6)
- **F37** (critical, segment 103): “2014–19 की बढ़त” places the rise in 2014–19. The English treats 2014–19 as the baseline and explicitly limits the bound to the fall in the 2020–22 level.  
  Proposed fix: यह 2020–22 की दर में गिरावट की सीमा बताता है, यह नहीं कि 2014–19 के स्तर से हुई बढ़त का कितना हिस्सा उन सिक्कों के कारण था
- **F38** (major, segment 105): “आकार की ढलान” can mean a slope in the sizes themselves, and “निर्माण, ढलान बनी रहती है” does not identify that P009b concerns the age pattern after standardizing for how transactions are built.  
  Proposed fix: शीर्ष परिणाम में “आकार के साथ टर्नओवर बढ़ने की प्रवृत्ति समर्थित” लिखें। सार में “P009b (लेनदेन की बनावट के लिए समायोजन के बाद भी आकार के साथ खर्च के समय की आयु का संबंध बना रहा)” लिखें।
- **F39** (major, segment 106): “अनसुलझा” is used as a formal outcome class in place of the glossary’s fixed “तय नहीं”. The label should be the same here and where that decision is reported.  
  Proposed fix: हमारी शब्दावली: “समर्थित”, “तय नहीं” और “समर्थित नहीं” वे परिणाम-वर्ग हैं जिन्हें हर प्रोटोकॉल में परीक्षण चलाने से पहले तय किया गया था।
- **F40** (critical, segment 108): “2026 से 8 दिसंबर तक अलग रखा गया” misstates the endpoints of the held-out period.  
  Proposed fix: 2014–2025 के लिए 1,000 sats या उससे ऊपर के बैंड पर परीक्षण, और 2026 में 8 दिसंबर तक के डेटा अलग रखे गए
- **F41** (major, segment 119): “निर्माण-समायोजित आयु” does not identify what was adjusted for and can sound as though the coins’ creation dates or ages were adjusted. It is the mix of transaction kinds that was standardized.  
  Proposed fix: लेनदेनों की बनावट के लिए समायोजन करने पर, खर्च के समय की आयु का अंतर 2014–2022 में 9.63 गुना से घटकर 2023–2025 में 1.98 गुना रह गया (अनुपात 0.21, 95% अंतराल 0.15–0.30)।
- **F42** (major, segment 122): “ऊपर-से-नीचे का टर्नओवर अनुपात” does not identify the numerator and denominator of the reported finding; it can read as the direction in which to read the table.  
  Proposed fix: सबसे बड़े बैंड की टर्नओवर दर का सबसे छोटे बैंड की दर से फ़िट किया गया अनुपात 53.9 (2014–19), 38.5 (2020–22) और 6.5 (2023–25) था; अधिकतम ÷ न्यूनतम 8.3 (5.9–11.3)।
- **F43** (critical, segment 123): “100+ BTC के खर्च हुए मूल्य” obscures that 54% is a share of bitcoin spent from the 100+ BTC group, not a coin count. “उस स्तर की सीमा” and “2014–19 की बढ़त” also misstate the scope of the 47% bound: it applies to the fall in the 2020–22 level, not the rise relative to the earlier baseline.  
  Proposed fix: <span class="fmeta"><a href="#finding-F8">निष्कर्ष 10</a> · अवलोकन · <b>समर्थित</b></span><br>2020–22 में 100+ BTC वाले सिक्कों से खर्च हुए बिटकॉइन का 54% उन सिक्कों से आया जिनका आकार बनते समय 10,000 BTC या अधिक था (हर सिक्के को समान भार देने पर औसत आयु 0.7 दिन)। उन्हें हटाने पर 100+ BTC समूह की 2020–22 की टर्नओवर दर अधिकतम 47% घटती है (दैनिक ग्रिड पर जाँच: 47.2%)। यह सीमा 2020–22 की दर में गिरावट पर है, न कि 2014–19 के स्तर से हुई बढ़त में उन सिक्कों के योगदान पर। गिरावट पहले से तय 50% की सीमा तक नहीं पहुँची, और डेटा से उसकी कोई निचली सीमा तय नहीं हुई (H3 समर्थित नहीं)।
- **F44** (critical, segment 126): “किसी आकार बैंड का मालिक कौन है या वह क्यों चलता है” replaces holders and movements of coins in a size band with ownership and movement of the band itself.  
  Proposed fix: हम नहीं बता सकते कि किसी आकार बैंड के सिक्के किसके पास हैं या वे क्यों आगे भेजे जाते हैं, और हम किसी की पहचान करने की कोशिश नहीं करते।
- **F45** (critical, segment 128): “उन्हें शुरू … करने वाले” says the visible transactions initiate the off-record payments. The English says they fund or settle them.  
  Proposed fix: केवल वे लेनदेन दिख सकते हैं जिनसे उन भुगतानों के लिए बिटकॉइन उपलब्ध कराया जाता है या उनका निपटान होता है।
- **F46** (critical, segment 129): “सिक्कों की दर … जो जल्दी दोबारा खर्च होते हैं” suggests that an individual coin can be spent repeatedly. In this calculation, bitcoin can move again through newly created coins, which are counted if spent that day but absent from the closing stock.  
  Proposed fix: एक ही दिन में बने और खर्च हुए सिक्कों की बिटकॉइन राशि खर्च की कुल मात्रा में जुड़ती है, लेकिन दिन के अंत में मौजूद मात्रा में नहीं। इससे जल्दी फिर से आगे भेजे जाने वाले बिटकॉइन की खर्च दर बढ़ती है।
- **F47** (major, segment 131): “कुल sats को 12 से भाग देकर, … माध्य पर” does not clearly state the second division in the definition of V. The added coinbase gloss also describes it solely as a transaction giving the miner newly issued bitcoin, leaving out fees.  
  Proposed fix: coinbase (ब्लॉक का विशेष लेनदेन, जिसमें खनिक के लिए नया जारी बिटकॉइन, यदि कोई हो, और लेनदेन शुल्क दर्ज होते हैं)। <b>मूल्य टर्नओवर V:</b> 2014–2025 में बैंड से खर्च हुए कुल sats को पहले 12 से भाग दें। फिर उस परिणाम को बैंड के बारह वार्षिक औसत दैनिक स्टॉक के माध्य से भाग दें।
- **F48** (major, segment 137): “निर्माण को 1,000-ब्लॉक के डिब्बे में और खर्च को एक महीने में दर्ज” obscures the dating precision behind the bounds. It can sound as if spending took a month rather than being dated only to a month.  
  Proposed fix: 10,000 BTC या उससे बड़े बनाए गए सिक्कों की सीमाएँ पूरी चेन की एक अलग जाँच से आती हैं (ब्लॉक 979,718 तक)। उस रिकॉर्ड में सिक्का किस 1,000-ब्लॉक समूह में बना और किस महीने खर्च हुआ, बस इतना दर्ज है।
- **F49** (major, segment 142): “हर एक कितनी बार खर्च होता है” can refer to each individual coin, whereas the heading introduces rates by size group.  
  Proposed fix: हमने कैसे मापा: सिक्के, उनके आकार और हर आकार के सिक्कों के खर्च होने की दर
- **F50** (critical, segment 143): “बने और खर्च हुए हर सिक्के को जोड़कर” can be read as adding spent coins to newly created coins. The daily stock is creation minus spending.  
  Proposed fix: इसलिए पहले ब्लॉक से हर दिन तक बने सिक्कों की कुल बिटकॉइन राशि में से खर्च हुए सिक्कों की कुल बिटकॉइन राशि घटाकर हम जान लेते हैं कि उस दिन हर बैंड में कितना बिटकॉइन मौजूद था।
- **F51** (major, segment 144): “हर आकार … खर्च होता है” and “बैंड ने … खर्च किया” make a size or a band the spender. The metric is the amount that moved from coins in the group relative to the amount present there.  
  Proposed fix: हम हर आकार-समूह के सिक्कों में मौजूद बिटकॉइन की मात्रा के अनुपात में उनके खर्च होने की दर मापते हैं। एक वर्ष में उस समूह के सिक्कों से खर्च हुए बिटकॉइन को उस समूह में रोज़ाना मौजूद बिटकॉइन की औसत मात्रा से भाग देते हैं। शोधकर्ता इसे <b><dfn>टर्नओवर</dfn></b> कहते हैं। 10 के टर्नओवर का मतलब है कि एक वर्ष में उस समूह से खर्च हुई बिटकॉइन की मात्रा उसमें मौजूद औसत मात्रा की दस गुनी थी।
- **F52** (critical, segment 145): “शांत रहने वाले होंगे” makes the cash-based hypothesis sound like a forecast. “आठों बैंड आकार के क्रम में कतार में रहे” can also imply that the ordering persisted throughout the years, instead of describing the pooled twelve-year result.  
  Proposed fix: नकद के उदाहरण से लगता था कि अगर बिटकॉइन में भी वैसा ही पैटर्न होता, तो बड़े सिक्के कम बार खर्च होते। इस माप पर ऐसा नहीं निकला। […] पूरी अवधि के आँकड़े एक साथ लेने पर खर्च होने की दर आठों बैंड में आकार के क्रम में बढ़ी; सबसे बड़े बैंड की दर सबसे छोटे बैंड की दर की लगभग 39 गुनी थी।
- **F53** (major, segment 169): The standalone title “बड़े और छोटे सिक्कों…” omits Bitcoin, so it can be read as a finding about denominations of cash.  
  Proposed fix: 2023–25 तक बिटकॉइन के बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर घट गया
- **F54** (major, segment 171): “बड़े और छोटे सिक्के कहीं ज़्यादा क़रीब हैं” can mean that the coins became more similar in size. It is their annual spending rates that drew closer.  
  Proposed fix: बिंदुओं वाला चार्ट तीन अवधियों में बिटकॉइन के आठ आकार-समूहों के सिक्कों के खर्च होने की सालाना दर दिखाता है। 2023–25 में बड़े और छोटे सिक्कों की दरें पहले से कहीं ज़्यादा क़रीब थीं।
- **F55** (major, segment 181): “बड़े और छोटे सिक्के … क़रीब हैं” leaves the reader to guess what converged. The alt text needs to identify the rates, not just the coins.  
  Proposed fix: बिंदुओं वाला चार्ट तीन अवधियों में बिटकॉइन के आठ आकार-समूहों के सिक्कों के खर्च होने की सालाना दर दिखाता है। 2023–25 में बड़े और छोटे सिक्कों की दरें पहले से कहीं ज़्यादा क़रीब थीं।
- **F56** (major, segment 191): “आठों आकार … क़रीब हैं” says the sizes became closer, and “आठों आकारों में फ़िट करने पर” does not say what was estimated from their data.  
  Proposed fix: <b>इसे कैसे पढ़ें:</b> 2023–25 में (सबसे गहरे बिंदु) आठों आकार-समूहों के सिक्कों के खर्च होने की दरें पहले से कहीं ज़्यादा क़रीब थीं। हर पंक्ति एक आकार-समूह और हर बिंदु एक अवधि दिखाता है। बिंदु जितना दाईं ओर है, मौजूद बिटकॉइन की मात्रा के अनुपात में खर्च होने की दर उतनी अधिक थी। आठों समूहों के आँकड़ों से निकला दरों का अनुपात 2014–19 में लगभग 54 गुना था और 2023–25 में 6.5 गुना रह गया।
- **F57** (major, segment 205): “आठ बैंड के ln टर्नओवर … से गुज़रती” can mean that all eight observations fall on the line. “नीचे से ऊपर” does not identify the band endpoints.  
  Proposed fix: परीक्षण का आँकड़ा फ़िट किया गया अनुपात है। इसके लिए आठों बैंड (बैंड संख्या 1 से 8) के ln टर्नओवर के आँकड़ों पर एक सीधी रेखा बैठाई गई और सबसे छोटे बैंड से सबसे बड़े बैंड तक का अनुपात उससे निकाला गया।
- **F58** (major, segment 212): “100+ BTC बैंड … बढ़ा” and “पाँच बैंड घटे” can mean that the groups’ size or stock changed. Here the numbers and the slope refer to turnover rates.  
  Proposed fix: 100+ BTC बैंड की टर्नओवर दर सबसे ज़्यादा बढ़कर 74.4 तक पहुँची (10k–100k sats बैंड की दर भी 2.4 से 3.8 तक बढ़ी), जबकि 0.001 BTC से 100 BTC तक के पाँच बैंड की दरें घटीं। इसलिए आठों बैंड के आँकड़ों पर बैठाई गई रेखा की ढलान कम है, भले ही उसका ऊपरी सिरा पहले से ऊँचा है।
- **F59** (critical, segment 221): “अवधियों के बीच ≥ 2 से भिन्न” reads as an additive difference of at least 2. The criterion is multiplicative: the lower 95% bound for the largest fitted ratio divided by the smallest must be at least 2.  
  Proposed fix: H2 अवधि पर निर्भरता: सबसे बड़े और सबसे छोटे बैंड का फ़िट किया गया अनुपात (b1–b8 में ln टर्नओवर की ढलान को 7 से गुणा करके उसका exp) अवधियों के बीच कम से कम दो गुना बदलता है (अधिकतम ÷ न्यूनतम की निचली 95% सीमा ≥ 2)।
- **F60** (major, segment 222): “अंतिम-बैंड अनुपात” sounds like a ratio for the last band. The three figures compare the two end bands directly and are not the tested statistic.  
  Proposed fix: सबसे बड़े और सबसे छोटे बैंड की दरों के प्रत्यक्ष अनुपात (ये परीक्षण के आँकड़े नहीं हैं): 65.8, 114.5, 8.6
- **F61** (critical, segment 227): “2026 से 8 दिसंबर तक” misstates the period, and “अन्वेषण से बाहर” does not clearly disclose that these data were not examined during exploration.  
  Proposed fix: H4 2026 में 8 दिसंबर तक (वर्णनात्मक; ये डेटा अन्वेषण के दौरान नहीं देखे गए थे): b8 टर्नओवर ≤ उसके 2020–22 के स्तर का आधा
- **F62** (major, segment 230): “1,000-ब्लॉक के डिब्बे में” and “एक महीने में” obscure the timing precision that makes the stock a bounded estimate rather than an exact value.  
  Proposed fix: उनका स्टॉक सिर्फ़ सीमाओं के भीतर ज्ञात है, क्योंकि पूरी चेन के रिकॉर्ड में केवल यह दर्ज है कि सिक्का किस 1,000-ब्लॉक समूह में बना और किस महीने खर्च हुआ।
- **F63** (critical, segment 231): “समर्थित” replaces the literal machine-readable label “supported”. More importantly, “अधिशेष स्टॉक” means surplus, not the stock remaining after subtraction, and the final clause obscures that a non-positive residual means no finite upper bound, not negative turnover.  
  Proposed fix: तब विश्लेषण स्क्रिप्ट ने H3 के लिए “supported” और द्वितीयक जाँच के लिए “true” लिख दिया। लिखित निर्णय-नियम के अनुसार H3 समर्थित नहीं है और द्वितीयक जाँच का नतीजा तय नहीं है। फ़्रीज़ किए गए रन का आउटपुट बिना बदले रखा गया है; data/p009c_correction.json सुधारे हुए मशीन-पठनीय मान दर्ज करती है और बताती है कि बचा हुआ स्टॉक शून्य या ऋणात्मक हो, तो टर्नओवर की कोई परिमित ऊपरी सीमा नहीं होती; इसका मतलब ऋणात्मक टर्नओवर नहीं है।
- **F64** (critical, segment 232): “100+ BTC का हर” has no named quantity whose denominator it is. The final “जो प्रकाशित नहीं हैं” can also apply to both listed inputs, although only the cohort records are unpublished.  
  Proposed fix: मूल सीमाओं में दिन के अंश गिने जाते हैं, जबकि 100+ BTC समूह की टर्नओवर गणना के हर में दिन के अंत में मौजूद बिटकॉइन की मात्रा ली जाती है। […] ग्रिड पर की गई जाँच फ़्रीज़ किए गए रन का हिस्सा नहीं है। इसमें प्रकाशित दैनिक तालिका और 10,000+ BTC समूह के रिकॉर्ड इस्तेमाल हुए; समूह के रिकॉर्ड प्रकाशित नहीं हैं।
- **F65** (major, segment 234): “1,000-ब्लॉक डिब्बे” and “डिब्बे के भीतर” obscure the mechanism: creation is recorded at the start of a block interval, making some coins appear to have remained in stock longer.  
  Proposed fix: वे रिकॉर्ड हर सिक्के के बनने का समय उसके 1,000-ब्लॉक समूह की शुरुआत पर दर्ज करते हैं। इसलिए उसी समूह के दौरान बने और खर्च हुए सिक्के भी स्टॉक में लगभग एक सप्ताह तक मौजूद दिखाई दे सकते हैं।
- **F66** (major, segment 235): “अनसुलझी” replaces the glossary’s fixed outcome label “तय नहीं”.  
  Proposed fix: <b>द्वितीयक जाँच का नतीजा तय नहीं:</b>
- **F67** (critical, segment 239): “ब्लॉक 979,414 पर जारी हुए बिटकॉइन” can mean issuance in that block alone. The denominator is all bitcoin issued by that block.  
  Proposed fix: T0: दोबारा बनाया गया स्टॉक ब्लॉक 979,414 तक जारी हुए कुल बिटकॉइन के 99.9% और 100% के बीच होना था, और b1–b8 में किसी दिन सिक्कों की संख्या ऋणात्मक नहीं होनी थी; वरना परीक्षण रुक जाता। यह जाँच पार हुई (99.9996%)।
- **F68** (critical, segment 272): “आकार का अंतर … तेज़ी से घटता है” suggests that the physical sizes or amounts converged, and “सबसे ऊँची और सबसे नीची अवधि” does not identify what is compared in the 6-to-11 multiple.  
  Proposed fix: बारह वर्षों को तीन अवधियों में बाँटने पर, आख़िरी अवधि में बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर काफ़ी कम दिखता है। […] ख़ास महीनों से आँकड़ों पर पड़ने वाले असर को ध्यान में रखने पर भी, जिस अवधि में दरों का अनुपात सबसे बड़ा था, उसका अनुपात सबसे छोटे अनुपात वाली अवधि के मुक़ाबले लगभग 6 से 11 गुना रहता है।
- **F69** (major, segment 273): “तेज़ होकर” can refer to transfer speed. The stated annual increase for the smallest coins and decline for the largest are changes in spending frequency.  
  Proposed fix: सबसे छोटे सिक्कों (1,000 से 10,000 sats) के खर्च होने की दर साल में एक बार से कम से बढ़कर लगभग दो बार हो गई। सबसे बड़े सिक्कों (100 BTC या उससे ऊपर) की दर 2014–19 में सालाना 44 बार और 2020–22 में 74 बार थी; बाद में यह घटकर सालाना 17 बार रह गई।
- **F70** (major, segment 274): “निर्माण जाँच” does not identify what is constructed and can read as a check of coin creation. The test concerns transaction construction.  
  Proposed fix: लेनदेन की बनावट की जाँच
- **F71** (critical, segment 289): “ढलान निर्माण के बाद भी बनी रहती है” makes the result sound like persistence after an event. The pre-set result class is that the gradient survives adjustment for transaction construction.  
  Proposed fix: पहले से तय परिणाम-वर्ग: <b>लेनदेन की बनावट के लिए समायोजन के बाद भी आकार के साथ खर्च के समय की आयु का संबंध बना रहता है</b>।
- **F72** (critical, segment 291): “मतलब यह नहीं कि” can negate a change in holders’ habits rather than leave it open. “अपने वॉलेट” narrows the alternative to management of the operators’ own wallets.  
  Proposed fix: अंतर घटने से यह ज़रूरी नहीं कि धारकों की आदतें बदली हों। यह भी संभव है कि कुछ बड़े संचालकों ने वॉलेट सँभालने का तरीक़ा बदला हो और अंतर इसलिए घटा हो।
- **F73** (major, segment 292): “राशियों को तय बिटकॉइन बैंड के आर-पार खिसकाते हैं” can suggest that price changes move existing coins between bands. They change which fixed bitcoin band corresponds to a given dollar amount.  
  Proposed fix: और कीमत में ऐसे बदलाव, जिनसे किसी दी गई डॉलर राशि के बराबर बिटकॉइन की मात्रा दूसरे तय बैंड में आ जाती है
- **F74** (critical, segment 293): “मध्यम आकार … धीमे हुए” and “शीर्ष आकार” attach the result to the sizes themselves, and “इनमें से किसने क्या किया” suggests actors were identified but their roles remain unclear. The comparison identifies neither when the change happened nor who spent or held bitcoin.  
  Proposed fix: हमारे हिसाब से कुछ बात साफ़ होती है: मध्यम आकार के सिक्कों में अधिक बिटकॉइन मौजूद था, जो उनकी दर में गिरावट का बड़ा हिस्सा समझाता है। सबसे बड़े आकारों की दर मुख्यतः इसलिए घटी कि उनसे कम बिटकॉइन खर्च हुआ। यह दो वर्षों की तुलना है, इसलिए इससे पता नहीं चलता कि बदलाव कब हुआ या बिटकॉइन किसने खर्च किया या रखा। यह सवाल अब भी खुला है कि बदलाव अलग-अलग धारकों के व्यवहार को दर्शाता है या नहीं।
- **F75** (major, segment 298): “निर्माण जाँच” does not say that the check adjusts for how transactions are built; this matters in a table distinguishing an age test from an untested turnover explanation.  
  Proposed fix: खर्च के समय की आयु के लिए परखा गया (लेनदेन की बनावट की जाँच): आयु का अनुपात 13.9 गुना से घटकर 4.78 गुना रह जाता है, लेकिन अंतर बना रहता है।
- **F76** (major, segment 300): “अपने वॉलेट” adds ownership that the English does not claim. The operators may manage wallets without owning them.  
  Proposed fix: कुछ बड़े संचालकों का वॉलेट सँभालने का तरीक़ा बदलना
- **F77** (major, segment 302): “सबसे बड़े सिक्कों का खर्च” can imply expenditure by the coins. The table refers to bitcoin spent from that group.  
  Proposed fix: सबसे बड़े सिक्कों से खर्च हुई बिटकॉइन की मात्रा
- **F78** (major, segment 305): “सबसे छोटे सिक्कों का खर्च” can imply expenditure by the coins rather than movements of bitcoin from that group.  
  Proposed fix: सबसे छोटे सिक्कों से खर्च हुई बिटकॉइन की मात्रा
- **F79** (major, segment 309): “राशियों को … खिसकाना” can suggest that price changes reassign existing coins. The alternative concerns the bitcoin equivalent of a dollar amount falling into a different fixed band.  
  Proposed fix: कीमत में बदलाव, जिससे किसी दी गई डॉलर राशि के बराबर बिटकॉइन की मात्रा दूसरे तय बैंड में आ जाती है
- **F80** (critical, segment 316): “आकार का अंतर” can mean the size difference itself narrowed, and “यह भी सीमित करता है” says the study limits what happened rather than placing a bound on the largest coins’ contribution.  
  Proposed fix: यह अध्ययन उन वर्षों के लिए ऐसा माप देता है। यह दिखाता है कि 2023–25 में बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर काफ़ी घटा। यह इस बात की सीमा भी बताता है कि 2020–22 की सबसे ऊँची दर में सबसे बड़े सिक्कों की कितनी भूमिका हो सकती थी।
- **F81** (major, segment 317): “चेन पर कच्चा खर्च” reads as raw expenditure, and “स्व-मंथन” does not convey an operator moving bitcoin internally. This obscures the cited distinction between movements and economic transfers.  
  Proposed fix: चेन पर दर्ज खर्च के असमायोजित आँकड़ों में संचालकों की आंतरिक आवाजाही भी शामिल होती है: <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> का अनुमान है कि अकेले चेंज आउटपुट की वजह से ट्रांसफ़र का दर्ज मूल्य वास्तविक मूल्य का पाँच से दस गुना दिख सकता है। वह लगभग एक घंटे के भीतर दोबारा भेजे गए सिक्कों को उसी संचालक की आंतरिक आवाजाही मानता है।
- **F82** (major, segment 318): “एक मज़बूत आकार का अंतर” sounds like a large difference in coin sizes, rather than a recurring difference in spending rates by size.  
  Proposed fix: बड़े और छोटे सिक्कों के खर्च होने की दरों में साल-दर-साल बड़ा अंतर
- **F83** (critical, segment 319): “सबसे सरल एक-सिक्का भेजे गए लेनदेन” can mean that one coin was sent to a recipient. The 0.78 estimate is for the simplest transfers spending one input coin; output count is a separate matter.  
  Proposed fix: 2023–25 में, सिर्फ़ उन सबसे सरल लेनदेनों को देखने पर जिनमें एक ही सिक्का इनपुट के रूप में खर्च हुआ, छोटे सिक्के खर्च होते समय अब ज़्यादा पुराने नहीं थे (एक अनुमान: 0.78)।
- **F84** (major, segment 320): The standalone title “बड़े सिक्के…” leaves out Bitcoin, making the finding sound as though it may concern ordinary coins.  
  Proposed fix: बिटकॉइन के बड़े सिक्के 12 में से 8 वर्षों में सबसे ज़्यादा बार खर्च हुए
- **F85** (major, segment 321): “हर सिक्का-आकार रखे गए प्रति बिटकॉइन” obscures the denominator and makes it sound as though a size itself is spent.  
  Proposed fix: 2014 से 2025 तक हर आकार के सिक्कों के खर्च होने की सालाना दर, उनमें मौजूद प्रति बिटकॉइन के हिसाब से; गहरा रंग यानी अधिक बार खर्च होना
- **F86** (major, segment 322): “हीटमैप … रखे गए प्रति बिटकॉइन … सिक्के सबसे गहरे थे” is opaque on its own. It is the cells that are darker, and the color encodes frequency per bitcoin in the group.  
  Proposed fix: रंगों वाला चार्ट: 2014 से 2025 तक हर वर्ष और 2026 के अब तक के आँकड़ों की एक-एक पंक्ति है; हर स्तंभ बिटकॉइन के सिक्कों का एक आकार दिखाता है। गहरा रंग बताता है कि उस समूह में मौजूद प्रति बिटकॉइन के हिसाब से सिक्के अधिक बार खर्च हुए। सबसे बड़े सिक्कों (100 बिटकॉइन या उससे बड़े) के खाने ज़्यादातर वर्षों में सबसे गहरे थे; उनकी सबसे ऊँची दर 2022 में सालाना 106.8 बार थी।
- **F87** (major, segment 331): “पूरे वर्ष के हिसाब से बढ़ाया गया” leaves it unclear whether the observation period or the rate was extended.  
  Proposed fix: *2026 में 8 दिसंबर तक के आँकड़ों से निकाली गई सालाना दर।
- **F88** (major, segment 332): “रखे गए प्रति बिटकॉइन” obscures the unit, and “सिक्के … सबसे गहरे थे” gives a property of the chart cells to the coins.  
  Proposed fix: रंगों वाला चार्ट: 2014 से 2025 तक हर वर्ष और 2026 के अब तक के आँकड़ों की एक-एक पंक्ति है; हर स्तंभ बिटकॉइन के सिक्कों का एक आकार दिखाता है। गहरा रंग बताता है कि उस समूह में मौजूद प्रति बिटकॉइन के हिसाब से सिक्के अधिक बार खर्च हुए। सबसे बड़े सिक्कों (100 बिटकॉइन या उससे बड़े) के खाने ज़्यादातर वर्षों में सबसे गहरे थे; उनकी सबसे ऊँची दर 2022 में सालाना 106.8 बार थी।
- **F89** (major, segment 341): “बढ़ाया गया” does not identify the rate as the scaled quantity and can imply that observations extend past December 8.  
  Proposed fix: *2026 में 8 दिसंबर तक के आँकड़ों से निकाली गई सालाना दर।
- **F90** (major, segment 342): “हर एक गहरा क़दम लगभग उतना ही गुना तेज़ी” does not convey the color scale’s multiplier and can refer to transfer speed. “पंक्ति … बढ़ाई गई” also leaves what was annualized unclear.  
  Proposed fix: रंग की हर अगली गहरी छटा दिखाती है कि खर्च होने की दर लगभग उसी गुणक से बढ़ी है। 2026 की पंक्ति में सालाना दर 8 दिसंबर तक के आँकड़ों से निकाली गई है।
- **F91** (major, segment 358): “Coin Metrics और अन्य एक्सचेंजों और कस्टोडियनों के वॉलेट में करते हैं” can be parsed as putting Coin Metrics among the exchanges or making exchanges and custodians the other authors. They are whose wallets are described.  
  Proposed fix: बहुत बड़े सिक्कों का तेज़ी से आगे भेजा जाना एक्सचेंजों और कस्टोडियनों के वॉलेट में होने वाली उस आंतरिक आवाजाही जैसा हो सकता है जिसका वर्णन <a href="https://fs.hubspotusercontent00.net/hubfs/5264302/Coin%20Metrics%20-%20On-Chain%20Volume.pdf">Coin Metrics</a> और अन्य लेखकों ने किया है।
- **F92** (major, segment 359): “बड़े सिक्कों से हुए खर्च” can sound like purchases. The standalone chart title concerns the amount of bitcoin spent from each group.  
  Proposed fix: 2020–22 में बड़े बिटकॉइन सिक्कों से खर्च हुई बिटकॉइन राशि का आधे से ज़्यादा हिस्सा सबसे बड़े सिक्कों से आया
- **F93** (critical, segment 360): “सिक्कों की गिनती से” turns the plotted share of spent bitcoin into a share measured by the number of coins. “Not people” limits the interpretation; it does not define the unit as coin count.  
  Proposed fix: बड़े सिक्कों से खर्च हुई कुल बिटकॉइन राशि में सबसे बड़े सिक्कों से आई राशि का हिस्सा; माप सिक्कों की आवाजाही का है, लोगों का नहीं
- **F94** (major, segment 361): “बड़े सिक्कों के कुल खर्च” can read as expenditure by the coins, and “ये सिक्के हैं” does not explain that the columns are shares of the amount of bitcoin spent.  
  Proposed fix: तीन स्तंभ तीन अवधियों की तुलना करते हैं। 2020–22 में बड़े बिटकॉइन सिक्कों से खर्च हुई कुल बिटकॉइन राशि का आधे से ज़्यादा हिस्सा सबसे बड़े सिक्कों से आया; बाकी दो अवधियों में यह हिस्सा कहीं कम था। माप सिक्कों की आवाजाही का है, लोगों का नहीं।
- **F95** (major, segment 366): “कुल खर्च … ये सिक्के हैं” does not make the plotted measure clear: it is a share of bitcoin spent, not a count of coins or people.  
  Proposed fix: तीन स्तंभ तीन अवधियों की तुलना करते हैं। 2020–22 में बड़े बिटकॉइन सिक्कों से खर्च हुई कुल बिटकॉइन राशि का आधे से ज़्यादा हिस्सा सबसे बड़े सिक्कों से आया; बाकी दो अवधियों में यह हिस्सा कहीं कम था। माप सिक्कों की आवाजाही का है, लोगों का नहीं।
- **F96** (major, segment 374): “100+ BTC सिक्कों के खर्च” makes the coins sound like spenders and leaves the quantity underlying the share unclear.  
  Proposed fix: 100+ BTC वाले सिक्कों से खर्च हुई कुल बिटकॉइन राशि में 10,000+ BTC वाले सिक्कों से आई राशि का हिस्सा
- **F97** (major, segment 380): “सिक्के … अपनी मौजूद मात्रा को पक्का करना कठिन बना देते हैं” obscures what cannot be determined, and “इन सिक्कों ने खर्च का … हिस्सा उठाया” makes the coins act as spenders.  
  Proposed fix: जब बिटकॉइन कुछ ही घंटों में फिर खर्च हो जाता है, तो सप्ताह और महीने के स्तर पर तारीख़ दर्ज करने वाले रिकॉर्ड से यह तय करना मुश्किल होता है कि इन सिक्कों में कितनी मात्रा मौजूद थी। इसलिए खर्च हुए बिटकॉइन की आधे से ज़्यादा मात्रा इन सिक्कों से आई, लेकिन डेटा यह स्थापित नहीं कर सकता कि उस अवधि की खर्च दर का कम से कम आधा हिस्सा उन्हीं से समझाया जा सकता है।
- **F98** (critical, segment 382): “सिक्कों के आकार एक-दूसरे के क़रीब आए” attributes the convergence to sizes themselves, not to the spending rates of different size groups.  
  Proposed fix: 2022 के बाद अलग-अलग आकार के सिक्कों के खर्च होने की दरें एक-दूसरे के क़रीब आईं, और बदलाव सिर्फ़ सबसे बड़े सिक्कों तक सीमित नहीं था।
- **F99** (major, segment 384): “हर सिक्का-आकार रखे गए प्रति बिटकॉइन साल में कितनी बार खर्च हुआ” obscures the unit and suggests that a size is itself spent.  
  Proposed fix: तीन अवधियों में हर आकार के बिटकॉइन सिक्कों के खर्च होने की सालाना दर, उस समूह में मौजूद प्रति बिटकॉइन के हिसाब से
- **F100** (major, segment 385): “स्लोप चार्ट” adds an opaque transliteration to standalone alt text, while “रखे गए प्रति बिटकॉइन” obscures the denominator for the listed rates.  
  Proposed fix: रेखाओं वाला चार्ट तीन अवधियों के लिए बिटकॉइन के हर आकार के सिक्कों की सालाना खर्च दर दिखाता है, उस समूह में मौजूद प्रति बिटकॉइन के हिसाब से। 100 बिटकॉइन या उससे बड़े सिक्के: 43.7, 74.4, 16.8। सबसे छोटे सिक्के: 0.66, 0.65, 1.95। 2023–25 में दरें एक-दूसरे के क़रीब आईं।
- **F101** (major, segment 395): “स्लोप चार्ट” and “रखे गए प्रति बिटकॉइन” do not independently tell a Hindi reader what the lines and figures represent.  
  Proposed fix: रेखाओं वाला चार्ट तीन अवधियों के लिए बिटकॉइन के हर आकार के सिक्कों की सालाना खर्च दर दिखाता है, उस समूह में मौजूद प्रति बिटकॉइन के हिसाब से। 100 बिटकॉइन या उससे बड़े सिक्के: 43.7, 74.4, 16.8। सबसे छोटे सिक्के: 0.66, 0.65, 1.95। 2023–25 में दरें एक-दूसरे के क़रीब आईं।
- **F102** (major, segment 405): “आकार … बर्ताव करते हैं” does not say what converges, and “हर क़दम गुणा करता है” does not explain how to read equal distances on the scale.  
  Proposed fix: रेखाओं के क़रीब आने का मतलब है कि अलग-अलग आकार के सिक्कों के खर्च होने की दरें क़रीब आईं। पैमाने पर बराबर दूरी दर में बराबर जोड़ नहीं, बल्कि समान गुणक से बदलाव दिखाती है।
- **F103** (major, segment 418): “बीच के आकार … पुराने थे” gives an age to the size categories themselves. The 39–45 and 10–25 day figures are ages of coins at spending.  
  Proposed fix: सिक्के खर्च होते समय अधिक पुराने भी थे: मध्यम आकार के सिक्के 2023–25 में खर्च होते समय औसतन 39 से 45 दिन पुराने थे, जबकि 2014–19 में 10 से 25 दिन।
- **F104** (critical, segment 420): “किसी छोटे उछाल” can mean a small-magnitude increase. The stated limitation is that the check cannot rule out a short-lived burst, whatever its magnitude.  
  Proposed fix: यह जाँच सिर्फ़ एक बैंड की दर पर लागू होती है, सभी आकारों के पूरे पैटर्न पर नहीं। इससे साल के भीतर थोड़े समय के लिए आए किसी उछाल की संभावना भी खारिज नहीं होती।
- **F105** (critical, segment 422): “आकार का अंतर घटा” and “आकार … क़रीब हैं” can both be read as changes in coin size. “हर क़दम गुणा करता है” does not explain the multiplicative chart scale.  
  Proposed fix: <b>2022 के बाद अलग-अलग आकार के सिक्कों के खर्च होने की दरों का अंतर घटा।</b> हर पंक्ति एक आकार-समूह और हर बिंदु एक अवधि में उस समूह के सिक्कों के खर्च होने की दर दिखाता है। एक पंक्ति में दूर-दूर बिंदुओं का मतलब है कि उस समूह की दर काफ़ी बदली। पैमाने पर बराबर दूरी दर में लगभग समान गुणक से बदलाव दिखाती है: 1, 3, 10, 30, 100। 2023–25 में (गहरे बिंदु) अलग-अलग आकारों की दरें पहले से कहीं ज़्यादा क़रीब थीं।
- **F106** (critical, segment 423): “छोटे उछाल” can mean low-magnitude bursts, but the limitation is about bursts of short duration. The hollow dot also represents an annualized rate, not a year that was “बढ़ाया गया”.  
  Proposed fix: खाली गोला 2026 में 8 दिसंबर तक के आँकड़ों से निकाली गई सालाना दर दिखाता है। परीक्षण तय करते समय हमने ये आँकड़े नहीं देखे थे। […] इस जाँच ने यह नहीं परखा कि दर 2023–25 की दर के बराबर थी या साल में थोड़े समय के लिए कोई उछाल आया था।
- **F107** (major, segment 425): “जो विश्लेषण एक स्थिर संबंध मानता है, वह भ्रामक नतीजे देता” mixes an indicative premise with a conditional ending. The English makes the misleading result conditional on assuming a fixed relationship.  
  Proposed fix: अगर कोई विश्लेषण यह मानकर किया जाता कि यह संबंध स्थिर है, तो उसके नतीजे भ्रामक होते।
- **F108** (major, segment 426): “उसे बचाया जा रहा है” can mean the coin is being rescued, and “इनमें से कौन-सा” can mean which coin it is. The limitation is that the record cannot distinguish what was kept as savings from what was used for spending.  
  Proposed fix: इसके पीछे किसी भी मुद्रा से जुड़ा एक सवाल है: क्या सिक्के के आकार से पता चलता है कि उसे बचत के लिए रखा गया है या खर्च किया जा रहा है? […] बिटकॉइन का रिकॉर्ड किसी सिक्के के मामले में यह फ़र्क नहीं बता सकता, और आकार और खर्च होने की दर का संबंध समय के साथ बदला है।
- **F109** (major, segment 428): “आकार के अंतर” suggests one statistic for the difference in sizes themselves. What was first summarized as one figure and later found to vary was the spending-rate gap by size.  
  Proposed fix: हमने पहले 2014 से 2025 के लिए बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर एक ही आँकड़े में बताया था। अलग-अलग अवधियों को देखने पर पता चला कि दरों का यह अंतर भी बदला: 2023 से पहले यह बहुत बड़ा था और उसके बाद काफ़ी छोटा रहा।
- **F110** (critical, segment 429): “हर सिक्का-आकार … खर्च होता है” makes a size the object being spent, “आकार का अंतर” misidentifies what narrowed, and “सीमित करता है” suggests the study itself limits the contribution rather than estimating a bound.  
  Proposed fix: <b>यह अध्ययन क्या जोड़ता है:</b> जिन कामों की हमने समीक्षा की, उनमें हमें 2014 से 2025 तक ऐसा माप नहीं मिला जो बताए कि हर आकार के सिक्के उनमें मौजूद बिटकॉइन की मात्रा के अनुपात में कितनी बार खर्च हुए। यह अध्ययन उन वर्षों के लिए ऐसा माप देता है। यह दिखाता है कि 2023–25 में बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर काफ़ी घटा। यह इस बात की सीमा भी बताता है कि 2020–22 की सबसे ऊँची दर में सबसे बड़े सिक्कों की कितनी भूमिका हो सकती थी।
- **F111** (major, segment 438): “डेटा ब्लॉकचेन से पढ़ा गया” is a statement about where the data came from, not a label for the extraction date. The English “on” introduces that date.  
  Proposed fix: ब्लॉकचेन से डेटा पढ़ने की तारीख़
- **F112** (critical, segment 461): “ढलान निर्माण के बाद भी बनी रहती है” changes the reported result into persistence after construction, rather than persistence after adjusting for transaction construction.  
  Proposed fix: पूर्ण (12 दिसंबर 2026): लेनदेन की बनावट के लिए समायोजन के बाद भी आकार के साथ खर्च के समय की आयु का संबंध बना रहा
- **F113** (critical, segment 470): “न कोई पुष्टिकारक परिणाम का विकल्प” obscures the disclosure that the correction is not a replacement confirmatory result. It is a separate correction, not new confirmation.  
  Proposed fix: अवधि-परीक्षण के मशीन-पठनीय आउटपुट का सुधार रिकॉर्ड (data/p009c_correction.json): यह एक अलग फ़ाइल है, न परीक्षण का दोबारा चलाया जाना और न मूल परिणाम की जगह लेने वाला कोई नया पुष्टि परिणाम। इसे बिना बदलाव प्रकाशित किए गए मूल फ़्रीज़ आउटपुट (data/p009c_results.json) के साथ रखा गया है। H3 का नतीजा लिखित निर्णय-नियम से तय होता है।
- **F114** (major, segment 471): “द्वितीयक जाँच अनसुलझी” departs from the glossary’s fixed result label and can suggest the check itself was unfinished, rather than that its outcome was unresolved.  
  Proposed fix: पूर्ण (12 दिसंबर 2026, रन के बाद): H3 समर्थित नहीं; द्वितीयक जाँच का नतीजा तय नहीं
- **F115** (major, segment 472): “तकनीकी-कलाकृति समीक्षा” is a literal rendering that suggests a work of art instead of the technical materials being reviewed.  
  Proposed fix: तकनीकी सामग्रियों की समीक्षा, AI रेड टीम, संस्करण 1.0 की विधियों की बाहरी AI समीक्षा (AI समीक्षा, सहकर्मी समीक्षा नहीं)
- **F116** (major, segment 473): “हर निष्कर्ष का जवाब” can refer to the study’s own conclusions. Here “finding” means a point raised by the outside AI review.  
  Proposed fix: पूर्ण (10–11 दिसंबर 2026); इस संस्करण की बाहरी AI समीक्षा (12 दिसंबर 2026), और समीक्षा के हर बिंदु का जवाब दिया गया

## Could not verify

- The exact Hindi headings or titles on linked pages not included in the segments.
- Whether the rendered charts already supply subject labels, units, or period labels outside the provided text, and whether corrected wording would fit the artwork.

## Minimal-diff review, 2026-12-28

Segments [98] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segment 98 is faithful enough to publish as a labelled translation.

None.

## Minimal-diff review, 2026-12-28

Segments [1, 2, 3, 4, 5, 11, 14, 15, 16, 23, 26, 29, 42, 43, 59, 60, 67, 69, 73, 77, 100, 101, 103, 106, 108, 123, 126, 128, 145, 221, 227, 231, 235, 239, 244, 272, 291, 293, 300, 316, 317, 319, 322, 332, 342, 353, 383, 420, 425, 426, 429, 463, 465, 470, 471, 472, 475] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.09.

Only after the fixes below. Several changed segments blur the distinction between coin movement and expenditure, or between a rate and an amount. The corrections also need to preserve the exact comparisons, the scope of the turnover bounds, and the literal value written by the analysis script.

- **F117** (critical, segment 1): “ज़्यादा खर्च हुए, अब कम” can be read as saying that more bitcoin was spent and that spending has now fallen. The finding concerns how often large coins were spent relative to small ones, and the narrowing of that gap.  
  Proposed fix: 2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन हाल के वर्षों में यह अंतर घटा
- **F118** (major, segment 2): In the standalone description, “बड़े बिटकॉइन सिक्के” and “खर्च होते हैं” can suggest denominations of currency used for purchases. The description needs to distinguish separate pieces of bitcoin from ordinary coins and recorded movement from payment.  
  Proposed fix: क्या बिटकॉइन के बड़े सिक्के (बिटकॉइन के अलग-अलग हिस्से) छोटे सिक्कों से ज़्यादा बार खर्च होते हैं (यानी बिटकॉइन के लेनदेन रिकॉर्ड में आगे भेजे जाते हैं, ज़रूरी नहीं कि भुगतान के लिए)? 2014 से 2025 तक, हाँ। लेकिन हमारे अनुमान में बड़े और छोटे सिक्कों की दरों का अनुपात 2014–19 में 54 गुना से घटकर 2023–25 में 6.5 गुना रह गया।
- **F119** (critical, segment 4): “ज़्यादा खर्च हुए, पर हाल में उतना नहीं” leaves it unclear whether the amount spent or the frequency of spending was higher, and whether the remaining comparison is with small coins or with earlier years.  
  Proposed fix: 2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन हाल के वर्षों में यह अंतर घटा
- **F120** (critical, segment 11): “बराबर मात्रा के बिटकॉइन पर” obscures what is held equal: the amount of bitcoin used to compare the two groups' spending rates, not the size of individual coins.  
  Proposed fix: <b>हाल में अंतर घटा है, लेकिन बारह वर्षों की तुलना में, बिटकॉइन की बराबर मात्रा के हिसाब से, बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए।</b>
- **F121** (major, segment 14): “सिक्का वह बिटकॉइन है जो अभी खर्च नहीं हुआ” does not identify a coin as one separate piece of unspent bitcoin. It also leaves “खर्च” open to the ordinary reading of paying for something.  
  Proposed fix: सिक्का बिटकॉइन का एक अलग हिस्सा है जो अभी खर्च नहीं हुआ है। यहाँ ‘खर्च होना’ बिटकॉइन के लेनदेन रिकॉर्ड में आगे भेजा जाना है, ज़रूरी नहीं कि किसी को भुगतान हुआ हो।
- **F122** (critical, segment 14): “बराबर मात्रा के बिटकॉइन पर … 39 गुना ज़्यादा बार” obscures the normalization and can be read as 39 times more rather than 39 times as often.  
  Proposed fix: बिटकॉइन की बराबर मात्रा के हिसाब से, सबसे बड़े सिक्कों के खर्च होने की दर जाँचे गए सबसे छोटे सिक्कों की दर की 39 गुनी थी।
- **F123** (critical, segment 15): “54 गुना ज़्यादा बार” can be read as an excess over the small-coin rate. The figures are ratios of the two rates.  
  Proposed fix: अनुमान के मुताबिक, बड़े सिक्कों के खर्च होने की दर छोटे सिक्कों की दर की 2014–19 में 54 गुनी और 2023–25 में 6.5 गुनी थी।
- **F124** (critical, segment 16): “ज़्यादा शांत” introduces an unspecified comparison, and “वे बराबर मात्रा के बिटकॉइन पर साल में लगभग 18 बार खर्च हुए” can sound like repeated spending of individual coins rather than an annual rate relative to the amount held.  
  Proposed fix: 2026 में भी बड़े सिक्कों के खर्च होने की दर कम रही। 8 दिसंबर तक के आँकड़ों में, रखी गई बिटकॉइन की मात्रा के अनुपात में, यह दर साल में लगभग 18 बार थी, जो 2023–25 की दर के करीब थी।
- **F125** (major, segment 26): “सिक्कों का खर्च” suggests an expenditure amount, and “फ़िट किया गया अंतर” leaves a standalone reader without a plain explanation of what the bars compare.  
  Proposed fix: बिटकॉइन के सिक्कों के खर्च होने की दर, आकार के अनुसार: दो पट्टियाँ दिखाती हैं कि सभी आठ आकारों के आँकड़ों से लगाए गए अनुमान में सबसे बड़े सिक्कों की दर सबसे छोटे सिक्कों की दर की कितनी गुनी थी—2014–19 में लगभग 54 गुनी और 2023–25 में 6.5 गुनी। 2020–22 का नतीजा इस पर निर्भर करता है कि अंतर कैसे मापा जाए।
- **F126** (major, segment 29): “सिक्कों का खर्च” suggests an expenditure amount, and “फ़िट किया गया अंतर” leaves a standalone reader without a plain explanation of what the bars compare.  
  Proposed fix: बिटकॉइन के सिक्कों के खर्च होने की दर, आकार के अनुसार: दो पट्टियाँ दिखाती हैं कि सभी आठ आकारों के आँकड़ों से लगाए गए अनुमान में सबसे बड़े सिक्कों की दर सबसे छोटे सिक्कों की दर की कितनी गुनी थी—2014–19 में लगभग 54 गुनी और 2023–25 में 6.5 गुनी। 2020–22 का नतीजा इस पर निर्भर करता है कि अंतर कैसे मापा जाए।
- **F127** (major, segment 42): “बहुत अलग-अलग गुना ज़्यादा बार” is hard to parse. What varied substantially across periods was the gap between the two groups' rates.  
  Proposed fix: हर अवधि में सबसे बड़े सिक्के सबसे छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन दोनों की दरों का अंतर एक अवधि से दूसरी अवधि में बहुत अलग था।
- **F128** (major, segment 43): The standalone line says “बड़े सिक्के” without naming Bitcoin. It can be read as a comparison of ordinary coins or as a comparison of raw counts over periods of different lengths.  
  Proposed fix: 2026 में 8 दिसंबर तक बिटकॉइन के बड़े सिक्कों के खर्च होने की दर 2020–22 की दर से कम रही
- **F129** (critical, segment 60): “हर आकार के बदलाव” can suggest that coin sizes themselves changed. “बदलाव की तारीख़ तय नहीं करता” suggests the breakdown does not assign a date, rather than that the two-year comparison cannot show when the change happened.  
  Proposed fix: हर आकार बैंड में 2016 और 2025 के बीच आए बदलाव का सरल ब्योरा <a href="#alternatives">विधि और पूरे परिणाम</a> में है। उसमें खर्च हुए और रखे गए बिटकॉइन की मात्राएँ अलग-अलग दिखाई गई हैं। यह ब्योरा दो वर्षों की तुलना करता है, इसलिए इससे पता नहीं चलता कि बदलाव कब हुआ, बिटकॉइन किसने खर्च किया या वह किसके पास रहा। इसलिए एक सवाल अब भी तय नहीं है: क्या यह बदलाव अलग-अलग धारकों के व्यवहार को दर्शाता है?
- **F130** (major, segment 73): “सिक्कों में रखी मात्रा” does not identify the quantity that grew. The question is about the amount of bitcoin in that size range, not the number of coins.  
  Proposed fix: 0.001 से 1 BTC के सिक्कों में मौजूद बिटकॉइन की मात्रा 2016 और 2025 के बीच इतनी क्यों बढ़ी?
- **F131** (critical, segment 103): “2026 में 8 दिसंबर तक अलग रखा गया” can mean that the data were set aside until December 8. December 8 is the end of the period covered by the held-out data.  
  Proposed fix: P009c (अवधियाँ: 2014–19, 2020–22, 2023–25; 2026 के 8 दिसंबर तक के आँकड़े अलग रखे गए थे):
- **F132** (critical, segment 103): “स्टॉक की ऊपरी सीमा कोई सीमित हद नहीं देती” leaves out what has no finite upper bound. It is the resulting turnover, not the stock itself.  
  Proposed fix: स्टॉक की ऊपरी सीमा से टर्नओवर की कोई परिमित ऊपरी सीमा नहीं निकलती
- **F133** (critical, segment 103): “उसी दिन की आवाजाही” can mean all movement on the day in question. “Same-day churn” refers to coins being spent again within the same day.  
  Proposed fix: रखी गई मात्रा के लिए हर दिन के अंत का कुल लिया जाता है। इसलिए एक ही दिन के भीतर सिक्कों को दोबारा खर्च करने से टर्नओवर बढ़ता है, और लंबे समय से न खर्च हुए सिक्कों से यह घटता है।
- **F134** (critical, segment 108): “2026 में 8 दिसंबर तक अलग रखा गया” can be read as saying when the holdout ended, rather than which observations were held out.  
  Proposed fix: 1,000 sats या उससे ऊपर के आकार बैंड पर 2014–2025 के आँकड़ों से परीक्षण; 2026 के 8 दिसंबर तक के आँकड़े अलग रखे गए थे
- **F135** (critical, segment 123): “100+ BTC के खर्च हुए मूल्य” makes 100+ BTC sound like a total spent amount rather than a size band. “यह उस स्तर की सीमा है” also changes a bound on the reduction in the 2020–22 level into a bound on the level itself.  
  Proposed fix: <span class="fmeta"><a href="#finding-F8">निष्कर्ष 10</a> · अवलोकन · <b>समर्थित</b></span><br>2020–22 में 100+ BTC वाले आकार बैंड से जितना बिटकॉइन खर्च हुआ, उसका 54% उन सिक्कों से आया जिनमें बनते समय 10,000 BTC या उससे अधिक थे (सिक्का-भारित औसत आयु 0.7 दिन)। उन्हें हटाने पर इस बैंड के टर्नओवर का 2020–22 का स्तर अधिकतम 47% घटता है। यह उस स्तर में गिरावट की सीमा है, न कि 2014–19 की तुलना में हुई वृद्धि में उन सिक्कों के योगदान की सीमा। दैनिक ग्रिड की जाँच में 47.2% मिला। यह 50% की सीमा से नीचे है, और आँकड़ों से कटौती की कोई निचली सीमा तय नहीं हुई (H3 समर्थित नहीं)।
- **F136** (major, segment 126): “अलग-अलग लोगों के बीच पैसे का हाथ बदलना” is a literal rendering that obscures the key distinction: the measure does not show money passing from one person to another.  
  Proposed fix: यह सिक्कों की आवाजाही का माप है, इस बात का नहीं कि पैसा एक व्यक्ति से दूसरे व्यक्ति के पास गया।
- **F137** (critical, segment 145): “पूरी अवधि में आठों बैंड आकार के क्रम में कतार में रहे” can imply the ordering held throughout the period, rather than that it appeared when the whole period was analyzed together. “लगभग 39 गुना ज़्यादा बार” also leaves the ratio open to an excess reading.  
  Proposed fix: पूरी अवधि को एक साथ देखने पर, आठों आकार बैंड के खर्च होने की दर उनके आकार के क्रम में बढ़ी। सबसे बड़े बैंड की दर सबसे छोटे बैंड की दर की लगभग 39 गुनी थी।
- **F138** (major, segment 145): “बड़े सिक्के शांत रहने वाले होते” does not plainly convey the prediction that large coins would be spent less often, or what the analysis found instead.  
  Proposed fix: नकद के उदाहरण से लगता है कि बड़े सिक्के छोटे सिक्कों से कम बार खर्च होते। इस माप में ऐसा नहीं दिखा।
- **F139** (critical, segment 221): “अवधियों के बीच ≥ 2 गुना भिन्न है” can be read as a general pairwise comparison. The threshold applies to the lower 95% bound for the maximum period ratio divided by the minimum period ratio.  
  Proposed fix: H2 अवधि पर निर्भरता: सबसे बड़े और सबसे छोटे आकार बैंड की दरों का फ़िट से निकला अनुपात (b1–b8 में ln टर्नओवर की ढलान को 7 से गुणा करके उसका exp); अवधियों में इस अनुपात के अधिकतम ÷ न्यूनतम का 95% निचला सीमा-मान ≥ 2 है।
- **F140** (major, segment 231): “समर्थित” translates a literal value written by the analysis script, while “true” is correctly left unchanged. Both machine-readable values must be quoted as written.  
  Proposed fix: तब विश्लेषण स्क्रिप्ट ने H3 के लिए "supported" और द्वितीयक जाँच के लिए "true" लिख दिया।
- **F141** (critical, segment 231): “कोई सीमित ऊपरी टर्नओवर नहीं दर्शाता” sounds like a failure to report a turnover value. The correction says that there is no finite upper bound on turnover in this case.  
  Proposed fix: data/p009c_correction.json सुधारे हुए मशीन-पठनीय मान दर्ज करती है और बताती है कि शेष स्टॉक शून्य या ऋणात्मक होने पर टर्नओवर की कोई परिमित ऊपरी सीमा नहीं होती; इसका मतलब ऋणात्मक टर्नओवर नहीं है।
- **F142** (critical, segment 239): “कोई p-मान नहीं बताया गया है” says only that no p-value was reported. The English explicitly makes no p-value claim and treats ρ as descriptive.  
  Proposed fix: आठ बैंड के साथ ρ केवल वर्णनात्मक है; किसी p-मान का दावा नहीं किया गया है।
- **F143** (critical, segment 272): “आकार का अंतर” can mean a difference in coin sizes, and “2023–25 कहीं छोटा है” and “सबसे ऊँची और सबसे नीची अवधि” describe the periods rather than the estimated rate ratios. The 6-to-11 figure compares the highest period ratio with the lowest.  
  Proposed fix: बारह वर्षों को तीन अवधियों में बाँटने पर, बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर आख़िरी अवधि में काफ़ी घटा। सभी आठ आकारों के आँकड़ों पर एक ही रेखा बैठाकर लगाए गए अनुमान के मुताबिक, रखी गई बिटकॉइन की मात्रा के अनुपात में, सबसे बड़े सिक्कों के खर्च होने की दर सबसे छोटे सिक्कों की दर की 2014–19 में लगभग 54 गुनी, 2020–22 में 38 गुनी और 2023–25 में 6.5 गुनी थी। केवल सबसे छोटे और सबसे बड़े बैंड की तुलना करने पर ये अनुपात लगभग 66, 115 और 9 गुना थे। इससे पहली दो अवधियों का क्रम उलट जाता है, लेकिन दोनों तरीक़ों में 2023–25 का अनुपात काफ़ी कम है। एक रेखा से निकले अनुमानों पर अलग-अलग महीनों का असर ध्यान में रखने पर भी, सबसे ऊँचा अवधि-अनुपात सबसे कम अवधि-अनुपात का लगभग 6 से 11 गुना रहता है। यह पहले से तय 2 गुने की सार्थक सीमा से काफ़ी ऊपर है।
- **F144** (critical, segment 293): “मध्यम आकार … धीमे हुए” makes the sizes themselves slow down, and “कम खर्च हुआ” leaves the measured quantity unstated. The breakdown distinguishes a larger stock in the middle bands from less bitcoin spent in the top bands. “तारीख़ तय नहीं करता” also obscures that the timing cannot be inferred.  
  Proposed fix: हमारे ब्योरे से थोड़ी मदद मिलती है: बीच के आकार बैंडों में खर्च होने की दर मुख्यतः इसलिए घटी कि उनमें ज़्यादा बिटकॉइन था। सबसे बड़े आकार बैंडों में दर मुख्यतः इसलिए घटी कि उनसे कम बिटकॉइन खर्च हुआ। यह ब्योरा दो वर्षों की तुलना करता है, इसलिए इससे पता नहीं चलता कि बदलाव कब हुआ, बिटकॉइन किसने खर्च किया या वह किसके पास रहा। इसलिए यह सवाल अब भी तय नहीं है कि बदलाव अलग-अलग धारकों के व्यवहार को दर्शाता है या नहीं।
- **F145** (major, segment 300): “अपने वॉलेट” adds that the wallets belong to the operators. The English says only that the operators manage the wallets.  
  Proposed fix: कुछ बड़े संचालकों का वॉलेट सँभालने का तरीक़ा बदलना
- **F146** (critical, segment 316): “उन वर्षों के लिए एक जोड़ता है” leaves the new measurement unnamed, and “आकार का अंतर” can suggest that coin sizes drew closer together. The finding is that spending rates by size drew closer; the bound concerns the 2020–22 turnover level.  
  Proposed fix: यह अध्ययन उन वर्षों के लिए ऐसा माप देता है। इससे पता चलता है कि 2023–25 में बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर काफ़ी घटा। यह इसकी भी सीमा बताता है कि सबसे बड़े सिक्कों को हटाने पर 2020–22 का ऊँचा टर्नओवर कितना घटता है।
- **F147** (major, segment 317): “स्व-मंथन” does not convey that the re-sent coins are classified as internal movement by the same operator.  
  Proposed fix: और लगभग एक घंटे के भीतर दोबारा भेजे गए सिक्कों को वह उसी संचालक की आंतरिक आवाजाही में गिनता है।
- **F148** (critical, segment 317): “पेवॉल वाले डैशबोर्ड खोजे नहीं गए” can mean that the reviewers did not look for those dashboards. The limitation is that they did not search the dashboards' contents.  
  Proposed fix: खोज का रिकॉर्ड इस बात का प्रमाण नहीं है कि कोई तुलनीय काम मौजूद नहीं है; शुल्क देकर देखे जाने वाले डैशबोर्डों के भीतर खोज नहीं की गई।
- **F149** (critical, segment 319): “निर्माण” does not name what is constructed and could refer to creating coins. The limitation is specifically that the age check does not show that how transactions are built causes any of the spending-frequency gap.  
  Proposed fix: इससे यह पता नहीं चलता कि लेनदेन बनाने का तरीक़ा सिक्कों के खर्च होने की दरों के अंतर के किसी भी हिस्से का कारण है।
- **F150** (major, segment 319): “सबसे सरल एक-सिक्का भेजे गए लेनदेन” is hard to parse and obscures that the 0.78 estimate is restricted to the simplest one-coin sends.  
  Proposed fix: 2023–25 में, केवल एक सिक्का भेजने वाले सबसे सरल लेनदेन में, खर्च के समय छोटे सिक्के बड़े सिक्कों से अधिक पुराने नहीं थे (एक ही अनुमान: 0.78)।
- **F151** (major, segment 322): “हीटमैप” does not explain the chart to a standalone reader, “रखे गए प्रति बिटकॉइन” obscures the denominator, and “सिक्के … सबसे गहरे थे” applies the color to coins rather than to chart cells.  
  Proposed fix: रंगों वाला चार्ट बिटकॉइन के सिक्कों के खर्च होने की दर आकार के अनुसार दिखाता है। 2014 से 2025 तक हर साल की एक पंक्ति है, 2026 की पंक्ति 8 दिसंबर तक है, और हर स्तंभ एक आकार का है। गहरा रंग बताता है कि रखी गई बिटकॉइन की मात्रा के अनुपात में सिक्के ज़्यादा बार खर्च हुए। सबसे बड़े सिक्कों (100 या अधिक बिटकॉइन) वाला खाना ज़्यादातर वर्षों में सबसे गहरा था। इस आकार की दर 2022 में सालाना 106.8 बार के शिखर पर पहुँची।
- **F152** (major, segment 332): “हीटमैप” does not explain the chart to a standalone reader, “रखे गए प्रति बिटकॉइन” obscures the denominator, and “सिक्के … सबसे गहरे थे” applies the color to coins rather than to chart cells.  
  Proposed fix: रंगों वाला चार्ट बिटकॉइन के सिक्कों के खर्च होने की दर आकार के अनुसार दिखाता है। 2014 से 2025 तक हर साल की एक पंक्ति है, 2026 की पंक्ति 8 दिसंबर तक है, और हर स्तंभ एक आकार का है। गहरा रंग बताता है कि रखी गई बिटकॉइन की मात्रा के अनुपात में सिक्के ज़्यादा बार खर्च हुए। सबसे बड़े सिक्कों (100 या अधिक बिटकॉइन) वाला खाना ज़्यादातर वर्षों में सबसे गहरा था। इस आकार की दर 2022 में सालाना 106.8 बार के शिखर पर पहुँची।
- **F153** (critical, segment 342): “लगभग उतने ही गुना ज़्यादा बार” does not clearly say that each successive shade represents roughly the same multiplier. “पूरे वर्ष के हिसाब से बढ़ाई गई” can also sound like more observations were added rather than the observed rate being annualized.  
  Proposed fix: रंग के हर अगले गहरे स्तर पर खर्च होने की दर लगभग उसी गुणक से बढ़ती है। 2026 की पंक्ति में 8 दिसंबर तक के आँकड़ों से दर पूरे साल के हिसाब से निकाली गई है।
- **F154** (critical, segment 420): “सबसे छोटे सिक्के … साल में लगभग 2 पर बने रहे” leaves the figure without a measure and can be read as a count of coins. It is the annual spending rate of the smallest size band.  
  Proposed fix: सबसे छोटे सिक्कों के खर्च होने की दर 2023–25 की तरह साल में लगभग 2 बार रही।
- **F155** (major, segment 426): “उसका आकार भेजी गई राशि और चेंज से बनता है” can imply that each coin contains the sum of the amount sent and the change. The English shorthand is ambiguous in isolation; the definitions supplied with the page clarify that change is a separate coin.  
  Proposed fix: सिक्का नोट नहीं है: उसका आकार लेनदेन में उस सिक्के के लिए तय राशि से बनता है, चाहे वह भेजी गई राशि हो या चेंज के तौर पर लौटाई गई राशि।
- **F156** (critical, segment 429): “हर सिक्का-आकार, अपनी मौजूद मात्रा के अनुपात में, कितनी बार खर्च होता है” makes the size itself the thing spent and obscures the bitcoin amount used as the denominator. “आकार का अंतर” can then be misread as a difference in the sizes themselves.  
  Proposed fix: <b>यह अध्ययन क्या जोड़ता है:</b> जिन कामों की हमने समीक्षा की, उनमें हमें 2014 से 2025 तक ऐसा कोई माप नहीं मिला जो बताए कि हर आकार के सिक्के, उनमें मौजूद बिटकॉइन की मात्रा के अनुपात में, कितनी बार खर्च हुए। यह अध्ययन उन वर्षों के लिए ऐसा माप देता है। इससे पता चलता है कि 2023–25 में बड़े और छोटे सिक्कों के खर्च होने की दरों का अंतर काफ़ी घटा। यह इसकी भी सीमा बताता है कि सबसे बड़े सिक्कों को हटाने पर 2020–22 का ऊँचा टर्नओवर कितना घटता है।
- **F157** (critical, segment 470): “न किसी पुष्टिकारक परिणाम का स्थान लेने वाला” says that the correction does not replace another confirmatory result, but does not clearly disclaim the correction itself as a replacement confirmatory result.  
  Proposed fix: अवधि-परीक्षण के मशीन-पठनीय आउटपुट का सुधार रिकॉर्ड (data/p009c_correction.json): यह एक अलग फ़ाइल है, न परीक्षण को दोबारा चलाने का नतीजा और न पुराने नतीजे की जगह दिया गया कोई नया पुष्टि परिणाम। यह फ़्रीज़ किए गए आउटपुट (data/p009c_results.json) के साथ रखी गई है, जिसे बिना बदलाव के प्रकाशित किया गया है। H3 का नतीजा लिखित निर्णय-नियम से तय होता है।

## Minimal-diff review, 2027-01-01

Segments [435, 436] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Yes. Segments 435 and 436 are faithful and can be published as part of the labelled Hindi translation.

None.
