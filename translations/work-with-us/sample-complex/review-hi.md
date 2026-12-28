# Translation review: /hi/work-with-us/sample-complex/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-28; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d709f9fc8e6439ce129951300c28375d1128863d2b250372d5e86fda68d4ec30`; 24547 tokens in, 12635 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi translation blurs the main comparison, excludes the boundary value in several statements, and obscures some of the statistical rules and reproduction limits. The standalone chart texts also need to name what was measured.

## Findings

- **F1** (major, segment 1): “जटिल जाँच नमूना” is a broken noun phrase, and “गोल राशियाँ” reads as a reference to shape rather than to round monetary values. The same literal rendering recurs in phrases such as “गोल डॉलर आँकड़े” and “गोल मूल्य”.  
  Proposed fix: जटिल जाँच का नमूना: राउंड राशियाँ। Throughout the page, use “राउंड राशियाँ” for round amounts, “डॉलर में राउंड राशियाँ” for round dollar amounts, and the corresponding wording for the other currencies.
- **F2** (major, segment 2): In the standalone description, “गोल डॉलर आँकड़ों” is opaque and “प्रमाण” can make the published study sound like proof rather than the source of the evidence.  
  Proposed fix: जटिल जाँच की नमूना रिपोर्ट: एक ग्राहक पूछता है कि क्या बिटकॉइन की राशियाँ डॉलर में राउंड राशियों से मेल खाती हैं। इसके लिए साक्ष्य हमारे अपने प्रकाशित अध्ययन से लिया गया है।
- **F3** (major, segment 3): “कमीशन शोध” can be read as research about a commission or a commission payment. It does not clearly say the research was commissioned by a client.  
  Proposed fix: The Economic Node · ग्राहक के अनुरोध पर किया गया शोध
- **F4** (major, segment 4): “कमीशन किए गए शोध प्रश्न” does not clearly convey that the client assigned the question for investigation.  
  Proposed fix: जटिल जाँच · नमूना रिपोर्ट · ग्राहक द्वारा जाँच के लिए सौंपे गए प्रश्न का एक उदाहरण
- **F5** (major, segment 5): “चेन विश्लेषण कमीशन या संपन्न नहीं किया गया” obscures the distinction between no new analysis being commissioned and none being performed, and leaves “चेन” unglossed at first use. “आकार” in the link sounds like physical size rather than the scope of the available engagements.  
  Proposed fix: ग्राहक और काम काल्पनिक हैं। इस नमूने के लिए ब्लॉकचेन (चेन) का कोई नया विश्लेषण न तो करने को कहा गया, न किया गया। <a href="/work-with-us/">देखें कि किस स्तर का काम कराया जा सकता है और काम की प्रक्रिया क्या है</a>।
- **F6** (major, segment 6): “ग्राहक ने जो प्रश्न कमीशन किया” does not read as an intelligible heading for the question the client asked the researchers to investigate.  
  Proposed fix: ग्राहक द्वारा जाँच के लिए सौंपा गया प्रश्न
- **F7** (critical, segment 10): “कमीशन शोध” obscures which work is covered by the disclosure. “हमें उन्हें प्रकाशित करने से रोकना” refers to the findings alone, whereas the English says the client could not stop publication of the research.  
  Proposed fix: ग्राहक के अनुरोध पर सार्वजनिक डेटा से किया गया शोध, जिसमें सार्वजनिक ब्लॉकचेन का डेटा भी शामिल है, रिपोर्ट सौंपने के छह महीने बाद प्रकाशित किया जाता है, नतीजे चाहे जो हों। ग्राहक का नाम कभी नहीं बताया जाता। यदि ग्राहक छह महीने पूरे होने से पहले सार्वजनिक रूप से नतीजे का हवाला देता है या उसका इस्तेमाल करता है, तो हम नतीजा तुरंत प्रकाशित करते हैं। भुगतान ग्राहक ने किया: काम शुरू होने से पहले शुल्क की तय राशि पर लिखित सहमति हुई थी। ग्राहक न तो तय कर सकता था कि हम काम कैसे करें, न हमारे निष्कर्ष बदल सकता था, न हमें शोध प्रकाशित करने से रोक सकता था।
- **F8** (critical, segment 14): “और गोल यूरो, येन, पाउंड या युआन आँकड़ों से कहीं अधिक” compares raw frequencies across currencies. The English compares how much more common round amounts were than nearby amounts in each currency.  
  Proposed fix: 2020 से नवंबर 2026 तक, $10,000 से कम की बिटकॉइन राशियों में डॉलर में राउंड राशियाँ आसपास की राशियों से अधिक आम थीं। आसपास की राशियों से यह अंतर यूरो, येन, पाउंड या युआन में राउंड राशियों के लिए मिले अंतर से कहीं अधिक था।
- **F9** (critical, segment 14): “$30,000 से ऊपर” excludes $30,000 itself, but “from $30,000 up” includes it.  
  Proposed fix: $30,000 या उससे अधिक की राशियों में यह अधिकता शून्य के करीब है।
- **F10** (critical, segment 14): “कुछ भी डॉलर में तय किया गया था” omits that the claim not established is about pricing. “नया प्रमाण नहीं” also risks reducing the limitation from no new evidence to merely no new proof.  
  Proposed fix: यह राशियों में दिखने वाला पैटर्न है, इस बात का प्रमाण नहीं कि किसी चीज़ की कीमत डॉलर में तय की गई थी। […] $10,000 से कम की राशियों का नतीजा उसी चेन पर हमारे एक पहले के अध्ययन को दोहराता है, इसलिए यह संगति की जाँच है, नया साक्ष्य नहीं।
- **F11** (critical, segment 17): “सभी 11 प्रकाशित तालिकाएँ, चार्ट और नतीजों की फ़ाइल” can be read as 11 tables plus the other files. The count is 11 files in all. “चेन का पाठ” sounds like text or a lesson, not the extraction of data from the chain.  
  Proposed fix: प्रकाशित दैनिक गिनतियों पर फ़्रीज़ किया गया कोड दोबारा चलाने से सभी 11 प्रकाशित फ़ाइलें—तालिकाएँ, चार्ट और नतीजों की फ़ाइल—बाइट-दर-बाइट वैसी ही बनीं। हमने चेन से डेटा निकालने की प्रक्रिया दोबारा नहीं की।
- **F12** (critical, segment 18): “वही माप बहुत कम या कुछ नहीं मिला” leaves unclear what was small or absent. “पढ़े जा सकने वाले खानों” makes the restriction sound like one of legibility, rather than a restriction on which results can be interpreted.  
  Proposed fix: यूरो, येन, पाउंड और युआन पर यही माप लगाने से बहुत कम या कोई अधिकता नहीं मिली। तुलना के लिए बनाई गई विनिमय दरों के मुकाबले, जिन नतीजों की व्याख्या की जा सकती थी उनमें केवल 2023 से नवंबर 2026 तक का यूरो नतीजा थोड़ा अलग दिखा।
- **F13** (major, segment 19): “व्यापक डेटा परीक्षण” turns extensive examination of the data into formal testing, which the English lists separately.  
  Proposed fix: यह एक जटिल जाँच है, क्योंकि इसमें डेटा की विस्तृत पड़ताल, कई पूर्व-निर्धारित परीक्षण, मुद्राओं के बीच तुलना, प्लेसीबो विश्लेषण और नतीजों की मज़बूती की जाँच शामिल हैं।
- **F14** (major, segment 20): In standalone alt text, “आकार के अनुसार डॉलर की अधिकता” does not say what is sized or what was more common than expected. “कुल 2.72” can also sound like a sum rather than the overall estimate for the under-$10,000 group.  
  Proposed fix: राशि के आकार के अनुसार, डॉलर में राउंड राशियाँ अपेक्षा से कितनी अधिक मिलीं, 2020 से नवंबर 2026 तक। आँकड़े गिनती के लिए पात्र लेनदेन आउटपुट के प्रतिशत में हैं। $3,000 से कम: 2.81। $3,000 से $10,000: 1.06। $10,000 से $30,000: 1.18, तय दायरे के बाहर। $30,000 या अधिक: 0.04। $10,000 से कम की सभी राशियों के लिए कुल मिलाकर अनुमान 2.72 है, जिसका अंतराल 2.57 से 2.88 है।
- **F15** (major, segment 27): “डॉलर की अधिकता” does not identify the measured pattern in a standalone caption. “इसलिए वे केवल अनुमान के रूप में दिखाई गई हैं” can refer to the intervals, when it is the individual bands that are shown as estimates without intervals.  
  Proposed fix: राशि के आकार के अनुसार, डॉलर में राउंड राशियाँ अपेक्षा से कितनी अधिक मिलीं, गिनती के लिए पात्र लेनदेन आउटपुट के प्रतिशत में (शून्य का मतलब है कि कोई पैटर्न नहीं दिखा)। छायांकित पट्टी $10,000 से कम की सभी राशियों के समग्र अनुमान का 95% अंतराल है। रिपोर्ट अलग-अलग राशि-श्रेणियों के अंतराल नहीं देती, इसलिए उनके लिए सिर्फ़ अनुमान दिखाए गए हैं। लगभग सारी अधिकता $3,000 से कम की राशियों में है।
- **F16** (major, segment 32): The bracketed Hindi study title omits “like $50?”, dropping the example that explains what a round dollar figure means. “प्रमाण” also blurs evidence and proof.  
  Proposed fix: <strong>साक्ष्य।</strong> सार्वजनिक ब्लॉकचेन का डेटा, जिसे हमने 19 दिसंबर 2026 को प्रकाशित अपने अध्ययन “Do Bitcoin amounts match round dollar figures, like $50?” [क्या बिटकॉइन की राशियाँ $50 जैसी राउंड डॉलर राशियों से मेल खाती हैं?] में पढ़ा, और उस अध्ययन का फ़्रीज़ किया गया प्रोटोकॉल, कोड और डेटा।
- **F17** (critical, segment 34): “अधिकता का हिस्सा” sounds like a share of the excess. The formula also says to subtract a number from “आउटपुट” and divide by “सभी पात्र आउटपुट” without making clear that both are counts.  
  Proposed fix: <strong>माप।</strong> अपेक्षा से अधिक का हिस्सा, प्रतिशत अंकों में: दिन के समापन मूल्य पर किसी राउंड राशि (दस की किसी घात का 1, 2, 2.5 या 5 गुना) के 1% के भीतर आने वाले आउटपुट की संख्या में से 3% से 5% दूर की पट्टियों के आधार पर अपेक्षित संख्या घटाई जाती है। इस अंतर को सभी पात्र आउटपुट की संख्या से भाग दिया जाता है। यह माप $10,000 से कम की राशियों के लिए और राशि के आकार के अनुसार दिया गया है।
- **F18** (major, segment 35): “डॉलर-अग्रणी” is an opaque calque in the quoted outcome label. It does not clearly say that the dollar pattern leads.  
  Proposed fix: “पुष्ट: डॉलर का पैटर्न सबसे प्रमुख और छोटी राशियों में केंद्रित”
- **F19** (critical, segment 45): “5% पर साथ में सुधारे गए” does not clearly describe a joint multiple-testing adjustment at the 5% level. The placement of “$10,000 से कम पर” in H2 also leaves it unclear whether the limit applies to both sides of the subtraction.  
  Proposed fix: तीन एकतरफ़ा परीक्षण, जिन पर 5% के स्तर पर संयुक्त रूप से Holm समायोजन लागू किया गया: H1, $10,000 से कम की राशियों में राउंड डॉलर राशियों की अधिकता शून्य से ऊपर है; H2, $10,000 से कम की राशियों में डॉलर की अधिकता से यूरो, येन, पाउंड और युआन की अधिकताओं का चिह्न-सहित योग घटाने पर अंतर शून्य से ऊपर है; H3, $3,000 से कम की राशियों में डॉलर की अधिकता से $30,000 या उससे अधिक की राशियों में डॉलर की अधिकता घटाने पर अंतर शून्य से ऊपर है;
- **F20** (critical, segment 47): “0.1 अंक” leaves the unit of the minimum threshold unspecified; the point is a percentage point on the excess-share measure, not a score.  
  Proposed fix: तुलना के लिए हर मुद्रा की 16 कृत्रिम विनिमय दरें, और किसी द्वितीयक नतीजे को विशिष्ट पैटर्न मानने के लिए 0.1 प्रतिशत अंक की न्यूनतम सीमा;
- **F21** (critical, segment 48): “केवल H1 और H2 पर” and “केवल H1 पर” omit that the named tests must pass, rather than simply be selected or run.  
  Proposed fix: निर्णय का नियम: तीनों परीक्षण पास हों तो अध्ययन का सर्वोच्च नतीजा; केवल H1 और H2 पास हों तो अधिक सीमित नतीजा; केवल H1 पास हो तो आंशिक नतीजा; H1 विफल हो तो कोई नतीजा नहीं।
- **F22** (critical, segment 49): “अकेले कैलेंडर महीनों को पुनः नमूना बनाता है” obscures that individual calendar months are the units resampled. “लॉग में” can mean in a record or log file, rather than on a logarithmic scale.  
  Proposed fix: स्पष्टीकरण: “मूविंग-ब्लॉक” शब्द ऐसे बूटस्ट्रैप के लिए इस्तेमाल हुआ जिसमें नए नमूने बनाते समय एक-एक कैलेंडर महीने को इकाई मानकर चुना जाता है; और “1% के भीतर” तथा “3% से 5%” वाली पट्टियाँ लघुगणकीय पैमाने पर दोनों ओर सममित रूप से लागू की गई हैं।
- **F23** (major, segment 62): “रोज़ का अमेरिकी डॉलर समापन” does not identify a daily closing price quoted in US dollars.  
  Proposed fix: Bitview से अमेरिकी डॉलर में दैनिक समापन मूल्य और ECB की यूरो संदर्भ दरें; सप्ताहांत और छुट्टियों के लिए पिछली उपलब्ध दर इस्तेमाल की गई।
- **F24** (critical, segment 66): “आउटपुट, और 0.001 BTC के गुणज” conflates outputs with amounts. “पट्टियाँ … ढकी जाती हैं” does not explain that the corresponding parts of the background bands are excluded from the calculation.  
  Proposed fix: जिन आउटपुट की राशि डॉलर में किसी राउंड राशि के 5% के भीतर है या 0.001 BTC का गुणज है, उन्हें गिनती से अलग रखा जाता है। पृष्ठभूमि पट्टियों के संगत हिस्सों को भी गणना में शामिल नहीं किया जाता। डॉलर की गणना में हर पात्र आउटपुट शामिल है।
- **F25** (critical, segment 72): “यूरो बताया गया है पर पढ़ा नहीं गया” can imply that euro data were not read. The result is reported but is deliberately not interpreted.  
  Proposed fix: 2020 से 2022 तक का यूरो नतीजा दिया गया है, लेकिन उसकी व्याख्या नहीं की गई, क्योंकि उस मामले में पद्धति से एक ज्ञात विकृति पैदा होती है।
- **F26** (major, segment 74): “चेन का पाठ … दोबारा चलाया जा सकता है” obscures that the operation to be rerun is the extraction from the blockchain.  
  Proposed fix: दैनिक गिनतियाँ प्रकाशित हैं। चेन से डेटा निकालने की प्रक्रिया केवल फुल नोड पर, आपकी अपनी मूल्य और दर फ़ाइलों के साथ, दोहराई जा सकती है।
- **F27** (major, segment 77): “डॉलर का पैटर्न टिकता है” sounds like persistence over time rather than the result of the tests on the under-$10,000 amounts.  
  Proposed fix: <strong>$10,000 से कम की राशियों में डॉलर की राउंड राशियों का पैटर्न दिखा।</strong> पहले से तय तीनों परीक्षण पास हुए। अनुमान पात्र आउटपुट के प्रतिशत अंकों में हैं।
- **F28** (critical, segment 86): “डॉलर घटा अन्य चार” sounds like subtraction of currencies rather than subtraction of the other four currencies’ excess estimates from the dollar excess.  
  Proposed fix: H2: $10,000 से कम की राशियों में डॉलर की अधिकता से अन्य चार मुद्राओं की अधिकताओं का चिह्न-सहित योग घटाने पर बचा अंतर
- **F29** (critical, segment 89): “डॉलर घटा $30,000 और ऊपर” can be read as subtracting a dollar amount rather than subtracting the excess estimate for the higher band.  
  Proposed fix: H3: $3,000 से कम की राशियों में डॉलर की अधिकता से $30,000 या उससे अधिक की राशियों में डॉलर की अधिकता घटाने पर बचा अंतर
- **F30** (major, segment 92): “83 कैलेंडर महीनों को प्रतिस्थापन के साथ पुनः नमूना बनाकर … 10,000 ड्रॉ” does not clearly say what could be selected again or what the 10,000 draws count.  
  Proposed fix: अंतराल 83 कैलेंडर महीनों से 10,000 बार नमूने लेकर निकाले गए। हर नमूने में किसी महीने को एक से अधिक बार चुना जा सकता था। किसी भी परीक्षण में किसी नमूने का नतीजा शून्य तक नहीं पहुँचा।
- **F31** (critical, segment 93): Both occurrences of “$30,000 से ऊपर” exclude the lower endpoint of a band that includes $30,000.  
  Proposed fix: Replace both occurrences of “$30,000 से ऊपर” with “$30,000 या उससे अधिक की राशियों में” and remove the redundant “पर” after the first occurrence.
- **F32** (major, segment 93): “डॉलर की निकट-घटा-अपेक्षित गिनती” is not intelligible enough to tell the reader what the two counts are or what the 97% uses as its basis.  
  Proposed fix: डॉलर में राउंड राशियों के पास मिले आउटपुट की संख्या से अपेक्षित संख्या घटाने पर, सबसे छोटी राशि-श्रेणी में 55.4 मिलियन और बाकी तीनों में मिलाकर लगभग 1.7 मिलियन का अंतर मिला। इसलिए अनुमानित अतिरिक्त राउंड डॉलर राशियों में से लगभग 97% $3,000 से कम की थीं।
- **F33** (major, segment 94): “यह कोई एक वर्ष नहीं है” says that something is not a year, rather than that the pattern was not confined to one year.  
  Proposed fix: <strong>यह पैटर्न किसी एक वर्ष तक सीमित नहीं था।</strong>
- **F34** (critical, segment 97): “और वह कम से कम 0.1 अंक हो” leaves both the referent and the unit unclear. It is the observed estimate that must be at least 0.1 percentage points, in addition to beating all 16 placebo estimates.  
  Proposed fix: किसी द्वितीयक नतीजे को विशिष्ट पैटर्न तभी माना जाता है जब उसका पूरा अंतराल शून्य से ऊपर हो और उसका अनुमान सभी 16 प्लेसीबो अनुमानों से अधिक तथा कम से कम 0.1 प्रतिशत अंक हो।
- **F35** (critical, segment 102): “उतने बड़े प्लेसीबो” can be read as counting exact ties. The column counts placebo estimates at least as large as the observed estimate.  
  Proposed fix: नतीजे के अनुमान के बराबर या उससे अधिक वाले प्लेसीबो
- **F36** (major, segment 103): “पढ़ना” labels the act of reading, not the interpretation assigned to each result.  
  Proposed fix: नतीजे की व्याख्या
- **F37** (critical, segment 107): “पढ़ा नहीं गया” implies that the result or data were not read, when the disclosed limitation is that the reported result was not interpreted.  
  Proposed fix: व्याख्या नहीं की गई
- **F38** (critical, segment 136): “उनके बीच किसी सुधार के बिना” sounds like the data or results were not fixed. The omitted adjustment is a statistical correction across the cells.  
  Proposed fix: अध्ययन इन नतीजों को वर्णनात्मक तौर पर देता है और इनके लिए कोई संयुक्त सांख्यिकीय समायोजन नहीं करता।
- **F39** (critical, segment 137): “3 प्लेसीबो उतने ही बड़े हैं” says that three estimates are exactly equal, not that they are at least as large. “उसे कोई नहीं मिला पढ़ा गया है” obscures the classification.  
  Proposed fix: युआन का अंतराल शून्य से ऊपर है, लेकिन उसके 16 प्लेसीबो अनुमानों में से 3 युआन के अनुमान के बराबर या उससे अधिक हैं। इसलिए इस नतीजे को “कोई विशिष्ट पैटर्न नहीं मिला” की श्रेणी में रखा गया है।
- **F40** (critical, segment 137): “$10,000 से ऊपर” removes the included endpoint, and “0.099 अंक” and “0.1 अंक” do not identify the unit of the estimate and threshold.  
  Proposed fix: 2023 से 2026 तक, $10,000 या उससे अधिक की राशियों के लिए यूरो का 0.099 प्रतिशत अंक का अनुमान सभी प्लेसीबो अनुमानों से अधिक था, लेकिन 0.1 प्रतिशत अंक की न्यूनतम सीमा से ज़रा नीचे था। इसलिए उसे समर्थन के तौर पर नहीं गिना गया।
- **F41** (critical, segment 138): “2.58 अंक” and “2.47 से 3.01 अंक” leave the statistical unit unspecified. “बिटकॉइन-गोल राशियाँ” obscures the proposed explanation: the amounts are round when expressed in BTC, not in dollars.  
  Proposed fix: Use “प्रतिशत अंक” in both places. Replace the last sentence with: अध्ययन के अनुसार, यह इस व्याख्या के अनुरूप है कि बड़ी राशियों में दिखी मामूली अधिकता उन राशियों से आती है जो बिटकॉइन में राउंड हैं। लेकिन पूरे दिन के आँकड़े हटा देने से यह बात तय नहीं होती।
- **F42** (major, segment 139): The finding sentence and the phrase “far less common” are left in English. The finding is not a title or a fixed name, and Hindi readers need both the wording and the comparison it makes.  
  Proposed fix: <strong>शब्दों की जाँच।</strong> अध्ययन का निष्कर्ष-वाक्य है: “2020 से, $10,000 से कम की बिटकॉइन राशियाँ आसपास की राशियों की तुलना में डॉलर में राउंड राशियों पर अधिक बार पड़ी हैं; यूरो, येन, पाउंड और युआन में राउंड राशियाँ कहीं कम आम रही हैं।” ऊपर के आँकड़े इससे मेल खाते हैं। जैसा अध्ययन खुद बताता है, “कहीं कम आम” अनुमानों की तुलना है, मुद्राओं के इस्तेमाल की रैंकिंग नहीं।
- **F43** (major, segment 142): “मुद्रा, आकार, वर्ष और प्लेसीबो तालिका के अनुसार” treats the placebo table as a grouping dimension. The English lists it as one of the five tables.  
  Proposed fix: सभी 11 फ़ाइलें बाइट-दर-बाइट समान थीं: पाँच तालिकाएँ (इनमें मुद्रा, राशि के आकार और वर्ष के अनुसार दी गई तालिकाएँ और प्लेसीबो तालिका शामिल थीं), पाँच चार्ट और नतीजों की फ़ाइल।
- **F44** (critical, segment 144): “लगभग 996 मिलियन लेनदेन के पाठ” and “वह पाठ … चला” obscure the principal reproduction limit: the package rebuilds the analysis, not the extraction from the chain.  
  Proposed fix: पैकेज से दैनिक गिनतियों के आधार पर विश्लेषण दोबारा तैयार किया जा सकता है, लेकिन चेन से लगभग 996 मिलियन लेनदेन का डेटा निकालने की प्रक्रिया नहीं दोहराई जा सकती। अध्ययन ने यह डेटा अपने फुल नोड पर एक डेटा-संग्रह स्क्रिप्ट से निकाला था, जिसे बिना बदलाव के प्रकाशित किया गया है। उस स्क्रिप्ट को दोबारा चलाने के लिए फुल नोड और आपकी अपनी मूल्य और विनिमय-दर फ़ाइलें चाहिए। ऐसा करने पर डेटा नए सिरे से निकलेगा; वह मूल निष्कर्षण की हूबहू पुनरावृत्ति नहीं होगी।
- **F45** (critical, segment 145): “अकेले महीनों को पुनः नमूना बनाता है” obscures the sampling unit, and “लॉग में” can refer to a log file rather than a logarithmic scale.  
  Proposed fix: प्रोटोकॉल में मूविंग-ब्लॉक बूटस्ट्रैप लिखा था, लेकिन कोड नए नमूने बनाने के लिए एक-एक महीने को इकाई मानकर चुनता है। लगातार महीनों के ब्लॉकों वाली जाँच खंड 4 में है। “1% के भीतर” और “3% से 5%” की पट्टियाँ लघुगणकीय पैमाने पर दोनों ओर सममित रूप से लागू की गई हैं।
- **F46** (critical, segment 145): “बाहरी किनारे … नहीं खिसकते” makes the bound sound like an observed fact or general rule. The literal-percentage bands were not recomputed, and the English says what would happen if they were.  
  Proposed fix: सीधे प्रतिशत पर आधारित पट्टियों की दोबारा गणना नहीं की गई। अध्ययन के मुताबिक, अगर उनकी दोबारा गणना की जाती, तो उनके बाहरी किनारे राउंड राशि के एक प्रतिशत के चौथाई हिस्से से अधिक नहीं खिसकते।
- **F47** (major, segment 147): “डॉलर के इनवॉइस बदलने” suggests changing the invoices themselves rather than converting the amounts on dollar-denominated invoices. “हर एक इकाई तय कर सकती है” also makes it unclear that each of the three listed sources could set the unit.  
  Proposed fix: कोई व्यक्ति, वॉलेट की डिफ़ॉल्ट सेटिंग, या डॉलर में जारी बिलों की राशि का मुद्रा-रूपांतरण करने वाली भुगतान सेवा—इनमें से कोई भी तय कर सकता है कि राशि किस इकाई में हो।
- **F48** (critical, segment 149): “0.2 से 0.3 अंक” leaves out the percentage-point scale of the detection limit, and “पैटर्न चूके जा सकते हैं” obscures that a real smaller pattern could escape detection.  
  Proposed fix: लगभग 0.2 से 0.3 प्रतिशत अंक से छोटे पैटर्न शायद पकड़ में न आएँ। इसलिए “कोई नहीं मिला” का मतलब यह नहीं है कि कोई पैटर्न था ही नहीं।
- **F49** (major, segment 153): “सॉफ़्टवेयर … डिफ़ॉल्ट रूप से डॉलर पर चलता है” can imply that the software operates or transacts in dollars, rather than that it selects dollars as its default currency.  
  Proposed fix: खुला प्रश्न यह है कि डॉलर की बढ़त का कितना हिस्सा दुनिया में डॉलर की भूमिका से आता है और कितना ऐसे सॉफ़्टवेयर से जिसकी डिफ़ॉल्ट मुद्रा डॉलर है।
- **F50** (major, segment 154): “इनवॉइस बदलने” again suggests editing invoices rather than converting their amounts between currencies. “इस पर अध्ययन की अपनी सूची हैं कि” makes it unclear that these are the study’s own proposed next tests.  
  Proposed fix: यहाँ बताए गए प्रश्न के लिए एक छोटा कदम भी मदद करता: अध्ययन की अपनी सूची में आगे परखने के लिए दो सवाल हैं—क्या डॉलर में राउंड राशियाँ डॉलर की विनिमय दर के उतार-चढ़ाव के साथ बदलती हैं, और पैटर्न का कितना हिस्सा उन भुगतान सेवाओं से आता है जो डॉलर में जारी बिलों की राशि का मुद्रा-रूपांतरण करती हैं?
- **F51** (critical, segment 157): “दैनिक समापन पर रूपांतरण” can mean the conversion was performed at closing time. The limitation is that it used the daily closing price rather than the price at the time of day when an amount was set.  
  Proposed fix: दैनिक समापन मूल्य के आधार पर किया गया रूपांतरण उन राउंड राशियों को नहीं पकड़ पाता जो दिन के दूसरे समय पर तय की गई थीं।
- **F52** (critical, segment 158): “अधिकता गलत होती” can suggest the excess itself would be wrong rather than the estimate being off if the smoothness assumption fails.  
  Proposed fix: हर राउंड संख्या के ठीक आसपास की राशियों से अनुमान लगाया जाता है कि संयोग से कितनी राशियाँ वहाँ मिलतीं। इसमें मान लिया जाता है कि उस पैमाने पर राशियों का फैलाव अचानक नहीं बदलता। अगर ऐसा नहीं होता, तो अधिकता का अनुमान गलत होता।

## Could not verify

- The published Hindi wording of the cited study’s title, finding sentence, and outcome label was not supplied, so I could not check that the quotations and cross-reference match it exactly.
