# Translation review: /hi/methods/notes/asking-an-ai-about-a-study/

Outside AI review, not peer review. Round 1 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-19; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `2a3c8a447ac6a6724dd262e5d374e02a6e82b014fbb464b797306241cf30457c`; 10028 tokens in, 2927 out; about $0.02.

## Verdict

Only after the fixes below. The Hindi should preserve the distinction between looking for discoveries and making them, describe the prompt as pointing to sources rather than sending the assistant to them, and make clear when the assistant should report that the study does not answer a question.

## Findings

- **F1** (major, segment 17): “अपनी खुद की खोजें करें” tells readers to make discoveries. “Look for your own discoveries” invites them to look without implying that they will find anything.  
  Proposed fix: <b>खुद कुछ नया ढूँढने की कोशिश करें।</b>
- **F2** (major, segment 19): “अध्ययन और उसकी ब्रीफ़िंग की ओर भेजता है” suggests that the prompt sends the assistant to those resources. The English says only that the prompt points the assistant to them.  
  Proposed fix: यह प्रॉम्प्ट आपके असिस्टेंट को बताता है कि अध्ययन और उसकी ब्रीफ़िंग कहाँ मिलेंगे, सरल भाषा में एक छोटा सारांश माँगता है, और फिर आपको बातचीत आगे बढ़ाने देता है।
- **F3** (major, segment 32): “जब अध्ययन कुछ नहीं कहता” can mean that the study says nothing at all. The instruction is to tell the reader when the study does not address the specific point they asked about.  
  Proposed fix: अपना सवाल पूछें और एक पंक्ति जोड़ें: "केवल इसी फ़ाइल से उत्तर दो; निष्कर्षों की आईडी उद्धृत करो; अगर अध्ययन में पूछी गई बात का जवाब नहीं मिलता, तो मुझे बताओ।"
- **F4** (major, segment 35): “अध्ययन पेज और उसकी संदर्भ फ़ाइल की ओर भेजता है” again suggests that the prompt sends the assistant to the sources, rather than telling it where to find them.  
  Proposed fix: तीनों एक ही प्रॉम्प्ट इस्तेमाल करते हैं, जो असिस्टेंट को बताता है कि अध्ययन का पेज और उसकी संदर्भ फ़ाइल कहाँ मिलेंगे, और बुनियादी नियम भी बताता है:

## Could not verify

- The example answer referred to in segments 49–50 is not included, so its translation and the references to its first and second sentences could not be checked.
