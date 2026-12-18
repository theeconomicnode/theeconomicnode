# Translation review: /hi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `a8885cf9886c94b8e90fe2c13c85cc1ec163b68f7816152616cf73529ad73c1a`; 9287 tokens in, 9049 out; about $0.05.

## Verdict

Only after the fixes below. Several passages obscure what the studies measured, change the comparison behind a finding, or blur the distinction between exploiting Bitcoin’s rules and altering them.

## Findings

- **F1** (major, segment 2): “उन्होंने क्या पाया और क्या नहीं दिखाते” refers to the studies collectively and does not clearly say that the path gives the finding and limitation of each study.  
  Proposed fix: मुद्रा के रूप में Bitcoin से जुड़े किसी सवाल से शुरू करें। पढ़ने के हर रास्ते में उस सवाल से जुड़े हमारे अध्ययनों की एक छोटी सूची है। उसमें बताया गया है कि हर अध्ययन में क्या पाया गया और वह क्या नहीं दिखाता।
- **F2** (major, segment 5): “Bitcoin को एक अर्थव्यवस्था के रूप में अध्ययन करता है” is grammatically broken, and “व्यवस्था कैसे एक साथ टिकी रहती है” obscures the question of how the system holds together.  
  Proposed fix: The Economic Node एक अर्थव्यवस्था के रूप में Bitcoin का अध्ययन करता है: मुद्रा के रूप में उसका इस्तेमाल कैसे होता है, उसे इस्तेमाल करने की लागत क्या है और यह व्यवस्था कैसे कायम रहती है। नीचे दिए गए सवालों में से कोई एक चुनें और देखें कि उससे जुड़े अध्ययनों में क्या पाया गया और वे क्या नहीं दिखा सकते।
- **F3** (major, segment 6): “संख्याएँ संपादकीय पढ़ने का क्रम हैं” obscures that the numbers mark a reading order chosen by the editors. “अपने आप में पूरा है” claims completeness rather than saying each study stands on its own.  
  Proposed fix: <b>रास्ता कैसे पढ़ें।</b> संख्याएँ पढ़ने का वह क्रम बताती हैं जिसे संपादकों ने इसलिए चुना है कि उस क्रम में पढ़ना आसान हो। ये सिद्ध किए गए चरणों की कड़ी नहीं हैं। हर अध्ययन को अलग से पढ़ा जा सकता है, और कोई भी अध्ययन किसी दूसरे पर निर्भर नहीं है।
- **F4** (major, segment 8): “चेन” leaves the standalone topic label unclear. “The chain” here refers to the blockchain.  
  Proposed fix: ब्लॉकचेन क्या दिखाता है
- **F5** (major, segment 11): “जमा रहता है” can mean that bitcoin remains deposited or idle, rather than that it is saved.  
  Proposed fix: <a href="#spent">क्या बिटकॉइन खर्च किया जाता है या बचाकर रखा जाता है?</a>
- **F6** (major, segment 12): “नियमों से छेड़छाड़” suggests tampering with the rules themselves. “Game” means exploiting the way the existing rules work.  
  Proposed fix: <a href="#miners">क्या माइनर Bitcoin के नियमों का चालाकी से फ़ायदा उठा सकते हैं?</a>
- **F7** (major, segment 13): “बिटकॉइन में गिनते हैं” reads as literal counting rather than using bitcoin or dollars as the unit in which people reckon amounts.  
  Proposed fix: <a href="#dollars">क्या लोग बिटकॉइन में हिसाब लगाते हैं या डॉलर में?</a>
- **F8** (major, segment 15): “जमा रहता है” can mean that bitcoin remains deposited or idle, rather than that it is saved.  
  Proposed fix: क्या बिटकॉइन खर्च किया जाता है या बचाकर रखा जाता है?
- **F9** (major, segment 16): “कॉइन कितनी बार चलते हैं और कितने बड़े हैं” can be read as how often coins circulate or are accepted and how large they are, rather than how often they are transferred and how much bitcoin they hold.  
  Proposed fix: लेकिन कॉइन कितनी बार स्थानांतरित होते हैं और उनमें कितनी राशि है, इससे काफ़ी कुछ पता चलता है।
- **F10** (major, segment 17): In the bracketed title, “बिटकॉइन कम चलता है” can mean that bitcoin is less widely accepted. The title is about movement of coins.  
  Proposed fix: [छोटे बिटकॉइन कॉइन ज़्यादा बार स्थानांतरित होते हैं; कुल मिलाकर बिटकॉइन कम स्थानांतरित होता है]
- **F11** (critical, segment 18): “उतनी ही उम्र के कॉइन के पहले के चलन से” obscures the finding’s comparison: small coins today are spent more often than coins of the same age were spent in the past.  
  Proposed fix: छोटे बिटकॉइन कॉइन अब पहले के दौर में उसी उम्र के कॉइन की तुलना में ज़्यादा बार खर्च होते हैं। वहीं, कुल मिलाकर बिटकॉइन कम खर्च होता है, और यह अभी तय नहीं है कि इस कमी का कितना हिस्सा सिर्फ़ कॉइन की अधिक उम्र की वजह से है।
- **F12** (major, segment 21): “तेज़ी से चलते हैं” leaves it unclear whether the title concerns how quickly transfers complete or the rate at which the coins move. The finding below is about the rate of movement.  
  Proposed fix: [बड़े बिटकॉइन कॉइन के स्थानांतरण की दर ज़्यादा है, लेकिन अंतर घटा है]
- **F13** (critical, segment 22): “तेज़ी से घटा है” suggests a rapid pace of decline. “Narrowed sharply since 2014–19” describes a large narrowing relative to that period, not the speed at which it happened.  
  Proposed fix: बड़े कॉइन में रखा बिटकॉइन, रखी गई राशि के हिसाब से, छोटे कॉइन में रखे बिटकॉइन की तुलना में कहीं ज़्यादा बार खर्च होता है, पर 2014–19 के दौर से अब तक यह अंतर बहुत घट गया है।
- **F14** (critical, segment 26): “मुख्य गोल इकाइयों की तुलना में डॉलर में” obscures that the comparison is between frequencies of round amounts under two denominations. “बहुत दुर्लभ हो गई हैं” replaces a large decline in frequency with a claim of absolute rarity.  
  Proposed fix: Bitcoin नेटवर्क पर दर्ज छोटी राशियों में अब डॉलर में गोल संख्याएँ, बिटकॉइन की गोल मान वाली मुख्य इकाइयों में गोल संख्याओं की तुलना में, ज़्यादा बार दिखती हैं। इसकी मुख्य वजह यह है कि बिटकॉइन में गोल संख्या वाली राशियाँ पहले से कहीं कम दिखती हैं।
- **F15** (major, segment 27): “डॉलर में गोल या बिटकॉइन में गोल” leaves the numerical meaning of “round” unclear. The study examines whether the recorded amounts are round numbers in either denomination.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह देखता है कि राशियाँ किस रूप में दर्ज हैं: क्या वे डॉलर में गोल संख्याएँ हैं या बिटकॉइन में।
- **F16** (major, segment 29): “बिटकॉइन में गिनते हैं” reads as literal counting rather than using bitcoin or dollars as the unit in which people reckon amounts.  
  Proposed fix: क्या लोग बिटकॉइन में हिसाब लगाते हैं या डॉलर में?
- **F17** (major, segment 30): “राशियाँ कैसे गोल की जाती हैं” readily reads as a claim that the blockchain reveals the procedure someone used to round amounts. The observable feature is the pattern of round numbers in the recorded amounts.  
  Proposed fix: बिटकॉइन से भुगतान करने वाले लोग भी डॉलर में सोच रहे हो सकते हैं। ब्लॉकचेन से पता चलता है कि दर्ज राशियाँ किस तरह गोल संख्याओं में दिखती हैं।
- **F18** (critical, segment 32): “मुख्य गोल इकाइयों की तुलना में डॉलर में” obscures that the comparison is between frequencies of round amounts under two denominations. “बहुत दुर्लभ हो गई हैं” replaces a large decline in frequency with a claim of absolute rarity.  
  Proposed fix: Bitcoin नेटवर्क पर दर्ज छोटी राशियों में अब डॉलर में गोल संख्याएँ, बिटकॉइन की गोल मान वाली मुख्य इकाइयों में गोल संख्याओं की तुलना में, ज़्यादा बार दिखती हैं। इसकी मुख्य वजह यह है कि बिटकॉइन में गोल संख्या वाली राशियाँ पहले से कहीं कम दिखती हैं।
- **F19** (major, segment 37): “ज़रूरत से ज़्यादा महँगी” asks whether the bid costs more than necessary. The English asks whether small senders pay more than they should, in the context of fairness.  
  Proposed fix: क्या इस बोली में छोटे प्रेषकों को उससे ज़्यादा चुकाना पड़ता है जितना उन्हें चुकाना चाहिए?
- **F20** (critical, segment 39): “सामान्य शुल्क दर” can read as a standard fee rate, rather than a typical observed rate. “सबसे सस्ते लेनदेन में बदलाव” does not identify what changed most: the fee rates for those transactions.  
  Proposed fix: 2016 से 2024 तक, जब ब्लॉक 10% धीमे आए, तो आम तौर पर दिखने वाली शुल्क दर लगभग 36% ज़्यादा थी, और सबसे कम शुल्क वाले लेनदेन की शुल्क दरों में सबसे ज़्यादा बदलाव हुआ।
- **F21** (major, segment 42): In the bracketed title, “बिटकॉइन कम चलता है” can mean that bitcoin is less widely accepted. The title is about movement of coins.  
  Proposed fix: [छोटे बिटकॉइन कॉइन ज़्यादा बार स्थानांतरित होते हैं; कुल मिलाकर बिटकॉइन कम स्थानांतरित होता है]
- **F22** (critical, segment 43): “उतनी ही उम्र के कॉइन के पहले के चलन से” obscures the finding’s comparison: small coins today are spent more often than coins of the same age were spent in the past.  
  Proposed fix: छोटे बिटकॉइन कॉइन अब पहले के दौर में उसी उम्र के कॉइन की तुलना में ज़्यादा बार खर्च होते हैं। वहीं, कुल मिलाकर बिटकॉइन कम खर्च होता है, और यह अभी तय नहीं है कि इस कमी का कितना हिस्सा सिर्फ़ कॉइन की अधिक उम्र की वजह से है।
- **F23** (major, segment 47): “नियमों से छेड़छाड़” suggests tampering with the rules themselves. “Game” means exploiting the way the existing rules work.  
  Proposed fix: क्या माइनर Bitcoin के नियमों का चालाकी से फ़ायदा उठा सकते हैं?
- **F24** (major, segment 48): “नियमों का पालन करें” and “नियमों को तोड़ने-मरोड़ने” recast the question as one of compliance versus rule-breaking. The English asks whether miners behave as intended even when the rules reward gaming them.  
  Proposed fix: Bitcoin के नियम उन माइनरों से ठीक ढंग से काम करने की अपेक्षा करते हैं जो एक-दूसरे से होड़ करते हैं और जिनकी पहचान मालूम नहीं होती। जब नियमों का चालाकी से फ़ायदा उठाने पर इनाम मिलता हो, तो क्या माइनर ऐसा करते हैं?
- **F25** (critical, segment 49): “इस पर अमल करने का कोई संकेत नहीं” can refer to implementing or following the reset itself. The finding is that there is no sign miners acted on the temptation.  
  Proposed fix: [Bitcoin का माइनिंग रीसेट माइनरों को लुभाता है। माइनरों ने इस प्रलोभन में आकर कोई कदम उठाया हो, इसका कोई संकेत नहीं है।]
- **F26** (critical, segment 50): “अब तक” implies coverage through the present, which the English does not specify. “मुश्किल से ही खिसकाया गया” can suggest that shifting the recorded times was difficult, rather than that the observed shift was very small.  
  Proposed fix: 2009 से गिनी गई दो-दो हफ़्तों की 235 अवधियों में हमें कोई संकेत नहीं मिला कि माइनरों ने ऐसा मिलकर किया: रीसेट से पहले ब्लॉक आने की रफ़्तार में कोई ख़ास कमी नहीं आई, और दर्ज समय में बस नाममात्र का खिसकाव दिखा।
- **F27** (major, segment 51): “दो हफ़्ते के कठिनाई रीसेट” can make two weeks sound like the duration of the reset itself. “तोड़ने-मरोड़ने” also suggests breaking or altering the mechanism rather than trying to influence it to the miners’ advantage.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह परखता है कि क्या माइनरों ने दो हफ़्तों के चक्र पर होने वाले माइनिंग कठिनाई के रीसेट को अपने पक्ष में मोड़ने के लिए मिलकर काम किया।
- **F28** (critical, segment 52): “पैमानों से छोटे प्रभाव” suggests effects smaller than scales or metrics. The limitation is that the study cannot rule out effects below thresholds set in advance.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> यह न तो किसी एक माइनर या पूल की अलग-थलग हेराफेरी को खारिज कर सकता है, न उन प्रभावों को जो हमारी पहले से तय की गई सीमाओं से नीचे हैं।
- **F29** (critical, segment 54): “सामान्य शुल्क दर” can read as a standard fee rate, rather than a typical observed rate. “सबसे सस्ते लेनदेन में बदलाव” does not identify what changed most: the fee rates for those transactions.  
  Proposed fix: 2016 से 2024 तक, जब ब्लॉक 10% धीमे आए, तो आम तौर पर दिखने वाली शुल्क दर लगभग 36% ज़्यादा थी, और सबसे कम शुल्क वाले लेनदेन की शुल्क दरों में सबसे ज़्यादा बदलाव हुआ।
- **F30** (major, segment 55): “कोई अगला चरण नहीं” denies that the study is the next stage, but a follow-up need not be a formal stage. The English explicitly says this is not a follow-up study.  
  Proposed fix: यह अपनी पद्धति वाला एक अलग अध्ययन है, कोई फ़ॉलो-अप अध्ययन नहीं।
- **F31** (major, segment 59): “किसी अध्ययन को खींचकर फ़िट करने” is a literal calque that obscures the point: the authors do not force an existing study to answer a question for which more evidence is needed.  
  Proposed fix: जहाँ किसी सवाल का जवाब देने के लिए और प्रमाण चाहिए, वहाँ हम किसी अध्ययन से ज़बरदस्ती उसका जवाब निकालने के बजाय साफ़ कहते हैं कि और प्रमाण चाहिए।

## Could not verify

- Segments 26 and 32 do not identify which units count as “bitcoin’s main round units.” The wording preserves that category without supplying a definition.
