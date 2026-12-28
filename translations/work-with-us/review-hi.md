# Translation review: /hi/work-with-us/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-27; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d6445fae76722413037c32ab172740c54951846907dc6ea57c7216dfa866be19`; 18384 tokens in, 8759 out; about $0.06.

## Verdict

Only after the fixes below. The Hindi changes which days and years some example questions cover, obscures that a reported finding concerns a proportion rather than a count, and makes several publication, confidentiality and service limits less precise than the English.

## Findings

- **F1** (major, segment 2): In the standalone description, “सार्वजनिक ब्लॉकचेन से एक मौलिक जाँच करवाएँ” can read as asking the blockchain to carry out the investigation rather than commissioning research based on its data.  
  Proposed fix: सार्वजनिक ब्लॉकचेन के डेटा पर आधारित एक मौलिक जाँच करवाएँ।
- **F2** (major, segment 6): “उसी के आधार पर” makes the client's existing materials sound like the exclusive basis for the investigation. The English says those materials can be used, without ruling out other evidence.  
  Proposed fix: आपके पास पहले से मौजूद डेटा, माप या प्रकाशित विश्लेषण का उपयोग करके हम प्रश्नों की जाँच कर सकते हैं और बता सकते हैं कि उनके आधार में मौजूद प्रमाण किन बातों का समर्थन कर सकते हैं।
- **F3** (major, segment 12): Bare “खर्च” at the first mention of spending suggests purchases or expenditure. Here the research topic is bitcoin moving on the chain, which need not be a payment.  
  Proposed fix: बिटकॉइन की अर्थव्यवस्था से जुड़े किसी प्रश्न पर मौलिक अध्ययन, जैसे शुल्क, बिटकॉइन का खर्च होना (चेन पर आगे भेजा जाना, ज़रूरी नहीं कि भुगतान), आपूर्ति या बाज़ार की संरचना।
- **F4** (major, segment 14): “चेन के अपने विश्लेषण” leaves the shorthand for the blockchain unexplained and obscures who does the analysis. “प्रमाण क्या समर्थन करते हैं, क्या छोड़ देते हैं” also obscures the difference between what the evidence supports, what it misses and what it cannot show.  
  Proposed fix: हम चेन (यानी बिटकॉइन के ब्लॉकचेन) के अपने विश्लेषण से और, जहाँ काम के दायरे में इस पर सहमति हो, अन्य डेटा से उसका परीक्षण करते हैं। हम बताते हैं कि प्रमाण किन बातों का समर्थन करते हैं, किन बातों को दर्ज नहीं करते और उनसे क्या पता नहीं चल सकता।
- **F5** (major, segment 22): “मापों के एक सीमित समूह” says only that the set is limited. It drops the tight restriction that defines this service tier.  
  Proposed fix: मापों के एक ऐसे समूह से, जिसका दायरा सख़्ती से सीमित है
- **F6** (critical, segment 26): “कार्यदिवसों” can exclude public holidays that fall Monday through Friday. The English compares weekdays with weekends, not business days with weekends.  
  Proposed fix: <span class="who">कंपनी</span>“क्या पिछले दो वर्षों में बिटकॉइन के शुल्क सप्ताहांत की तुलना में सोमवार से शुक्रवार के दिनों में अधिक थे?”
- **F7** (major, segment 27): “नहीं हिला है” is an unclear literal rendering of “has not moved.” The question concerns bitcoin that has not been transferred, not physical movement or a change in price.  
  Proposed fix: <span class="who">विश्लेषक</span>“कुल बिटकॉइन का कितना हिस्सा पाँच वर्ष से अधिक समय से ट्रांसफ़र नहीं हुआ है, और यह हिस्सा कैसे बदला है?”
- **F8** (critical, segment 34): “धीमे आते हैं” describes slow arrivals without preserving the comparison in “arrive more slowly.” The question is about a lower rate of block arrivals.  
  Proposed fix: <span class="who">विश्लेषक</span>“जब बिटकॉइन के ब्लॉक (भुगतानों के समूह) कम दर से आते हैं, तो क्या व्यस्त और शांत, दोनों अवधियों में शुल्क बढ़ते हैं?”
- **F9** (critical, segment 35): “2020 के बाद से” can start the period after 2020, whereas “Since 2020” includes 2020.  
  Proposed fix: <span class="who">नीति-निर्माता</span>“2020 से अब तक, क्या बिटकॉइन के सभी ट्रांसफ़रों में छोटे ट्रांसफ़रों का हिस्सा बढ़ा है या घटा है?”
- **F10** (major, segment 41): “गोल मानों” is a literal calque that does not clearly convey round monetary amounts to a general Hindi reader.  
  Proposed fix: <span class="who">शोधकर्ता</span>“क्या बिटकॉइन की राशियाँ दूसरी मुद्राओं की राउंड फ़िगर वाली राशियों की तुलना में डॉलर की राउंड फ़िगर वाली राशियों के ज़्यादा करीब होती हैं?”
- **F11** (major, segment 45): “कमीशन किए गए शोध प्रश्न” does not clearly identify research commissioned by a client; “कमीशन” can instead suggest a brokerage fee.  
  Proposed fix: नमूना रिपोर्ट · ग्राहक द्वारा कराए गए शोध के एक प्रश्न का उदाहरण
- **F12** (critical, segment 49): “बहु-कुंजी लॉक लगभग 1 बिटकॉइन तक बढ़े” can be read as an increase in the number of locks. The finding concerns the proportion of coins with a multi-key lock as coin size increases.  
  Proposed fix: सिक्कों का आकार बिटकॉइन में मापने पर, बहु-कुंजी लॉक वाले सिक्कों का अनुपात लगभग 1 बिटकॉइन के आकार तक बढ़ा और फिर लगभग स्थिर रहा।
- **F13** (major, segment 58): “द इकोनॉमिक नोड” transliterates a proper name the glossary requires to remain in English.  
  Proposed fix: The Economic Node एक अमेरिकी कारोबार है।
- **F14** (major, segment 63): “कमीशन शोध” and “कमीशन किया गया था” do not clearly identify the category covered by the publication rule or what the published work discloses: that a client commissioned the research.  
  Proposed fix: For the opening sentence, use “सार्वजनिक रूप से उपलब्ध डेटा, जिसमें सार्वजनिक ब्लॉकचेन भी शामिल है, का उपयोग करके ग्राहक के लिए अनुबंध के तहत किया गया शोध, नतीजा चाहे जो भी हो, डिलीवरी के छह महीने बाद प्रकाशित होता है।” For the disclosure clause, use “प्रकाशित शोध में केवल इतना बताया जाता है कि उसे किसी ग्राहक ने कराया था और उसकी डिलीवरी किस तारीख़ को हुई थी।”
- **F15** (critical, segment 63): In “परिणाम का हवाला सार्वजनिक रूप से पहले देता या उपयोग करता है,” it is unclear whether “सार्वजनिक रूप से पहले” applies to use as well as citation. In “सार्वजनिक रूप से कहते हैं कि आपने यह काम कमीशन किया था या उसका हवाला देते हैं,” the separate trigger of publicly citing the work is likewise obscured.  
  Proposed fix: Use “यदि क्लाइंट छह महीने पूरे होने से पहले सार्वजनिक रूप से परिणाम का हवाला देता है या सार्वजनिक रूप से उसका उपयोग करता है, तो हम उसे तुरंत प्रकाशित कर देते हैं।” For the final sentence, use “यदि आप सार्वजनिक रूप से बताते हैं कि आपने यह शोध कराया था, या सार्वजनिक रूप से इस काम का हवाला देते हैं, तो हम आपकी भागीदारी गोपनीय नहीं रख सकते।”
- **F16** (critical, segment 64): “काफ़ी हद तक निर्भर” suggests that the confidential data must account for a large part of the investigation. The English makes confidentiality depend on whether the reliance is material, even if the data is used in only one important part.  
  Proposed fix: <strong>निजी क्लाइंट डेटा से शोध।</strong> जब क्लाइंट का दिया गोपनीय डेटा किसी जाँच का महत्वपूर्ण आधार हो, तो रिपोर्ट और उसके निष्कर्ष निजी रहते हैं।
- **F17** (major, segment 67): “कमीशन किए गए शोध” obscures the distinction between private advisory work and research commissioned by a client.  
  Proposed fix: सलाह का यह काम ग्राहक के लिए अनुबंध के तहत किए जाने वाले शोध से अलग है और हमारे प्रकाशित निष्कर्षों को नहीं बदलता।
- **F18** (major, segment 68): “आश्वासन राय” is an unclear compound for the professional assurance opinion excluded by the English.  
  Proposed fix: यह काम ऑडिट, प्रमाणन, पेशेवर आश्वासन संबंधी राय या रेटिंग नहीं है।
- **F19** (critical, segment 68): “यह नहीं बताते कि किसी पते के पीछे कौन है” promises only not to disclose an identity. The English says the service does not identify who is behind an address.  
  Proposed fix: हम किसी पते के पीछे मौजूद व्यक्ति या इकाई की पहचान नहीं करते।
- **F20** (major, segment 69): “द इकोनॉमिक नोड” changes the required name, and “देखने वाला स्वतंत्र शोध” does not clearly say that the project conducts independent research into Bitcoin as an economic system.  
  Proposed fix: <strong>हम कौन हैं।</strong> The Economic Node बिटकॉइन का एक आर्थिक प्रणाली के रूप में स्वतंत्र अध्ययन करता है।
- **F21** (major, segment 74): “काफ़ी अलग प्रश्न” suggests a large difference rather than one that matters to the agreed work. That distinction determines whether a separate scope is required.  
  Proposed fix: अगर प्रश्न में काम के लिहाज़ से कोई महत्वपूर्ण अंतर हो, तो उसके लिए अलग दायरा तय किया जाता है।
- **F22** (major, segment 96): “मापों का एक सीमित समूह” again drops the tight boundary on the set of measures promised for the focused analysis.  
  Proposed fix: एक परिभाषित प्रश्न, एक बताई गई पद्धति, और मापों का एक ऐसा समूह जिसका दायरा सख़्ती से सीमित है
- **F23** (critical, segment 104): “शोधन क्षमता” on its own can mean purification or processing capacity. It does not clearly retain the exclusion of a review of a company's solvency.  
  Proposed fix: हम किसी कंपनी की वित्तीय देनदारियाँ चुकाने की क्षमता या उसके रिज़र्व की समीक्षा नहीं करते।

## Could not verify

Nothing listed.
