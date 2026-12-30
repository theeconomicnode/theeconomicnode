# Translation review: /hi/research/does-anyone-price-in-bitcoin/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f082edc60dfb68e7de7cafde2f9e68e1d0e797230305ac6429cb521b38974020`; 51081 tokens in, 15917 out; about $0.26.

## Verdict

Only after the fixes below. Several reader-facing passages turn a comparison of shares into a comparison of how round individual amounts were, or turn an exact-multiple test into an upper limit. The translation also needs to preserve the distinction between an inconclusive comparison and equal shares, and between an arithmetic contribution and a causal explanation.

## Findings

- **F1** (major, segment 1): “क्या कुछ भी बिटकॉइन में तय होता है” omits prices. On its own, the title asks whether anything at all is decided or set in bitcoin.  
  Proposed fix: क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?
- **F2** (major, segment 2): In the standalone description, “वे भविष्यवाणियाँ … फ़्रीज़ की गई थीं” can sound like a reference to price forecasts. The English refers to predictions for the study’s test, fixed before the data was opened.  
  Proposed fix: क्या छोटी बिटकॉइन राशियाँ अब डॉलर में गोल संख्या बनती हैं या बिटकॉइन में? डेटा खोलने से पहले तय किया गया था कि परीक्षण में किन नतीजों की उम्मीद है। 2010 से अब तक के हर ब्लॉक के डेटा पर इन अपेक्षाओं को परखा गया।
- **F3** (major, segment 4): “कुछ भी बिटकॉइन में तय होता है” omits what is being set: prices.  
  Proposed fix: क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?
- **F4** (major, segment 8): In the standalone finding, “छोटे सिक्कों” can mean ordinary small-denomination coins, and “पूरे डॉलर में” can mean entirely in dollars rather than a whole number of dollars. The first-use gloss comes only in segment 11.  
  Proposed fix: <b>2025 में छोटे बिटकॉइन सिक्कों (बिटकॉइन के अलग-अलग हिस्से, जिनका मूल्य $100 से कम था) की राशियाँ अक्सर पूरे डॉलर की थीं, यानी सेंट का अंश नहीं था। उतनी ही बार वे बिटकॉइन में भी गोल थीं।</b>
- **F5** (major, segment 11): “मोटे बिटकॉइन क़दमों से आगे” and “बारीक बिटकॉइन क़दम भी उतने ही अच्छे” do not tell a standalone reader that two different bitcoin units were used to count exact multiples and that the comparison is about frequency.  
  Proposed fix: 2025 में छोटे बिटकॉइन सिक्कों ($100 से कम; सिक्का यानी बिटकॉइन का एक अलग हिस्सा) की राशियाँ अक्सर डॉलर में गोल थीं। वे बिटकॉइन की बड़ी इकाई के ठीक गुणज होने की तुलना में अधिक बार डॉलर में गोल थीं, लेकिन छोटी बिटकॉइन इकाई के ठीक गुणज उतनी ही बार मिले।
- **F6** (major, segment 12): “पिछले वर्ष के छोटे सिक्कों” can mean coins created last year, and “मोटे बिटकॉइन क़दम” does not make the basis of the frequency comparison clear on its own.  
  Proposed fix: पिछले वर्ष छोटे बिटकॉइन सिक्कों में डॉलर में गोल राशियाँ, बिटकॉइन की बड़ी इकाई के ठीक गुणजों की तुलना में, लगभग दोगुनी बार मिलीं। बिटकॉइन की छोटी इकाई के ठीक गुणज डॉलर में गोल राशियों से कम बार नहीं मिले।
- **F7** (critical, segment 13): “एक डॉलर के मूल्य तक गोल किया गया बिटकॉइन” implies amounts were rounded up to a dollar value. The 5.6% refers to small amounts already equal to exact multiples of a bitcoin unit worth one dollar.  
  Proposed fix: 2025 में डॉलर में गोल राशियों का हिस्सा, दस डॉलर के बराबर की बिटकॉइन इकाई के ठीक गुणजों के हिस्से से अधिक था। एक डॉलर के बराबर की बिटकॉइन इकाई के ठीक गुणज छोटी राशियों के 5.6% थे; डॉलर में गोल राशियों का हिस्सा इससे अधिक नहीं था।
- **F8** (major, segment 14): “डॉलर मूल्य … अधिक बार साफ़-सुथरे थे” compared with “मोटे … क़दम” obscures that the study compares frequencies under three definitions, not degrees of neatness.  
  Proposed fix: बड़े बिटकॉइन सिक्कों में नतीजा उलटा था। 2025 में छोटे बिटकॉइन सिक्कों ($100 से कम) की राशियाँ, बिटकॉइन की बड़ी इकाई के ठीक गुणज होने की तुलना में, अधिक बार डॉलर में गोल थीं। छोटी बिटकॉइन इकाई से तुलना करने पर डॉलर की यह बढ़त नहीं थी।
- **F9** (major, segment 15): “मोटे बिटकॉइन क़दमों” and “बारीक बिटकॉइन क़दम उनके बराबर रहे” leave a standalone reader to guess what was counted and what was equal.  
  Proposed fix: एक संकेत, प्रमाण नहीं। 2025 में छोटे बिटकॉइन सिक्कों ($100 से कम) की राशियाँ, बिटकॉइन की बड़ी इकाई के ठीक गुणज होने की तुलना में, अधिक बार डॉलर में गोल थीं। छोटी बिटकॉइन इकाई के ठीक गुणज उतनी ही बार मिले जितनी बार राशियाँ डॉलर में गोल मिलीं।
- **F10** (critical, segment 21): “एक-डॉलर क़दमों पर” can refer to steps in dollars, when the qualification is about a bitcoin unit worth one dollar. “वॉलेट का डिफ़ॉल्ट” also fails to say what the default represents in the list of possible sources of the amount.  
  Proposed fix: Use “वॉलेट में पहले से तय राशि” for “वॉलेट का डिफ़ॉल्ट”. Replace the comparison after the colon with “एक डॉलर के बराबर की बिटकॉइन इकाई के ठीक गुणज अब भी डॉलर में गोल राशियों से अधिक हैं।”
- **F11** (major, segment 22): “बिटकॉइन में गोल राशियाँ 21.5% से गिरकर” makes the amounts themselves the thing that fell. The chart title compares their share among all small amounts.  
  Proposed fix: छोटी राशियों में बिटकॉइन में गोल राशियों का हिस्सा 21.5% से घटकर 6.7% रह गया
- **F12** (major, segment 23): “बारीक बिटकॉइन क़दमों पर बैठने वाले छोटे सिक्के” is an opaque calque. The subtitle needs to say that it plots the share of small bitcoin coins whose amounts are exact multiples of a smaller bitcoin unit.  
  Proposed fix: छोटे बिटकॉइन सिक्कों की राशियों में छोटी बिटकॉइन इकाई के ठीक गुणजों का सालाना हिस्सा, साथ में शुरुआती और हाल के वर्षों के औसत
- **F13** (critical, segment 24): “0.00001 बिटकॉइन तक” and “0.0001 बिटकॉइन तक” read as upper limits, not exact multiples. “वह” also leaves the reader to guess which series crosses the 0.0001 line.  
  Proposed fix: रेखा चार्ट, लघुगणकीय पैमाना। 0.00001 बिटकॉइन के ठीक गुणज वाली राशियों का हिस्सा 2014 में 37% से घटकर 2026 में 2.5% रह गया। इसी अवधि में 0.0001 बिटकॉइन के ठीक गुणज वाली राशियों का हिस्सा 31% से घटकर 0.9% रह गया। डॉलर में गोल राशियों का हिस्सा 1.7% और 5.1% के बीच रहा, बिना किसी स्पष्ट रुझान के। डॉलर वाली रेखा 2021–22 में 0.0001 वाली रेखा से आगे निकली, 2023–24 में पीछे रही और 2025 व 2026 में फिर आगे रही।
- **F14** (critical, segment 25): “लगभग $10 … और लगभग $1 … तक गोल बिटकॉइन राशियाँ” makes the dollar values sound like caps on the amounts. They describe the sizes of the bitcoin units used. “बिंदीदार” also points to a dotted rather than a dashed line.  
  Proposed fix: <b>इसे कैसे पढ़ें:</b> दोनों नारंगी रेखाएँ अपनी शुरुआत से बहुत नीचे समाप्त होती हैं। अखंड रेखा लगभग $10 के मूल्य वाली बिटकॉइन इकाई के ठीक गुणज दिखाती है और टूटी हुई रेखा लगभग $1 के मूल्य वाली इकाई के ठीक गुणज। 2025 में डॉलर में गोल राशियों की नीली रेखा (3.9%) अखंड नारंगी रेखा (2.0%) से ऊपर और टूटी हुई नारंगी रेखा (5.6%) से नीचे थी। 21.5% और 6.7% टूटी हुई रेखा के सालाना हिस्सों के औसत हैं। 2026 के आँकड़े पूरे साल के नहीं हैं।
- **F15** (critical, segment 30): “उस क़दम का लगभग तीन-चौथाई डॉलर के कारण है” sounds like a causal explanation. The English attributes about three-quarters of the change in the gap arithmetically to the increase in the dollar share; it does not explain why that share rose.  
  Proposed fix: एक और अप्रत्याशित बात: लंबे समय में दोनों हिस्सों का अंतर मुख्यतः इसलिए बदला कि बिटकॉइन में गोल राशियों का हिस्सा घटा। 2015–19 और 2022–26 के सालाना हिस्सों के औसत की तुलना में, बड़ी बिटकॉइन इकाई वाले परीक्षण का हिस्सा लगभग 13 प्रतिशत अंक घटा, जबकि डॉलर वाला हिस्सा 1 प्रतिशत अंक से भी कम बढ़ा। 2024 से 2025 के आख़िरी बदलाव में दोनों हिस्से बदले: डॉलर वाला हिस्सा 2.3 प्रतिशत अंक बढ़ा और बिटकॉइन वाला 0.7 प्रतिशत अंक घटा। इस तरह, अंतर में उस बदलाव का लगभग तीन-चौथाई डॉलर वाले हिस्से की बढ़त थी। ये आँकड़े बदलाव बताते हैं, यह नहीं कि दोनों में से कोई हिस्सा क्यों बदला।
- **F16** (major, segment 31): “दस-डॉलर वाले बिटकॉइन क़दम” does not tell a standalone reader that ten dollars is the value of the bitcoin unit whose multiples are counted.  
  Proposed fix: बड़ी राशियों में 10.9% दस डॉलर के बराबर की बिटकॉइन इकाई के ठीक गुणज थीं, जबकि 0.4% डॉलर में गोल थीं
- **F17** (critical, segment 32): “एक-डॉलर क़दमों पर 12.2%” can attach the 12.2% to the dollar measure. It refers to large amounts that are exact multiples of the bitcoin unit worth one dollar.  
  Proposed fix: 2025 में राशि के आकार के अनुसार डॉलर या बिटकॉइन में गोल राशियों का हिस्सा। बड़ी राशियों में 12.2% एक डॉलर के बराबर की बिटकॉइन इकाई के ठीक गुणज थीं।
- **F18** (critical, segment 33): “0.0001 बिटकॉइन तक गोल” again changes an exact-multiple rule to an apparent upper limit. “अपने क़दम से छोटी राशि” also makes it sound as though the amount has a step of its own.  
  Proposed fix: <b>इसे कैसे पढ़ें:</b> हर राशि-वर्ग में नीली पट्टी (डॉलर में गोल) की तुलना नारंगी पट्टियों से करें (गहरी नारंगी: 0.0001 बिटकॉइन के ठीक गुणज, जिसकी इकाई का मूल्य लगभग $10 है; हल्की नारंगी: 0.00001 बिटकॉइन के ठीक गुणज)। डॉलर सिर्फ़ $100 से कम की राशियों में और सिर्फ़ गहरी नारंगी पट्टी के मुक़ाबले आगे हैं। इस पैटर्न का कुछ हिस्सा बिटकॉइन परीक्षण से आ सकता है: परीक्षण में इस्तेमाल की गई इकाई से छोटी राशि उसका गुणज नहीं हो सकती, और परीक्षण हर आकार की राशि के लिए समान रूप से कड़ा नहीं है।
- **F19** (critical, segment 38): “बिटकॉइन दिन के भीतर हिलता है” can refer to bitcoin moving rather than its price fluctuating. “दिन का अंतर लगभग 3% से कम” does not identify what the cutoff measures.  
  Proposed fix: Use “जब बिटकॉइन की कीमत एक ही दिन में ऊपर-नीचे होती है, तो $50 की राशि गिनती से छूट सकती है। हमने तुलना उन दिनों पर दोहराई जब कीमत कम बदली।” Replace the cutoff with “पहले से तय सीमा (दिन की सबसे ऊँची और सबसे नीची कीमत का अंतर लगभग 3% से कम)”.
- **F20** (critical, segment 40): “उसी मुद्रा में गोल होती हैं” states a rule, whereas “tend to be” states a tendency. “$50 के 1% के भीतर की राशि” can also be read as an amount within 1% of the sum itself rather than an amount whose dollar value is within 1% either side of $50.  
  Proposed fix: किसी मुद्रा में तय की गई राशियाँ अक्सर उसी मुद्रा में गोल होती हैं। यह अध्ययन इसी संकेत को देखता है। $50 का उदाहरण लें। उस दिन की समापन कीमत पर जिस राशि का डॉलर मूल्य $50 से अधिकतम 1% ऊपर या नीचे हो, उसे डॉलर में गोल गिना जाता है।
- **F21** (critical, segment 45): “एक गोल $50 … वॉलेट … हो सकता है, $50 की कीमत नहीं” identifies the amount with a wallet and can read as ruling out a price altogether. The English offers alternative origins for a recorded amount.  
  Proposed fix: <b>बिटकॉइन ख़रीदना या कीमत चुकाना?</b> दर्ज $50 की गोल राशि किसी के $50 का बिटकॉइन ख़रीदने से, या ऐसे वॉलेट से आ सकती है जिसमें राशि डॉलर में दर्ज की जाती है। ज़रूरी नहीं कि वह $50 की कीमत हो।
- **F22** (critical, segment 53): “0.0001 बिटकॉइन तक गोल” suggests an upper limit. “छोटे सरल आउटपुट” also attaches simplicity to the outputs rather than to the transactions that created them.  
  Proposed fix: अकेले इस माप से यह नहीं बताया जा सकता। 2025 में सरल लेनदेनों के छोटे आउटपुट में से 2.0% की राशियाँ 0.0001 बिटकॉइन के ठीक गुणज थीं, जबकि 3.9% डॉलर में गोल थीं। 0.00001 बिटकॉइन के गुणजों को भी गिनने पर बिटकॉइन में गोल राशियों का हिस्सा 5.6% था, जो 2015–19 के लगभग 21% के सालाना औसत से कम था। गोलाई दिखाती है कि राशियाँ कैसे लिखी गईं, न कि लोगों का इरादा क्या था या किसी चीज़ की कीमत किस इकाई में तय है।
- **F23** (critical, segment 55): “उसमें से वह संख्या घटाने के बाद” grammatically refers to subtracting a count from an individual output. The chance correction is applied to the aggregate count, and the reported share does not identify individual dollar-round outputs.  
  Proposed fix: उस दिन की समापन कीमत पर उन आउटपुट को गिना जाता है जिनका डॉलर मूल्य किसी गोल डॉलर राशि (1, 2, 2.5 या 5 × 10ⁿ डॉलर) से अधिकतम 1% ऊपर या नीचे हो। इस गिनती में से वहाँ संयोग से अपेक्षित आउटपुट की संख्या घटाई जाती है। बताया गया हिस्सा आसपास की मूल्य-सीमाओं पर आधारित अनुमान है, डॉलर में गोल के रूप में पहचानी गई अलग-अलग राशियों की गिनती नहीं।
- **F24** (major, segment 59): “राशियाँ और तारीख़ें गिनते हैं” can mean counting distinct amounts and dates. The disclosure is about aggregating eligible outputs using amounts and dates, not identifying senders.  
  Proposed fix: नहीं। हम पात्र आउटपुट की गिनती उनकी राशियों और तारीख़ों के आधार पर करते हैं और केवल कुल आँकड़े प्रकाशित करते हैं। किसी एड्रेस, व्यक्ति या कंपनी की पहचान नहीं की जाती।
- **F25** (critical, segment 61): “बड़े सरल आउटपुट” makes the outputs themselves sound simple; the population is large outputs from simple transactions. “प्रमाण नहीं मानते” can also read as denying proof while leaving open an evidentiary claim that the English explicitly disclaims.  
  Proposed fix: Use “सरल लेनदेनों के बड़े आउटपुट में से लगभग 11%” at the start and “इसलिए हम इसे इस बात का साक्ष्य नहीं मानते कि कीमतें डॉलर या बिटकॉइन में तय की जाती हैं।” at the end.
- **F26** (critical, segment 63): “कोई भी बदलाव … प्रकाशित होगा” turns the conditional treatment of a possible revision into a future statement, immediately after the answer says the published figures will not change.  
  Proposed fix: अगर कोई बदलाव किया जाता, तो उसे तारीख़ के साथ एक नए संस्करण में प्रकाशित किया जाता और मूल संस्करण भी सुरक्षित रखा जाता।
- **F27** (major, segment 66): The bracketed Hindi title omits “like $50?”, the example that makes “गोल डॉलर आँकड़ों” intelligible. The English link text should remain exactly as it is.  
  Proposed fix: <b>इस अध्ययन को आगे बढ़ाने वाला शोध:</b> <a href="/research/which-currencies-do-bitcoin-amounts-round-to/">Do Bitcoin amounts match round dollar figures, like $50?</a> [क्या बिटकॉइन की राशियाँ $50 जैसी गोल डॉलर राशियों से मेल खाती हैं?]।
- **F28** (major, segment 79): “1,000 sats” and “कॉइनबेस आउटपुट” introduce unglossed terms in the supplied order. A reader needs to know what the minimum measures and which outputs are excluded. There is no coinbase gloss elsewhere in the supplied page.  
  Proposed fix: 0 से 979,414 तक हर ब्लॉक का उपयोग करके हम 1,000 sats या उससे अधिक के आउटपुट को डॉलर में गोल या बिटकॉइन में गोल के रूप में वर्गीकृत करते हैं। एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है। हम केवल उन दिनों के आउटपुट लेते हैं जिनकी कीमत उपलब्ध है, और OP_RETURN आउटपुट तथा कॉइनबेस आउटपुट (ब्लॉक का खनन पुरस्कार देने वाले विशेष लेनदेन के आउटपुट) शामिल नहीं करते।
- **F29** (critical, segment 82): “किसी गोल डॉलर आँकड़े के पास के आउटपुट, घटाकर वह हिस्सा” subtracts a share from outputs rather than one share from another. “Territory” also fails to identify the label actually shown as “क्षेत्र” in segment 84.  
  Proposed fix: Use “ ‘डॉलर में गोल’ हमेशा शुद्ध हिस्सा है: किसी गोल डॉलर राशि के पास आने वाले आउटपुट का हिस्सा, उसमें से संयोग से वहाँ अपेक्षित हिस्सा घटाने के बाद।” Replace the final sentence with “ ‘क्षेत्र’ शोध विषयों का हमारा अपना वर्गीकरण है।”
- **F30** (critical, segment 83): “कोई नमूना अंतराल नहीं है” can mean that there is no interval between samples. The limitation concerns sampling uncertainty in the reported yearly shares and which comparison carries statistical intervals.  
  Proposed fix: वार्षिक हिस्से सभी पात्र आउटपुट की गिनती पर आधारित हैं, इसलिए उनके साथ नमूनाकरण की अनिश्चितता दर्शाने वाले अंतराल नहीं दिए गए हैं। ऐसे अंतराल केवल शांत दिनों वाली तुलना में हैं।
- **F31** (critical, segment 87): “एक कैलेंडर विंडो, पहचाना गया स्पैम नहीं” can read as saying the window contained no identified spam. The limitation is that the exclusion was made by date, not by identifying spam outputs.  
  Proposed fix: Replace the parenthesis after “जुलाई–सितंबर 2015” with “(यह अवधि तारीख़ों के आधार पर हटाई गई थी, स्पैम आउटपुट की पहचान करके नहीं)”.
- **F32** (critical, segment 90): “2023–24 बराबर रहे” says the shares were equal. The study defines “tied” as inconclusive under the bootstrap rule, not equal shares.  
  Proposed fix: शांत दिनों पर सरल लेनदेनों में डॉलर 2020–22 में भी आगे थे, लेकिन 2023–24 में यह तय नहीं हुआ कि कौन आगे था।
- **F33** (critical, segment 96): “पहचाना गया स्पैम नहीं” can be read as ruling out identified spam within those months. The finding concerns dropping a date window without identifying individual spam outputs.  
  Proposed fix: जुलाई–सितंबर 2015 की पूरी अवधि हटाने पर भी गिरावट बनी रहती है। यह अवधि तारीख़ों के आधार पर हटाई गई थी, स्पैम आउटपुट की पहचान करके नहीं। तुलना 2016 से शुरू करने पर भी गिरावट बनी रहती है।
- **F34** (critical, segment 98): “सभी दिनों और शांत दिनों दोनों में” can mean a lead on every individual day. “फ़ैसला करना कठिन था” also weakens “too close to call” to merely difficult.  
  Proposed fix: देखे गए वर्षों में लगातार बनी डॉलर की बढ़त 2025 से शुरू हुई, चाहे सभी दिनों को मिलाकर देखें या केवल शांत दिनों को (हमारे कोड में लागू तारीख़-निर्धारण नियम के अनुसार)। शांत दिनों पर डॉलर 2020–22 में भी आगे थे, लेकिन 2023–24 में अंतर इतना कम था कि तय नहीं किया जा सका कि कौन आगे था।
- **F35** (critical, segment 100): “एक-डॉलर क़दमों पर” can be read as the dollar measure, whereas the result changes when the bitcoin unit changes. “प्रमाण नहीं” can also be read as merely “not proof,” rather than the stronger limitation that this is not evidence of the claimed behavior.  
  Proposed fix: <span class="fmeta"><a href="#finding-I1">निष्कर्ष 8</a> · व्याख्या · <b>समर्थित</b></span><br>2025 में छोटे ऑन-चेन आउटपुट दस डॉलर के बराबर की बिटकॉइन इकाई के ठीक गुणज होने की तुलना में अधिक बार डॉलर में गोल थे। एक डॉलर के बराबर की बिटकॉइन इकाई लेने पर बिटकॉइन वाला हिस्सा आगे था। यह इस बात का साक्ष्य नहीं है कि राशियाँ डॉलर में चुनी गईं या कीमतें डॉलर में तय की गईं।
- **F36** (critical, segment 101): “यह कीमत तय होने का प्रमाण नहीं है” can mean only that the pattern does not prove pricing. The English says it is not evidence of pricing. The outcome label “अनसुलझा” should also use the fixed Hindi label for “unresolved”.  
  Proposed fix: Replace “<b>अनसुलझा</b>” with “<b>तय नहीं</b>” and the final clause with “और यह पैटर्न इस बात का साक्ष्य नहीं है कि कीमतें किस इकाई में तय की जाती हैं।”
- **F37** (critical, segment 106): “कोई प्रमाण नहीं” can be read as no proof despite some evidence. “संयोग का सुधार” also makes chance itself sound like the thing being corrected.  
  Proposed fix: हमारे पास इस बारे में कोई साक्ष्य नहीं है कि संयोग से अपेक्षित हिस्सा घटाने पर यह असर संतुलित होता है या नहीं।
- **F38** (critical, segment 108): “2022 के स्तर से ऊपर के सभी आउटपुट” can mean outputs above a value threshold. The assumption concerns the excess number of small outputs above the 2022 count.  
  Proposed fix: अगर मान लें कि छोटे आउटपुट की गिनती में 2022 के स्तर से ऊपर जितनी बढ़ोतरी हुई, उसमें कोई आउटपुट बिटकॉइन में गोल नहीं था, तब भी गिरावट बनी रहती है: 2015–19 में 21.5% बनाम 2022–26 में 8.7%।
- **F39** (critical, segment 120): “$0.50 से” is left dangling, so it is unclear whether $0.50 is the minimum round-dollar target or an exclusion from the denominator. The definition distinguishes these.  
  Proposed fix: किसी गोल डॉलर राशि (1, 2, 2.5 या 5 × 10ⁿ डॉलर) के ±1% के भीतर (लॉग पैमाने पर सममित)। इनमें सबसे छोटी लक्ष्य राशि $0.50 है।
- **F40** (critical, segment 137): “1,000-sat राशियों” can mean amounts equal to exactly 1,000 sats rather than its exact multiples. The “0.03 अंक” is a difference between percentage shares.  
  Proposed fix: पर इससे 2026 में 1,000 sats के ठीक गुणज वाली राशियों के हिस्से की डॉलर में गोल राशियों के हिस्से पर बढ़त घटकर 0.03 प्रतिशत अंक रह जाती है। हम इतने छोटे अंतर को व्यावहारिक रूप से सार्थक नहीं मानते।
- **F41** (critical, segment 145): “निकट घटा पृष्ठभूमि का आधा” is an unclear subtraction instruction. A reader could subtract the near-band share, reversing the adjustment that produces the reported figure.  
  Proposed fix: (गोल डॉलर राशि के निकट वाले बैंड का हिस्सा, उसमें से संयोग वाले बैंडों के हिस्से का आधा घटाने के बाद)
- **F42** (critical, segment 174): “और 2016 से, कायम रहता है” can mean that the finding has held continuously since 2016, not that the comparison was recalculated starting in 2016. “पहचाना गया स्पैम नहीं” obscures the date-based nature of the other exclusion.  
  Proposed fix: जुलाई–सितंबर 2015 की पूरी अवधि हटाने पर भी T5 का नतीजा कायम रहता है (यह अवधि तारीख़ों के आधार पर हटाई गई थी, स्पैम आउटपुट की पहचान करके नहीं)। तुलना 2016 से शुरू करने पर भी नतीजा कायम रहता है।
- **F43** (major, segment 182): “मोटी … गणनाएँ” reads as rough calculations. “Coarse” identifies the larger bitcoin interval, not a lower standard of precision.  
  Proposed fix: इस पृष्ठ पर बड़े बिटकॉइन अंतराल से जुड़ी अतिरिक्त गणनाएँ और बाकी जोड़ी गई गणनाएँ वर्णनात्मक या अन्वेषणात्मक हैं। वे परिणाम-वर्ग तय नहीं करतीं।
- **F44** (critical, segment 188): “कितनों के डॉलर मूल्य … अधिक साफ़-सुथरे थे” asks how many individual values looked neater in dollars. The chart plots the difference between two shares, expressed per 100 small coins.  
  Proposed fix: हर साल, हर 100 छोटे बिटकॉइन सिक्कों पर डॉलर में गोल राशियों की संख्या और बिटकॉइन की बड़ी इकाई के ठीक गुणजों की संख्या में कितना अंतर था
- **F45** (critical, segment 191): “1,000 sats पर … सभी दिनों में बिटकॉइन आगे था” can mean an amount of exactly 1,000 sats or a lead every day. The finding is about multiples of 1,000 sats with all days pooled. The referenced chart title must match the corrected title.  
  Proposed fix: Use “1,000 sats के गुणज गिनने पर, 2025 के सभी दिनों को मिलाकर बिटकॉइन आगे था (यह तुलना केवल शांत दिनों पर नहीं परखी गई)।” For the final reference, use “2018 से पहले बिटकॉइन की बढ़त कहीं अधिक थी। लेख में ‘छोटी राशियों में बिटकॉइन में गोल राशियों का हिस्सा 21.5% से घटकर 6.7% रह गया’ चार्ट देखें।”
- **F46** (critical, segment 195): “छोटे सरल-आउटपुट” attaches the classification to outputs instead of transactions. “अकेले दिनों का पुनर्नमूना” can mean resampling only isolated days; the method resamples individual days. The last two sentences leave it unclear that 0.8–1.25 is a range for the ratio of two shares, not for years.  
  Proposed fix: Use “सरल लेनदेनों के छोटे आउटपुट की तुलना”; “बूटस्ट्रैप में दिन एक-एक करके दोबारा नमूने में लिए जाते हैं”; and “अंतिम स्तंभ शांत दिनों के बिटकॉइन हिस्से और सभी दिनों के बिटकॉइन हिस्से का अनुपात दिखाता है। अगर एक-तिहाई से अधिक वर्षों में यह अनुपात 0.8–1.25 की सीमा से बाहर होता, तो संशोधन का संरचना-संकेत सक्रिय होता। किसी भी वर्ष में यह अनुपात सीमा से बाहर नहीं था।”
- **F47** (critical, segment 243): “बराबर रहे दो वर्ष” claims equality for 2023–24 rather than an inconclusive result. “सभी दिनों में बिटकॉइन” can also be read as every individual day rather than all days pooled.  
  Proposed fix: सभी दिनों को मिलाकर की गई तुलना से दो अंतर सामने आते हैं। 2020 में केवल शांत दिनों को देखने पर डॉलर आगे थे, जबकि सभी दिनों को मिलाने पर बिटकॉइन आगे था। और 2023–24, जिनमें यह तय नहीं हो सका कि कौन आगे था, वही वर्ष हैं जिनके आँकड़ों के प्रभावित होने का हमें संदेह है।
- **F48** (major, segment 244): “तालिका में ‘बराबर’” refers to a label the Hindi table does not use. Its label is “बढ़त तय नहीं”; the distinction matters because the paragraph explicitly says the shares are not necessarily equal.  
  Proposed fix: तालिका में “बढ़त तय नहीं” का अर्थ है कि बूटस्ट्रैप नियम के तहत निष्कर्ष अनिर्णायक है, न कि दोनों हिस्से बराबर हैं।
- **F49** (critical, segment 257): “छोटे सरल आउटपुट” attaches simplicity to the output rather than its transaction. “उससे ऊपर के हर आउटपुट” can then be read as an output whose amount exceeds a threshold, rather than the excess count above the cap.  
  Proposed fix: 2022–26 में सरल लेनदेनों के छोटे आउटपुट की गिनती 2022 के स्तर तक सीमित की गई है (सालाना 60.0 मिलियन, जिसे 2026 के 343 दिनों के लिए उसी अनुपात में घटाया गया है)। इस सीमा से जितने आउटपुट अधिक थे, उन सभी को बिटकॉइन में गोल नहीं माना गया। इससे हाल के वर्षों में हिस्से निकालने के लिए इस्तेमाल की गई कुल गिनती घटती है, इसलिए उन वर्षों के हिस्से बढ़ते हैं।
- **F50** (critical, segment 271): “प्रमाण सुझाते हैं” introduces a word that can mean proof where the English says evidence. “राशियों की संख्या” also presents the net dollar estimate as a count of identified amounts.  
  Proposed fix: उपलब्ध साक्ष्य संकेत देते हैं कि छोटे ऑन-चेन आउटपुट में बिटकॉइन में गोल राशियाँ दुर्लभ हो गई हैं। डॉलर में गोल राशियों का अनुमानित हिस्सा अब बिटकॉइन में गोल राशियों के मुख्य माप से मिले हिस्से से अधिक है।
- **F51** (major, segment 273): “डॉलर की पहचान” says the study detects the currency itself. This mechanism concerns failing to detect round-dollar amounts when they are valued at the daily close.  
  Proposed fix: <b>डॉलर में गोल राशियों की पहचान।</b>
- **F52** (critical, segment 275): “दो जाँचें इन्हें अलग कर सकती हैं” states a possibility, weaker than the English conditional that these two checks would distinguish the mechanisms if carried out.  
  Proposed fix: अगर दोनों जाँचें की जातीं, तो इन दोनों असर को अलग-अलग पहचाना जाता।
- **F53** (major, segment 277): “छोटी राशियाँ शांत दिनों पर 5.5% डॉलर में गोल थीं” puts the percentage next to “डॉलर” without clearly saying it is the share of small amounts.  
  Proposed fix: शांत दिनों में 5.5% छोटी राशियाँ डॉलर में गोल थीं, जबकि सबसे अस्थिर दिनों में 1.2%
- **F54** (major, segment 278): “उस दिन कीमत कितनी हिली” can be read as the net price change over the day. The chart groups days by their high–low price range.  
  Proposed fix: 2025 में $100 से कम की गोल राशियों का हिस्सा, दिन की सबसे ऊँची और सबसे नीची बिटकॉइन कीमत के बीच के अंतर के अनुसार
- **F55** (critical, segment 281): “0.0001 बिटकॉइन तक 1.9%” labels an upper limit instead of exact multiples of 0.0001 bitcoin.  
  Proposed fix: <i style="width:19.2%;background:var(--btc)"></i><span>0.0001 बिटकॉइन के ठीक गुणज: 1.9%</span>
- **F56** (critical, segment 284): “0.0001 बिटकॉइन तक 2.1%” labels an upper limit instead of exact multiples of 0.0001 bitcoin.  
  Proposed fix: <i style="width:21.5%;background:var(--btc)"></i><span>0.0001 बिटकॉइन के ठीक गुणज: 2.1%</span>
- **F57** (critical, segment 287): “0.0001 बिटकॉइन तक 2.1%” labels an upper limit instead of exact multiples of 0.0001 bitcoin.  
  Proposed fix: <i style="width:21.8%;background:var(--btc)"></i><span>0.0001 बिटकॉइन के ठीक गुणज: 2.1%</span>
- **F58** (critical, segment 290): “0.0001 बिटकॉइन तक 2.8%” labels an upper limit instead of exact multiples of 0.0001 bitcoin.  
  Proposed fix: <i style="width:28.6%;background:var(--btc)"></i><span>0.0001 बिटकॉइन के ठीक गुणज: 2.8%</span>
- **F59** (major, segment 296): “बिटकॉइन में गोल राशियाँ 21.5% से गिरकर” again makes the amounts, rather than their share among small amounts, the thing that fell.  
  Proposed fix: <b>छोटी राशियों में बिटकॉइन में गोल राशियों का हिस्सा 21.5% से घटकर 6.7% रह गया</b>
- **F60** (major, segment 297): In “छोटे सिक्के, जो Bitcoin में लिखे जाते हैं,” the relative clause most readily modifies the coins. It is the data, such as images, that are written into Bitcoin.  
  Proposed fix: <dfn>इंस्क्रिप्शन</dfn> आउटपुट (बिटकॉइन के छोटे सिक्के जिनके साथ चित्रों जैसा डेटा Bitcoin के रिकॉर्ड में दर्ज होता है)
- **F61** (major, segment 298): “दस-डॉलर वाले बिटकॉइन क़दम” is opaque in the repeated chart title and can be mistaken for a dollar-based test.  
  Proposed fix: <b>बड़ी राशियों में 10.9% दस डॉलर के बराबर की बिटकॉइन इकाई के ठीक गुणज थीं, जबकि 0.4% डॉलर में गोल थीं</b>
- **F62** (critical, segment 302): “इस बात से मेल खाता है कि राशियाँ उसी मुद्रा में चुनी गईं” can presuppose that people did choose amounts in that currency. The English says the observation is consistent with that possibility. “प्रमाण चाहिए” can also raise the requirement from evidence to proof.  
  Proposed fix: Use “यह इस संभावना के अनुरूप है कि राशियाँ उसी मुद्रा में चुनी गई हों, लेकिन इसे सिद्ध नहीं करता।” End with “यह दिखाने के लिए चेन के बाहर के साक्ष्य चाहिए, जैसे दुकानदारों की मूल्य-सूचियाँ और वॉलेट में पहले से तय राशियाँ।”
- **F63** (major, segment 303): “राशियों के घटने से बना गणित” can suggest that the values of the amounts shrank. The claimed arithmetic contribution comes from the falling share of bitcoin-round amounts.  
  Proposed fix: एक और अप्रत्याशित बात: लंबे समय में दोनों हिस्सों के अंतर में आया अधिकतर बदलाव इस वजह से था कि बिटकॉइन में गोल राशियों का हिस्सा घटा। 2015–19 और 2022–26 के सालाना हिस्सों के औसत की तुलना में, 10,000-sat वाला हिस्सा लगभग 13 प्रतिशत अंक घटा, जबकि डॉलर वाला हिस्सा 1 प्रतिशत अंक से भी कम बढ़ा। 2024 से 2025 के आख़िरी बदलाव में दोनों हिस्से बदले: डॉलर वाला हिस्सा 2.3 प्रतिशत अंक बढ़ा और बिटकॉइन वाला 0.7 प्रतिशत अंक घटा। इन दोनों तुलनाओं से यह पता नहीं चलता कि कोई हिस्सा क्यों बदला।
- **F64** (critical, segment 305): “छोटी ऑन-चेन राशियाँ … दस वर्षों में कम हुई हैं” can mean that the amounts got smaller or that their absolute count fell. The finding is that bitcoin rounding became less frequent by both measures.  
  Proposed fix: अध्ययन के दोनों मापों के अनुसार, दस वर्षों में छोटी ऑन-चेन राशियों में बिटकॉइन में गोल राशियों का हिस्सा घटा है।
- **F65** (major, segment 332): “आउटपुट की राशि के अनुसार गिनतियाँ” can imply that the published table breaks counts down by exact amounts. The daily table groups them by size class.  
  Proposed fix: (दिन, लेनदेन की बनावट और आउटपुट के राशि-वर्ग के अनुसार गिनतियाँ, 2010-08-16 से 2026-12-09)
- **F66** (critical, segment 336): “Bitcoin पर प्रमाणित किए गए” can imply that Bitcoin certified the protocol and amendment themselves. The attestation records the existence of the documents before the tests, not the validity of their contents.  
  Proposed fix: परीक्षण चलने से एक दिन पहले Bitcoin पर दोनों दस्तावेज़ों के अस्तित्व का टाइमस्टैम्प दर्ज किया गया था (ब्लॉक 979,441 और 979,463)।
- **F67** (major, segment 347): “दोनों रन की अलग से दोबारा चलाई” is malformed and obscures what was re-executed. The item records a separate rerun of both runs with pinned inputs, by TEN’s own agents.  
  Proposed fix: हमारे अपने AI एजेंटों ने तय संस्करण वाले कोड और डेटा से दोनों रन अलग से दोबारा चलाए (यह स्वतंत्र जाँच नहीं थी)

## Could not verify

- The rendered page and chart artwork were not supplied, so I could not check whether the Hindi series labels match the actual line and bar styles, or confirm first-use placement if the rendered reading order differs from the supplied order.
- The linked Hindi pages were not supplied, so I could not check exact title and heading matches outside this page.
- The English says “all shapes” in segment 260 but specifies “all shapes except consolidations” for the related pooled comparison in segments 244 and 259. I could not verify which population segment 260 means, so I did not propose changing its scope in Hindi.
- The English chart title in segment 277 says “calm days,” while the chart labels and surrounding explanation tie 5.5% to the calmest group, under 2%; elsewhere “calm days” denotes an approximately 3% cutoff. The proposed fix preserves the title’s wording rather than silently choosing a cutoff for it.

## Minimal-diff review, 2026-12-28

Segments [2, 3, 8, 11, 12, 13, 14, 15, 21, 23, 25, 31, 32, 33, 43, 74, 76, 77, 83, 100, 103, 137, 141, 152, 180, 181, 187, 188, 253, 255, 257, 262, 266, 269, 297, 298, 307] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.07.

Only after the fixes below. Several findings and chart labels obscure what was counted. The translation also needs to restore the testing statement in the description, distinguish absence of evidence from absence of proof, and identify the 2026 lead in percentage points.

- **F68** (critical, segment 2): “9 दिसंबर 2026 तक के ब्लॉक” gives the cutoff but drops the statement that those blocks were tested. “भविष्यवाणियाँ” can read as forecasts rather than predictions fixed for the test.  
  Proposed fix: छोटी बिटकॉइन राशियाँ डॉलर में गोल हैं या बिटकॉइन में? इसकी जाँच 9 दिसंबर 2026 तक के ब्लॉकों के डेटा पर की गई। परीक्षण में क्या मिलने की अपेक्षा थी, यह दूसरी बार ब्लॉकों से निकाला गया डेटा खोलने से पहले तय कर लिया गया था।
- **F69** (major, segment 8): “एक क़दम-आकार” and “बारीक क़दम” do not make clear that the unit used to judge whether an amount was round in bitcoin changed, while the dollar comparison stayed the same.  
  Proposed fix: <b>2025 में, बिटकॉइन में गोलाई जाँचने के लिए एक इकाई लेने पर डॉलर में गोल राशियाँ बिटकॉइन में गोल राशियों से अधिक आम थीं। उससे छोटी इकाई लेने पर डॉलर में गोल राशियाँ कम आम थीं।</b>
- **F70** (major, segment 11): “यह मोटे बिटकॉइन क़दमों से आगे रहा” compares an unclear “यह” with steps, rather than comparing how often amounts qualified as round.  
  Proposed fix: 2025 में $100 से कम की छोटी राशियाँ अक्सर डॉलर में गोल थीं। डॉलर में गोल राशियाँ बिटकॉइन की बड़ी इकाई के ठीक गुणज वाली राशियों से अधिक आम थीं, लेकिन छोटी इकाई के ठीक गुणज वाली राशियों से कम आम थीं।
- **F71** (major, segment 12): “साफ़-सुथरा डॉलर मूल्य” does not identify a numerically round dollar value, and “बारीक बिटकॉइन क़दम ... दिखा” makes it sound as though the step itself was observed.  
  Proposed fix: पिछले साल की छोटी राशियों में, डॉलर में गोल राशियाँ बिटकॉइन की बड़ी इकाई के ठीक गुणज वाली राशियों से लगभग दोगुनी बार मिलीं। बिटकॉइन की छोटी इकाई के ठीक गुणज वाली राशियाँ इन दोनों से अधिक बार मिलीं।
- **F72** (critical, segment 13): “छोटी राशियों का 5.6%” can mean 5.6% of the money rather than 5.6% of the individual amounts. “मोटे क़दम पर डॉलर ... आगे रहे” also obscures what was compared.  
  Proposed fix: 2025 में डॉलर में गोल राशियाँ बिटकॉइन की बड़ी इकाई के ठीक गुणज वाली राशियों से अधिक आम थीं। बिटकॉइन की छोटी इकाई लेने पर छोटी राशियों में से 5.6% बिटकॉइन में गोल थीं, और डॉलर में गोल राशियों का हिस्सा इससे अधिक नहीं था।
- **F73** (major, segment 14): “मोटे बिटकॉइन क़दमों की तुलना में ... पर बारीक क़दमों की तुलना में” compares the frequency of round amounts with step sizes rather than with the frequency of qualifying bitcoin amounts.  
  Proposed fix: बड़ी राशियों में उलटा हुआ: डॉलर की तुलना में बिटकॉइन में गोल राशियाँ कहीं अधिक आम थीं। 2025 में $100 से कम की छोटी राशियाँ डॉलर में अधिक बार गोल थीं, अगर तुलना बिटकॉइन की बड़ी इकाई के ठीक गुणज वाली राशियों से की जाए, लेकिन छोटी इकाई के ठीक गुणज वाली राशियों से नहीं।
- **F74** (major, segment 15): “बिटकॉइन की मुख्य गोल इकाइयों की तुलना में” compares amounts with units. The units are the basis for deciding which bitcoin amounts count as round.  
  Proposed fix: एक संकेत, प्रमाण नहीं। 2025 में डॉलर में गोल छोटी राशियाँ, बिटकॉइन में गोलाई जाँचने की मुख्य इकाइयों के ठीक गुणज वाली छोटी राशियों से अधिक आम थीं।
- **F75** (major, segment 21): “कोई बिटकॉइन में गिनती नहीं करता” can mean that nobody literally counts bitcoin, rather than that nobody uses bitcoin as a unit of account. “बारीक क़दमों” also leaves the role of 0.00001 bitcoin unclear.  
  Proposed fix: अगर आप सुनें कि कोई बिटकॉइन को हिसाब की इकाई के रूप में इस्तेमाल नहीं करता, तो राशियों के गोल होने से यह बात भी तय नहीं होती: बिटकॉइन में गोलाई जाँचने के लिए छोटी इकाई (0.00001 बिटकॉइन) लेने पर, बिटकॉइन में गोल राशियाँ अब भी डॉलर में गोल राशियों से अधिक हैं।
- **F76** (critical, segment 25): “0.0001 बिटकॉइन ... तक गोल” and “0.00001 बिटकॉइन ... तक गोल” can indicate cutoffs or rounding operations instead of exact multiples. “बिंदीदार” identifies a dotted line, not the dashed line, and “2026 आंशिक है” does not say that the data cover only part of the year.  
  Proposed fix: <b>इसे कैसे पढ़ें:</b> दोनों नारंगी रेखाएँ अपने शुरुआती स्तर से बहुत नीचे समाप्त होती हैं। बिना टूट वाली रेखा 0.0001 बिटकॉइन के ठीक गुणज दिखाती है और टूटी हुई रेखा 0.00001 बिटकॉइन के ठीक गुणज। एक बिटकॉइन की कीमत $100,000 होने पर ये इकाइयाँ क्रमशः लगभग $10 और $1 के बराबर होती हैं। 2025 में डॉलर में गोल राशियों की नीली रेखा (3.9%) बिना टूट वाली नारंगी रेखा (2.0%) से ऊपर और टूटी हुई नारंगी रेखा (5.6%) से नीचे है। 21.5% और 6.7% टूटी हुई रेखा पर दिखाए गए वार्षिक हिस्सों के औसत हैं। 2026 के आँकड़े पूरे साल के नहीं हैं।
- **F77** (major, segment 31): “मोटे बिटकॉइन क़दमों पर गोल” is opaque in a standalone chart label: it does not tell the reader that the 10.9% are amounts that matched exact multiples of the larger unit.  
  Proposed fix: बड़ी राशियों में से 10.9% बिटकॉइन की गोलाई जाँचने वाली बड़ी इकाई के ठीक गुणज थीं; डॉलर में 0.4% गोल थीं।
- **F78** (major, segment 32): “डॉलर में और बिटकॉइन में गोल राशियों का हिस्सा” can read as one share of amounts that were round in both units, rather than two shares shown by amount size.  
  Proposed fix: 2025 में, राशि की हर श्रेणी में डॉलर में गोल राशियों का हिस्सा और बिटकॉइन में गोल राशियों का हिस्सा
- **F79** (critical, segment 33): “0.0001 बिटकॉइन तक गोल” suggests a cutoff or rounding operation rather than exact multiples. “अपने क़दम से छोटी राशि उसे पार नहीं कर सकती” makes the step sound like a property of the amount rather than the unit used by the test.  
  Proposed fix: <b>इसे कैसे पढ़ें:</b> राशि की हर श्रेणी में नीली पट्टी (डॉलर में गोल राशियाँ) की तुलना नारंगी पट्टियों से करें। ठोस नारंगी पट्टी 0.0001 बिटकॉइन के ठीक गुणज दिखाती है (एक बिटकॉइन की कीमत $100,000 होने पर यह इकाई लगभग $10 है); हल्की नारंगी पट्टी 0.00001 बिटकॉइन के ठीक गुणज दिखाती है। डॉलर में गोल राशियों का हिस्सा केवल $100 से कम की श्रेणी में आगे है, और वहाँ भी सिर्फ़ ठोस नारंगी पट्टी से। इस अंतर का कुछ हिस्सा बिटकॉइन की गोलाई जाँचने के तरीके से आ सकता है: जाँच में इस्तेमाल की गई इकाई से छोटी कोई राशि गोल नहीं गिनी जा सकती, और जाँच हर आकार की राशि के लिए समान रूप से कड़ी नहीं है।
- **F80** (major, segment 83): “ऑडिट द्वार” does not convey that T1 is a gate, and “A2 को वर्गों में बाँटा जाता है” says the check itself is split into classes rather than its result being assigned a class.  
  Proposed fix: T1 आगे बढ़ने के लिए अनिवार्य ऑडिट जाँच है और T4 का नतीजा पास या फ़ेल का दर्जा दिए बिना बताया जाता है। T2, T3, T5, T6 और A1 में से हर जाँच अपने नियम के अनुसार पास या फ़ेल होती है; A2 के नतीजे को एक वर्ग दिया जाता है।
- **F81** (critical, segment 83): “कोई सुधार नहीं” can sound like an uncorrected error rather than no statistical adjustment for multiple tests. “वार्षिक हिस्से ... गिनतियाँ हैं” equates shares with counts, and “नमूना अंतराल” can mean the spacing between samples rather than an uncertainty interval.  
  Proposed fix: कई परीक्षण करने के लिए कोई सांख्यिकीय समायोजन नहीं किया गया; संशोधन के अनुसार उसकी दोनों जाँचों के नतीजे बिना किसी और समायोजन के बताए गए हैं। वार्षिक हिस्से सभी पात्र आउटपुट की गिनती से निकाले गए हैं, इसलिए उनके साथ नमूना-आधारित अनिश्चितता के अंतराल नहीं हैं। ऐसे अंतराल केवल शांत दिनों वाली तुलना में हैं।
- **F82** (critical, segment 100): “प्रमाण नहीं है” can mean “does not prove,” leaving open that the finding is evidence for dollar denomination. The English says it is not evidence for either dollar-based choice of amounts or dollar pricing.  
  Proposed fix: यह इस बात का साक्ष्य नहीं है कि राशियाँ डॉलर में चुनी गई थीं या कीमतें डॉलर में तय की गई थीं।
- **F83** (major, segment 103): “बिटकॉइन गिनती” does not identify the count of amounts round in bitcoin, and “पृष्ठभूमि बैंड में पड़ सकता है ... किसी भी हिस्से को खिसका सकता है” obscures how change could affect either measured share.  
  Proposed fix: चेंज बिटकॉइन में गोल राशियों की गिनती में आ सकता है, डॉलर में किसी गोल राशि के पास पड़ सकता है, या संयोग से मिलने वाली राशियों के लिए इस्तेमाल किए गए दायरे में आ सकता है। इसलिए चेंज से दोनों में से किसी भी हिस्से में बदलाव आ सकता है। इस डेटा में चेंज को अलग नहीं किया जा सकता।
- **F84** (critical, segment 137): “0.03 अंक” leaves the unit of the lead unspecified. This is a difference between shares, in percentage points, not a relative percent change.  
  Proposed fix: 2026 में 1,000-sat राशियों की डॉलर पर बढ़त को घटाकर 0.03 प्रतिशत अंक कर देता है
- **F85** (major, segment 137): “दोनों तरफ़” suggests two sides rather than a point that holds either way. “दोनों इकाइयों में गिना” omits what qualifies an output for both counts, while “कच्चा” and “संयोग वाली पृष्ठभूमि” obscure which figure has been adjusted.  
  Proposed fix: <b>दोनों ही स्थितियों में:</b> जब कीमत डॉलर में किसी गोल स्तर के पास हो, तो एक ही आउटपुट दोनों इकाइयों में गोल गिना जा सकता है। डॉलर वाले आँकड़े में से संयोग से अपेक्षित हिस्सा घटाया गया है, जबकि बिटकॉइन वाले आँकड़े में ऐसा कोई समायोजन नहीं किया गया है।
- **F86** (major, segment 181): “2025, सभी दिनों पर, शांत दिनों पर और बहुत शांत दिनों पर” can be read as a claim about individual days. The crossover year was the same in three separate selections of days.  
  Proposed fix: जाँच संशोधन में लिखे तरीके से नहीं चलाई गई। हमारे तरीके में नतीजा वर्ग C1 है: सभी दिनों के डेटा में, केवल शांत दिनों के डेटा में और केवल बहुत शांत दिनों के डेटा में, तीनों में बढ़त बदलने का वर्ष 2025 है।
- **F87** (major, segment 187): “बिटकॉइन के बड़े क़दम की तुलना में” leaves the standalone chart title comparing a count of amounts with a step size.  
  Proposed fix: 2025 में डॉलर में गोल छोटी राशियाँ, बिटकॉइन की बड़ी इकाई के ठीक गुणज वाली छोटी राशियों से अधिक थीं
- **F88** (major, segment 188): “साफ़-सुथरे डॉलर मूल्य” and “मोटे बिटकॉइन क़दम वाली राशियाँ” do not identify the two groups counted in this standalone label.  
  Proposed fix: हर साल, हर 100 छोटी राशियों में डॉलर में गोल राशियाँ बिटकॉइन की बड़ी इकाई के ठीक गुणज वाली राशियों से कितनी अधिक थीं
- **F89** (major, segment 262): “उन्हीं ऑन-चेन आउटपुट” suggests an already identified set instead of saying that both measures use the same outputs. “Bitcoin के कीमत वाले इतिहास” does not clearly identify the period for which price data are available.  
  Proposed fix: हमने जो काम पढ़े, उनमें किसी ने भी ऑन-चेन आउटपुट के एक ही समूह पर, राशि के आकार के अनुसार, डॉलर में गोल और बिटकॉइन में गोल राशियों की गिनती साथ-साथ नहीं की है, और वह भी उस पूरी अवधि के लिए जिसके बिटकॉइन के मूल्य-आँकड़े उपलब्ध हैं (अगस्त 2010 से दिसंबर 2026)।
- **F90** (major, segment 266): “उन्हीं Bitcoin आउटपुट” implies a previously identified set, “संयोग घटाकर” does not say what is subtracted, and “कीमत के झूलों के विरुद्ध” makes the calm-day check sound like protection against price swings rather than a check on their influence.  
  Proposed fix: <b>यह अध्ययन क्या जोड़ता है।</b> हमने जो काम पढ़े, उनमें किसी ने भी बिटकॉइन के एक ही समूह के आउटपुट पर डॉलर और बिटकॉइन, दोनों में गोलाई नहीं मापी। हम दोनों मापते हैं: डॉलर में गोल राशियों के हिस्से से संयोग से अपेक्षित हिस्सा घटाते हैं, और नतीजे लेनदेन की बनावट और आकार के अनुसार अलग-अलग बताते हैं। इसमें दिसंबर 2026 तक के हर ब्लॉक को लिया गया है (कीमतों के आँकड़े अगस्त 2010 से हैं)। पुष्टि की जाँच चलाने से पहले हमने तय किया कि परीक्षण में क्या मिलने की अपेक्षा थी और उस पर टाइमस्टैम्प लगाया। कीमत के उतार-चढ़ाव का असर जाँचने के लिए हमने शांत दिनों के डेटा पर भी जाँच की।
- **F91** (major, segment 266): “शुद्ध गोल-डॉलर हिस्सा,” “10,000-sat हिस्से” and “मोटे ग्रिड” obscure what was compared and which bitcoin unit was used in the calm-day check.  
  Proposed fix: नया नतीजा सीमित है। सरल लेनदेन के छोटे आउटपुट में, संयोग से अपेक्षित हिस्सा घटाने के बाद डॉलर में गोल राशियों का हिस्सा 2025 में और 2026 के अब तक के आँकड़ों में 10,000 sats के ठीक गुणज वाली राशियों के हिस्से से अधिक है। यह तुलना सभी दिनों के डेटा में और केवल शांत दिनों के डेटा में भी यही नतीजा देती है। 1,000 sats के ठीक गुणज वाली राशियों से डॉलर में गोल राशियों का हिस्सा अधिक नहीं है; शांत दिनों की जाँच सिर्फ़ 10,000 sats वाली इकाई पर की गई थी।
- **F92** (major, segment 297): “संयोग से वहाँ अपेक्षित आउटपुट घटा दिए जाते हैं” suggests that individual outputs are identified and removed. The chart subtracts an expected count.  
  Proposed fix: नीली रेखा उन आउटपुट को गिनती है जिनकी राशि उस दिन की कीमत पर डॉलर में किसी गोल राशि के 1% के भीतर आती है, और उस गिनती में से संयोग से अपेक्षित आउटपुट की संख्या घटाती है।
- **F93** (major, segment 297): In “छोटे सिक्के, जो Bitcoin में लिखे जाते हैं,” the relative clause says the coins are written into Bitcoin. The English says the data they carry are written into Bitcoin.  
  Proposed fix: 2023 में बिटकॉइन में गोल राशियों की गिनती पर <dfn>इंस्क्रिप्शन</dfn> आउटपुट (बिटकॉइन के छोटे सिक्के जिनमें बिटकॉइन के रिकॉर्ड में लिखा डेटा, जैसे चित्र, होता है) का असर पड़ा हो सकता है। यह एक परिकल्पना है जिसे इन आँकड़ों से परखा नहीं जा सकता। हम यहाँ उन आउटपुट को अलग नहीं कर सकते।
- **F94** (major, segment 298): “मोटे बिटकॉइन क़दमों पर गोल” is opaque in a standalone chart label: it does not tell the reader that the 10.9% are amounts that matched exact multiples of the larger unit.  
  Proposed fix: <b>बड़ी राशियों में से 10.9% बिटकॉइन की गोलाई जाँचने वाली बड़ी इकाई के ठीक गुणज थीं; डॉलर में 0.4% गोल थीं।</b>
- **F95** (critical, segment 307): “किसी ने डॉलर में गोलाई नहीं मापी” can extend the claim to all authors or studies. “Neither” refers only to the two cited works.  
  Proposed fix: इन दोनों में से किसी ने भी डॉलर में गोलाई नहीं मापी।
- **F96** (major, segment 307): “उन्हीं आउटपुट” can refer back to outputs in the cited works, rather than saying that each comparison would use the same outputs for both measures. “Bitcoin के कीमत वाले इतिहास” obscures that the scope is the period with available bitcoin prices.  
  Proposed fix: हमने जो अध्ययन पढ़े, उनमें किसी ने भी आउटपुट के एक ही समूह पर, राशि के आकार के अनुसार, डॉलर और बिटकॉइन में गोलाई की तुलना नहीं की है, और वह भी उस पूरी अवधि के लिए जिसके बिटकॉइन के मूल्य-आँकड़े उपलब्ध हैं (अगस्त 2010 से दिसंबर 2026)।

## Minimal-diff review, 2026-12-29

Segments [67] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.01.

Only after the fix below. The cross-reference label needs to make clear that the current study provides context for the linked study.

- **F97** (major, segment 67): “इसे संदर्भ देता है” leaves both the subject and the referent of “इसे” unclear. The English label introduces the linked study as the one that receives context from the current study.  
  Proposed fix: <b>यह अध्ययन इस शोध के लिए संदर्भ देता है:</b>
