# Translation review: /hi/methods/notes/which-bitcoin-questions-the-blockchain-can-answer/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8bff97683963054021c70451a0b42e545234af2a09867d6028ae60f24dcfa729`; 10343 tokens in, 7412 out; about $0.05.

## Verdict

Only after the fixes below. The Hindi omits when the four-way framework is used, obscures several evidentiary and measurement limits, and makes a possible improvement from finer-grained prices sound established.

## Findings

- **F1** (major, segment 2): “हमारा उपयोग” does not say how the authors use the framework or that they use it before designing a study. “इसे लगाने” also leaves the application unclear.  
  Proposed fix: Bitcoin के सार्वजनिक रिकॉर्ड से किन सवालों के जवाब मिल सकते हैं और किनके नहीं, इसकी चार श्रेणियाँ; अध्ययन की रूपरेखा बनाने से पहले हम इनका उपयोग कैसे करते हैं, और किसी भी ऑन-चेन दावे को इनके आधार पर कैसे परखें।
- **F2** (major, segment 5): “कुछ सवाल सिर्फ़ ऐसे दिखते हैं” leaves out what those questions appear to be: answerable from the public record.  
  Proposed fix: कुछ दूसरे सवालों के बारे में बस ऐसा लगता है कि उनका जवाब भी इस रिकॉर्ड से मिल सकता है।
- **F3** (major, segment 5): In “चार तरह की सीमाओं में से एक में रखते हैं, जिसे हम अवलोकनीयता की सीमा कहते हैं,” “जिसे” can make the observability boundary sound like one category rather than the boundary described by all four. “परख सकें” also loses the instruction to classify claims in the same way.  
  Proposed fix: अध्ययन की रूपरेखा बनाने से पहले हम देखते हैं कि उसके सवाल पर चार तरह की सीमाओं में से कौन-सी लागू होती है। ये चारों मिलकर उस सीमा को बताती हैं जिसे हम अवलोकनीयता की सीमा कहते हैं। यह नोट हमारे प्रकाशित अध्ययनों के उदाहरणों के साथ चारों प्रकार समझाता है, ताकि आप किसी भी दावे को इसी तरह वर्गीकृत कर सकें।
- **F4** (major, segment 15): “स्वतंत्र समर्थन” can mean independent endorsement. The English requires independent evidence for the link to the particular on-chain activity.  
  Proposed fix: बाहरी स्रोत अतिरिक्त साक्ष्य दे सकते हैं, लेकिन उसे किसी खास ऑन-चेन गतिविधि से जोड़ने के लिए उस संबंध के समर्थन में स्वतंत्र साक्ष्य चाहिए। ऐसा संबंध स्थापित करना संभव न भी हो।
- **F5** (major, segment 25): “ऐसे अंतर हैं जो भर सकते हैं” reads as differences that can fill something, not gaps that can be closed. “एक-दूसरे को बाहर नहीं करतीं” obscures that several limits can apply to the same question.  
  Proposed fix: पहली तरह की सीमा चेन के डेटा से पार नहीं की जा सकती। बाकी तीन तरह की कमियाँ दूर की जा सकती हैं। एक ही सवाल पर इनमें से कई सीमाएँ एक साथ लागू हो सकती हैं, जैसा कि अंत के उदाहरण दिखाते हैं।
- **F6** (major, segment 27): “क्या हाथ बदला” does not naturally convey what passed from one party to another. “कॉइन क्यों हिला” reads as physical movement rather than a transfer.  
  Proposed fix: वह यह दर्ज नहीं करता कि लेनदेन किसने भेजा, क्यों भेजा, कहाँ से भेजा, या कौन-सी चीज़ एक पक्ष से दूसरे पक्ष के पास गई। इसलिए लोगों, देशों और इरादों के बारे में सवाल रिकॉर्ड से बाहर हैं। कितने लोग Bitcoin इस्तेमाल करते हैं, कोई भुगतान किस देश से आया और कोई कॉइन क्यों स्थानांतरित हुआ, ये सब इसी तरह के सवाल हैं।
- **F7** (major, segment 29): “स्वतंत्र समर्थन” does not clearly require independent evidence for linking the outside evidence to particular on-chain activity.  
  Proposed fix: लेकिन ऐसे सबूत को चेन की किसी खास गतिविधि से जोड़ने के लिए उस संबंध के समर्थन में स्वतंत्र साक्ष्य चाहिए। ऐसा संबंध स्थापित करना संभव न भी हो, और निजी व्यक्तियों या निजी कंपनियों के मामले में ऐसा कभी नहीं किया जाता।
- **F8** (critical, segment 30): “उसके आसपास से कभी अनुमान नहीं लगाते” does not clearly state the methodological restriction: the authors never use estimates to get around the limit.  
  Proposed fix: हम क्या करते हैं: अध्ययन के "यह क्या नहीं दिखाता" खंड में सीमा बताते हैं और अनुमान लगाकर उस सीमा को कभी दरकिनार नहीं करते।
- **F9** (critical, segment 32): “दोनों के बीच का अंतर इतना शोर वाला है” obscures the statistical limitation: separate sampling makes the estimated difference too uncertain to trust.  
  Proposed fix: क्योंकि बनाए गए और खर्च किए गए कॉइन के नमूने अलग-अलग लिए जाते हैं, और नमूना लेने से होने वाले उतार-चढ़ाव का दोनों के बीच के अंतर पर इतना असर पड़ता है कि उस पर भरोसा नहीं किया जा सकता।
- **F10** (major, segment 33): “राशि के आकार के साथ बदलने वाले गोल बिटकॉइन राशियों के एक परीक्षण” does not clearly attach scaling to the test rather than to the amounts. “गोल” reads literally rather than as numerical roundness.  
  Proposed fix: बिटकॉइन में राउंड राशियों की ऐसी जाँच के लिए, जो राशि के आकार के अनुसार बदलती है, ऐसा डेटा चाहिए जो अध्ययन के लिए निकाले गए डेटा में नहीं है। इसलिए बाद में चेन को फिर से स्कैन करने तक सवाल के उस हिस्से की जाँच नहीं हुई है।
- **F11** (major, segment 34): “मौजूदा डेटा को खींचने” can mean extracting the existing data, rather than using it to support more than it can. “किसी सवाल को ज़्यादा चाहिए” does not specify that more data is needed.  
  Proposed fix: हम क्या करते हैं: बताते हैं कि नतीजा निकाले गए डेटा के किस हिस्से पर आधारित है। जब किसी सवाल के लिए और डेटा चाहिए, तो मौजूदा डेटा से ऐसा जवाब निकालने की कोशिश नहीं करते जिसका वह समर्थन नहीं करता; इसके बजाय स्कैन की योजना बनाते हैं।
- **F12** (major, segment 36): “राशियाँ डॉलर में गोल हैं” does not clearly convey numerical roundness. “शांत-दिन की जाँच” does not make clear that calm refers to low price volatility.  
  Proposed fix: वह अध्ययन पूछता है कि क्या डॉलर में व्यक्त करने पर राशियाँ राउंड होती हैं। इसके लिए वह किसी बाहरी स्रोत के दैनिक क्लोजिंग भाव से हर आउटपुट का मूल्य निकालता है। कम उतार-चढ़ाव वाले दिनों की जाँच के लिए वह किसी एक्सचेंज से हर दिन का सबसे ऊँचा और सबसे कम भाव लेता है।
- **F13** (major, segment 38): “दावे को ... डेटासेट के रूप में चिह्नित” makes the claim itself sound like a dataset. The bold terms are labels applied to claims, not descriptions of what the claims are.  
  Proposed fix: और उस डेटा पर आधारित हर दावे पर <b>बाहरी डेटासेट</b> का लेबल लगाते हैं। इसके साथ दो अन्य लेबल हैं: <b>नोड डेटा</b> और <b>प्रॉक्सी</b> (व्यवहार का अनुमान लगाने के लिए एक अप्रत्यक्ष माप)।
- **F14** (major, segment 40): “मापने का औज़ार बहुत मोटा है” describes physical thickness rather than insufficient measurement precision. “गोल डॉलर राशि” does not clearly describe a payment amount entered as a round number in dollars.  
  Proposed fix: कभी-कभी जवाब डेटा में होता है, लेकिन मापने का तरीका पर्याप्त बारीक नहीं होता। <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई बिटकॉइन में कीमत तय करता है?] हर आउटपुट को उस दिन के क्लोजिंग भाव से मिलाता है। इसलिए अगर दिन के दौरान भाव में बड़ा बदलाव हो, तो जिस भुगतान की राशि डॉलर में राउंड संख्या के रूप में टाइप की गई थी, वह पहचान में आने से रह सकता है।
- **F15** (critical, segment 40): “संयोग घटाने के बाद” does not specify what was subtracted, and “बिटकॉइन-गोल हिस्सा” obscures the measured share used as evidence of different activity.  
  Proposed fix: 2025 में सबसे कम उतार-चढ़ाव वाले दिनों में छोटे आउटपुट में डॉलर में राउंड राशि वाले आउटपुट का अनुपात 5.5% था (संयोग से राउंड दिखने वाले आउटपुट का अपेक्षित अनुपात घटाने के बाद); सबसे ज़्यादा उतार-चढ़ाव वाले दिनों में यह 1.2% था। इस अंतर का एक हिस्सा पहचान में हुई चूक से आता है और दूसरा गतिविधि में अंतर से, क्योंकि ज़्यादा उतार-चढ़ाव वाले दिनों में बिटकॉइन में राउंड राशि वाले आउटपुट का अनुपात भी बढ़ा।
- **F16** (critical, segment 40): “हर घंटे या हर ब्लॉक की कीमतों से किया जा सकता है” presents full separation as achievable. The English “could” leaves it as a possibility.  
  Proposed fix: दैनिक कीमतों से दोनों को पूरी तरह अलग नहीं किया जा सकता। अगर हर घंटे या हर ब्लॉक की कीमतें उपलब्ध हों, तो शायद दोनों को पूरी तरह अलग किया जा सके।
- **F17** (critical, segment 41): “बेहतर माप से क्या तय होगा” says the authors identify what better measurement would settle. The English says they specify what better measurement would settle the open question.  
  Proposed fix: बताते हैं कि इस सवाल को सुलझाने के लिए किस तरह के बेहतर माप की ज़रूरत होगी
- **F18** (major, segment 42): “सिर्फ़ संदिग्ध” can mean that the limit is dubious. The contrast is between a demonstrated limit and one whose existence is only suspected.  
  Proposed fix: सीमा दिखाई गई है या सिर्फ़ उसकी आशंका है
- **F19** (critical, segment 43): “संदिग्ध सीमा” can make the limit sound untrustworthy instead of not yet demonstrated. The broken sentence beginning “हम जो भी सीमा मिलती है” also obscures what is recorded for each limit.  
  Proposed fix: किसी सीमा के होने के पक्ष में तर्क दिया जा सकता है, या उसे प्रदर्शित किया जा सकता है। हम दोनों में फ़र्क रखते हैं। कुछ सीमाएँ डेटा से दिखाई जाती हैं, जैसे मापने का तरीका ऐसे कृत्रिम डेटा पर आज़माकर जिसका सही जवाब मालूम है, या किसी नमूने की पूरी चेन से तुलना करके। दूसरी सीमाओं के होने की सिर्फ़ आशंका होती है, जो इस बात पर आधारित है कि डेटा कैसे बनता है। ऐसी आशंका किसी माप पर भरोसा करने से पहले उसकी जाँच करने की वजह है, सवाल छोड़ने की वजह नहीं। जो भी सीमा हमें मिलती है, उसे हम अपने आंतरिक रिकॉर्ड में दर्ज करते हैं और साथ में लिखते हैं कि वह किस प्रकार की है और उसे प्रदर्शित किया गया है या सिर्फ़ उसके होने की आशंका है। हम इस रिकॉर्ड को लगातार अद्यतन करते हैं और हर नए अध्ययन की रूपरेखा बनाने से पहले उसे पढ़ते हैं।
- **F20** (critical, segment 46): “किसी ने उसे कितने समय तक रखा” loses the final sentence's specific reference to ownership. “हिल सकता है” also obscures that the example is a transfer between wallets belonging to the same person.  
  Proposed fix: पुराना कॉइन बिना किसी बिक्री के एक ही व्यक्ति के अपने वॉलेटों के बीच स्थानांतरित हो सकता है, और उसकी उम्र से यह पता नहीं चलता कि कोई व्यक्ति कितने समय तक उसका मालिक रहा।
- **F21** (major, segment 47): “स्वतंत्र समर्थन” can mean endorsement rather than independent evidence that ties the outside sources to particular chain records.  
  Proposed fix: लेकिन उन्हें चेन के किसी खास रिकॉर्ड से जोड़ने के लिए उस संबंध के समर्थन में स्वतंत्र साक्ष्य चाहिए, और ऐसा संबंध स्थापित करना अक्सर संभव नहीं होता।
- **F22** (major, segment 48): “ज़्यादा भुगतान” can mean paying more than someone else, not paying more than necessary. “घबराहट इरादा है” equates an emotion with an intention instead of classifying the panic claim as an inference about intent.  
  Proposed fix: <b>"उपयोगकर्ता घबरा गए और अगले ब्लॉक में जगह पाने के लिए ज़रूरत से ज़्यादा भुगतान कर दिया।"</b> चुकाया गया शुल्क चेन पर है। उससे पहले लगाई गई शुल्क की बोलियों का अध्ययन करने के लिए संग्रहीत mempool डेटा चाहिए (तीसरी तरह की सीमा), और घबराहट की बात उपयोगकर्ताओं के इरादे से जुड़ा दावा है (पहली तरह की सीमा)।
- **F23** (major, segment 49): “डॉलर में गोल आउटपुट” does not clearly say that it is the output's amount, when expressed in dollars, that is numerically round.  
  Proposed fix: बाहरी कीमतों की मदद से मापा जा सकता है कि किन आउटपुट की राशि डॉलर में राउंड है (तीसरी तरह की सीमा)
- **F24** (major, segment 52): “जिन पर हम डेटा चलाते हैं” can make it sound as though data itself is executed. The excluded topic is the systems on which the authors process the data.  
  Proposed fix: और यह उन प्रणालियों का वर्णन नहीं करता जिन पर हम डेटा प्रोसेस करते हैं।

## Could not verify

Nothing listed.
