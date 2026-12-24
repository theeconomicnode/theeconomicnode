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
