# Translation review: /hi/methods/notes/why-we-timestamp-protocols/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `df9b8f75b5a53a85b3af5c6e95d43e1c2a582819c45b825ea1125ef33fde3321`; 16680 tokens in, 4046 out; about $0.07.

## Verdict

Only after the fixes below. The standalone description obscures when the tests are written down, the envelope analogy loses the seal, and the translated study titles blur the distinction between prices and other values, and between moving bitcoin and paying someone.

## Findings

- **F1** (major, segment 2): The standalone description uses “पुष्टि वाले रन,” an unexplained technical phrase. The reader should be able to tell that the tests are written down before they are run to check the result.  
  Proposed fix: हम हर अध्ययन में नतीजे की पुष्टि के लिए परीक्षण चलाने से पहले उनका विवरण क्यों लिखते हैं और बिटकॉइन के सार्वजनिक रिकॉर्ड की मदद से उस लिखित विवरण पर टाइमस्टैम्प क्यों लगाते हैं, इससे क्या साबित होता है और हम कहाँ चूके हैं।
- **F2** (major, segment 6): “लिफ़ाफ़े में बंद करते हैं” can mean merely closing the envelope. The English specifically says it is sealed, which matters to the analogy. Both sealing and independent date-stamping happen before the match.  
  Proposed fix: <b>उदाहरण के लिए:</b> सोचिए कि मैच से पहले आप अपनी भविष्यवाणी एक लिफ़ाफ़े में रखकर उसे सील कर देते हैं और उस पर तारीख की मुहर ऐसे व्यक्ति से लगवाते हैं जिस पर किसी भी पक्ष का नियंत्रण नहीं है। हमारे पहले अध्ययनों की योजनाएँ दिसंबर 2026 में, उनके अंतिम परीक्षण चलाए जाने से पहले, इसी तरह दर्ज की गई थीं।
- **F3** (major, segment 11): “शोर को एक "निष्कर्ष" में बदल सकते हैं” uses the ordinary Hindi word for audible noise without making clear that it means chance variation in the data.  
  Proposed fix: हर चुनाव अपने आप में उचित ठहराया जा सकता है; लेकिन ये चुनाव मिलकर डेटा में संयोग से दिखे किसी पैटर्न को ‘निष्कर्ष’ जैसा दिखा सकते हैं।
- **F4** (major, segment 38): “क्या कुछ भी बिटकॉइन में तय होता है” does not say what is set in bitcoin. The cited title asks specifically about prices.  
  Proposed fix: Replace the bracketed translation after the study link with “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]”.
- **F5** (major, segment 39): “खर्च होता है” can be read as bitcoin being used for purchases. This is the first use of “spent” on the page, and it lacks the required gloss distinguishing movement on the blockchain from payment.  
  Proposed fix: After the unchanged study link, use “[क्या बिटकॉइन पहले की तुलना में ज़्यादा खर्च होता है या कम?] (‘खर्च होना’ यानी बिटकॉइन की ब्लॉकचेन पर आगे भेजा जाना, ज़रूरी नहीं कि किसी को भुगतान किया गया हो), इस मानक पर खरा नहीं उतरा।”
- **F6** (major, segment 45): The repeated bracketed title “क्या कुछ भी बिटकॉइन में तय होता है” again omits that the question is about prices.  
  Proposed fix: Replace the bracketed translation after the study link with “[क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]”.

## Could not verify

- The official Hindi titles on the linked study pages were not supplied, so I could not check whether the bracketed titles match them.
- The two OpenTimestamps commands introduced in segment 26 were not included, so I could not check whether they were preserved.

## Minimal-diff review, 2026-12-28

Segments [19, 39, 42] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Yes. Segments 19, 39, and 42 are faithful enough to publish as part of the labelled Hindi translation. No critical or major fixes are needed.

None.
