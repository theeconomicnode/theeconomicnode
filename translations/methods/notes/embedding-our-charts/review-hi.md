# Translation review: /hi/methods/notes/embedding-our-charts/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-20; brief sha256 `f370491ed61221e9515e292b094a066bdc5e41b7a52d920c9759032e67e3a344`; translation sha256 `7f9b0a525c6c5d0b6149002fbaa4bdebf72fd44d94cf4d83e220bdcda1dd5810`; 12201 tokens in, 3593 out; about $0.03.

## Verdict

Only after the fixes below. The Hindi needs to distinguish script output from printing, make the SVG conversion instruction explicit, and clarify where the credit appears and how a linked image loads.

## Findings

- **F1** (major, segment 23): “Markdown ब्लॉक छापती है” can be read as printing the blocks on paper. The script outputs Markdown text for reuse.  
  Proposed fix: यह छोटी स्क्रिप्ट सिर्फ़ Python की मानक लाइब्रेरी का इस्तेमाल करती है और <code>charts.json</code> में दर्ज हर चार्ट के लिए इस्तेमाल के लिए तैयार Markdown ब्लॉक आउटपुट में देती है:
- **F2** (major, segment 26): “उपकरण से बदलें” leaves out what is being changed and can be read as an instruction to replace the image. The English says to convert the SVG to the needed image format.  
  Proposed fix: जहाँ किसी दूसरे चित्र फ़ॉर्मैट की ज़रूरत हो, वहाँ <a href="https://gitlab.gnome.org/GNOME/librsvg">rsvg-convert</a> जैसे मुफ़्त, ओपन-सोर्स टूल की मदद से SVG को उस फ़ॉर्मैट में बदलें; <code>--zoom 2</code> साफ़ छपाई के लिए रिज़ॉल्यूशन दोगुना कर देता है:
- **F3** (major, segment 27): “जिसके नीचे” can put the credit lines below the image rather than at the bottom within it. The point is that all three lines are part of the generated image.  
  Proposed fix: जिसके निचले हिस्से में श्रेय की तीनों पंक्तियाँ पूरी दी गई हैं
- **F4** (major, segment 31): “पते से लिंक की गई छवि” can sound like a clickable image that links to an address. The English means an image loaded from its own URL rather than a downloaded copy.  
  Proposed fix: जब आप छवि को उसके URL से अपने पृष्ठ पर दिखाते हैं, तो वह हमारी साइट से लोड होती है और उसी रूप में दिखती है जिसमें हम उसे प्रकाशित करते हैं।

## Could not verify

- The supplied text does not specify whether the decline in bitcoin-round amounts in segment 33 refers to a count or a share; the chart itself is not included.
