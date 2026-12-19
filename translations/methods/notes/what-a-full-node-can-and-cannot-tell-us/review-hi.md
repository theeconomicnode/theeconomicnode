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
