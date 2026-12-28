# Translation review: /hi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `ad820d51f05c8294eeb4ebf1b1628b6e1a45e6cc8cac855d1f91b5585e2c6233`; 16678 tokens in, 4404 out; about $0.08.

## Verdict

Only after the fixes below. The Hindi needs to identify the downloadable study data plainly, make the spreadsheet instructions and percentage referents unambiguous, and explain the unfamiliar terms that carry the study’s limitations.

## Findings

- **F1** (major, segment 1): In the standalone title, “अध्ययन के पीछे की संख्याएँ” is a literal calque that does not clearly identify the numbers as the data the study used.  
  Proposed fix: क्या आप किसी अध्ययन में इस्तेमाल किए गए आँकड़े डाउनलोड कर सकते हैं?
- **F2** (major, segment 2): In the standalone description, “अध्ययन के पीछे की संख्याएँ” obscures what readers can inspect, and “अपने सवाल आज़माएँ” suggests trying out the questions rather than investigating them with the data.  
  Proposed fix: बिटकॉइन पर हुए किसी अध्ययन में इस्तेमाल किए गए आँकड़े खुद देखें: उसका डेटा डाउनलोड करें, कुछ पंक्तियों में प्रकाशित निष्कर्ष की गणना दोहराएँ और डेटा की मदद से अपने सवालों की पड़ताल करें।
- **F3** (major, segment 4): The heading repeats “अध्ययन के पीछे की संख्याएँ,” which does not plainly refer to the data used in the study.  
  Proposed fix: क्या आप किसी अध्ययन में इस्तेमाल किए गए आँकड़े डाउनलोड कर सकते हैं?
- **F4** (major, segment 6): “क्या कुछ bitcoin में आँका जाता है” can mean whether things are valued or appraised in bitcoin, rather than whether their prices are set in bitcoin.  
  Proposed fix: Is anything priced in bitcoin, or is it all dollars?</a> [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सबकी कीमत डॉलर में तय होती है?]
- **F5** (major, segment 6): “पंक्तियाँ छाँटें” can be read as sorting rather than filtering spreadsheet rows, and “तीन कॉलमों का योग” can be read as one combined total rather than three separate totals.  
  Proposed fix: स्प्रेडशीट में 2025 की केवल छोटी राशियों वाली पंक्तियाँ चुनें, तीन कॉलमों में से हर एक का योग अलग-अलग निकालें, फिर एक छोटा-सा हिसाब करें। इससे 3.9% मिलेगा, वही आँकड़ा जो अध्ययन में दिया गया है।
- **F6** (major, segment 9): The linked title uses “आँका जाता है,” which can refer to appraisal instead of the currency in which a price is set.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सबकी कीमत डॉलर में तय होती है?]
- **F7** (major, segment 13): The first use of “सिक्कों” lacks the required gloss, so it can suggest whole bitcoins. “सिक्कों का वह हिस्सा जो डॉलर में गोल थे” also leaves unclear that the percentage is by count and that roundness refers to the amounts in dollars.  
  Proposed fix: (<code>usd_near</code> में से <code>usd_bg</code> का आधा घटाएँ) और नतीजे को <code>n</code> से भाग दें। आपको 3.9% मिलना चाहिए: संयोग के लिए समायोजन के बाद, यह उन सिक्कों (बिटकॉइन के अलग-अलग हिस्सों) का प्रतिशत है जिनकी राशि डॉलर में गोल संख्या थी। यही आँकड़ा अध्ययन में दिया गया है।
- **F8** (major, segment 16): The linked title again uses “आँका जाता है,” which can mean appraisal rather than price-setting.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सबकी कीमत डॉलर में तय होती है?]
- **F9** (major, segment 25): The first use of “sats” leaves the unit unexplained in both of the divisibility examples.  
  Proposed fix: Before the first example, add: “एक sat बिटकॉइन का सौ मिलियनवाँ हिस्सा है।”
- **F10** (major, segment 29): “5.6% 1,000 sats के गुणज थे” leaves the subject unstated and can read as though 5.6% itself is a multiple. It is the amount of each qualifying output that is a multiple, and the percentage refers to the same set of outputs.  
  Proposed fix: एक और निष्कर्ष यह है कि उन्हीं आउटपुट में से 5.6% की राशि 1,000 sats का गुणज थी।
- **F11** (major, segment 44): “चेंज समेत” does not tell a general reader that the table includes outputs that send leftover funds back to the sender. “Lightning” also lacks its required first-use gloss, obscuring which payments the table cannot see.  
  Proposed fix: तालिका में सभी आउटपुट गिने जाते हैं, जिनमें चेंज (भेजने वाले को बची हुई राशि लौटाने वाले आउटपुट) भी शामिल हैं। उनका मूल्य दैनिक समापन भाव पर निकाला जाता है। तालिका में Lightning (बिटकॉइन का एक अलग भुगतान नेटवर्क) पर या कस्टोडियल खातों के भीतर किए गए भुगतान दिखाई नहीं देते।
- **F12** (major, segment 47): The linked title again uses “आँका जाता है,” which can mean appraisal rather than price-setting.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सबकी कीमत डॉलर में तय होती है?]
- **F13** (major, segment 60): “हर प्रकाशन के साथ … सूचीबद्ध” can suggest that this guide is listed with each individual publication, rather than that the register lists this guide alongside all other publications.  
  Proposed fix: बाकी सभी प्रकाशनों की तरह, यह मार्गदर्शिका भी <a href="/research/#methods-notes">शोध रजिस्टर</a> में सूचीबद्ध है।

## Could not verify

- The Hindi heading corresponding to “What it doesn't show” is not supplied, so the exact section reference required in segment 44 could not be verified.

## Minimal-diff review, 2026-12-28

Segments [29] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Yes. Segment 29 is faithful enough to publish as a labelled translation.

None.
