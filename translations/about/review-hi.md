# Translation review: /hi/about/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `a0c60ac1adff0961c7533214366d9cb34601cc52dbe88acc931e580eff8b7f4e`; 12004 tokens in, 3629 out; about $0.03.

## Verdict

Only after the fixes below. The translation should make clear where the evidence comes from, explain what is fixed before the confirmation tests are run, and preserve the scope of the commissioned work and published material offered.

## Findings

- **F1** (major, segment 10): “Bitcoin के प्रमाण” can read as evidence for Bitcoin rather than evidence drawn from it. “व्यापक अर्थशास्त्र” can sound like the name of a field rather than economics beyond Bitcoin.  
  Proposed fix: हर अध्ययन तीन बातों को अलग रखता है: Bitcoin से मिले प्रमाण क्या स्थापित करते हैं, उनसे Bitcoin के दायरे से बाहर अर्थशास्त्र के लिए क्या संकेत मिल सकते हैं, और किन बातों को कहने से पहले हमें दूसरी मौद्रिक व्यवस्थाओं से प्रमाण चाहिए होंगे।
- **F2** (major, segment 15): “पुष्टि वाले रन” leaves it unclear what is being run. This obscures the distinction between deciding on the tests and running them to confirm a result.  
  Proposed fix: <b>जाँचे जा सकने वाले तरीके</b><span>पुष्टि के लिए परीक्षण चलाने से पहले उन्हें तय किया जाता है; फिर अलग AI समीक्षक उन परीक्षणों पर सवाल उठाते हैं।</span>
- **F3** (major, segment 27): “रन शुरू होने से पहले,” “पुष्टि वाले रन,” and “रन से पहले आया या बाद में” obscure the reference event for both safeguards: running the tests to confirm a result.  
  Proposed fix: <b>परीक्षण चलाने से पहले तय किए जाते हैं।</b> हर अध्ययन का प्रोटोकॉल पुष्टि के लिए परीक्षण चलाने से पहले तय किया जाता है और अध्ययन के साथ प्रकाशित होता है। अगर प्रोटोकॉल पर Bitcoin में टाइमस्टैम्प भी लगाया गया था, तो प्रमाण बताता है कि वह कब लगाया गया था; <a href="/methods/timestamps/">टाइमस्टैम्प रिकॉर्ड</a> हमारे द्वारा फ़्रीज़ किए गए हर प्रोटोकॉल को सूचीबद्ध करता है और बताता है कि उसका टाइमस्टैम्प पुष्टि के लिए परीक्षण चलाने से पहले का है या बाद का। <a href="/methods/">हमारे तरीके</a> बताते हैं कि किसी टाइमस्टैम्प को कैसे सत्यापित करें।
- **F4** (major, segment 36): “ग्राहकों द्वारा कमीशन की गई जाँचें” explicitly limits who commissions the investigations to clients; the English does not specify who commissions them.  
  Proposed fix: ऐसी जाँचें जिनका काम उसे सौंपा जाता है
- **F5** (major, segment 36): “चुने हुए डेटा-अंश” can suggest that the project supplies extracts of underlying data. The English specifies extracts of its published measures.  
  Proposed fix: साथ ही किसी संगठन के अपने उपयोग के लिए The Economic Node के प्रकाशित मापों के अंश एक बार उपलब्ध कराना।

## Could not verify

- Segment 33: The English does not resolve whether “Bitcoin and technology companies” means bitcoin itself plus technology companies, or Bitcoin companies plus technology companies. The Hindi also allows both readings.
