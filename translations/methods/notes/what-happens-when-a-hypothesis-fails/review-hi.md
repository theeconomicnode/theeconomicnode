# Translation review: /hi/methods/notes/what-happens-when-a-hypothesis-fails/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `050cbfcb51546dbcec3acf0276a7e813fb89950e116799471dbd85d676f43db1`; 8252 tokens in, 2672 out; about $0.02.

## Verdict

Only after the fixes below. The description drops the comparison that defines a narrower result and omits why the reporting practices matter. The coin-size example also needs to identify the test unambiguously as the study’s first frozen test.

## Findings

- **F1** (major, segment 2): “केवल सीमित रूप में सही” and “सीमित दावों” describe results and claims as limited, but omit the comparison with the original prediction. The description also leaves out “and why they matter.”  
  Proposed fix: हमारे Bitcoin अध्ययन उन पूर्वानुमानों को कैसे संभालते हैं जो सही नहीं निकले या केवल अधिक सीमित रूप में सही निकले: तय निर्णय नियम, शून्य परिणामों (null) और अधिक सीमित दावों का प्रकाशन, और ये क्यों मायने रखते हैं।
- **F2** (major, segment 16): “इसके पहले फ़्रीज़ किए गए परीक्षण” can mean a test frozen earlier, rather than the study’s first frozen test.  
  Proposed fix: इस अध्ययन में जिस परीक्षण को सबसे पहले फ़्रीज़ किया गया था, उसमें bitcoin के लिए भी यही पूर्वानुमान था: छोटे आकार के कॉइन बड़े आकार के कॉइन की तुलना में अधिक बार खर्च होंगे।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [1, 4, 5, 6, 8, 18, 22, 34, 40, 41, 49] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The Hindi needs to preserve the rule for publishing results regardless of outcome, describe the dollar and bitcoin comparisons as measurements of recorded amounts, and use the fixed terminology for bitcoin coins.

- **F3** (major, segment 5): “दोनों स्थितियों में” can be read as covering only right and wrong predictions, leaving the explicitly mentioned unclear outcome outside the publication rule.  
  Proposed fix: परिणाम जो भी हो, हम उसे प्रकाशित करते हैं।
- **F4** (major, segment 5): “क्या सही, गलत या अस्पष्ट माना जाता” reads like an unfinished statement about customary classification. The English says the team writes down in advance what result will count in each category.  
  Proposed fix: हर परीक्षण से पहले हम लिख लेते हैं कि हमें किस परिणाम की उम्मीद है और किस परिणाम पर पूर्वानुमान को सही, गलत या अस्पष्ट माना जाएगा।
- **F5** (major, segment 6): “बड़ी राशियों में bitcoin छोटी राशियों के bitcoin की तुलना में” obscures that the comparison is between how often large and small amounts were moved. The explanation also introduces “चेन” without the required first-use gloss.  
  Proposed fix: डेटा में इसका उलटा दिखा: बिटकॉइन की बड़ी राशियाँ छोटी राशियों की तुलना में अधिक बार खर्च हुईं (यानी चेन—बिटकॉइन के सार्वजनिक लेनदेन रिकॉर्ड—पर आगे भेजी गईं; ज़रूरी नहीं कि किसी को भुगतान हुआ हो)।
- **F6** (major, segment 18): The bracketed title uses “कॉइन” instead of the fixed term “सिक्के” and renders “move faster” as “ज़्यादा तेज़ी से खर्च होते हैं,” which can be read as faster payment rather than faster movement.  
  Proposed fix: [बिटकॉइन के बड़े सिक्के ज़्यादा जल्दी आगे भेजे जाते हैं, लेकिन अंतर घटा है]
- **F7** (major, segment 18): “इसके पहले फ़्रीज़ किए गए परीक्षण” can mean a previously frozen test rather than the first frozen test. “छोटे आकार के कॉइन” also uses the wrong fixed term and can suggest physical size rather than the amount in each separate piece of bitcoin.  
  Proposed fix: इस अध्ययन में सबसे पहले फ़्रीज़ किए गए परीक्षण का पूर्वानुमान था कि बिटकॉइन में भी यही होगा: कम राशि वाले सिक्के (बिटकॉइन के अलग-अलग हिस्से) ज़्यादा राशि वाले सिक्कों की तुलना में अधिक बार खर्च होंगे।
- **F8** (major, segment 22): In the bracketed title, “bitcoin में आँका जाता है” can mean being valued or appraised in bitcoin. “Priced in bitcoin” specifically asks what currency prices are set in.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F9** (critical, segment 22): “राउंड होती हैं,” “डॉलर की गोलाई आगे है,” and “bitcoin अब भी आगे है” obscure what was measured. The study counts how often recorded amounts are round in each currency, not how often someone rounds them. Which currency leads among small outputs in 2025 depends on the bitcoin threshold.  
  Proposed fix: में पूछा गया कि क्या छोटी ऑन-चेन राशियों में अब गोल संख्याएँ बिटकॉइन की तुलना में डॉलर में अधिक बार दिखती हैं। जवाब इस पर निर्भर करता है कि किसी राशि को बिटकॉइन में कब गोल माना जाए। अगर बिटकॉइन में गोल राशि की कसौटी 10,000 sats (एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है) के ठीक गुणज हैं, तो 2025 के छोटे आउटपुट में डॉलर में गोल राशियाँ अधिक बार दिखती हैं। 1,000 sats के गुणजों वाली अधिक बारीक कसौटी पर बिटकॉइन में गोल राशियाँ अब भी अधिक बार दिखती हैं।
- **F10** (major, segment 34): The bracketed title uses the correct “सिक्के,” but “ज़्यादा तेज़ी से खर्च होते हैं” still suggests faster spending or payment, rather than the faster movement named in the English title.  
  Proposed fix: [बिटकॉइन के बड़े सिक्के ज़्यादा जल्दी आगे भेजे जाते हैं, लेकिन अंतर घटा है]
