# Translation review: /hi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c3c6389832a7ea9ee651d077aed84fbcd3824aa580f2880d90210b851a4cf55a`; 29861 tokens in, 9187 out; about $0.08.

## Verdict

Only after the fixes below. The Hindi should distinguish the study’s preset thresholds from chart scales, make clear what the slowdown and timestamp figures measure, and preserve the difference between aggregate evidence and evidence about individual miners or pools.

## Findings

- **F1** (major, segment 1): “माइनिंग रीसेट” omits Bitcoin. The standalone title no longer identifies the system studied.  
  Proposed fix: बिटकॉइन का माइनिंग रीसेट माइनरों को लुभाता है। इसका फ़ायदा उठाने का कोई संकेत नहीं
- **F2** (major, segment 2): “अगला रीसेट” omits “difficulty,” leaving the standalone description unclear about what is reset.  
  Proposed fix: अगला कठिनाई रीसेट
- **F3** (critical, segment 8): “मिलकर” can imply an agreement among miners rather than a collective effect. “उल्लेखनीय रूप से” obscures the distinction between a noticeable slowdown and one large enough to matter, while “मुश्किल से ही” can suggest difficulty in pushing the clock rather than a small measured shift.  
  Proposed fix: <b>2009 से अब तक की 235 दो-सप्ताह की अवधियों में हमें कोई संकेत नहीं मिला कि माइनरों ने सामूहिक रूप से अगली अवधि की माइनिंग आसान बनाई: ब्लॉक इतने धीमे नहीं आए कि फ़र्क मायने रखता, और दर्ज समय में आगे की ओर बहुत मामूली खिसकाव था।</b>
- **F4** (major, segment 30): In the chart alternative text, “आखिरी दिन धीमा” leaves unspecified what slowed, and “आखिरी टाइमस्टैम्प आगे धकेला गया” reads as a statement that someone pushed it rather than as the name of a measured quantity.  
  Proposed fix: पुष्टि: आखिरी दिन ब्लॉक आने में धीमापन +1.6% (−0.7% से +3.9%); आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव +74 सेकंड (+18 से +132 सेकंड)।
- **F5** (major, segment 32): “आखिरी दिन धीमा” leaves the chart label unclear about what slowed.  
  Proposed fix: <tspan font-weight="650">आखिरी दिन ब्लॉक आने में धीमापन, पुष्टि:</tspan> +1.6% (−0.7% से +3.9%)
- **F6** (major, segment 33): “टाइमस्टैम्प का खिसकाव” drops the forward direction of the signed measure. The label should tell readers that a positive value means a later timestamp.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव, पुष्टि:</tspan> +74 सेकंड (+18 से +132 सेकंड)
- **F7** (major, segment 34): “आखिरी दिन धीमा” leaves the chart label unclear about what the signed percentage measures.  
  Proposed fix: <tspan font-weight="650">आखिरी दिन ब्लॉक आने में धीमापन, अन्वेषण वाला आधा हिस्सा:</tspan> −0.8% (−3.0% से +1.5%)
- **F8** (major, segment 35): “टाइमस्टैम्प का खिसकाव” does not identify the direction of the metric, so the label does not tell readers that a negative estimate means a shift in the opposite direction.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव, अन्वेषण वाला आधा हिस्सा:</tspan> −48 सेकंड (−103 से +5 सेकंड)
- **F9** (major, segment 36): In the chart alternative text, “आखिरी दिन धीमा” leaves unspecified what slowed, and “आखिरी टाइमस्टैम्प आगे धकेला गया” reads as a statement that someone pushed it rather than as the name of a measured quantity.  
  Proposed fix: पुष्टि: आखिरी दिन ब्लॉक आने में धीमापन +1.6% (−0.7% से +3.9%); आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव +74 सेकंड (+18 से +132 सेकंड)।
- **F10** (major, segment 38): “आखिरी दिन धीमा” leaves the chart label unclear about what slowed.  
  Proposed fix: <tspan font-weight="650">आखिरी दिन ब्लॉक आने में धीमापन, पुष्टि:</tspan> +1.6% (−0.7% से +3.9%)
- **F11** (major, segment 39): “टाइमस्टैम्प का खिसकाव” drops the forward direction of the signed measure.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव, पुष्टि:</tspan> +74 सेकंड (+18 से +132 सेकंड)
- **F12** (major, segment 40): “आखिरी दिन धीमा” leaves the chart label unclear about what the signed percentage measures.  
  Proposed fix: <tspan font-weight="650">आखिरी दिन ब्लॉक आने में धीमापन, अन्वेषण वाला आधा हिस्सा:</tspan> −0.8% (−3.0% से +1.5%)
- **F13** (major, segment 41): “टाइमस्टैम्प का खिसकाव” does not identify the direction of the metric, so the label does not tell readers that a negative estimate means a shift in the opposite direction.  
  Proposed fix: <tspan font-weight="650">आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव, अन्वेषण वाला आधा हिस्सा:</tspan> −48 सेकंड (−103 से +5 सेकंड)
- **F14** (major, segment 42): After naming two different measurement units, “अपने पैमाने से” can be read as referring to each test’s measurement scale. The instruction is to compare each estimate with its own preset threshold.  
  Proposed fix: इसलिए हर बिंदु की तुलना केवल उसी परीक्षण के लिए पहले से तय प्रभाव-सीमा से करें।
- **F15** (major, segment 49): “आखिरी दिन धीमा” does not say what slowed in the table’s test label.  
  Proposed fix: आखिरी दिन ब्लॉक आने में धीमापन
- **F16** (major, segment 52): “टाइमस्टैम्प का खिसकाव” gives the unit but not the forward direction of the measure.  
  Proposed fix: आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव (सेकंड)
- **F17** (major, segment 55): “आखिरी दिन धीमा” does not identify what the signed slowdown estimate measures.  
  Proposed fix: आखिरी दिन ब्लॉक आने में धीमापन
- **F18** (major, segment 58): “टाइमस्टैम्प का खिसकाव” gives the unit but not the forward direction of the measure.  
  Proposed fix: आखिरी टाइमस्टैम्प का आगे की ओर खिसकाव (सेकंड)
- **F19** (critical, segment 63): “रुझान से 1.6% धीमे आए, उसी माप की तुलना में” can attach 1.6% to the unadjusted comparison with the earlier days. The reported estimate already subtracts the corresponding mid-period measure.  
  Proposed fix: अवधि के आखिरी दिन ब्लॉक आने में लगे समय की तुलना उससे पहले के दिनों के रुझान से की गई। इसमें से अवधि के बीच में लिया गया वही माप घटाने पर, आखिरी दिन ब्लॉक औसतन 1.6% धीमे आए (दायरा −0.7% से +3.9%)।
- **F20** (major, segment 79): “परीक्षण का पैमाना” and “केवल तुलना के लिए” can make the 5% line sound like a decision rule for this descriptive chart. It is the separate test’s threshold, shown here only to give a sense of scale.  
  Proposed fix: 5% पर डैश वाली रेखा परीक्षण की तय सीमा दिखाती है। यहाँ इसे सिर्फ़ असर का आकार समझने के लिए दिखाया गया है।
- **F21** (critical, segment 128): “इतने बड़े स्तर पर व्यवस्थित समन्वय” shifts the criterion to the scale of the coordination itself. The English concerns systematic coordination whose effect is large enough to matter, not how many miners were involved.  
  Proposed fix: ये परिणाम कठिनाई-घड़ी के आसपास ऐसे व्यवस्थित समन्वय के विरुद्ध प्रमाण हैं जिसका प्रभाव मायने रखने जितना बड़ा हो।
- **F22** (critical, segment 142): “आर्थिक रूप से उल्लेखनीय ढंग से” makes notability a property of how miners might bend the rule. The qualification concerns whether the effect of bending it would matter economically.  
  Proposed fix: इस अध्ययन में औसतन ऐसा कोई संकेत नहीं मिला कि माइनरों ने इस नियम को अपने पक्ष में इस तरह मोड़ा हो कि उसका आर्थिक असर मायने रखे।
- **F23** (major, segment 153): “दूसरी मंदियों” can mean economic downturns. “Other slowdowns” refers to other instances of blocks arriving more slowly.  
  Proposed fix: तो क्या शुल्क उसी तरह बढ़ते हैं जैसे ब्लॉक आने की रफ़्तार में दूसरी गिरावटों के बाद बढ़ते हैं?
- **F24** (critical, segment 168): “डेटा भौतिक रूप से रोककर नहीं रखा गया था” obscures the distinction between not computing results on the even periods and not actually setting their data aside.  
  Proposed fix: प्रोटोकॉल फ़्रीज़ किए जाने से पहले सम अवधियों का कोई परिणाम नहीं निकाला गया था, लेकिन उनका डेटा अलग रखकर उस तक पहुँच नहीं रोकी गई थी।
- **F25** (major, segment 168): “<a href="https://arxiv.org/abs/2606.03153">Kim और Seo</a> में शोधपत्र का वर्ष 2024 बताता है” makes it unclear where the wrong date appears. It is the frozen protocol that assigns 2024 to their paper.  
  Proposed fix: फ़्रीज़ किए गए प्रोटोकॉल में <a href="https://arxiv.org/abs/2606.03153">Kim और Seo</a> के शोधपत्र का वर्ष 2024 दिया गया है; वह 2026 में प्रकाशित हुआ (<i>Quantitative Finance</i> 26(2), 213–233)।
- **F26** (critical, segment 170): “सबसे छोटे आर्थिक रूप से उल्लेखनीय प्रभाव” suggests a noteworthy effect rather than the smallest effect judged large enough to matter economically. That distinction defines what the result rules out.  
  Proposed fix: हर परीक्षण का पूरा 95% अंतराल उस सबसे छोटे प्रभाव से नीचे है जो आर्थिक रूप से मायने रखता। पुष्टि डेटा खोलने से पहले उस प्रभाव का आकार तय किया गया था और उस पर टाइमस्टैम्प लगाया गया था।
- **F27** (major, segment 172): “पैमाना” can mean the scale on which a result is measured. Here it is the cutoff that determines how the result is classified.  
  Proposed fix: <b>नियम:</b> समर्थित, अगर अनुमान तय प्रभाव-सीमा के बराबर या उससे ऊपर हो और 95% अंतराल की निचली सीमा 0 से ऊपर हो; खारिज, अगर अंतराल की ऊपरी सीमा तय प्रभाव-सीमा से नीचे हो; अन्यथा अनिर्णायक।
- **F28** (major, segment 182): “संतुलनकारी व्यवहार” can suggest that pools act to balance one another. The unresolved question is whether their effects cancel in the aggregate, whether or not anyone intends that.  
  Proposed fix: अलग-अलग पूलों की कार्रवाइयों के असर एक-दूसरे को काटकर छोटे या इक्का-दुक्का प्रभावों को छिपाते हैं या नहीं, यह अनसुलझा है।
- **F29** (major, segment 198): “पैमाना” can be read as the measurement scale. This column gives the cutoff used to classify the result.  
  Proposed fix: तय प्रभाव-सीमा
- **F30** (critical, segment 242): “कुछ छपा या देखा नहीं गया” can be read as saying that nothing was printed on paper, and it does not clearly negate both actions. The execution disclosure says the first attempt displayed no output and nobody saw a result.  
  Proposed fix: न कोई आउटपुट प्रदर्शित हुआ, न कोई परिणाम देखा गया।
- **F31** (critical, segment 246): “टाइमस्टैम्प खिसकाए गए” leaves the direction unspecified, and “सबसे छोटे उल्लेखनीय प्रभाव” replaces the preset effects large enough to matter with merely noteworthy effects.  
  Proposed fix: जिस काम की हमने समीक्षा की, उसमें हमें ऐसा कोई परीक्षण नहीं मिला जिसमें चेन डेटा से यह जाँचा गया हो कि बिटकॉइन के कठिनाई रीसेट के समय माइनिंग धीमी हुई या टाइमस्टैम्प आगे खिसकाए गए। यह अध्ययन 30 दिसंबर 2009 से 12 दिसंबर 2026 तक हर पात्र रीसेट के लिए ऐसा परीक्षण जोड़ता है। मायने रखने वाले सबसे छोटे प्रभाव पहले से तय किए गए थे।
- **F32** (major, segment 295): “माइनरों पर क्या परखा गया” suggests that the researchers ran a test on miners themselves. The study tested for a possible collective behavior using aggregate block data.  
  Proposed fix: एक वाक्य वाला निष्कर्ष अब साफ़ बताता है कि माइनरों के किस संभावित व्यवहार की जाँच की गई (अगली अवधि की माइनिंग को आसान बनाना)

## Could not verify

- Whether the link text in segment 157 is the linked page’s official title or descriptive copy. If it is the title, the glossary requires the English title followed by its Hindi translation in square brackets.
