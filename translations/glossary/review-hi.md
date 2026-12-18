# Translation review: /hi/glossary/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `238307265e9f3088d5fa1c103fea70fe6b3f66be9232b6300fdf81715112c540`; 23417 tokens in, 11046 out; about $0.08.

## Verdict

Only after the fixes below. Several definitions obscure how a measure is calculated or what a result rules out. Repeated study citations also misstate what the studies report about coin movement or miner behavior.

## Findings

- **F1** (major, segment 18): “इतिहास के हिस्सों को दोबारा चुनकर” describes choosing parts of history again, not resampling stretches of historical data.  
  Proposed fix: हमारे अध्ययनों में यह उन मानों का दायरा है जो डेटा से मेल खाते हैं। यह दायरा ऐतिहासिक डेटा के लगातार खंडों से दोबारा नमूने लेकर बनाया जाता है। इसका मतलब यह नहीं है कि वास्तविक मान के इस दायरे में होने की संभावना 95% है।
- **F2** (critical, segment 37): “कॉइन ज़्यादा हिलते हैं” and “bitcoin कम हिलता है” can be read as price movements. The finding is about coins moving on-chain.  
  Proposed fix: [छोटे bitcoin कॉइन ज़्यादा बार स्थानांतरित होते हैं; कुल मिलाकर bitcoin का स्थानांतरण कम होता है]
- **F3** (major, segment 50): “क्रम से लगभग दो घंटे तक बाहर” obscures the limitation: a later block can carry a timestamp earlier than that of a preceding block.  
  Proposed fix: टाइमस्टैम्प माइनर तय करते हैं। बाद के ब्लॉक का टाइमस्टैम्प पहले के ब्लॉक के टाइमस्टैम्प से लगभग दो घंटे तक पीछे हो सकता है। दो सप्ताह की तुलना में यह अंतर छोटा है। यह माप ब्लॉक आने की रफ़्तार बताता है, यह नहीं कि ब्लॉक कितने भरे थे।
- **F4** (major, segment 75): “जब हम एक कॉइन को उसके खर्च होने तक देखते हैं तो … कॉइन” loses the reference to the same output. The distinction is between two names for the same object, depending on how it is measured.  
  Proposed fix: लेनदेन से बनी चीज़ों की गिनती करते समय हम उन्हें &quot;आउटपुट&quot; कहते हैं। जब हम ऐसे किसी आउटपुट पर उसके खर्च होने तक नज़र रखते हैं, तो उसे &quot;कॉइन&quot; कहते हैं।
- **F5** (critical, segment 79): “कॉइन ज़्यादा हिलते हैं” and “bitcoin कम हिलता है” can be read as price movements rather than on-chain movement.  
  Proposed fix: [छोटे bitcoin कॉइन ज़्यादा बार स्थानांतरित होते हैं; कुल मिलाकर bitcoin का स्थानांतरण कम होता है]
- **F6** (major, segment 96): “गिनती टर्नओवर” does not clearly name a turnover measure based on the number of coins rather than their value.  
  Proposed fix: आकार-वर्ग के अनुसार कॉइन की संख्या पर आधारित टर्नओवर<a class="perm" href="#count-turnover" aria-label="Link to Count turnover by size band">#</a>
- **F7** (major, segment 97): The link label “गिनती टर्नओवर” does not clearly identify the count-based measure.  
  Proposed fix: आकार-वर्ग के अनुसार कॉइन की संख्या पर आधारित टर्नओवर का लिंक
- **F8** (critical, segment 101): “वर्षों पर औसत लिए गए” can attach to the resulting ratios. The formula shows that the average across years belongs in the denominator.  
  Proposed fix: हर साल उस वर्ग में मौजूद अव्ययित कॉइन की दैनिक संख्या का औसत निकालते हैं, फिर इन सालाना औसतों का औसत लेते हैं। प्रति वर्ष खर्च हुए कॉइन की संख्या को इसी औसत से भाग देते हैं।
- **F9** (major, segment 105): “इसे हिला देती हैं” can refer to the coin just mentioned. Dust and spam affect the measured turnover.  
  Proposed fix: डस्ट और स्पैम की लहरों से टर्नओवर बदलता है।
- **F10** (critical, segment 107): “बड़े bitcoin कॉइन तेज़ हिलते हैं” can describe price movement rather than movement of the coins.  
  Proposed fix: [बड़े bitcoin कॉइन तेज़ी से स्थानांतरित होते हैं, पर अंतर घटा है]
- **F11** (critical, segment 120): “उनके इस पर अमल करने” can mean implementing the mining reset. The title says there is no sign miners act on the temptation it creates.  
  Proposed fix: [Bitcoin का माइनिंग रीसेट माइनरों को लुभाता है। उनके इस प्रलोभन में आकर कोई कदम उठाने का संकेत नहीं है।]
- **F12** (critical, segment 127): “लिखकर बंद कर दिया जाता है” can mean the test is shut down. The requirement is to lock the written test against changes before running it.  
  Proposed fix: वह परीक्षण जिसे चलाने से पहले लिखकर इस तरह तय कर दिया जाता है कि उसमें बदलाव न हो।
- **F13** (critical, segment 131): “डेटा पहले ही खोजा जा चुका था” says the data had already been found. The disclosure and weaker result apply when the data had already been explored.  
  Proposed fix: अगर डेटा की पहले ही पड़ताल की जा चुकी थी, तो अध्ययन में यह बताया जाता है और नतीजा कमज़ोर होता है।
- **F14** (critical, segment 133): “उनके इस पर अमल करने” can mean implementing the reset rather than acting on the temptation it creates.  
  Proposed fix: [Bitcoin का माइनिंग रीसेट माइनरों को लुभाता है। उनके इस प्रलोभन में आकर कोई कदम उठाने का संकेत नहीं है।]
- **F15** (major, segment 142): “घटा पिछले पाँच दिनों से गुज़रती सीधी रेखा” does not identify the value taken from the line, and “संयोग के विरुद्ध एक जाँच” obscures why the mid-period comparison is made.  
  Proposed fix: आख़िरी 144 ब्लॉक में लगे समय का प्राकृतिक लघुगणक लेते हैं। उसमें से, ठीक पहले के पाँच दिनों से होकर जाने वाली सीधी रेखा का आख़िरी दिन वाला मान घटाते हैं। फिर अवधि के बीच के एक दिन के लिए इसी तरह निकाला गया आँकड़ा घटाते हैं, ताकि जाँच सकें कि फ़र्क़ कहीं संयोग से तो नहीं आया।
- **F16** (major, segment 146): “वे एक-दूसरे को काट देंगे” makes the miners themselves the things that cancel out. The limitation is that the effects of their actions cancel out in the network-wide measure.  
  Proposed fix: यह माप पूरे नेटवर्क का है। यदि अलग-अलग माइनर विपरीत तरीके से काम करें, तो उनके कामों के असर एक-दूसरे को बेअसर कर देंगे।
- **F17** (critical, segment 148): “उनके इस पर अमल करने” can mean implementing the reset rather than acting on the temptation it creates.  
  Proposed fix: [Bitcoin का माइनिंग रीसेट माइनरों को लुभाता है। उनके इस प्रलोभन में आकर कोई कदम उठाने का संकेत नहीं है।]
- **F18** (critical, segment 162): “उनके इस पर अमल करने” can mean implementing the reset rather than acting on the temptation it creates.  
  Proposed fix: [Bitcoin का माइनिंग रीसेट माइनरों को लुभाता है। उनके इस प्रलोभन में आकर कोई कदम उठाने का संकेत नहीं है।]
- **F19** (major, segment 171): “खर्च के समय का ब्लॉक ऊँचाई घटा बनने के समय की ब्लॉक ऊँचाई” obscures which block height is subtracted from which.  
  Proposed fix: किसी अवधि में खर्च हुए हर कॉइन के लिए, उसके खर्च होने की ब्लॉक ऊँचाई में से उसके बनने की ब्लॉक ऊँचाई घटाते हैं। फिर इस अंतर को 144 (एक दिन के ब्लॉकों की संख्या) से भाग देते हैं। हर कॉइन को बराबर वज़न देते हैं।
- **F20** (critical, segment 177): “बड़े bitcoin कॉइन तेज़ हिलते हैं” can describe price movement rather than movement of the coins.  
  Proposed fix: [बड़े bitcoin कॉइन तेज़ी से स्थानांतरित होते हैं, पर अंतर घटा है]
- **F21** (major, segment 181): “bitcoin में गोल” reads as a shape description, not a label for round amounts.  
  Proposed fix: bitcoin में राउंड राशि (1,000 sats)<a class="perm" href="#round-in-bitcoin-1k" aria-label="Link to Round in bitcoin (1,000 sats)">#</a>
- **F22** (major, segment 182): The link label “bitcoin में गोल” does not identify a measure of round amounts.  
  Proposed fix: bitcoin में राउंड राशि (1,000 sats) का लिंक
- **F23** (critical, segment 190): “10,000-sat वाले चरण” reads as a stage rather than a test based on increments of 10,000 sats. “संयोग का कोई सुधार” does not clearly say that the measure is not adjusted for chance matches.  
  Proposed fix: 10,000 sats के गुणज वाली कसौटी की तुलना में इस कसौटी पर संयोग से ज़्यादा कॉइन खरे उतरते हैं। संयोग से मिलने वाले हिस्से के लिए कोई समायोजन नहीं किया जाता।
- **F24** (major, segment 195): “bitcoin में गोल” reads as a shape description, not a label for round amounts.  
  Proposed fix: bitcoin में राउंड राशि (10,000 sats)<a class="perm" href="#round-in-bitcoin-10k" aria-label="Link to Round in bitcoin (10,000 sats)">#</a>
- **F25** (major, segment 196): The link label “bitcoin में गोल” does not identify a measure of round amounts.  
  Proposed fix: bitcoin में राउंड राशि (10,000 sats) का लिंक
- **F26** (major, segment 204): “चरण तय है” describes a fixed stage, not the fixed increment between qualifying amounts.  
  Proposed fix: गुणजों के बीच का अंतर तय है, इसलिए कीमत बढ़ने पर छोटे कॉइन के लिए यह कसौटी और सख़्त हो जाती है।
- **F27** (major, segment 209): “डॉलर में गोल” does not name the round-amount measure, and “संयोग घटाकर” does not say that the expected share of chance matches is what gets subtracted.  
  Proposed fix: डॉलर में राउंड राशि (संयोग से अपेक्षित हिस्सा घटाकर)<a class="perm" href="#round-in-dollars" aria-label="Link to Round in dollars (net of chance)">#</a>
- **F28** (major, segment 210): “डॉलर में गोल (संयोग घटाकर)” leaves both the measured quantity and the adjustment unclear in the link label.  
  Proposed fix: डॉलर में राउंड राशि (संयोग से अपेक्षित हिस्सा घटाकर) का लिंक
- **F29** (critical, segment 212): “उससे अधिक जितना संयोग देता” leaves unclear whether the measure reports the observed share or only the excess over the share expected by chance.  
  Proposed fix: डॉलर में किसी राउंड राशि के करीब आने वाले कॉइन का हिस्सा, जिसमें से संयोग से अपेक्षित हिस्सा घटा दिया गया है।
- **F30** (critical, segment 214): “1, 2, 2.5 या 5 × 10ⁿ डॉलर” can apply the multiplier only to 5, and “उसका मूल्य $0.50 से शुरू होकर” attaches the starting point to the coin value rather than the list of round points. “संयोग की जगह लेता है” also obscures that the half-share is a proxy for chance matches.  
  Proposed fix: $0.50 से शुरू होने वाली राउंड राशियाँ (1, 2, 2.5 या 5) × 10ⁿ डॉलर के रूप में हैं। दिन की समापन कीमत पर किसी कॉइन का मूल्य इनमें से किसी राशि से 1% या उससे कम दूर हो, तो उसे राउंड गिनते हैं। हम राउंड राशियों से 3–5% दूर पाए गए कॉइन के हिस्से का आधा घटाते हैं; यह आधा हिस्सा संयोग से मिलने वाले हिस्से का अनुमान है। $0.50 से कम मूल्य के कॉइन कुल में शामिल रहते हैं, लेकिन उन्हें कभी राउंड नहीं गिना जाता।
- **F31** (major, segment 218): “एक शुद्ध अनुमान” can mean merely an estimate rather than an estimate net of chance. “बाकी राशि” can mean any remaining balance rather than change returned by a transaction.  
  Proposed fix: यह संयोग से अपेक्षित हिस्सा घटाने के बाद का अनुमान है, अलग-अलग पहचाने गए कॉइन की गिनती नहीं। कीमत में भारी उतार-चढ़ाव वाले दिनों में दैनिक कीमतों से कुछ राउंड राशियाँ पकड़ में नहीं आतीं। हम कॉइन गिनते हैं, भुगतान नहीं, इसलिए चेंज के तौर पर लौटाए गए कॉइन भी शामिल हैं।
- **F32** (major, segment 227): For the defining fraction of a bitcoin, “दस-करोड़वाँ” uses the prohibited crore scale instead of the glossary’s required million scale.  
  Proposed fix: bitcoin की छोटी इकाई: एक sat, एक bitcoin के 100 मिलियन बराबर हिस्सों में से एक है।
- **F33** (major, segment 241): “वॉलेटों के बीच की हलचल ले जा सकता है” does not clearly convey a transfer between a person's own wallets as an alternative to a payment or withdrawal.  
  Proposed fix: एक साधारण लेनदेन के ज़रिए भुगतान, निकासी या किसी व्यक्ति के अपने वॉलेटों के बीच राशि का स्थानांतरण हो सकता है।
- **F34** (major, segment 249): “समान आकार” can mean exactly the same size. A band groups coins of similar sizes, not just identical amounts.  
  Proposed fix: मिलते-जुलते आकार वाले कॉइन का समूह। हम ऐसे आठ वर्ग इस्तेमाल करते हैं: 1,000–10,000 sats वाले वर्ग से लेकर 100 BTC या उससे अधिक वाले वर्ग तक।
- **F35** (critical, segment 255): “बड़े bitcoin कॉइन तेज़ हिलते हैं” can describe price movement rather than movement of the coins.  
  Proposed fix: [बड़े bitcoin कॉइन तेज़ी से स्थानांतरित होते हैं, पर अंतर घटा है]
- **F36** (critical, segment 265): “इसे बाद में बताते हैं, और यह कहते भी हैं” does not clearly preserve the disclosure that some older protocols state the threshold after the test and explicitly acknowledge that timing.  
  Proposed fix: यह सीमा इस निर्णय पर आधारित है कि कौन-सा प्रभाव मायने रखता है। कुछ पुराने प्रोटोकॉल परीक्षण हो जाने के बाद यह सीमा बताते हैं और साफ़ कहते हैं कि उन्होंने ऐसा बाद में किया।
- **F37** (critical, segment 267): “उनके इस पर अमल करने” can mean implementing the reset rather than acting on the temptation it creates.  
  Proposed fix: [Bitcoin का माइनिंग रीसेट माइनरों को लुभाता है। उनके इस प्रलोभन में आकर कोई कदम उठाने का संकेत नहीं है।]
- **F38** (critical, segment 281): “कॉइन ज़्यादा हिलते हैं” and “bitcoin कम हिलता है” can be read as price movements rather than on-chain movement.  
  Proposed fix: [छोटे bitcoin कॉइन ज़्यादा बार स्थानांतरित होते हैं; कुल मिलाकर bitcoin का स्थानांतरण कम होता है]
- **F39** (major, segment 293): “वॉलेटों के बीच की हलचल गिनता है” is unclear about what remains included: transfers between wallets belonging to the same person.  
  Proposed fix: यह माप उन कॉइन को शामिल नहीं करता जो उसी तिमाही में बने और खर्च हुए। इसमें किसी व्यक्ति के अपने वॉलेटों के बीच के स्थानांतरण भी शामिल हैं। यह माप कॉइन का है, लोगों का नहीं।
- **F40** (critical, segment 295): “कॉइन ज़्यादा हिलते हैं” and “bitcoin कम हिलता है” can be read as price movements rather than on-chain movement.  
  Proposed fix: [छोटे bitcoin कॉइन ज़्यादा बार स्थानांतरित होते हैं; कुल मिलाकर bitcoin का स्थानांतरण कम होता है]
- **F41** (critical, segment 303): “सीमा को पार करता था” can mean the range cleared the threshold. For an unresolved result, the range straddles the threshold.  
  Proposed fix: अनिर्णीत: दायरा इतना चौड़ा था कि नतीजा तय नहीं हो सका, या उसके कुछ मान सीमा से नीचे और कुछ ऊपर थे। इसलिए डेटा से निष्कर्ष नहीं निकाला जा सका।
- **F42** (critical, segment 316): “ब्लॉकों पर … हर ब्लॉक की … शुल्क दर का मध्य मान” obscures the order of calculation: take the chosen percentile within each eligible block, then take the median across those blocks.  
  Proposed fix: किसी कठिनाई अवधि के लिए 10वाँ, 50वाँ या 90वाँ पर्सेंटाइल चुनते हैं। उस अवधि के हर ऐसे ब्लॉक में, जिसमें कम से कम दो लेनदेन हों, चुने गए पर्सेंटाइल पर शुल्क दर निकालते हैं। फिर इन दरों का मध्यक लेते हैं। शुल्क दर sats प्रति वर्चुअल बाइट में होती है। वर्चुअल बाइट ब्लॉक में जगह की एक इकाई है।
- **F43** (major, segment 335): “कार्यशील शेष कई बार हिलाना” obscures the limitation: turnover can rise when a single owner repeatedly transfers the balance they use for ongoing activity.  
  Proposed fix: यह कॉइन का टर्नओवर है, लोगों का नहीं। जब एक ही मालिक कामकाज के लिए रखी अपनी शेष राशि बार-बार स्थानांतरित करता है, तो टर्नओवर बढ़ता है।
- **F44** (critical, segment 337): “बड़े bitcoin कॉइन तेज़ हिलते हैं” can describe price movement rather than movement of the coins.  
  Proposed fix: [बड़े bitcoin कॉइन तेज़ी से स्थानांतरित होते हैं, पर अंतर घटा है]

## Could not verify

Nothing listed.
