# Translation review: /hi/glossary/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `93177ee86d44466487b6a7f3e508a537d5390dcc1c21c59fe4459bb3d86b9811`; 23762 tokens in, 5706 out; about $0.05.

## Verdict

Only after the fixes below. The Hindi needs to make clear what is resampled, what is divided by elapsed days, and which unit measures block space.

## Findings

- **F1** (critical, segment 18): “ऐतिहासिक डेटा के लगातार खंडों से दोबारा नमूने लेकर” says that samples are drawn from the stretches of historical data. The English says that the stretches themselves are resampled.  
  Proposed fix: हमारे अध्ययनों में यह उन मानों का दायरा है जो डेटा से मेल खाते हैं। यह दायरा ऐतिहासिक डेटा के लगातार खंडों को दोबारा नमूने के तौर पर चुनकर बनाया जाता है। इसका मतलब यह नहीं है कि वास्तविक मान के इस दायरे में होने की संभावना 95% है।
- **F2** (critical, segment 46): “ब्लॉकों के बीच के 2,015 अंतर … दिनों से भाग दिए गए” reads as though the individual gaps are divided by elapsed days. The numerator is the number of gaps, 2,015, not their durations.  
  Proposed fix: 2,016 ब्लॉक वाली पूरी कठिनाई अवधि के लिए, ब्लॉकों के बीच के अंतरालों की संख्या (2,015) को पहले और आख़िरी ब्लॉक के टाइमस्टैम्प के बीच बीते दिनों की संख्या से भाग देते हैं।
- **F3** (critical, segment 316): In “शुल्क दरें sats प्रति वर्चुअल बाइट में हैं, जो ब्लॉक जगह की एक इकाई है,” the relative clause can attach to the entire fee-rate unit. A virtual byte measures block space; sats per virtual byte measures the fee rate.  
  Proposed fix: शुल्क दरें sats प्रति वर्चुअल बाइट में मापी जाती हैं। वर्चुअल बाइट ब्लॉक में जगह मापने की एक इकाई है।

## Could not verify

- Whether the Hindi accessibility labels provided as separate attribute segments are applied on the rendered page.

## Minimal-diff review, 2026-12-23

Segments [4, 15, 21, 28, 36, 49, 55, 63, 78, 90, 96, 102, 116, 122, 130, 137, 143, 156, 168, 175, 183, 189, 197, 204, 212, 224, 231, 239, 245, 253, 259, 267, 278, 284, 290, 302, 314, 320, 328, 334, 342, 348, 354, 369, 376, 384, 391, 397] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.09.

Only after the fixes below. The Hindi translation omits the study period from five linked titles and can mislead readers about what several glossary measures count or compare.

- **F4** (critical, segment 28): “पुराने और नए सिक्कों का हिस्सा समान रखता है” can mean that the two shares are made equal to each other. The method keeps the age shares fixed across years. “ज़्यादा पुराने सिक्के” can also mean older coins rather than a greater number of old coins.  
  Proposed fix: अलग-अलग सालों में हुए खर्च की निष्पक्ष तुलना का एक तरीका। इसमें पुराने और कम उम्र वाले सिक्कों की हिस्सेदारियाँ साल-दर-साल स्थिर रखी जाती हैं, ताकि पुराने सिक्कों की अधिक संख्या को खर्च में कमी न समझा जाए।
- **F5** (major, segment 78): “आँका जाता है” asks how something is valued or appraised, not which currency its price is set in.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F6** (critical, segment 90): “उन सालों में” omits 2014–25 from the Hindi title. “पर हाल में कम” can mean that spending itself fell, not that the gap narrowed. “कॉइन” is not the glossary term, and the Hindi title does not identify the coins as bitcoin.  
  Proposed fix: [2014–25 में बड़े बिटकॉइन सिक्के छोटे सिक्कों के मुकाबले ज़्यादा खर्च हुए, लेकिन हाल के समय में यह अंतर कम हो गया]
- **F7** (major, segment 96): “एक अकेली मात्रा” can suggest that the transaction creates only one amount. The definition is of one discrete amount created by a transaction. The glossary term is “राशि”.  
  Proposed fix: बिटकॉइन की एक अलग राशि, जो किसी लेनदेन से बनती है।
- **F8** (major, segment 116): “आँका जाता है” can mean appraised or valued, rather than priced in a currency.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F9** (major, segment 122): “उस समूह के पास कितने सिक्के हैं” can make the size group sound like an owner. The denominator is the number of coins in that size group.  
  Proposed fix: किसी आकार-समूह में एक साल में खर्च हुए सिक्कों की संख्या, उस समूह में मौजूद सिक्कों की कुल संख्या के मुकाबले।
- **F10** (critical, segment 130): “उन सालों में” omits 2014–25, and “पर हाल में कम” can imply that spending fell rather than that the gap narrowed. “कॉइन” also violates the glossary, and the Hindi title does not name bitcoin.  
  Proposed fix: [2014–25 में बड़े बिटकॉइन सिक्के छोटे सिक्कों के मुकाबले ज़्यादा खर्च हुए, लेकिन हाल के समय में यह अंतर कम हो गया]
- **F11** (critical, segment 189): “आख़िरी ब्लॉक का समय” can mean when the block arrived. The measure uses the time recorded on the block.  
  Proposed fix: दो सप्ताह की अवधि के आख़िरी ब्लॉक पर दर्ज समय हमारी अपेक्षा से कितना बाद का था।
- **F12** (critical, segment 212): “उन सालों में” omits 2014–25, and “पर हाल में कम” can imply that spending fell rather than that the gap narrowed. “कॉइन” also violates the glossary, and the Hindi title does not name bitcoin.  
  Proposed fix: [2014–25 में बड़े बिटकॉइन सिक्के छोटे सिक्कों के मुकाबले ज़्यादा खर्च हुए, लेकिन हाल के समय में यह अंतर कम हो गया]
- **F13** (critical, segment 231): “हज़ार sats की पूर्ण संख्या” does not clearly say that the amount must be an exact multiple of a thousand sats. It can be read as merely requiring a whole number of sats.  
  Proposed fix: उन सिक्कों का हिस्सा जिनकी राशि हज़ार sats का पूर्ण गुणज है। एक sat एक बिटकॉइन का सौ मिलियनवाँ हिस्सा है।
- **F14** (major, segment 239): “आँका जाता है” can mean appraised or valued, rather than priced in a currency.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F15** (critical, segment 245): “10,000 sats की गोल राशि” does not specify exact multiples of 10,000 sats. It can suggest an amount equal to 10,000 sats or an amount that has been rounded.  
  Proposed fix: उन सिक्कों का हिस्सा जिनकी राशि 10,000 sats का पूर्ण गुणज है, जैसे ठीक 50,000 या 120,000। एक sat एक बिटकॉइन का सौ मिलियनवाँ हिस्सा है।
- **F16** (major, segment 253): “आँका जाता है” can mean appraised or valued, rather than priced in a currency.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F17** (critical, segment 259): “उससे अधिक जितना अकेला संयोग देता” leaves unclear what exceeds the chance expectation. It is the share of coins near a round dollar amount, not the dollar value or the raw share alone.  
  Proposed fix: जिन सिक्कों का डॉलर में मूल्य $20 जैसी किसी गोल राशि के करीब है, उनकी हिस्सेदारी सिर्फ़ संयोग से अपेक्षित हिस्सेदारी से कितनी ज़्यादा है।
- **F18** (major, segment 267): “आँका जाता है” can mean appraised or valued, rather than priced in a currency.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F19** (major, segment 278): “आँका जाता है” can mean appraised or valued, rather than priced in a currency.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F20** (major, segment 284): “लेनदेन, यानी ... एक या दो राशियाँ” equates the transaction with the recorded amounts. The amounts explain the outputs. “इन्हीं” then leaves unclear whether the main figures use those amounts or transactions of that type.  
  Proposed fix: ऐसा लेनदेन जिसमें एक या दो आउटपुट हों, यानी जिसमें बिटकॉइन के नेटवर्क पर एक या दो राशियाँ दर्ज हों। गोल राशियों के अपने मुख्य आँकड़े निकालने के लिए हम ऐसे लेनदेन का उपयोग करते हैं।
- **F21** (major, segment 290): “आँका जाता है” can mean appraised or valued, rather than priced in a currency.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F22** (critical, segment 302): “उन सालों में” omits 2014–25, and “पर हाल में कम” can imply that spending fell rather than that the gap narrowed. “कॉइन” also violates the glossary, and the Hindi title does not name bitcoin.  
  Proposed fix: [2014–25 में बड़े बिटकॉइन सिक्के छोटे सिक्कों के मुकाबले ज़्यादा खर्च हुए, लेकिन हाल के समय में यह अंतर कम हो गया]
- **F23** (major, segment 334): “बड़े सिक्कों का वज़न” reads as physical weight. The English says larger coins count for more in this calculation because they contain more bitcoin.  
  Proposed fix: कुल मौजूद बिटकॉइन में से एक साल में कितनी मात्रा खर्च होती है। इस गणना में सिक्का जितना बड़ा होता है, उसे उतना ही ज़्यादा भार दिया जाता है।
- **F24** (major, segment 376): “उसने अपने पास मौजूद से दस गुना खर्च किया” casts an analytical size group as an owner and spender. The ratio compares the amount of bitcoin spent from that group with the amount of bitcoin in it.  
  Proposed fix: किसी आकार-समूह से एक साल में खर्च हुई बिटकॉइन की मात्रा को उस समूह में मौजूद बिटकॉइन की मात्रा से भाग देने पर मिलने वाला अनुपात। 10 का मतलब है कि उस समूह से उसमें मौजूद बिटकॉइन की मात्रा का दस गुना खर्च हुआ।
- **F25** (critical, segment 384): “उन सालों में” omits 2014–25, and “पर हाल में कम” can imply that spending fell rather than that the gap narrowed. “कॉइन” also violates the glossary, and the Hindi title does not name bitcoin.  
  Proposed fix: [2014–25 में बड़े बिटकॉइन सिक्के छोटे सिक्कों के मुकाबले ज़्यादा खर्च हुए, लेकिन हाल के समय में यह अंतर कम हो गया]
- **F26** (major, segment 397): “आँका जाता है” can mean appraised or valued, rather than priced in a currency.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
