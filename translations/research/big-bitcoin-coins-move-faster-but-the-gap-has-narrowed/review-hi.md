# Translation review: /hi/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `fe93d0f23e02c53b48ce5ca5418ed83ecd350e8b8b63b673cafa2df62ae71f2f`; 39040 tokens in, 7678 out; about $0.08.

## Verdict

Only after the fixes below. The Hindi needs to make clear what is being counted, which coins and periods the figures describe, and what the chart correction actually changed.

## Findings

- **F1** (critical, segment 11): “सौ मिलियनवाँ हिस्सा” makes the unit definition hard to parse. The English defines a sat as one of a hundred million equal parts of one bitcoin.  
  Proposed fix: (एक sat, एक बिटकॉइन के सौ मिलियन बराबर हिस्सों में से एक है।)
- **F2** (critical, segment 18): “बने कुल कॉइन में से … खर्च हुए कॉइन घटाकर” reads as subtracting coin counts. The sentence is explaining how the amount of bitcoin held in each band was reconstructed.  
  Proposed fix: इसलिए हर आकार-वर्ग के लिए, पहले ब्लॉक से किसी दिन तक बनाए गए कॉइन की कुल राशि में से उसी दिन तक खर्च हुए कॉइन की कुल राशि घटाकर, हम जान लेते हैं कि उस दिन उस वर्ग में कितना बिटकॉइन रखा था।
- **F3** (major, segment 53): “यह मानकर भी कि विशेष महीने इन आँकड़ों को कितना हिला सकते हैं” makes the effect of particular months sound like an assumption. The English says the reported range holds even after taking that sensitivity into account.  
  Proposed fix: अलग-अलग महीनों का इन आँकड़ों पर कितना असर पड़ सकता है, इसे ध्यान में रखने पर भी आकार-वर्गों की खर्च दरों के अंतर का सबसे बड़ा अवधि-वार अनुमान सबसे छोटे अनुमान का लगभग 6 से 11 गुना रहता है।
- **F4** (critical, segment 76): “आकार का अंतर … स्थिर विशेषता नहीं है” reads as a claim about the difference in coin sizes themselves. The main finding is that the difference in spending rates by size is not fixed.  
  Proposed fix: लेकिन बड़े कॉइन कितनी अधिक बार खर्च हुए, इसमें बहुत बदलाव आया। इसलिए आकार-वर्गों की खर्च दरों का अंतर इस प्रणाली की कोई स्थिर विशेषता नहीं है।
- **F5** (critical, segment 78): “जो कॉइन खर्च हुए” leaves the population for the 0.7-day average open: it can include all spent coins in the 100 BTC or more band. “The ones” refers to the 10,000 BTC or more coins spent in 2020–22.  
  Proposed fix: 2020–22 में खर्च हुए 10,000 BTC या उससे बड़े कॉइन औसतन 0.7 दिन पुराने थे। यह हर कॉइन को बराबर भार देकर निकाला गया औसत है, इसलिए इससे यह पता नहीं चलता कि उनमें से कितने एक दिन के भीतर खर्च हुए।
- **F6** (critical, segment 120): “उनकी सुस्ती के लगभग आधे” can mean about half of how slow those bands were. The accounting attributes about half or more of the decline in their turnover to growth in the amount held.  
  Proposed fix: लेखे में, रखी गई राशि की यह बढ़ोतरी उनकी खर्च दर में आई गिरावट के लगभग आधे या उससे अधिक हिस्से का हिसाब देती है।
- **F7** (major, segment 137): “दूसरी परतों” can be read as “other layers” generally. The disclosure specifically concerns payments on second-layer networks such as Lightning.  
  Proposed fix: Lightning Network जैसे दूसरी परत के नेटवर्क पर होने वाले भुगतान बिल्कुल दिखाई नहीं देते।
- **F8** (critical, segment 283): “1-में-100 अन्वेषण नमूने” puts the terms of the sampling rate in the wrong order for Hindi. The exploration sample was one transaction in a hundred, and the run used non-coinbase transactions outside that sample.  
  Proposed fix: 12 दिसंबर 2026 (19:08 UTC) को यह उन सभी गैर-कॉइनबेस लेनदेन पर एक बार चलाया गया जो अन्वेषण नमूने में शामिल नहीं थे (नमूना दर: 100 में से 1 लेनदेन), ब्लॉक 276,000–931,000, महीने 2014-01 से 2025-12 (1,251,096,310 लेनदेन)।
- **F9** (major, segment 312): “पूर्व शोध जाँचें” can be read as earlier checks in this project, rather than checks of prior research. “अंतिम योगदान जाँच” also leaves unclear whose contribution was checked.  
  Proposed fix: पहले के शोध की जाँच: काम की शुरुआत में चरण A, अवधि परीक्षण से पहले चरण B, और इस अध्ययन के योगदान की अंतिम जाँच
- **F10** (major, segment 323): “फ़्रीज़ की गई विश्लेषण स्क्रिप्ट” and “पुनर्निर्माण स्क्रिप्ट” read as singular. The English says the code materials include frozen analysis scripts and rebuild scripts.  
  Proposed fix: <b>कोड (MIT):</b> <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#code">फ़्रीज़ की गई विश्लेषण स्क्रिप्टें</a> और <a href="/research/big-bitcoin-coins-move-faster-but-the-gap-has-narrowed/materials/#outputs">आउटपुट</a> में मौजूद हर तालिका और चार्ट को दोबारा बनाने की स्क्रिप्टें।
- **F11** (major, segment 341): “पूर्व शोध जाँचों” can be read as earlier checks in the current study. “Prior-research checks” means checks of earlier research.  
  Proposed fix: “पूर्व शोध जाँचों” की जगह “पहले के शोध की जाँचों” लिखें।
- **F12** (major, segment 369): “पर उसका विवरण नहीं हटा था” reads as saying that the description itself was not removed. The correction says that the description was still present and still contained the two outdated figures after the chart had dropped them.  
  Proposed fix: समीक्षा के उत्तर में कहा गया था कि ये दोनों आँकड़े हटा दिए गए थे। चार्ट से वे हटा दिए गए थे, लेकिन उसके पाठ विवरण में वे अब भी मौजूद थे।

## Could not verify

- In segment 242, “outside review” could mean an external review or a check conducted outside the review process. The Hindi assumes an external review; the supplied wording does not settle which was meant.
- The chart images, rendered page, and linked materials were not supplied. The review covers their text and markup only as shown in the segments.
