# Translation review: /hi/methods/notes/how-to-use-our-data/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7b569a6905d0d47226dbb2aa0134f8a8cddfd2a2b0da462a0d933d5a1d24978b`; 16689 tokens in, 5351 out; about $0.09.

## Verdict

Only after the fixes below. The Hindi should identify the downloadable data more clearly, preserve the distinction between setting a price and estimating a value, and make the calculation and its limitations clear to a general reader.

## Findings

- **F1** (major, segment 1): In the standalone title, “अध्ययन के पीछे की संख्याएँ” is a literal calque that does not clearly identify the downloadable material as the data the study used. Use the corrected Hindi title in the citation in segment 62 as well.  
  Proposed fix: क्या आप किसी अध्ययन में इस्तेमाल किए गए आँकड़े डाउनलोड कर सकते हैं?
- **F2** (major, segment 2): In the standalone description, “अध्ययन के पीछे की संख्याएँ” obscures that these are the study's underlying data, and “अपने सवाल आज़माएँ” does not clearly tell readers that they can use the data to investigate their own questions.  
  Proposed fix: किसी बिटकॉइन अध्ययन में इस्तेमाल किए गए आँकड़े खुद देखें: उसका डेटा डाउनलोड करें, कुछ पंक्तियों में किसी प्रकाशित निष्कर्ष की गणना दोहराएँ और उसी डेटा से अपने सवालों की पड़ताल करें।
- **F3** (major, segment 4): The page heading repeats “अध्ययन के पीछे की संख्याएँ,” which does not clearly name what readers can download.  
  Proposed fix: क्या आप किसी अध्ययन में इस्तेमाल किए गए आँकड़े डाउनलोड कर सकते हैं?
- **F4** (major, segment 6): “bitcoin में आँका जाता है” suggests estimating value in bitcoin rather than setting a price in bitcoin. In the spreadsheet instruction, “पंक्तियाँ छाँटें” can also mean sorting the rows rather than selecting only the rows to sum.  
  Proposed fix: <b>उदाहरण के लिए:</b> <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?] में इस्तेमाल की गई फ़ाइल में हर दिन के लिए एक पंक्ति है। स्प्रेडशीट में सिर्फ़ 2025 की छोटी राशियों वाली पंक्तियाँ चुनें, तीन कॉलमों का योग निकालें और एक छोटा-सा हिसाब करें। आपको 3.9% मिलेगा, वही आँकड़ा जो अध्ययन में दिया गया है।
- **F5** (major, segment 9): “निष्कर्ष … दोबारा कैसे बनाएँ” reads as creating the conclusion again rather than reproducing it from the data, and “उसे आगे कैसे ले जाएँ” leaves it unclear what readers can investigate further. The cited title again uses “आँका” for “priced.”  
  Proposed fix: यह नोट हमारे अध्ययन <a href="/research/does-anyone-price-in-bitcoin/">Is anything priced in bitcoin, or is it all dollars?</a> [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?] का उदाहरण लेकर बताता है कि डेटा कैसे लोड करें, किसी प्रकाशित निष्कर्ष की गणना कुछ पंक्तियों में कैसे दोहराएँ और उसी डेटा से आगे की पड़ताल कैसे करें।
- **F6** (major, segment 14): “डेटा बातचीत में कैसे समझाया जाए” can read as instructions for explaining the data yourself. The English says the guide shows how to get the data explained to you in conversation.  
  Proposed fix: और <a href="/methods/notes/asking-an-ai-about-a-study/">AI मार्गदर्शिका</a> बताती है कि बातचीत के दौरान किसी AI सहायक से अध्ययन का डेटा समझाने के लिए कैसे कहें।
- **F7** (major, segment 16): In the cited title, “bitcoin में आँका जाता है” denotes valuation rather than setting prices and changes the question the linked study asks.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?]
- **F8** (major, segment 25): “10,000 sats” is the first use of “sats,” but it lacks the required definition. A reader unfamiliar with bitcoin cannot tell what unit the two thresholds use.  
  Proposed fix: एक sat, यानी एक बिटकॉइन का सौ मिलियनवाँ हिस्सा, यहाँ इस्तेमाल की गई इकाई है। “10,000 sats का गुणज” निकालने के लिए 10,000 और उससे ऊपर के कॉलमों का योग लें; “1,000 sats का गुणज” निकालने के लिए उस योग में <code>btc_round_1000</code> भी जोड़ें।
- **F9** (major, segment 26): “डॉलर में गोलाई को … समायोजित किया जाता है” can sound as if the amounts are first rounded and that rounding is then adjusted. The correction applies to the measured share, not to the amounts.  
  Proposed fix: डॉलर में गोल राशियों का हिस्सा निकालते समय संयोग का असर घटाया जाता है: शुद्ध हिस्सा <code>(usd_near − usd_bg / 2) / n</code> है, क्योंकि कुछ राशियाँ महज़ संयोग से डॉलर में किसी गोल आँकड़े के करीब होती हैं।
- **F10** (major, segment 43): “डेटा को नए तरीके से बाँटकर” makes the exploratory warning sound limited to repartitioning the data, though it also applies to choosing a different subset. “पुष्टि वाले रन” does not clearly say that the tests were fixed before the analysis used for confirmation.  
  Proposed fix: <b>डेटा के किसी नए हिस्से या समूह पर किया गया विश्लेषण अन्वेषणात्मक होता है।</b> पुष्टि के लिए विश्लेषण चलाने से पहले ही अध्ययन के परीक्षण तय कर लिए गए थे।
- **F11** (major, segment 44): “चेंज समेत” can be mistaken for including changes to the data rather than outputs that return bitcoin to the sender. “Lightning” lacks its required first-use gloss, and “कस्टोडियल खातों” leaves a general reader without a clear description of the other kind of payment the table cannot see.  
  Proposed fix: तालिका आउटपुट गिनती है, जिनमें चेंज (भेजने वाले को लौटाई गई राशि) वाले आउटपुट भी शामिल हैं। वह उनका मूल्य दिन के समापन भाव से निकालती है। तालिका में Lightning (बिटकॉइन की ब्लॉकचेन के बाहर भुगतान का नेटवर्क) पर हुए भुगतान नहीं दिखते। ऐसे खातों के भीतर हुए भुगतान भी नहीं दिखते जिनमें कोई सेवा उपयोगकर्ता की ओर से बिटकॉइन रखती है।
- **F12** (major, segment 47): The cited title uses “bitcoin में आँका जाता है,” changing the linked study's question from how prices are set to how things are valued.  
  Proposed fix: [क्या किसी चीज़ की कीमत बिटकॉइन में तय होती है, या सारी कीमतें डॉलर में तय होती हैं?]

## Could not verify

- The exact Hindi heading corresponding to “What it doesn't show” in segment 44, and the established Hindi titles of the linked pages, were not supplied. Their wording must match the destination pages.
- The code blocks introduced by the Python, DuckDB and R instructions were not included, so their text could not be compared.
