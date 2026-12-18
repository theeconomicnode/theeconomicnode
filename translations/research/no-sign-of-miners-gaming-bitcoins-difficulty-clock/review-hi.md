# Translation review: /hi/research/no-sign-of-miners-gaming-bitcoins-difficulty-clock/

Outside AI review, not peer review. Round 2 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `564dfee2fa5f493e298ccb6bfe1aab05e75f5046478d4e13528c0e6a3a104e2c`; 28954 tokens in, 12324 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi needs to distinguish more clearly between an effect that can be measured and one large enough to meet the study’s pre-set threshold. Several passages also need corrections to the scope of a limitation, the definition of a measure, or the wording of a research claim.

## Findings

- **F1** (major, segment 1): “माइनिंग रीसेट” drops “Bitcoin’s,” leaving the standalone title without the name of the system studied.  
  Proposed fix: बिटकॉइन का माइनिंग रीसेट माइनरों को लुभाता है। फ़ायदा उठाने का कोई संकेत नहीं
- **F2** (critical, segment 2): “छोटे या इक्का-दुक्का प्रभाव खारिज नहीं” does not clearly retain the limitation “can’t be ruled out.” “घड़ी खिसकाते” can also sound like moving a physical clock rather than changing recorded times.  
  Proposed fix: 2009 से 2026 तक के डेटा में इसका कोई प्रमाण नहीं मिला कि बिटकॉइन माइनर अगले रीसेट पर माइनिंग की कठिनाई कम कराने के लिए माइनिंग धीमी करते हैं या ब्लॉकों में दर्ज समय बदलते हैं; छोटे या इक्का-दुक्का प्रभावों से इनकार नहीं किया जा सकता।
- **F3** (critical, segment 8): “उल्लेखनीय रूप से धीमे नहीं हुए” can be read as a statement about statistical significance or noticeability. The finding concerns a slowdown large enough to matter.  
  Proposed fix: ब्लॉक रीसेट से पहले इतने धीमे नहीं आए कि फ़र्क मायने रखता, और दर्ज समय में खिसकाव बहुत ही मामूली था।
- **F4** (critical, segment 11): “कोई उल्लेखनीय धीमापन नहीं” does not clearly state the practical-threshold finding. The following wording, “हमने पहले से 5% तय किया था कि यह…,” also obscures what the 5% was set to represent.  
  Proposed fix: <b>रीसेट से पहले इतना धीमापन नहीं था कि वह मायने रखे:</b> 235 दो-सप्ताह की अवधियों में (दिसंबर 2009 से नवंबर 2026 के अंत तक हर दूसरी अवधि), आखिरी दिन ब्लॉक रुझान से लगभग 1.6% धीमे आए। हमने पहले से तय किया था कि 5% वह सबसे छोटा धीमापन होगा जो मायने रखेगा।
- **F5** (major, segment 26): “टाइमस्टैम्प नीचे” does not say clearly what is kept low. The rule-change sentence compares a timestamp with a block rather than with that block’s timestamp, and “एक ब्लॉक को सामान्य दो घंटे आगे खिसकाने” makes the block itself the thing moved and the two hours sound customary.  
  Proposed fix: Use “अवधि के दौरान टाइमस्टैम्प के मान कम रखे जाते हैं” for “पूरी अवधि में टाइमस्टैम्प नीचे रखे जाते हैं.” Replace the two sentences beginning “एक प्रस्तावित नियम-बदलाव” with: “एक प्रस्तावित नियम-बदलाव, <a href="https://bips.dev/54">Consensus Cleanup (BIP 54)</a>, इस हमले को रोक देगा: किसी अवधि के पहले ब्लॉक का टाइमस्टैम्प ठीक पिछले ब्लॉक के टाइमस्टैम्प से दो घंटे से ज़्यादा पहले का नहीं हो सकेगा। सामान्य नियम के तहत किसी एक ब्लॉक का टाइमस्टैम्प दो घंटे आगे रखने की अनुमति फिर भी रहेगी।”
- **F6** (major, segment 30): “सबसे छोटे उल्लेखनीय प्रभाव” can be read as the smallest noticeable or statistically significant effect. The chart scales estimates to the smallest effect judged large enough to matter.  
  Proposed fix: बिंदु-और-अंतराल चार्ट, हर अनुमान उस सबसे छोटे प्रभाव के अनुपात में जो मायने रखता है।
- **F7** (major, segment 31): “सबसे छोटा उल्लेखनीय प्रभाव” does not clearly identify 100% as the threshold for practical relevance, rather than for detectability.  
  Proposed fix: 100% = सबसे छोटा प्रभाव जो मायने रखता है
- **F8** (major, segment 36): “सबसे छोटे उल्लेखनीय प्रभाव” can be read as the smallest noticeable or statistically significant effect rather than the practical benchmark used to scale the estimates.  
  Proposed fix: बिंदु-और-अंतराल चार्ट, हर अनुमान उस सबसे छोटे प्रभाव के अनुपात में जो मायने रखता है।
- **F9** (major, segment 37): “सबसे छोटा उल्लेखनीय प्रभाव” makes the 100% reference ambiguous between practical relevance and detectability.  
  Proposed fix: 100% = सबसे छोटा प्रभाव जो मायने रखता है
- **F10** (major, segment 42): “पूरी रेखा उसके बाईं ओर रहे” leaves “उसके” ambiguous in the decision rule. The interval must lie to the left of the dashed line at 100%.  
  Proposed fix: कोई परीक्षण तब "खारिज" माना जाता है जब उसके अंतराल की पूरी रेखा 100% वाली डैश रेखा के बाईं ओर रहे।
- **F11** (major, segment 48): “सबसे छोटे उल्लेखनीय प्रभाव का अनुपात” makes the table’s denominator sound like a minimum detectable or statistically significant effect, rather than the minimum effect that matters.  
  Proposed fix: उस सबसे छोटे प्रभाव के अनुपात में जो मायने रखता है
- **F12** (critical, segment 62): “कोई उल्लेखनीय धीमापन नहीं” can be read as a claim about noticeability or statistical significance rather than about the size of the slowdown.  
  Proposed fix: रीसेट से पहले इतना धीमापन नहीं था कि वह मायने रखे
- **F13** (critical, segment 63): “रुझान से 1.6% धीमे आए, उसी माप की तुलना में” makes 1.6% sound like the direct departure from the preceding days’ trend. It is the estimate after accounting for the same measure taken mid-period.  
  Proposed fix: अवधि के आखिरी दिन ब्लॉक आने की रफ़्तार की तुलना उससे पहले के दिनों के रुझान से की गई और इस माप में से अवधि के बीच में लिया गया वही माप घटाया गया। इस तुलना में ब्लॉक औसतन 1.6% धीमे आए (दायरा −0.7% से +3.9%)।
- **F14** (critical, segment 65): “कोई उल्लेखनीय धीमापन नहीं” does not clearly distinguish a slowdown too small to matter from one that is not noticeable or statistically significant.  
  Proposed fix: रीसेट से पहले इतना धीमापन नहीं था कि वह मायने रखे
- **F15** (major, segment 84): “घड़ी में एक छोटा धक्का” reads like a physical jolt to a clock. The heading refers to a small shift in recorded time.  
  Proposed fix: दर्ज समय में मामूली खिसकाव
- **F16** (major, segment 85): “यह संयोग होने के लिए बहुत सुसंगत है” is a literal calque that obscures the claim that the result is too consistent to attribute to chance.  
  Proposed fix: यह नतीजा इतना सुसंगत है कि इसे महज़ संयोग नहीं माना जा सकता।
- **F17** (major, segment 90): “सबसे छोटा उल्लेखनीय धक्का” sounds like a minimum noticeable push. The 600-second line marks the minimum forward shift that would matter, not the minimum the study can measure.  
  Proposed fix: 600 सेकंड = आगे का सबसे छोटा खिसकाव जो मायने रखता है
- **F18** (major, segment 101): “सबसे छोटा उल्लेखनीय धक्का” makes the 600-second line sound like a detectability threshold rather than the minimum forward shift that would matter.  
  Proposed fix: 600 सेकंड = आगे का सबसे छोटा खिसकाव जो मायने रखता है
- **F19** (critical, segment 127): “सत्रह वर्षों के प्रतिस्पर्धी, अनाम माइनरों में” attaches the seventeen years to the miners rather than to the observation period. The sentence also needs to retain the distinction between a collective response that matters economically and any response at all.  
  Proposed fix: सत्रह वर्षों के दौरान, प्रतिस्पर्धी और अनाम माइनरों के बीच इस प्रलोभन से औसतन इतनी बड़ी सामूहिक प्रतिक्रिया नहीं हुई कि उसका आर्थिक असर मायने रखता।
- **F20** (critical, segment 128): “उल्लेखनीय, व्यवस्थित समन्वय” can make the evidence sound like it is against detectable or statistically significant coordination. The claim is against systematic coordination large enough to matter.  
  Proposed fix: ये परिणाम इस बात के विरुद्ध साक्ष्य देते हैं कि कठिनाई-घड़ी के आसपास इतने बड़े स्तर पर व्यवस्थित समन्वय हुआ कि उसका असर मायने रखता।
- **F21** (major, segment 132): “अवधि के हर दिन में शोर जोड़ते हैं” is a literal rendering that can be read as acoustic noise. The limitation concerns extra variability in the daily measurements used to infer computing power.  
  Proposed fix: कीमतों में भारी गिरावट, सेवा में रुकावटें और मौसमी बंदी अवधि के हर दिन के माप में अतिरिक्त उतार-चढ़ाव लाती हैं, आखिरी दिन के माप में भी।
- **F22** (major, segment 137): “कौन-से माइनर ऐसा कर रहे हो सकते हैं” shifts the open question of who might act to who might be doing it now. “भले ही” also changes the circumstance in which the average hides the action into a concession.  
  Proposed fix: इससे एक और दिलचस्प सवाल बचता है: ऐसी कार्रवाई कौन कर सकता है जो औसत में छिप जाए?
- **F23** (major, segment 147): “सुधार ... हमले के लिए है” leaves it unclear whether the fix is meant to prevent the attack or facilitate it.  
  Proposed fix: नहीं। इस सुधार का मकसद अधिकांश कंप्यूटिंग शक्ति रखने वाले माइनरों के टाइम-वार्प हमले को रोकना है। ऐसा हमला कई अवधियों में कठिनाई घटा सकता है; यह अध्ययन उस हमले का परीक्षण नहीं करता।
- **F24** (major, segment 149): “परिणाम तय हैं” can suggest predetermined results. The English says the results for this cutoff are fixed in the published record, with any later rerun reported separately.  
  Proposed fix: 12 दिसंबर 2026 तक के ब्लॉकों पर आधारित ये परिणाम इस संस्करण में नहीं बदले जाएँगे। नए ब्लॉकों के साथ विश्लेषण दोबारा चलाया गया तो उसकी रिपोर्ट तारीख़ सहित अलग से दी जाएगी। नतीजा बदलने पर नया संस्करण प्रकाशित होगा और यह संस्करण भी रखा जाएगा।
- **F25** (critical, segment 168): “e = ऊँचाई ÷ 2,016” leaves the input to the period calculation unspecified; the term is block height. “Kim और Seo को 2024 का भी बताता है” attaches 2024 to the authors rather than to their paper.  
  Proposed fix: Use “कठिनाई अवधियाँ e = ब्लॉक ऊँचाई ÷ 2,016”. Replace the citation sentence with: “फ़्रीज़ किए गए प्रोटोकॉल में <a href="https://arxiv.org/abs/2606.03153">Kim और Seo</a> के शोधपत्र का वर्ष 2024 बताया गया है, जबकि वह 2026 में प्रकाशित हुआ (<i>Quantitative Finance</i> 26(2), 213–233)।”
- **F26** (critical, segment 172): “पैमाने” can mean a measurement scale, while the rule compares estimates and bounds with a decision threshold. “निचली 95% सीमा” also leaves the reference to the 95% interval implicit in the formal rule.  
  Proposed fix: <b>नियम:</b> समर्थित, यदि अनुमान तय निर्णय-सीमा के बराबर या उससे ऊपर हो और 95% अंतराल की निचली सीमा 0 से ऊपर हो; खारिज, यदि 95% अंतराल की ऊपरी सीमा तय निर्णय-सीमा से नीचे हो; अन्यथा अनिर्णायक।
- **F27** (major, segment 174): “एक से अधिक परीक्षण करने के लिए” can sound like an adjustment needed to run several tests. The disclosure is that no statistical correction for multiple testing was declared or applied.  
  Proposed fix: <b>दो परीक्षण,</b> जिन पर अलग-अलग निर्णय लिया गया; बहु-परीक्षण के लिए कोई सांख्यिकीय सुधार न तो घोषित किया गया, न लागू किया गया।
- **F28** (major, segment 175): “अनुमान” is also used for the point estimate. Here “Inference” labels the procedure for drawing statistical conclusions, not an estimate.  
  Proposed fix: <b>सांख्यिकीय अनुमिति:</b> बूटस्ट्रैप अवधियों को स्वतंत्र इकाइयाँ मानकर उनका पुनर्प्रतिचयन करता है; अवधियों के बीच क्रमिक निर्भरता का मॉडल नहीं बनाया गया।
- **F29** (major, segment 178): “निष्कर्ष (इन्फ़रेंस)” reuses the glossary term for “finding” as the name of a claim type. The paragraph is meant to distinguish statistical inference from the findings it classifies.  
  Proposed fix: सांख्यिकीय अनुमिति में सांख्यिकीय जाँच के सहारे गिने गए डेटा से आगे का निष्कर्ष निकाला जाता है
- **F30** (critical, segment 184): “अगली अवधि के पहले ब्लॉक पर, अवधि के पहले और आखिरी ब्लॉक के बीच के समय से” leaves it unclear which period supplies the two timestamps. The reset occurs at the first block of the next period, but uses the elapsed time between the first and last blocks of the period just ending.  
  Proposed fix: <b>कठिनाई अवधि:</b> लगातार 2,016 ब्लॉक, जिनमें पहले ब्लॉक की ब्लॉक ऊँचाई 2,016 से विभाज्य होती है। अगली अवधि के पहले ब्लॉक पर कठिनाई रीसेट होती है; नई कठिनाई पिछली अवधि के पहले और आखिरी ब्लॉक के बीच के समय से तय होती है।
- **F31** (major, segment 198): The results-table heading “पैमाना” can be read as the measuring scale or units. This column contains the thresholds used for the decision.  
  Proposed fix: निर्णय-सीमा
- **F32** (critical, segment 237): “दोनों हिस्से दोनों परीक्षणों पर ‘खारिज’ पढ़े गए” can suggest that both halves were formally tested. The exploratory results only fall into the same category when read against the rules; they are not a second test.  
  Proposed fix: <b>अन्वेषण बनाम पुष्टि:</b> निर्णय नियमों के हिसाब से दोनों मापों पर दोनों हिस्सों के नतीजे "खारिज" की श्रेणी में आते हैं; अन्वेषण वाला हिस्सा कोई दूसरा परीक्षण नहीं है।
- **F33** (major, segment 238): “वही युग 0.8% था” assigns the percentage to the era rather than to the slowdown measure for that era. “अकेले युगों में शोर होता है” also obscures the caution about variability in estimates for individual eras.  
  Proposed fix: अन्वेषण वाले हिस्से में उसी युग के लिए आखिरी दिन के धीमेपन का यही माप 0.8% था। अलग-अलग युगों के आँकड़ों में काफ़ी उतार-चढ़ाव हो सकता है; पुष्टि का परिणाम केवल सभी युगों को मिलाकर किए गए परीक्षण से आता है।
- **F34** (major, segment 243): “चौड़ी ब्लॉक तालिका” does not make clear that the analysis read a table with additional columns, while the published extract contains the two columns the analysis actually uses.  
  Proposed fix: <b>प्रकाशित ब्लॉक तालिका:</b> फ़्रीज़ किए गए विश्लेषण ने हमारे ब्लॉक आपूर्ति अध्ययन की ज़्यादा कॉलम वाली ब्लॉक तालिका का इस्तेमाल किया। हम उसमें से ब्लॉक ऊँचाई और समय वाले कॉलम प्रकाशित करते हैं। विश्लेषण सिर्फ़ इन्हीं दो कॉलम का इस्तेमाल करता है, और इन्हीं पर उसे दोबारा चलाने से दोनों हिस्सों के नतीजे हूबहू मिलते हैं।
- **F35** (critical, segment 245): “सीमित करता है ... हमला बंद हो जाता है” can be read as saying BIP 54 already enforces the limit. The passage describes what the proposed change would do, not a protection already in effect.  
  Proposed fix: <a href="https://bips.dev/54">Consensus Cleanup प्रस्ताव (BIP 54)</a> में इस बात की सीमा तय करने का प्रस्ताव है कि किसी अवधि के पहले ब्लॉक का टाइमस्टैम्प पिछली अवधि के आखिरी ब्लॉक के टाइमस्टैम्प से कितना पहले का हो सकता है। यह बदलाव लागू होने पर अधिकांश कंप्यूटिंग शक्ति वाले माइनरों का टाइम-वार्प हमला रुक जाएगा।

## Could not verify

- The linked protocol, code, datasets, and rendered tables and charts were not supplied. The review covers only the labels, values, and disclosures present in the supplied segments.
- The supplied text does not establish whether “height” and “time” in segment 243 are literal dataset column names or descriptions. If they are literal names, the glossary requires retaining the exact identifiers.
