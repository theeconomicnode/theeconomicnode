# Translation review: /hi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ac060eb9b71332bc040ba85c625027305983598632d83b9a94e05f1de5c7cbe4`; 16451 tokens in, 9348 out; about $0.06.

## Verdict

Only after the fixes below. The Hindi needs to distinguish on-chain movement from payment or expenditure, keep the aggregate bitcoin finding separate from the movement of individual coins, and preserve the mining study’s time scope.

## Findings

- **F1** (major, segment 2): The standalone description drops “our” from “our studies,” leaving the source of the findings unspecified.  
  Proposed fix: और देखें कि हमारे अध्ययनों में क्या मिला और वे क्या नहीं दिखा सकते।
- **F2** (major, segment 19): “सिर्फ़ कॉइन को” uses the wrong term and omits the first-use definition. Readers may take “कॉइन” to mean whole bitcoins or cryptocurrencies rather than separate pieces of bitcoin of any size.  
  Proposed fix: हम लोगों को नहीं देख सकते। हमें सिर्फ़ बिटकॉइन के सिक्के (बिटकॉइन के अलग-अलग टुकड़े) दिखते हैं: वे कितनी बार स्थानांतरित होते हैं और हर सिक्के में कितना बिटकॉइन है।
- **F3** (critical, segment 24): “ज़्यादा तेज़ी से खर्च होते हैं” can mean that the coins are used for purchases more quickly. The standalone title says they move faster, not that they are spent on purchases. “कॉइन” also departs from the fixed term.  
  Proposed fix: Keep the English link text as is and replace the bracketed translation with: [बिटकॉइन के बड़े सिक्के ज़्यादा तेज़ी से स्थानांतरित होते हैं, लेकिन अंतर घटा है]
- **F4** (critical, segment 25): At the first use of “spent” as a study measure, “खर्च होता है” has no on-chain gloss and can be read as expenditure. “रखी गई राशि के हिसाब से” also leaves unclear that the comparison is relative to the amount of bitcoin in each size group.  
  Proposed fix: हर आकार के सिक्कों में मौजूद बिटकॉइन की मात्रा के अनुपात में देखें, तो बड़े सिक्कों में मौजूद बिटकॉइन छोटे सिक्कों में मौजूद बिटकॉइन की तुलना में कहीं ज़्यादा बार खर्च होता है (यानी चेन—ब्लॉकचेन—पर आगे भेजा जाता है, ज़रूरी नहीं कि यह भुगतान हो)। लेकिन 2014–19 के दौर से यह अंतर बहुत घट गया है।
- **F5** (major, segment 26): “अलग-अलग आकार के कॉइन” breaks the link with the defined unit “सिक्का” and can be read as different cryptocurrencies rather than pieces of bitcoin of different sizes.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह अध्ययन तुलना करता है कि अलग-अलग आकार के सिक्के कितनी बार खर्च होते हैं।
- **F6** (major, segment 27): “कॉइन की हलचल” can suggest market activity. The limitation is specifically about movements of the defined bitcoin units, including transfers between wallets belonging to the same owner.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> यह अध्ययन सिक्कों के बारे में है, लोगों के बारे में नहीं। सिक्कों की आवाजाही में एक ही मालिक के अपने वॉलेटों के बीच के ट्रांसफ़र भी शामिल हैं।
- **F7** (critical, segment 28): “कुल भंडार का स्थानांतरण कम होता है” suggests movement of the entire stock as a unit. The finding concerns movement of bitcoin in aggregate, contrasted with how often individual small coins move.  
  Proposed fix: Keep the English link text as is and replace the bracketed translation with: [बिटकॉइन: छोटे सिक्के ज़्यादा बार स्थानांतरित होते हैं, लेकिन कुल बिटकॉइन कम स्थानांतरित होता है]
- **F8** (major, segment 29): “छोटे कॉइन” and “कुल मिलाकर बिटकॉइन कम खर्च होता है” leave the standalone finding open to a reading about cryptocurrencies and spending on purchases. The contrast is between the movement frequency of individual small bitcoin pieces and the movement of bitcoin in aggregate.  
  Proposed fix: बिटकॉइन के छोटे सिक्के अब पहले के दौर में उतनी ही उम्र के सिक्कों की तुलना में ज़्यादा बार चेन पर आगे भेजे जाते हैं, जबकि कुल बिटकॉइन कम आगे भेजा जाता है। इसमें से कितना बदलाव सिर्फ़ सिक्कों के पुराने होने से समझाया जा सकता है, यह तय नहीं है।
- **F9** (major, segment 30): “क्या कॉइन बस पुराने हो गए” uses the wrong unit and can sound like a question about whether coins aged at all. In context, the question is whether older coins alone account for the aggregate change.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह अध्ययन देखता है कि मौजूदा बिटकॉइन कुल मिलाकर कितनी बार खर्च होता है और पूछता है कि क्या इस बदलाव की वजह सिर्फ़ सिक्कों का पुराने होना है।
- **F10** (major, segment 31): The inclusion and exclusion rule uses “कॉइन” instead of the defined “सिक्का,” obscuring that the study follows individual bitcoin pieces present at the start of each period.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> हमारा अध्ययन सिर्फ़ उन सिक्कों पर नज़र रखता है जो हर तीन महीने की अवधि की शुरुआत में मौजूद होते हैं। उस अवधि के दौरान बने सिक्कों को शामिल नहीं किया जाता।
- **F11** (major, segment 33): “जिसमें वे गिनती करते हैं” reads as literal counting. “The money they count in” refers to the currency people use to reckon amounts.  
  Proposed fix: लोग आम तौर पर उसी मुद्रा में गोल राशियाँ चुनते हैं जिसमें वे हिसाब लगाते हैं।
- **F12** (major, segment 37): “राशियाँ किन मुद्राओं में गोल होती हैं?” is opaque on its own and can sound as though someone rounds the amounts. The title asks which currencies yield round figures for the recorded amounts.  
  Proposed fix: Keep the English link text as is and replace the bracketed translation with: [बिटकॉइन की राशियाँ किन मुद्राओं में राउंड फ़िगर में दिखती हैं?]
- **F13** (major, segment 38): “राशियाँ अमेरिकी डॉलर में गोल हैं” uses “गोल” without a word for a numerical figure, making the measured property unclear when the finding is read on its own.  
  Proposed fix: Replace “अमेरिकी डॉलर में गोल हैं” with “अमेरिकी डॉलर में राउंड फ़िगर में आती हैं”.
- **F14** (major, segment 47): “पूल” does not identify mining pools, and “वह इन कुल आँकड़ों में … दिखे” can refer to the pool itself. The limitation is that the effect of a single pool holding back space may not be visible in the totals.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> यह अध्ययन यह नहीं दिखा सकता कि माइनिंग पूल कभी ब्लॉक में जगह रोककर नहीं रखते। अगर कोई एक पूल ऐसा करे, तो ज़रूरी नहीं कि उसका असर इन कुल आँकड़ों में दिखे।
- **F15** (critical, segment 48): As in segment 28, “कुल भंडार का स्थानांतरण” suggests movement of the whole stock instead of less movement of bitcoin in aggregate.  
  Proposed fix: Keep the English link text as is and replace the bracketed translation with: [बिटकॉइन: छोटे सिक्के ज़्यादा बार स्थानांतरित होते हैं, लेकिन कुल बिटकॉइन कम स्थानांतरित होता है]
- **F16** (major, segment 49): “हर खर्च पर शुल्क लगता है” reads as a fee on each purchase or expenditure. Here a spend is a movement on the blockchain and need not be a payment. “कॉइन” also departs from the defined term.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह अध्ययन दिखाता है कि छोटे सिक्के कितनी बार खर्च होते हैं। हर बार जब कोई सिक्का चेन पर आगे भेजा जाता है, तो शुल्क लगता है, लेकिन यह अध्ययन शुल्क नहीं मापता।
- **F17** (major, segment 53): “नियमों से थोड़ा हटने पर फ़ायदा” drops the point that the rules themselves create the incentive. “उन्हें मोड़ते हैं” is a literal rendering that obscures the question about exploiting leeway in the rules.  
  Proposed fix: बिटकॉइन के नियम ऐसे माइनरों से ज़िम्मेदारी से काम करने की अपेक्षा करते हैं जिनकी पहचान मालूम नहीं है और जो एक-दूसरे से होड़ करते हैं। जब नियम ऐसे हों कि उनकी गुंजाइश का फ़ायदा उठाने से लाभ मिले, तो क्या माइनर ऐसा करते हैं?
- **F18** (major, segment 54): “Bitcoin की माइनिंग कठिनाई का रीसेट” is a stacked technical label that does not tell a standalone Hindi reader what is reset: the difficulty of mining is set again.  
  Proposed fix: Keep the English link text as is and replace the bracketed translation with: [बिटकॉइन में माइनिंग की कठिनाई दोबारा तय होने का नियम माइनरों को उसका फ़ायदा उठाने का प्रलोभन देता है। उनके ऐसा करने का कोई संकेत नहीं मिला।]
- **F19** (critical, segment 55): “2009 के बाद” excludes 2009, while “since 2009” uses 2009 as the starting year of the stated scope.  
  Proposed fix: Replace “2009 के बाद के दो-सप्ताह के 235 दौरों में” with “2009 से गिनी गई दो-दो हफ़्ते की 235 अवधियों में”.
- **F20** (major, segment 56): “हर दो हफ़्ते पर होने वाले” turns the description “two-week difficulty reset” into a claim that the reset occurs on a fixed calendar schedule.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह अध्ययन परखता है कि क्या माइनरों ने दो हफ़्ते के चक्र में माइनिंग की कठिनाई दोबारा तय करने की व्यवस्था को अपने पक्ष में मोड़ने के लिए मिलकर काम किया।
- **F21** (major, segment 63): “और प्रमाण चाहिए” can imply that proof is required. The English says that the question needs more evidence, not proof.  
  Proposed fix: जहाँ किसी सवाल का जवाब देने के लिए और साक्ष्य चाहिए, वहाँ हम किसी अध्ययन को उस सवाल पर ज़बरदस्ती लागू करने के बजाय साफ़ कहते हैं कि और साक्ष्य चाहिए।

## Could not verify

- Whether the separately supplied translations in segments 13–15 replace the English tooltip attributes in segment 12 on the rendered page.
- Whether the bracketed Hindi titles match the published Hindi titles of the linked studies; those pages were not supplied.
