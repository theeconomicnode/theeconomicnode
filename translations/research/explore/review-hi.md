# Translation review: /hi/research/explore/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-31; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d1c8bf5798ad2323f750d3cbb7c7702b2a6dbec3b5c93547c3fdc04bbafe2833`; 16071 tokens in, 8998 out; about $0.06.

## Verdict

Only after the fixes below. The translation needs to preserve the twelve-year comparison, make the two-week periods unambiguous, and distinguish counts of on-chain activity from amounts paid or spent.

## Findings

- **F1** (major, segment 5): In “देखें कि उसने क्या पाया,” the pronoun can point to the dot rather than the study. “उन दो अध्ययनों” also omits that these are the two studies the dotted line joins.  
  Proposed fix: किसी बिंदु पर टैप करके उस अध्ययन के निष्कर्ष देखें। बिना टूट वाली रेखाएँ ऐसे दो अध्ययनों को जोड़ती हैं जिनमें से एक बताता है कि वह दूसरे से कैसे जुड़ता है। हर बिंदीदार रेखा जिन दो अध्ययनों को जोड़ती है, उनके बारे में वह एक ऐसा सवाल दिखाती है जिसकी जाँच नहीं हुई है।
- **F2** (major, segment 11): “यह पट्टी कोई संबंध नहीं है” can be read as denying a relationship between the studies. The English explains how to read the map: a color band is not a link.  
  Proposed fix: एक ही विषय वाले अध्ययनों के लिए एक ही रंग की पट्टी है। यह पट्टी अध्ययनों के बीच की कड़ी नहीं दिखाती।
- **F3** (major, segment 27): “कोई संबंध नहीं है” can imply that no relationship exists, rather than that no link has been recorded yet.  
  Proposed fix: अभी इस अध्ययन का किसी दूसरे अध्ययन से कोई संबंध मानचित्र में दर्ज नहीं है।
- **F4** (major, segment 37): “क़दम-आकार” and “बारीक क़दम” do not tell a standalone Hindi reader that the comparison uses two different intervals for identifying round amounts.  
  Proposed fix: 2025 में, गोल राशियाँ पहचानने के लिए एक अंतराल लेने पर डॉलर में गोल राशियाँ बिटकॉइन में गोल राशियों से ज़्यादा आम थीं। उससे छोटा अंतराल लेने पर डॉलर में गोल राशियाँ कम आम थीं।
- **F5** (major, segment 39): The first use of “खर्च होता है” lacks the required gloss, so the question can be read as asking about purchases rather than movements on the blockchain.  
  Proposed fix: क्या बिटकॉइन पहले की तुलना में ज़्यादा या कम खर्च होता है (यानी चेन, या ब्लॉकचेन, पर आगे भेजा जाता है, ज़रूरी नहीं कि भुगतान के तौर पर)?
- **F6** (major, segment 40): The first use of “छोटे सिक्के” lacks the glossary definition. Readers may take these to be ordinary coins or whole bitcoins rather than separate pieces of bitcoin that contain small amounts.  
  Proposed fix: 2023–25 में कम राशि वाले बिटकॉइन सिक्के (बिटकॉइन के अलग-अलग टुकड़े) 2013–16 में उसी उम्र के सिक्कों की तुलना में अधिक बार खर्च हुए, जबकि पहले से मौजूद बिटकॉइन का कम हिस्सा खर्च हुआ; इसका कारण तय नहीं है।
- **F7** (critical, segment 42): “बारह वर्षों की तुलना में” makes twelve years sound like a comparison benchmark. Twelve years is the period over which the comparison between large and small coins was made.  
  Proposed fix: हाल में अंतर घटा है, लेकिन बारह वर्षों की अवधि में, बिटकॉइन की बराबर मात्रा के हिसाब से, बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए।
- **F8** (critical, segment 48): “दो-साप्ताहिक” can mean twice a week rather than lasting two weeks. “ब्लॉक समयों” also obscures the distinction between when blocks came and the times written on them.  
  Proposed fix: बिटकॉइन की 235 दो हफ़्ते वाली अवधियों में, पूरे नेटवर्क के औसत में न तो ब्लॉक आने के समय में, न ही ब्लॉकों पर दर्ज समय में कोई ऐसा पैटर्न दिखा जो मायने रखने के लिए पर्याप्त बड़ा हो।
- **F9** (major, segment 49): “राउंड डॉलर आँकड़ों पर बैठती हैं” makes a question about matching dollar values sound like a reference to dollar statistics.  
  Proposed fix: क्या बिटकॉइन की राशियाँ डॉलर में $50 जैसी गोल राशियों से मेल खाती हैं?
- **F10** (critical, segment 50): “अतिरिक्त राशियाँ कहीं कम थीं” can mean that the amounts themselves were smaller. The finding is about how often amounts matched round figures compared with nearby figures, and how much smaller that excess frequency was for the other currencies.  
  Proposed fix: 2020 से नवंबर 2026 तक, $10,000 से कम की बिटकॉइन राशियाँ डॉलर में आस-पास की राशियों की तुलना में गोल राशियों से ज़्यादा बार मेल खाती थीं। यूरो, येन, पाउंड और युआन में गोल राशियों के लिए यह बढ़त कहीं कम थी।
- **F11** (major, segment 53): “बिटकॉइन की चेन पर” introduces blockchain jargon into a standalone finding where the English simply says “on Bitcoin.”  
  Proposed fix: 2015 से शुरू हुए चार वर्षों में, बिटकॉइन नेटवर्क पर आने के लगभग एक घंटे बाद अपेक्षा से ज़्यादा सिक्के खर्च हुए। 2025 तक इस बढ़त का केवल एक छोटा हिस्सा बचा था।
- **F12** (major, segment 55): “ज़्यादा मूल्य वाले” can suggest a higher market value rather than a larger amount of bitcoin in the coin.  
  Proposed fix: क्या बिटकॉइन की ज़्यादा राशि वाले सिक्कों के ताले में ज़्यादा चाबियाँ होती हैं?
- **F13** (major, segment 56): “कई चाबियाँ दर्ज करने वाला ताला” describes a lock that records keys, rather than a lock in which several keys are listed.  
  Proposed fix: 2017–25 में बिटकॉइन पर जिन लेनदेनों में एक ही सिक्का खर्च हुआ, उनमें ऐसा ताला दिखने की दर, जिसमें कई चाबियाँ दर्ज थीं, मध्यम राशि वाले सिक्कों के लिए बहुत कम राशि वाले सिक्कों की दर के चार गुने से ज़्यादा थी। ऐसे कुछ ताले छिपे हो सकते हैं।
- **F14** (major, segment 65): “डॉलर के वही आकार-वर्ग” obscures that the bands are ranges of transaction values expressed in dollars. “बिटकॉइन से बाहर चले जाना” can suggest that small payments stopped using bitcoin, rather than that they moved off the Bitcoin network.  
  Proposed fix: शुल्क वाला अध्ययन पूरे लेनदेनों के लिए डॉलर में राशि की वही श्रेणियाँ इस्तेमाल करता है। उसमें पाया गया कि छोटे लेनदेनों के मूल्य का कहीं बड़ा हिस्सा शुल्क में गया। यह बात इस अध्ययन के नतीजे की एक और संभावित वजह से जुड़ी है: हो सकता है कि शुल्क बढ़ने पर छोटे भुगतान बिटकॉइन नेटवर्क से बाहर होने लगे हों। दोनों में से किसी अध्ययन ने इस संभावना की जाँच नहीं की।
- **F15** (critical, segment 67): “दो-साप्ताहिक अवधियों” does not unambiguously mean periods lasting two weeks. “उम्र का असर” can also imply a causal effect rather than an adjustment for output age.  
  Proposed fix: आउटपुट की उम्र को ध्यान में रखने पर, क्या 0.01 BTC से कम राशि वाले आउटपुट उन दो हफ़्ते वाली अवधियों में ज़्यादा बार खर्च हुए जब शुल्क दरें सबसे कम थीं?
- **F16** (critical, segment 68): “दो-साप्ताहिक कठिनाई अवधियाँ” leaves the length of the difficulty periods ambiguous. “धीमेपन” also fails to identify what was tested for slowing.  
  Proposed fix: यह उसी ब्लॉक तालिका का फिर से इस्तेमाल करता है जो पहले शुल्क और ब्लॉक आपूर्ति वाले अध्ययन के लिए जुटाई गई थी: वही ब्लॉक और कठिनाई की वही दो हफ़्ते वाली अवधियाँ। यहाँ जाँचा गया कि कठिनाई के दोबारा तय होने के समय ब्लॉक आने की रफ़्तार घटी या नहीं और टाइमस्टैम्प खिसके या नहीं।
- **F17** (critical, segment 69): “अतिरिक्त खर्च” reads as extra expenditure rather than a higher count of coins spent. “यानी छह ब्लॉक” equates six blocks with an hour, even though the question asks what happens when the two timings differ.  
  Proposed fix: पहले बिटकॉइन पर, सिक्कों के आने के लगभग एक घंटे या छह ब्लॉक बाद, सामान्य से ज़्यादा सिक्के खर्च होते दिखे थे। जब छह ब्लॉक आने में एक घंटे से ज़्यादा समय लगता है, तो क्या यह बढ़त फिर भी दिखती है? अगर हाँ, तो छह ब्लॉक बाद, एक घंटे बाद, या दोनों में से किसी भी समय नहीं?
- **F18** (major, segment 70): “बिना गोल राशियों वाले सिक्के” is unclear about what the comparison group contains. The English means coins whose amounts were not round in dollars when created.  
  Proposed fix: जिन सिक्कों की राशि बनते समय डॉलर में गोल थी, क्या वे उन सिक्कों से जल्दी खर्च होते हैं जिनकी राशि बनते समय डॉलर में गोल नहीं थी?
- **F19** (major, segment 72): “सबसे हल्के नए हस्ताक्षर” does not tell readers what makes the signature light and loses the meaning made explicit in segment 60: it takes up the least space.  
  Proposed fix: सबसे हल्के नए हस्ताक्षर के साथ → अगर सबसे कम जगह लेने वाला नया हस्ताक्षर इस्तेमाल किया जाए, तो
- **F20** (critical, segment 73): “पहले के उसी उम्र के सिक्कों” can put the historical comparison on when the coins were from, rather than on how often coins of the same age used to be spent.  
  Proposed fix: अगर नए हस्ताक्षर इस्तेमाल किए जाएँ, तो जिन सिक्कों को लेनदेन में जोड़ने की लागत उनमें मौजूद मूल्य से ज़्यादा होगी, क्या वे उन छोटे सिक्कों में शामिल हैं जो पहले उतनी ही उम्र के सिक्कों के खर्च होने की तुलना में ज़्यादा बार खर्च हुए?
- **F21** (major, segment 74): “अलग-अलग राशियों” can mean distinct values rather than amounts examined individually. “दोहराई गई राशियों” can imply the values were already known to be identical, which is what the second study tests.  
  Proposed fix: पहले अध्ययन ने हर राशि को अलग से देखा और तुलना की कि 2025 में राशियाँ कितनी बार डॉलर में गोल थीं और कितनी बार बिटकॉइन में। यह अध्ययन एक अलग सवाल पूछता है: यह एक ही पते पर अलग-अलग बार आई राशियों को देखता है, ताकि पता चले कि कीमत के उतार-चढ़ाव के दौरान उनका डॉलर मूल्य समान रहता है या बिटकॉइन की मात्रा।
- **F22** (major, segment 75): “अलग-अलग राशियाँ” can mean distinct values, and “दोहराई गई राशि” can imply that the value already matched. The contrast is between examining amounts individually and testing whether amounts arriving at the same address at different times match in dollars.  
  Proposed fix: उस अध्ययन ने $10,000 से कम की हर राशि को अलग से देखा और पाया कि वे आस-पास की राशियों की तुलना में डॉलर में गोल राशियों से ज़्यादा बार मेल खाती थीं। यह अध्ययन उस बात की जाँच करता है जो किसी एक राशि से पता नहीं चल सकती: क्या कीमत में उतार-चढ़ाव के बाद उसी पते पर फिर आई राशि का डॉलर मूल्य पहले जैसा रहता है? दोनों में से कोई नतीजा दूसरे की पुष्टि नहीं करता।
- **F23** (major, segment 76): “नियमित भुगतान” suggests a regular schedule, which “recurring payments” does not require. “उसी पते पर आई दोहराई गई राशियाँ” can suggest an already identified address and amounts already known to match.  
  Proposed fix: पहले अध्ययन ने यह सवाल खुला छोड़ा था कि कीमत बदलने पर बार-बार होने वाले भुगतानों की राशि डॉलर में स्थिर रहती है या बिटकॉइन में। यह अध्ययन एक ही पते पर अलग-अलग बार आई राशियों की जाँच करके इस सवाल को परोक्ष रूप से परखता है। इससे यह स्थापित नहीं होता कि वे भुगतान थे।
- **F24** (major, segment 77): “डॉलर के वही आकार-वर्ग” can sound like categories of dollars rather than ranges of amounts expressed in dollars.  
  Proposed fix: यह दैनिक बंद भाव पर डॉलर में राशि की वही श्रेणियाँ इस्तेमाल करता है जो गोल राशियों वाले अध्ययन में इस्तेमाल हुई थीं। यहाँ ये श्रेणियाँ पूरे लेनदेनों पर लागू की गई हैं, ताकि मापा जा सके कि हर लेनदेन के मूल्य का कितना हिस्सा शुल्क में जाता है।

## Could not verify

- The rendered map and which generic text labels are reused outside it were not provided.
