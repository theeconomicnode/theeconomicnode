# Translation review: /hi/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `3802cbb0dbf5657aa08e8025121c7dd8a230310a0bddccb229f0ea1c7f88532e`; 15661 tokens in, 6539 out; about $0.10.

## Verdict

Only after the fixes below. The translation obscures when test plans are locked, what the timestamp dates and what readers can verify. It also blurs the separation between the AI systems that do the research and those that challenge it.

## Findings

- **F1** (major, segment 10): “हमारी बात पर भरोसा न करें” tells readers not to trust the project. “Don't take our word” tells them not to accept its claims on its word alone.  
  Proposed fix: सिर्फ़ हमारे कहने पर यक़ीन न करें। तीन चीज़ें जो आप खुद देख सकते हैं
- **F2** (major, segment 20): “निष्कर्ष प्रमाण से तय होते हैं” can read as saying that conclusions are determined by proof, rather than by evidence.  
  Proposed fix: इसके निष्कर्ष साक्ष्य के आधार पर तय होते हैं, किसी ग्राहक के हितों के आधार पर नहीं।
- **F3** (critical, segment 24): “परीक्षण रन से पहले तय” can be read as referring to a “test run” without saying what was fixed. “लिखकर बंद कर दी जाती है” and “बंद की गई हर योजना” suggest closing or discontinuing the plans, not fixing them before the run so they cannot be changed for it.  
  Proposed fix: Use “<b>विश्लेषण चलाने से पहले परीक्षण तय किए जाते हैं।</b> नतीजे की पुष्टि करने वाला विश्लेषण चलाने से पहले हर अध्ययन की परीक्षण योजना लिखकर उसे अंतिम रूप दिया जाता है, ताकि उस विश्लेषण के लिए उसमें फिर बदलाव न हो। फिर उसे अध्ययन के साथ प्रकाशित किया जाता है।” In the timestamp-record sentence, replace “हमारी बंद की गई हर योजना” with “हर वह योजना जिसे हमने इस तरह अंतिम रूप दिया है”.
- **F4** (critical, segment 24): “वह प्रमाण बताता है कि योजना कब की थी” says the proof dates the plan itself. The English does not say that the timestamp establishes when the plan was originally made.  
  Proposed fix: जहाँ हम योजना का तारीख़-सहित प्रमाण Bitcoin के सार्वजनिक बहीखाते में भी दर्ज करते हैं (इसे टाइमस्टैम्प कहते हैं), वहाँ वह प्रमाण दिखाता है कि उसे कब दर्ज किया गया था।
- **F5** (major, segment 24): “किसी योजना को कैसे जाँचा जाए” directs the reader to verify a plan. In context, “one” most naturally refers to a timestamp or dated proof, not to the plan itself.  
  Proposed fix: <a href="/methods/">हमारे तरीके</a> बताते हैं कि ऐसे किसी टाइमस्टैम्प की जाँच कैसे की जाए।
- **F6** (major, segment 25): “सुधार खुले में” is a literal rendering that can sound as though the corrections are made outdoors. The heading says that corrections are publicly visible.  
  Proposed fix: <b>सुधार सार्वजनिक हैं।</b>
- **F7** (major, segment 31): “प्रमाण का मानक” can be read as a standard of proof. The English refers to the standard applied to evidence.  
  Proposed fix: हमारा योगदान आर्थिक सवाल और साक्ष्य का मानक है।
- **F8** (major, segment 34): “बिना किसी के नियंत्रण के पैसे का तालमेल बिठाने दिया है” sounds as though people are reconciling or aligning money. The English says people can coordinate with each other in how they use money without anyone being in charge of the system.  
  Proposed fix: 2009 से Bitcoin ने दुनिया भर के लोगों को पैसे के इस्तेमाल में आपस में तालमेल बिठाने का तरीका दिया है, जिसमें कोई भी पूरी व्यवस्था का प्रभारी नहीं है। उसके बहीखाते में दर्ज हर लेनदेन सार्वजनिक है, उसकी तारीख़ दर्ज है और उसे हमारे अपने फुल नोड से जाँचा जा सकता है।
- **F9** (major, segment 35): “लोगों या उनके कारणों” does not clearly distinguish people's reasons for acting from causes associated with those people. The English explicitly says that the record does not show people's own reasons.  
  Proposed fix: रिकॉर्ड में सिक्के (बिटकॉइन के अलग-अलग हिस्से, चाहे उनमें बिटकॉइन की मात्रा कितनी भी हो), राशियाँ, शुल्क और लेनदेन का समय दिखता है। उससे न लोगों के बारे में पता चलता है, न यह कि उन्होंने लेनदेन क्यों किए।
- **F10** (major, segment 44): “अलग-अलग AI समीक्षकों” describes reviewers who are different from one another, rather than reviewers separate from the AI systems that do the work. “चुनौती दिए गए” is also ungrammatical and obscures what the reviewers challenge.  
  Proposed fix: <b>जाँचे जा सकने वाले तरीके</b><span>नतीजे की पुष्टि करने वाला विश्लेषण चलाने से पहले परीक्षण तय किए जाते हैं। फिर शोध करने वाले AI सिस्टमों से अलग AI समीक्षक उन परीक्षणों पर सवाल उठाते हैं।</span>
- **F11** (major, segment 46): “प्रमाण का मानक कठोर बना रहे” can read as requiring a demanding standard of proof. The English calls for a demanding standard of evidence.  
  Proposed fix: लेकिन तभी जब साक्ष्य का मानक कठोर बना रहे
- **F12** (critical, segment 47): “बंद की गई परीक्षण योजनाएँ आज चल रही हैं” makes it sound as though discontinued plans are running. The status disclosure says that plans fixed in advance are already in use.  
  Proposed fix: फुल नोड और डेटा स्कैन अभी चल रहे हैं, और जिन परीक्षण योजनाओं को पहले से अंतिम रूप दिया गया है, वे अभी अमल में हैं।

## Could not verify

- In segment 24, the English leaves the referents of “shows when” and “verify one” implicit. The fixes read these as the time the proof was recorded and verification of a timestamp, respectively; the linked methods text was not supplied to confirm those readings.

## Minimal-diff review, 2026-12-28

Segments [5, 24, 37, 44] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.03.

Only after the fixes below. The translation overstates what locking a test plan means, leaves the timing comparison unclear in Hindi, and obscures who receives credit for the data and earlier work.

- **F13** (critical, segment 24): “उसमें फिर बदलाव नहीं होता” adds an unqualified promise that the plan never changes afterward. The English says the plan is locked before the run that confirms the result; it does not make a blanket claim about later changes.  
  Proposed fix: Replace “लिखकर अंतिम रूप दे दी जाती है (उसमें फिर बदलाव नहीं होता)” with “लिखकर लॉक कर दी जाती है”.
- **F14** (major, segment 24): The unexplained “रन” in “परीक्षण रन से पहले तय” and “टाइमस्टैम्प रन से पहले आया या बाद में” obscures what is being timed: the execution of the tests that confirm the result.  
  Proposed fix: <b>परीक्षण चलाने से पहले तय।</b> हर अध्ययन की परीक्षण योजना नतीजे की पुष्टि करने वाले परीक्षण चलाने से पहले लिखकर लॉक कर दी जाती है और फिर अध्ययन के साथ प्रकाशित की जाती है। जहाँ हम योजना का एक तारीख़ वाला प्रमाण Bitcoin के सार्वजनिक बहीखाते पर भी दर्ज करते हैं (एक टाइमस्टैम्प), वहाँ वह प्रमाण दिखाता है कि उसे कब दर्ज किया गया था; <a href="/methods/timestamps/">टाइमस्टैम्प रिकॉर्ड</a> में हर प्रकाशित अध्ययन की परीक्षण योजना सूचीबद्ध है और यह भी कि उसका टाइमस्टैम्प नतीजे की पुष्टि करने वाले परीक्षण चलाने से पहले दर्ज हुआ था या बाद में। <a href="/methods/">हमारे तरीके</a> बताते हैं कि ऐसे किसी टाइमस्टैम्प की जाँच कैसे की जाए।
- **F15** (major, segment 37): “उनका श्रेय देते हैं” leaves the recipient of the credit unclear. The English says the project acknowledges the sources of the data and earlier work it uses.  
  Proposed fix: Replace “और जिन आँकड़ों व पहले के कामों का हम उपयोग करते हैं, उनका श्रेय देते हैं” with “और हम जिन आँकड़ों और पहले के काम का इस्तेमाल करते हैं, उनके स्रोतों को श्रेय देते हैं”.

## Minimal-diff review, 2026-12-28

Segments [5, 20, 24, 31, 37, 44, 45, 47, 48] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.04.

Only after the fixes below. The Hindi should make clear which test run the plans are locked before, preserve the page’s distinction between Bitcoin the network and bitcoin the asset, and say plainly that the sources used receive credit.

- **F16** (major, segment 24): The heading “परीक्षण रन से पहले तय” can be read as saying that something unspecified is decided before a test run. In the body, the wording between “उस रन” and “जो नतीजे की पुष्टि करता है” obscures which run the plan is locked before. The timestamp comparison then repeats “रन” without clarifying the reference.  
  Proposed fix: <b>परीक्षण पहले तय किए जाते हैं, फिर चलाए जाते हैं।</b> हर अध्ययन की परीक्षण योजना लिखकर लॉक कर दी जाती है। यह उस दौर से पहले किया जाता है जिसमें परीक्षण चलाकर नतीजे की पुष्टि की जाती है। फिर योजना अध्ययन के साथ प्रकाशित की जाती है। जिन मामलों में हम योजना का तारीख़ सहित प्रमाण Bitcoin के सार्वजनिक बहीखाते पर भी दर्ज करते हैं (इसे टाइमस्टैम्प कहते हैं), वहाँ प्रमाण से पता चलता है कि वह कब दर्ज किया गया था; <a href="/methods/timestamps/">टाइमस्टैम्प रिकॉर्ड</a> में हर प्रकाशित अध्ययन की योजना सूचीबद्ध है और बताया गया है कि उस पर टाइमस्टैम्प नतीजे की पुष्टि करने वाले परीक्षण चलाने से पहले लगाया गया था या बाद में। <a href="/methods/">हमारे तरीके</a> बताते हैं कि ऐसे किसी टाइमस्टैम्प की जाँच कैसे की जाए।
- **F17** (major, segment 37): “बिटकॉइन की अर्थव्यवस्था” uses the spelling this page uses for the asset, although the English refers to Bitcoin as the system whose public record is used to check what people say.  
  Proposed fix: Bitcoin की अर्थव्यवस्था के बारे में लोग जो कहते हैं, उसे हम Bitcoin के सार्वजनिक रिकॉर्ड के आधार पर परखते हैं।
- **F18** (major, segment 37): “उनका श्रेय देते हैं” leaves it unclear who or what receives credit. The English says the project acknowledges the data sources and prior work it uses.  
  Proposed fix: हम जिन आँकड़ों और पहले के काम का इस्तेमाल करते हैं, उनके स्रोतों को श्रेय देते हैं।
- **F19** (major, segment 45): “नतीजे की पुष्टि करने वाला रन चलाने” leaves a general Hindi reader to infer that the run means running the tests. This obscures the sequence the summary is meant to convey.  
  Proposed fix: <b>जाँचे जा सकने वाले तरीके</b><span>परीक्षण पहले तय किए जाते हैं, फिर उन्हें चलाकर नतीजे की पुष्टि की जाती है। इसके बाद अलग AI समीक्षक उन परीक्षणों पर सवाल उठाते हैं।</span>
