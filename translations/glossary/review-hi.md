# Translation review: /hi/glossary/

Outside AI review, not peer review. Round 4 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `20761c84fc5076d92306f05aea4cfd17048e0eb4a23183bf728ea9179d6f264a`; 33856 tokens in, 13758 out; about $0.21.

## Verdict

Only after the fixes below. The Hindi translation omits the study period in five citations, makes several measurement rules ambiguous, and does not consistently distinguish a separate piece of bitcoin from a currency or an on-chain move from a payment.

## Findings

- **F1** (major, segment 2): In the standalone description, “हम उन्हें ठीक कैसे गिनते हैं” reads as counting the measures and key words themselves, rather than explaining how the measures are calculated.  
  Proposed fix: सरल भाषा में जानें कि बिटकॉइन से जुड़े हमारे मापों और मुख्य शब्दों का क्या अर्थ है, हम हर माप की गणना ठीक कैसे करते हैं, उनकी सीमाएँ क्या हैं और हर प्रविष्टि का हवाला कैसे दें।
- **F2** (major, segment 4): “हर माप को ठीक कैसे गिनते हैं” suggests counting the measures rather than giving the exact calculation for each measure.  
  Proposed fix: हमारे बिटकॉइन अध्ययनों में इस्तेमाल हुए शब्दों के सरल अर्थ और हर माप की गणना का सटीक तरीका। आप किसी भी प्रविष्टि का लिंक दे सकते हैं।
- **F3** (critical, segment 17): “खंडों से दोबारा नमूने लेकर” can mean drawing samples from within the stretches. The English resamples the stretches themselves.  
  Proposed fix: हमारे अध्ययनों में यह उन मानों का दायरा है जो डेटा के अनुरूप हैं। इसे बनाने के लिए हम ऐतिहासिक डेटा के लगातार खंडों को इकाई मानकर दोबारा नमूने लेते हैं। इसका मतलब यह नहीं कि वास्तविक मान के इस दायरे में होने की संभावना 95% है।
- **F4** (major, segment 28): The first explanation uses “सिक्कों” without saying these are separate pieces of bitcoin and “हुए खर्च” without saying that movement need not be a payment. Together they invite a reading about currency and purchases.  
  Proposed fix: अलग-अलग सालों में बिटकॉइन सिक्कों (बिटकॉइन की अलग-अलग इकाइयों) के खर्च होने की तुलना का एक निष्पक्ष तरीका। यहाँ खर्च होना यानी चेन पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो। इसमें पुराने और नए सिक्कों का अनुपात हर साल एक जैसा रखा जाता है, ताकि पुराने सिक्कों की अधिक संख्या को कम खर्च होने का संकेत न समझा जाए।
- **F5** (major, segment 30): “कॉइन” is not the fixed term, and “2013–16 के उम्र-मिश्रण के साथ वास्तविक दरें” does not clearly tell a reader that the actual rates are combined using the base period’s proportions of coins in each age band.  
  Proposed fix: हम सिक्कों को उम्र के वर्गों में बाँटते हैं और 2013–16 को आधार मानते हैं। सिर्फ़ उम्र-संरचना बदलने वाला माप बताता है कि यदि हर वर्ग की दर 2013–16 वाली रहती और उम्र-वर्गों में सिक्कों का अनुपात बदलता, तो कितना खर्च दिखता। स्थिर उम्र-संरचना वाले माप में वास्तविक दरें ली जाती हैं, लेकिन उम्र-वर्गों में सिक्कों का अनुपात 2013–16 वाला रखा जाता है। जो बचता है, वह अवशेष है।
- **F6** (critical, segment 57): “ब्लॉकों के बीच के 2,015 अंतर … भाग दिए गए” can be read as dividing the time gaps themselves. The numerator is the count of those gaps.  
  Proposed fix: 2,016 ब्लॉक की पूरी कठिनाई अवधि के लिए: ब्लॉकों के बीच के अंतरालों की संख्या (2,015) को पहले और आख़िरी ब्लॉक के टाइमस्टैम्प के बीच बीते दिनों की संख्या से भाग देते हैं।
- **F7** (major, segment 72): “दैनिक उच्च” and “दैनिक निम्न” omit the quantity being compared: the day's highest and lowest prices.  
  Proposed fix: UTC के हिसाब से ऐसा दिन, जब Kraken XBTUSD पर उस दिन की सबसे ऊँची कीमत को सबसे कम कीमत से भाग देने पर मिले अनुपात का प्राकृतिक लघुगणक 0.03 या उससे कम हो। यानी कीमत लगभग 3% या उससे कम बदली।
- **F8** (major, segment 81): “बाकी राशि” can mean an outstanding or remaining balance. This heading names a specific kind of output, for which the fixed term is “चेंज”.  
  Proposed fix: Replace the heading text before the link with “चेंज”.
- **F9** (major, segment 82): “बाकी राशि का लिंक” names a balance rather than the glossary entry for the change output.  
  Proposed fix: चेंज का लिंक
- **F10** (major, segment 84): “कॉइन” can mean a cryptocurrency or token, and “कॉइन पूरा खर्च होता है” can suggest that the entire amount was paid out. The point is that the original output is used up as a whole, including when part of its value comes back.  
  Proposed fix: भुगतान का वह हिस्सा जो भेजने वाले के पास लौट आता है। लेनदेन में पूरा सिक्का इस्तेमाल होता है। इसलिए सिक्के में मौजूद राशि से कम भुगतान करने पर बची हुई राशि एक नए सिक्के के रूप में लौट आती है।
- **F11** (major, segment 86): “बाकी राशि” makes the ledger classification sound like a remaining balance rather than a change output.  
  Proposed fix: Bitcoin का रिकॉर्ड यह नहीं बताता कि कौन-सा आउटपुट चेंज है, इसलिए हम चेंज को किसी भी दूसरे आउटपुट की तरह गिनते हैं।
- **F12** (major, segment 88): “बाकी राशि” and “कॉइन” obscure the distinction between the change output and the original bitcoin piece counted as spent.  
  Proposed fix: चेंज लौटने पर मूल सिक्का खर्च हुआ गिना जाता है, भले ही उसमें मौजूद अधिकांश बिटकॉइन उसी मालिक के पास रहे।
- **F13** (critical, segment 90): “उस अध्ययन-अवधि में” drops 2014–25 from the Hindi title even though the dates are still present in the English link. “हाल के समय में” also leaves the end of the comparison unanchored.  
  Proposed fix: Keep the English link unchanged and replace only the bracketed title with “[2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर छोटे सिक्कों से ज़्यादा थी, लेकिन इस अवधि के आख़िरी हिस्से में यह अंतर कम था]”.
- **F14** (major, segment 93): “कॉइन (आउटपुट)” uses the forbidden alternate term and does not name bitcoin in the heading. “कॉइन” can be read as a currency or token rather than one separate piece of bitcoin. The same substitution recurs in the definitions at 100, 108, 114, 206, 233, 237, 247, 251, 296, 298, 340, 382, 393 and 395.  
  Proposed fix: Replace the heading text before the link with “बिटकॉइन सिक्का (आउटपुट)”. In the listed definitions, replace “कॉइन” with “सिक्का”, “सिक्के” or “सिक्कों” as required by the sentence.
- **F15** (major, segment 94): “कॉइन (आउटपुट) का लिंक” repeats the ambiguous currency term in the accessible link label.  
  Proposed fix: बिटकॉइन सिक्का (आउटपुट) का लिंक
- **F16** (major, segment 98): The technical distinction between “output” and “coin” is taught using the forbidden “कॉइन”; “बाकी राशि” is used for the change output, and the first use of “sats” is not explained.  
  Proposed fix: तकनीकी रूप से यह लेनदेन का एक ऐसा आउटपुट है जो अभी खर्च नहीं हुआ है। जब कोई लेनदेन किसी सिक्के को पूरा इस्तेमाल कर लेता है, तो वह सिक्का खर्च हुआ गिना जाता है, भले ही बिटकॉइन भेजने वाले के अपने वॉलेट में जाए या चेंज के रूप में लौट आए। जब हम गिनते हैं कि लेनदेन क्या बनाते हैं, तो हम &quot;आउटपुट&quot; कहते हैं; जब हम उसी आउटपुट को उसके खर्च होने तक देखते हैं, तो उसे &quot;सिक्का&quot; कहते हैं। 1,000 sats से कम राशि वाले सिक्के हमारे अध्ययनों में शामिल नहीं किए जाते। एक sat एक बिटकॉइन का सौ मिलियनवाँ हिस्सा है।
- **F17** (major, segment 105): “कॉइन आकार वर्ग (डॉलर)” does not clearly identify the object as one bitcoin piece or say that its size class is based on its dollar value.  
  Proposed fix: Replace the heading text before the link with “डॉलर में मूल्य के आधार पर बिटकॉइन सिक्के का वर्ग”.
- **F18** (major, segment 106): “कॉइन आकार वर्ग” carries the same ambiguity into the accessible link label.  
  Proposed fix: डॉलर में मूल्य के आधार पर बिटकॉइन सिक्के के वर्ग का लिंक
- **F19** (major, segment 119): “कॉइन-संख्या पर आधारित टर्नओवर” uses an ambiguous term for the things counted and does not name bitcoin in the heading.  
  Proposed fix: Replace the heading text before the link with “आकार-वर्ग के अनुसार टर्नओवर (बिटकॉइन सिक्कों की गिनती के आधार पर)”.
- **F20** (major, segment 120): “कॉइन-संख्या” leaves the object of the count ambiguous in the accessible link label.  
  Proposed fix: आकार-वर्ग के अनुसार टर्नओवर (बिटकॉइन सिक्कों की गिनती के आधार पर) का लिंक
- **F21** (critical, segment 124): “प्रति वर्ष खर्च हुए कॉइन को” leaves the numerator as coins rather than their number. “वर्ग द्वारा हर दिन रखे गए” also treats the size class as a holder rather than a group in which unspent coins are counted.  
  Proposed fix: प्रति वर्ष खर्च हुए सिक्कों की संख्या को भाजक से भाग देते हैं। भाजक के लिए हर साल उस आकार-वर्ग में खर्च न हुए सिक्कों की औसत दैनिक संख्या निकालते हैं, फिर इन वार्षिक औसतों का औसत लेते हैं।
- **F22** (major, segment 128): “डस्ट” is unexplained in the plain-language limitation, so a reader cannot tell what kind of activity can move the measure. “कॉइन” also leaves the counting unit ambiguous.  
  Proposed fix: हर सिक्का उसके मूल्य की परवाह किए बिना एक बार गिना जाता है। बहुत छोटी राशि वाले आउटपुट या स्पैम की लहरें इस टर्नओवर को बदल देती हैं।
- **F23** (critical, segment 130): “उस अध्ययन-अवधि में” omits 2014–25 from the Hindi citation title.  
  Proposed fix: Keep the English link unchanged and replace only the bracketed title with “[2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर छोटे सिक्कों से ज़्यादा थी, लेकिन इस अवधि के आख़िरी हिस्से में यह अंतर कम था]”.
- **F24** (critical, segment 164): “जो मायने रखेगा” turns a hypothetical threshold for what would matter into a future statement. “पुष्टि वाले रन” also leaves the procedural step unclear.  
  Proposed fix: पुष्टि के लिए परीक्षण चलाने से पहले परीक्षण, परिभाषाएँ और सफल या असफल माने जाने के नियम तय किए जाते हैं। साथ ही यह तय किया जाता है कि कोई प्रभाव कम से कम कितना बड़ा हो तो वह मायने रखे। जहाँ संभव हो, Bitcoin पर रिकॉर्ड को टाइमस्टैम्प लगाया जाता है।
- **F25** (critical, segment 177): “अवधि के बीच के किसी एक दिन” implies a choice among days. The accompanying formula uses a fixed middle day, not an arbitrarily chosen one.  
  Proposed fix: Replace “फिर अवधि के बीच के किसी एक दिन के लिए” with “फिर अवधि के बीच वाले दिन के लिए”.
- **F26** (critical, segment 181): “रद्द कर देंगे” uses a future for the hypothetical “would cancel out”; “वे” can also point to miners rather than to the effects of their actions.  
  Proposed fix: यह माप पूरे नेटवर्क को देखता है। यदि अलग-अलग माइनर विपरीत असर वाले काम करते, तो उनके असर एक-दूसरे को निष्प्रभावी कर देते।
- **F27** (critical, segment 212): The Hindi title replaces the explicit period 2014–25 with “उस अध्ययन-अवधि में”.  
  Proposed fix: Keep the English link unchanged and replace only the bracketed title with “[2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर छोटे सिक्कों से ज़्यादा थी, लेकिन इस अवधि के आख़िरी हिस्से में यह अंतर कम था]”.
- **F28** (critical, segment 220): “सभी माइनरों को जोड़कर” suggests the researchers aggregate identifiable miners. The study aggregates measurements from all blocks without identifying the people behind them.  
  Proposed fix: हम ब्लॉक देखते हैं, उनके पीछे के लोग नहीं। माइनिंग पर हमारे अध्ययनों में सभी माइनरों के ब्लॉकों को एक साथ लेकर ब्लॉक जुड़ने की रफ़्तार और उनमें दर्ज समय मापे जाते हैं।
- **F29** (major, segment 228): “राउंड राशि (1,000 sats)” can sound like an instruction to round an amount, rather than a classification based on exact multiples.  
  Proposed fix: Replace the heading text before the link with “बिटकॉइन में गोल राशि (1,000 sats के गुणज)”.
- **F30** (major, segment 229): The accessible label “राउंड राशि” does not distinguish a qualifying amount from an amount rounded by the researchers.  
  Proposed fix: बिटकॉइन में गोल राशि (1,000 sats के गुणज) का लिंक
- **F31** (critical, segment 231): “उन सिक्कों का हिस्सा जिनकी राशि…” can mean a portion of the qualifying coins. The measure is the share of all counted coins that qualify, not a share within the qualifying group or a share of bitcoin value.  
  Proposed fix: गिने गए सभी सिक्कों में उन सिक्कों का अनुपात जिनकी राशि एक हज़ार sats का पूर्ण गुणज है। एक sat एक बिटकॉइन का सौ मिलियनवाँ हिस्सा है।
- **F32** (major, segment 242): “राउंड राशि (10,000 sats)” can be read as rounding amounts to that increment instead of counting exact multiples.  
  Proposed fix: Replace the heading text before the link with “बिटकॉइन में गोल राशि (10,000 sats के गुणज)”.
- **F33** (major, segment 243): The accessible label “राउंड राशि” carries the ambiguity between classification and rounding into the link text.  
  Proposed fix: बिटकॉइन में गोल राशि (10,000 sats के गुणज) का लिंक
- **F34** (critical, segment 245): “उन सिक्कों का हिस्सा जिनकी राशि…” does not clearly identify all counted coins as the denominator.  
  Proposed fix: गिने गए सभी सिक्कों में उन सिक्कों का अनुपात जिनकी राशि 10,000 sats का पूर्ण गुणज है, जैसे ठीक 50,000 या 120,000 sats। एक sat एक बिटकॉइन का सौ मिलियनवाँ हिस्सा है।
- **F35** (major, segment 256): “राउंड राशि” can suggest that the researchers round the dollar amounts. The measure instead counts values near a round figure.  
  Proposed fix: Replace the heading text before the link with “डॉलर में गोल राशि के करीब (संयोग से अपेक्षित हिस्सा घटाकर)”.
- **F36** (major, segment 257): The accessible label “डॉलर में राउंड राशि” can likewise be read as describing rounding rather than proximity to a round figure.  
  Proposed fix: डॉलर में गोल राशि के करीब (संयोग से अपेक्षित हिस्सा घटाकर) वाली प्रविष्टि का लिंक
- **F37** (critical, segment 261): “कोई कॉइन तब गिना जाता है” can be read as a rule for inclusion in the total. The 1% rule determines whether a coin counts as round, not whether it enters the denominator.  
  Proposed fix: गोल राशियाँ $0.50 से शुरू होकर (1, 2, 2.5 या 5) × 10ⁿ डॉलर हैं। कोई सिक्का तब गोल राशि वाला गिना जाता है जब दिन की समापन कीमत पर उसका मूल्य इनमें से किसी राशि के 1% के भीतर हो। हम गोल राशियों से 3–5% दूर पाए गए सिक्कों के अनुपात का आधा घटाते हैं। यह आधा हिस्सा संयोग से अपेक्षित अनुपात का अनुमान है। $0.50 से कम मूल्य वाले सिक्के कुल गिनती में रहते हैं, लेकिन कभी गोल राशि वाले नहीं गिने जाते।
- **F38** (major, segment 265): “कॉइन, भुगतान नहीं” leaves unclear what is counted, and “दैनिक कीमतें कुछ राउंड राशियाँ चूक जाती हैं” obscures the limitation of using daily prices on volatile days.  
  Proposed fix: यह संयोग से अपेक्षित हिस्सा घटाने के बाद का अनुमान है, हमारे पहचाने हुए सिक्कों की गिनती नहीं। कीमत में तेज़ उतार-चढ़ाव वाले दिनों में दैनिक कीमतों से कुछ गोल राशियाँ पहचान में नहीं आतीं। हम भुगतान नहीं, सिक्के गिनते हैं, इसलिए चेंज भी शामिल है।
- **F39** (major, segment 286): “बैच में दस या अधिक आउटपुट” does not say that this is a class of transactions, each with ten or more outputs. A reader could take “बैच” to mean a group of transactions with that many outputs in total.  
  Proposed fix: एक या दो आउटपुट वाला लेनदेन, लेकिन सिक्कों का समेकन करने वाला लेनदेन नहीं। यह बनावट बताती है कि लेनदेन कैसे बना है, यह नहीं कि वह किसलिए था। बैच वाले लेनदेन में दस या अधिक आउटपुट होते हैं और उनके आँकड़े अलग से दिए जाते हैं।
- **F40** (critical, segment 302): “उस अध्ययन-अवधि में” makes the Hindi title depend on surrounding text and omits the explicit 2014–25 window.  
  Proposed fix: Keep the English link unchanged and replace only the bracketed title with “[2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर छोटे सिक्कों से ज़्यादा थी, लेकिन इस अवधि के आख़िरी हिस्से में यह अंतर कम था]”.
- **F41** (major, segment 308): “आकार जिसे हम … तय करते हैं कि” makes the threshold definition hard to parse, and “परवाह करने लायक होगा” puts the hypothetical judgment in the future.  
  Proposed fix: परीक्षण से पहले हम तय करते हैं कि नतीजा कम से कम कितना बड़ा हो तो वह मायने रखे।
- **F42** (major, segment 317): “गिनती के अनुसार खर्च दर (मौजूदा कॉइन)” does not clearly say what is counted and uses a term that can mean currencies instead of separate bitcoin pieces.  
  Proposed fix: Replace the heading text before the link with “मौजूदा बिटकॉइन सिक्कों की खर्च-दर (सिक्कों की गिनती के आधार पर)”.
- **F43** (major, segment 318): “गिनती के अनुसार” leaves the count basis unclear in the accessible label, and “कॉइन” is not the fixed term.  
  Proposed fix: मौजूदा बिटकॉइन सिक्कों की खर्च-दर (सिक्कों की गिनती के आधार पर) का लिंक
- **F44** (critical, segment 322): “तिमाही के दौरान खर्च हुए कॉइन, उनमें से जो उसके आरंभ में मौजूद थे” leaves the numerator's count and its restriction to the opening stock unclear.  
  Proposed fix: हर तीन महीने की तिमाही के लिए: 4 × (तिमाही की शुरुआत में मौजूद सिक्कों में से उस तिमाही में खर्च हुए सिक्कों की संख्या) ÷ (तिमाही की शुरुआत में मौजूद सिक्कों की कुल संख्या)।
- **F45** (major, segment 326): “प्रति आरंभिक कॉइन की दर है, बार-बार के खर्च नहीं” can read as a claim about recurring expenditure rather than about not counting repeated spends of one starting coin.  
  Proposed fix: हर सिक्का एक बार ही खर्च हो सकता है। इसलिए यह दर तिमाही की शुरुआत में मौजूद प्रति सिक्का निकाली जाती है; यह एक ही सिक्के के बार-बार खर्च होने की गिनती नहीं है। उसी तिमाही में बने और खर्च हुए सिक्के शामिल नहीं किए जाते।
- **F46** (major, segment 331): “मूल्य के अनुसार” can suggest weighting by market price. This measure is weighted by the amount of bitcoin in the coins, not their dollar value.  
  Proposed fix: Replace the heading text before the link with “मौजूदा बिटकॉइन सिक्कों की खर्च-दर (बिटकॉइन की मात्रा के आधार पर)”.
- **F47** (major, segment 332): The accessible label “मूल्य के अनुसार खर्च दर” can likewise be read as a market-value measure.  
  Proposed fix: मौजूदा बिटकॉइन सिक्कों की खर्च-दर (बिटकॉइन की मात्रा के आधार पर) का लिंक
- **F48** (critical, segment 336): “40% … खर्च होगा” makes the annualized example sound like a prediction. The English says what would be spent if the observed pace continued, not what will happen.  
  Proposed fix: हर तीन महीने की तिमाही के लिए: 4 × (तिमाही की शुरुआत में मौजूद सिक्कों से उस तिमाही में खर्च हुए sats की संख्या) ÷ (उन सिक्कों में मौजूद sats की कुल संख्या)। कई वर्षों का आँकड़ा उस अवधि की तिमाहियों का औसत होता है। 0.4 का मतलब है कि अगर यही रफ़्तार साल भर बनी रहती, तो उन सिक्कों में मौजूद बिटकॉइन का 40% एक साल में खर्च होता।
- **F49** (major, segment 345): “अनिर्णीत” replaces the fixed label “तय नहीं” for “unresolved”, making it harder to distinguish this outcome from other inconclusive result labels.  
  Proposed fix: Replace the heading text before the link with “समर्थित, तय नहीं और खारिज”.
- **F50** (major, segment 346): The accessible link label also uses “अनिर्णीत” instead of the fixed result label.  
  Proposed fix: “समर्थित, तय नहीं और खारिज” का लिंक
- **F51** (major, segment 350): The classification rule introduces “अनिर्णीत”, not the glossary's fixed label “तय नहीं”.  
  Proposed fix: समर्थित: नतीजा उस नियम पर खरा उतरा जो हमने परीक्षण चलाने से पहले लिखा था। तय नहीं: दायरा बहुत चौड़ा था या सीमा के दोनों ओर फैला था, इसलिए डेटा से बात तय नहीं हो सकी। खारिज: पूरा दायरा उस सबसे छोटे प्रभाव से नीचे रहा जो मायने रखता है।
- **F52** (major, segment 352): “अनिर्णीत” in the limitation does not use the fixed label for the outcome being distinguished from no effect.  
  Proposed fix: “तय नहीं” का मतलब यह नहीं कि कोई प्रभाव नहीं था। इसका मतलब है कि हम नहीं कह सके।
- **F53** (major, segment 361): “सबसे सस्ते दसवें हिस्से, बीच वाले, या सबसे महँगे दसवें हिस्से” can suggest a middle tenth and prices ranked by what each transaction paid in total. The comparison is by the rate paid for block space.  
  Proposed fix: दो सप्ताह की अवधि में ब्लॉक में जगह के लिए सबसे कम शुल्क दर वाले दसवें हिस्से, बीच के लेनदेन या सबसे ज़्यादा शुल्क दर वाले दसवें हिस्से ने जगह की हर इकाई के लिए कितना चुकाया।
- **F54** (critical, segment 363): “sats प्रति वर्चुअल बाइट में हैं, जो ब्लॉक जगह की एक इकाई है” can identify the whole fee-rate unit as a unit of block space. Only the virtual byte is a unit of block space.  
  Proposed fix: शुल्क दरें sats प्रति वर्चुअल बाइट में दी जाती हैं। वर्चुअल बाइट ब्लॉक में जगह की एक इकाई है।
- **F55** (major, segment 373): “मूल्य टर्नओवर” can be read as turnover in money or market value. This measure uses the amount of bitcoin within each size band.  
  Proposed fix: Replace the heading text before the link with “आकार-वर्ग के अनुसार टर्नओवर (बिटकॉइन की मात्रा के आधार पर)”.
- **F56** (major, segment 374): “मूल्य टर्नओवर” leaves the same unit ambiguity in the accessible link label.  
  Proposed fix: आकार-वर्ग के अनुसार टर्नओवर (बिटकॉइन की मात्रा के आधार पर) का लिंक
- **F57** (major, segment 378): “वर्ग ने अपनी औसत होल्डिंग का दस गुना खर्च किया” makes the size band sound like an owner spending its holdings. The ratio compares an amount spent from the band with the amount present in it on an average day.  
  Proposed fix: एक साल में उस आकार-वर्ग से खर्च हुए sats की संख्या को उस वर्ग में मौजूद sats की औसत दैनिक संख्या से भाग देते हैं। 10 के टर्नओवर का मतलब है कि उस साल वर्ग से खर्च हुए sats की संख्या उसकी औसत दैनिक संख्या से दस गुना थी। इसका मतलब यह नहीं कि हर सिक्का दस बार स्थानांतरित हुआ।
- **F58** (critical, segment 384): “उस अध्ययन-अवधि में” again omits 2014–25 from the Hindi title.  
  Proposed fix: Keep the English link unchanged and replace only the bracketed title with “[2014–25 में बड़े बिटकॉइन सिक्कों के खर्च होने की दर छोटे सिक्कों से ज़्यादा थी, लेकिन इस अवधि के आख़िरी हिस्से में यह अंतर कम था]”.

## Could not verify

- The linked Hindi study pages were not supplied, so I could not verify that the bracketed titles match the titles used on those pages.
- The supplied segments show English inline accessibility attributes and separate Hindi attribute translations. I could not verify which text the published page exposes to assistive technology.
