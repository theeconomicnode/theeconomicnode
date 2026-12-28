# Translation review: /hi/questions/amounts-round-currency/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `51b7723299b5ac36b4715791888ba0c3927a69f17f5c636e7e71631398721c52`; 11869 tokens in, 4643 out; about $0.04.

## Verdict

Only after the fixes below and verification of the missing end of the English description. The Hindi description obscures what was counted and what it was compared with, and the definition of a coin needs to distinguish movement on the blockchain from payment.

## Findings

- **F1** (critical, segment 2): “आसपास की राशियों से हर 100 में लगभग 2.7 ज़्यादा गोल डॉलर थीं” makes dollars sound like the things counted and does not clearly state the benchmark. The finding is about 2.7 more amounts per 100 matching round dollar figures than would be expected from nearby amounts.  
  Proposed fix: Replace the first sentence with: “2020 से नवंबर 2026 तक, 10,000 डॉलर से कम की हर 100 राशियों में, डॉलर में गोल संख्याओं के बराबर वाली राशियाँ आसपास की राशियों के आधार पर अपेक्षित संख्या से लगभग 2.7 अधिक थीं।”
- **F2** (major, segment 6): “जो खर्च होने का इंतज़ार करता है” makes the coin the doer of the waiting and leaves “खर्च” open to its everyday meaning of making a purchase. The first use must explain that it means movement on the blockchain, not necessarily payment.  
  Proposed fix: सिक्का बिटकॉइन का एक अलग टुकड़ा है, जो अभी खर्च नहीं हुआ है (यहाँ ‘खर्च होना’ यानी ब्लॉकचेन पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो)।
- **F3** (major, segment 8): “ठीक ऊपर और नीचे की राशियों के हिसाब से अपेक्षा से” leaves the benchmark hard to parse, and “यह बहुत कम था” can be read as referring to the overall frequency rather than the excess over that benchmark.  
  Proposed fix: 2020 से नवंबर 2026 तक, 10,000 डॉलर से कम की हर 100 बिटकॉइन राशियों में, 50 डॉलर जैसी गोल संख्याओं के बराबर वाली राशियाँ ठीक ऊपर और नीचे की राशियों के आधार पर अपेक्षित संख्या से लगभग 2.7 अधिक थीं। यूरो, येन, पाउंड और युआन के लिए यह अंतर बहुत कम था।
- **F4** (major, segment 10): “वॉलेटों के बीच की हरकतें” suggests actions or antics rather than amounts moved between wallets. The point is that the measured amounts include transfers between wallets belonging to the same person.  
  Proposed fix: इनमें चेंज और किसी के अपने ही वॉलेटों के बीच भेजी गई राशियाँ शामिल हैं।
- **F5** (critical, segment 13): The bracketed Hindi title drops “like $50?”. The digits are present in the unchanged English link text, but the translated title omits the example.  
  Proposed fix: Replace the bracketed title with “[क्या Bitcoin की राशियाँ 50 डॉलर जैसी गोल संख्याओं के बराबर होती हैं?]” and leave the linked English title unchanged.

## Could not verify

- Segment 2: The supplied English stops at “Far less for eu”. The full currency list in the Hindi description cannot be verified against that description’s English source, although the same list appears in segment 8.

## Minimal-diff review, 2026-12-28

Segments [2, 8, 10, 13, 14, 15] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Hindi should make the comparison behind the main result clear and preserve the meaning of the data and service descriptions.

- **F6** (major, segment 2): “गोल डॉलर की थीं” does not clearly say that the amounts matched round figures in dollars, and “आसपास की राशियों से जितना मिलता” leaves unclear that the nearby amounts were used to estimate an expected count.  
  Proposed fix: 2020 से नवंबर 2026 तक, 10,000 डॉलर से कम की हर 100 राशियों में डॉलर के गोल आँकड़ों से मेल खाने वाली राशियाँ, आसपास की राशियों के आधार पर अपेक्षित संख्या से लगभग 2.7 ज़्यादा थीं।
- **F7** (major, segment 8): “ठीक ऊपर और नीचे की राशियों के हिसाब से अपेक्षा से” obscures what was compared: the observed count of round dollar amounts versus the count expected from amounts just above and below those figures.  
  Proposed fix: 2020 से नवंबर 2026 तक, 10,000 डॉलर से कम की Bitcoin राशियों में, हर 100 में 50 डॉलर जैसे गोल आँकड़ों से मेल खाने वाली राशियाँ, उनसे ठीक ऊपर और नीचे की राशियों के आधार पर अपेक्षित संख्या से लगभग 2.7 ज़्यादा थीं। यूरो, येन, पाउंड और युआन के लिए यह बढ़त कहीं कम थी।
- **F8** (major, segment 10): “चेंज” on its own can be read as loose change rather than the amount returned to the sender in a Bitcoin transaction. That distinction matters here because the text explains why the amounts counted are not necessarily purchases.  
  Proposed fix: इनमें चेंज (लेनदेन में भेजने वाले को वापस मिली राशि) और किसी के अपने ही वॉलेटों के बीच भेजी गई राशियाँ शामिल हैं।
- **F9** (major, segment 13): “डेटा को किसी और तरह बाँटकर” implies that the data would be partitioned differently. “A different cut of the data” can mean choosing a different subset without partitioning the full dataset.  
  Proposed fix: क्या आप चाहेंगे कि यही जाँच किसी दूसरी अवधि के लिए या डेटा के किसी अलग हिस्से पर की जाए?
- **F10** (major, segment 14): “ब्लॉकचेन पर … विश्लेषण करते हैं” can suggest that the analyses are carried out on the blockchain itself, rather than using its public records.  
  Proposed fix: हम सार्वजनिक Bitcoin ब्लॉकचेन के डेटा का विश्लेषण करते हैं। हर विश्लेषण एक सवाल पर केंद्रित होता है। केंद्रित विश्लेषण में एक सवाल और एक बताई गई पद्धति होती है। इसके साथ एक छोटा पद्धति नोट, डेटा और कोड दिया जाता है।
- **F11** (major, segment 15): “लिखित में तय किए जाते हैं” says that the scope and fee are set down in writing but does not clearly say that both sides agree to them.  
  Proposed fix: अंतिम दायरे और शुल्क पर लिखित सहमति होती है।
- **F12** (major, segment 15): “आकार और उदाहरण प्रश्न” reads as literal sizes rather than the available scopes of commissioned work and examples of questions.  
  Proposed fix: <a href="/work-with-us/">काम के दायरे के विकल्प और सवालों के उदाहरण देखें</a>
