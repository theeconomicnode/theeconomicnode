# Translation review: /hi/ai/

Outside AI review, not peer review. Round 1 of at most 1. Reviewer gpt-6.2-sol (OpenAI), 2026-12-25; brief sha256 `e75e1374642855ca39a42cee5209b67f2e2e6dcb9414552bb24bd576c3c69637`; translation sha256 `d6a7f3dd95e2cccc349d4285d62b2c79200621561724b3fcaab69cc88dd34ac8`; 13214 tokens in, 4419 out; about $0.04.

## Verdict

Only after the fixes below. The translation needs to state the privacy guarantee unambiguously, attach the limitations to the study, and clarify several setup and research terms.

## Findings

- **F1** (major, segment 8): “केवल-पढ़ने वाला कनेक्शन” describes the connection as doing the reading rather than stating what users can do through it. The English describes a read-only connection.  
  Proposed fix: यह एक मुफ़्त कनेक्शन है, जिसके ज़रिए जानकारी सिर्फ़ पढ़ी जा सकती है। यह Model Context Protocol (MCP) का उपयोग करता है। MCP एक खुला मानक है जिसका कई AI टूल बाहरी स्रोतों से जुड़ने के लिए समर्थन करते हैं। किसी खाते, साइन-इन या कुंजी की ज़रूरत नहीं है।
- **F2** (major, segment 11): “कोई प्रमाणीकरण नहीं चुनें” can be read as an instruction not to select anything, rather than to select the option that disables authentication.  
  Proposed fix: बिना प्रमाणीकरण वाला विकल्प चुनें।
- **F3** (major, segment 18): “छोटे सिक्कों” can mean physically small coins. It omits the first-use gloss that identifies the coins as separate pieces of bitcoin; “small” refers to the amount of bitcoin in each piece.  
  Proposed fix: "जिस डेटा पर कम राशि वाले बिटकॉइन सिक्कों (यानी बिटकॉइन के अलग-अलग हिस्सों) का अध्ययन आधारित है, उसकी 2025 की पंक्तियाँ दिखाएँ।"
- **F4** (major, segment 19): “धीमे ब्लॉक” makes the blocks themselves sound slow and loses the comparison in how slowly they arrived. “BibTeX उद्धरण” can also suggest a quotation rather than a bibliographic reference.  
  Proposed fix: "ब्लॉकों के अपेक्षाकृत धीमे आने और शुल्क पर हुए अध्ययन का संदर्भ BibTeX फ़ॉर्मैट में दें।"
- **F5** (critical, segment 22): After “हर अलग निष्कर्ष,” the words “वह क्या नहीं दिखाता, और उसकी सीमाएँ” can attach what is not shown and the limitations to the last-mentioned individual finding rather than to the study as a whole. The wording should also make clear that “पहले से तय” qualifies the test, not the finding.  
  Proposed fix: <b>अध्ययन और निष्कर्ष</b>: हर अध्ययन का प्रश्न, एक वाक्य में उसका निष्कर्ष, उसके सभी अलग-अलग निष्कर्ष और हर निष्कर्ष की जाँच का तरीका (पहले से तय या खोजपरक), और यह जानकारी कि अध्ययन क्या नहीं दिखाता और उसकी सीमाएँ क्या हैं।
- **F6** (major, segment 25): The label “उद्धरण” can make readers expect quoted passages. The listed formats are for bibliographic references.  
  Proposed fix: <b>संदर्भ</b>: सादे पाठ, BibTeX और RIS में, DOI के साथ।
- **F7** (critical, segment 28): “आप जो भेजते हैं, वह कुछ भी संग्रहीत नहीं करता” makes “वह” read as referring to what the user sends. It does not clearly say that the connection stores none of what the user sends it.  
  Proposed fix: आप इसे जो भी भेजते हैं, यह उसे संग्रहीत नहीं करता।
- **F8** (major, segment 28): “उस अध्ययन पन्ने से मिलाएँ जिससे वह जुड़ता है” obscures that the AI tool provides a link to the study page and that the reader should check the claim against that page.  
  Proposed fix: इसलिए किसी भी अहम दावे की जाँच उस अध्ययन के पन्ने से मिलाकर करें जिसका लिंक AI टूल देता है, और असिस्टेंट का नहीं, अध्ययन का हवाला दें।

## Could not verify

Nothing listed.

## Minimal-diff review, 2026-12-28

Segments [11, 28] only; the rest of the page keeps the review above. gpt-6.2-sol (OpenAI), about $0.02.

Only after the fix below. Segment 28 should make clear that readers are to verify important claims on the study page linked by the AI tool.

- **F9** (major, segment 28): “उस अध्ययन पन्ने से मिलाएँ जिससे वह जुड़ता है” can read as referring to the study page the claim is associated with. The English directs readers to the page the AI tool links to and asks them to verify the claim there.  
  Proposed fix: इसलिए हर अहम दावे को उस अध्ययन के पन्ने पर जाँचें जिसका लिंक AI टूल देता है, और असिस्टेंट का नहीं, अध्ययन का हवाला दें।
