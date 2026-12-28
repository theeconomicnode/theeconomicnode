# Translation review: /hi/licence/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `7cd61dc0038784161c97cbfc5364de8500024ef2c23b86af9876fa1e86828e92`; 12203 tokens in, 2117 out; about $0.02.

## Verdict

Only after the fixes below. The Hindi needs to state the attribution and notice requirements unambiguously and make clear that third-party material remains subject to its own terms.

## Findings

- **F1** (major, segment 4): “दोबारा उपयोग होने के लिए ही” makes reuse sound like the sole purpose of the research. The broken list “कॉपी, साझा और इस पर आगे काम कर सकते हैं” also obscures the three permitted uses.  
  Proposed fix: हमारा शोध दोबारा उपयोग के लिए है। आप मुफ़्त में इसकी प्रतिलिपि बना सकते हैं, इसे साझा कर सकते हैं और इसके आधार पर आगे काम कर सकते हैं, पैसे कमाने के लिए भी। पाठ और चार्ट के लिए श्रेय देना ज़रूरी है; कोड और डेटा के लिए नियम कम हैं। ब्योरा नीचे है।
- **F2** (major, segment 10): “अध्ययन और उसके लाइसेंस का लिंक दें” can be read as asking for one link. The English asks readers to link to both the study and its license.  
  Proposed fix: The Economic Node को श्रेय दें, अध्ययन और उसके लाइसेंस, दोनों के लिंक दें, और अगर आपने कुछ बदला हो तो बताएँ।
- **F3** (critical, segment 13): “कोड की बड़ी प्रतियों” suggests copies that are large in absolute size. The notice requirement refers to copies containing a substantial portion of the code.  
  Proposed fix: कोड की पूरी प्रतियों या उसके किसी बड़े हिस्से की प्रतियों के साथ कॉपीराइट और लाइसेंस की सूचना रखें।
- **F4** (major, segment 15): “सार्वजनिक डोमेन समर्पण” is an opaque noun sequence that does not clearly convey that the material is being placed in the public domain.  
  Proposed fix: <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0 Universal (सामग्री को सार्वजनिक डोमेन में रखने की घोषणा)</a>
- **F5** (major, segment 22): “वह सामग्री अपनी शर्तें रखती है” reads as though the material sets conditions. The point is that its existing terms continue to apply.  
  Proposed fix: <b>दूसरों की सामग्री।</b> जहाँ कोई अध्ययन तीसरे पक्ष के डेटा या चित्रों का उपयोग करता है, वहाँ अध्ययन के डेटा नोट स्रोत का नाम बताते हैं, और उस सामग्री पर उसकी अपनी शर्तें लागू रहती हैं।
- **F6** (major, segment 25): “उन्हें जाँच, दोबारा इस्तेमाल और चुनौती दे सकें” does not give checking and reuse their own verbs, and “हमारे शोध को चुनौती” departs from the glossary’s “आपत्ति”. The closing instruction also makes it unclear that readers are directed separately to the policy and to instructions for raising an objection.  
  Proposed fix: निष्कर्ष तभी उपयोगी हैं जब दूसरे उनकी जाँच कर सकें, उनका दोबारा इस्तेमाल कर सकें और उन पर आपत्ति उठा सकें। सार्वजनिक शोध और उसे दोहराने के लिए ज़रूरी डेटा और कोड मुफ़्त बने रहते हैं। हमारी <a href="/independence/">स्वतंत्रता नीति</a> देखें और <a href="/challenge/">हमारे शोध पर आपत्ति उठाने</a> का तरीका जानें।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [10, 13, 22, 25] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fixes below. The Hindi wording can make the notice requirement seem narrower than it is, and the instructions for challenging the research need the glossary term and a clear link sentence.

- **F7** (major, segment 13): “कोड का बड़ा हिस्सा” suggests that the notice is required only when a large fraction of the code is copied. “Substantial” does not set that size threshold.  
  Proposed fix: जिन प्रतियों में कोड का पर्याप्त हिस्सा शामिल हो, उनके साथ कॉपीराइट और लाइसेंस का नोटिस रखें।
- **F8** (major, segment 25): “उन्हें चुनौती दे सकें” and “हमारे शोध को चुनौती” use “चुनौती” instead of the fixed term “आपत्ति” for raising objections to the research. The ending “हमारी … और … कैसे दें, देखें” also makes the two directions hard to parse.  
  Proposed fix: निष्कर्ष तभी उपयोगी हैं जब दूसरे उनकी जाँच कर सकें, उन्हें दोबारा इस्तेमाल कर सकें और उन पर आपत्ति जता सकें। हमारी <a href="/independence/">स्वतंत्रता नीति</a> देखें और जानें कि <a href="/challenge/">हमारे शोध पर आपत्ति</a> कैसे जताएँ।
