# Translation review: /hi/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `eb825dd692ee3d7d022e3781863b573f5055e6e5e2803f6a5999843549f8cd3e`; 10524 tokens in, 5862 out; about $0.04.

## Verdict

Only after the fixes below. The translation obscures parts of the method and its limitations, including what the quarterly measurements refer to and what finer-grained prices might make possible.

## Findings

- **F1** (major, segment 2): “अध्ययन से पहले हमारा उपयोग” does not say how we use the map and omits that we use it before designing the study. “किसी भी ऑन-चेन दावे पर इसका प्रयोग” likewise names the application without saying that the note explains how to apply the map.  
  Proposed fix: चार प्रकार की सीमाओं की एक रूपरेखा: Bitcoin के सार्वजनिक रिकॉर्ड से किन सवालों के जवाब मिल सकते हैं और किनके नहीं, अध्ययन की रूपरेखा बनाने से पहले हम इन सीमाओं का कैसे इस्तेमाल करते हैं, और किसी भी ऑन-चेन दावे को इनके आधार पर कैसे परखें।
- **F2** (major, segment 27): “क्या हाथ बदला” is a literal rendering of “what changed hands” that obscures the point: the record does not identify what passed from one party to another.  
  Proposed fix: वह यह दर्ज नहीं करता कि उसे किसने भेजा, क्यों भेजा, कहाँ से भेजा, या एक पक्ष से दूसरे पक्ष को क्या दिया गया।
- **F3** (major, segment 28): “उनका जवाब” appears to refer to the limits themselves. The point is that an on-chain measure can look as though it answers a question to which one of those limits applies.  
  Proposed fix: इनमें से कुछ सीमाएँ आसानी से नज़र से छूट जाती हैं, क्योंकि चेन पर आधारित कोई माप देखने में ऐसा लग सकता है मानो वह उन सवालों का जवाब देता हो जिन पर ये सीमाएँ लागू होती हैं।
- **F4** (major, segment 29): “सार्वजनिक कंपनी” can be read as a government-owned company. The example is about a public company in the share-ownership sense.  
  Proposed fix: उदाहरण के लिए, जिस कंपनी के शेयर आम जनता के लिए उपलब्ध हों, उसके अपने खुलासों से हमें पता चल सकता है कि उसके पास क्या है।
- **F5** (critical, segment 32): “अंतर इतना अस्थिर (noisy) है” can suggest that the gap itself fluctuates. The limitation is that the difference estimated from two separate samples contains too much sampling noise to be reliable.  
  Proposed fix: क्योंकि बनाए गए कॉइन और खर्च हुए कॉइन के नमूने अलग-अलग लिए जाते हैं, इसलिए इन दोनों की संख्याओं के अंतर का अनुमान नमूना-जनित उतार-चढ़ाव से इतना प्रभावित होता है कि उस पर भरोसा नहीं किया जा सकता।
- **F6** (critical, segment 33): In “हर तिमाही की शुरुआत में 1,000 sats या उससे ज़्यादा के हर मौजूदा कॉइन को मापने,” the quarter start can be read as when the researchers measured. It is the date of the reconstructed stock: which qualifying coins existed at the start of each quarter.  
  Proposed fix: उस अध्ययन ने 1% के नमूने से खोजबीन की, फिर पूरी चेन का पुनर्निर्माण किया, ताकि हर तिमाही की शुरुआत में मौजूद 1,000 sats या उससे ज़्यादा राशि वाले हर कॉइन को मापा जा सके।
- **F7** (critical, segment 40): “उपलब्ध हों तो ऐसा किया जा सकता है” reads as saying that hourly or per-block prices would be sufficient to separate the two effects. The English says that those prices could make full separation possible, not that they necessarily would.  
  Proposed fix: दैनिक कीमतों से दोनों को पूरी तरह अलग नहीं किया जा सकता; हर घंटे या हर ब्लॉक की कीमतों से शायद दोनों को पूरी तरह अलग किया जा सके।
- **F8** (major, segment 42): “दिखाई गई, या सिर्फ़ आशंका” leaves the contrast incomplete: it does not clearly distinguish a limit that has been demonstrated from one whose existence is only suspected.  
  Proposed fix: सीमा स्थापित हुई है या सिर्फ़ उसके होने का अंदेशा है?
- **F9** (major, segment 43): “किसी सीमा के बारे में तर्क दिया जा सकता है” means that an argument can be made about a limit. The contrast is between arguing that a limit exists and demonstrating that it exists.  
  Proposed fix: किसी सीमा के होने के पक्ष में तर्क दिया जा सकता है या उसके होने को प्रदर्शित किया जा सकता है।
- **F10** (major, segment 43): “इसका एक चालू आंतरिक रिकॉर्ड” does not clearly convey a record that is continually updated, and the preceding list can be read as recording only each limit’s type and status, not the limit itself.  
  Proposed fix: हम एक आंतरिक रिकॉर्ड रखते हैं और उसे अद्यतन करते रहते हैं। उसमें हम हर उस सीमा को दर्ज करते हैं जो हमारे सामने आती है, साथ ही उसका प्रकार और यह भी कि उसे प्रदर्शित किया गया है या सिर्फ़ उसके होने का अंदेशा है। कोई भी नया अध्ययन डिज़ाइन करने से पहले हम यह रिकॉर्ड पढ़ते हैं।

## Could not verify

Nothing listed.
