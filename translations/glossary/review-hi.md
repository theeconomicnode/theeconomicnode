# Translation review: /hi/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `88782200406fe8727589b7b8a60e3cb6fe8a559e152de1bf61f6952ca2e71b3a`; 39325 tokens in, 14189 out; about $0.22.

## Verdict

Only after the fixes below. The Hindi translation changes some measurement definitions and limitations, and several translated study titles lose the period, the comparison, or the example that makes the English clear on its own.

## Findings

- **F1** (major, segment 2): “हम उन्हें ठीक कैसे गिनते हैं” appears to say that the project counts both the measures and the key words. The English describes how the measures are calculated.  
  Proposed fix: सरल भाषा में जानें कि बिटकॉइन से जुड़े हमारे मापों और मुख्य शब्दों का क्या अर्थ है, हम हर माप ठीक किस तरह निकालते हैं, उनकी सीमाएँ क्या हैं और हर प्रविष्टि का हवाला कैसे दें।
- **F2** (major, segment 4): “हर माप को ठीक कैसे गिनते हैं” reads as counting the measures themselves rather than explaining how each measure is calculated.  
  Proposed fix: यहाँ हमारे बिटकॉइन अध्ययनों में इस्तेमाल हुए शब्दों के सरल अर्थ और हर माप को निकालने का सटीक तरीका दिया गया है। आप किसी भी प्रविष्टि का लिंक दे सकते हैं।
- **F3** (major, segment 5): “उसी जगह नहीं बदले जाते” sounds like a rule about where text can be edited. The rule is that existing versions are not overwritten.  
  Proposed fix: किसी माप के मौजूदा संस्करण का पाठ कभी नहीं बदला जाता। परिभाषा बदलने पर हमारे <a href="/methods/measures/">मापों के रजिस्टर</a> में नया संस्करण उसकी तारीख़ के साथ दर्ज होता है।
- **F4** (major, segment 7): “विषय के अनुसार छाँटें” can mean sorting the entries by topic. This control filters which entries are shown.  
  Proposed fix: विषय के अनुसार प्रविष्टियाँ फ़िल्टर करें
- **F5** (critical, segment 28): “पुराने और नए सिक्कों का हिस्सा समान रखता है” can mean making the two shares equal rather than keeping each share fixed across years. “ज़्यादा पुराने सिक्के” can mean older coins rather than a larger number of old coins. This is also the first prose use of “सिक्के” and “खर्च,” with neither term glossed; readers may mistake the measure for purchases.  
  Proposed fix: अलग-अलग सालों में बिटकॉइन के सिक्कों के खर्च होने की तुलना का एक निष्पक्ष तरीका। हर सिक्का बिटकॉइन का एक अलग टुकड़ा है। यहाँ खर्च होने का मतलब है चेन (बिटकॉइन के सार्वजनिक लेनदेन रिकॉर्ड) पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो। तुलना में पुराने और नए सिक्कों के अनुपात हर साल एक जैसे रखे जाते हैं, ताकि पुराने सिक्कों की संख्या ज़्यादा होने से ऐसा न लगे कि कम सिक्के खर्च हुए।
- **F6** (major, segment 30): “कॉइन” violates the fixed term “सिक्का” and makes it look as if “कॉइन” and “सिक्का” are different units. The same prose-level substitution is needed in segments 96, 100, 120, 122, 130, 136, 158, 162, 264, 303, 307, 317, 321, 331, 335, 366, 368, 392, 396, 406, 410, 460, 464, 475 and 477, except where a fuller replacement is supplied below.  
  Proposed fix: Use “सिक्का,” “सिक्के” or “सिक्कों,” as the grammar requires, in the listed passages. Here, write “हम सिक्कों को उनकी उम्र के अनुसार वर्गों में बाँटते हैं और 2013–16 को आधार मानते हैं।”
- **F7** (major, segment 40): “बिन-आरंभ अनुमान” sounds like an estimate of when a bin begins. The bin's known start is instead used as a substitute for the coin's date.  
  Proposed fix: तारीख़ के लिए ब्लॉक-समूह की शुरुआत का इस्तेमाल<a class="perm" href="#bin-start-proxy" aria-label="Link to Bin-start proxy">#</a>
- **F8** (major, segment 41): “बिन-आरंभ अनुमान” gives the wrong object of the estimate in the link label as well.  
  Proposed fix: ‘तारीख़ के लिए ब्लॉक-समूह की शुरुआत का इस्तेमाल’ का लिंक
- **F9** (major, segment 43): “फिर बदल दिया” can mean the study modified the shortcut. The English says it replaced it.  
  Proposed fix: सिक्कों की तारीख़ तय करने का एक छोटा तरीका, जिसे हमारे खर्च होने की दर वाले अध्ययन में पहले इस्तेमाल किया गया और बाद में उसकी जगह दूसरा तरीका अपनाया गया।
- **F10** (critical, segment 45): “आरंभिक भंडार में चले गए” reads as if the outputs moved into the stock. The first scan incorrectly counted outputs created after the quarter started as part of its starting stock.  
  Proposed fix: पहली जाँच में &quot;हर आउटपुट की तारीख़ उसके 1,000 ब्लॉक वाले समूह की शुरुआत मानी गई (जिस समूह में तिमाही की शुरुआत से पहले और बाद के ब्लॉक थे, उसमें शुरुआत के ठीक बाद बने आउटपुट भी उस तिमाही के आरंभिक भंडार में गिने गए)&quot;। इसके बजाय, प्रकाशित संस्करण हर समूह को तिमाही की शुरुआत की ठीक उसी सीमा पर बाँटता है।
- **F11** (major, segment 84): “दैनिक उच्च” and “दैनिक निम्न” do not clearly identify prices, and “(Kraken XBTUSD)” is placed after the logarithm rather than attached to the price series it identifies.  
  Proposed fix: UTC के हिसाब से ऐसा दिन जब Kraken के XBTUSD की उस दिन की सबसे ऊँची कीमत को सबसे नीची कीमत से भाग देने पर मिले अनुपात का प्राकृतिक लघुगणक 0.03 या उससे कम हो, यानी कीमत लगभग 3% या उससे कम बदली हो।
- **F12** (major, segment 90): “क्या कुछ bitcoin में आँका जाता है” asks whether anything is valued or appraised in bitcoin, not whether prices are set in bitcoin.  
  Proposed fix: Keep the link unchanged and use [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F13** (major, segment 93): “बाकी राशि” can mean an amount still owed. The term here names the change returned to the sender, for which the glossary fixes “चेंज.”  
  Proposed fix: चेंज<a class="perm" href="#change" aria-label="Link to Change">#</a>
- **F14** (major, segment 94): “बाकी राशि” gives the link the same ambiguous label rather than the name of the change entry.  
  Proposed fix: चेंज का लिंक
- **F15** (major, segment 98): “बाकी राशि” obscures that the record does not identify which output is change, and that the study counts the change output just like other outputs.  
  Proposed fix: बिटकॉइन के रिकॉर्ड में यह दर्ज नहीं होता कि कौन-सा आउटपुट चेंज है, इसलिए हम चेंज को किसी भी दूसरे आउटपुट की तरह गिनते हैं।
- **F16** (major, segment 100): “बाकी राशि के कारण कॉइन खर्च हुआ” makes the limitation sound like spending an outstanding balance rather than treating a coin as spent even when its bitcoin comes back as change.  
  Proposed fix: चेंज लौटने पर भी सिक्का खर्च हुआ गिना जाता है, भले ही उसमें मौजूद अधिकांश बिटकॉइन उसी मालिक के पास रहे।
- **F17** (critical, segment 102): The bracketed title replaces “In 2014–25” with “उन सालों में,” which has no referent on its own. “पर हाल में कम” reads as an absolute drop in spending rather than a smaller difference between large and small coins.  
  Proposed fix: Keep the link unchanged and use [2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा खर्च हुए, लेकिन हाल में यह अंतर घटा] in segments 102, 164, 270, 372 and 466.
- **F18** (critical, segment 108): “जवाब उसी साल आया” says when the answer arrived, rather than saying that the count identified the same year as before.  
  Proposed fix: हमारे पहले अध्ययन का एक लेबल। हमने गिनती दोबारा की, इस बार सिर्फ़ उन दिनों के आँकड़ों से जब बिटकॉइन की कीमत में बहुत कम बदलाव हुआ था। C1 का मतलब है कि नई गिनती में भी वही साल निकला जो पहले निकला था।
- **F19** (major, segment 112): “bitcoin में आँका जाता है” substitutes valuation for pricing in the cited study title.  
  Proposed fix: Keep the link unchanged and use [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F20** (major, segment 115): “कॉइन (आउटपुट)” uses the prohibited variant at the very entry that defines the unit, and the heading does not identify it as a piece of bitcoin.  
  Proposed fix: बिटकॉइन का सिक्का (आउटपुट)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F21** (major, segment 116): “कॉइन (आउटपुट)” repeats the wrong entry name in the accessible link label.  
  Proposed fix: ‘बिटकॉइन का सिक्का (आउटपुट)’ का लिंक
- **F22** (major, segment 118): “एक अकेली मात्रा” is unclear about what makes a coin a separate unit, and “यह पूरी खर्च होती है” makes the amount rather than the coin the thing used up.  
  Proposed fix: बिटकॉइन की एक अलग राशि, जो किसी लेनदेन से बनती है। ऐसा सिक्का पूरा खर्च होता है; उसका कोई हिस्सा अलग से खर्च नहीं होता। एक वॉलेट में आम तौर पर कई सिक्के होते हैं।
- **F23** (major, segment 120): The operational definition switches to “कॉइन” even when it explicitly names the team's convention, calls change “बाकी राशि,” and gives the first threshold in “sats” without explaining the unit.  
  Proposed fix: तकनीकी तौर पर यह किसी लेनदेन का ऐसा आउटपुट है जो अभी खर्च नहीं हुआ है। जब कोई लेनदेन किसी सिक्के को पूरा इस्तेमाल कर लेता है, तो वह सिक्का खर्च हुआ गिना जाता है। यह तब भी लागू होता है जब बिटकॉइन भेजने वाले के अपने वॉलेट में जाए या चेंज के रूप में लौट आए। लेनदेन से बनी चीज़ों को गिनते समय हम &quot;आउटपुट&quot; कहते हैं; किसी एक आउटपुट को खर्च होने तक देखते समय हम उसे &quot;सिक्का&quot; कहते हैं। जिन सिक्कों की राशि 1,000 sats से कम है, उन्हें हम अपने अध्ययनों में शामिल नहीं करते। एक sat एक बिटकॉइन का सौ मिलियनवाँ हिस्सा है।
- **F24** (major, segment 127): “कॉइन आकार वर्ग (डॉलर)” uses the wrong name for the unit and does not clearly distinguish dollar value from a coin's physical size.  
  Proposed fix: डॉलर मूल्य के आधार पर बिटकॉइन के सिक्कों के आकार-वर्ग<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F25** (major, segment 128): “कॉइन आकार वर्ग” repeats the opaque entry name in the link label.  
  Proposed fix: ‘डॉलर मूल्य के आधार पर बिटकॉइन के सिक्कों के आकार-वर्ग’ का लिंक
- **F26** (major, segment 130): “कोई एक कॉइन डॉलर में छोटा, मध्यम या बड़ा है” is an assertion rather than an explanation of what is classified and on what basis.  
  Proposed fix: यह वर्ग बताता है कि डॉलर में मूल्य के आधार पर बिटकॉइन का कोई एक सिक्का छोटा, मध्यम या बड़ा है।
- **F27** (major, segment 138): “bitcoin में आँका जाता है” substitutes valuation for pricing in the cited study title.  
  Proposed fix: Keep the link unchanged and use [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F28** (major, segment 146): “bitcoin की गोलाई” suggests roundness as a shape rather than the step used to count round amounts. “मुख्य निष्कर्ष के बगल में” also changes the specified placement of the 1,000-sat result: the English says it appears beside the headline.  
  Proposed fix: Replace the final quotation with &quot;डॉलर की बढ़त तभी बनी रहती है जब बिटकॉइन में गोल राशियाँ गिनने के लिए 10,000 sats या उससे बड़ी इकाई ली जाए; 1,000-sat वाला नतीजा शीर्षक के साथ दिया जाता है। रुझान कायम रहता है।&quot;
- **F29** (critical, segment 148): “डेटा पहले ही खोजा जा चुका था” says the data had already been found, not that it had already been examined. Prior examination is the limitation that distinguishes this check from held-out confirmation.  
  Proposed fix: उस अध्ययन में उसी डेटा की पहले ही पड़ताल की जा चुकी थी। इसलिए अध्ययन का पृष्ठ इस श्रेणी को पहले से खोजे गए डेटा पर पूर्व-निर्धारित जाँच का नतीजा मानता है, अलग रखे गए डेटा से पुष्टि नहीं।
- **F30** (major, segment 150): “bitcoin में आँका जाता है” substitutes valuation for pricing in the cited study title.  
  Proposed fix: Keep the link unchanged and use [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F31** (major, segment 153): “कॉइन-संख्या” uses the wrong term for the unit and leaves the heading without the required reference to bitcoin.  
  Proposed fix: आकार-वर्ग के अनुसार बिटकॉइन के सिक्कों का टर्नओवर (गिनती के आधार पर)<a class="perm" href="#count-turnover" aria-label="Link to Count turnover by size band">#</a>
- **F32** (major, segment 154): “कॉइन-संख्या” repeats the wrong unit in the link label.  
  Proposed fix: ‘आकार-वर्ग के अनुसार बिटकॉइन के सिक्कों का टर्नओवर (गिनती के आधार पर)’ का लिंक
- **F33** (critical, segment 158): “प्रति वर्ष खर्च हुए कॉइन को” does not say that the numerator is a count. “वर्ग द्वारा हर दिन रखे गए” also makes a size category sound like a holder, rather than describing the unspent coins in that category.  
  Proposed fix: प्रति वर्ष खर्च हुए सिक्कों की संख्या को उस वर्ग में रोज़ मौजूद, खर्च न हुए सिक्कों की औसत संख्या से भाग देते हैं। भाजक के लिए पहले हर साल का दैनिक औसत लेते हैं, फिर उन सालाना औसतों का औसत लेते हैं।
- **F34** (major, segment 200): “एक अगर-ऐसा-होता वाली गणना” is a literal construction that obscures the distinction between a hypothetical calculation and a measurement of behavior.  
  Proposed fix: यह आधार अवधि के सापेक्ष एक काल्पनिक स्थिति की गणना है, व्यवहार का माप नहीं।
- **F35** (major, segment 208): “लिखकर बंद कर दी जाती है” can mean the plan is closed or discontinued, and “निर्णायक परीक्षण” suggests a test that necessarily settles the question. The English says the plan is locked before the run that will count.  
  Proposed fix: परीक्षण की वह योजना जो उस परीक्षण को चलाने से पहले लिखकर तय कर दी जाती है जिस पर नतीजा आधारित होगा। उसके बाद योजना में बदलाव नहीं किया जाता।
- **F36** (critical, segment 210): “जो मायने रखेगा” turns a hypothetical threshold specified before the run into a statement about what will matter.  
  Proposed fix: पुष्टि के लिए परीक्षण चलाने से पहले परीक्षण, परिभाषाएँ और पास या फ़ेल होने के नियम तय कर दिए जाते हैं। साथ ही यह भी तय किया जाता है कि किसी प्रभाव को मायने रखने लायक मानने के लिए वह कम से कम कितना बड़ा हो।
- **F37** (critical, segment 227): “रद्द कर देंगे” is a future statement. The English describes what would happen in a hypothetical case, not what will happen.  
  Proposed fix: यह माप पूरे नेटवर्क का है। अगर अलग-अलग माइनर ऐसे काम करते जिनके असर विपरीत होते, तो उनके असर एक-दूसरे को काट देते।
- **F38** (critical, segment 235): “आख़िरी ब्लॉक का समय” can mean when the block actually arrived. The comparison is with the time written on the block.  
  Proposed fix: दो सप्ताह की अवधि के आख़िरी ब्लॉक में दर्ज समय अपेक्षित समय से कितना बाद का था।
- **F39** (major, segment 247): “मिलान-दर शून्य” reads as a zero rate or zero result. The ‘nulls’ here are comparison currencies constructed from the real currency's rate.  
  Proposed fix: मुद्रा की विनिमय दर पर आधारित तुलना-मानक (काल्पनिक मुद्राएँ)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F40** (major, segment 248): “मिलान-दर शून्य” repeats the misleading zero label in the link text.  
  Proposed fix: ‘मुद्रा की विनिमय दर पर आधारित तुलना-मानक (काल्पनिक मुद्राएँ)’ का लिंक
- **F41** (critical, segment 252): “16 शून्यों” misidentifies the 16 comparison series as zeros. “कोई गोल संख्या किसी दूसरी के पास न पड़े” also leaves out that this constraint applies to the values after multiplication.  
  Proposed fix: प्रोटोकॉल से: &quot;उस मुद्रा की दर पर आधारित 16 तुलना-मानक (मुद्रा की अपनी विनिमय दर × ऐसे तय स्थिरांक जिन्हें इस तरह चुना गया कि गुणा करने पर कोई गोल संख्या किसी दूसरी गोल संख्या के करीब न पहुँचे)&quot;। किसी मुद्रा में गोल राशियों की अधिकता की तुलना उसके 16 तुलना-मानकों में से हर एक पर निकाले गए उसी माप से की जाती है।
- **F42** (critical, segment 254): “सार्थकता परीक्षण” can be read as a test of whether the finding matters. The limitation specifically concerns a test of statistical significance.  
  Proposed fix: सभी 16 काल्पनिक मुद्राओं से आगे रहना अपने आप में सांख्यिकीय सार्थकता की जाँच नहीं है, क्योंकि इस बात की गारंटी नहीं है कि ये काल्पनिक मुद्राएँ असली मुद्रा की तरह व्यवहार करेंगी।
- **F43** (critical, segment 256): The bracketed title drops “like $50,” the example that tells a reader what a round dollar figure means. The number survives only in the English link text.  
  Proposed fix: Keep the link unchanged and use [क्या बिटकॉइन की राशियाँ $50 जैसी गोल डॉलर राशियों से मेल खाती हैं?]
- **F44** (major, segment 278): “सभी माइनरों को जोड़कर” reads as counting or summing the miners themselves. The study pools block observations across miners.  
  Proposed fix: हम ब्लॉक देखते हैं, उनके पीछे के लोग नहीं। माइनिंग पर हमारे अध्ययन सभी माइनरों के ब्लॉकों को साथ लेकर उनकी रफ़्तार और उनमें दर्ज समय को मापते हैं।
- **F45** (major, segment 289): “रन से पहले बंद की गई योजना” can mean a plan that was terminated before the run, rather than one fixed in advance.  
  Proposed fix: किसी अध्ययन के नतीजे का लेबल, जो परीक्षण चलाने से पहले तय कर दी गई योजना से लिया जाता है।
- **F46** (major, segment 295): “bitcoin में आँका जाता है” substitutes valuation for pricing in the cited study title.  
  Proposed fix: Keep the link unchanged and use [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F47** (critical, segment 301): “हज़ार sats की पूर्ण संख्या” does not clearly state the rule: the coin's amount must be an exact multiple of a thousand sats.  
  Proposed fix: सिक्कों का वह अनुपात जिनकी राशि एक हज़ार sats का ठीक-ठीक गुणज है। एक sat एक बिटकॉइन का सौ मिलियनवाँ हिस्सा है।
- **F48** (major, segment 309): “bitcoin में आँका जाता है” substitutes valuation for pricing in the cited study title.  
  Proposed fix: Keep the link unchanged and use [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F49** (critical, segment 315): “10,000 sats की गोल राशि” does not define which amounts qualify. The rule is exact multiples of 10,000 sats.  
  Proposed fix: सिक्कों का वह अनुपात जिनकी राशि 10,000 sats का ठीक-ठीक गुणज है, जैसे ठीक 50,000 या 120,000 sats। एक sat एक बिटकॉइन का सौ मिलियनवाँ हिस्सा है।
- **F50** (major, segment 323): “bitcoin में आँका जाता है” substitutes valuation for pricing in the cited study title.  
  Proposed fix: Keep the link unchanged and use [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F51** (critical, segment 329): “उससे अधिक जितना अकेला संयोग देता” can read as a finding that the share exceeds chance, rather than defining a measure obtained by subtracting the share expected by chance.  
  Proposed fix: उन सिक्कों का अनुपात जिनका डॉलर मूल्य $20 जैसी किसी गोल राशि के करीब है, उसमें से केवल संयोग से अपेक्षित अनुपात घटाने के बाद।
- **F52** (major, segment 337): “bitcoin में आँका जाता है” substitutes valuation for pricing in the cited study title.  
  Proposed fix: Keep the link unchanged and use [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F53** (critical, segment 378): “परवाह करने लायक होगा” uses the future for ‘would be big enough to care about.’ The sentence defines a threshold for a hypothetical result, not a future result.  
  Proposed fix: परीक्षण से पहले हम तय करते हैं कि नतीजा कितना बड़ा होता, तो उसे मायने रखने लायक मानते।
- **F54** (major, segment 387): “मौजूदा कॉइन” uses the wrong term and does not name bitcoin in a heading that names coins.  
  Proposed fix: गिनती के आधार पर खर्च होने की दर (बिटकॉइन के मौजूदा सिक्के)<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F55** (major, segment 388): “मौजूदा कॉइन” repeats the wrong unit name in the link label.  
  Proposed fix: ‘गिनती के आधार पर खर्च होने की दर (बिटकॉइन के मौजूदा सिक्के)’ का लिंक
- **F56** (major, segment 392): “4 × (तिमाही के दौरान खर्च हुए कॉइन …)” gives the coins themselves as the numerator, without clearly specifying a count of coins from the starting group.  
  Proposed fix: हर तीन महीने की तिमाही के लिए: 4 × (तिमाही की शुरुआत में मौजूद सिक्कों में से उसी तिमाही में खर्च हुए सिक्कों की संख्या) ÷ (तिमाही की शुरुआत में मौजूद सिक्कों की संख्या)।
- **F57** (major, segment 401): “मूल्य के अनुसार” can suggest weighting by dollar value, and “मौजूदा कॉइन” does not identify the fixed coin unit. The measure weights by the amount of bitcoin in each starting coin.  
  Proposed fix: बिटकॉइन की मात्रा के आधार पर खर्च होने की दर (बिटकॉइन के मौजूदा सिक्के)<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F58** (major, segment 402): The link label repeats “मूल्य” and “कॉइन,” leaving the basis of the measure unclear.  
  Proposed fix: ‘बिटकॉइन की मात्रा के आधार पर खर्च होने की दर (बिटकॉइन के मौजूदा सिक्के)’ का लिंक
- **F59** (major, segment 404): “बड़े सिक्कों का वज़न … ज़्यादा होता है” reads as physical weight. The English describes how the calculation weights individual coins.  
  Proposed fix: मौजूदा बिटकॉइन की कुल मात्रा में से एक साल में कितना हिस्सा खर्च होता है। इस गणना में बड़े सिक्के को छोटे सिक्के से ज़्यादा भार दिया जाता है।
- **F60** (critical, segment 406): “40% … खर्च होगा” uses a future for the hypothetical annualized reading of 0.4. The condition is present, but the result must also read as a calculation, not a forecast.  
  Proposed fix: 0.4 का मतलब है कि अगर यही दर पूरे साल बनी रहती, तो उन सिक्कों में मौजूद बिटकॉइन का 40% एक साल में खर्च होता।
- **F61** (major, segment 415): “अनिर्णीत” introduces a different label from the glossary's fixed “तय नहीं” for ‘unresolved.’ The same label must identify this outcome in the heading, link and definitions.  
  Proposed fix: समर्थित, तय नहीं और खारिज<a class="perm" href="#supported-unresolved" aria-label="Link to Supported, unresolved and ruled out">#</a>
- **F62** (major, segment 416): “अनिर्णीत” repeats the wrong result label in the link text.  
  Proposed fix: ‘समर्थित, तय नहीं और खारिज’ का लिंक
- **F63** (major, segment 420): “अनिर्णीत” does not identify the result category by its fixed name.  
  Proposed fix: तय नहीं: दायरा बहुत चौड़ा था या सीमा के दोनों ओर फैला था, इसलिए डेटा से नतीजा तय नहीं हो सका।
- **F64** (major, segment 422): “अनिर्णीत” makes this limitation refer to a label other than the fixed result label used in the corrected heading.  
  Proposed fix: ‘तय नहीं’ का मतलब यह नहीं है कि कोई प्रभाव नहीं था। इसका मतलब है कि हम नहीं कह सके।
- **F65** (major, segment 431): “जिनमें हम हर अध्ययन को बाँटते हैं” can mean that each study is split among five areas. Each study is assigned to one area.  
  Proposed fix: पाँच शोध-क्षेत्रों में से एक। हम हर अध्ययन को इनमें से किसी एक क्षेत्र में रखते हैं।
- **F66** (major, segment 433): “व्यवस्था में बनी … समझौते” suggests agreements made within the system. ‘Trade-offs’ are constraints that require giving up one benefit to gain another.  
  Proposed fix: आर्थिक बाधाएँ: &quot;व्यवस्था की बनावट में ही मौजूद लागतें, सीमाएँ और वे स्थितियाँ जिनमें एक लाभ पाने के लिए दूसरा छोड़ना पड़ता है।&quot;
- **F67** (critical, segment 445): “मध्य मान” can be read as the midpoint rather than the middle observation after ordering the block rates. In “sats प्रति वर्चुअल बाइट में हैं, जो ब्लॉक जगह की एक इकाई है,” the relative clause can attach to the whole fee-rate unit; it is the virtual byte that measures block space.  
  Proposed fix: किसी कठिनाई अवधि और चुने हुए पर्सेंटाइल (10वाँ, 50वाँ या 90वाँ) के लिए, पहले अवधि के हर ऐसे ब्लॉक की उस पर्सेंटाइल पर शुल्क दर निकालते हैं जिसमें कम से कम दो लेनदेन हैं। फिर इन दरों को क्रम में रखकर बीच का मान लेते हैं। शुल्क दर प्रति वर्चुअल बाइट चुकाए गए sats में व्यक्त होती है। वर्चुअल बाइट ब्लॉक में जगह की एक इकाई है।
- **F68** (major, segment 458): “उसने अपने पास मौजूद से दस गुना खर्च किया” reads like the size group is an owner that spent bitcoin. The measure compares bitcoin spent from a category with bitcoin in that category.  
  Proposed fix: एक साल में किसी आकार-वर्ग से खर्च हुई बिटकॉइन की मात्रा को उस वर्ग में मौजूद बिटकॉइन की मात्रा से भाग देते हैं। 10 का मतलब है कि उस वर्ग में मौजूद मात्रा से दस गुना बिटकॉइन खर्च हुआ।
- **F69** (major, segment 460): “वर्ग ने अपनी औसत होल्डिंग का दस गुना खर्च किया” again turns a size category into a holder that spends. “हर कॉइन दस बार हिला” does not clearly describe on-chain movement.  
  Proposed fix: एक साल में उस वर्ग से खर्च हुए sats की संख्या को उस वर्ग में रोज़ मौजूद sats की औसत संख्या से भाग देते हैं। 10 का टर्नओवर बताता है कि उस वर्ग में रोज़ मौजूद औसत मात्रा से दस गुना बिटकॉइन खर्च हुआ। इसका मतलब यह नहीं है कि हर सिक्का दस बार आगे भेजा गया।

## Could not verify

- The Hindi study pages and underlying protocols were not supplied. I could not verify that the cross-reference to “Methods and full results” in segment 291, or the quoted protocol headings and outcome labels, match the wording that appears at their destinations.

## Minimal-diff review, 2026-12-28

Segments [11, 193, 194, 195, 196, 198, 200, 202, 204, 206, 312, 313, 314, 315, 317, 319, 321, 323, 325, 326, 327, 328, 329, 331, 333, 335, 339, 393, 394, 395, 396, 398, 400, 402, 404, 406, 410, 419, 420, 421, 422, 424, 426, 428, 430, 432, 445, 446, 447, 448, 450, 452, 454, 458, 527, 533] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. The translation obscures several measures’ denominators or units, changes the strength of some claims, and leaves several headings and study links misleading when read on their own.

- **F70** (major, segment 193): “शुल्क का हिस्सा बनाम रखे गए मूल्य का हिस्सा” reads as a side-by-side comparison, not the name of a ratio. “सिक्के के आकार” does not identify Bitcoin or make clear that size means value.  
  Proposed fix: बिटकॉइन सिक्कों के मूल्य के अनुसार: कुल शुल्क में हिस्से का कुल बिटकॉइन मूल्य में हिस्से से अनुपात
- **F71** (major, segment 194): “शुल्क का हिस्सा बनाम रखे गए मूल्य का हिस्सा, सिक्के के आकार के अनुसार का लिंक” repeats the unclear comparison and does not name the ratio for someone using the link on its own.  
  Proposed fix: इस प्रविष्टि का लिंक: बिटकॉइन सिक्कों के मूल्य के अनुसार, कुल शुल्क में हिस्से का कुल बिटकॉइन मूल्य में हिस्से से अनुपात
- **F72** (critical, segment 196): “आप उम्मीद करेंगे” strengthens “you might expect.” “समूह … रखता है” makes coins the holders, and “फ़ीस के हर 100 में से 1” can mean one fee event out of 100 rather than one hundredth of total fees.  
  Proposed fix: अगर सिक्कों के किसी समूह में कुल बिटकॉइन का हर 100 में से 1 बिटकॉइन हो, तो शायद आप उम्मीद करें कि कुल शुल्क की राशि में भी उसका हिस्सा हर 100 में से 1 हो। यह संख्या बताती है कि शुल्क में उस समूह का वास्तविक हिस्सा उस अपेक्षित हिस्से का कितने गुना था: 100 का मतलब है अपेक्षित हिस्से का 100 गुना।
- **F73** (critical, segment 198): “भाग उन सिक्कों के कुल रखे गए बिटकॉइन में हिस्से से” does not clearly state the division or its denominator. “सौंपा गया” can also make the fee allocation sound like a charge imposed on the coins.  
  Proposed fix: हर कैलेंडर वर्ष के लिए: उस वर्ष के कुल लेनदेन शुल्क का जो हिस्सा 0.01 बिटकॉइन से कम मूल्य वाले सिक्कों से जोड़ा गया है, उसे कुल रखे गए बिटकॉइन में उन सिक्कों के हिस्से से भाग दिया जाता है।
- **F74** (major, segment 202): “खर्च को गिनता है” can be read as counting purchases, while “रखे जाने वाला पक्ष पड़े रहने को गिनता है” does not identify what the other side measures.  
  Proposed fix: सिक्का मालिक नहीं है, और शुल्क लेनदेन का होता है। अनुपात के एक पक्ष में सिक्के खर्च होने पर उनसे जोड़ा गया शुल्क है; दूसरे में उन सिक्कों में मौजूद बिटकॉइन का हिस्सा है जब वे अभी खर्च नहीं हुए थे। इसलिए यह अनुपात किसी व्यक्ति के शुल्क का बिल नहीं है।
- **F75** (critical, segment 204): “अपने मूल्य से कहीं ज़्यादा शुल्क उठाते हैं” says the fees exceed the coins’ own value, rather than that the coins’ share of fees far exceeds their share of value. It also drops the required English title of the cited study.  
  Proposed fix: <a href="/research/bitcoin-do-small-coins-pay-more-than-their-share-of-fees/">On Bitcoin, small coins carry far more fees than value [कुल शुल्क का जो हिस्सा छोटे बिटकॉइन सिक्कों से जोड़ा गया, वह कुल बिटकॉइन मूल्य में उनके हिस्से से कहीं बड़ा था]</a>
- **F76** (major, segment 312): “प्रकट मल्टीसिग हिस्सा” leaves it unclear what was revealed and what the share is of. The heading also says “सिक्के” without identifying Bitcoin.  
  Proposed fix: बिटकॉइन सिक्कों के मूल्य के अनुसार: खर्च होने पर जिनके लॉक में कई कुंजियाँ दिखीं, उनका हिस्सा
- **F77** (major, segment 313): “प्रकट मल्टीसिग हिस्सा का लिंक” carries the same unexplained label into the standalone link text.  
  Proposed fix: इस प्रविष्टि का लिंक: बिटकॉइन सिक्कों के मूल्य के अनुसार, खर्च होने पर जिनके लॉक में कई कुंजियाँ दिखीं, उनका हिस्सा
- **F78** (major, segment 315): “उनका हिस्सा जिनके ताले में कई चाबियाँ दर्ज थीं” is hard to parse, and “सिक्के को पूरा करना होता है” makes the coin sound like the agent that meets the spending requirement.  
  Proposed fix: किसी मूल्य-वर्ग में, अकेले खर्च हुए सिक्कों में से वह हिस्सा जिसके लॉक में कई कुंजियाँ दर्ज थीं। लॉक वह नियम है जिसे किसी सिक्के को खर्च करने के लिए पूरा करना होता है।
- **F79** (major, segment 317): “आकार पट्टी,” “एक-सिक्के वाले खर्चों” and “प्रकट ताला” obscure the value groups, the unit counted, and the fact that the classifier reads the lock disclosed when the coin is spent.  
  Proposed fix: हर अवधि और मूल्य-वर्ग के लिए: सिर्फ़ एक सिक्का खर्च होने की घटनाओं में से वह हिस्सा जिसमें खर्च के समय सामने आए लॉक को अध्ययन का फ़्रीज़ किया गया वर्गीकारक मल्टीसिग (2-of-2, 2-of-3 या कोई अन्य m-of-n पैटर्न) मानता है। सिक्के के बिटकॉइन मूल्य के आधार पर वर्ग हैं: 0.01 से कम, 0.01 से 0.1, 0.1 से 1, 1 से 10, 10 से 100, और 100 या अधिक। सिक्का खर्च होने की हर घटना एक बार गिनी जाती है।
- **F80** (critical, segment 321): “सिक्का कोई रखी हुई संपत्ति नहीं है” sounds like a denial that a coin can be an asset. The limitation is that an observed coin does not represent a holder’s position.  
  Proposed fix: एक सिक्का अपने आप में किसी धारक की बिटकॉइन होल्डिंग नहीं दर्शाता, और यहाँ केवल खर्च हुए सिक्के दिखते हैं।
- **F81** (major, segment 323): The study link drops the required English title. “बड़े … सिक्कों पर … ताले” can also suggest physical coin size and physical locks rather than higher-value Bitcoin coins and their spending rules.  
  Proposed fix: <a href="/research/bitcoin-do-bigger-coins-more-often-show-multisig-locks/">Do bigger Bitcoin coins have locks with more keys? [क्या ज़्यादा मूल्य वाले बिटकॉइन सिक्कों के लॉक में ज़्यादा कुंजियाँ होती हैं?]</a>
- **F82** (major, segment 326): “मुद्रा में गोल, संयोग घटाकर” does not say that values are near round amounts or that the quantity subtracted is the count expected by chance.  
  Proposed fix: किसी मुद्रा में गोल राशि के करीब: संयोग से अपेक्षित गिनती घटाने के बाद
- **F83** (major, segment 327): “मुद्रा में गोल, संयोग घटाकर का लिंक” carries the same opaque wording into the standalone link text.  
  Proposed fix: इस प्रविष्टि का लिंक: किसी मुद्रा में गोल राशि के करीब, संयोग से अपेक्षित गिनती घटाने के बाद
- **F84** (major, segment 331): “आकार पट्टियों” does not clearly identify value groups, and “आने वाले सिक्के, उस संख्या को घटाकर … सभी पात्र सिक्कों के हिस्से के रूप में” leaves the numerator and denominator hard to distinguish.  
  Proposed fix: किसी मुद्रा और मूल्य-वर्ग के लिए: उस दिन के भाव पर उन सिक्कों की गिनती करें जिनका मूल्य किसी गोल राशि (1, 2, 2.5 या 5 × 10ⁿ इकाइयाँ) के 1% के भीतर है। इस गिनती में से संयोग से अपेक्षित गिनती घटाएँ और नतीजे को सभी पात्र सिक्कों की गिनती के अनुपात में व्यक्त करें। डॉलर के अलावा दूसरी मुद्राओं के लिए, पहले उन सिक्कों को अलग रखें जिनका मूल्य डॉलर में किसी गोल राशि के या बिटकॉइन में 0.001 बिटकॉइन के किसी गोल गुणज के करीब है।
- **F85** (critical, segment 335): “डॉलर जैसे दिखने वाले सिक्के” sounds like coins resembling dollars, not coins whose dollar value is near a round amount. “मुद्रा की खिड़की” also hides what the chance estimate adjusts for.  
  Proposed fix: जिन सिक्कों का डॉलर मूल्य किसी गोल राशि के करीब है, उन्हें अलग रखने से हर मुद्रा में गिनती के लिए इस्तेमाल होने वाले दायरे का एक हिस्सा हट जाता है। संयोग से अपेक्षित गिनती का अनुमान इस कटौती को ध्यान में रखता है।
- **F86** (major, segment 393): “जोड़ना” does not say what the coins are added to, and the heading does not identify them as Bitcoin coins.  
  Proposed fix: बिटकॉइन सिक्कों का वह हिस्सा जिन्हें लेनदेन में जोड़ने की लागत उनके मूल्य से ज़्यादा है
- **F87** (major, segment 394): “जोड़ना … महँगा पड़ता है का लिंक” repeats the missing transaction reference and leaves the subject unidentified in the standalone link text.  
  Proposed fix: इस प्रविष्टि का लिंक: बिटकॉइन सिक्कों का वह हिस्सा जिन्हें लेनदेन में जोड़ने की लागत उनके मूल्य से ज़्यादा है
- **F88** (major, segment 395): “रजिस्ट्री” can suggest registration or a legal registry rather than the same register linked by “रजिस्टर” in the surrounding entries.  
  Proposed fix: नतीजे पढ़ना · रजिस्टर <a href="/methods/measures/#share-of-coins-costing-more-than-they-hold">संस्करण 1</a>, 24 दिसंबर 2026
- **F89** (critical, segment 396): “उन सिक्कों में मौजूद कुल बिटकॉइन का हिस्सा” can make the selected coins’ bitcoin the denominator instead of all bitcoin. “इस रेखा को नए सिरे से पार करता है” obscures which coins newly meet the at-most threshold.  
  Proposed fix: साथ ही, कुल बिटकॉइन की मात्रा में इन सिक्कों का हिस्सा, और उन सिक्कों का हिस्सा जिनका मूल्य इस आकलन में शुल्क के बराबर या उससे कम है, लेकिन तुलना वाले आकलन में नहीं। तुलना के लिए हर सिक्के का आकलन Taproot मानकर या उसके अपने मौजूदा प्रकार के आधार पर किया जाता है।
- **F90** (critical, segment 398): The repeated definition again makes the denominator unclear in “उन सिक्कों में मौजूद कुल बिटकॉइन का हिस्सा” and does not specify which side of the threshold is meant by “इस रेखा को नए सिरे से पार करता है.”  
  Proposed fix: साथ ही, कुल बिटकॉइन की मात्रा में इन सिक्कों का हिस्सा, और उन सिक्कों का हिस्सा जिनका मूल्य इस आकलन में शुल्क के बराबर या उससे कम है, लेकिन तुलना वाले आकलन में नहीं। तुलना के लिए हर सिक्के का आकलन Taproot मानकर या उसके अपने मौजूदा प्रकार के आधार पर किया जाता है।
- **F91** (major, segment 400): The translation rewrites the inline formula, including its identifiers and count notation. The code must remain unchanged.  
  Proposed fix: <code class="f">share(scheme, fee rate) = #coins with value &lt;= fee rate x input virtual size / #coins at the snapshot (coins inside a value band placed evenly on a log scale)</code>
- **F92** (critical, segment 402): “एक निश्चित शुल्क मूल्य” reads as one fixed total charge rather than a fixed fee rate. “मसौदा हस्ताक्षर आकार” and “खर्च का ढाँचा” obscure the assumptions about proposed signature sizes and transaction layout.  
  Proposed fix: एक तय शुल्क दर; प्रस्तावित हस्ताक्षर आकार और सिक्के खर्च करने वाले लेनदेन की एक मान ली गई संरचना
- **F93** (critical, segment 404): “महँगे पड़ेंगे” turns a hypothetical question into a future prediction, “छोटे” loses “tiny,” and the citation drops the required English title.  
  Proposed fix: <a href="/research/would-new-bitcoin-signatures-cost-more-than-small-coins-hold/">Would new Bitcoin signatures cost more than tiny coins hold? [अगर बिटकॉइन में नए हस्ताक्षर इस्तेमाल किए जाते, तो क्या उनकी लागत बहुत छोटे सिक्कों में मौजूद मूल्य से ज़्यादा होती?]</a>
- **F94** (major, segment 410): “राउंड राशियों के हमारे मुख्य आँकड़े इन्हीं का उपयोग करते हैं” switches away from “गोल राशि” and can make “इन्हीं” refer to the pieces just mentioned rather than to the class of transactions used in the analysis.  
  Proposed fix: हम गोल राशियों के अपने मुख्य आँकड़ों के लिए ऐसे लेनदेन इस्तेमाल करते हैं।
- **F95** (major, segment 419): “छह-पुष्टि गुच्छा” is an opaque literal label. It does not tell a reader that the measure concerns more Bitcoin coins being spent than expected around six confirmations.  
  Proposed fix: छह पुष्टियों के आसपास अपेक्षा से ज़्यादा बिटकॉइन सिक्के खर्च होना
- **F96** (major, segment 420): “छह-पुष्टि गुच्छा का लिंक” repeats the unexplained label in the standalone link text.  
  Proposed fix: इस प्रविष्टि का लिंक: छह पुष्टियों के आसपास अपेक्षा से ज़्यादा बिटकॉइन सिक्के खर्च होना
- **F97** (major, segment 422): “उसकी तुलना में जो दोनों ओर की आयु से अनुमानित होता है” leaves it unclear what is being estimated and what “दोनों ओर” refers to.  
  Proposed fix: सिक्के बनने के छह या सात ब्लॉक बाद खर्च हुए सिक्कों की गिनती, उससे ठीक पहले और बाद की गिनतियों से लगाए गए अनुमान से कितनी ज़्यादा थी, इसे प्रतिशत अंकों में बताया जाता है।
- **F98** (critical, segment 424): “वह अधिकता जो … अनुमानित गिनती से ज़्यादा है” makes the excess itself sound greater than the predicted count. The first term is the observed count minus the predicted count; the comparable excess at the placebo ages is then subtracted.  
  Proposed fix: हर वर्ष या महीने के लिए: सिक्के बनने के छह और सात ब्लॉक बाद खर्च हुए सिक्कों की गिनती, पाँच और आठ ब्लॉक बाद की गिनतियों से लगाए गए अनुमान से जितनी अधिक थी, उसमें से वही अंतर घटाया जाता है जो तुलना के लिए चुनी गई आयु—4, 9, 10 और 11 ब्लॉक—पर मापा गया। इन्हें प्लेसीबो आयु कहते हैं: इन पर खर्च हुए सिक्कों की गिनती में ऐसी अधिकता की अपेक्षा नहीं होती।
- **F99** (critical, segment 428): “3 से 4 अंक” leaves out the unit established for this measure: percentage points.  
  Proposed fix: यह माप तुलना के आधार पर निर्भर है: 2022 से 2025 में दूसरे आधार पर नतीजा 3 से 4 प्रतिशत अंक कम था।
- **F100** (major, segment 428): “खर्च, निर्णय नहीं” can be read as monetary expenditure, and “एक बड़ा स्वचालित खर्च करने वाला गुच्छा बना सकता है” does not identify the limitation: one high-volume automated spender can create a concentration of spend events at a particular age.  
  Proposed fix: यह सिक्के खर्च होने की गिनती है, फैसलों की नहीं। […] बड़ी संख्या में सिक्के खर्च करने वाली एक ही स्वचालित व्यवस्था किसी खास आयु पर खर्च हुए सिक्कों की गिनती बढ़ा सकती है, और सिक्के का मूल्य भुगतान का मूल्य नहीं है।
- **F101** (major, segment 430): The link to the project’s own study gives only the translated title instead of retaining the exact English title with the translation in brackets.  
  Proposed fix: <a href="/research/bitcoins-six-confirmation-bunching-shrank-to-a-seventh/">After an hour, was bitcoin spent more often than usual? [एक घंटे बाद क्या बिटकॉइन सामान्य से ज़्यादा बार खर्च हुआ था?]</a>
- **F102** (major, segment 445): “गोल राशि की आकार पट्टी” is a literal label that does not make clear that the amount is assigned to a group by its dollar value.  
  Proposed fix: डॉलर मूल्य के अनुसार गोल राशि का वर्ग
- **F103** (major, segment 446): “गोल राशि की आकार पट्टी (डॉलर) का लिंक” repeats the opaque label in the standalone link text.  
  Proposed fix: इस प्रविष्टि का लिंक: डॉलर मूल्य के अनुसार गोल राशि का वर्ग
- **F104** (critical, segment 454): “अलग हो सकते हैं” weakens the stated difference to a possibility. “किसी अनुपात” can also read as a claim about any ratio, not the ratio whose two sides are described here.  
  Proposed fix: गिनी गई गोल राशि और हर आउटपुट के अपने मूल्य में 1% तक का अंतर है, इसलिए अनुपात के दोनों पक्ष एक जैसे नहीं हैं।
- **F105** (major, segment 527): “Bitcoin ब्लॉक की जगह … सस्ते सिरे पर … महँगे सिरे पर” can sound like the price of the block’s space as a whole or refer to physical ends of a block. The low, middle and high readings are price levels for space in a block.  
  Proposed fix: दो सप्ताह के दौरान बिटकॉइन ब्लॉक में जगह की आम कीमत: कम, बीच और ऊँचे स्तर पर।
- **F106** (critical, segment 533): “बड़े लेनदेन की गिनती छोटे लेनदेन से ज़्यादा होती है” can mean that more large transactions occurred or that a large transaction was counted more than once. The cutoffs give more weight to transactions that occupy more block space.  
  Proposed fix: यह ब्लॉक में जगह के लिए पेश की गई शुल्क दरें दिखाता है, न कि किसी उपयोगकर्ता ने कुल कितना चुकाया। कम और ऊँची दर की सीमाएँ ब्लॉक में ली गई जगह के आधार पर तय होती हैं, इसलिए ज़्यादा जगह लेने वाले लेनदेन का गणना में ज़्यादा भार होता है।

## Minimal-diff review, 2026-12-28

Segments [7, 28, 30, 43, 45, 84, 90, 93, 94, 96, 98, 100, 102, 108, 112, 115, 116, 120, 122, 127, 128, 130, 136, 138, 148, 150, 153, 154, 158, 162, 164, 196, 198, 204, 214, 222, 224, 241, 249, 261, 262, 266, 268, 278, 284, 292, 303, 309, 312, 313, 314, 321, 323, 331, 335, 343, 345, 349, 351, 357, 359, 363, 365, 373, 377, 379, 390, 393, 394, 396, 398, 402, 404, 416, 421, 422, 424, 428, 436, 438, 442, 454, 459, 462, 471, 472, 476, 480, 485, 486, 488, 490, 494, 499, 500, 504, 506, 515, 521, 529, 533, 542, 544, 548, 550, 559, 561, 563] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.08.

Only after the fixes below. The Hindi omits the study period from several linked titles, changes or obscures what some measures count, and loses the fact that two research plans were locked before testing.

- **F107** (critical, segment 28): “पुराने और नए सिक्कों का हिस्सा समान रखता है” can mean making the old and young groups equally large. The method holds each group's share constant across years; “नए” also suggests newly created coins rather than younger coins.  
  Proposed fix: अलग-अलग सालों में खर्च की तुलना करने का एक निष्पक्ष तरीका। तुलना में पुराने और कम उम्र वाले सिक्कों के हिस्से हर साल एक जैसे रखे जाते हैं, ताकि पुराने सिक्के ज़्यादा होने से खर्च कम न दिखे।
- **F108** (major, segment 30): “केवल-उम्र” is opaque, and “स्थिर-मिश्रण … वास्तविक दरें हैं” does not clearly say that the actual rates are applied to the base period's coin-age distribution.  
  Proposed fix: हम सिक्कों को उनकी उम्र के आधार पर वर्गों में बाँटते हैं और 2013–16 को आधार अवधि मानते हैं। ‘सिर्फ़ उम्र के अनुपात में बदलाव’ वह खर्च है जो तब दिखता, जब हर वर्ग की दर 2013–16 वाली ही रहती, लेकिन अलग-अलग उम्र के सिक्कों का अनुपात बदलता। ‘स्थिर उम्र-मिश्रण’ में वास्तविक दरें 2013–16 के उम्र के अनुपातों पर लागू की जाती हैं। जो बचता है, वह अवशेष है।
- **F109** (critical, segment 102): The Hindi title omits “In 2014–25.” “ज़्यादा खर्च हुए” can also be read as a greater amount spent, rather than a higher spending rate whose gap later narrowed.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर ज़्यादा थी, लेकिन हाल के वर्षों में यह अंतर कम था]
- **F110** (major, segment 115): The standalone heading “सिक्का (आउटपुट)” does not identify the coin as a separate piece of bitcoin.  
  Proposed fix: बिटकॉइन का सिक्का (आउटपुट)<a class="perm" href="#coin" aria-label="Link to Coin (output)">#</a>
- **F111** (major, segment 116): “सिक्का (आउटपुट) का लिंक” omits Bitcoin and does not identify the corrected heading.  
  Proposed fix: बिटकॉइन का सिक्का (आउटपुट) — इस प्रविष्टि का लिंक
- **F112** (major, segment 120): “सिक्का तब खर्च माना जाता है जब कोई लेनदेन उसे खर्च कर देता है” defines spending by repeating the same verb. It loses the operative distinction: the transaction uses up the whole output, whether or not anyone is paid.  
  Proposed fix: तकनीकी रूप से यह लेनदेन का ऐसा आउटपुट है जो अभी खर्च नहीं हुआ है। जब कोई लेनदेन किसी सिक्के का पूरा इस्तेमाल कर लेता है, तो वह सिक्का खर्च हुआ गिना जाता है, भले ही बिटकॉइन भेजने वाले के अपने वॉलेट में जाए या चेंज के रूप में लौट आए।
- **F113** (major, segment 127): “सिक्के का आकार वर्ग” sounds like a physical-size classification and omits Bitcoin. The heading classifies a bitcoin coin by its dollar value.  
  Proposed fix: बिटकॉइन सिक्के का वर्ग (डॉलर में मूल्य के आधार पर)<a class="perm" href="#size-class-coin" aria-label="Link to Coin size class (dollars)">#</a>
- **F114** (major, segment 128): “सिक्के का आकार वर्ग (डॉलर)” likewise leaves the reader to infer that the classification is of bitcoin coins by dollar value.  
  Proposed fix: बिटकॉइन सिक्के का वर्ग (डॉलर में मूल्य के आधार पर) — इस प्रविष्टि का लिंक
- **F115** (major, segment 148): “पृष्ठ इस श्रेणी को … पढ़ता है” is a literal calque that obscures how the study classifies the result. The named check also departs from the glossary wording.  
  Proposed fix: उस अध्ययन में डेटा की पहले ही पड़ताल हो चुकी थी, इसलिए अध्ययन के पृष्ठ पर इस श्रेणी को पहले से खोजे गए डेटा पर पूर्व-निर्धारित जाँच माना गया है, अलग रखे गए डेटा से पुष्टि नहीं।
- **F116** (major, segment 153): “सिक्कों की संख्या पर आधारित टर्नओवर” leaves a standalone reader to guess what kind of coins are counted. The heading needs to name Bitcoin.  
  Proposed fix: राशि-वर्ग के अनुसार बिटकॉइन सिक्कों का टर्नओवर (सिक्कों की गिनती के आधार पर)<a class="perm" href="#count-turnover" aria-label="Link to Count turnover by size band">#</a>
- **F117** (major, segment 154): The link label likewise leaves “सिक्कों” unqualified and does not identify the corrected heading.  
  Proposed fix: राशि-वर्ग के अनुसार बिटकॉइन सिक्कों का टर्नओवर (सिक्कों की गिनती के आधार पर) — इस प्रविष्टि का लिंक
- **F118** (critical, segment 158): “भाजक में यह औसत वर्षों पर भी लिया जाता है” explicitly averages only the denominator across years. The natural reading of the English is that the annual ratios are averaged. “वर्ग द्वारा … रखे गए” also makes the size band sound like a holder.  
  Proposed fix: हर साल के लिए, उस वर्ग में खर्च हुए सिक्कों की संख्या को उस साल उस वर्ग में हर दिन मौजूद बिना खर्च हुए सिक्कों की औसत संख्या से भाग दिया जाता है। फिर इन सालाना दरों का औसत लिया जाता है।
- **F119** (critical, segment 164): The Hindi title omits “In 2014–25” and leaves the reader to infer that the finding is about a higher spending rate and a narrowing gap.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर ज़्यादा थी, लेकिन हाल के वर्षों में यह अंतर कम था]
- **F120** (critical, segment 222): “लिखकर तय कर दी जाती है” says the plan is written and decided, but omits that it is locked before the test whose result counts.  
  Proposed fix: परीक्षण की वह योजना जिसे उस परीक्षण को चलाने से पहले लिखकर लॉक कर दिया जाता है जिसके नतीजे गिने जाएँगे।
- **F121** (major, segment 261): “मिलान-दर वाले तुलना-मानक” gives only a generic comparator label. It does not identify the comparators as null models derived from the currency's own rate.  
  Proposed fix: मुद्रा की दर से बनाए गए शून्य मॉडल (प्लेसीबो मुद्राएँ)<a class="perm" href="#matched-rate-nulls" aria-label="Link to Matched-rate nulls (placebo currencies)">#</a>
- **F122** (major, segment 262): The link label “मिलान-दर वाले तुलना-मानक” likewise loses the null-model designation.  
  Proposed fix: मुद्रा की दर से बनाए गए शून्य मॉडल (प्लेसीबो मुद्राएँ) — इस प्रविष्टि का लिंक
- **F123** (major, segment 266): “तुलना-मानक” loses the null-model distinction, and “कोई गोल संख्या किसी दूसरी के पास न पड़े” omits that the numbers must not be close after conversion.  
  Proposed fix: प्रोटोकॉल से: &quot;मुद्रा की दर से बनाए गए इसके 16 शून्य मॉडल (मुद्रा की अपनी दर × ऐसे स्थिरांक जिन्हें इस तरह चुना गया कि रूपांतरण के बाद कोई गोल संख्या किसी दूसरी गोल संख्या के करीब न आए)&quot;। किसी मुद्रा में गोल राशियों की अधिकता की तुलना उसके 16 शून्य मॉडलों में से हर एक के तहत उसी माप से की जाती है।
- **F124** (major, segment 268): “सभी 16 प्लेसीबो से बेहतर रहना” can sound like a judgment that the real currency performed better. What exceeds all 16 comparisons is the measured excess of round amounts.  
  Proposed fix: गोल राशियों की अधिकता सभी 16 प्लेसीबो से ज़्यादा निकलना अपने आप में सांख्यिकीय सार्थकता की जाँच नहीं है, क्योंकि प्लेसीबो का व्यवहार असली मुद्रा जैसा होने की कोई गारंटी नहीं है।
- **F125** (critical, segment 284): The Hindi title omits “In 2014–25” and does not clearly say that the gap in spending rates was smaller lately.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर ज़्यादा थी, लेकिन हाल के वर्षों में यह अंतर कम था]
- **F126** (critical, segment 303): “रन से पहले तय की गई योजना” omits that the plan, which supplies the result label, was locked before the run.  
  Proposed fix: अध्ययन के नतीजे का लेबल, जो परीक्षण चलाने से पहले लॉक की गई योजना से लिया जाता है।
- **F127** (critical, segment 312): “जिनके लॉक में कई कुंजियाँ दिखीं” makes visible keys the criterion. The measure counts coins whose revealed lock specifies multisig; it does not count keys seen or signatures made.  
  Proposed fix: सिक्के की राशि के अनुसार: उन बिटकॉइन सिक्कों का हिस्सा जिनका मल्टीसिग लॉक खर्च होने पर दिखाई दिया<a class="perm" href="#revealed-multisig-share" aria-label="Link to Revealed multisig share, by coin size">#</a>
- **F128** (major, segment 313): “सिक्के के आकार के अनुसार प्रकट मल्टीसिग हिस्सा” does not identify Bitcoin or make clear whether it is the lock or the share that was revealed.  
  Proposed fix: सिक्के की राशि के अनुसार: उन बिटकॉइन सिक्कों का हिस्सा जिनका मल्टीसिग लॉक खर्च होने पर दिखाई दिया — इस प्रविष्टि का लिंक
- **F129** (major, segment 321): “यह लिखा हुआ ताला पढ़ता है” obscures the distinction between the conditions written into the lock and the number of keys actually used. “मल्टीसिग खर्चों” can also be read as expenditures rather than coins being spent.  
  Proposed fix: पहला वाक्य: “यह माप लॉक में दर्ज शर्तों को देखता है, यह नहीं कि वास्तव में कितनी कुंजियों से हस्ताक्षर किए गए।” दूसरे वाक्य में “Taproot मल्टीसिग खर्चों को छिपा सकता है” की जगह “Taproot की वजह से सिक्का खर्च होने पर उसका मल्टीसिग लॉक छिपा रह सकता है” लिखें।
- **F130** (major, segment 396): In “शुल्क … से ज़्यादा नहीं है, जो एक ब्लॉक पर अव्ययित आउटपुट के समूह से गिना गया है,” “जो” can attach to the fee rather than the share. The unspent-output set supplies the coins being counted, not the fee.  
  Proposed fix: हर हस्ताक्षर प्रकार और शुल्क दर के लिए हम एक ब्लॉक पर मौजूद बिना खर्च हुए आउटपुट के समूह में उन सिक्कों का हिस्सा गिनते हैं जिनका मूल्य उस प्रकार का एक इनपुट लेनदेन में जोड़ने के शुल्क से ज़्यादा नहीं है। यह शुल्क, शुल्क दर और इनपुट के वर्चुअल साइज़ का गुणनफल है। हर सिक्के का आकलन एक तय शुल्क दर पर किया जाता है।
- **F131** (critical, segment 398): “उन सिक्कों में मौजूद कुल बिटकॉइन का हिस्सा” makes the denominator sound like the bitcoin in the selected coins, rather than all bitcoin. “इस रेखा को नए सिरे से पार करता है” also leaves unclear which coins newly meet the threshold.  
  Proposed fix: साथ ही, हम कुल बिटकॉइन में इन सिक्कों का हिस्सा गिनते हैं, और उन सिक्कों का हिस्सा भी जिनका मूल्य इस आकलन में शुल्क के बराबर या उससे कम है, लेकिन तुलना वाले आकलन में नहीं। तुलना में हर सिक्के का आकलन Taproot मानकर या उसके अपने मौजूदा प्रकार के आधार पर किया जाता है।
- **F132** (critical, segment 422): “सिक्कों की गिनती … कितनी ज़्यादा थी, इसे प्रतिशत अंकों में” reads as though a raw difference in coin counts is expressed in percentage points. The percentage-point unit applies to the measured excess.  
  Proposed fix: सिक्के बनने के छह या सात ब्लॉक बाद, उससे ठीक पहले और बाद की उम्रों से लगाए गए अनुमान के मुकाबले कितने अधिक सिक्के खर्च हुए। यह अधिकता प्रतिशत अंकों में बताई जाती है।
- **F133** (major, segment 428): “खर्च, निर्णय नहीं” can read as a contrast between expenditures and decisions. “एक बड़ा स्वचालित खर्च करने वाला गुच्छा बना सकता है” does not convey that a single large automated spender can concentrate coin spends at particular ages.  
  Proposed fix: यह सिक्कों के खर्च होने की गिनती है, लोगों के फैसलों की नहीं। यह माप तुलना के आधार पर निर्भर है: 2022 से 2025 में दूसरे आधार पर नतीजा 3 से 4 प्रतिशत अंक कम था। बड़े पैमाने पर अपने-आप सिक्के खर्च करने वाला एक ही पक्ष किसी खास उम्र पर खर्च हुए सिक्कों की गिनती बढ़ा सकता है। सिक्के का मूल्य भुगतान का मूल्य नहीं है।
- **F134** (critical, segment 442): The Hindi title omits “In 2014–25” and can be read as saying that larger amounts were spent, rather than that larger coins had a higher spending rate.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर ज़्यादा थी, लेकिन हाल के वर्षों में यह अंतर कम था]
- **F135** (major, segment 471): “गिनती के अनुसार खर्च दर (मौजूदा सिक्के)” can read as an expenditure rate for coins currently in existence. The standalone heading should identify the count-based rate for bitcoin coins that existed at the start.  
  Proposed fix: पहले से मौजूद बिटकॉइन सिक्कों के खर्च होने की दर (सिक्कों की गिनती के आधार पर)<a class="perm" href="#count-spending-rate" aria-label="Link to Spending rate by count (existing coins)">#</a>
- **F136** (major, segment 472): The link label repeats the ambiguity in “खर्च दर (मौजूदा सिक्के)” and does not name Bitcoin.  
  Proposed fix: पहले से मौजूद बिटकॉइन सिक्कों के खर्च होने की दर (सिक्कों की गिनती के आधार पर) — इस प्रविष्टि का लिंक
- **F137** (major, segment 485): “मूल्य के अनुसार खर्च दर (मौजूदा सिक्के)” can sound like a rate of monetary expenditure classified by price. The heading needs to distinguish this value-based measure of pre-existing bitcoin coins from the count-based measure.  
  Proposed fix: पहले से मौजूद बिटकॉइन सिक्कों के खर्च होने की दर (उनके मूल्य के आधार पर)<a class="perm" href="#value-spending-rate" aria-label="Link to Spending rate by value (existing coins)">#</a>
- **F138** (major, segment 486): The link label repeats the ambiguity in the value-based heading and does not name Bitcoin.  
  Proposed fix: पहले से मौजूद बिटकॉइन सिक्कों के खर्च होने की दर (उनके मूल्य के आधार पर) — इस प्रविष्टि का लिंक
- **F139** (critical, segment 550): The Hindi title omits “In 2014–25” and leaves the higher spending rate and the later narrowing of the gap unclear.  
  Proposed fix: <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">In 2014–25, big coins were spent more, but less so lately</a> [2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर ज़्यादा थी, लेकिन हाल के वर्षों में यह अंतर कम था]

## Minimal-diff review, 2026-12-29

Segments [11, 180, 181, 182, 183, 185, 187, 189, 191, 193, 218, 345, 349, 438] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The Hindi needs to distinguish the two measures in the glossary heading, make the pair-selection and comparison rules unambiguous, and preserve the inline formula verbatim.

- **F140** (major, segment 180): “डॉलर मूल्य और बिटकॉइन मात्रा बनाए रखने वाली दोहराई गई राशियों की अधिकता” can be read as one excess of amounts that maintain both values. The heading names two separate measures of excess over chance.  
  Proposed fix: कीमत के उतार-चढ़ाव के बीच दोहराई गई राशियाँ: डॉलर मूल्य लगभग समान रहने वाले जोड़ों और बिटकॉइन की मात्रा लगभग समान रहने वाले जोड़ों के हिस्से, संयोग से अपेक्षित हिस्से घटाने के बाद<a class="perm" href="#recurring-amount-dollar-excess" aria-label="Link to Dollar-kept and bitcoin-kept excess of repeated amounts through price swings">#</a>
- **F141** (major, segment 181): The standalone link label repeats “डॉलर मूल्य और बिटकॉइन मात्रा बनाए रखने वाली ... राशियों की अधिकता,” which can make the two separate measures sound like one measure requiring both values to remain stable.  
  Proposed fix: कीमत के उतार-चढ़ाव के बीच दोहराई गई राशियाँ: डॉलर मूल्य लगभग समान रहने वाले जोड़ों और बिटकॉइन की मात्रा लगभग समान रहने वाले जोड़ों के हिस्से, संयोग से अपेक्षित हिस्से घटाने के बाद — इस परिभाषा का लिंक
- **F142** (critical, segment 183): “चलते नियम” can mean a rule currently in force rather than a rolling spacing rule, and “लगातार गिने गए आउटपुट” can mean outputs counted continuously rather than adjacent outputs in the counted sequence. The wording also leaves it unclear whether “निरपेक्ष लॉग बदलाव” refers to the sats amount or the price.  
  Proposed fix: बिटकॉइन प्राप्त करने वाली script पर आधारित हर आवर्ती शृंखला में (1,000 sats से ऊपर के 4 से 500 गिने गए आउटपुट; कम से कम सात दिन के अंतर का नियम शृंखला में आगे बढ़ते हुए हर बार लागू किया जाता है; कीमत में कम बदलाव होने पर sats में मापी गई राशियाँ लगभग नहीं बदलतीं: कीमत में 5% से कम बदलाव वाले कम से कम दो जोड़ों पर sats राशि के निरपेक्ष लॉग बदलाव की माध्यिका अधिकतम 0.02 है), गिने गए आउटपुट के क्रम में एक-दूसरे के ठीक बाद आने वाले आउटपुट के वे जोड़े लें जिनके बीच दिन के अंत की BTC/USD कीमत 20% या उससे ज़्यादा बढ़ी या 16.67% या उससे ज़्यादा गिरी (|Δlog p| ≥ log 1.2)।
- **F143** (critical, segment 185): The repeated eligibility sentence again uses “चलते नियम” and “लगातार गिने गए आउटपुट,” obscuring the rolling spacing rule and the requirement that the outputs be adjacent in the counted sequence. It also leaves the variable for “निरपेक्ष लॉग बदलाव” unclear.  
  Proposed fix: Replace the first sentence with: बिटकॉइन प्राप्त करने वाली script पर आधारित हर आवर्ती शृंखला में (1,000 sats से ऊपर के 4 से 500 गिने गए आउटपुट; कम से कम सात दिन के अंतर का नियम शृंखला में आगे बढ़ते हुए हर बार लागू किया जाता है; कीमत में कम बदलाव होने पर sats में मापी गई राशियाँ लगभग नहीं बदलतीं: कीमत में 5% से कम बदलाव वाले कम से कम दो जोड़ों पर sats राशि के निरपेक्ष लॉग बदलाव की माध्यिका अधिकतम 0.02 है), गिने गए आउटपुट के क्रम में एक-दूसरे के ठीक बाद आने वाले आउटपुट के वे जोड़े लें जिनके बीच दिन के अंत की BTC/USD कीमत 20% या उससे ज़्यादा बढ़ी या 16.67% या उससे ज़्यादा गिरी (|Δlog p| ≥ log 1.2)।
- **F144** (critical, segment 185): “sats राशि 0.5% के भीतर रही” and “USD मूल्य 2% के भीतर रहा” leave the percentage reference unclear. The limits apply to the size of the change between the two outputs in each pair, in either direction.  
  Proposed fix: बिटकॉइन पक्ष: ऐसे जोड़ों का वह हिस्सा जिनमें sats में मापी गई राशि न 0.5% से ज़्यादा बढ़ी, न 0.5% से ज़्यादा घटी। डॉलर पक्ष: बाकी जोड़ों में से वह हिस्सा जिनमें USD मूल्य न 2% से ज़्यादा बढ़ा, न 2% से ज़्यादा घटा।
- **F145** (critical, segment 185): “कैलेंडर वर्ष, शृंखला की उम्र, अंतराल और उतार-चढ़ाव वर्ग के एक ही स्तर” does not clearly say that shuffling is restricted to pairs in the same group jointly defined by all four characteristics. “जोड़ों के प्रतिशत अंकों” also obscures that percentage points measure the difference between shares, not the pairs themselves.  
  Proposed fix: हर हिस्से में से उसी हिस्से का संयोग से अपेक्षित औसत घटाएँ। यह औसत कीमत के बदलावों को 100 बार यादृच्छिक रूप से अदल-बदलकर निकालें। हर अदला-बदली सिर्फ़ उन जोड़ों के बीच करें जो कैलेंडर वर्ष, शृंखला की उम्र, अंतराल और कीमत में बदलाव के वर्ग के आधार पर एक ही समूह में हों। इस सीमा में आने वाले कीमत के सभी बदलाव एक ही वर्ग में रखें। जिन जोड़ों के बीच कीमत में इतना बदलाव हुआ, उनके हिस्सों का अंतर प्रतिशत अंकों में व्यक्त करें।
- **F146** (major, segment 187): The translation changes the protected inline formula, including “share” to “हिस्सा,” “mean_perm” to “क्रमचय_औसत,” and “price” to “कीमत.” The entire code span must stay verbatim.  
  Proposed fix: <code class="f">share(|ΔUSD| ≤ 2%) − mean_perm share(|ΔUSD| ≤ 2%); share(|Δsats| ≤ 0.5%) − mean_perm share(|Δsats| ≤ 0.5%), over pairs with |Δlog price| ≥ log 1.2 (sats band checked first)</code>
- **F147** (major, segment 189): “जिन्हें किसी चीज़ ने नहीं बदला” reads as a claim that nothing acted on the amounts. The limitation is about what was measured: the bitcoin side also includes amounts that did not change at all in sats.  
  Proposed fix: डॉलर मूल्य बना रहने से यह नहीं पता चलता कि कोई डॉलर में सोचता है, और बिटकॉइन पक्ष में वे राशियाँ भी शामिल हैं जिनमें sats के हिसाब से कोई बदलाव नहीं हुआ।
- **F148** (major, segment 345): “मूल्य-वर्गों” can be read as bins of the converted currency value, whereas the English specifies size bins. “गोल राशि” and “गोल गुणज” also obscure the round-number criterion; the reviewed text already uses “राउंड राशियाँ.”  
  Proposed fix: किसी मुद्रा और राशि के आकार के दिए गए वर्गों के लिए: उस दिन के भाव पर उन सिक्कों की गिनती करें जिनका मूल्य किसी राउंड राशि (1, 2, 2.5 या 5 × 10ⁿ इकाइयाँ) के 1% के भीतर है। इस गिनती में से संयोग से अपेक्षित गिनती घटाएँ और नतीजे को सभी पात्र सिक्कों की गिनती के अनुपात में व्यक्त करें। डॉलर के अलावा दूसरी मुद्राओं के लिए, पहले उन सिक्कों को अलग रखें जिनका डॉलर मूल्य किसी राउंड राशि के करीब है या जिनकी बिटकॉइन की मात्रा 0.001 बिटकॉइन के किसी राउंड गुणज के करीब है।
- **F149** (major, segment 349): “संयोग से अधिक का शुद्ध अंतर” does not clearly identify the benchmark being subtracted: the level expected by chance. “गोल राशि” also obscures the same round-amount criterion called “राउंड राशि” elsewhere on the page.  
  Proposed fix: सिक्के, भुगतान नहीं। यह संयोग से अपेक्षित स्तर से शुद्ध बढ़त है, उन सिक्कों की गिनती नहीं जिन्हें हमने पहचाना है। जिन सिक्कों का डॉलर मूल्य किसी राउंड राशि के करीब है, उन्हें अलग रखने से हर मुद्रा में गिनती के लिए इस्तेमाल होने वाले दायरे का एक हिस्सा हट जाता है। संयोग से अपेक्षित गिनती के अनुमान में इस कटौती को ध्यान में रखा जाता है।
