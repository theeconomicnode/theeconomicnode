# Translation review: /hi/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2bdf11791d13102b29b6672803a2d70870f03ce9bbbce2277ade6d37e355f2ba`; 9513 tokens in, 5243 out; about $0.04.

## Verdict

Only after the fixes below. The Hindi needs to distinguish looking for discoveries from making them, confirmatory testing from successful confirmation, and an authoritative source from proof. The cited titles and the publication-type label also need to follow the glossary.

## Findings

- **F1** (major, segment 2): “अपने ढंग से समझें” omits having the AI explain the study in the reader’s preferred way. “अपनी खोजें करें” does not preserve the distinction between looking for discoveries and making them, and “अध्ययन के प्रति निष्ठावान” suggests loyalty rather than accurate representation.  
  Proposed fix: AI की मदद लें: Bitcoin का कोई अध्ययन अपनी पसंद के तरीके से समझाने को कहें, सवाल पूछें, उसका डेटा खंगालें और खुद नई बातें ढूँढने की कोशिश करें। ध्यान रखें कि उत्तर अध्ययन में कही गई बातों को सही ढंग से पेश करें।
- **F2** (major, segment 5): “अपनी भाषा में” can be read as choosing a language rather than choosing how the study is explained. “अपने खुद के पैटर्न” makes the patterns sound personal; the reader is to look independently for patterns in the data.  
  Proposed fix: उससे कहें कि वह अध्ययन को आपकी पसंद के तरीके से समझाए। वे सवाल पूछें जिनका जवाब आपको पेज से नहीं मिला, डेटा को गहराई से देखें और उसमें खुद पैटर्न ढूँढें।
- **F3** (major, segment 10): “राशियाँ डॉलर में गोल हैं” is a literal rendering that does not clearly say that the amounts are round numbers when expressed in dollars.  
  Proposed fix: "राशियाँ डॉलर में व्यक्त करने पर गोल संख्याओं में आती हैं या नहीं, इससे क्या फ़र्क पड़ता है?"
- **F4** (major, segment 12): “अपनी खोजें करें” does not clearly convey that the reader is being invited to look for discoveries, not told to make them. “भुगतान का कोई दूसरा आकार” also obscures that the example concerns a different payment amount.  
  Proposed fix: <b>खुद नई बातें ढूँढने की कोशिश करें।</b> उससे ऐसी चीज़ ढूँढने को कहें जिसे अध्ययन ने परखा नहीं, जैसे कोई दूसरा साल, किसी और राशि के भुगतान, या गिनने का कोई दूसरा तरीका।
- **F5** (major, segment 17): The citation “Does anyone price in bitcoin?” retains the English title but omits the bracketed Hindi title required for the project’s own pages.  
  Proposed fix: <a href="/research/does-anyone-price-in-bitcoin/">Does anyone price in bitcoin?</a> [क्या कोई कीमतें bitcoin में तय करता है?] के लिए वह <a href="/research/does-anyone-price-in-bitcoin/ai-context.md">does-anyone-price-in-bitcoin/ai-context.md</a> है।
- **F6** (major, segment 19): “जनसंख्या” suggests a human population. Here “population” is the statistical population covered by the study, which may consist of nonhuman units such as outputs or payments.  
  Proposed fix: <b>संक्षेप में अध्ययन:</b> प्रश्न, एक वाक्य में निष्कर्ष, शोध-परिणाम, अध्ययन की समष्टि, अवधि और माप, और यह कि अध्ययन क्या नहीं दिखाता।
- **F7** (critical, segment 20): “पुष्टिकारक” can read as saying that the finding confirms something. “Confirmatory” labels how it was tested; “supported” separately states the outcome.  
  Proposed fix: <b>हर निष्कर्ष अपने लेबल के साथ,</b> उदाहरण के लिए "F1 [पुष्टि के लिए परखा गया; अवलोकन; समर्थित; परीक्षण T2]", और पेज पर उसका लिंक।
- **F8** (critical, segment 22): “पुष्टिकारक” suggests successful confirmation rather than a type of test. “पूर्वानुमान और निर्णय-नियमों के विरुद्ध” suggests opposition to the prediction and rules rather than testing against them as criteria.  
  Proposed fix: <b>पुष्टि के लिए परखा गया</b> का अर्थ है कि निष्कर्ष को ऐसे पूर्वानुमान और निर्णय-नियमों की कसौटी पर परखा गया जिन्हें पुष्टि-परीक्षण चलाने से पहले तय किया गया था। परीक्षण प्रासंगिक डेटा देखे जाने से पहले डिज़ाइन किया गया था या नहीं, यह अलग से बताया जाता है।
- **F9** (major, segment 34): “2017 की संख्याएँ 2025 से कैसे तुलना खाती हैं” compares the 2017 numbers with the year itself and leaves the comparison unclear. The English compares the numbers for the two years.  
  Proposed fix: "वार्षिक डेटा लोड करो और दिखाओ कि 2017 की संख्याएँ 2025 की संख्याओं के मुकाबले कैसी हैं।"
- **F10** (critical, segment 35): “कौन से निष्कर्ष पुष्टिकारक हैं” can be read as asking which findings confirm something, rather than which findings were tested under a confirmatory design.  
  Proposed fix: "किन निष्कर्षों को पुष्टि के लिए परखा गया और कौन से निष्कर्ष व्याख्यात्मक हैं?"
- **F11** (major, segment 36): “डॉलर-गोलाई” does not clearly identify the result about amounts that are round when expressed in dollars. It can sound like a rounding operation applied to the data.  
  Proposed fix: "डॉलर में गोल अंकों वाली राशियों से जुड़ा परिणाम यह क्यों नहीं दिखाता कि कीमतें डॉलर में तय की जाती हैं?"
- **F12** (major, segment 39): “लोग ‘असल में’ क्या चाहते हैं” changes intentions into desires. “ऐसी बातों” can also refer to the kinds of questions listed, rather than to the assistant’s own guesses, which are what the file tells it to label.  
  Proposed fix: जो सवाल असिस्टेंट से अध्ययन के दायरे से बाहर जाने को कहते हैं, जैसे भविष्य का पूर्वानुमान लगाने, सलाह देने या यह बताने को कहना कि लोगों का "असल में" क्या इरादा है, उनके जवाब में असिस्टेंट के अपने अनुमान लगाने की संभावना सबसे अधिक होती है। फ़ाइल उसे ऐसे अनुमानों को अपने अनुमान के रूप में चिह्नित करने को कहती है; जाँचें कि वह ऐसा करता है।
- **F13** (major, segment 43): “हर संख्या प्रकाशित हो” can be read as an instruction to publish the numbers rather than to check that each number in the answer has already been published.  
  Proposed fix: <b>जाँचें कि उत्तर की हर संख्या पहले से प्रकाशित है।</b>
- **F14** (critical, segment 46): “जनसंख्या” suggests a human population and narrows the stated limitation. “निष्कर्ष की जाँच हमेशा स्वयं करें” shifts the emphasis to who does the checking, whereas the English says to check the actual finding rather than rely on the script.  
  Proposed fix: यह कुछ ऐसी संख्याएँ पकड़ लेती है जो अध्ययन फ़ाइल में नहीं हैं, लेकिन यह सत्यापित नहीं कर सकती कि कोई संख्या सही निष्कर्ष, समष्टि, अवधि या माप से जुड़ी है। यह अलग प्रारूप में लिखी वैध संख्याओं को भी चिह्नित कर सकती है। इसे चेतावनी प्रणाली मानें, सत्यापन का उपकरण नहीं। हमेशा मूल निष्कर्ष देखकर जाँच करें।
- **F15** (major, segment 48): “असिस्टेंट से उन्हीं के भीतर रहने को कहें” is a literal rendering that obscures the instruction to limit the answer to information in the supplied files.  
  Proposed fix: दोनों संदर्भ फ़ाइल की तरह ही काम करती हैं: उन्हें अटैच करें या उनका लिंक दें, और असिस्टेंट से कहें कि वह अपने उत्तर उन्हीं फ़ाइलों में दी गई जानकारी तक सीमित रखे।
- **F16** (critical, segment 50): “अध्ययन पेज ही हमेशा प्रमाण है” calls the page proof or evidence. The English makes the page authoritative for what the study and its authors say, not proof that the study is correct.  
  Proposed fix: असिस्टेंट का उत्तर असिस्टेंट का है, हमारा नहीं: हमने उसकी समीक्षा नहीं की है, और अध्ययन क्या कहता है, इसका प्रामाणिक स्रोत हमेशा अध्ययन का पेज है। अगर कोई असिस्टेंट हमारे नाम पर ऐसी बात कहता है जो अध्ययन में नहीं है, तो इस बारे में अध्ययन में लिखी बात को ही मानें। अगर आपको लगता है कि अध्ययन ही गलत है, तो <a href="/challenge/">आपत्ति दर्ज करें</a>।
- **F17** (major, segment 63): The citation omits the required bracketed Hindi title and leaves the publication-type label “Methods note” in English instead of using “पद्धति नोट”.  
  Proposed fix: The Economic Node (2026). Chat with an AI about any of our studies [हमारे किसी भी अध्ययन के बारे में AI से बात करें]. पद्धति नोट. https://theeconomicnode.com/methods/notes/asking-an-ai-about-a-study/

## Could not verify

- The Python script and example answer referred to in segments 43–46 were not supplied, so the reported output could not be checked against the example.
