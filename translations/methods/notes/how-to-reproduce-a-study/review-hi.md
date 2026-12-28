# Translation review: /hi/methods/notes/how-to-reproduce-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `95a2dc47df4452f6948666a28b52275a9b530f369377294a7aea20ca0c13735b`; 15884 tokens in, 4873 out; about $0.08.

## Verdict

Only after the fixes below. The Hindi needs to preserve the exact-match claim, keep the weekly detection claim conditional, and correct several references and instructions before publication as a labelled translation.

## Findings

- **F1** (critical, segment 6): “हमारी प्रतियों जैसी ही” can mean that the copies look alike. The English says the script checks whether the copies are identical.  
  Proposed fix: फिर वह आपके कंप्यूटर पर बारहों को दोबारा बनाती है और बताती है कि आपकी प्रतियाँ हमारी प्रतियों से हूबहू मेल खाती हैं या नहीं।
- **F2** (major, segment 6): “bitcoin में आँका जाता है” asks whether something is valued in bitcoin, not whether its price is set in bitcoin.  
  Proposed fix: Replace the bracketed title translation with “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]”.
- **F3** (major, segment 9): “bitcoin में आँका जाता है” changes the cited study's question from what currency prices are set in to what currency is used to assess value.  
  Proposed fix: Replace the bracketed title translation with “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]”.
- **F4** (major, segment 10): “फ़ाइलों से जुड़ा है” says the page is associated with the files, rather than telling readers that the page provides links they can follow.  
  Proposed fix: हर अध्ययन की सामग्री वाले पेज पर उसके कोड, डेटा और प्रकाशित नतीजों की फ़ाइलों के लिंक दिए गए हैं
- **F5** (major, segment 10): The quoted section name “हम वही जाँच चलाते हैं” does not match the actual heading in segment 28.  
  Proposed fix: Use “हम भी वही जाँच चलाते हैं” as the quoted section name.
- **F6** (major, segment 10): “नीचे के चरणों में अपना साथ देने” offers vague assistance and drops the instruction that the AI assistant can guide the reader through the steps.  
  Proposed fix: आप किसी AI सहायक से नीचे दिए गए चरण एक-एक करके समझाने को कह सकते हैं
- **F7** (major, segment 15): “स्वतंत्र पुनरावृत्ति का विवरण” narrows what the page explains how to submit to a description. In the English, “one” refers to the independent replication itself.  
  Proposed fix: हमारा <a href="/challenge/">आपत्ति पेज</a> बताता है कि अपनी स्वतंत्र पुनरावृत्ति हमें कैसे भेजें।
- **F8** (critical, segment 26): “यह प्रमाण कि प्रोटोकॉल कब तय हुआ था” presents the material as proof of when the protocol was fixed. The English calls it evidence.  
  Proposed fix: यह स्क्रिप्ट जिस प्रोटोकॉल को लागू करती है, वह और उसे तय किए जाने के समय का साक्ष्य उसी सामग्री में हैं
- **F9** (critical, segment 29): “पकड़ में आ जाएगा” turns “would be caught” into a future assurance. The English states what would happen if a published chart stopped rebuilding.  
  Proposed fix: इसलिए अगर कोई प्रकाशित चार्ट दोबारा बनना बंद हो जाता, तो एक सप्ताह के भीतर इसका पता चल जाता।
- **F10** (major, segment 34): “इसे आगे पढ़ें” can tell readers to continue reading the current text, rather than to read the linked study next.  
  Proposed fix: <b>इसके बाद यह पढ़ें:</b>
- **F11** (major, segment 34): “bitcoin में आँका जाता है” describes assessing value in bitcoin rather than setting prices in bitcoin.  
  Proposed fix: Replace the bracketed title translation with “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]”.
- **F12** (major, segment 47): “हर प्रकाशन के साथ” can mean that this guide is listed again whenever something is published. The English says it is listed alongside all the other publications.  
  Proposed fix: बाकी सभी प्रकाशनों के साथ <a href="/research/#methods-notes">शोध रजिस्टर</a> में सूचीबद्ध

## Could not verify

- Whether the Hindi titles in square brackets match the titles used on the linked Hindi pages; those pages were not supplied.

## Minimal-diff review, 2026-12-28

Segments [6, 26, 29] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. The Hindi study title asks about valuation rather than the currency in which prices are set.

- **F13** (major, segment 6): “क्या कुछ bitcoin में आँका जाता है” can mean “is anything valued or assessed in bitcoin?” The English asks whether prices are set in bitcoin rather than in dollars.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
