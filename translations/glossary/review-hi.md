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
