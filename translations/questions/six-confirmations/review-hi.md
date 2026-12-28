# Translation review: /hi/questions/six-confirmations/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `bdf812e8faae9680f1a3152d4574fd9af7c0162bb5ecd528acdac6e5f87d4bf7`; 11876 tokens in, 3887 out; about $0.03.

## Verdict

Only after the fixes below. The search description changes a key limitation and drops the comparison that defines the finding. The body also needs to make clear what ‘spent’ means and that 2022 to 2025 is the later observation period.

## Findings

- **F1** (critical, segment 2): “नहीं दिखा सकता कि किसी ने इंतज़ार किया” says the blockchain cannot show that someone waited. The English says it cannot determine whether anyone waited or not.  
  Proposed fix: ब्लॉकचेन से यह पता नहीं चलता कि किसी ने इंतज़ार किया या नहीं।
- **F2** (critical, segment 2): “ज़्यादा बिटकॉइन सिक्के खर्च हुए” omits what the count was higher than. The visible English specifies at least the comparison with just before the one-hour mark; segment 8 also specifies just after.  
  Proposed fix: Replace “(छह से सात ब्लॉक) ज़्यादा” with “(छह से सात ब्लॉक), उससे ठीक पहले या ठीक बाद की तुलना में ज़्यादा”, subject to checking the full English description.
- **F3** (major, segment 2): In the standalone description, “बिटकॉइन सिक्के खर्च हुए” leaves both terms unglossed. A reader could take the count to be of whole bitcoins or take spending to mean making payments.  
  Proposed fix: Replace “बिटकॉइन सिक्के खर्च हुए” with “सिक्के (बिटकॉइन के अलग-अलग टुकड़े) खर्च हुए (यानी ब्लॉकचेन पर आगे भेजे गए, ज़रूरी नहीं कि भुगतान के लिए)।”
- **F4** (major, segment 6): “जो खर्च होने का इंतज़ार करता है” makes the coin an actor that waits. The English describes a piece of bitcoin that has not yet been spent.  
  Proposed fix: सिक्का बिटकॉइन का एक अलग टुकड़ा है जो अभी खर्च नहीं हुआ है।
- **F5** (major, segment 6): “खर्च होने” is not glossed at its first use in the body. In ordinary Hindi it can imply payment or expenditure, which is not what the study counts.  
  Proposed fix: After the coin definition, add: “यहाँ ‘खर्च होना’ का मतलब है ब्लॉकचेन पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान के लिए।”
- **F6** (critical, segment 8): “2022 से 2025 तक वह उभार ज़्यादातर फीका पड़ गया” can read as a decline that took place from 2022 through 2025. The English says the bump had already mostly faded by that later observation period.  
  Proposed fix: 2022 से 2025 की अवधि में वह उभार ज़्यादातर फीका पड़ चुका था।
- **F7** (major, segment 12): “हर सेवा अपना इंतज़ार खुद चुनती है” does not clearly say that each service sets the waiting time before it counts a payment as final.  
  Proposed fix: हर सेवा खुद तय करती है कि भुगतान को अंतिम मानने से पहले कितना इंतज़ार किया जाए।

## Could not verify

- Segment 2’s English ends at “than just before o”. The suggested ending “or just after” follows segment 8, but the exact ending of the description could not be verified.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The standalone description needs to make clear what was counted and what faded, and the body needs to identify 2022 to 2025 as the later observation period. The offer copy also needs to distinguish a different selection of data from repartitioning the data, and analysis of blockchain data from work performed on the blockchain.

- **F8** (major, segment 2): On its own, “बिटकॉइन सिक्के खर्च हुए” can read as whole bitcoins being used for purchases. The finding counts separate pieces of bitcoin moved on the blockchain, not payments. “यह ज़्यादातर फीका पड़ गया” also leaves unclear what faded: the higher count around the one-hour mark.  
  Proposed fix: 2015 से 2018 के दौरान, बिटकॉइन के सिक्कों (बिटकॉइन के अलग-अलग टुकड़ों) के आने के लगभग एक घंटे बाद, यानी छह से सात ब्लॉक जुड़ने के बाद, ठीक उससे पहले या ठीक बाद की तुलना में ज़्यादा सिक्के खर्च हुए (यानी चेन पर आगे भेजे गए, ज़रूरी नहीं कि भुगतान के तौर पर)। बाद में यह बढ़त ज़्यादातर मिट गई।
- **F9** (critical, segment 8): “2022 से 2025 तक” can make 2025 sound like the deadline by which the increase faded, rather than identifying 2022 to 2025 as the later period in which the increase had already mostly faded.  
  Proposed fix: 2022 से 2025 की अवधि में सिक्कों की गिनती में दिखी यह बढ़त ज़्यादातर मिट चुकी थी।
- **F10** (major, segment 8): “ज़्यादा सिक्के खर्च हुए” can be read as more coins being used for payments. The count is of coins moved on the blockchain, regardless of whether the moves were payments. “यह सिक्कों को गिनता है” then leaves the subject of the count unclear.  
  Proposed fix: Replace “ज़्यादा सिक्के खर्च हुए” with “ज़्यादा सिक्के खर्च हुए (यानी चेन पर आगे भेजे गए, ज़रूरी नहीं कि भुगतान के तौर पर)” and the final sentence with “इस तुलना में सिक्के गिने गए हैं, लोग नहीं।”
- **F11** (major, segment 13): “डेटा को किसी और तरह बाँटकर” specifies dividing the data differently. A “different cut” can be a different selection of the data without repartitioning it.  
  Proposed fix: क्या आप इसे किसी दूसरी अवधि के लिए या डेटा के किसी दूसरे हिस्से पर परखवाना चाहेंगे?
- **F12** (major, segment 14): “ब्लॉकचेन पर … विश्लेषण करते हैं” can imply that the analytical work is performed on the blockchain itself. The public Bitcoin blockchain is the data source.  
  Proposed fix: हम सार्वजनिक Bitcoin ब्लॉकचेन के डेटा का विश्लेषण करते हैं, हर विश्लेषण में एक ही प्रश्न पर।
- **F13** (major, segment 15): “आकार” reads as physical size and does not tell the reader that the link lists commissioned analyses of different scopes.  
  Proposed fix: <a href="/work-with-us/">विश्लेषण के अलग-अलग दायरे और प्रश्नों के उदाहरण देखें</a>

## Minimal-diff review, 2026-12-28

Segments [2, 8, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The description needs a clear comparison and a plain explanation of what was counted, the body needs to identify 2022–2025 as the later observation period, and the offer needs to preserve the study scope and the requirement for written agreement.

- **F14** (critical, segment 2): “आने के लगभग एक घंटे (छह से सात ब्लॉक) बाद ठीक पहले या बाद से ज़्यादा” leaves it unclear what “ठीक पहले या बाद” refers to. The comparison is with coins spent at times immediately before or after the roughly one-hour mark, not before or after arrival.  
  Proposed fix: Replace “2015 से 2018 में, आने के लगभग एक घंटे (छह से सात ब्लॉक) बाद ठीक पहले या बाद से ज़्यादा” with “2015 से 2018 के दौरान, आने के लगभग एक घंटे (छह से सात ब्लॉक) बाद, उससे ठीक पहले या ठीक बाद की तुलना में, ज़्यादा”.
- **F15** (major, segment 2): In the standalone description, “बिटकॉइन सिक्के खर्च हुए” can be read as whole bitcoins used for payments. The study counted separate pieces of bitcoin that moved on the blockchain, whether or not a payment occurred.  
  Proposed fix: बिटकॉइन के सिक्के (बिटकॉइन के अलग-अलग टुकड़े) खर्च हुए (यानी ब्लॉकचेन पर आगे भेजे गए, ज़रूरी नहीं कि उनसे भुगतान किया गया हो)
- **F16** (major, segment 8): “सिक्के खर्च हुए” can read as a count of coins used for purchases. The body needs the glossary distinction between movement and payment.  
  Proposed fix: सिक्के खर्च हुए (यानी ब्लॉकचेन पर आगे भेजे गए, ज़रूरी नहीं कि उनसे भुगतान किया गया हो)
- **F17** (critical, segment 8): “2022 से 2025 तक” can make 2025 sound like a deadline for the decline. The English identifies 2022–2025 as the later observation period, in which most of the earlier excess was already gone.  
  Proposed fix: 2022 से 2025 की अवधि में उस बढ़त का अधिकांश हिस्सा खत्म हो चुका था।
- **F18** (major, segment 14): “एक प्रश्न को … जाँचता है” reads as testing the question itself, rather than defining the offer as an analysis of one question using one stated method. “पद्धति पर एक छोटा नोट” also replaces the fixed name of the deliverable, “पद्धति नोट”.  
  Proposed fix: केंद्रित विश्लेषण में एक प्रश्न लिया जाता है और उसे परखने के लिए इस्तेमाल की जाने वाली एक पद्धति बताई जाती है। इसके साथ एक छोटा पद्धति नोट, डेटा और कोड दिया जाता है।
- **F19** (major, segment 15): “अंतिम दायरा और शुल्क लिखित में तय किए जाते हैं” says the scope and fee are set in writing but does not make clear that both sides agree to them.  
  Proposed fix: अंतिम दायरे और शुल्क पर लिखित रूप से सहमति होती है।
