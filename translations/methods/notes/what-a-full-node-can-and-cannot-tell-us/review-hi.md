# Translation review: /hi/methods/notes/what-a-full-node-can-and-cannot-tell-us/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `110bf1adc3c989d5e98f0fc6f8b21672f3c7ad0ed3c3aa361b6613d6407c6074`; 8584 tokens in, 4878 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to clarify how the fee is calculated, what can go wrong at a day boundary, what ownership heuristics infer, which limitations the study discloses, and which amounts are excluded from published data.

## Findings

- **F1** (major, segment 13): “इनपुट घटा आउटपुट” leaves it unclear whether the subtraction uses the amounts or the counts of inputs and outputs. The fee is the difference between their total amounts.  
  Proposed fix: उसका शुल्क, जो बस इनपुट की कुल राशि में से आउटपुट की कुल राशि घटाने पर मिलता है, और उसका आकार।
- **F2** (major, segment 16): “पड़ोसी दिन में भी गिनी जा सकती है” can imply that activity is counted on both days. The English says it may be assigned to the adjacent day instead of the day it occurred.  
  Proposed fix: इसके अलावा, दिन बदलने के आसपास की गतिविधि उस दिन के बजाय उससे पहले या बाद वाले दिन में गिनी जा सकती है।
- **F3** (major, segment 21): “संभवतः एक ही इकाई का नियंत्रण है” adds a single-entity assumption. The English says only that the coins are probably controlled together.  
  Proposed fix: अनुभव पर आधारित मोटे नियम उन कॉइनों को एक समूह में रख सकते हैं जिन्हें संभवतः एक साथ नियंत्रित किया जाता है
- **F4** (major, segment 25): “अध्ययन यह कहता है, उन सीमाओं के साथ जो वह लाता है” does not clearly say that the study reports the limitations of using the external price. It can read as though the study itself introduces the limitations.  
  Proposed fix: वह कीमत एक <b>बाहरी डेटासेट</b> है। अध्ययन यह स्पष्ट करता है और इसके इस्तेमाल की सीमाएँ भी बताता है: जिन दिनों कीमत में बड़ा बदलाव होता है, उन दिनों दैनिक समापन भाव के इस्तेमाल से डॉलर में गोल संख्या वाली कुछ राशियाँ पहचान में नहीं आतीं।
- **F5** (major, segment 33): “किसी अलग रिकॉर्ड की कोई राशि” can be read as excluding amounts from separate records. The disclosure is that the releases contain no individual amounts at all.  
  Proposed fix: उनमें न कोई पता होता है, न कोई लेनदेन पहचानकर्ता, और न ही अलग-अलग रिकॉर्ड की राशियाँ दी जाती हैं।

## Could not verify

- Segment 35: The English does not specify whether “it” in “the machine it runs on” refers to the full node or the data extraction process. The Hindi leaves that reference open as well.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 16, 24, 27, 35, 38, 44, 45, 53] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The changed passages need to distinguish recorded movement from spending, describe the daily table’s grouping unambiguously, and state what the daily closing price can miss.

- **F6** (major, segment 5): “कितना बिटकॉइन चला” is unclear Hindi, and “किसने भेजा” narrows the second reference to sending. The English uses the same neutral notion of movement in both sentences.  
  Proposed fix: बिटकॉइन का सार्वजनिक रिकॉर्ड हमें बताता है कि बिटकॉइन की कितनी मात्रा स्थानांतरित हुई, कितना शुल्क दिया गया और यह लगभग कब हुआ। रिकॉर्ड यह नहीं बताता कि बिटकॉइन किसने स्थानांतरित किया या क्यों।
- **F7** (major, segment 6): “किसी दिन बिटकॉइन की कोई राशि चली” sounds like an unspecified amount was in circulation at some point. The example says the record shows that a particular amount moved on a particular day.  
  Proposed fix: <b>उदाहरण के लिए:</b> रिकॉर्ड दिखाता है कि एक खास दिन बिटकॉइन की एक राशि स्थानांतरित हुई और उस स्थानांतरण के लिए कितना शुल्क दिया गया।
- **F8** (major, segment 16): “कॉइनों” departs from the fixed term “सिक्का” used and defined in segment 5. The switch makes the two passages look as though they refer to different things.  
  Proposed fix: Use “सिक्कों का भंडार” and “उन सिक्कों का पूरा समूह जो तब तक खर्च नहीं हुए थे” in the stock-reconstruction sentence.
- **F9** (critical, segment 16): The translated study title says “खर्च होते हैं” where the English says “move.” In a title without the technical gloss, this can be read as a finding about spending rather than recorded movement. “कॉइन” also violates the fixed Hindi term.  
  Proposed fix: [बिटकॉइन पर बड़े सिक्के ज़्यादा तेज़ी से स्थानांतरित होते हैं, पर अंतर घटा है]
- **F10** (major, segment 16): “तभी संभव है जब रिकॉर्ड पूरा हो” gives a general condition for doing the check. The English states that the record is complete and that its completeness is what made the check possible.  
  Proposed fix: ऐसी जाँच केवल इसलिए संभव है क्योंकि रिकॉर्ड पूरा है।
- **F11** (major, segment 24): In “सिक्का अपने ही वॉलेटों के बीच ले जाया जा सकता है,” “अपने ही” appears to refer to the coin. The example is about a person moving a coin between wallets that both belong to that person.  
  Proposed fix: कोई व्यक्ति अपने ही दो वॉलेटों के बीच एक सिक्का स्थानांतरित कर सकता है। इससे सिक्के की आयु फिर से शून्य से गिनी जाती है, भले ही कोई बिक्री न हुई हो।
- **F12** (major, segment 27): “bitcoin में आँका जाता है” asks whether something is valued or estimated in bitcoin. The study title asks whether prices are set in bitcoin, which is distinct from converting values after the fact.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?]
- **F13** (critical, segment 27): “दैनिक समापन भाव डॉलर में गोल कुछ राशियों को छोड़ देता है” can mean that some amounts are omitted from the data. The limitation is that using the daily close fails to identify some amounts that were round in dollars on days when the price moved a lot.  
  Proposed fix: वह भाव एक <b>बाहरी डेटासेट</b> है। अध्ययन यह बात और इसकी सीमा दोनों बताता है: जिन दिनों कीमत बहुत बदलती है, उन दिनों दैनिक समापन भाव का इस्तेमाल करने से डॉलर में गोल संख्या वाली कुछ राशियाँ पहचान में नहीं आतीं।
- **F14** (major, segment 35): The cited title again uses “bitcoin में आँका जाता है,” which suggests valuation or estimation rather than setting prices.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?]
- **F15** (critical, segment 35): “हर UTC दिन, लेनदेन के रूप और डॉलर आकार वर्ग के लिए एक पंक्ति” can be read as a separate row for each of the three dimensions. There is one row per combination, and the last dimension groups amounts by their size in dollars.  
  Proposed fix: की दैनिक तालिका में एक पंक्ति प्रति संयोजन है: UTC के अनुसार दिन, लेनदेन का रूप और डॉलर में राशि की श्रेणी।
- **F16** (major, segment 35): “ब्लॉक सीमाएँ” can mean limits on blocks rather than the ranges of blocks used to rebuild the aggregates.  
  Proposed fix: इसीलिए हम तारीखों के साथ यह भी बताते हैं कि डेटा किस ब्लॉक से किस ब्लॉक तक का है।
- **F17** (critical, segment 38): “बड़े सिक्के ज़्यादा तेज़ी से खर्च होते हैं” again turns “move faster” into wording that can be read as spending faster. This is a change to the finding stated in the linked title.  
  Proposed fix: [बिटकॉइन पर बड़े सिक्के ज़्यादा तेज़ी से स्थानांतरित होते हैं, पर अंतर घटा है]
- **F18** (major, segment 38): “बिटकॉइन की हर अव्ययित राशि को दोबारा बनाया” sounds as though the study recreated the bitcoin itself rather than reconstructing the amounts from the record.  
  Proposed fix: इस अध्ययन ने इस रिकॉर्ड से बिटकॉइन की हर ऐसी राशि का फिर से हिसाब निकाला जो खर्च नहीं हुई थी, और यह भी बताया है कि रिकॉर्ड से क्या पता नहीं चल सका।
