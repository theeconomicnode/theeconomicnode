# Translation review: /hi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7f5dd2a2bd575d9b760474b9a251757210ac34e8564889a8ed618620e698b804`; 41777 tokens in, 18111 out; about $0.26.

## Verdict

Only after the fixes below. The Hindi drops a key limitation from the search description, sometimes blurs the difference between when a block arrived and the time written on it, and strengthens several conditional or statistical claims. Some chart text also needs correction so it can be understood on its own.

## Findings

- **F1** (critical, segment 2): “छोटे प्रभाव संभव” omits isolated effects and replaces the limitation “can't be ruled out” with a statement of possibility. “दर्ज समय बदलते हैं” can also suggest editing times that were already recorded.  
  Proposed fix: 2009 से 2026 तक ऐसा कोई साक्ष्य नहीं मिला कि बिटकॉइन के माइनरों ने अगले समायोजन में माइनिंग की कठिनाई घटाने के लिए अपनी रफ़्तार कम की या ब्लॉकों पर दर्ज किए जाने वाले समय को आगे खिसकाया; छोटे या इक्का-दुक्का प्रभावों से इनकार नहीं किया जा सकता।
- **F2** (critical, segment 5): In “न कोई धीमापन मिला, न दर्ज समयों पर कोई दबाव, जो मायने रखने जितना बड़ा हो,” the size qualifier can attach only to the second result. “दबाव” also obscures the measured shift in recorded times, and “दो-साप्ताहिक” is ambiguous about frequency.  
  Proposed fix: अगर सभी माइनर हर दो सप्ताह में होने वाले समायोजन से ठीक पहले अपनी रफ़्तार कम करते, तो माइनिंग उन सभी के लिए आसान हो जाती। हमने पूरे नेटवर्क में ब्लॉकों के समय की जाँच की। औसतन, न तो ब्लॉक आने में इतनी सुस्ती मिली, न दर्ज समयों में इतना आगे का खिसकाव, कि वह मायने रखता।
- **F3** (major, segment 6): “पिछले दो सप्ताह में कितना समय लगा” reads as asking how long two weeks lasted. It does not identify what took that time.  
  Proposed fix: लगभग हर दो सप्ताह में वह माइनिंग (ब्लॉक जोड़ने और इनाम कमाने की होड़) की कठिनाई इस आधार पर समायोजित करता है कि पिछली अवधि के ब्लॉक जुड़ने में कितना समय लगा।
- **F4** (major, segment 9): “235 दो-साप्ताहिक अवधियों” does not unambiguously say that each of the 235 periods lasted two weeks.  
  Proposed fix: हमने दिसंबर 2009 से नवंबर 2026 के अंत तक हर दूसरी अवधि का परीक्षण किया—कुल 235 अवधियाँ, हर एक दो सप्ताह की—ताकि देखें कि पूरे नेटवर्क में ब्लॉक आने के समय से कोई संकेत मिलता है या नहीं कि माइनर कुल मिलाकर फिर भी धीमे पड़े।
- **F5** (major, segment 12): In this standalone finding, “ब्लॉक समयों” and “ब्लॉकों पर लिखे समयों” can sound like two names for timestamps. The English distinguishes the pace of blocks from the values written on them. “दो-साप्ताहिक” also leaves the period length unclear.  
  Proposed fix: <b>बिटकॉइन की दो सप्ताह वाली 235 अवधियों में, पूरे नेटवर्क के औसत में न तो ब्लॉक आने की रफ़्तार में और न ही ब्लॉकों पर लिखे समयों में ऐसा कोई पैटर्न दिखा जो मायने रखने जितना बड़ा था।</b>
- **F6** (major, segment 16): “आखिरी ब्लॉक 74 सेकंड बाद का दर्ज था” leaves it unclear whether 74 seconds refers to the recorded timestamp or to when the block arrived or was recorded.  
  Proposed fix: ब्लॉकों पर दर्ज समय कितने आगे थे? हर दो सप्ताह की अवधि के आखिरी ब्लॉक पर दर्ज समय औसतन अपेक्षा से 74 सेकंड आगे था, जबकि हमने पहले कहा था कि 600 सेकंड का अंतर मायने रखता।
- **F7** (major, segment 17): “वर्षों का एक समूह ... ज़्यादा धीमा दिखा” makes the years themselves sound slower and adds an unspecified comparison. The observation is about the pace of blocks on the last day within that group of years.  
  Proposed fix: वर्षों के एक समूह में आखिरी दिन ब्लॉक आने की रफ़्तार धीमी दिखी: जिस आधे का परीक्षण किया गया, उसमें 5.1%, और दूसरे आधे में 0.8%। हमने उस समूह का अलग से परीक्षण नहीं किया।
- **F8** (major, segment 23): “टाइमस्टैम्प का दबाव” does not name the shift in recorded time, and “गलत तारीख़” suggests a wrong calendar date rather than an incorrect timestamp. “दो-साप्ताहिक” leaves the reset frequency ambiguous.  
  Proposed fix: “दो-साप्ताहिक रीसेट” की जगह “हर दो सप्ताह में होने वाला कठिनाई समायोजन” लिखें। परिणाम के लिए लिखें: “पूरे नेटवर्क में, औसतन, न तो ब्लॉक आने की रफ़्तार में इतनी कमी मिली, न ब्लॉकों पर दर्ज समयों में इतना आगे का खिसकाव, कि वह मायने रखता।” प्रस्ताव वाले वाक्य में “ब्लॉकों पर गलत तारीख़ डालते हैं” की जगह “ब्लॉकों पर गलत समय दर्ज करते हैं” लिखें।
- **F9** (major, segment 24): “पीछे हटने वाला माइनर” can mean a miner that withdraws entirely, rather than one that cuts back. “प्रमाण नहीं” can also be read more narrowly as a denial of conclusive proof, whereas this case is not evidence about other markets.  
  Proposed fix: यह तुलना पूरी तरह लागू नहीं होती: अपनी माइनिंग कम करने वाला माइनर अभी का इनाम ऐसे लाभ के लिए छोड़ता है जो बाद में मिलता है और सबमें बँटता है। … यह एक मामला है, दूसरे बाज़ारों के बारे में साक्ष्य नहीं।
- **F10** (major, segment 25): “लेनदेन-बैच ... धीमे चले” can be read as saying that processing transactions took longer. The chart title is about how long it took for new batches to arrive, and the compound “लेनदेन-बैच” does not make that clear on its own.  
  Proposed fix: 14 दिनों के आखिरी दिन बिटकॉइन में लेनदेन के नए समूह आने में सामान्य से 1.4% ज़्यादा समय लगा
- **F11** (major, segment 26): “नए ब्लॉक धीमे थे” does not tell a standalone reader what was slower: the blocks themselves or the rate at which they arrived.  
  Proposed fix: क्या दो सप्ताह के अंत में बिटकॉइन के नए ब्लॉक आने में ज़्यादा समय लगा? 235 अवधियों का दिनवार औसत
- **F12** (major, segment 27): “दो-साप्ताहिक” is ambiguous, and “बिटकॉइन कभी ... धीमा नहीं चला” does not identify block arrival as the measure or make clear that the maximum refers to the plotted daily averages.  
  Proposed fix: रेखा चार्ट में 14 दिनों के लिए हर दिन एक बिंदु है। हर बिंदु दो सप्ताह की 235 अवधियों का औसत है। इन औसतों में बिटकॉइन के ब्लॉक आने में किसी भी दिन सामान्य से 1.4% से ज़्यादा समय नहीं लगा; दिन 14 सबसे धीमा था। 5% पर डैश वाली रेखा सिर्फ़ पैमाना दिखाने के लिए है।
- **F13** (major, segment 33): The duplicate alt text repeats “दो-साप्ताहिक” and “बिटकॉइन कभी ... धीमा नहीं चला,” leaving the period length, the measure and the scope of the maximum unclear.  
  Proposed fix: रेखा चार्ट में 14 दिनों के लिए हर दिन एक बिंदु है। हर बिंदु दो सप्ताह की 235 अवधियों का औसत है। इन औसतों में बिटकॉइन के ब्लॉक आने में किसी भी दिन सामान्य से 1.4% से ज़्यादा समय नहीं लगा; दिन 14 सबसे धीमा था। 5% पर डैश वाली रेखा सिर्फ़ पैमाना दिखाने के लिए है।
- **F14** (critical, segment 39): “देर का धीमापन इस बिंदु को ऊपर उठाता” loses both the reference to the end of the period and the qualification “would tend to.” It gives a definite effect under the condition.  
  Proposed fix: अगर अवधि के अंत में ब्लॉक आने की रफ़्तार घटती, तो आम तौर पर यह बिंदु ऊपर जाता, हालाँकि रेखा उस बढ़त का कुछ हिस्सा अपने में समेट लेती है।
- **F15** (major, segment 45): “दिसंबर 2009 से अब तक” makes the scope depend on when the reader opens the page. The English refers to a fixed set of 470 eligible periods beginning in December 2009.  
  Proposed fix: फिर भी दिसंबर 2009 से शुरू होने वाली 470 पात्र अवधियों में, रीसेट से पहले का आखिरी दिन डेटा के दोनों हिस्सों में अपने रुझान के करीब रहा। अवधि के बीच की वही तुलना घटाने पर समायोजित अंतर एक हिस्से में −0.8% और दूसरे में +1.6% था; दोनों 2% के भीतर थे।
- **F16** (critical, segment 46): “धीमापन आखिरी दिन को ऊपर उठाता” drops “would tend to” and obscures that it is the value for the last day that would tend to rise.  
  Proposed fix: अगर रीसेट से पहले ब्लॉक आने की रफ़्तार घटती, तो आम तौर पर आखिरी दिन का मान ऊपर जाता, हालाँकि सीधी रेखा ऐसी बढ़त का कुछ हिस्सा अपने में समेट लेती है।
- **F17** (major, segment 47): “आखिरी ब्लॉक अपेक्षा से 74 सेकंड बाद का दर्ज था” can be read as a delay in registering the block. The finding is about the value written on it. “पार्श्व अवलोकन” is also unclear, and “प्रमाण नहीं” can sound like merely “not proof.”  
  Proposed fix: औसतन, अवधि के आखिरी ब्लॉक पर लिखा समय अपेक्षा से 74 सेकंड आगे था। यह उन 600 सेकंड का लगभग आठवाँ हिस्सा है जिन्हें हमने मायने रखने की सीमा माना था। हम इसे एक छोटा अतिरिक्त अवलोकन मानते हैं, समन्वित हेरफेर का साक्ष्य नहीं।
- **F18** (critical, segment 48): “ब्लॉक 32 से 131 सेकंड पीछे रहे” reads as a delay in the blocks themselves and can even suggest timestamps that lagged. The chart concerns recorded times that were later than expected.  
  Proposed fix: बिटकॉइन की अवधियों के आखिरी ब्लॉकों पर दर्ज समय अपेक्षा के मुकाबले 32 से 131 सेकंड आगे थे
- **F19** (major, segment 49): “हर दो सप्ताह को बंद करने वाला ब्लॉक” is a literal rendering that obscures which block is shown, and “कितने सेकंड बाद का” does not clearly identify the measured value as the time written on that block.  
  Proposed fix: दो सप्ताह की हर अवधि के आखिरी ब्लॉक पर दर्ज समय अपेक्षा से औसतन कितने सेकंड आगे था, अलग-अलग वर्ष समूहों में
- **F20** (major, segment 50): “हर बार उससे बहुत नीचे है” reads as “every time,” not “every bar.” The construction “हर दो सप्ताह को बंद करने वाले ब्लॉक” also makes the chart subject hard to place on its own.  
  Proposed fix: स्तंभ चार्ट। बिटकॉइन की दो सप्ताह वाली हर अवधि के आखिरी ब्लॉक पर दर्ज समय अपेक्षा से औसतन इतना आगे था: 2012 तक 35 सेकंड, 2013 से 2017 में 73 सेकंड, 2018 से 2021 में 32 सेकंड और 2022 से 2026 में 131 सेकंड। 600 सेकंड पर डैश वाली रेखा वह सीमा दिखाती है जिस पर इतना अंतर मायने रखता। हर स्तंभ उस रेखा से बहुत नीचे है।
- **F21** (major, segment 61): This duplicate alt text also uses “हर बार” for every bar and the opaque “हर दो सप्ताह को बंद करने वाले ब्लॉक.”  
  Proposed fix: स्तंभ चार्ट। बिटकॉइन की दो सप्ताह वाली हर अवधि के आखिरी ब्लॉक पर दर्ज समय अपेक्षा से औसतन इतना आगे था: 2012 तक 35 सेकंड, 2013 से 2017 में 73 सेकंड, 2018 से 2021 में 32 सेकंड और 2022 से 2026 में 131 सेकंड। 600 सेकंड पर डैश वाली रेखा वह सीमा दिखाती है जिस पर इतना अंतर मायने रखता। हर स्तंभ उस रेखा से बहुत नीचे है।
- **F22** (major, segment 72): “वर्षों के एक खंड का औसत” does not say what was averaged, and “उसका अकेले परीक्षण” can refer to the column rather than the subgroup.  
  Proposed fix: हर स्तंभ परीक्षण वाले आधे में वर्षों के एक समूह के लिए दर्ज समयों के खिसकाव का औसत दिखाता है। उस समूह का अलग से परीक्षण नहीं किया गया, और दूसरे आधे में आँकड़े अलग थे (2022–26 के लिए −12 सेकंड)।
- **F23** (major, segment 82): “किसी के घड़ी बदलने” can mean replacing a clock. The hypothesis being qualified is that someone changed the time on a clock.  
  Proposed fix: टाइमस्टैम्प में इस छोटे खिसकाव का यह मतलब भी नहीं कि किसी ने घड़ी का समय बदला हो।
- **F24** (major, segment 85): “आखिरी ब्लॉक में आने वाले अंतराल ... उससे बाहर जाने वाले अंतराल” does not clearly identify the two pairs of blocks. “यह नहीं पढ़ता” obscures the limitation that these gaps cannot tell when a block actually arrived or how far a clock was moved.  
  Proposed fix: घड़ी के परीक्षण में हमने पिछले ब्लॉक से आखिरी ब्लॉक तक के अंतराल की तुलना आखिरी ब्लॉक से अगले ब्लॉक तक के अंतराल से की। आखिरी ब्लॉक पर समय ज़रूरत से ज़्यादा आगे दर्ज होने पर पहला अंतराल लंबा और दूसरा छोटा हो जाता है (<a href="/glossary/#timestamp-shift">परिभाषा</a>)। यह तुलना दर्ज समयों पर आधारित है; इससे पता नहीं चलता कि ब्लॉक असल में कब आया या घड़ी का समय कितना बदला गया।
- **F25** (critical, segment 99): “ज़ाहिर तौर पर नहीं” means “obviously not,” reversing the hedge “not obviously.” “अपने ब्लॉक खो देते हैं” suggests losing blocks already found, and “आगे निकल” can mean overtaking competitors rather than coming out ahead financially.  
  Proposed fix: “यह साफ़ नहीं है कि ऐसा करना फ़ायदेमंद होता।” आगे लिखें: “मशीनें बंद रखने के दौरान माइनर ब्लॉक पाने का अपना मौका छोड़ देते हैं, और लाभ का ज़्यादातर हिस्सा बाकी सबको मिलता है। <a href="https://arxiv.org/abs/1902.03899">गोरेन और स्पीगलमैन के मॉडल</a> में पर्याप्त बड़ा माइनर अकेले ऐसा करके भी कुल मिलाकर फ़ायदे में रह सकता है।”
- **F26** (major, segment 101): In “प्रस्ताव ... हमले को बंद करने के लिए है, जो कई अवधियों में कठिनाई घटा सकता है,” “जो” leaves it unclear whether the attack or the proposal could lower difficulty. “औसत दबाव” does not identify the timing effect.  
  Proposed fix: यह अध्ययन नहीं बता सकता। <a href="https://bips.dev/54">BIP 54</a> का प्रस्ताव अधिकांश कंप्यूटिंग शक्ति वाले माइनरों के टाइम-वार्प हमले को रोकने के लिए है। ऐसा हमला कई अवधियों के दौरान कठिनाई घटा सकता है। यह अध्ययन न उस हमले का परीक्षण करता है, न यह जाँचता है कि प्रस्ताव कारगर होता या नहीं। हमने परीक्षण वाली अवधियों में पूरे नेटवर्क के समय का औसत मापा और दर्ज समयों में इतना बड़ा औसत खिसकाव नहीं पाया कि वह मायने रखता।
- **F27** (major, segment 119): “हर दो-साप्ताहिक अवधि” leaves the length of each period ambiguous, and “सबसे छोटे आकार” does not clearly refer to each measure's own minimum meaningful effect.  
  Proposed fix: सरल शब्दों में: दो सप्ताह की हर अवधि में हमने मापा कि आखिरी दिन ब्लॉक कितने धीमे आए और आखिरी ब्लॉक पर दर्ज समय कितना आगे था। हर माप की तुलना उस सबसे छोटे प्रभाव से की जो उसके लिए मायने रखता। दोनों अपनी-अपनी सीमा से काफ़ी नीचे रहे। इसके बाद ब्योरे और फिर पूरे परिणाम दिए गए हैं।
- **F28** (critical, segment 121): “विंडो 14 पर विंडो 9 से 13 में बिठाई गई सीधी रेखा” blurs the fit and the evaluation: the line is fitted to windows 9–13 and its value is taken at window 14. “अवधि का फैलाव” can mean statistical dispersion rather than elapsed time. “दोनों खारिज पढ़े जाते” also loses the conditional status of the exploratory classifications.  
  Proposed fix: H1 में लिखें: “अंतिम अधिकता = आखिरी विंडो की अवधि का ln, जिसमें से विंडो 9 से 13 पर फ़िट की गई सीधी रेखा का विंडो 14 पर मान घटाया गया है; प्लेसीबो = विंडो 2 से 6 के आधार पर विंडो 7 के लिए इसी तरह निकाला गया मान।” H2 में “अवधि का फैलाव” की जगह “अवधि में बीता समय” लिखें। अंत में लिखें: “अन्वेषण: H1 −0.0080, H2 −48 सेकंड; निर्णय के नियम लगाने पर दोनों ‘खारिज’ की श्रेणी में आते।”
- **F29** (critical, segment 123): “निर्दिष्ट औसत प्रभाव के विरुद्ध प्रमाण पढ़ता है” can be read as conclusive proof against the effect. The English says the protocol treats the result as evidence against that effect.  
  Proposed fix: प्रोटोकॉल के अनुसार, यह निर्दिष्ट औसत प्रभाव के विरुद्ध साक्ष्य है, महज़ “कोई प्रभाव नहीं मिला” नहीं, क्योंकि हर परीक्षण उस आकार से काफ़ी छोटे प्रभाव भी पकड़ सकता था।
- **F30** (major, segment 124): “पैमाना” can mean a measurement scale. Here “bar” is explicitly a decision threshold, and the distinction is needed to understand what “ruled out” means.  
  Proposed fix: “खारिज” का मतलब है कि पूरा 95% अंतराल तय सीमा से नीचे है, यह नहीं कि प्रभाव शून्य है। “तय सीमा” वह सबसे छोटा प्रभाव है जिसे हमने पहले से आर्थिक रूप से मायने रखने वाला माना था।
- **F31** (major, segment 127): “वही आँकड़ा” implies the same numerical value, even though the pairs differ. The second pair is calculated using the same measure, from the confirmation half's own spread.  
  Proposed fix: फ़्रीज़ किया गया विश्लेषण पुष्टि वाले हिस्से के अपने फैलाव से इसी माप के मान भी देता है: 3.4% (लॉग में 0.033) और 80 सेकंड।
- **F32** (critical, segment 129): “यह अंतराल के सही मान को कितनी बार ढकने को कितना प्रभावित करती है” can make the true value sound like a property of the interval. The uncertainty concerns how serial dependence affects the frequency with which the intervals contain the true value.  
  Proposed fix: <b>सांख्यिकीय अनुमिति:</b> बूटस्ट्रैप अवधियों को स्वतंत्र इकाइयाँ मानकर उनके दोबारा नमूने लेता है। अवधियों के बीच क्रमिक निर्भरता को मॉडल में शामिल नहीं किया गया। यह पता नहीं है कि उस निर्भरता से इस बात पर कितना असर पड़ता है कि अंतराल कितनी बार वास्तविक मान को शामिल करते हैं। दोनों निर्णय स्वतंत्रता की इसी मान्यता पर निर्भर हैं।
- **F33** (major, segment 130): “अपने पैमाने के अनुपात में” makes the denominator sound like the test's unit or scale. Each result is shown as a share of its own meaningful-effect threshold.  
  Proposed fix: चार्ट में हर परिणाम को उसकी अपनी तय सीमा के अनुपात में दिखाया गया है (H1 के लिए लॉग में), इसलिए बराबर अनुपातों का मतलब बराबर आर्थिक प्रभाव नहीं है।
- **F34** (major, segment 132): “चेन” appears without the required first-use gloss. A reader encountering it here may not know which record defines an observation.  
  Proposed fix: अवलोकन वह गिनता है जो बिटकॉइन की चेन (ब्लॉकों का सार्वजनिक रिकॉर्ड) में दिखता है
- **F35** (critical, segment 135): “औसत प्रभावों के विरुद्ध प्रमाण” can imply proof; the parenthetical gives the narrower interpretation of the classification as evidence against the specified effects.  
  Proposed fix: शोध परिणाम: H1 खारिज; H2 खारिज (निर्दिष्ट, आर्थिक रूप से मायने रखने वाले औसत प्रभावों के विरुद्ध साक्ष्य)।
- **F36** (major, segment 136): “अनिर्णीत” does not use the fixed status label “तय नहीं.” “नहीं दिखाते” turns a result from the tested half into a present-tense statement, and “टाइमस्टैम्प का दबाव” obscures what was measured.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">निष्कर्ष 4</a> · व्याख्या · <b>तय नहीं</b></span><br>परीक्षण वाले आधे में पूरे नेटवर्क के समय के दोनों औसत मापों में न तो आर्थिक रूप से मायने रखने वाला धीमापन दिखा, न दर्ज समयों में इतना आगे का खिसकाव। यह तय नहीं है कि अलग-अलग पूलों की गतिविधियों के असर एक-दूसरे को काटकर छोटे या इक्का-दुक्का प्रभावों को छिपाते हैं या नहीं।
- **F37** (critical, segment 142): “अंतराल बहुत संकरे हो सकते हैं” can mean they might simply be very narrow. “Too narrow” means that the intervals could understate uncertainty if neighboring periods are dependent.  
  Proposed fix: अगर पास-पास की अवधियों के माप साथ बदलते हैं, तो अंतराल ज़रूरत से ज़्यादा संकरे हो सकते हैं। कितने ज़्यादा, यह पता नहीं है। दोनों निर्णय अवधियों की स्वतंत्रता की इसी मान्यता पर निर्भर हैं।
- **F38** (major, segment 144): “ताकि ... टाइमस्टैम्प इसे बढ़ाए” reads as a purpose for writing the timestamp. The English describes how the measure responds, not anyone's purpose.  
  Proposed fix: इसलिए, अगर ब्लॉक पर दर्ज समय वास्तविक समय से आगे हो, तो इस माप का मान बढ़ता है।
- **F39** (major, segment 150): “आखिरी ब्लॉक में आने और उससे बाहर जाने वाले अंतराल” makes the independent check hard to follow. These are the two gaps between the last block and its immediate neighbors.  
  Proposed fix: इनसे पिछले ब्लॉक से आखिरी ब्लॉक तक और आखिरी ब्लॉक से अगले ब्लॉक तक के अंतराल मिलते हैं, लेकिन पूरा टाइमस्टैम्प माप नहीं मिलता।
- **F40** (critical, segment 152): “डेटा देखने से पहले तय किए गए परीक्षण” reads as saying the tests were fixed before looking at any data. The chronology shows exploration first, then the freeze, then the confirmation results. The English heading leaves the object of “looking” implicit.  
  Proposed fix: पुष्टि के परिणाम देखने से पहले हमने कौन-से परीक्षण तय किए
- **F41** (major, segment 157): “वह बिटकॉइन ब्लॉक ... में दर्ज हुआ” can imply that the manifest's timestamp itself was written into the block. The English says the timestamp was attested there.  
  Proposed fix: <b>फ़्रीज़ के एक मिनट बाद:</b> मैनिफ़ेस्ट का टाइमस्टैम्प भेजा गया। लगभग 35 मिनट बाद बिटकॉइन ब्लॉक 980,194 में उस टाइमस्टैम्प की पुष्टि हुई।
- **F42** (major, segment 158): “एक द्वार से जो पहले अभिलेखन जाँचता है” sounds literal and does not clearly disclose that the first attempt passed through a check of the timestamp attestation.  
  Proposed fix: <b>15 दिसंबर 2026, टाइमस्टैम्प की पुष्टि के दो घंटे से कुछ ज़्यादा बाद:</b> सम हिस्से पर पहली बार विश्लेषण चलाने की कोशिश हुई। उसे चलाने से पहले टाइमस्टैम्प की पुष्टि की जाँच की गई। विश्लेषण मेमोरी में चल चुका था, लेकिन आउटपुट फ़ोल्डर न होने के कारण फ़ाइल खोलते समय प्रयास रुक गया।
- **F43** (critical, segment 207): “दोनों हिस्सों ने दोनों परीक्षणों पर ‘खारिज’ पढ़ा” is opaque about the difference between applying the decision rule to the exploratory figures and running a second test. “शून्य को बाहर रखना” also sounds like an action on the data rather than a property of the interval.  
  Proposed fix: दोनों हिस्सों के आँकड़े दोनों परीक्षणों के नियमों के अनुसार “खारिज” की श्रेणी में आते हैं; अन्वेषण वाला हिस्सा दूसरा परीक्षण नहीं है। … पुष्टि वाले हिस्से में H2 के अंतराल में शून्य शामिल नहीं है, लेकिन अन्वेषण वाले हिस्से में है। अंतराल में शून्य का शामिल न होना पहले से फ़्रीज़ किया गया कोई अलग निर्णय मानदंड नहीं था।
- **F44** (critical, segment 208): “युग 225,000, 500,000 और 700,000 पर ऊँचाई-श्रेणियाँ हैं” does not distinguish the cutoffs from the ranges. “औसत अधिकता 5.1% धीमी थी” makes the excess itself sound slower instead of stating what the H1 measure found.  
  Proposed fix: <b>H1 माप पर 5% से ऊपर वाला एक वर्ष-समूह:</b> 2018 से 2021 में (ब्लॉक 500,000 से 699,999; वर्ष-समूहों की सीमाएँ ब्लॉक ऊँचाई 225,000, 500,000 और 700,000 पर हैं), परीक्षण वाले आधे में H1 माप ने आखिरी दिन औसतन 5.1% धीमापन दिखाया (49 अवधियाँ)।
- **F45** (major, segment 209): “वर्णनात्मक विरोधाभास” means a descriptive contradiction, not a descriptive contrast. “कच्चे वेग” suggests physical velocity rather than an unadjusted difference in block pace.  
  Proposed fix: यह एक वर्णनात्मक तुलना है, ब्लॉक आने की रफ़्तार का असमायोजित अंतर नहीं।
- **F46** (major, segment 210): “कंप्यूटिंग शक्ति में सीमा-बदलाव” and “असली अंतराल में सीमा-बदलाव” can mean that limits changed. The English refers to changes occurring at the boundary between periods.  
  Proposed fix: पिछले ब्लॉक से आखिरी ब्लॉक तक लंबा अंतराल, या आखिरी ब्लॉक से अगले ब्लॉक तक छोटा अंतराल, घड़ी का समय बदले बिना भी माप को बढ़ाता है। अवधि की सीमा पर कंप्यूटिंग शक्ति में बदलाव, पूल या टेम्पलेट में समय तय करने की परिपाटियाँ, या पड़ोस के किसी भी टाइमस्टैम्प में त्रुटि का भी ऐसा असर हो सकता है। अवधि की सीमा पर ब्लॉक आने के वास्तविक अंतराल में बदलाव और कंप्यूटिंग शक्ति में असंबंधित बदलाव भी बिना किसी रणनीतिक कार्रवाई के मापों को बदल सकते हैं।
- **F47** (major, segment 213): “चौड़ी ब्लॉक तालिका” suggests a physical layout. The disclosure is that the analysis read a table with more columns and that only the two columns it uses are published here.  
  Proposed fix: <b>प्रकाशित ब्लॉक तालिका:</b> फ़्रीज़ किए गए विश्लेषण ने <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/">हमारे ब्लॉक-आपूर्ति अध्ययन</a> की ज़्यादा स्तंभों वाली ब्लॉक तालिका पढ़ी। हम उसके ऊँचाई और समय वाले स्तंभ प्रकाशित करते हैं। विश्लेषण सिर्फ़ इन्हीं दो स्तंभों को पढ़ता है, और उन पर इसे फिर से चलाने से दोनों हिस्सों के परिणाम हूबहू मिलते हैं।
- **F48** (major, segment 215): “पहले की तारीख़ का” suggests calendar dates rather than recorded times, and the construction “सीमित करता कि ... जो ... प्रस्तावित है” obscures what the proposal would change and what the study did not test. “दोनों उत्तोलकों पर” is a literal rendering that fails to identify the two behaviors.  
  Proposed fix: <a href="https://bips.dev/54">कंसेंसस क्लीनअप प्रस्ताव (BIP 54)</a> इस बात पर सीमा लगाता कि किसी अवधि के पहले ब्लॉक पर दर्ज समय पिछली अवधि के आखिरी ब्लॉक पर दर्ज समय से कितना पहले हो सकता है। प्रस्ताव का मकसद अधिकांश कंप्यूटिंग शक्ति वाले माइनरों के टाइम-वार्प हमले को रोकना है; हमने यह नहीं जाँचा कि प्रस्ताव ऐसा कर पाता या नहीं। आगे “दोनों उत्तोलकों पर” की जगह “रफ़्तार घटाने और दर्ज समय आगे खिसकाने, दोनों के लिए” लिखें।
- **F49** (major, segment 221): “अपने ब्लॉक खो देता है” suggests losing blocks the miner already found. “आगे निकल सकता है” can mean overtaking other miners rather than ending up with a net benefit.  
  Proposed fix: मशीनें बंद रखने के दौरान माइनर ब्लॉक पाने का अपना मौका छोड़ देता है। … <a href="https://arxiv.org/abs/1902.03899">गोरेन और स्पीगलमैन के मॉडल</a> में पर्याप्त बड़ा माइनर अकेले ऐसा करके भी कुल मिलाकर फ़ायदे में रह सकता है।
- **F50** (major, segment 226): “तारीख़ें नीची” is not intelligible as a description of timestamp values, and “एक ब्लॉक को ... आगे खिसकाना” can suggest moving the block rather than setting its recorded time.  
  Proposed fix: “तारीख़ें नीची” की जगह “दर्ज समय पीछे” और ब्लॉक की “तारीख़” की जगह “उस पर दर्ज समय” लिखें। छूट वाला वाक्य लिखें: “प्रस्ताव के तहत किसी एक ब्लॉक पर समय को सामान्य तौर पर दो घंटे आगे दर्ज करने की अनुमति फिर भी रहती।”
- **F51** (major, segment 228): “मायने रखने से काफ़ी कम रहे” is unclear as a standalone title. The finding is that each measured effect fell well short of the size at which it would matter.  
  Proposed fix: बिटकॉइन में ब्लॉक आने की रफ़्तार में कमी और दर्ज समय का खिसकाव, दोनों अपनी-अपनी तय सीमा से काफ़ी नीचे रहे
- **F52** (major, segment 229): “उस आकार का प्रतिशत ... जहाँ तक हर परिणाम पहुँचा” does not make the denominator clear. Each result is shown as a percentage of its own minimum meaningful size.  
  Proposed fix: 235 परीक्षण वाली अवधियों में हर परिणाम उस न्यूनतम आकार के कितने प्रतिशत तक पहुँचा जिस पर वह मायने रखता
- **F53** (major, segment 230): “हर बार अपनी ही अंतिम रेखा का एक हिस्सा है” can read as “each time,” and as a literal portion of a line rather than a result expressed relative to its own threshold. The 32% and 12% can consequently be mistaken for the raw effects.  
  Proposed fix: हर स्तंभ अपने माप की तय सीमा का प्रतिशत दिखाता है। 100% पर डैश वाली रेखा वह सीमा है जिसे हमने पहले से मायने रखने वाला माना था। ब्लॉक आने का धीमापन अपनी सीमा के 32% तक पहुँचा; ब्लॉकों पर दर्ज समय का खिसकाव अपनी सीमा के 12% तक। दोनों की इकाइयाँ अलग हैं, इसलिए इन प्रतिशतों की आपस में तुलना न करें।
- **F54** (major, segment 233): “आखिरी ब्लॉक बाद का दर्ज” does not clearly say that +74 seconds refers to the timestamp written on the block, not the timing of the block's registration.  
  Proposed fix: <tspan font-weight="650">आखिरी ब्लॉक पर दर्ज समय अपेक्षा से आगे (मुख्य परीक्षण):</tspan> +74 सेकंड (+18 से +132 सेकंड)
- **F55** (major, segment 235): “आखिरी ब्लॉक बाद का दर्ज” again obscures what the seconds measure. This label names the recorded-time measure; the negative estimate must stay negative.  
  Proposed fix: <tspan font-weight="650">आखिरी ब्लॉक पर दर्ज समय अपेक्षा से कितना आगे (डेटा का दूसरा हिस्सा):</tspan> −48 सेकंड (−103 से +5 सेकंड)
- **F56** (major, segment 236): The duplicate alt text repeats “हर बार” and “अंतिम रेखा का एक हिस्सा,” leaving the plotted marks and the denominators of 32% and 12% unclear.  
  Proposed fix: हर स्तंभ अपने माप की तय सीमा का प्रतिशत दिखाता है। 100% पर डैश वाली रेखा वह सीमा है जिसे हमने पहले से मायने रखने वाला माना था। ब्लॉक आने का धीमापन अपनी सीमा के 32% तक पहुँचा; ब्लॉकों पर दर्ज समय का खिसकाव अपनी सीमा के 12% तक। दोनों की इकाइयाँ अलग हैं, इसलिए इन प्रतिशतों की आपस में तुलना न करें।
- **F57** (major, segment 240): “आखिरी ब्लॉक बाद का दर्ज” can refer to when the block was registered rather than to the timestamp on it.  
  Proposed fix: आखिरी ब्लॉक पर दर्ज समय अपेक्षा से कितना आगे था
- **F58** (major, segment 244): The repeated label “आखिरी ब्लॉक बाद का दर्ज” again fails to distinguish the recorded timestamp from when the block was registered.  
  Proposed fix: आखिरी ब्लॉक पर दर्ज समय अपेक्षा से कितना आगे था
- **F59** (critical, segment 246): “हर बिंदु की तुलना सिर्फ़ उसकी अपनी पट्टी से करें” directs readers to a graphical bar rather than to each test's own decision threshold. “235 दो-साप्ताहिक अवधियों” also leaves the length of the periods ambiguous.  
  Proposed fix: “हर बिंदु दो सप्ताह की 235 अवधियों का औसत है।” आगे लिखें: “दोनों परीक्षणों के माप अलग हैं (धीमापन लॉग में और दर्ज समय का खिसकाव सेकंड में), इसलिए हर बिंदु की तुलना सिर्फ़ उसके अपने परीक्षण की तय सीमा से करें। ये प्रतिशत आर्थिक प्रभावों की आपसी तुलना नहीं हैं।”
- **F60** (critical, segment 268): “धीमापन आखिरी दिन को ऊपर उठाता” again replaces “would tend to” with a definite effect and fails to name the plotted value.  
  Proposed fix: अगर रीसेट से पहले ब्लॉक आने की रफ़्तार घटती, तो आम तौर पर आखिरी दिन का मान ऊपर जाता। हालाँकि सीधी रेखा में वह दिन भी शामिल है, इसलिए वह सिर्फ़ अंत में हुई बढ़त का कुछ हिस्सा अपने में समेट लेती है। पहले के दिनों में फैली बढ़त भी रुझान में समा सकती है।
- **F61** (critical, segment 270): “शून्य को बाहर रखना” sounds like a decision to remove zero rather than a property of the confidence interval. “समन्वित हेरफेर का प्रमाण नहीं” can also be read as merely denying proof, whereas the English does not treat this observation as evidence of manipulation.  
  Proposed fix: “अंतराल में शून्य शामिल नहीं है। लेकिन अंतराल में शून्य का शामिल न होना पहले से फ़्रीज़ किया गया कोई अलग निर्णय मानदंड नहीं था, और अन्वेषण वाले हिस्से में यही पैटर्न नहीं दिखा (−48 सेकंड, अंतराल में शून्य शामिल)।” अंतिम वाक्य लिखें: “यह एक छोटा अतिरिक्त अवलोकन है, समन्वित हेरफेर का साक्ष्य नहीं।”
- **F62** (critical, segment 273): “सामूहिक धीमापन आखिरी बिंदु को ऊपर उठाता” removes “would tend to.” “परीक्षण का पैमाना ... पैमाने के लिए” also blurs the distinction between the test's threshold and the reason it appears in this descriptive chart.  
  Proposed fix: “अगर रीसेट से पहले माइनर मिलकर अपनी रफ़्तार कम करते, तो आम तौर पर आखिरी बिंदु ऊपर जाता, हालाँकि उसे शामिल करने वाली रेखा उस बढ़त का कुछ हिस्सा अपने में समेट लेती है।” अंतिम वाक्य लिखें: “5% पर डैश वाली रेखा परीक्षण की तय सीमा दिखाती है। यहाँ वह सिर्फ़ पैमाना समझने के लिए है, इस बिंदु पर निर्णय लेने के लिए नहीं।”
- **F63** (critical, segment 274): “पहले आधे” can mean the chronologically earlier periods. The comparison is with the half explored first, which is not a chronological slice.  
  Proposed fix: ये आँकड़े वर्ष-समूहों का वर्णन करते हैं; समूहों का अलग-अलग परीक्षण नहीं हुआ। जिस आधे का पहले अन्वेषण किया गया, उसमें वर्ष-समूहों के आँकड़े अलग थे।
- **F64** (critical, segment 278): “बड़े प्रभाव की गैरमौजूदगी” treats absence as settled and loses the comparison “larger.” “मापा गया इरादा” substitutes intent for motive.  
  Proposed fix: यह संभव है कि इससे बड़ा प्रभाव न होने की एक वजह सामूहिक कार्रवाई की समस्या हो। यह माइनरों की प्रेरणा का माप नहीं है, और यह अध्ययन नहीं दिखाता कि प्रभाव छोटा क्यों है।
- **F65** (major, segment 279): “इन्हें क्या अलग करेगा” sounds like physically separating something, rather than distinguishing the explanations. “इरादा सिद्ध नहीं होगा” reads as a prediction instead of a limit on what the proposed comparison could establish.  
  Proposed fix: इन संभावनाओं में अंतर करने के लिए हर रीसेट के आसपास हर पूल के ब्लॉकों की गिनती और उनके टाइमस्टैम्प की तुलना उन आगमन समयों से की जाती जिन्हें दूसरे नोड स्वतंत्र रूप से दर्ज करते हैं। इससे औसत में छिपी गतिविधि का पता चल सकता है, लेकिन इरादा सिद्ध नहीं किया जा सकता।
- **F66** (major, segment 281): “टाइमस्टैम्प का दबाव” obscures the measure. “74 सेकंड बाद का आखिरी टाइमस्टैम्प” does not state what the 74 seconds are relative to.  
  Proposed fix: 235 परीक्षण वाली अवधियों में, पूरे नेटवर्क के औसत में न तो ब्लॉक आने में आर्थिक रूप से मायने रखने वाला धीमापन दिखा, न दर्ज समयों में इतना आगे का खिसकाव। एकमात्र मापने योग्य प्रभाव यह था कि आखिरी ब्लॉक पर दर्ज समय अपेक्षा से 74 सेकंड आगे था। यह तय सीमा का लगभग आठवाँ हिस्सा है, और हमने इसका कारण नहीं पहचाना है।
- **F67** (critical, segment 282): “प्रभावों के विरुद्ध प्रमाण” can present the result as proof. The conclusion is evidence against specified average effects in the tested half.  
  Proposed fix: परिणाम परीक्षण वाले आधे में निर्दिष्ट औसत प्रभावों के विरुद्ध साक्ष्य हैं।
- **F68** (major, segment 283): “उसी को लक्ष्य करता है” has no clear antecedent for what the proposal is meant to prevent. “टाइमस्टैम्प का दबाव” also fails to name the observed timing measure.  
  Proposed fix: इस अध्ययन में पूरे नेटवर्क के औसत में न तो ब्लॉक आने में मायने रखने जितना धीमापन मिला, न दर्ज समयों में इतना आगे का खिसकाव। इससे यह नहीं कहा जा सकता कि उस नियम पर हमला असंभव है। प्रस्तावित सुधार <a href="https://bips.dev/54">BIP 54</a> का मकसद टाइम-वार्प हमले को रोकना है। इस अध्ययन में उसकी जाँच नहीं की गई।
- **F69** (major, segment 284): “किसी ने पीछे कदम खींचा” can mean someone withdrew, rather than held back their activity. “दबाव” leaves the second result unidentified.  
  Proposed fix: जिन अवधियों का हमने परीक्षण किया, उनमें पूरे नेटवर्क के औसत में न ब्लॉक आने में मायने रखने जितना धीमापन दिखा, न दर्ज समयों में इतना आगे का खिसकाव। इस अध्ययन ने सिर्फ़ पूरे नेटवर्क के आँकड़े देखे, अलग-अलग माइनरों या उनके समूहों के नहीं। इसलिए यह नहीं बता सकता कि किसी ने अपनी गतिविधि कम की या नहीं, या अगर की तो क्यों।
- **F70** (major, segment 286): “वहाँ समय कारण था” makes time in general sound like the cause. “माइनर खुद समय को आकार देते हैं” is a literal rendering that does not convey the question about miners influencing block timing.  
  Proposed fix: उस अध्ययन में शुल्क में बदलाव का कारण ब्लॉक आने की रफ़्तार थी। यहाँ सवाल यह था कि क्या माइनर खुद ब्लॉक आने की रफ़्तार या ब्लॉकों पर दर्ज समयों को प्रभावित करते हैं। पूरे नेटवर्क के औसत में न तो मायने रखने जितना धीमापन मिला, न दर्ज समयों में इतना आगे का खिसकाव।
- **F71** (major, segment 305): “हर संख्या को दोबारा चलाने वाला कोड” suggests executing numbers. The code reproduces the figures.  
  Proposed fix: सरल शब्दों में: इस हिस्से में इस्तेमाल किए गए ब्लॉक समय, हर आँकड़े की दोबारा गणना करने वाला कोड, परीक्षण से पहले तय की गई बातें और समीक्षाएँ हैं। इनसे कोई भी परिणामों की जाँच कर सकता है।

## Could not verify

- I could compare the supplied chart titles, captions and alt text, but not check them against the rendered charts or see how they appear when reused.
- I could not verify the exact approved Hindi wording of any cited title or section heading whose target is not included in the supplied material.

## Minimal-diff review, 2026-12-28

Segments [27, 33, 104, 105, 106, 118] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The chart text should say what slowed and what the dashed line is for, the related-study note should make clear what was tested, and the email signup should specify which addresses are never sold.

- **F72** (major, segment 27): In this standalone chart text, “ब्लॉक ... धीमे पड़े” and “14वाँ दिन ... धीमा रहा” leave the measured change implicit: blocks arrived more slowly. “बिंदीदार” means dotted, not dashed, and “आकार” can be read as physical size rather than the size of the slowdown.  
  Proposed fix: हर दो सप्ताह की अवधि के अंत में ब्लॉक (बिटकॉइन के भुगतानों के समूह) आने की रफ़्तार थोड़ी कम हुई। औसतन, 14वें दिन ब्लॉक सामान्य से 1.4% धीमे आए; 14 दिनों में इसी दिन उनकी रफ़्तार सबसे कम थी। टूटी रेखा सिर्फ़ यह समझने में मदद करती है कि धीमापन कितना था।
- **F73** (major, segment 33): In this standalone chart text, “ब्लॉक ... धीमे पड़े” and “14वाँ दिन ... धीमा रहा” leave the measured change implicit: blocks arrived more slowly. “बिंदीदार” means dotted, not dashed, and “आकार” can be read as physical size rather than the size of the slowdown.  
  Proposed fix: हर दो सप्ताह की अवधि के अंत में ब्लॉक (बिटकॉइन के भुगतानों के समूह) आने की रफ़्तार थोड़ी कम हुई। औसतन, 14वें दिन ब्लॉक सामान्य से 1.4% धीमे आए; 14 दिनों में इसी दिन उनकी रफ़्तार सबसे कम थी। टूटी रेखा सिर्फ़ यह समझने में मदद करती है कि धीमापन कितना था।
- **F74** (major, segment 106): “जिन्हें यहाँ ... के लिए परखा गया है” reads as though the difficulty periods themselves were tested. The English says the same block records and periods were reused to check for slower block arrivals and timestamp shifts at the reset. “ट्रांज़ैक्शन शुल्क” also adds a qualifier to “fees” that the English does not use.  
  Proposed fix: शुल्क और ब्लॉक आपूर्ति के अध्ययन के लिए पहली बार जुटाई गई ब्लॉक तालिका का यहाँ फिर से उपयोग किया गया है। उन्हीं ब्लॉकों के डेटा में, दो-दो सप्ताह की उन्हीं कठिनाई अवधियों के आधार पर, जाँचा गया कि रीसेट के समय ब्लॉक आने की रफ़्तार कम हुई या नहीं और टाइमस्टैम्प में बदलाव आया या नहीं।
- **F75** (major, segment 118): “हम पते कभी नहीं बेचते” leaves the privacy promise ambiguous: “पते” can mean postal addresses, while the English signup text refers to email addresses.  
  Proposed fix: हम ईमेल पते कभी नहीं बेचते।

## Minimal-diff review, 2026-12-28

Segments [2, 3, 15, 16, 27, 33, 44, 46, 48, 49, 50, 61, 72, 106, 211, 232] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The changed segments need to distinguish the times written on blocks from when blocks actually arrived, preserve the limits of the evidence, and state clearly what the subgroup percentages measure.

- **F76** (major, segment 2): “ब्लॉकों पर देर का समय” does not clearly refer to a recorded time later than expected, and the sentence does not clearly apply “मायने रखने लायक” to both findings.  
  Proposed fix: 2009 से 2026 तक बिटकॉइन की 235 दो-सप्ताह की अवधियों में हमें न तो औसतन इतना धीमापन मिला कि वह मायने रखता, न ही ब्लॉकों पर दर्ज समय औसतन अपेक्षा से इतने आगे थे कि वह अंतर मायने रखता।
- **F77** (critical, segment 2): “छोटे या इक्का-दुक्का प्रभाव संभव हैं” states that such effects are possible. The English states a limit of the evidence: the study cannot rule them out.  
  Proposed fix: छोटे या इक्का-दुक्का प्रभावों को ख़ारिज नहीं किया जा सकता।
- **F78** (major, segment 15): “वैसी ही तुलना” says the mid-period check used the same kind of comparison. The English does not specify that.  
  Proposed fix: हमने जिन अवधियों की जाँच की, उनमें अवधि के बीच की जाँच के आधार पर समायोजन करने के बाद हर दो सप्ताह का आखिरी दिन औसतन उससे सिर्फ़ 1.6% धीमा था, जितना उससे पहले के दिनों से अपेक्षित था। 5% धीमा होता, तो वह अंतर मायने रखता।
- **F79** (major, segment 16): “आखिरी ब्लॉक ... बाद का दर्ज था” can be read as saying the block itself was recorded later. “हमने ... माना था” also replaces a threshold the authors had stated with one they had merely considered meaningful.  
  Proposed fix: ब्लॉकों पर दर्ज समय अपेक्षा से कितने आगे थे? औसतन, हर दो सप्ताह के आखिरी ब्लॉक पर दर्ज समय अपेक्षा से 74 सेकंड आगे था। हमने कहा था कि अगर यह अंतर 600 सेकंड होता, तो वह मायने रखता।
- **F80** (major, segment 27): In standalone alt text, “ब्लॉक ... धीमे चले” can suggest slower processing rather than blocks arriving more slowly, and “आकार का अंदाज़ा” can be mistaken for an estimate of block size.  
  Proposed fix: जिन दो-सप्ताह की अवधियों की हमने जाँच की, उनमें 14वें दिन बिटकॉइन के ब्लॉक (लेनदेन के समूह) औसतन सामान्य से 1.4% धीमी रफ़्तार से आए। यह 14 दिनों में सबसे धीमा दिन था। डैश वाली रेखा सिर्फ़ रफ़्तार के अंतर का अंदाज़ा देती है।
- **F81** (major, segment 33): In standalone alt text, “ब्लॉक ... धीमे चले” can suggest slower processing rather than blocks arriving more slowly, and “आकार का अंदाज़ा” can be mistaken for an estimate of block size.  
  Proposed fix: जिन दो-सप्ताह की अवधियों की हमने जाँच की, उनमें 14वें दिन बिटकॉइन के ब्लॉक (लेनदेन के समूह) औसतन सामान्य से 1.4% धीमी रफ़्तार से आए। यह 14 दिनों में सबसे धीमा दिन था। डैश वाली रेखा सिर्फ़ रफ़्तार के अंतर का अंदाज़ा देती है।
- **F82** (critical, segment 46): “अवधि के रुझान के लगभग 1.5% के भीतर” can be read as giving the level as a share of the trend. The 1.5% is the approximate maximum deviation from the trend in either direction.  
  Proposed fix: हर दिन की माप और उस अवधि के रुझान के बीच का अंतर लगभग 1.5% के भीतर है।
- **F83** (critical, segment 46): “आखिरी दिन को ऊपर उठाता” makes the rise a definite consequence and leaves unclear what would rise. The English says the last day's measured value would tend to be higher.  
  Proposed fix: अगर रीसेट से पहले ब्लॉक धीमे आते, तो आम तौर पर आखिरी दिन का मान बढ़ता, हालाँकि ऐसी किसी भी बढ़त का कुछ हिस्सा सीधी रेखा में समा जाता है।
- **F84** (major, segment 48): “लिखा समय ... थोड़ा देर का था” is unclear as a chart title: it can suggest that the time was written late, rather than that the recorded time itself was slightly later than expected.  
  Proposed fix: जाँची गई दो-सप्ताह की अवधियों में बिटकॉइन के आखिरी ब्लॉक पर दर्ज समय औसतन अपेक्षा से थोड़ा आगे था
- **F85** (major, segment 49): “ब्लॉक अपेक्षा से ... बाद का था” can be read as actual lateness of the block. The seconds compare its recorded time with the expected time.  
  Proposed fix: जाँची गई दो-सप्ताह की अवधियों के आखिरी ब्लॉक पर दर्ज समय अपेक्षा से औसतन कितने सेकंड आगे था, वर्षों के समूह के अनुसार
- **F86** (major, segment 50): “दिखाती है कि क्या मायने रखता” does not make clear in standalone alt text that the line marks the size of a difference that would matter, not a measured result.  
  Proposed fix: 600 सेकंड पर डैश वाली रेखा उस अंतर को दिखाती है जो मायने रखता, अगर दर्ज समय अपेक्षा से इतना आगे होता।
- **F87** (major, segment 61): “दिखाती है कि क्या मायने रखता” does not make clear in standalone alt text that the line marks the size of a difference that would matter, not a measured result.  
  Proposed fix: 600 सेकंड पर डैश वाली रेखा उस अंतर को दिखाती है जो मायने रखता, अगर दर्ज समय अपेक्षा से इतना आगे होता।
- **F88** (major, segment 72): “बिंदीदार” describes a dotted line rather than a dashed one, and “जो आकार हमने पहले से तय किया था” can refer to the line's physical size rather than the 600-second difference set in advance.  
  Proposed fix: <b>इसे कैसे पढ़ें:</b> हर स्तंभ 600 सेकंड पर बनी डैश वाली रेखा से बहुत नीचे है। 600 सेकंड का यह अंतर हमने पहले से तय किया था।
- **F89** (major, segment 211): “युग ... ऊँचाई ... पर बाँटे गए हैं” reads as though the eras themselves were subdivided. The cutoffs are block heights used to assign each period to an era according to its first block.  
  Proposed fix: (कालखंडों की सीमाएँ 225,000, 500,000 और 700,000 की ब्लॉक ऊँचाइयों पर तय हैं। हर अवधि को उसके पहले ब्लॉक की ऊँचाई के अनुसार किसी कालखंड में रखा गया है, इसलिए यह कालखंड ब्लॉक 501,984 से 701,567 तक है)
- **F90** (critical, segment 211): “आखिरी दिन की औसत अधिकता 5.1% धीमी थी” makes the excess itself 5.1% slower. The percentage measures how much slower the last day was on average in the tested half.  
  Proposed fix: डेटा के जिस आधे हिस्से का परीक्षण किया गया, उसमें आखिरी दिन ब्लॉक आने की रफ़्तार रुझान से औसतन 5.1% धीमी थी (49 अवधियाँ)।
- **F91** (critical, segment 211): “वर्णनात्मक उपसमूह का औसत” calls the subgroup descriptive rather than the average, and “बिना अंतराल” does not clearly convey that no statistical interval is reported.  
  Proposed fix: यह उपसमूह का वर्णनात्मक औसत है। इसके लिए न कोई सांख्यिकीय अंतराल दिया गया है, न कोई परीक्षण किया गया है। यह पुष्टि करने वाला परिणाम नहीं है: प्रोटोकॉल सिर्फ़ समेकित अनुमान का परीक्षण करता है।
- **F92** (critical, segment 211): “अन्वेषण वाले हिस्से में वही युग 0.8% था” assigns 0.8% to the era itself rather than to the same last-day measure, and omits that the exploration data made up half the sample. The same omission recurs in “अन्वेषण-हिस्से” in the final sentence.  
  Proposed fix: अन्वेषण के लिए इस्तेमाल किए गए आधे डेटा में उसी कालखंड में आखिरी दिन ब्लॉक आने की रफ़्तार रुझान से औसतन 0.8% धीमी थी। अंतिम वाक्य में “अन्वेषण-हिस्से” की जगह “अन्वेषण के लिए इस्तेमाल किए गए आधे डेटा” लिखें।
- **F93** (major, segment 211): “अकेले युगों में शोर ज़्यादा होता है” makes statistical noise sound like a property of the eras rather than variability in the estimates for individual eras.  
  Proposed fix: अलग-अलग कालखंडों के अनुमानों में संयोग से होने वाला उतार-चढ़ाव ज़्यादा होता है।
- **F94** (major, segment 232): “मायने रखने लायक बड़ा होने (100%)” does not clearly identify 100% as the threshold against which each result is compared. It can read as if the result itself had to be 100%.  
  Proposed fix: डेटा के दोनों आधे हिस्सों के लिए दिखाया गया है कि हर परिणाम उस सीमा के कितना करीब था जहाँ उसका आकार मायने रखता। उस सीमा को 100% के रूप में दिखाया गया है।
