# Translation review: /hi/reading-paths/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `0444b5492bbc9fcbe6344e156670b46b0f48887713a3e59bf7764bd06ee7ad24`; 16798 tokens in, 7058 out; about $0.10.

## Verdict

Only after the fixes below. The Hindi translation drops the study period from one translated title, omits the specific example from another, and changes the start of a reported period. Several passages also need to distinguish recorded coin movements from payments and dollar equivalents from prices set in dollars.

## Findings

- **F1** (major, segment 2): The standalone description uses “बिटकॉइन खर्च होता है” without the required first-use gloss. A reader can understand “खर्च” as payment for a purchase rather than movement recorded on the chain.  
  Proposed fix: नए हैं? पैसे से जुड़े किसी सीधे सवाल से शुरू करें—जैसे, क्या बिटकॉइन खर्च होता है या बचाकर रखा जाता है? यहाँ ‘खर्च’ का मतलब है चेन (बिटकॉइन के सार्वजनिक लेनदेन रिकॉर्ड) पर आगे भेजा जाना, ज़रूरी नहीं कि किसी को भुगतान किया गया हो। देखें कि हमारे अध्ययनों में क्या पता चला और वे क्या नहीं दिखा सकते।
- **F2** (major, segment 8): “खर्च किया जाता है” is the first visible use in the page body. Without the gloss, readers who do not see the search description can mistake the study’s measure for purchases.  
  Proposed fix: <a href="#spent">क्या बिटकॉइन खर्च किया जाता है या बचाकर रखा जाता है?</a> (‘खर्च’ यानी चेन (बिटकॉइन के सार्वजनिक लेनदेन रिकॉर्ड) पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान हुआ हो।)
- **F3** (major, segment 16): “हर अध्ययन अपने आप में पूरा है” says each study is complete, rather than saying that it can be read and understood independently of the suggested sequence.  
  Proposed fix: हर अध्ययन को अलग से पढ़ा और समझा जा सकता है।
- **F4** (major, segment 20): “क्या कुछ bitcoin में आँका जाता है” asks whether something is valued or assessed in bitcoin. The title asks whether prices are set in bitcoin.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F5** (critical, segment 21): “राशियाँ अक्सर पूरे डॉलर में थीं” can read as a finding that the amounts were denominated in dollars. The finding is about how often their dollar equivalents were whole-dollar figures, compared with how often the amounts were round in bitcoin.  
  Proposed fix: 2025 में, 100 डॉलर से कम मूल्य वाले बिटकॉइन सिक्कों का डॉलर में समतुल्य मूल्य अक्सर पूरे डॉलर की राशि था, बिना किसी सेंट के। उतनी ही बार उनकी बिटकॉइन राशि भी गोल संख्या थी।
- **F6** (major, segment 22): “राशियाँ किस रूप में दर्ज हैं” can suggest that the study sees whether the ledger records amounts in dollars or bitcoin. The comparison concerns which unit gives a round figure when the amounts are expressed in it.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह देखता है कि राशियाँ डॉलर में व्यक्त करने पर गोल संख्याएँ बनती हैं या बिटकॉइन में व्यक्त करने पर।
- **F7** (critical, segment 24): The Hindi title omits “2014–25” and does not identify the coins as bitcoin. “पर हाल में कम” can also mean that spending of large coins fell in absolute terms, rather than that the gap between large and small coins narrowed.  
  Proposed fix: [2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन हाल में यह अंतर घटा है]
- **F8** (critical, segment 25): The dangling “बिटकॉइन की बराबर मात्रा के लिए” does not clearly say that the comparison is made for equal total amounts of bitcoin. It can read as though the individual large and small coins were the same size.  
  Proposed fix: हाल में यह अंतर घटा है, लेकिन बारह वर्षों की अवधि में, बिटकॉइन की बराबर कुल मात्रा की तुलना करने पर, बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए।
- **F9** (major, segment 31): “सिर्फ़ उन सिक्कों को देखता है” does not clearly convey that the study tracks those coins through each three-month period, rather than just looking at which coins exist at the start.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> अध्ययन हर तीन महीने की अवधि में सिर्फ़ उन सिक्कों पर नज़र रखता है जो उस अवधि की शुरुआत में मौजूद थे। उस दौरान बने सिक्कों को शामिल नहीं किया जाता।
- **F10** (major, segment 34): “क्या कुछ bitcoin में आँका जाता है” asks about valuation rather than the currency in which prices are set.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F11** (critical, segment 37): The Hindi title replaces the specific example “$50” with the generic “डॉलर की गोल राशि”. The example remains in the English citation but is missing from the Hindi title.  
  Proposed fix: [क्या बिटकॉइन की राशियाँ डॉलर में $50 जैसी गोल राशियों के बराबर होती हैं?]
- **F12** (critical, segment 38): “2020 के बाद” excludes 2020, whereas “since 2020” includes it. “अपने आसपास की राशियों” also fails to identify the comparison as amounts immediately beside the round dollar figures.  
  Proposed fix: 2020 से, 10,000 डॉलर से कम मूल्य वाली बिटकॉइन राशियाँ डॉलर की गोल राशियों से ज़्यादा बार मेल खाती रही हैं, उनकी तुलना में जो उन गोल राशियों के ठीक पास हैं। यूरो, येन, पाउंड और युआन में गोल राशियों से मेल कहीं कम आम था।
- **F13** (major, segment 45): “धीमे ब्लॉकों” makes the blocks themselves sound slow. The measured comparison is between fees when blocks took longer to arrive and fees when they arrived sooner.  
  Proposed fix: 2016 से 2024 तक, जब ब्लॉक आने में ज़्यादा समय लगा, तब शुल्क ज़्यादा थे। सबसे कम शुल्कों में सबसे ज़्यादा बढ़ोतरी दिखी।
- **F14** (major, segment 49): “हर खर्च पर शुल्क देना पड़ता है” reads as a statement about ordinary expenditure. “Each spend” here refers to a coin being spent on-chain, whether or not it is a payment.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह दिखाता है कि छोटे सिक्के कितनी बार खर्च होते हैं। हर बार सिक्का खर्च होने पर शुल्क लगता है, लेकिन यह अध्ययन शुल्क नहीं मापता।
- **F15** (major, segment 53): “नियमों को मोड़ना” is a literal rendering that can suggest changing the rules. “इनाम देते हों” can also suggest a formal reward, rather than that miners stand to benefit from bending the rules.  
  Proposed fix: बिटकॉइन के नियम एक-दूसरे से होड़ करने वाले माइनरों से नियमों के मुताबिक काम करने की अपेक्षा करते हैं, भले ही उनकी पहचान मालूम न हो। जब नियमों की भावना के ख़िलाफ़ जाकर फ़ायदा उठाया जा सकता हो, तो क्या माइनर ऐसा करते हैं?
- **F16** (major, segment 55): “ब्लॉक समय” does not clearly distinguish when blocks arrived from the times written on the blocks. These are two separate measurements in the finding.  
  Proposed fix: बिटकॉइन की 235 दो-सप्ताह की अवधियों में, पूरे नेटवर्क के औसत में मायने रखने लायक बड़ा कोई पैटर्न नहीं दिखा—न ब्लॉक आने के समय में, न उन पर दर्ज समय में।
- **F17** (major, segment 56): “उस नियम को मोड़ा” can be read as changing the rule itself. The test asks whether miners worked together to take advantage of how the existing reset rule operates.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह जाँचता है कि क्या माइनरों ने मिलकर उस नियम का अनुचित फ़ायदा उठाया जो हर दो सप्ताह में माइनिंग की कठिनाई नए सिरे से तय करता है।
- **F18** (major, segment 57): “अकेले काम करने” can mean ordinary solo mining rather than acting independently to bend the rule. “‘मायने रखने’ के आकार” also obscures that the limit is a pre-set threshold for the magnitude of the effect.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> इससे यह संभावना खारिज नहीं होती कि किसी एक माइनर या माइनरों के किसी एक समूह ने दूसरों से तालमेल किए बिना ऐसा किया हो, या कि असर उस सीमा से कम रहा हो जिसे हमने पहले से मायने रखने वाला माना था।

## Could not verify

- Whether the linked study titles match the exact current titles on their destination pages, or whether any quoted section labels match the headings on those pages.
- Whether the separately supplied Hindi tooltip strings in segments 13–15 replace the English title attributes in segment 12 on the rendered page.

## Minimal-diff review, 2026-12-28

Segments [12, 15, 21, 29, 32, 33, 34, 35, 42, 44, 49, 50, 51, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The changed Hindi text strengthens some claims, turns a modeled result into a prediction, and blurs the distinction between fees assigned to coins and fees actually borne by people.

- **F19** (critical, segment 15): “तय करते हैं” asks whether rewards and rules determine what happens. “Shape” asks whether they influence it.  
  Proposed fix: क्या इनाम और नियम इस बात पर असर डालते हैं कि बिटकॉइन पर क्या होता है?
- **F20** (major, segment 21): “क़दम-आकार” and “बारीक क़दम” do not tell a standalone reader that the comparison uses different gaps between amounts counted as round.  
  Proposed fix: 2025 में, गोल राशियों के बीच एक तय अंतर रखने पर डॉलर में गोल राशियाँ बिटकॉइन में गोल राशियों से ज़्यादा आम थीं। उससे छोटा अंतर रखने पर डॉलर में गोल राशियाँ बिटकॉइन में गोल राशियों से कम आम थीं।
- **F21** (major, segment 29): “छोटे सिक्के … खर्च हुए” can read as small-denomination money being used for purchases. The finding is about separate pieces of bitcoin moving on the chain, not necessarily being used to pay someone.  
  Proposed fix: 2023–25 में कम राशि वाले बिटकॉइन सिक्के 2013–16 के उतनी ही उम्र वाले सिक्कों से ज़्यादा बार खर्च हुए (यानी चेन पर आगे भेजे गए, ज़रूरी नहीं कि भुगतान के लिए)। वहीं पहले से मौजूद बिटकॉइन का कम हिस्सा खर्च हुआ। इसका कारण तय नहीं है।
- **F22** (critical, segment 33): “चार गुना से अधिक बार कई चाबियाँ दर्ज थीं” obscures what was over four times as frequent: seeing a lock that names several keys. “अकेले खर्च हुए” does not clearly identify transactions in which only one coin was spent, and “छोटे” loses the narrower “tiny” comparison group.  
  Proposed fix: 2017–25 में जिन बिटकॉइन लेनदेनों में एक ही सिक्का खर्च हुआ, उनमें कई चाबियाँ दर्ज करने वाला ताला मध्यम राशि वाले सिक्कों पर बहुत कम राशि वाले सिक्कों की तुलना में चार गुना से ज़्यादा बार दिखा।
- **F23** (critical, segment 33): “कुछ छिपी हो सकती हैं” makes the keys the things that may be hidden. The limitation concerns whether the locks that name several keys are visible.  
  Proposed fix: ऐसे कुछ ताले छिपे हो सकते हैं।
- **F24** (major, segment 34): “ताले में कई चाबियाँ ज़्यादा बार दर्ज होती हैं” puts the frequency on keys being recorded. The question asks how often bigger coins have a lock of that kind.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह इस सवाल को परखता है: क्या बड़े बिटकॉइन सिक्कों पर कई चाबियाँ दर्ज करने वाले ताले ज़्यादा बार मिलते हैं?
- **F25** (critical, segment 35): “सिक्के का आकार किसी की संपत्ति नहीं है” can be read as a claim about ownership instead of a limit on what coin size tells us about wealth. “वह कितना सुरक्षित था” can also refer to the lock rather than the coin.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> किसी सिक्के की राशि से किसी व्यक्ति की कुल संपत्ति का पता नहीं चलता, और उसका ताला इस बात का माप नहीं है कि वह सिक्का कितना सुरक्षित था।
- **F26** (critical, segment 42): “अतिरिक्त राशियाँ कहीं कम थीं” can mean that the amounts were smaller in value. The finding is that the excess frequency at round figures, compared with nearby amounts, was much smaller for the other currencies.  
  Proposed fix: 2020 से नवंबर 2026 तक, $10,000 से कम की बिटकॉइन राशियाँ डॉलर में आस-पास की राशियों की तुलना में गोल संख्याओं पर ज़्यादा बार दर्ज हुईं। यूरो, येन, पाउंड और युआन में आस-पास की राशियों के मुकाबले गोल संख्याएँ मिलने की यह बढ़त कहीं कम थी।
- **F27** (major, segment 49): “लेनदेन के अपने जत्थे ज़्यादा धीरे जोड़े” is an opaque calque in a standalone summary. “जत्थे” usually refers to groups of people and does not plainly identify the groups of transactions Bitcoin added.  
  Proposed fix: 2016 से 2024 तक, जब बिटकॉइन में लेनदेन के समूह कम रफ़्तार से जोड़े गए, तब शुल्क ज़्यादा होने का रुझान था। प्रतिशत के हिसाब से सबसे बड़ी बढ़त कम शुल्कों में थी।
- **F28** (major, segment 50): “सस्ते सिरे पर” is a literal rendering that does not clearly identify the lower fee rates as the group with the largest percentage rise.  
  Proposed fix: और प्रतिशत के हिसाब से सबसे बड़ी बढ़त कम शुल्क दरों में थी।
- **F29** (critical, segment 51): “तो ये कुल आँकड़े उसे न दिखाते” reads as ‘the totals would not show it.’ The English says that they might not show it. “जगह” also leaves unclear that the space is in a block.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> हम यह नहीं दिखा सकते कि कोई भी माइनर ब्लॉक में जगह रोककर नहीं रखता। अगर किसी एक समूह ने ऐसा किया होता, तो हो सकता है कि इन कुल आँकड़ों में यह न दिखता।
- **F30** (critical, segment 56): “अपेक्षा से ज़्यादा सिक्के आने के लगभग एक घंटे बाद” can put the excess on the number of coins arriving. The count above expectation was the number spent about an hour after arrival.  
  Proposed fix: 2015 से शुरू हुए चार वर्षों में, बिटकॉइन पर आने के लगभग एक घंटे बाद खर्च हुए सिक्कों की संख्या अपेक्षा से ज़्यादा थी। 2025 तक इस अतिरिक्त संख्या का केवल एक छोटा हिस्सा बचा था।
- **F31** (major, segment 57): “लेनदेनों को अंतिम होने” is unclear in Hindi: ‘अंतिम’ can mean last in a sequence rather than finalized.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह इस सवाल को परखता है: क्या किसी बिटकॉइन लेनदेन को अंतिम मानने के लिए अब भी 6 पुष्टियों की ज़रूरत है?
- **F32** (critical, segment 59): “अपने मूल्य से कहीं ज़्यादा शुल्क उठाते हैं” reads as saying coins bear fees that exceed their own value. The finding compares two shares: the share of fees assigned to small coins and their share of total bitcoin.  
  Proposed fix: [बिटकॉइन में छोटे सिक्कों को आवंटित शुल्क का हिस्सा कुल बिटकॉइन में उनके हिस्से से कहीं बड़ा है]
- **F33** (critical, segment 60): “उनके रखे गए बिटकॉइन के हिस्से” makes the comparison sound as though the coins themselves hold bitcoin. The denominator is the share of total bitcoin represented by those coins.  
  Proposed fix: बिटकॉइन पर 2018–25 के बीच जाँचे गए पाँच वर्षों में, कुल शुल्क में से 0.01 बिटकॉइन से कम राशि वाले सिक्कों को आवंटित हिस्सा कुल बिटकॉइन में उन सिक्कों के हिस्से का लगभग 60 से 140 गुना था।
- **F34** (major, segment 61): “सिक्के अपने हिस्से से ज़्यादा शुल्क उठाते हैं” makes the coins sound like the parties that bear the fees and does not identify the comparison share.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह इस सवाल को परखता है: क्या 0.01 बिटकॉइन से कम राशि वाले सिक्कों को आवंटित शुल्क का हिस्सा कुल बिटकॉइन में उनके हिस्से से ज़्यादा है?
- **F35** (critical, segment 63): “महँगे पड़ेंगे” turns the hypothetical question into a future prediction. “छोटे” also loses the distinction between ‘small’ and ‘tiny.’  
  Proposed fix: [अगर बिटकॉइन में नए हस्ताक्षर इस्तेमाल होते, तो क्या उन पर लगने वाला शुल्क बहुत छोटे सिक्कों में मौजूद मूल्य से ज़्यादा होता?]
- **F36** (critical, segment 64): “ज़्यादा कर देगा” predicts a future result rather than stating what would happen under the model’s fixed fee rate. “सबसे हल्का” also leaves a standalone reader guessing what makes the signature light.  
  Proposed fix: शुल्क की एक ही दर वाले मॉडल में, अगर सबसे कम जगह लेने वाला नया हस्ताक्षर इस्तेमाल होता, तो बिटकॉइन के आधे से थोड़े कम सिक्कों को लेनदेन में जोड़ने का शुल्क उनमें मौजूद मूल्य से ज़्यादा होता। इस समूह के सभी सिक्के बहुत कम राशि वाले हैं।
- **F37** (critical, segment 65): “महँगा बना देंगे” turns ‘would’ into ‘will.’ The study tests a hypothetical comparison, not a forecast.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह इस सवाल को परखता है: अगर बिटकॉइन में नए हस्ताक्षर इस्तेमाल होते, तो क्या किसी छोटे सिक्के को लेनदेन में जोड़ने का शुल्क उसमें मौजूद मूल्य से ज़्यादा होता?
- **F38** (critical, segment 66): “कोई क्या करेगा” and “शुल्क कैसे प्रतिक्रिया देंगे” recast limits on what the model can show under a hypothetical scenario as limits on predicting the actual future.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> नए हस्ताक्षरों के इस्तेमाल की स्थिति में लोग क्या करते, सिक्कों के मालिक कौन हैं, या उस स्थिति में शुल्क कैसे बदलते।
- **F39** (critical, segment 67): “तय करते हैं” asks whether rewards and rules determine outcomes, which is stronger than asking whether they shape outcomes.  
  Proposed fix: क्या इनाम और नियम इस बात पर असर डालते हैं कि बिटकॉइन पर क्या होता है?
- **F40** (major, segment 73): “उस आकार से छोटे हैं जिसे हमने पहले से तय किया था कि वह मायने रखता” obscures the limitation: the study cannot rule out effects below the size set in advance as meaningful.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> यह किसी एक माइनर या माइनरों के किसी एक समूह के अकेले काम करने की संभावना को खारिज नहीं कर सकता। हमने पहले से तय किया था कि मायने रखने के लिए कोई प्रभाव कितना बड़ा होना चाहिए। यह उससे छोटे प्रभावों की संभावना को भी खारिज नहीं कर सकता।

## Minimal-diff review, 2026-12-28

Segments [15, 33, 34, 35, 42, 50, 51, 56, 57, 59, 60, 61, 63, 64, 65, 66, 67, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Only after the fixes below. The translation needs to preserve the comparison of rates, the scope of the fee calculations, and the uncertainty about what miners might have done.

- **F41** (critical, segment 33): “चार गुना से ज़्यादा बार दिखा” can be read as a comparison of raw counts. The finding compares how often the lock appeared within each size group, not how many such locks appeared in each group.  
  Proposed fix: 2017–25 में बिटकॉइन पर जिन लेनदेनों में एक ही सिक्का खर्च हुआ, उनमें मध्यम राशि वाले सिक्कों पर कई चाबियाँ दर्ज करने वाला ताला मिलने की दर बहुत कम राशि वाले सिक्कों में ऐसी दर के चार गुने से ज़्यादा थी। ऐसे कुछ ताले छिपे हो सकते हैं।
- **F42** (major, segment 42): “गोल संख्याओं पर ज़्यादा बार दर्ज हुईं” is a literal calque that can sound as though the amounts were rounded when recorded. The finding is that round dollar values occurred more often than nearby values.  
  Proposed fix: 2020 से नवंबर 2026 तक $10,000 से कम की बिटकॉइन राशियों में, डॉलर के राउंड फ़िगर वाले मूल्य उनके आस-पास के मूल्यों से ज़्यादा बार मिले। यूरो, येन, पाउंड और युआन में आस-पास के मूल्यों के मुकाबले राउंड फ़िगर की यह बढ़त कहीं कम थी।
- **F43** (critical, segment 51): “अगर किसी एक समूह ने ऐसा किया होता” can imply that no group actually did it. The English leaves that possibility open and says the totals might not reveal it.  
  Proposed fix: अगर किसी एक समूह ने ऐसा किया हो, तो हो सकता है कि कुल आँकड़ों में इसका पता न चले।
- **F44** (major, segment 56): “बिटकॉइन पर आने” attaches “on Bitcoin” to the coins’ arrival, suggesting they entered the network. The English locates the spending on Bitcoin; it does not say the coins arrived from outside it.  
  Proposed fix: 2015 से शुरू हुए चार वर्षों में बिटकॉइन पर, आने के लगभग एक घंटे बाद खर्च हुए सिक्कों की संख्या अपेक्षा से ज़्यादा थी। 2025 तक अपेक्षा से ऊपर की उस बढ़त का केवल एक छोटा हिस्सा बाकी था।
- **F45** (major, segment 57): “बिटकॉइन आने के एक घंटे बाद” can mean an hour after Bitcoin itself appeared. The question is about an hour after an amount of bitcoin arrived, and whether that spending pattern lasted.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह इस सवाल को परखता है: क्या बिटकॉइन की राशियाँ आने के एक घंटे बाद असामान्य रूप से ज़्यादा बार खर्च हुईं, और क्या यह पैटर्न बना रहा?
- **F46** (critical, segment 60): “कुल बिटकॉइन में” drops “held” from the denominator. The comparison is with the coins’ share of bitcoin held, not an unqualified share of all bitcoin.  
  Proposed fix: बिटकॉइन पर 2018–25 के बीच जाँचे गए पाँच वर्षों में, कुल शुल्क में 0.01 बिटकॉइन से कम राशि वाले सिक्कों को आवंटित हिस्सा, रखे गए बिटकॉइन की कुल मात्रा में उन सिक्कों के हिस्से का लगभग 60 से 140 गुना था।
- **F47** (major, segment 63): “उन पर लगने वाला शुल्क” reads as a fee levied on the signatures themselves. The question is whether the fee cost of using the new signatures to add a tiny coin to a transaction would exceed the amount in the coin.  
  Proposed fix: Replace only the bracketed translation with: [अगर बिटकॉइन में नए हस्ताक्षर इस्तेमाल किए जाते, तो क्या उनके साथ किसी बहुत कम राशि वाले सिक्के को लेनदेन में जोड़ने का शुल्क उस सिक्के की राशि से ज़्यादा होता?]
- **F48** (critical, segment 64): “शुल्क की एक ही दर वाले मॉडल में” says the model uses one fee rate but does not explicitly say it is held fixed. That is a condition on the finding.  
  Proposed fix: एक ही स्थिर शुल्क दर वाले मॉडल में
- **F49** (critical, segment 67): “तय करते हैं” means “determine,” which is stronger than “shape.” The same English question in segment 15 correctly asks whether rewards and rules have an effect.  
  Proposed fix: क्या इनाम और नियम इस बात पर असर डालते हैं कि बिटकॉइन पर क्या होता है?

## Minimal-diff review, 2026-12-28

Segments [15, 20, 21, 24, 29, 33, 34, 35, 38, 41, 42, 49, 50, 51, 56, 57, 59, 60, 61, 63, 64, 65, 66, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Publish as a labelled Hindi translation only after the fixes below. Two translated titles omit a date range or a numerical example that remains visible in the English link, and several other segments make the comparison or limitation less clear than in the English.

- **F50** (major, segment 20): “क्या कुछ भी बिटकॉइन में तय होता है” omits what is being set: prices. On its own, the translated title could be asking about anything decided in bitcoin.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F51** (major, segment 21): “एक क़दम-आकार” and “बारीक क़दम” do not make clear that the comparison uses two different intervals between round amounts.  
  Proposed fix: 2025 में, गोल राशियों के बीच एक तय अंतर लेकर तुलना करने पर डॉलर में गोल राशियाँ बिटकॉइन में गोल राशियों से ज़्यादा आम थीं। उससे छोटा अंतर लेने पर डॉलर में गोल राशियाँ बिटकॉइन में गोल राशियों से कम आम थीं।
- **F52** (critical, segment 24): The Hindi title drops “In 2014–25.” It also says “ज़्यादा खर्च हुए,” which can mean a greater amount was spent rather than that larger coins were spent more often.  
  Proposed fix: [2014–25 में बिटकॉइन के बड़े सिक्के छोटे सिक्कों से ज़्यादा बार खर्च हुए, लेकिन हाल में यह अंतर घटा है]
- **F53** (major, segment 38): “क्या कुछ भी बिटकॉइन में तय होता है” omits the reference to prices, leaving the subject of the translated title unclear.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F54** (critical, segment 41): The Hindi title omits “like $50,” the concrete example of what counts as a round dollar amount. “गोल डॉलर आँकड़े” can also suggest statistical figures rather than amounts.  
  Proposed fix: [क्या बिटकॉइन की राशियाँ डॉलर में $50 जैसी गोल राशियों से मेल खाती हैं?]
- **F55** (major, segment 42): “गोल संख्याओं पर ज़्यादा बार दर्ज हुईं” can imply that the amounts were recorded in dollars. The English reports that bitcoin amounts matched round dollar figures more often than nearby figures, not that they were recorded in dollars.  
  Proposed fix: 2020 से नवंबर 2026 तक, $10,000 से कम मूल्य वाली बिटकॉइन राशियाँ डॉलर में आसपास की राशियों के मुकाबले गोल राशियों से ज़्यादा बार मेल खाती थीं। यूरो, येन, पाउंड और युआन में आसपास की राशियों के मुकाबले गोल राशियों से मेल खाने की यह बढ़त कहीं कम थी।
- **F56** (major, segment 49): “लेनदेन के अपने जत्थे ज़्यादा धीरे जोड़े” uses a word normally associated with groups of people and can suggest that adding each batch took longer. The comparison is about longer intervals between batches.  
  Proposed fix: 2016 से 2024 तक, जब बिटकॉइन पर लेनदेन के समूह ज़्यादा लंबे अंतराल पर जोड़े गए, तब शुल्क ज़्यादा होने का रुझान था, और प्रतिशत के हिसाब से सबसे बड़ी बढ़त कम शुल्कों में थी।
- **F57** (critical, segment 51): “अगर किसी एक समूह ने ऐसा किया होता” can read as counterfactual, suggesting that no group did it. The English leaves that possibility open and says the totals might miss it.  
  Proposed fix: अगर किसी एक समूह ने ऐसा किया हो, तो हो सकता है कि इन कुल आँकड़ों में यह न दिखे।
- **F58** (major, segment 56): “बिटकॉइन पर आने” attaches “on Bitcoin” to the coins’ arrival rather than to their spending. It can make the one-hour interval sound as though it starts when coins first enter the Bitcoin network.  
  Proposed fix: 2015 से शुरू हुए चार वर्षों में, आने के लगभग एक घंटे बाद बिटकॉइन पर खर्च हुए सिक्कों की संख्या अपेक्षा से ज़्यादा थी। 2025 तक इस बढ़त का केवल एक छोटा हिस्सा बचा था।
- **F59** (major, segment 57): “बिटकॉइन आने के एक घंटे बाद” can read as an hour after Bitcoin itself appeared. The question concerns how often amounts of bitcoin were spent an hour after those amounts arrived.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह इस सवाल को परखता है: क्या बिटकॉइन की राशियाँ आने के एक घंटे बाद असामान्य रूप से ज़्यादा बार खर्च होती थीं, और क्या यह रुझान बना रहा?
- **F60** (major, segment 63): “उन पर लगने वाला शुल्क” can suggest a separate fee levied on signatures. The comparison is between what it would cost to include tiny coins in a transaction using the new signatures and the value those coins contain.  
  Proposed fix: [अगर बिटकॉइन में नए हस्ताक्षर इस्तेमाल किए जाते, तो क्या बहुत कम राशि वाले सिक्कों को लेनदेन में शामिल करने का शुल्क उनमें मौजूद मूल्य से ज़्यादा होता?]
- **F61** (major, segment 85): “हम पते कभी नहीं बेचते” leaves the privacy promise open to being read as referring to postal or Bitcoin addresses. In the English signup text, “addresses” refers to subscribers’ email addresses.  
  Proposed fix: हम ईमेल पते कभी नहीं बेचते।
