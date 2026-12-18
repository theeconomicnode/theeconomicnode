# Translation review: /hi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `9f7af7025cbb2786b3a7714eb3da454c8316889aa8278e7c62bb17bd77637314`; 28577 tokens in, 15243 out; about $0.10.

## Verdict

Only after the fixes below. The Hindi version sometimes blurs the distinction between a measured timestamp offset and deliberate manipulation. It also needs corrections to the calculation, decision rules, and reproducibility disclosures, as well as to several chart descriptions.

## Findings

- **F1** (major, segment 1): “माइनिंग रीसेट” omits “Bitcoin’s,” so the standalone title no longer identifies the system studied.  
  Proposed fix: बिटकॉइन का माइनिंग रीसेट माइनरों को लुभाता है। उसका फ़ायदा उठाने का कोई संकेत नहीं
- **F2** (critical, segment 2): “घड़ी धीमी करते या खिसकाते हैं” makes both actions changes to the clock; the first is slowing mining. “छोटे या अकेले प्रभाव खारिज नहीं” also blurs the limitation that small or isolated effects cannot be ruled out.  
  Proposed fix: 2009 से 2026 तक ऐसा कोई प्रमाण नहीं मिला कि बिटकॉइन माइनरों ने अगले रीसेट में माइनिंग की कठिनाई घटाने के लिए माइनिंग की रफ़्तार कम की या घड़ी का समय आगे किया। छोटे या इक्का-दुक्का प्रभावों की संभावना से इनकार नहीं किया जा सकता।
- **F3** (major, segment 5): “पिछले दो सप्ताह कितने लंबे चले” reads as the duration of two fixed calendar weeks. “आसान माइनिंग हर माइनर में बँटती है” suggests that mining is divided up, rather than that it becomes easier for everyone.  
  Proposed fix: “इस आधार पर कि पिछली लगभग दो सप्ताह की अवधि पूरी होने में कितना समय लगा”; “ऐसा करने वाला माइनर इनाम पाने के अपने मौके गँवाता है, जबकि उसके बाद माइनिंग हर माइनर के लिए आसान हो जाती है।”
- **F4** (critical, segment 8): “मुश्किल से ही खिसकाया गया” can mean the time was hard to move or was moved only rarely. The result concerns the small magnitude of the offset, not the difficulty or frequency of manipulating timestamps.  
  Proposed fix: और दर्ज समय में आगे की ओर बहुत मामूली खिसकाव था।
- **F5** (critical, segment 12): “खिसकाने का कोई उल्लेखनीय प्रमाण नहीं” shifts the qualification from the size of the offset to the strength of the evidence. “उस जगह के हमारे अनुमान” also obscures the comparison with an estimated time.  
  Proposed fix: <b>घड़ी के समय में मायने रखने वाला खिसकाव नहीं:</b> अवधि का आखिरी टाइमस्टैम्प हमारे उस अनुमान से औसतन 74 सेकंड बाद का था जो हमने खिसकाव न होने की स्थिति के लिए लगाया था। यह मायने रखने वाले 600 सेकंड का लगभग आठवाँ हिस्सा है। यह छोटा खिसकाव मापा जा सकता है, लेकिन यह समन्वित हेरफेर का प्रमाण नहीं है।
- **F6** (critical, segment 14): “अकेली हेरफेर” does not clearly convey isolated instances of manipulation, which the study cannot detect.  
  Proposed fix: हेरफेर के इक्का-दुक्का मामले
- **F7** (major, segment 21): “अपने ही ब्लॉक छोड़ देता है” sounds as though the miner abandons blocks it already has. “अकेले काम करके आगे निकल सकता है” can mean mining solo and overtaking competitors, rather than gaining on net by switching off without others doing so.  
  Proposed fix: “मशीनें बंद करने वाला माइनर तब तक नए ब्लॉक पाने के अपने मौके गँवाता है, जब तक उसकी मशीनें बंद रहती हैं।” और “एक मॉडल के अनुसार, पर्याप्त बड़ा माइनर अकेले मशीनें बंद करने पर भी कुल मिलाकर फ़ायदे में रह सकता है।”
- **F8** (major, segment 22): “मिलकर रुकने” and “अकेले रुकने” narrow “holding back” to stopping altogether. The comparison also applies when competitors merely restrain their activity.  
  Proposed fix: यही पहेली हर उस जगह दिखती है जहाँ सभी प्रतिस्पर्धी मिलकर अपनी गतिविधि घटाएँ तो सबको लाभ हो सकता है, लेकिन अकेले ऐसा करने की कीमत हर प्रतिस्पर्धी को खुद चुकानी पड़ती है।
- **F9** (major, segment 24): “आखिरी दिन ... ज़्यादा लंबा चलता” sounds like a claim about the length of a calendar day rather than the time needed to mine that day's blocks.  
  Proposed fix: अगर कई माइनर रफ़्तार घटाते, तो अवधि के आखिरी दिन के ब्लॉक आने में उससे पहले के दिनों के मुकाबले ज़्यादा समय लगता।
- **F10** (critical, segment 25): “तारीख़” means a calendar date here, but the rule and the two-hour bound concern the block's timestamp.  
  Proposed fix: “किसी ब्लॉक की तारीख़” → “किसी ब्लॉक का टाइमस्टैम्प”; “अवधि के आखिरी ब्लॉक की तारीख़” → “अवधि के आखिरी ब्लॉक का टाइमस्टैम्प”।
- **F11** (major, segment 26): “रखो” and “गिराते जाओ” turn a description into direct instructions. “तारीख़” also suggests calendar dates, although the comparison concerns timestamps.  
  Proposed fix: आदेशात्मक “रखो” की जगह वर्णनात्मक “रखे जाते हैं” या “रखा जाता है” और “गिराते जाओ” की जगह “गिरती जाती है” लिखें। “तारीख़” की जगह “टाइमस्टैम्प” लिखें।
- **F12** (major, segment 30): “टाइमस्टैम्प खिसकाया गया” presents the measured offset as an action performed on the timestamp. “बिंदीदार” also misidentifies the dashed reference line as dotted.  
  Proposed fix: “आखिरी टाइमस्टैम्प का खिसकाव +74 सेकंड (+18 से +132 सेकंड)” और “डैश वाली रेखा 100% दर्शाती है।”
- **F13** (major, segment 33): “खिसकाया गया” makes the confirmation label sound like evidence of an act rather than the name of the measured offset.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का खिसकाव, पुष्टि:</tspan> +74 सेकंड (+18 से +132 सेकंड)
- **F14** (major, segment 35): “खिसकाया गया” makes the exploration label sound like evidence of an act rather than the name of the measured offset.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का खिसकाव, अन्वेषण वाला आधा हिस्सा:</tspan> −48 सेकंड (−103 से +5 सेकंड)
- **F15** (major, segment 36): “टाइमस्टैम्प खिसकाया गया” presents the measured offset as an action performed on the timestamp. “बिंदीदार” also misidentifies the dashed reference line as dotted.  
  Proposed fix: “आखिरी टाइमस्टैम्प का खिसकाव +74 सेकंड (+18 से +132 सेकंड)” और “डैश वाली रेखा 100% दर्शाती है।”
- **F16** (major, segment 39): “खिसकाया गया” makes the confirmation label sound like evidence of an act rather than the name of the measured offset.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का खिसकाव, पुष्टि:</tspan> +74 सेकंड (+18 से +132 सेकंड)
- **F17** (major, segment 41): “खिसकाया गया” makes the exploration label sound like evidence of an act rather than the name of the measured offset.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का खिसकाव, अन्वेषण वाला आधा हिस्सा:</tspan> −48 सेकंड (−103 से +5 सेकंड)
- **F18** (major, segment 42): “बिंदीदार रेखा” misidentifies the dashed line that readers use to interpret the 100% threshold.  
  Proposed fix: 100% पर डैश वाली रेखा
- **F19** (major, segment 52): “खिसकाया गया” labels the table entry as an act rather than a measure of the offset.  
  Proposed fix: आखिरी टाइमस्टैम्प का खिसकाव (सेकंड)
- **F20** (major, segment 58): “खिसकाया गया” labels the table entry as an act rather than a measure of the offset.  
  Proposed fix: आखिरी टाइमस्टैम्प का खिसकाव (सेकंड)
- **F21** (major, segment 67): The alt text says only “चार्ट,” omitting that it is a line chart, and calls the dashed 5% marker “बिंदीदार.”  
  Proposed fix: “चार्ट:” → “रेखा चार्ट:”; “डैश वाली रेखा 5% धीमेपन को दर्शाती है।”
- **F22** (major, segment 73): The alt text says only “चार्ट,” omitting that it is a line chart, and calls the dashed 5% marker “बिंदीदार.”  
  Proposed fix: “चार्ट:” → “रेखा चार्ट:”; “डैश वाली रेखा 5% धीमेपन को दर्शाती है।”
- **F23** (major, segment 79): “कंप्यूटिंग शक्ति के बढ़ने को ध्यान में रखती है” can imply that growth in computing power was established and separately accounted for; the fitted line allows for that possibility. “बिंदीदार” also misidentifies the dashed threshold line.  
  Proposed fix: “इससे अवधि के दौरान कंप्यूटिंग शक्ति में संभावित बढ़ोतरी का असर रुझान में समा सकता है” और “5% पर डैश वाली रेखा परीक्षण की तय सीमा है, जो केवल तुलना के लिए दिखाई गई है।”
- **F24** (critical, segment 85): “आखिरी ब्लॉक की तारीख़” refers to a calendar date rather than a time measured in seconds. “सहायक अवलोकन” can imply corroborating evidence; the English calls it a side observation.  
  Proposed fix: “अवधि के आखिरी ब्लॉक का टाइमस्टैम्प औसतन अपेक्षा से 74 सेकंड बाद का था (सबसे अधिक संभावना है कि खिसकाव 18 से 132 सेकंड के बीच था)।” और “यह एक छोटा, गौण अवलोकन है, समन्वित हेरफेर का प्रमाण नहीं।”
- **F25** (major, segment 89): “बिंदीदार रेखा” misidentifies the dashed 600-second reference line in the alt text.  
  Proposed fix: डैश वाली रेखा 600 सेकंड दर्शाती है।
- **F26** (major, segment 100): “बिंदीदार रेखा” misidentifies the dashed 600-second reference line in the alt text.  
  Proposed fix: डैश वाली रेखा 600 सेकंड दर्शाती है।
- **F27** (major, segment 111): “बिंदीदार” misidentifies the dashed line. “पहले वाले आधे हिस्से” can also be read as the chronologically earlier periods, rather than the half explored first.  
  Proposed fix: “डैश वाली रेखा 600 सेकंड को दर्शाती है।” और “जिस आधे हिस्से का पहले अन्वेषण किया गया था, उसमें अलग-अलग कालखंडों के आँकड़े इससे अलग थे।”
- **F28** (critical, segment 123): “किसी का घड़ी बदलना” can mean replacing a clock, not changing its time. “आखिरी ब्लॉक में आने वाला ... उससे निकलने वाला” obscures which two intervals can move the measure without a clock change.  
  Proposed fix: टाइमस्टैम्प में इस छोटे खिसकाव का मतलब यह नहीं कि किसी ने घड़ी का समय बदला। पिछले ब्लॉक से आखिरी ब्लॉक तक का अंतराल लंबा हो, या आखिरी ब्लॉक से अगले ब्लॉक तक का अंतराल छोटा हो, तो माप बढ़ता है। अवधि की सीमा पर माइनिंग सॉफ़्टवेयर या पूलों की प्रथाओं से इनमें से कोई भी स्थिति बन सकती है।
- **F29** (critical, segment 124): “मापा गया इरादा” substitutes intent for motive. The limitation is that the proposed explanation does not measure what motivated miners.  
  Proposed fix: सामूहिक कार्रवाई की समस्या एक संभावित व्याख्या है कि हमें इससे बड़ा प्रभाव क्यों नहीं दिखता। इससे माइनरों की प्रेरणा का माप नहीं मिलता।
- **F30** (major, segment 127): “एक साझा इनाम देता है” reads as an actual payout by the rule, potentially confused with a block reward. The English describes an incentive: a shared gain if miners slow down together, at an individual cost to those who do.  
  Proposed fix: बिटकॉइन के कठिनाई नियम के तहत माइनर मिलकर रफ़्तार घटाएँ तो लाभ सभी माइनरों को मिलता है, लेकिन उसकी कीमत रफ़्तार घटाने वाले माइनर खुद चुकाते हैं।
- **F31** (critical, segment 128): “अकेली हेरफेर” does not clearly preserve the limitation about isolated instances of manipulation.  
  Proposed fix: इनसे हेरफेर के इक्का-दुक्का मामलों या पहले से तय सीमाओं से छोटे प्रभावों की संभावना खारिज नहीं होती।
- **F32** (critical, segment 130): “एक अकेले माइनर या पूल की अकेली हेरफेर” obscures the distinction between who might act and the isolated nature of the manipulation.  
  Proposed fix: यह किसी एक माइनर या पूल द्वारा की गई हेरफेर के इक्का-दुक्का मामलों या पहले से तय सीमाओं से छोटे प्रभावों की संभावना खारिज नहीं कर सकता।
- **F33** (critical, segment 131): “अकेले काम करने वाला कोई पूल” can mean a pool simply working on its own, and “एक-दूसरे को काटने वाले कई पूल” does not identify what cancels out: the effects of their actions.  
  Proposed fix: किसी एक पूल की अपने स्तर पर की गई कार्रवाई, या कई पूलों की ऐसी कार्रवाइयाँ जिनके असर एक-दूसरे को रद्द कर दें, इस माप में नहीं दिखेंगी।
- **F34** (major, segment 132): “कीमतों का गिरना” broadens “price crashes” to any price decline.  
  Proposed fix: कीमतों में भारी गिरावट, आउटेज और मौसमी शटडाउन अवधि के हर दिन के माप में शोर जोड़ते हैं, आखिरी दिन के माप में भी।
- **F35** (critical, segment 134): “पड़ोसी अवधियाँ साथ-साथ चलती हैं” can suggest periods running simultaneously rather than dependence between measurements from successive periods.  
  Proposed fix: अगर लगातार आने वाली अवधियों के माप एक साथ बढ़ते या घटते हैं, तो वास्तविक अनिश्चितता का दायरा कुछ अधिक होगा।
- **F36** (major, segment 136): “वहाँ समय कारण था” and “खुद समय को आकार देते हैं” make the comparison about time in general rather than the timing of blocks.  
  Proposed fix: वहाँ ब्लॉकों के आने की रफ़्तार कारण थी। यहाँ सवाल था कि क्या माइनर खुद ब्लॉकों के समय पर असर डालते हैं।
- **F37** (major, segment 137): “कौन कार्रवाई कर सकता है” asks who is able to act and could even suggest who should intervene. The English asks who might be engaging in the behavior despite its absence from the average.  
  Proposed fix: इससे एक ज़्यादा दिलचस्प सवाल बचता है: कौन-से माइनर ऐसा कर रहे हो सकते हैं, भले ही उनका असर औसत में न दिखे?
- **F38** (major, segment 142): “आने देता है” says the rule permits blocks to arrive about every ten minutes; the English says it helps maintain that pace.  
  Proposed fix: कठिनाई रीसेट उन नियमों में से एक है जो ब्लॉक आने की रफ़्तार लगभग हर दस मिनट में एक ब्लॉक बनाए रखते हैं।
- **F39** (major, segment 145): “अपने ही ब्लॉक छोड़ देते हैं” suggests giving up existing blocks. “अकेले काम करके” can mean mining solo, rather than being the only miner to switch off.  
  Proposed fix: जो माइनर मशीनें बंद करते हैं, वे उनके बंद रहने तक नए ब्लॉक पाने के अपने मौके गँवाते हैं, और लाभ का ज़्यादातर हिस्सा बाकी सबको मिलता है। एक मॉडल के अनुसार, पर्याप्त बड़ा माइनर अकेले मशीनें बंद करने पर भी कुल मिलाकर फ़ायदे में रह सकता है।
- **F40** (critical, segment 147): “पूरे इतिहास” implies exhaustive historical coverage. “औसत धक्का” also leaves it unclear that the finding concerns the magnitude of the average offset.  
  Proposed fix: हमने बिटकॉइन के इतिहास में सामान्य व्यवहार देखा और औसतन इतना खिसकाव नहीं पाया जो मायने रखता हो।
- **F41** (major, segment 153): “अन्य मंदियों” can be read as other economic downturns. The comparison is with other slowdowns in block production.  
  Proposed fix: तो क्या शुल्क वैसे ही बढ़ते हैं जैसे दूसरी बार ब्लॉक धीमे आने के बाद बढ़ते हैं?
- **F42** (major, segment 157): “हमारे काम करने का तरीका नया है?” asks whether the method itself is new, not whether it is new to the reader.  
  Proposed fix: <b>क्या आप पहली बार हमारे काम करने के तरीके के बारे में पढ़ रहे हैं?</b>
- **F43** (major, segment 158): “दोबारा जाँच” does not distinguish rerunning the analysis from checking a finding a second time.  
  Proposed fix: <a href="/methods/">हमारी पद्धति: हर निष्कर्ष को कैसे परखा जाता है, उसका विश्लेषण कैसे दोबारा चलाया जाता है और उसकी समीक्षा कैसे होती है।</a>
- **F44** (critical, segment 168): “ln घटा विंडो 14 पर” does not clearly say that the fitted line is evaluated at window 14 and that its value is subtracted. “विंडो 2 से 6 से विंडो 7” similarly obscures the distinction between fitting and evaluation windows for the placebo.  
  Proposed fix: H1: हर अवधि में 14 विंडो हैं, जिनमें से हर एक में 144 ब्लॉक-अंतराल हैं। अंतिम अधिकता = आखिरी विंडो की अवधि का ln, जिसमें से विंडो 9 से 13 पर फ़िट की गई सीधी रेखा का विंडो 14 पर मान घटाया जाता है। प्लेसीबो = विंडो 2 से 6 पर फ़िट की गई रेखा से विंडो 7 के लिए यही गणना; D1 = अंतिम अधिकता − प्लेसीबो।
- **F45** (critical, segment 168): “अवधि का विस्तार” does not identify the denominator as elapsed time. “सीमा नहीं छुई” can refer to exact equality at an endpoint rather than whether the clamp took effect.  
  Proposed fix: “1,209,600 सेकंड ÷ अवधि में बीता समय; अनुपात को ¼–4 के दायरे में सीमित किया जाता है”; “पुष्टि की किसी अवधि में यह सीमा लागू नहीं करनी पड़ी (अन्वेषण की एक अवधि में लागू करनी पड़ी)।”
- **F46** (critical, segment 168): “एक सेकंड पर रोक देता है” can mean the code stops at one second. The code sets a non-positive duration to one second.  
  Proposed fix: कोड किसी भी शून्य या ऋणात्मक विंडो अवधि का मान एक सेकंड कर देता है; दोनों हिस्सों में किसी विंडो के लिए ऐसा करने की ज़रूरत नहीं पड़ी।
- **F47** (critical, segment 168): “दोनों खारिज पढ़े जाएँगे” reads as a prospective formal decision. The English gives the classification the exploration results would receive if the same rules were applied.  
  Proposed fix: अन्वेषण: H1 −0.0080, H2 −48 सेकंड; इन्हीं निर्णय नियमों के तहत दोनों ‘खारिज’ की श्रेणी में आते।
- **F48** (major, segment 173): “वही आँकड़ा” can mean the very same numerical value. The English refers to the same benchmark calculated using the other half's spread, yielding different values.  
  Proposed fix: फ़्रीज़ किया गया विश्लेषण पुष्टि वाले आधे हिस्से के फैलाव से निकाले गए इसी मानदंड के आँकड़े भी देता है: 3.4% (लॉग में 0.033) और 80 सेकंड।
- **F49** (critical, segment 174): “अलग-अलग तय किए गए” reads as saying the tests were designed or chosen separately. Here it is the decision on each test that was made separately.  
  Proposed fix: <b>दो परीक्षण,</b> हर परीक्षण पर अलग से निर्णय लिया गया; एक से अधिक परीक्षण करने के लिए किसी सांख्यिकीय समायोजन की घोषणा नहीं की गई, न ही ऐसा कोई समायोजन लागू किया गया।
- **F50** (critical, segment 176): “प्रतिशत समय” can mean a percentage of total time. H1 is converted to a percentage difference in time, and 3.94% is the equivalent of the upper bound expressed in log units.  
  Proposed fix: <b>इकाइयाँ:</b> H1 एक लॉग अनुपात है (इस पृष्ठ पर इसे समय में प्रतिशत अंतर के रूप में दिया गया है: लॉग में 0.0386 की ऊपरी सीमा समय में 3.94% के अंतर के बराबर है); H2 सेकंड में है।
- **F51** (major, segment 178): “अनुमान” does not distinguish inference from a numerical estimate. “उसमें शर्तें जोड़ें” also describes adding terms to a finding, not later evidence qualifying its scope or applicability.  
  Proposed fix: “सांख्यिकीय निष्कर्ष गिने गए डेटा से आगे जाता है और उसके लिए सांख्यिकीय जाँच की जाती है”; “स्थिति तभी बदलती है जब बाद के साक्ष्य किसी निष्कर्ष की पुनरावृत्ति दिखाएँ, उसके लागू होने पर कोई सीमा या शर्त दिखाएँ, या उसका खंडन करें; यह रिपोर्ट कभी दोबारा नहीं लिखी जाती।”
- **F52** (critical, segment 182): “एक-दूसरे को काटने वाला व्यवहार” does not clearly say that the effects of different pools' actions may cancel out. “अकेले प्रभाव” obscures the caveat about isolated effects.  
  Proposed fix: यह अनसुलझा है कि क्या अलग-अलग पूलों के व्यवहार के असर एक-दूसरे को रद्द करके छोटे या इक्का-दुक्का प्रभावों को छिपा देते हैं।
- **F53** (critical, segment 184): “आखिरी ब्लॉक में आने वाले अंतराल” and “उससे निकलने वाले अंतराल” leave the endpoints of the two intervals unclear in the formal definition.  
  Proposed fix: <b>टाइमस्टैम्प खिसकाव:</b> पिछले ब्लॉक से आखिरी ब्लॉक तक के अंतराल में से आखिरी ब्लॉक से अगले ब्लॉक तक का अंतराल घटाएँ और अंतर का आधा लें। घटाने से पहले दूसरे अंतराल को पुरानी कठिनाई के हिसाब से समायोजित किया जाता है। आखिरी ब्लॉक में असली समय से बाद का टाइमस्टैम्प दर्ज करने पर यह माप बढ़ता है।
- **F54** (critical, segment 185): “हमने देखने से पहले क्या परखा” suggests the tests were run before looking at the data. The section is about what was set in advance, not about when the tests were run.  
  Proposed fix: डेटा देखने से पहले तय किए गए परीक्षण
- **F55** (critical, segment 237): “शून्य को बाहर रखना” can sound like deliberately removing zero, rather than an interval not including it. This obscures the distinction between the observed interval and the frozen decision rule.  
  Proposed fix: पुष्टि वाले आधे हिस्से में H2 के अंतराल में शून्य शामिल नहीं है, लेकिन अन्वेषण वाले आधे हिस्से में शामिल है। अंतराल में शून्य का न होना फ़्रीज़ किए गए निर्णय नियमों में शामिल नहीं था। इसलिए हम इसे तय सीमा से छोटा खिसकाव बताते हैं, जिसकी पुनरावृत्ति नहीं हुई।
- **F56** (critical, segment 238): “225,000, 500,000 और 700,000 पर ऊँचाई के दायरे” does not say that those block heights are cutoffs defining the ranges. “औसत अधिकता 5.1% धीमी थी” incorrectly makes the excess itself slower.  
  Proposed fix: 2018 से 2021 के कालखंड में (ब्लॉक 500,000 से 699,999; कालखंडों के दायरे ब्लॉक ऊँचाई 225,000, 500,000 और 700,000 पर बाँटे गए हैं), परीक्षण वाले हिस्से में आखिरी दिन की औसत अधिकता का माप 5.1% धीमापन दिखाता था (49 अवधियाँ)।
- **F57** (critical, segment 239): “लिया गया हो तो” makes the mid-period comparison sound hypothetical. The reported 0.6% is relative to the same measure taken at mid-period.  
  Proposed fix: <b>आखिरी दो घंटे:</b> अवधि के आखिरी 12 ब्लॉक आखिरी दिन के बाकी हिस्से से 0.6% तेज़ आए, जब इस अंतर की तुलना अवधि के बीच में लिए गए इसी माप से की गई (दायरा −5.7% से +4.8%; वर्णनात्मक)।
- **F58** (critical, segment 240): “आखिरी ब्लॉक में आने वाला ... उससे निकलने वाला” obscures which intervals can raise H2 without a change to the clock.  
  Proposed fix: पिछले ब्लॉक से आखिरी ब्लॉक तक का अंतराल लंबा हो, या आखिरी ब्लॉक से अगले ब्लॉक तक का अंतराल छोटा हो, तो घड़ी का समय बदले बिना भी माप बढ़ता है।
- **F59** (critical, segment 243): “दोनों हिस्सों के लिए एक जैसे परिणाम” can mean the two halves yield the same results as each other. The reproducibility claim is that each half's rerun exactly matches its own original results.  
  Proposed fix: विश्लेषण केवल ब्लॉक ऊँचाई और समय के कॉलम पढ़ता है, इसलिए हम इन्हीं को प्रकाशित करते हैं। इन पर विश्लेषण दोबारा चलाने पर दोनों हिस्सों में से हर एक के मूल परिणाम हूबहू मिलते हैं।
- **F60** (critical, segment 245): “पहले ब्लॉक की तारीख” changes the quantity bounded by the proposal from the block's timestamp to a calendar date.  
  Proposed fix: सीमित करता है कि किसी अवधि के पहले ब्लॉक का टाइमस्टैम्प पिछली अवधि के आखिरी ब्लॉक के टाइमस्टैम्प से कितना पहले का हो सकता है
- **F61** (major, segment 246): “चेन डेटा पर धीमा पड़ने” attaches the data source to slowing down rather than to the test.  
  Proposed fix: जिन अध्ययनों की हमने समीक्षा की, उनमें हमें ऐसा कोई परीक्षण नहीं मिला जिसमें चेन डेटा का इस्तेमाल करके देखा गया हो कि बिटकॉइन के कठिनाई रीसेट पर माइनिंग की रफ़्तार घटाई गई या टाइमस्टैम्प खिसकाए गए।
- **F62** (major, segment 251): “किसी भी तरह देखने से पहले” does not identify what was not examined before the split. This audit item refers to looking at the data.  
  Proposed fix: डेटा देखने से पहले दो बराबर हिस्सों में बँटवारा (विषम अवधियाँ अन्वेषण के लिए, सम अवधियाँ पुष्टि के लिए)
- **F63** (major, segment 265): “बाहरी AI समीक्षा, पद्धति और संपादकीय” reads as a list of three separate items. Methods and editorial content are the two areas covered by the outside AI review.  
  Proposed fix: पद्धति और संपादकीय पहलुओं की बाहरी AI समीक्षा

## Could not verify

- The rendered charts, table cells absent from the supplied segments, and the contents of linked materials were not available for comparison.
