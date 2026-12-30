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

Segments [15, 33, 34, 35, 42, 50, 51, 56, 57, 59, 60, 61, 63, 64, 65, 66, 67, 73] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The translation needs to preserve the difference between rates and counts, observed dollar values and recorded denominations, and influence and determination.

- **F41** (critical, segment 33): “चार गुना से ज़्यादा बार दिखा” can be read as a comparison of raw counts. The English compares how often the lock appeared within each coin-size group.  
  Proposed fix: 2017–25 में बिटकॉइन पर जिन लेनदेनों में एक ही सिक्का खर्च हुआ, उनमें कई चाबियाँ दर्ज करने वाला ताला दिखने की दर मध्यम राशि वाले सिक्कों के लिए बहुत कम राशि वाले सिक्कों की दर के चार गुने से ज़्यादा थी। ऐसे कुछ ताले छिपे हो सकते हैं।
- **F42** (major, segment 42): “डॉलर में … दर्ज हुईं” can suggest that Bitcoin amounts were recorded in dollars. The finding is about how often their dollar equivalents matched round figures rather than nearby values.  
  Proposed fix: 2020 से नवंबर 2026 तक, $10,000 से कम मूल्य वाली बिटकॉइन राशियों का डॉलर में मूल्य आस-पास की डॉलर राशियों की तुलना में गोल डॉलर राशियों से ज़्यादा बार मेल खाता था। यूरो, येन, पाउंड और युआन में आस-पास की राशियों के मुकाबले गोल राशियों की यह बढ़त कहीं कम थी।
- **F43** (major, segment 57): “बिटकॉइन आने के एक घंटे बाद” can mean one hour after Bitcoin itself appeared or launched. The question is about the time elapsed after an amount of bitcoin arrived. “क्या यह बना रहा” should refer clearly to the spending pattern.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह इस सवाल को परखता है: क्या बिटकॉइन की राशियाँ लेनदेन के रिकॉर्ड में दर्ज होने के एक घंटे बाद असामान्य रूप से ज़्यादा बार खर्च होती थीं, और क्या यह रुझान बना रहा?
- **F44** (critical, segment 60): “कुल बिटकॉइन में” can be read as referring to the entire bitcoin supply. The English gives the denominator as the amount of bitcoin held.  
  Proposed fix: बिटकॉइन पर 2018–25 के बीच जाँचे गए पाँच वर्षों में, कुल शुल्क में से 0.01 बिटकॉइन से कम राशि वाले सिक्कों को आवंटित हिस्सा, सिक्कों में मौजूद बिटकॉइन की कुल मात्रा में उन सिक्कों के हिस्से का लगभग 60 से 140 गुना था।
- **F45** (critical, segment 67): “तय करते हैं” means “determine,” which is stronger than “shape.” Segment 15 translates the identical English question without making that stronger claim.  
  Proposed fix: क्या इनाम और नियम इस बात पर असर डालते हैं कि बिटकॉइन पर क्या होता है?

## Minimal-diff review, 2026-12-28

Segments [15, 20, 21, 24, 29, 33, 34, 35, 38, 41, 42, 49, 50, 51, 56, 57, 59, 60, 61, 63, 64, 65, 66, 73, 85] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.05.

Publish as a labelled translation only after the fixes below. The Hindi titles omit a study period and a concrete example, and several passages obscure what was priced, counted, or compared.

- **F46** (major, segment 20): “क्या कुछ भी बिटकॉइन में तय होता है” leaves out what is being set: prices. On its own, the Hindi could be asking about decisions generally.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?]
- **F47** (major, segment 21): “क़दम-आकार” and “बारीक क़दम” do not tell readers that the comparison uses two different spacings between the amounts counted as round.  
  Proposed fix: 2025 में, गोल मानी जाने वाली राशियों के बीच एक तय अंतर लेने पर डॉलर में गोल राशियाँ बिटकॉइन में गोल राशियों से ज़्यादा आम थीं। उससे छोटा अंतर लेने पर डॉलर में गोल राशियाँ बिटकॉइन में गोल राशियों से कम आम थीं।
- **F48** (critical, segment 24): The bracketed Hindi title omits “2014–25,” and “ज़्यादा खर्च हुए” can mean that a greater amount of bitcoin was spent rather than that the coins were spent more often.  
  Proposed fix: [2014–25 में बिटकॉइन के बड़े सिक्के ज़्यादा बार खर्च हुए, लेकिन हाल में यह अंतर घटा]
- **F49** (major, segment 38): “क्या कुछ भी बिटकॉइन में तय होता है” leaves out what is being set: prices. On its own, the Hindi could be asking about decisions generally.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?]
- **F50** (major, segment 41): The Hindi title omits “like $50,” the example that explains what “गोल डॉलर आँकड़ों” means to a reader seeing the title on its own.  
  Proposed fix: [क्या बिटकॉइन की राशियाँ डॉलर में $50 जैसी गोल संख्याओं से मेल खाती हैं?]
- **F51** (major, segment 49): “लेनदेन के अपने जत्थे ज़्यादा धीरे जोड़े” is a literal rendering that obscures what slowed: the addition of successive groups of transactions.  
  Proposed fix: 2016 से 2024 तक, जब बिटकॉइन पर लेनदेन के समूह ज़्यादा लंबे अंतराल पर जुड़े, तब शुल्क ज़्यादा रहने का रुझान था, और प्रतिशत के हिसाब से कम शुल्क सबसे ज़्यादा बढ़े।
- **F52** (critical, segment 60): “2018–25 के बीच जाँचे गए पाँच वर्षों” can make 2018–25 sound like the period when the tests were run. It is the span from which the five tested years came.  
  Proposed fix: बिटकॉइन पर 2018–25 की अवधि में से जिन पाँच वर्षों की जाँच की गई, उनमें कुल शुल्क में से 0.01 बिटकॉइन से कम राशि वाले सिक्कों को आवंटित हिस्सा, सिक्कों में मौजूद कुल बिटकॉइन में उन सिक्कों के हिस्से का लगभग 60 से 140 गुना था।
- **F53** (major, segment 63): “उन पर लगने वाला शुल्क” reads as a fee levied on the signatures themselves. The question is whether using the new signatures would make adding a tiny coin to a transaction cost more than the coin contains.  
  Proposed fix: [अगर बिटकॉइन में नए हस्ताक्षर इस्तेमाल होते, तो क्या बहुत कम राशि वाले किसी सिक्के को लेनदेन में जोड़ने का शुल्क उस सिक्के में मौजूद राशि से ज़्यादा होता?]
- **F54** (major, segment 85): “हम पते कभी नहीं बेचते” can be read as a promise about postal addresses. The newsletter disclosure concerns subscribers’ email addresses.  
  Proposed fix: हम ईमेल पते कभी नहीं बेचते।

## Minimal-diff review, 2026-12-29

Segments [36, 37, 38, 39, 55, 60, 68] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The Hindi can make the repeated receipts sound as though they already matched in bitcoin, misstates what was counted in the one-hour finding, and leaves a per-coin fee comparison open to a collective reading.

- **F55** (major, segment 37): “दोहराई गई राशियों” can imply that the same amounts were received again. The finding compares receipts to the same address on separate occasions; whether the amounts matched in dollars or in bitcoin is what was measured.  
  Proposed fix: कीमत के उतार-चढ़ाव के बीच, एक ही बिटकॉइन पते पर अलग-अलग बार आई राशियों के डॉलर मूल्य 2011–15 की तुलना में 2024–26 में ज़्यादा बार आपस में मेल खाते थे, जबकि बिटकॉइन की मात्राएँ कम बार मेल खाती थीं।
- **F56** (major, segment 38): “बड़ा उतार-चढ़ाव” restricts the question to large price swings. The English specifies no size threshold.  
  Proposed fix: जब बिटकॉइन की कीमत में उतार-चढ़ाव आता है
- **F57** (major, segment 38): “दोहराई गई बिटकॉइन राशियाँ” can make the question sound as though the amounts already matched in bitcoin, even though the question asks which unit they matched in.  
  Proposed fix: तो अलग-अलग बार आई बिटकॉइन राशियों के डॉलर मूल्य आपस में मेल खाते हैं या बिटकॉइन की मात्राएँ?
- **F58** (critical, segment 60): “बिटकॉइन पर खर्च हुए सिक्कों” can be read as coins spent to buy bitcoin. The finding counts coins moved on the Bitcoin network, not purchases of bitcoin.  
  Proposed fix: 2015 से शुरू हुए चार वर्षों में, बिटकॉइन की चेन पर ऐसे सिक्कों की संख्या अपेक्षा से ज़्यादा थी जो आने के लगभग एक घंटे बाद खर्च हुए। 2025 तक इस बढ़त का केवल एक छोटा हिस्सा बचा था।
- **F59** (major, segment 68): “आधे से थोड़े कम सिक्कों को लेनदेन में जोड़ने का शुल्क उनमें मौजूद मूल्य से ज़्यादा होता” can read as the fee for adding all those coins to one transaction. The model compares the fee for each affected coin with the amount in that coin.  
  Proposed fix: एक ही स्थिर शुल्क दर वाले मॉडल में, अगर सबसे कम जगह लेने वाला नया हस्ताक्षर इस्तेमाल होता, तो बिटकॉइन के आधे से थोड़े कम सिक्कों में से हर एक को लेनदेन में जोड़ने का शुल्क उस सिक्के में मौजूद बिटकॉइन की मात्रा से ज़्यादा होता। ये सभी बहुत कम राशि वाले सिक्के हैं।
