# Translation review: /hi/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `c2b4362fe2e35690774505e9786b4b89682aaae9dd57a74dfe5864ebcf256214`; 8478 tokens in, 6549 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to preserve the distinction between what the node can establish and what must be inferred, and clarify the block cutoff, timestamp rule, and unit of a row in the published data.

## Findings

- **F1** (major, segment 1): “क्या बताते हैं और क्या नहीं” asks what the records do or do not tell us, rather than what they can and cannot tell us.  
  Proposed fix: बिटकॉइन के अपने रिकॉर्ड हमें क्या बता सकते हैं और क्या नहीं
- **F2** (major, segment 2): “हम हर प्रमाण को कैसे लेबल करते हैं” says the authors label each piece of evidence. The English says their studies label each kind of evidence.  
  Proposed fix: बिटकॉइन का फुल नोड क्या ठीक-ठीक दर्ज करता है, किन बातों का पता केवल अनुमान से लगाया जा सकता है, वह क्या कभी नहीं देख सकता, और हमारे अध्ययन हर तरह के साक्ष्य को कैसे लेबल करते हैं।
- **F3** (major, segment 4): “क्या बताते हैं और क्या नहीं” drops the distinction between what the records do not tell us and what they cannot tell us.  
  Proposed fix: बिटकॉइन के अपने रिकॉर्ड हमें क्या बता सकते हैं और क्या नहीं
- **F4** (critical, segment 5): In “उससे केवल क्या अनुमान लगाया जा सकता है,” the placement of “केवल” makes it sound as though only certain things can be inferred. The English says that inference is the only way to establish those things.  
  Proposed fix: यह नोट बताता है कि नोड क्या ठीक-ठीक दर्ज करता है, उसके रिकॉर्ड से किन बातों का पता केवल अनुमान लगाकर लगाया जा सकता है, और वह क्या कभी नहीं देख सकता।
- **F5** (major, segment 11): “स्क्रिप्ट प्रकार” translates the protocol term “script,” which the glossary requires to remain unchanged.  
  Proposed fix: हर आउटपुट पर उसे खर्च करने की किस प्रकार की शर्त लागू है (उसका script प्रकार), और इसलिए कौन-से आउटपुट बिटकॉइन की राशि नहीं, बल्कि डेटा वाहक हैं;
- **F6** (critical, segment 14): “अब तक बना … अब तक खर्च हुआ” reads as a cutoff at the present, even when reconstructing the stock at an earlier block. Both sets must use the block being reconstructed as the cutoff.  
  Proposed fix: सबसे स्पष्ट उदाहरण कॉइनों का भंडार है: किसी भी ब्लॉक तक बनाए गए सभी आउटपुटों में से उसी ब्लॉक तक खर्च हो चुके आउटपुटों को हटाने पर उस ब्लॉक पर खर्च न हुए कॉइनों का पूरा समूह मिलता है, जिसमें हर कॉइन की आयु और राशि शामिल होती है।
- **F7** (major, segment 14): “बड़े बिटकॉइन कॉइन तेज़ चलते हैं” can suggest physical size or faster movement through the network. The title refers to coins with larger amounts moving sooner.  
  Proposed fix: हमारा अध्ययन <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/">Big bitcoin coins move faster, but the gap has narrowed</a> [ज़्यादा राशि वाले बिटकॉइन कॉइन जल्दी स्थानांतरित होते हैं, लेकिन अंतर कम हुआ है] ठीक यही करता है।
- **F8** (critical, segment 16): “पिछले ग्यारह ब्लॉकों की मध्यिका” names the blocks, not their timestamps, as the values whose median sets the lower time limit.  
  Proposed fix: बिटकॉइन के नियम उसे कुछ सीमाओं में रखते हैं (वह पिछले ग्यारह ब्लॉकों के टाइमस्टैम्प की मध्यिका से बाद का होता है, और नेटवर्क के समय से दो घंटे से अधिक आगे का नहीं होता), लेकिन वह सटीक नहीं होता।
- **F9** (major, segment 16): “दैनिक पैटर्न आम तौर पर उपयोगी होते हैं” says daily patterns are generally useful. The English says the timestamps are generally adequate for using daily patterns, not that the patterns are generally useful.  
  Proposed fix: दैनिक पैटर्न का आम तौर पर इस्तेमाल किया जा सकता है, लेकिन टाइमस्टैम्प इतने सटीक नहीं हैं कि ठीक समय के बारे में दावे किए जा सकें।
- **F10** (major, segment 18): “क्या केवल अनुमान से जाना जा सकता है” can read as a yes-or-no question about whether inference is possible, rather than a heading identifying which things can only be inferred.  
  Proposed fix: किन बातों का पता केवल अनुमान से लगाया जा सकता है
- **F11** (major, segment 19): “बिटकॉइन कौन रखता या हिलाता है” uses “हिलाता,” which suggests physically moving or shaking something, rather than transferring bitcoin.  
  Proposed fix: बिटकॉइन कौन रखता है या उसे कौन स्थानांतरित करता है, इस बारे में हर बात का अनुमान लगाना पड़ता है, और हर अनुमान एक धारणा है जो गलत हो सकती है:
- **F12** (major, segment 20): “आउटपुट भुगतान नहीं होता” can be read as ruling out any output representing a payment. “बचा हुआ पैसा” can also mean a remaining balance, rather than the change returned to the sender.  
  Proposed fix: <b>भुगतान।</b> आउटपुट अपने-आप में भुगतान नहीं है। भेजने वाले को लौटाई गई राशि (चेंज), बैचिंग, समेकन और अपने ही वॉलेटों के बीच ट्रांसफ़र, सभी ऐसे आउटपुट बनाते हैं जो किसी को भुगतान नहीं करते
- **F13** (major, segment 20): The citation “जब लेनदेन भुगतान नहीं होता” replaces the project's English page title instead of retaining it and adding the Hindi translation in brackets.  
  Proposed fix: (<a href="/methods/notes/when-a-transaction-is-not-a-payment/">when a transaction is not a payment</a> [जब कोई लेनदेन भुगतान नहीं होता])।
- **F14** (major, segment 21): “अंगूठे के नियम” is a literal calque that does not convey heuristic rules in Hindi.  
  Proposed fix: Replace “अंगूठे के नियम” with “अनुभव पर आधारित मोटे नियम”.
- **F15** (critical, segment 21): “शायद” conveys that common control is possible, weakening the English “probably controlled together.”  
  Proposed fix: Replace “जिन्हें शायद एक साथ नियंत्रित किया जाता है” with “जिनके एक साथ नियंत्रित होने की अधिक संभावना है”.
- **F16** (major, segment 22): “आयु शून्य हो जाती है, और कोई बेचता नहीं” specifies a numerical age and can make the absence of selling sound like a separate assertion. The English explains that an own-wallet transfer can reset the measured age without any sale.  
  Proposed fix: किसी ने बिटकॉइन कितने समय तक रखा, यह अलग बात है: कोई व्यक्ति बिना बिक्री किए कॉइन को अपने ही वॉलेटों के बीच स्थानांतरित कर सकता है, जिससे कॉइन की आयु नए सिरे से गिनी जाती है।
- **F17** (major, segment 25): “डॉलर में गोल” and “डॉलर-गोल राशियाँ चूक जाता है” obscure the classification and its limitation. The daily closing price can fail to identify some amounts that were round in dollar terms.  
  Proposed fix: कुछ प्रश्नों का उत्तर नोड से बिल्कुल नहीं मिल सकता। चेन में कीमतें दर्ज नहीं होतीं: यह जानने के लिए कि डॉलर में व्यक्त करने पर कोई राशि गोल संख्या में थी या नहीं, हमारा अध्ययन <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई बिटकॉइन में कीमत तय करता है?] किसी बाहरी स्रोत के दैनिक समापन भाव के आधार पर हर आउटपुट का मूल्य निकालता है। वह भाव एक <b>बाहरी डेटासेट</b> है। अध्ययन यह बात और इससे जुड़ी सीमाएँ स्पष्ट करता है: जिन दिनों कीमत में बड़ा बदलाव होता है, उन दिनों दैनिक समापन भाव से डॉलर में गोल संख्या वाली कुछ राशियों की पहचान नहीं हो पाती।
- **F18** (critical, segment 26): “यह नोट” restricts the disclosure to this methods note. The English says “The article” in a passage about study reporting and does not explicitly identify it as this note.  
  Proposed fix: लेख में किसी प्रॉक्सी या बाहरी परिणाम को कभी सीधे देखी गई बात के रूप में प्रस्तुत नहीं किया जाता।
- **F19** (major, segment 31): “इनके इर्द-गिर्द अनुमान लगाने” obscures the authors' choice not to work around data limits by estimation. “सीमाओं को नाम देता है” suggests assigning names rather than identifying the relevant limits.  
  Proposed fix: ये डेटा की सीमाएँ हैं, कोशिश की कमी नहीं। इसलिए हम अनुमानों के सहारे इन सीमाओं से पार पाने की कोशिश करने के बजाय उन्हें स्पष्ट करते हैं। हर अध्ययन का “यह क्या नहीं दिखाता” खंड बताता है कि उसके परिणाम के लिए कौन-सी सीमाएँ मायने रखती हैं।
- **F20** (critical, segment 33): “कोई व्यक्तिगत राशि” can mean no amounts associated with people. The disclosure is that the releases contain no amounts for individual records, regardless of whether the records identify anyone.  
  Proposed fix: उनमें न कोई पता होता है, न कोई लेनदेन पहचानकर्ता, और न किसी अलग रिकॉर्ड की राशि।
- **F21** (critical, segment 33): “हर UTC दिन, लेनदेन के रूप और डॉलर आकार वर्ग के लिए एक पंक्ति” can be read as one row for each dimension separately. The row represents one combination of all three, with the amount class defined in dollars.  
  Proposed fix: उदाहरण के लिए, <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई बिटकॉइन में कीमत तय करता है?] की दैनिक तालिका में UTC दिन, लेनदेन के स्वरूप और डॉलर में राशि के वर्ग के हर संयोजन के लिए एक पंक्ति है, और उसकी <a href="/data/does-anyone-price-in-bitcoin/v1/README.md">README</a> हर कॉलम का वर्णन करती है।
- **F22** (major, segment 33): “ब्लॉक की सीमाएँ” can mean the limits of an individual block. The English refers to ranges of blocks that let readers reproduce the aggregates.  
  Proposed fix: अपना फुल नोड रखने वाला कोई भी व्यक्ति उन्हीं ब्लॉकों से वही समेकित आँकड़े दोबारा बना सकता है। इसीलिए हम तारीखों के साथ यह भी बताते हैं कि कौन-से ब्लॉक से कौन-से ब्लॉक तक का डेटा इस्तेमाल किया गया है।
- **F23** (major, segment 48): The bracketed title “क्या बताते हैं और क्या नहीं” drops the English distinction between what the records can and cannot tell us.  
  Proposed fix: [बिटकॉइन के अपने रिकॉर्ड हमें क्या बता सकते हैं और क्या नहीं]

## Could not verify

- Segment 26: The English does not explicitly identify the referent of “The article.” The supplied material also does not establish whether “how our methods work” is the linked page's formal title or descriptive link text.
