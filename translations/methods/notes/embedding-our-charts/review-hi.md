# Translation review: /hi/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `2f6085407b06983d5a60c43aebfc8e27051b317a5397e02c5c4ef3dfe359ad5f`; 15456 tokens in, 4242 out; about $0.07.

## Verdict

Only after the fixes below. The Hindi drops an approximation, shifts what the chart is said to show, and makes several reuse instructions less clear than the English.

## Findings

- **F1** (major, segment 1): “वेबसाइट या स्लाइड में इस्तेमाल हो सकते हैं?” drops “your website” and reads more like a question about technical compatibility than about whether readers may reuse the charts.  
  Proposed fix: क्या आप हमारे चार्ट अपनी वेबसाइट पर या स्लाइड में इस्तेमाल कर सकते हैं?
- **F2** (major, segment 4): “वेबसाइट या स्लाइड में इस्तेमाल हो सकते हैं?” repeats the title’s shift from the reader’s permission to reuse the charts to the charts’ technical usability.  
  Proposed fix: क्या आप हमारे चार्ट अपनी वेबसाइट पर या स्लाइड में इस्तेमाल कर सकते हैं?
- **F3** (major, segment 9): “क्या कुछ bitcoin में आँका जाता है” asks whether something is assessed or valued in bitcoin, not whether its price is set in bitcoin.  
  Proposed fix: Replace the bracketed title translation with [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F4** (major, segment 25): “Markdown ब्लॉक छापती है” can be read as sending the block to a printer. The script returns the Markdown as text output.  
  Proposed fix: Python की केवल मानक लाइब्रेरी इस्तेमाल करने वाली यह छोटी स्क्रिप्ट <code>charts.json</code> के हर चार्ट के लिए तैयार Markdown ब्लॉक आउटपुट में देती है:
- **F5** (critical, segment 29): “वे सामान्य मुख्य पाठ के आकार की होती हैं” drops “about” and states the size comparison as exact.  
  Proposed fix: तस्वीर को छह इंच चौड़ा छापने पर, उन पंक्तियों के अक्षर लगभग उसी आकार के होते हैं जैसे सामान्य मुख्य पाठ के अक्षर।
- **F6** (major, segment 31): “जैसी आपने पोस्ट करते समय थी” is grammatically broken and obscures the condition: the image must stay exactly as it was when the reader posted it.  
  Proposed fix: संस्करण उसके फ़ाइल नाम में है और कार्ड कभी नहीं बदलता, इसलिए यह उन जगहों के लिए ठीक है जहाँ छवि को ठीक वैसा ही बनाए रखना हो जैसा उसका रूप पोस्ट किए जाने के समय था।
- **F7** (critical, segment 35): “जिन आउटपुट की राशि … गोल संख्या होती है, उनमें गिरावट आई है” makes the qualifying outputs themselves the subject of the decline and can be read as a drop in their count. The English names bitcoin-round amounts but does not specify a count or share in this sentence.  
  Proposed fix: अध्ययन का मुख्य चार्ट उन राशियों में गिरावट दिखाता है जो बिटकॉइन में व्यक्त करने पर गोल संख्याएँ होती हैं
- **F8** (major, segment 35): “अध्ययन का श्रेय दें” can mean giving credit for the study. The instruction is to credit the study itself as the source of the data.  
  Proposed fix: अध्ययन को डेटा का स्रोत बताकर श्रेय दें
- **F9** (major, segment 38): “क्या कुछ bitcoin में आँका जाता है” repeats the shift from setting prices to assessing value.  
  Proposed fix: Replace the bracketed title translation with [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सभी कीमतें डॉलर में तय होती हैं?]
- **F10** (major, segment 53): The bracketed citation title repeats the shift away from whether readers may reuse the charts and needs to match the corrected page title.  
  Proposed fix: Replace only the bracketed Hindi title with [क्या आप हमारे चार्ट अपनी वेबसाइट पर या स्लाइड में इस्तेमाल कर सकते हैं?]

## Could not verify

- The exact measure behind “bitcoin-round amounts falling” in segment 35: the supplied text does not identify whether the chart plots a count, a share, or another measure.
- Whether the Hindi caveat quoted in segment 35 matches the wording on the linked study’s Hindi page, which was not supplied.

## Minimal-diff review, 2026-12-28

Segments [29, 35] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The translation should make clear that the credit lines are part of the image, that the chart does not show the amounts themselves getting smaller, and that the study should be cited as the data source.

- **F11** (major, segment 29): “जिसके नीचे तीनों श्रेय पंक्तियाँ पूरी दिखती हैं” can mean that the credit lines appear separately below the image. All three lines are included in full at the bottom of the image itself.  
  Proposed fix: जिसमें सबसे नीचे तीनों श्रेय पंक्तियाँ पूरी दिखाई देती हैं
- **F12** (critical, segment 35): “बिटकॉइन में गोल राशियों को गिरते दिखाता है” reads as though the amounts themselves got smaller. The chart shows that amounts that are round in bitcoin became less common.  
  Proposed fix: अध्ययन का मुख्य चार्ट दिखाता है कि बिटकॉइन में गोल संख्याओं वाली राशियाँ पहले की तुलना में कम देखने को मिलीं
- **F13** (major, segment 35): “अध्ययन का श्रेय दें” reads as an instruction to give someone credit for the study. The instruction is to identify the study as the source of the data.  
  Proposed fix: डेटा के स्रोत के रूप में अध्ययन का हवाला दें
