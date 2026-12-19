# Translation review: /hi/research/when-bitcoin-blocks-come-slower-fees-rise/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `8fb9386bc833263b3b6abae5e614af2c2c5492496ff38d08c44998a52c6f1652`; 29484 tokens in, 7514 out; about $0.07.

## Verdict

Only after the fixes below. The Hindi preserves the main historical finding, but some passages change how the study qualifies its conclusions, describes its tests, or states what the data cannot establish.

## Findings

- **F1** (major, segment 2): “भरावट और पूल संकेंद्रण का असर: अनसुलझा” frames the question as what effect fullness and concentration have. The English leaves open whether either changes the fee response at all.  
  Proposed fix: ब्लॉकों की भरावट और माइनिंग पूलों का संकेंद्रण: दोनों सवाल अनसुलझे हैं।
- **F2** (critical, segment 85): “ऐसा करने वाला कोई एक पूल … दिखे” makes the limitation sound like an inability to identify a pool. The English says the aggregate figures might not show that an individual pool withheld space at all.  
  Proposed fix: यह नहीं दिखा सकता कि पूल कभी जगह नहीं रोकते, और अगर कोई एक पूल जगह रोकता भी हो, तो ज़रूरी नहीं कि उसका असर इन कुल आँकड़ों में दिखे।
- **F3** (critical, segment 87): “(यह विश्लेषण इसे बिल्कुल स्थापित नहीं करता)” adds an emphatic disclaimer absent from the English. The source says the estimate does not show either that fees could not respond or that the floor caused the flat result.  
  Proposed fix: इससे न तो यह पता चलता है कि शुल्क प्रतिक्रिया नहीं दे सकते थे, न यह कि न्यूनतम शुल्क सीमा के कारण प्रतिक्रिया सपाट रही।
- **F4** (critical, segment 101): “उन ब्लॉकों को पूलों से जोड़ने के दो परिदृश्यों” describes matching unidentified blocks to pools. The two scenarios instead count those blocks as coming from separate miners or from one separate miner.  
  Proposed fix: यह अध्ययन 2016 से 2024 तक की हर दो सप्ताह की अवधि में शुल्क बाज़ार के तीन बिंदुओं पर आपूर्ति–शुल्क संबंध मापता है। जिन ब्लॉकों की पूल पहचान तय नहीं हो सकी, उनके आवंटन के दो परिदृश्यों में यह क्षमता सीमित करने से जुड़े एक मापने योग्य पूर्वानुमान को परखता है: पूल संकेंद्रण अधिक होने पर प्रतिक्रिया ज़्यादा मज़बूत होगी। सवाल अनसुलझा रहा।
- **F5** (critical, segment 116): “बहुत कम गुंजाइश” strengthens “little room” to “very little room.” The possibility marker is preserved, but the degree of constraint is overstated.  
  Proposed fix: बाज़ार के बीच के शुल्क ज़्यादातर न्यूनतम सीमा पर रहे, जहाँ आपूर्ति में बदलाव के प्रति उनकी प्रतिक्रिया की गुंजाइश कम रही हो सकती है।
- **F6** (critical, segment 137): “H2 और H1b उसे स्पष्ट करते हैं” makes the two tests explanations rather than conditions on the conclusion. “जिसके साथ … भी बताया गया है” then presents the cheap-end result as an additional item, rather than as a qualification of the supported relationship.  
  Proposed fix: पहले से तय व्याख्या-नियम के तहत, अगर H3 अनसुलझा रहे तो निष्कर्ष को संबंध और ब्लॉकों की भरावट तक सीमित रखना है, और H2 तथा H1b के नतीजों के अनुसार उसे सीमित या विशिष्ट करना है। H2 समर्थित नहीं है, इसलिए भरावट वाला वाक्य हटा दिया गया है। निष्कर्ष ब्लॉक आपूर्ति और शुल्क दरों के बीच का संबंध है, इस विशेषता के साथ कि सस्ते छोर पर प्रतिक्रिया अधिक मज़बूत थी। सस्ते छोर का यह परिणाम (H1b) पहले से निर्दिष्ट था और परीक्षण में समर्थित रहा। भरावट को निष्कर्ष के रूप में रिपोर्ट नहीं किया गया है।
- **F7** (major, segment 140): “खोजबीन में पहले ही जाँचे जा चुके डेटा पर पहले से तय जाँचें” blurs the distinction between exploring the data and running the pre-specified checks. It also departs from the fixed term for this type of check.  
  Proposed fix: ये पूर्व-निर्धारित जाँचें हैं (पहले से खोजे गए डेटा पर), अलग रखे गए डेटा से पुष्टि नहीं।
- **F8** (critical, segment 146): “मॉडल और सीमाएँ चुनने” can be read, in a paragraph about intervals, as choosing the interval bounds. The English says that resampling does not correct for choosing the model and the decision thresholds after exploration.  
  Proposed fix: उसी ऐतिहासिक डेटा की खोजबीन करने के बाद मॉडल और निर्णय के सीमा-मान चुनने के असर की भरपाई पुनर्नमूनाकरण भी नहीं करता।
- **F9** (critical, segment 150): “प्रतिदिन ब्लॉक के हर लॉग पॉइंट पर” does not clearly identify the denominator as a change in the log of the daily block count between consecutive periods. It can read as a coefficient on the level of block production.  
  Proposed fix: 2016–2024 में, कीमत के प्रतिफल को ध्यान में रखते हुए, लगातार कठिनाई अवधियों के बीच प्रतिदिन आने वाले ब्लॉकों की संख्या में हर लॉग पॉइंट के बदलाव पर ब्लॉक की माध्यिका शुल्क दर में -2.89 लॉग पॉइंट का बदलाव था (-3.62 से -1.82)।
- **F10** (major, segment 152): The status label “अनिर्णीत” differs from “अनसुलझा” in the test table for the same H2 result, making the two displays look as though they use different classifications.  
  Proposed fix: Replace <b>अनिर्णीत</b> with <b>अनसुलझा</b>.
- **F11** (major, segment 153): “अनिर्णीत” in the label and final clause differs from “अनसुलझा” in the test table for the same overall H3 decision.  
  Proposed fix: Use <b>अनसुलझा</b> in the label and “पहले से तय नियम के अनुसार कुल मिलाकर अनसुलझा।” in the final clause.
- **F12** (critical, segment 167): “दोनों मापों पर … विपरीत दिशा … या दोनों पर …” explicitly requires the two bounds to fall in the same category for a “not supported” decision. The English does not explicitly impose that requirement and can also be read as allowing one bound in each of the two listed categories. This affects how a mixed result would be classified.  
  Proposed fix: कुल मिलाकर “संगत” केवल तब जब दोनों सीमाओं के परिणाम जगह सीमित करने के पूर्वानुमान की दिशा में हों और इतने बड़े हों कि मायने रखें; “समर्थित नहीं” केवल तब जब दोनों परिणाम विपरीत दिशा या मायने रखने वाली अंतःक्रिया न होने की श्रेणी में हों; अन्यथा अनसुलझा।
- **F13** (major, segment 182): “एक ही नियंत्रण में आने वाले अलग-अलग पूलों को अलग गिने जाने” adds a specific counting outcome and narrows the limitation. The English says neither scenario accounts for pools under common control, without specifying how those pools were counted.  
  Proposed fix: इन दोनों परिदृश्यों में से कोई भी गलत लेबल वाले टैग या साझा नियंत्रण वाले पूलों का हिसाब नहीं रखता।
- **F14** (critical, segment 186): As in segment 101, “उन ब्लॉकों को पूलों से जोड़ने के दो परिदृश्यों” misstates the assignment scenarios as matching unidentified blocks to pools.  
  Proposed fix: यह अध्ययन 2016 से 2024 तक की हर दो सप्ताह की अवधि में शुल्क बाज़ार के तीन बिंदुओं पर आपूर्ति–शुल्क संबंध मापता है। जिन ब्लॉकों की पूल पहचान तय नहीं हो सकी, उनके आवंटन के दो परिदृश्यों में यह क्षमता सीमित करने से जुड़े एक मापने योग्य पूर्वानुमान को परखता है: पूल संकेंद्रण अधिक होने पर प्रतिक्रिया ज़्यादा मज़बूत होगी। सवाल अनसुलझा रहा।

## Could not verify

- Segment 167: the supplied wording does not establish whether one opposite-direction result and one no-material-interaction result together qualify as “not supported.” The authors should confirm this against the protocol.
- The rendered chart images and linked materials were not supplied. The review covers the provided chart text, alt text and link markup, not the rendered images or the contents of the link destinations.
