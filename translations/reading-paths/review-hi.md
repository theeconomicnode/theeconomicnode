# Translation review: /hi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-21; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `cd38d21bb490084c3e6437892f55193f75a78275f9331699e67647b1d49a5922`; 16522 tokens in, 7175 out; about $0.05.

## Verdict

Only after the fixes below. The Hindi needs to distinguish how often bitcoin moves from how much is spent, distinguish prices from valuations, and clarify several phrases that obscure what the studies measured or tested.

## Findings

- **F1** (major, segment 9): The standalone question leaves “माइनर” unexplained. A Hindi reader unfamiliar with Bitcoin may not know who is meant or may read it as the English word “minor.”  
  Proposed fix: <a href="#miners">क्या Bitcoin पर लेनदेन के नए ब्लॉक बनाने वाले माइनर उसके नियमों का चालाकी से फ़ायदा उठा सकते हैं?</a>
- **F2** (major, segment 16): “रास्ता कैसे पढ़ें” reads literally as instructions for reading a route, and “हर अध्ययन अपने आप में पूरा है” can imply that each study is complete in scope rather than independent of the suggested sequence.  
  Proposed fix: <b>सुझाए गए पठन-क्रम का इस्तेमाल कैसे करें।</b> ये क्रमांक बस पढ़ने का क्रम सुझाते हैं; ये सिद्ध चरणों की कोई कड़ी नहीं हैं। हर अध्ययन को बाकी अध्ययनों से अलग पढ़ा जा सकता है।
- **F3** (major, segment 20): “क्या कुछ bitcoin में आँका जाता है” asks whether something is valued or appraised in bitcoin, not whether its price is set in bitcoin.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या हर चीज़ की कीमत डॉलर में तय होती है?]
- **F4** (major, segment 21): “बिटकॉइन की मुख्य गोल इकाइयों में गोल संख्याएँ” makes the units themselves sound round and obscures the comparison: the same recorded amounts are checked for roundness in dollars and in bitcoin units.  
  Proposed fix: Bitcoin के नेटवर्क पर दर्ज छोटी राशियाँ अब बिटकॉइन की मुख्य इकाइयों में राउंड फ़िगर होने की तुलना में डॉलर में ज़्यादा बार राउंड फ़िगर होती हैं। इसकी मुख्य वजह यह है कि बिटकॉइन में राउंड फ़िगर वाली राशियाँ पहले के मुकाबले बहुत कम हो गई हैं।
- **F5** (major, segment 24): “बड़े सिक्के ज़्यादा तेज़ी से चलते हैं” suggests physical movement or quicker transfers. The study summary in segment 25 makes clear that the title is about how often the bitcoin moves.  
  Proposed fix: [Bitcoin के नेटवर्क पर बड़े सिक्कों में मौजूद बिटकॉइन ज़्यादा बार आगे भेजा जाता है, लेकिन यह अंतर घटा है]
- **F6** (major, segment 25): “चेन पर आगे भेजा जाना” uses the unexplained loanword “चेन” in the very gloss that should tell a new reader what “खर्च होना” means. This is the first use of “चेन” on the page.  
  Proposed fix: (खर्च होना यानी चेन पर—Bitcoin के लेनदेन के सार्वजनिक बहीखाते में—आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हो)
- **F7** (critical, segment 29): “कुल मिलाकर बिटकॉइन कम खर्च होता है” can mean that a smaller amount is spent. The English contrasts spending frequency for small coins with spending frequency for bitcoin overall.  
  Proposed fix: Bitcoin के नेटवर्क पर छोटे सिक्के अब पहले के दौर में उसी उम्र के सिक्कों की तुलना में ज़्यादा बार खर्च होते हैं, जबकि कुल बिटकॉइन कम बार खर्च होता है। कुल बिटकॉइन के कम बार खर्च होने को सिक्कों की ज़्यादा उम्र से किस हद तक समझाया जा सकता है, यह तय नहीं है।
- **F8** (major, segment 34): “क्या कुछ bitcoin में आँका जाता है” asks whether something is valued or appraised in bitcoin, not whether its price is set in bitcoin.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या हर चीज़ की कीमत डॉलर में तय होती है?]
- **F9** (major, segment 45): “शुल्क बाज़ार का सस्ता छोर सबसे ज़्यादा चढ़ा” is a literal calque that obscures what rose: fee rates rose most at the low end of the fee market.  
  Proposed fix: 2016 से 2024 तक, जिन अवधियों में Bitcoin में रोज़ कम ब्लॉक बने, उनमें शुल्क दरें ज़्यादा थीं। सबसे कम शुल्क वाले लेनदेन की दरों में सबसे ज़्यादा बढ़ोतरी हुई।
- **F10** (major, segment 49): “हर खर्च पर शुल्क देना पड़ता है” sounds like a fee on each purchase or expense. Here a spend means moving a bitcoin coin, whether or not it is a payment.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह दिखाता है कि बिटकॉइन के छोटे सिक्के कितनी बार खर्च होते हैं। सिक्का जब भी चेन पर आगे भेजा जाता है, शुल्क लगता है, लेकिन यह अध्ययन शुल्क नहीं मापता।
- **F11** (major, segment 52): The question leaves “माइनर” unexplained. Use the same plain-language wording as in the navigation link so the question also makes sense on its own.  
  Proposed fix: क्या Bitcoin पर लेनदेन के नए ब्लॉक बनाने वाले माइनर उसके नियमों का चालाकी से फ़ायदा उठा सकते हैं?
- **F12** (major, segment 53): “उन्हें मोड़ने” and “उन्हें मोड़ते हैं” are literal calques. They obscure the question of whether miners act against the intent of the rules when the rules themselves reward that behavior.  
  Proposed fix: Bitcoin के नियम अज्ञात, एक-दूसरे से होड़ करने वाले माइनरों से अपेक्षा करते हैं कि वे नियमों का पालन करें। जब नियमों की भावना के ख़िलाफ़ जाने पर उन्हीं नियमों के तहत फ़ायदा मिलता है, तो क्या माइनर ऐसा करते हैं?
- **F13** (major, segment 54): “Bitcoin के नियमों से छल” can mean using the rules to deceive someone else. The headline asks whether anyone is getting around the rules to earn more.  
  Proposed fix: [क्या कोई ज़्यादा कमाने के लिए Bitcoin के नियमों को चकमा दे रहा है? हमने जाँच की]
- **F14** (major, segment 56): “दो हफ़्ते की कठिनाई रीसेट” does not clearly say what the two weeks refer to: the interval between adjustments to mining difficulty, not how long the adjustment takes.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह परखता है कि क्या माइनरों ने हर दो हफ़्ते में माइनिंग की कठिनाई फिर से तय करने की प्रक्रिया को अपने पक्ष में करने के लिए मिलकर काम किया।
- **F15** (major, segment 59): “ब्लॉक के समय को उपयोगकर्ता की तरफ़ से देखता है” can read as examining an individual block’s timestamp on the user's behalf. The English is about the pace of block arrivals from the user's perspective.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह उपयोगकर्ताओं के नज़रिए से ब्लॉक आने की रफ़्तार को देखता है: जब ब्लॉक धीमे आए, तब शुल्क दरें ज़्यादा थीं।

## Could not verify

- Whether the Hindi attribute strings in segments 13–15 are inserted into the rendered buttons. The preserved HTML in segment 12 still shows the English title attributes.
