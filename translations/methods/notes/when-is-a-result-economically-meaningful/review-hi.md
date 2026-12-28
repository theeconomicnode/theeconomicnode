# Translation review: /hi/methods/notes/when-is-a-result-economically-meaningful/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f4168a702c0736a6b8b6e0df25996f4f55c11d4d4d5df14804909fb1ff1c9a46`; 15837 tokens in, 8197 out; about $0.11.

## Verdict

Only after the fixes below. The Hindi needs to preserve the hypothetical nature of the thresholds and tests, identify what the reported ratios measure, and distinguish bitcoin moving from bitcoin being paid to someone.

## Findings

- **F1** (major, segment 2): “सांख्यिकीय रूप से वास्तविक परिणाम” is an opaque calque in a standalone description. It can read as a claim that the result has been established as real, rather than that the effect is detectable in a statistical test. “हम” also drops the explicit reference to the project's studies.  
  Proposed fix: सांख्यिकीय परीक्षण में किसी प्रभाव का पता चलना ही काफ़ी क्यों नहीं है: हम अपने अध्ययनों में डेटा देखने से पहले कैसे तय करते हैं कि मायने रखने वाला सबसे छोटा प्रभाव कितना है और परीक्षण किन प्रभावों का पता लगा सकता है।
- **F2** (major, segment 5): “गिने जाने के लिए” suggests that smaller differences are excluded from the count. The English means that a difference must reach a minimum size to be considered meaningful.  
  Proposed fix: इसलिए परीक्षण से पहले हम तय करते हैं कि किसी अंतर को सार्थक मानने के लिए वह कितना बड़ा होना चाहिए।
- **F3** (major, segment 6): “गिने जाने” and “वह गिना गया” describe counting rather than meeting the criterion. “परिणाम अधिकतम 47.2% था” leaves the measured quantity implicit, and “पूरी नहीं हुई” does not clearly say that it was the criterion that was not met.  
  Proposed fix: <b>उदाहरण के लिए:</b> एक अध्ययन में पहले से तय किया गया कि अंतर में कम से कम दो गुने का बदलाव हो, तभी उसे सार्थक माना जाए। मापा गया बदलाव लगभग आठ गुने का था, इसलिए उसे सार्थक माना गया। एक दूसरे परीक्षण में कसौटी कम से कम 50% की कमी थी, लेकिन कमी अधिकतम 47.2% थी। नतीजा कसौटी के क़रीब था, लेकिन दर्ज किया गया कि कसौटी पूरी नहीं हुई।
- **F4** (critical, segment 9): “समझने का तरीका बदलना पड़े” turns a question about whether the evidence warrants a different understanding into one about having to change it. “जो मायने रखेगा” renders the hypothetical “would matter” as a future statement.  
  Proposed fix: इससे यह पता नहीं चलता कि अंतर इतना बड़ा है या नहीं कि उसके आधार पर Bitcoin को समझने का तरीका बदलना उचित हो। इसलिए अब हमारी हर लिखित परीक्षण योजना, परीक्षण शुरू होने से पहले, दो और संख्याएँ तय करती है: मायने रखने वाला सबसे छोटा प्रभाव और वह सबसे छोटा प्रभाव जिसका परीक्षण से पता लगाया जा सकता है।
- **F5** (major, segment 11): “चेन पर हर कॉइन” introduces both terms without the required first-use glosses and uses “कॉइन” instead of “सिक्का”. A reader can miss that this is a count of separately recorded pieces, not a count of whole bitcoins.  
  Proposed fix: जब कोई अध्ययन बिटकॉइन की चेन (लेनदेन दर्ज करने वाली ब्लॉकचेन) पर हर सिक्के (यानी बिटकॉइन के हर अलग हिस्से, चाहे उसकी मात्रा कितनी भी हो) को गिनता है,
- **F6** (major, segment 14): “पुष्टि वाले डेटा” can suggest data that already confirm the result. “Confirming data” identifies the data's role in the test, not what the data show, and the glossary fixes the term as “पुष्टि डेटा”.  
  Proposed fix: 11 दिसंबर 2026 से, हर लिखित परीक्षण योजना (हमारा “फ़्रीज़ किया गया प्रोटोकॉल”) पुष्टि डेटा की जाँच से पहले यह बताती है:
- **F7** (critical, segment 15): “नहीं बदलेगा” uses a future assertion where the English defines a hypothetical consequence of an effect falling below the threshold.  
  Proposed fix: प्रभाव का वह आकार जिससे कम प्रभाव मिलने पर, परिणाम की सांख्यिकीय मज़बूती चाहे जो हो, इस बात में कोई बदलाव नहीं होता कि पाठक को व्यवहार का वर्णन कैसे करना चाहिए।
- **F8** (major, segment 17): “क्या कुछ bitcoin में आँका जाता है” asks whether anything is valued or appraised in bitcoin, which need not mean its price is set in bitcoin.  
  Proposed fix: [क्या किसी चीज़ की क़ीमत बिटकॉइन में तय होती है, या सबकी क़ीमत डॉलर में तय होती है?]
- **F9** (major, segment 18): “कॉइन का आकार और टर्नओवर” omits bitcoin from a heading that names coins, uses the wrong glossary term, and leaves “टर्नओवर” open to the familiar reading of business revenue rather than a rate of movement.  
  Proposed fix: गणना सहित एक उदाहरण: बिटकॉइन के सिक्कों का आकार और उनके आगे भेजे जाने की दर
- **F10** (major, segment 19): The translated title turns “move” into “खर्च होते हैं”, and the body then uses “खर्च” without explaining that it does not necessarily mean payment. “कॉइन” is not the fixed Hindi term, and “रखा bitcoin” obscures that the study measures the bitcoin contained in the pieces.  
  Proposed fix: हमारा अध्ययन <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [बिटकॉइन नेटवर्क पर बड़े सिक्के ज़्यादा तेज़ी से आगे भेजे जाते हैं, लेकिन अंतर घटा है] पूछता है कि अलग-अलग आकार के सिक्कों में शामिल बिटकॉइन कितनी तेज़ी से खर्च होता है (यानी चेन पर आगे भेजा जाता है, ज़रूरी नहीं कि यह भुगतान हो), और क्या यह दर इन तीन अवधियों के बीच बदली: 2014–19, 2020–22 और 2023–25।
- **F11** (critical, segment 19): “इससे छोटे अंतर इस बात को नहीं बदलते” states a general fact where the English gives the protocol's hypothetical reasoning: smaller differences “would not change” the description.  
  Proposed fix: प्रोटोकॉल इसका कारण एक पंक्ति में देता है: अगर अंतर इससे छोटे होते, तो इससे यह नहीं बदलता कि पाठक को अलग-अलग आकार के सिक्कों के खर्च होने के ढंग का वर्णन कैसे करना चाहिए।
- **F12** (major, segment 21): “कॉइन के टर्नओवर का फ़िट किया गया अनुपात” uses the wrong coin term and does not make clear to a Hindi reader that the fitted ratio compares the spending rates for the largest and smallest size groups.  
  Proposed fix: मॉडल से आँका गया सबसे बड़े और सबसे छोटे आकार के सिक्कों की खर्च होने की दरों का अनुपात 2014–19 में लगभग 54, 2020–22 में 38 और 2023–25 में 6.5 था।
- **F13** (critical, segment 22): “हटाने से ... घट जाएगा” makes the test question sound like a prediction about what will happen. The English asks what would happen under a hypothetical removal. “कॉइन का टर्नओवर” also leaves the measured rate unclear.  
  Proposed fix: दूसरे परीक्षण का सवाल था: अगर सबसे बड़े सिक्के (जिनमें बनाए जाने के समय 10,000 BTC या उससे अधिक था) हटा दिए जाते, तो क्या 2020–22 में 100+ BTC वाले सिक्कों के खर्च होने की दर कम से कम आधी घटती? यह दर अधिकतम 47.2% घटी।
- **F14** (major, segment 25): “क्षमता का आकलन अलग-अलग आधारों पर किया जाता है” says that the assessment of detection capability differs. The English says that detection itself works differently depending on the design.  
  Proposed fix: अलग-अलग परीक्षण डिज़ाइनों में प्रभाव का पता लगाने का तरीका अलग होता है, और प्रोटोकॉल बताता है कि कौन-सा तरीका लागू होता है:
- **F15** (critical, segment 26): “आकार के अनुपात लगभग 8 से 100 से अधिक तक” attaches the numbers to the sizes of the coins themselves. In this example the ratios compare spending rates across coin sizes.  
  Proposed fix: इसके प्रोटोकॉल में दर्ज है कि अन्वेषण के दौरान अलग-अलग आकार के सिक्कों की खर्च होने की दरों के जो अनुपात दिखे (लगभग 8 से लेकर 100 से भी अधिक तक), वे 2 गुने से कहीं बड़े थे।
- **F16** (major, segment 26): “महीनों की पुनर्प्रतिचयन” obscures that months are the units resampled. “विफलता जानकारी देने वाली होती” can be read as a failure of the test procedure, rather than a negative result that would have been informative.  
  Proposed fix: इसके अंतराल महीनों को इकाई मानकर दोबारा नमूने लेने से बनते हैं। वे बताते हैं कि कोई आँकड़ा खास महीनों पर कितना निर्भर है, न कि नमूना लेने से कितनी अनिश्चितता पैदा हुई। अंतिम उपवाक्य के लिए: “इसलिए अगर परीक्षण में अपेक्षित प्रभाव नहीं मिलता, तो वह नतीजा भी जानकारी देता।”
- **F17** (major, segment 29): “क्या वह ज्ञात बातों को बदलता है” can be read as asking whether the result changes the facts themselves. The editorial question is whether it changes what is known.  
  Proposed fix: और क्या उससे अब तक की जानकारी में कोई बदलाव आता है?
- **F18** (major, segment 32): “ज़्यादा तेज़ी से खर्च होते हैं” turns movement into spending in the translated title and differs from the wording needed for the same citation in segment 19.  
  Proposed fix: [बिटकॉइन नेटवर्क पर बड़े सिक्के ज़्यादा तेज़ी से आगे भेजे जाते हैं, लेकिन अंतर घटा है]
- **F19** (major, segment 44): “सूचकांक” suggests a numerical or statistical index. This metadata label refers to the publication listing in the research register.  
  Proposed fix: प्रकाशन सूची

## Could not verify

- The supplied segments do not show whether “why we timestamp our tests” in segment 17 is the linked page’s formal title or descriptive link text.

## Minimal-diff review, 2026-12-28

Segments [6, 9, 15, 19, 21, 22, 26] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The Hindi needs to distinguish the movement of bitcoin from payment, preserve the conditional definition of a meaningful effect, and make clear what the reported ratios, bounds, and test outcomes refer to.

- **F20** (major, segment 6): In ‘उस मामूली चूक को "पूरी नहीं हुई" के रूप में दर्ज किया गया’, ‘पूरी नहीं हुई’ appears to refer to the near miss itself. It was the 50% criterion that was not met.  
  Proposed fix: नतीजा कसौटी से थोड़ा नीचे रहा, इसलिए दर्ज किया गया कि कसौटी पूरी नहीं हुई।
- **F21** (major, segment 9): The construction ‘डेटा का "कोई अंतर नहीं" से मेल बिठाना’ makes the data sound like the agent doing the reconciling and leaves the no-difference assumption as a fragment. The point is that the observed data are hard to reconcile with the assumption that the two groups do not differ.  
  Proposed fix: इससे बस इतना पता चलता है कि डेटा को इस मान्यता से मिलाना कठिन है कि दोनों समूहों के बीच कोई अंतर नहीं है।
- **F22** (critical, segment 15): ‘नहीं बदलता’ states the consequence as a plain assertion. The English defines the threshold by what would not change if the effect were below it, regardless of statistical strength.  
  Proposed fix: <b>आर्थिक रूप से सार्थक सबसे छोटा प्रभाव।</b> अगर प्रभाव इससे छोटा होता, तो परिणाम से यह नहीं बदलता कि पाठक को व्यवहार का वर्णन कैसे करना चाहिए, चाहे परिणाम सांख्यिकीय रूप से कितना भी मज़बूत हो। इसे शोध-प्रश्न के आधार पर चुना जाता है, डेटा के आधार पर नहीं।
- **F23** (major, segment 19): The bracketed title renders ‘move faster’ as ‘ज़्यादा तेज़ी से खर्च होते हैं’. Without a gloss, this can read as spending on purchases; the English title says that the coins move faster.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">On Bitcoin, big coins move faster, but the gap has narrowed</a> [Bitcoin पर बड़े सिक्के ज़्यादा तेज़ी से आगे भेजे जाते हैं, पर अंतर घटा है]
- **F24** (major, segment 19): In ‘अलग-अलग आकार के सिक्कों में मौजूद bitcoin कितनी तेज़ी से खर्च होता है’, neither ‘सिक्कों’ nor ‘खर्च होता है’ is explained. A Hindi reader can take these to mean whole bitcoins and payments, rather than separate pieces of bitcoin of any size and movement on the chain.  
  Proposed fix: पूछता है कि अलग-अलग आकार के सिक्कों (यानी बिटकॉइन के अलग-अलग टुकड़ों) में मौजूद बिटकॉइन कितनी तेज़ी से खर्च होता है (यानी चेन पर आगे भेजा जाता है, ज़रूरी नहीं कि भुगतान के तौर पर), और क्या यह दर इन तीन अवधियों के बीच बदली: 2014–19, 2020–22 और 2023–25।
- **F25** (critical, segment 21): ‘सबसे बड़े और सबसे छोटे आकार वाले सिक्कों के बीच का फ़िट किया गया अनुपात’ can be read as the ratio of the coin sizes themselves. The values 54, 38 and 6.5 refer to the fitted ratio of spending rates for those size groups.  
  Proposed fix: सबसे बड़े और सबसे छोटे आकार वाले सिक्कों के खर्च होने की दरों का मॉडल से निकाला गया अनुपात 2014–19 में लगभग 54, 2020–22 में 38 और 2023–25 में 6.5 था।
- **F26** (major, segment 21): ‘अंतराल के निचले सिरे पर परखा गया’ does not clearly say that the lower endpoint was used to judge whether the twofold criterion was met.  
  Proposed fix: परीक्षण ने पूछा कि क्या सबसे ऊँचे और सबसे कम अनुपात वाली अवधियों के बीच कम से कम 2 गुना का अंतर था। इसका फ़ैसला अंतराल के निचले सिरे के आधार पर किया गया।
- **F27** (critical, segment 22): ‘टर्नओवर अधिकतम 47.2% घटा’ drops the link to excluding the very largest coins. It can read as an observed fall in turnover over time, rather than the reduction obtained when those coins were excluded.  
  Proposed fix: उन सबसे बड़े सिक्कों को हटाने पर टर्नओवर में अधिकतम 47.2% की कमी आई।
- **F28** (major, segment 26): ‘महीनों की पुनर्प्रतिचयन’ obscures that months are the units being resampled, and ‘नमूना लेने से पैदा हुई अनिश्चितता नहीं’ leaves the key limitation dangling. The intervals describe sensitivity to particular months, not sampling uncertainty.  
  Proposed fix: इसके अंतराल महीनों का पुनर्प्रतिचयन (resampling) करके निकाले जाते हैं। वे बताते हैं कि कोई आँकड़ा खास महीनों पर कितना निर्भर है; वे नमूना लेने से पैदा हुई अनिश्चितता नहीं बताते।
