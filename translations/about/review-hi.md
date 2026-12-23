# Translation review: /hi/about/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-23; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `f6abd59863b844ff15c149e460a8e413636bdd7f27365b3a4ff03a9bd02b94e7`; 15423 tokens in, 5464 out; about $0.09.

## Verdict

Only after the fixes below. The translation needs to make clear that the founder and research director are one person, preserve the limits on what the public record shows and what the evidence can support, and clarify several phrases that are hard to understand in Hindi.

## Findings

- **F1** (major, segment 2): The noun stack “हमारा Bitcoin अर्थशास्त्र शोध” makes the standalone description harder to parse than the English: the research is about the economics of Bitcoin.  
  Proposed fix: हम कौन हैं, Bitcoin के अर्थशास्त्र पर हमारे शोध में कौन-से विषय शामिल हैं, हम यह शोध कैसे करते हैं और इसकी संपादकीय स्वतंत्रता कैसे सुरक्षित रखी जाती है।
- **F2** (major, segment 13): “समीक्षकों ने क्या आलोचना की” does not clearly identify what the reviewers criticised. The English links to the points they criticised, with their wording reproduced verbatim.  
  Proposed fix: <a href="/research/when-bitcoin-blocks-come-slower-fees-rise/materials/#reviews">समीक्षकों ने किन बातों की आलोचना की</a>—उनके ठीक उन्हीं शब्दों में, हमारे उत्तरों के साथ।
- **F3** (major, segment 16): “संस्थापक और शोध निदेशक … जवाबदेह हैं” can be read as assigning accountability to two people. The English singular “is” makes clear that one person holds both roles.  
  Proposed fix: संस्थापक, जो शोध निदेशक भी हैं, हमारे प्रकाशित काम के लिए जवाबदेह हैं। शोध की रूपरेखा से जुड़े जो फ़ैसले उनके सामने रखे जाते हैं, वे भी वही लेते हैं।
- **F4** (major, segment 18): “संस्थापक और शोध निदेशक के पास” again leaves it unclear whether the experience belongs to one person or two. The English singular “has” attributes it to one person.  
  Proposed fix: संस्थापक, जो शोध निदेशक भी हैं, उनके पास
- **F5** (major, segment 21): “ग्राहकों द्वारा कमीशन की गई जाँचें” uses “कमीशन” in a construction that can suggest a fee or a commission rather than research undertaken at a client's request.  
  Proposed fix: ग्राहकों के अनुरोध पर की जाने वाली जाँचें
- **F6** (major, segment 24): “रन” and especially “पुष्टि वाले रन” leave a general reader to guess what is being run. The distinction matters here: the protocol is fixed before the analysis that checks the results, while the timestamp can come before or after that analysis.  
  Proposed fix: <b>विश्लेषण चलाने से पहले परीक्षण तय किए जाते हैं।</b> हर अध्ययन का प्रोटोकॉल पुष्टि के लिए विश्लेषण चलाने से पहले तय किया जाता है और अध्ययन के साथ प्रकाशित होता है। अगर प्रोटोकॉल का टाइमस्टैम्प भी Bitcoin ब्लॉकचेन पर दर्ज किया गया था, तो प्रमाण दिखाता है कि वह कब दर्ज किया गया था; <a href="/methods/timestamps/">टाइमस्टैम्प रिकॉर्ड</a> हमारे द्वारा फ़्रीज़ किए गए हर प्रोटोकॉल को सूचीबद्ध करता है और बताता है कि उसका टाइमस्टैम्प विश्लेषण चलाने से पहले दर्ज हुआ था या बाद में।
- **F7** (major, segment 35): The first use of “सिक्के” lacks the required gloss. A reader may take it to mean whole bitcoins rather than separate pieces of bitcoin of any size.  
  Proposed fix: सिक्के (बिटकॉइन के अलग-अलग हिस्से, जो किसी भी आकार के हो सकते हैं)
- **F8** (critical, segment 35): “यह नहीं दिखता कि लेनदेन किसने किए या क्यों किए” narrows the limitation to identifying who transacted and why. The English distinguishes what the record directly shows from people and their reasons, not just from their identities.  
  Proposed fix: रिकॉर्ड में सिक्के (बिटकॉइन के अलग-अलग हिस्से), राशियाँ, शुल्क और लेनदेन का समय दिखता है, लेकिन लोगों या उनके कारणों की जानकारी नहीं दिखती।
- **F9** (critical, segment 39): “प्रमाण चाहिए होंगे” puts the requirement in the future. The English “would need … before we could say it” sets a condition on what the researchers could claim.  
  Proposed fix: और कौन-सी बातें हम तभी कह सकते हैं, जब उनके लिए दूसरी मौद्रिक व्यवस्थाओं से साक्ष्य मिलें।
- **F10** (major, segment 44): “पुष्टि वाले रन” again leaves the reader to infer that this is an analysis carried out to check the results.  
  Proposed fix: <b>जाँचे जा सकने वाले तरीके</b><span>पुष्टि के लिए विश्लेषण चलाने से पहले परीक्षण तय किए जाते हैं। फिर अलग AI समीक्षक उन परीक्षणों पर सवाल उठाते हैं।</span>

## Could not verify

- In segment 24, the English “verify one” does not explicitly name what is verified. The Hindi chooses “किसी टाइमस्टैम्प”; the supplied text does not establish whether the linked methods page means the timestamp or its proof.
