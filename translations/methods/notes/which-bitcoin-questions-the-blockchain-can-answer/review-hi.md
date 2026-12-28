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

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 30, 35, 38, 42, 55, 61, 62, 70] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.06.

Only after the fixes below. The translation needs to distinguish movement from payment, preserve what the percentages count, and clarify what the record and the price data can and cannot show.

- **F11** (major, segment 5): “कितना बिटकॉइन चला” can be read as how much bitcoin was in circulation, while “किसने भेजा, क्यों भेजा” narrows the question from movement to sending. The English uses the broader concept of movement throughout.  
  Proposed fix: Bitcoin के सार्वजनिक रिकॉर्ड से पता चलता है कि बिटकॉइन की कितनी मात्रा स्थानांतरित हुई और कितना शुल्क चुकाया गया। इससे यह पता नहीं चलता कि बिटकॉइन किसने, क्यों या किस देश से स्थानांतरित किया, क्योंकि यह जानकारी कभी दर्ज ही नहीं की गई।
- **F12** (major, segment 5): “सिक्कों” here and the forms of “सिक्का” in segments 30 and 35 follow the glossary, but the reviewed context calls the same unit “कॉइन”. Readers could take the two labels to mean different units or read “कॉइन” as a whole bitcoin rather than a separate piece of any size.  
  Proposed fix: Keep the first-use wording “सिक्कों (बिटकॉइन के अलग-अलग टुकड़ों)” here and use “सिक्का / सिक्के / सिक्कों” consistently for that unit throughout the page.
- **F13** (major, segment 6): The first-use gloss “यानी चेन पर आगे भेजा जाता है” does not say that the movement need not be a payment, which is the distinction this example depends on. It also introduces “चेन” without saying that it is Bitcoin’s public record.  
  Proposed fix: Replace the parenthetical with “(यानी Bitcoin की चेन—उसके सार्वजनिक लेनदेन रिकॉर्ड—पर आगे भेजा जाता है; ज़रूरी नहीं कि भुगतान हो)”.
- **F14** (major, segment 30): In “जैसे वह उनका जवाब देता हो”, the nearest referent of “उनका” is “सीमाएँ”, making it sound as if the measure answers the limitations themselves. The point is that an on-chain measure can appear to answer a question that it cannot answer.  
  Proposed fix: इनमें से कुछ सीमाएँ आसानी से नज़र से छूट जाती हैं, क्योंकि चेन से निकला कोई माप देखने में ऐसा लग सकता है मानो उससे ऐसे सवालों का जवाब मिल जाता हो।
- **F15** (major, segment 30): “कभी खर्च न हुए सिक्कों” describes coins that have not been spent so far. The English comparison is to very old coins that are never spent.  
  Proposed fix: खोए हुए सिक्के गिनती में बने रहते हैं और ठीक उन बहुत पुराने सिक्कों जैसे दिखते हैं जो कभी खर्च नहीं होते। चेन से उन्हें अलग पहचानने का कोई तरीका नहीं है।
- **F16** (major, segment 35): “हर तिमाही की शुरुआत में … पूरी चेन दोबारा बनाई” can place the reconstruction at the start of every quarter, rather than identifying which coins existed at each quarter’s start. “चेन दोबारा बनाई” can also sound as if the researchers built a new blockchain.  
  Proposed fix: ऊपर के छोटे सिक्कों वाले अध्ययन ने 1% के नमूने से खोजबीन की, फिर रिकॉर्ड से पूरी चेन का पुनर्निर्माण किया ताकि हर तिमाही की शुरुआत में मौजूद 1,000 sats (एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है) या उससे अधिक की राशि वाले हर सिक्के को मापा जा सके।
- **F17** (major, segment 35): In the cited title, “bitcoin में आँका जाता है” can mean that a value is estimated or converted into bitcoin. The question is whether prices are set in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या हर चीज़ की कीमत डॉलर में तय होती है?]
- **F18** (major, segment 35): “राशि के आकार के साथ बदलने वाले, bitcoin में राउंड राशियों के परीक्षण” obscures what scales with the amount. It is the test that changes with the size of the amount, not the round amounts themselves.  
  Proposed fix: बिटकॉइन में राउंड राशियों की ऐसी जाँच के लिए, जिसका पैमाना राशि के आकार के साथ बदलता है, ऐसा डेटा चाहिए जो अध्ययन के लिए निकाले गए डेटा में नहीं है। इसलिए बाद में किए जाने वाले किसी स्कैन तक सवाल के उस हिस्से की जाँच बाकी है।
- **F19** (major, segment 38): “शांत-दिन वाली जाँच” does not say what was calm and could be read as a check on days with little Bitcoin activity. The daily highs and lows are used to check for low price volatility.  
  Proposed fix: और कीमत में कम उतार-चढ़ाव वाले दिनों की जाँच के लिए वह किसी एक्सचेंज से हर दिन का उच्चतम और निम्नतम भाव लेता है।
- **F20** (major, segment 42): In the cited title, “bitcoin में आँका जाता है” suggests valuing something in bitcoin, not setting its price in bitcoin.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या हर चीज़ की कीमत डॉलर में तय होती है?]
- **F21** (major, segment 42): “मापने का औज़ार बहुत मोटा” reads as physical thickness rather than insufficient precision. “भुगतान छूट सकता है” can then sound as if the payment is missing from the record, rather than that the method misses its round dollar amount.  
  Proposed fix: Use “कभी-कभी जवाब डेटा में होता है, लेकिन जाँच का तरीका उतना सटीक नहीं होता।” After the cited title, use “हर आउटपुट को उस दिन के समापन भाव से जोड़ता है। इसलिए दिन के भीतर कीमत में बड़ा उतार-चढ़ाव हो, तो जाँच यह पहचानने से चूक सकती है कि भुगतान की राशि डॉलर में राउंड संख्या के तौर पर टाइप की गई थी।”
- **F22** (critical, segment 42): “छोटे आउटपुट का 5.5%” can be read as a percentage of output value rather than a percentage of the number of small outputs. “संयोग घटाने के बाद” also leaves unclear that the adjustment subtracts the share expected to be round by chance. The days are grouped by price volatility, not by activity.  
  Proposed fix: 2025 में कीमत के सबसे कम उतार-चढ़ाव वाले दिनों में, छोटे आउटपुटों में से 5.5% की राशि डॉलर में राउंड थी (संयोग से राउंड होने की अपेक्षित हिस्सेदारी घटाने के बाद); कीमत के सबसे अधिक उतार-चढ़ाव वाले दिनों में यह हिस्सा 1.2% था।
- **F23** (critical, segment 42): “bitcoin में राउंड हिस्सा भी बढ़ा” does not identify the share that rose. The English refers to the share of outputs whose amounts were round in bitcoin, not to a portion of a bitcoin amount.  
  Proposed fix: इस अंतर का एक हिस्सा राउंड डॉलर राशियों की पहचान न हो पाने से जुड़ा था और एक हिस्सा गतिविधि में फ़र्क से, क्योंकि कीमत में अधिक उतार-चढ़ाव वाले दिनों में उन आउटपुटों का अनुपात भी बढ़ा जिनकी राशि बिटकॉइन में राउंड थी।
- **F24** (major, segment 42): “हर घंटे या हर ब्लॉक के भाव अलग कर सकते हैं” omits what could be separated and can be read as saying that the prices themselves can be separated. The English says that finer price data could separate the two effects.  
  Proposed fix: दैनिक भावों से इन दोनों के असर को पूरी तरह अलग नहीं किया जा सकता। अगर हर घंटे या हर ब्लॉक के भाव उपलब्ध हों, तो दोनों के असर को पूरी तरह अलग किया जा सकता है।
