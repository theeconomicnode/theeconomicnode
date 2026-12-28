# Translation review: /hi/methods/notes/how-to-cite-our-research/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `5b8b319a41629997a261934a6f3dab6d0d7f352e1f39c3e7f698fbd6f3363399`; 16956 tokens in, 5803 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi needs to distinguish ready-made references from verbatim quotations, preserve the distinction between evidence and proof, and state the comparison between dollar and bitcoin amounts without ambiguity.

## Findings

- **F1** (major, segment 2): In this standalone description, “तैयार उद्धरण” can mean ready-made excerpts rather than references readers can copy. “निष्कर्ष लिंक” also leaves the relationship between the links and the findings unclear.  
  Proposed fix: बिटकॉइन पर किसी अध्ययन के बारे में लिख रहे हैं? जानें कि उस अध्ययन, उसके डेटा या उसके किसी एक क्रमांकित निष्कर्ष का हवाला कैसे दें। इसके लिए कॉपी करने को तैयार संदर्भ, BibTeX और RIS फ़ाइलें और निष्कर्षों के सीधे लिंक दिए गए हैं।
- **F2** (major, segment 5): “स्कूल के पेपर” can mean a school examination paper rather than a written assignment. The bracketed title also uses “आँका जाता है,” which means assessed or valued rather than priced.  
  Proposed fix: Replace “स्कूल के पेपर” with “स्कूल के लिए लिखे गए असाइनमेंट” and the bracketed title with “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]”.
- **F3** (major, segment 9): “कॉपी करने लायक उद्धरण” can suggest passages to quote. “वही शर्तें” suggests conditions rather than the qualifications readers need to interpret the findings. In the study title, “आँका जाता है” means assessed or valued rather than priced.  
  Proposed fix: हमारे किसी अध्ययन पर आधारित पेपर, लेख, पोस्ट या रिपोर्ट लिख रहे हैं? हर अध्ययन के साथ कॉपी करने को तैयार संदर्भ मिलते हैं: पूरे अध्ययन के लिए, उसके डेटा के लिए और हर क्रमांकित निष्कर्ष के लिए। इससे आपके पाठक ठीक वही देख सकते हैं जो आपने पढ़ा: वही संस्करण, वही संख्याएँ और निष्कर्षों के साथ बताई गई वही सीमाएँ। यह नोट बताता है कि इन संदर्भों का उपयोग कैसे करें। पूरे नोट में हमारा अध्ययन <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?] उदाहरण के तौर पर इस्तेमाल किया गया है।
- **F4** (major, segment 10): “शिक्षाविद” refers to an education specialist or educator, not to academics generally. This narrows who the English says need not have academic credentials or affiliation.  
  Proposed fix: <b>इसके लिए आपका अकादमिक जगत से जुड़ा होना ज़रूरी नहीं है।</b>
- **F5** (critical, segment 10): “प्रमाण” can imply proof where the English says only “evidence.” The citation lets readers trace the finding to its evidentiary basis; it does not promise proof.  
  Proposed fix: अगर आप किसी लेख, रिपोर्ट, प्रस्तुति या पोस्ट में कोई निष्कर्ष इस्तेमाल करते हैं, तो उसका संदर्भ देकर आप पाठकों को उस निष्कर्ष के आधार बने साक्ष्य तक पहुँचा सकते हैं।
- **F6** (major, segment 14): “तैयार उद्धरण” in the heading can be read as prepared excerpts from the study, not ready-to-copy bibliographic references.  
  Proposed fix: हर अध्ययन पृष्ठ पर कॉपी करने को तैयार संदर्भ
- **F7** (major, segment 25): “बिटकॉइन में गोल राशियाँ मिलने की दर” does not clearly say that the amounts are measured in bitcoin units and counted according to whether their numerical values are round.  
  Proposed fix: उस अध्ययन का एक क्रमांकित निष्कर्ष यह है कि बिटकॉइन में मापने पर राउंड संख्या वाली राशियों का अनुपात घटा। इस निष्कर्ष का <a href="/research/does-anyone-price-in-bitcoin/#finding-F2">अपना लिंक</a> है।
- **F8** (major, segment 26): “पुष्टिकारक” can suggest that a finding provides confirmation. “Confirmatory” here classifies how the finding was tested, regardless of whether the result supported the prediction.  
  Proposed fix: किसी <b>पुष्टि-परीक्षण वाले</b> निष्कर्ष को ऐसी भविष्यवाणी और ऐसे निर्णय-नियमों के आधार पर जाँचा गया था जो पुष्टि-परीक्षण चलाने से पहले तय किए गए थे।
- **F9** (critical, segment 35): “10,000 sat के गुणजों की तुलना में डॉलर में अधिक बार गोल” does not clearly compare two frequencies for the same small-output amounts: how often they were round in dollars and how often they were multiples of 10,000 sat. The same ambiguity affects the comparison with 1,000 sat. The first use of “sat” also lacks the required unit gloss.  
  Proposed fix: <b>निष्कर्ष के साथ दी गई सीमा छोड़ देना।</b> अध्ययन में पाया गया कि छोटे आउटपुट की राशियाँ जितनी बार 10,000 sat के गुणज थीं, उससे अधिक बार वे डॉलर में राउंड संख्या थीं। एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है। लेकिन डॉलर में राउंड राशियाँ 1,000 sat के गुणज वाली राशियों से अधिक बार नहीं मिलीं। सिर्फ़ पहली तुलना उद्धृत करने से परिणाम का एक हिस्सा उलट जाता है।
- **F10** (major, segment 37): “भेजने वाले को लौटाई गई राशि (change)” omits the fixed term “चेंज” and can be read as a refund rather than the leftover amount returned to the sender through a transaction output.  
  Proposed fix: हमारे माप लेनदेन के आउटपुट गिनते हैं, जिनमें चेंज (भेजने वाले को वापस मिलने वाली बची राशि) और एक ही लेनदेन में समूहित ट्रांसफ़र शामिल हैं।
- **F11** (major, segment 40): In the bracketed title, “आँका जाता है” asks whether something is valued or assessed in bitcoin, not whether its price is set in bitcoin.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]

## Could not verify

- The official Hindi title on the linked study page and the exact label shown for “Cite this study” on Hindi study pages were not supplied.
- The bibliography entry and the Python example and its output, introduced in segments 18 and 28–29, were not included in the numbered material.
