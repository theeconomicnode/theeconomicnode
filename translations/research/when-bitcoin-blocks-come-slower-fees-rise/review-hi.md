# Translation review: /hi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `be3783dc1b83cad0d5ed9f51aa132d612894de605b95552393bbe37e65b84889`; 28084 tokens in, 15033 out; about $0.10.

## Verdict

Only after the fixes below. The Hindi changes some statistical qualifiers and test criteria, obscures what several measurements refer to, and sometimes makes changes in fee rates sound like changes in the transactions themselves.

## Findings

- **F1** (major, segment 2): “सबसे ज़्यादा सस्ते छोर पर” does not clearly attach the largest change to fee rates, and “भरावट और पूल संकेंद्रण” leaves the two unresolved questions unnamed in this standalone description.  
  Proposed fix: 2016–2024 में, बिटकॉइन ब्लॉक कम रफ़्तार से आने पर शुल्क दरें बढ़ीं और अधिक रफ़्तार से आने पर घटीं। सबसे बड़ा बदलाव कम शुल्क दरों पर दिखा। ब्लॉक कितने भरे थे और माइनिंग पूलों में कितना संकेंद्रण था—इन दोनों का असर अनसुलझा रहा।
- **F2** (major, segment 8): “सबसे सस्ते लेनदेन सबसे ज़्यादा बदले” says the transactions themselves changed most, rather than the fee rates at the cheap end.  
  Proposed fix: <b>2016 से 2024 तक, जब ब्लॉक 10% धीमे आए, तब सामान्य शुल्क दर लगभग 36% अधिक थी, और सबसे कम शुल्क दरों वाले लेनदेन की शुल्क दरों में सबसे बड़ा बदलाव दिखा।</b>
- **F3** (major, segment 12): “सबसे सस्ते लेनदेन सबसे ज़्यादा हिले” makes the headline about transactions moving and leaves the percentages without a clear measure.  
  Proposed fix: <b>सबसे कम शुल्क दरों में सबसे बड़ा बदलाव:</b> बाज़ार के सस्ते छोर पर शुल्क दर लगभग 79% अधिक थी (<dfn>95% अंतराल</dfn>: 46% से 104%) और महँगे छोर पर लगभग 16% अधिक थी (<dfn>95% अंतराल</dfn>: 8% से 24%)।
- **F4** (major, segment 19): “हर ब्लॉक में सीमित मात्रा समाती है” does not identify what is limited and can suggest a limit on the amount transferred. “सैट” changes the fixed unit label “sats,” and “दस करोड़वाँ” uses the numbering convention the Hindi glossary excludes.  
  Proposed fix: हर ब्लॉक में लेनदेन के लिए सीमित जगह होती है। माइनर ज़्यादातर उन्हीं लेनदेन को शामिल करते हैं जो इस्तेमाल की गई जगह की प्रति इकाई सबसे ज़्यादा शुल्क देते हैं। इसी को <b>शुल्क दर</b> कहते हैं (इसे ब्लॉक में जगह की प्रति इकाई sats में मापा जाता है; एक sat, एक बिटकॉइन के 100 मिलियन बराबर हिस्सों में से एक है)।
- **F5** (major, segment 24): “बिंदीदार” describes a dotted line, not the dashed line the reader needs to identify.  
  Proposed fix: टूटी रेखा: नियमों का लक्ष्य, प्रतिदिन 144 ब्लॉक।
- **F6** (major, segment 26): “बिंदीदार” describes a dotted line, not the dashed line the reader needs to identify.  
  Proposed fix: टूटी रेखा: नियमों का लक्ष्य, प्रतिदिन 144 ब्लॉक।
- **F7** (major, segment 27): “बिंदीदार रेखा” points to the wrong line style, and “रेखा वे प्रतिदिन 144 ब्लॉक हैं” fails to say clearly what the line represents.  
  Proposed fix: टूटी रेखा नियमों का लक्ष्य दिखाती है: प्रतिदिन 144 ब्लॉक।
- **F8** (critical, segment 31): “किन खास हिस्सों पर कितना निर्भर है” says the range identifies which parts of the historical data the estimate depends on. The English says it describes how much the estimate depends on particular stretches, not which stretches matter.  
  Proposed fix: यह दायरा बताता है कि अनुमान इतिहास के खास हिस्सों पर कितना निर्भर है।
- **F9** (major, segment 38): “प्रतिदिन ब्लॉक में बदलाव” can read as a change in the blocks themselves. The horizontal axis measures the change in their daily count.  
  Proposed fix: क्षैतिज अक्ष: प्रतिदिन आने वाले ब्लॉकों की संख्या में बदलाव। ऊर्ध्वाधर अक्ष: माध्यिका शुल्क दर में बदलाव।
- **F10** (major, segment 49): “लेनदेन सबसे ज़्यादा हिले” reads as movement of the transactions, not the largest change in their fee rates.  
  Proposed fix: सबसे सस्ते लेनदेन की शुल्क दरों में सबसे बड़ा बदलाव
- **F11** (major, segment 50): “शुल्क बाज़ार एक कीमत नहीं है” does not convey that the market has multiple prices. “जगह के ... हिस्से द्वारा दी गई शुल्क दर” also makes the block space itself the payer.  
  Proposed fix: शुल्क बाज़ार में सभी लेनदेन एक ही दर नहीं देते। कुछ लेनदेन कम शुल्क देते हैं और इंतज़ार कर सकते हैं; कुछ जल्दी शामिल होने के लिए ज़्यादा शुल्क देते हैं। हमने प्रतिक्रिया तीन बिंदुओं पर मापी: सस्ते छोर पर (हर ब्लॉक की जगह के सबसे सस्ते दसवें हिस्से के लिए चुकाई गई शुल्क दर), बीच में, और महँगे छोर पर (सबसे महँगे दसवें हिस्से की शुल्क दर)।
- **F12** (major, segment 51): “सस्ता छोर कहीं ज़्यादा हिला” does not clearly state that the change was in the fee rate at that end of the market.  
  Proposed fix: सस्ते छोर पर शुल्क दर में कहीं ज़्यादा बदलाव आया।
- **F13** (major, segment 52): “सस्ता छोर सबसे ज़्यादा हिलता है” obscures what changes in this chart: the fee rate, not the market segment itself.  
  Proposed fix: शुल्क बाज़ार के सस्ते छोर पर शुल्क दर सबसे ज़्यादा बदलती है
- **F14** (critical, segment 53): “प्रतिदिन ब्लॉक में हर 1% वृद्धि” can be read as a 1% increase in a block rather than in the number of blocks arriving per day.  
  Proposed fix: प्रतिदिन आने वाले ब्लॉकों की संख्या में हर 1% वृद्धि पर शुल्क दर में बदलाव, शुल्क बाज़ार के तीन बिंदुओं पर, 2016–2024
- **F15** (critical, segment 68): “अगर कुछ थी भी” makes the existence of a response doubtful. “If anything, weaker” hedges the direction of the difference, not whether there was a response at all.  
  Proposed fix: दोनों मापों में अनुमान जगह सीमित करने वाले पूर्वानुमान की उलटी दिशा में थे: अधिक संकेंद्रित माइनिंग में प्रतिक्रिया कमज़ोर होने की ओर इशारा था।
- **F16** (major, segment 74): “संकेंद्रण (निम्न)” suggests a low-concentration group. The plotted result uses the lower-bound concentration measure.  
  Proposed fix: संकेंद्रण (निचली सीमा)
- **F17** (major, segment 75): “संकेंद्रण (उच्च)” suggests a high-concentration group. The plotted result uses the upper-bound concentration measure.  
  Proposed fix: संकेंद्रण (ऊपरी सीमा)
- **F18** (major, segment 80): “संकेंद्रण (निम्न)” suggests a low-concentration group rather than the lower-bound concentration measure.  
  Proposed fix: संकेंद्रण (निचली सीमा)
- **F19** (major, segment 81): “संकेंद्रण (उच्च)” suggests a high-concentration group rather than the upper-bound concentration measure.  
  Proposed fix: संकेंद्रण (ऊपरी सीमा)
- **F20** (critical, segment 83): “उच्च माप पूरी तरह ... निम्न माप शून्य को पार करता है” obscures both the distinction between the two concentration measures and the fact that it is their intervals, not their point estimates, that lie on one side of or cross zero.  
  Proposed fix: संकेंद्रण के लिए हमारे नियम के मुताबिक दोनों मापों के नतीजों का एक-दूसरे से मेल खाना ज़रूरी था। ऊपरी सीमा वाले माप का पूरा अंतराल शून्य के दाईं ओर है (कमज़ोर प्रतिक्रिया, जो जगह सीमित करने वाले पूर्वानुमान के उलट है), लेकिन निचली सीमा वाले माप का अंतराल शून्य के दोनों ओर है। इसलिए यह सवाल भी अनसुलझा है।
- **F21** (critical, segment 87): “टिकी होने से” reads as a causal explanation, while the English describes the conditions under which no clear response was observed. “न्यूनतम सीमा ही ... कारण थी” also risks limiting the disclaimer to whether the floor was the sole cause.  
  Proposed fix: उस अवधि में कीमतें न्यूनतम सीमा पर टिकी थीं और माध्यिका शुल्क में ब्लॉकों की रफ़्तार के प्रति कोई साफ़ प्रतिक्रिया नहीं दिखी (अवधियों के 26 जोड़े; रफ़्तार में हर 1% बदलाव पर लगभग 0% प्रतिक्रिया)। अनुमान अनिश्चित है (लगभग −1 से +1), और 26 में से 24 जोड़े 2025 के हैं। इससे न तो यह पता चलता है कि शुल्क में प्रतिक्रिया हो ही नहीं सकती थी, न यह कि प्रतिक्रिया सपाट रहने की वजह न्यूनतम सीमा थी।
- **F22** (major, segment 91): “कौन-सा पूल ब्लॉक मिला” can read as asking which pool block was found. The limitation concerns identifying the pool that found a block.  
  Proposed fix: <b>किस पूल ने ब्लॉक खोजा।</b> इसका पता उन लेबलों से चलता है जो पूल खुद लिखते हैं, और कुछ ब्लॉकों में कोई लेबल नहीं होता। हम अटकल लगाने के बजाय इस अनिश्चितता की सीमाएँ आँकते हैं।
- **F23** (major, segment 94): “सामान्य दुर्लभता” and “जब ब्लॉक दुर्लभ होते हैं” suggest that blocks are rare objects. The explanation is ordinary economic scarcity: fewer blocks mean less space to bid for.  
  Proposed fix: सबसे सरल व्याख्या आपूर्ति की सामान्य कमी है: जब कम ब्लॉक आते हैं, तो बोली लगाने वाले कम जगह के लिए होड़ करते हैं और कीमतें बढ़ती हैं। सबसे बड़ी बढ़ोतरी उनके लिए होती है जो पहले सबसे कम चुका रहे थे।
- **F24** (major, segment 95): “कीमत में उछाल” restricts the example to an upward price move. A price swing can be in either direction.  
  Proposed fix: जैसे कीमत में उतार-चढ़ाव के दौरान गतिविधि का अचानक बढ़ना
- **F25** (critical, segment 98): “दुर्लभ वस्तु” suggests rarity rather than limited supply, and “तेज़ी से प्रतिक्रिया देती है” can mean that prices respond quickly. The study measures a large response, not how quickly it occurs.  
  Proposed fix: ब्लॉक में जगह सीमित आपूर्ति वाली वस्तु की तरह है: उसकी आपूर्ति में बदलाव होने पर उसकी कीमत में बड़ा बदलाव आता है।
- **F26** (major, segment 101): “संचालन-योग्य पूर्वानुमान” reads as an actionable forecast rather than a testable implication of the capacity-restriction hypothesis. “दो आवंटन परिदृश्यों” also leaves it unclear what is assigned.  
  Proposed fix: यह अध्ययन 2016 से 2024 तक की हर दो सप्ताह की अवधि में शुल्क बाज़ार के तीन बिंदुओं पर आपूर्ति–शुल्क संबंध को मापता है। यह ब्लॉक में जगह सीमित करने की परिकल्पना से निकले एक मापने योग्य पूर्वानुमान की भी जाँच करता है: पूल संकेंद्रण अधिक होने पर प्रतिक्रिया ज़्यादा मज़बूत होगी। जिन ब्लॉकों का पूल तय नहीं हो सका, उन्हें माइनरों से जोड़ने के दो परिदृश्यों में इसे परखा गया, लेकिन सवाल अनसुलझा रहा।
- **F27** (major, segment 104): “शुल्क की न्यूनतम सीमा बाँधती है” is a literal rendering that does not tell the reader when the floor is binding: when it keeps fee rates from falling further.  
  Proposed fix: जब न्यूनतम सीमा की वजह से शुल्क दरें और नीचे नहीं जातीं, तो ब्लॉक में कितनी जगह खाली रहती है, और उस सीमा से ज़्यादा शुल्क कौन देता है?
- **F28** (major, segment 107): “जब ब्लॉक धीमे आ रहे हों” loses the preceding stretch of slow arrivals in “have been coming slowly.” “ज़्यादा देने की उम्मीद रखें” can also read as hoping to pay more rather than expecting it.  
  Proposed fix: अगर आप ऐसे समय बिटकॉइन भेजते हैं जब कुछ समय से ब्लॉक धीमी रफ़्तार से आ रहे हों, तो ज़्यादा शुल्क चुकाने के लिए तैयार रहें, खासकर अगर आप आम तौर पर न्यूनतम शुल्क देते हैं।
- **F29** (major, segment 110): “सैट प्रति वर्चुअल बाइट” translates the fixed unit label “sats,” which the glossary requires to remain unchanged.  
  Proposed fix: वह शुल्क जो कोई लेनदेन ब्लॉक में इस्तेमाल की गई जगह की हर इकाई के लिए देने को तैयार होता है, जिसे sats प्रति वर्चुअल बाइट में मापा जाता है। समान शुल्क दर पर बड़े लेनदेन का कुल शुल्क ज़्यादा होता है।
- **F30** (critical, segment 113): “साबित होता है” raises the evidentiary bar from showing to proving. That changes what the answer “No” denies.  
  Proposed fix: क्या इससे पता चलता है कि माइनर ब्लॉक में जगह रोककर रखते हैं?
- **F31** (critical, segment 116): “बहुत कम गुंजाइश रही होगी” sounds like a likely explanation. The English says only that limited room to respond was possible.  
  Proposed fix: बाज़ार के बीच में शुल्क ज़्यादातर न्यूनतम सीमा पर रहे। संभव है कि उस स्तर पर आपूर्ति में बदलाव के साथ शुल्क बदलने की गुंजाइश कम रही हो।
- **F32** (critical, segment 135): “मानक की ऊपरी सीमा &lt; −0.5” makes the cutoff sound like an upper bound belonging to the standard. The upper bound belongs to the estimate's interval and is compared against the cutoff.  
  Proposed fix: H1 माध्यिका ढलान -2.89 (95% अंतराल: -3.62 से -1.82; निर्णय का मानदंड: अंतराल की ऊपरी सीमा &lt; −0.5): <b>समर्थित</b>।
- **F33** (critical, segment 137): “पहले से तय सस्ते-छोर वाले परिणाम” suggests the researchers fixed the result in advance. It was the test that was specified in advance; the result was supported when the test was run. “सीमित किया गया” also presents the cheap-end result as a restriction on the relationship rather than a qualification of the conclusion.  
  Proposed fix: भरावट वाला वाक्य हटा दिया गया है क्योंकि H2 समर्थित नहीं है। निष्कर्ष में आपूर्ति और शुल्क दरों का संबंध बताया गया है, साथ ही यह भी कि सस्ते छोर पर अधिक मज़बूत प्रतिक्रिया के लिए पहले से निर्दिष्ट परीक्षण (H1b) का परिणाम समर्थित था।
- **F34** (critical, segment 141): “सत्र 1–3 देखे जाने के बाद” can mean after watching the sessions, and “अंधे तरीके से तय नहीं” can mean the thresholds were not chosen arbitrarily. The disclosure is that the exploration results had already been seen when the thresholds were set.  
  Proposed fix: <b>खोजबीन के बाद तय किए गए मानदंड:</b> आर्थिक रूप से मायने रखने वाले असर की सीमाएँ (H1 के लिए −0.5; H2 और H3 के लिए ढलान का 25%) खोजबीन के सत्र 1–3 के नतीजे देखने के बाद तय की गईं। उनका आधार यह था कि कितना बड़ा असर आर्थिक व्याख्या बदल देता, लेकिन उन्हें तय करते समय खोजबीन के नतीजे पहले से मालूम थे।
- **F35** (major, segment 144): “भौतिक मज़बूती” makes “material strengthening” sound physical. The one-sided rule concerns an increase in the response large enough to matter.  
  Proposed fix: H2 का नियम एकतरफ़ा है (ब्लॉक अधिक भरे होने पर प्रतिक्रिया का इतनी मज़बूत होना कि बदलाव आर्थिक रूप से मायने रखे)।
- **F36** (major, segment 145): “पुनर्मूल्यांकन” suggests reassessing fees, not changing them. “पुष्ट शुल्क दरों” makes the rates themselves sound confirmed; the confirmation applies to transactions.  
  Proposed fix: <b>अपरीक्षित विकल्प:</b> वॉलेट की डिफ़ॉल्ट शुल्क दरें और उनमें बदलाव, एक्सचेंजों में लेनदेन की बैचिंग और सेवाओं की माँग, शुल्क बढ़ाना और पैकेज चयन, तथा SegWit जैसे प्रोटोकॉल बदलाव, पुष्ट लेनदेन की शुल्क दरों के मिश्रण या एक ब्लॉक की क्षमता को बदल सकते हैं। इनमें से कुछ का असर मुख्यतः कम शुल्क दरों वाले छोर पर पड़ सकता है।
- **F37** (major, segment 146): “लगभग 16 सप्ताह के ब्लॉक” can be mistaken for Bitcoin blocks rather than stretches used in resampling. “मॉडल और सीमाएँ चुनने को ... ठीक नहीं करता” also obscures the limitation: resampling does not correct for the effect of making those choices after exploring the same data.  
  Proposed fix: <b>अंतरालों को कैसे पढ़ें:</b> ये दिखाते हैं कि अनुमान ऐतिहासिक डेटा के खास हिस्सों (लगभग 16 सप्ताह के खंडों) पर कितने निर्भर हैं। हर पात्र अवधि शामिल है, इसलिए ये किसी व्यापक सांख्यिकीय समष्टि से नमूना लेने पर मिलने वाले अंतराल नहीं हैं। उसी ऐतिहासिक डेटा की खोजबीन के बाद मॉडल और निर्णय-सीमाएँ चुनने के असर की भरपाई भी पुनर्नमूनाकरण नहीं करता।
- **F38** (major, segment 147): “केवल खोजबीन की दिशा” sounds like the direction the exploration took. The label qualifies the direction of the estimated effect as exploratory only. “ढीले” does not clearly identify the less-full group.  
  Proposed fix: <b>ब्लॉकों का भराव: अनुमान की दिशा केवल खोजबीन के तौर पर:</b> बिंदु अनुमान (अधिक भरे: -3.39, कम भरे: -1.98) उसी दिशा में हैं जिसका पूर्वानुमान सामान्य प्रतिस्पर्धा से निकलता है, जैसा खोजबीन में भी दिखा था।
- **F39** (critical, segment 150): “प्रतिदिन ब्लॉक के प्रति लॉग बिंदु पर ... चली” obscures the units of the main finding: log points of fee-rate change per log point of change in the daily block count.  
  Proposed fix: <span class="fmeta"><a href="#finding-F1">F1</a> · अवलोकन · <b>समर्थित</b></span><br>2016–2024 में, कीमत के प्रतिफल को ध्यान में रखने पर, लगातार कठिनाई अवधियों के बीच प्रतिदिन आने वाले ब्लॉकों की संख्या में प्रति लॉग बिंदु बदलाव के साथ ब्लॉकों की माध्यिका शुल्क दर में -2.89 लॉग बिंदु का बदलाव था (-3.62 से -1.82)।
- **F40** (critical, segment 152): “अधिक भरी घटा ढीली अवधियों का ढलान” reads as subtracting the periods, then taking a slope. The finding subtracts the slope of one group of periods from the slope of the other.  
  Proposed fix: <span class="fmeta"><a href="#finding-N1">N1</a> · वर्गीकरण · <b>अनसुलझा</b></span><br>अधिक भराव वाली अवधियों की ढलान में से कम भराव वाली अवधियों की ढलान घटाने पर मिला अंतर, माध्यिका ढलान के हिस्से के रूप में: -49% (-144% से +14%)।
- **F41** (critical, segment 164): “माध्यिका पूर्ण-ब्लॉक हिस्सेदारी (≥ 3,998,000 WU)” makes the weight cutoff look like a cutoff for the median share. It defines which individual blocks count as full; the median of that share defines the split between periods.  
  Proposed fix: H2: ढलान(अधिक भराव वाली अवधियाँ) − ढलान(कम भराव वाली अवधियाँ), |माध्यिका ढलान| के हिस्से के रूप में। अवधियों को परीक्षण विंडो में भरे ब्लॉकों के अनुपात की माध्यिका पर बाँटा गया; किसी ब्लॉक को भरा तभी गिना गया जब उसका भार ≥ 3,998,000 WU था। समर्थित यदि ऊपरी सीमा ≤ −25%; अन्य वर्ग प्रोटोकॉल में।
- **F42** (critical, segment 167): “भौतिक प्रतिबंध दिशा” and “भौतिक अंतःक्रिया” turn a magnitude criterion into a physical one. The rule concerns whether the interaction is large enough to matter and whether it points in the direction predicted by restriction.  
  Proposed fix: “भौतिक प्रतिबंध दिशा” की जगह “जगह सीमित करने वाले पूर्वानुमान की दिशा में हों और असर इतना बड़ा हो कि मायने रखे”; “कोई भौतिक अंतःक्रिया न हो” की जगह “अंतःक्रिया इतनी बड़ी न हो कि मायने रखे”।
- **F43** (critical, segment 172): “निरपेक्ष” can mean absolute values, which is incompatible with the negative endpoint. Here “absolute” means the difference is on the original slope scale, not expressed as a share. “HC1 सामान्य अंतराल” can also mean ordinary intervals instead of intervals based on the normal distribution.  
  Proposed fix: <b>HC1 सामान्य-वितरण आधारित अंतराल:</b> माध्यिका ढलान -3.56 से -2.22; भरावट का अंतर -2.82 से 0.01 (ढलान के मूल पैमाने पर);
- **F44** (critical, segment 173): “कोई भौतिक अंतर नहीं” misstates the result class as no physical difference. The class concerns whether the difference is large enough to matter, and does not establish that the difference is zero.  
  Proposed fix: वर्ग "कोई ऐसा अंतर नहीं जो व्यावहारिक रूप से मायने रखे"।
- **F45** (critical, segment 182): “साझा नियंत्रण वाले पूलों” can mean pools that are each jointly controlled. The limitation concerns distinct pools that are under the same control and may therefore be counted separately.  
  Proposed fix: इनमें से कोई भी परिदृश्य न तो गलत लेबल वाले टैग का हिसाब रखता है, न अलग-अलग पूलों के एक ही नियंत्रण में होने का।
- **F46** (major, segment 183): “आपूर्ति के माप के रूप में प्रतिदिन उपयोग किया गया ब्लॉक भार” can mean the measure was used daily. “Per day” applies to the amount of block weight actually used.  
  Proposed fix: <b>व्याख्या से बाहर:</b> ब्लॉकों में प्रतिदिन इस्तेमाल हुए भार को आपूर्ति का माप मानना। यह भार माँग से तय होता है, इसलिए उससे आपूर्ति के बारे में उपयोगी जानकारी नहीं मिलती। इस माप को खोजबीन के दौरान दर्ज किया गया था।
- **F47** (critical, segment 185): In “उस दायरे से तीखी है, जिसे ... नौ वर्षों की हर कठिनाई अवधि पर मापा गया है,” the relative clause attaches the nine-year measurement to Buterin's range rather than to this study's slope.  
  Proposed fix: हमारी माध्यिका ढलान 2.9 (लगभग 0.35 की लोच के बराबर) है, जो उस दायरे से अधिक तीखी है। हमने इसे दो प्रकरणों के बजाय नौ वर्षों की हर कठिनाई अवधि के आधार पर मापा और सस्ते व महँगे छोर को अलग-अलग मापा।
- **F48** (critical, segment 185): “हर 1% अधिक प्रभावी ब्लॉक आकार” can mean a more effective block size, rather than a 1% increase in effective size. “छोटे उतार-चढ़ाव” changes “short” from duration to magnitude, losing the contrast with the earlier study's long-run change.  
  Proposed fix: उन्हें प्रभावी ब्लॉक आकार में हर 1% वृद्धि पर लगभग 7.7% कम शुल्क मिलता है। यह क्षमता में दीर्घकालिक बदलाव है, न कि ब्लॉक आने की रफ़्तार में वे अल्पकालिक उतार-चढ़ाव जिनका हम उपयोग करते हैं। शुल्क का माप भी अलग है (USD प्रति KB)।
- **F49** (major, segment 185): “आंशिक रूप से खाली ब्लॉक” drops “left” from the cited observation: blocks were left partly empty while transactions were waiting.  
  Proposed fix: वे दिखाते हैं कि लेनदेन इंतज़ार में थे, फिर भी कुछ ब्लॉक आंशिक रूप से खाली छोड़े गए थे
- **F50** (major, segment 186): “संचालन-योग्य पूर्वानुमान” reads as an actionable forecast rather than a testable implication of the capacity-restriction hypothesis. “दो आवंटन परिदृश्यों” also leaves it unclear what is assigned.  
  Proposed fix: यह अध्ययन 2016 से 2024 तक की हर दो सप्ताह की अवधि में शुल्क बाज़ार के तीन बिंदुओं पर आपूर्ति–शुल्क संबंध को मापता है। यह ब्लॉक में जगह सीमित करने की परिकल्पना से निकले एक मापने योग्य पूर्वानुमान की भी जाँच करता है: पूल संकेंद्रण अधिक होने पर प्रतिक्रिया ज़्यादा मज़बूत होगी। जिन ब्लॉकों का पूल तय नहीं हो सका, उन्हें माइनरों से जोड़ने के दो परिदृश्यों में इसे परखा गया, लेकिन सवाल अनसुलझा रहा।

## Could not verify

- Segment 167: The supplied English does not unambiguously specify whether one bound classified as “opposite” and the other as “no material interaction” together count as “not supported,” or whether both must be in the same class. The full P020 decision rule was not supplied.
